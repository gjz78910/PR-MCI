"""
Step 4: RQ2 Analysis - Taxonomy & Failure Modes
What types of inconsistencies occur and which are most frequent for each agent?
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("./data")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def load_data_with_mci():
    """Load raw features and MCI scores (heuristic + embedding if available), then join them."""
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    embedding_path = DATA_DIR / 'mci_scores_embedding.csv'
    agreement_path = DATA_DIR / 'mci_scores_agreement.csv'
    
    if not features_path.exists():
        raise FileNotFoundError(f"{features_path} not found! Run 01_prepare_data.py first.")
    if not heuristic_path.exists():
        raise FileNotFoundError(f"{heuristic_path} not found! Run 02_compute_mci.py first.")
    
    # Load features and heuristic (always required)
    df = pd.read_csv(features_path)
    df_heuristic = pd.read_csv(heuristic_path)
    df = df.merge(df_heuristic, on='id', how='inner')
    
    # Load embedding scores if available
    if embedding_path.exists():
        df_embedding = pd.read_csv(embedding_path)
        df = df.merge(df_embedding, on='id', how='left')
    
    # Load agreement flags if available
    if agreement_path.exists():
        df_agreement = pd.read_csv(agreement_path)
        df = df.merge(df_agreement, on='id', how='left')
        # Add backward-compatible aliases - PRIMARY is heuristic
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']  # PRIMARY: heuristic method
    else:
        # Fallback aliases to heuristic (always primary)
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']  # PRIMARY: heuristic method
    
    return df

AGENT_DISPLAY = {
    'Claude_Code': 'Claude Code',
    'Copilot': 'GitHub Copilot', 
    'OpenAI_Codex': 'OpenAI Codex',
    'Cursor': 'Cursor',
    'Devin': 'Devin'
}

TASK_DISPLAY = {
    'feat': 'Feature',
    'fix': 'Bug Fix',
    'docs': 'Documentation',
    'test': 'Test',
    'refactor': 'Refactor',
    'chore': 'Chore'
}

# MCI Category descriptions (from manual coding - updated codebook)
CATEGORY_DESCRIPTIONS = {
    'understated_scope': 'Description understates or omits significant changes',
    'phantom_changes': 'PR description claims changes but zero files were actually changed',
    'placeholder_or_incomplete_description': 'Generic/boilerplate or incomplete description not specific to changes',
    'misleading_specifics': 'PR description contains incorrect implementation details or misleading specifics',
    'overstated_scope': 'Description claims more significant changes than what was actually implemented',
    'intent_or_change_type_mismatch': 'PR description indicates different intent or change type than actual changes',
    'vague_or_generic_claim': 'Description is too brief/vague for the code changes',
    'other_mixed': 'Other inconsistencies or mixed failure modes between description and code'
}

# Category display names (for readability)
CATEGORY_DISPLAY = {
    'understated_scope': 'Scope Understated',
    'phantom_changes': 'Phantom Changes',
    'placeholder_or_incomplete_description': 'Placeholder/Incomplete',
    'misleading_specifics': 'Misleading Specifics',
    'overstated_scope': 'Scope Overstated',
    'intent_or_change_type_mismatch': 'Intent/Change Type Mismatch',
    'vague_or_generic_claim': 'Vague/Generic',
    'other_mixed': 'Other/Mixed'
}

# ==========================================
# LOAD CODED CATEGORIES
# ==========================================

def load_coded_categories():
    """Load manually-coded failure types from manual_annotations_rq2_taxonomy.csv"""
    coded_path = DATA_DIR / 'manual_annotations_rq2_taxonomy.csv'
    
    if not coded_path.exists():
        print(f"       WARNING: {coded_path} not found!")
        print(f"       RQ2 analysis requires coded categories. Please run categorization first.")
        return None
    
    # Try different encodings in case file was saved from Excel
    encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
    df_coded = None
    for encoding in encodings:
        try:
            df_coded = pd.read_csv(coded_path, encoding=encoding)
            break
        except (UnicodeDecodeError, UnicodeError):
            continue
    
    if df_coded is None:
        print(f"       ERROR: Could not read {coded_path} with any encoding!")
        return None
    
    # Validate required columns
    required_cols = ['pr_id', 'failure_type']
    missing_cols = [col for col in required_cols if col not in df_coded.columns]
    if missing_cols:
        print(f"       ERROR: Coded CSV missing columns: {missing_cols}")
        return None
    
    # Filter out empty failure_type
    df_coded = df_coded[df_coded['failure_type'].notna() & (df_coded['failure_type'] != '')].copy()
    
    print(f"       Loaded {len(df_coded):,} coded PRs from: {coded_path}")
    
    # Show category distribution
    if len(df_coded) > 0:
        cat_counts = df_coded['failure_type'].value_counts()
        print(f"       Categories: {dict(cat_counts)}")
    
    return df_coded[['pr_id', 'failure_type', 'failure_evidence']].copy()


# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  RQ2: Taxonomy & Failure Modes")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load data
    print(f"\n[0] Loading data...")
    try:
        df = load_data_with_mci()
        print(f"       Loaded {len(df):,} PRs (features + MCI scores)")
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        return None
    print(f"       Loaded {len(df):,} PRs")
    
    # Load coded categories
    print("\n[1] Loading coded failure categories...")
    df_coded = load_coded_categories()
    
    if df_coded is None or len(df_coded) == 0:
        print("ERROR: No coded categories found. Cannot proceed with RQ2 analysis.")
        print("       Please ensure data/manual_annotations_rq2_taxonomy.csv exists with taxonomy classifications")
        return None
    
    # Merge coded categories with PR data
    # Use 'id' from df and 'pr_id' from coded CSV
    print("\n[2] Merging coded categories with PR data...")
    df_merged = df.merge(
        df_coded[['pr_id', 'failure_type', 'failure_evidence']],
        left_on='id',
        right_on='pr_id',
        how='inner'  # Only analyze PRs that have been coded
    )
    
    print(f"       Merged {len(df_merged):,} coded PRs with full PR data")
    
    # Use ALL coded PRs for RQ2 analysis (they are the ground truth: partial/misaligned)
    # These are manually labeled, so we analyze all of them regardless of heuristic scores
    high_mci_df = df_merged.copy()
    print(f"       Analyzing all {len(high_mci_df):,} coded PRs (ground truth: partial/misaligned)")
    
    if len(high_mci_df) == 0:
        print("ERROR: No coded PRs found after merging. Check data consistency.")
        return None
    
    # Use failure_type as mci_category
    high_mci_df['mci_category'] = high_mci_df['failure_type']
    
    # Validate categories
    valid_categories = set(CATEGORY_DESCRIPTIONS.keys())
    invalid_cats = set(high_mci_df['mci_category'].unique()) - valid_categories
    if invalid_cats:
        print(f"       WARNING: Found invalid categories: {invalid_cats}")
        print(f"       Valid categories: {valid_categories}")
        # Keep them but note them
    
    # Category distribution
    print("\n" + "-" * 50)
    print("[3] MCI Category Distribution")
    print("-" * 50)
    
    category_counts = high_mci_df['mci_category'].value_counts()
    category_pcts = (category_counts / len(high_mci_df) * 100)
    
    print(f"\n    {'Category':<40} {'Count':>10} {'Percentage':>12}")
    print("    " + "-" * 62)
    for cat in category_counts.index:
        display_name = CATEGORY_DISPLAY.get(cat, cat)
        print(f"    {display_name:<40} {category_counts[cat]:>10,} {category_pcts[cat]:>11.1f}%")
    
    # Save
    cat_df = pd.DataFrame({
        'category': category_counts.index,
        'count': category_counts.values,
        'percentage': category_pcts.values,
        'description': [CATEGORY_DESCRIPTIONS.get(c, c) for c in category_counts.index]
    })
    cat_df.to_csv(RESULTS_DIR / 'rq2_category_counts.csv', index=False)
    print(f"\n    Saved to: {RESULTS_DIR / 'rq2_category_counts.csv'}")
    
    # Category by Agent
    print("\n" + "-" * 50)
    print("[4] MCI Categories by Agent")
    print("-" * 50)
    
    # Use display names for categories in output
    high_mci_df['category_display'] = high_mci_df['mci_category'].map(
        lambda x: CATEGORY_DISPLAY.get(x, x)
    )
    
    agent_category = pd.crosstab(
        high_mci_df['agent'].map(AGENT_DISPLAY), 
        high_mci_df['category_display'],
        normalize='index'
    ) * 100
    
    print("\n" + agent_category.round(1).to_string())
    
    agent_category.to_csv(RESULTS_DIR / 'rq2_category_by_agent.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq2_category_by_agent.csv'}")
    
    # Category by Task Type
    print("\n" + "-" * 50)
    print("[5] MCI Categories by Task Type")
    print("-" * 50)
    
    task_category = pd.crosstab(
        high_mci_df['task_type'].map(TASK_DISPLAY),
        high_mci_df['category_display'],
        normalize='index'
    ) * 100
    
    print("\n" + task_category.round(1).to_string())
    
    task_category.to_csv(RESULTS_DIR / 'rq2_category_by_task.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq2_category_by_task.csv'}")
    
    # Save detailed results with categories
    print("\n" + "-" * 50)
    print("[6] Saving Detailed Results")
    print("-" * 50)
    
    # Export full categorized dataset
    export_cols = ['id', 'number', 'agent', 'task_type', 'title', 'body', 
                   'similarity_heuristic', 'similarity_embedding', 
                   'mci_category', 'category_display', 'failure_evidence',
                   'additions', 'deletions', 'total_churn', 'files_changed',
                   'files_src_count', 'files_test_count', 'files_docs_count',
                   'patch_representation', 'html_url']
    export_cols = [c for c in export_cols if c in high_mci_df.columns]
    
    high_mci_df[export_cols].to_csv(RESULTS_DIR / 'rq2_categorized_prs.csv', index=False)
    print(f"    Saved full categorized dataset to: {RESULTS_DIR / 'rq2_categorized_prs.csv'}")
    print(f"    Total categorized PRs: {len(high_mci_df):,}")
    
    # Summary for paper
    print("\n" + "=" * 70)
    print("  RQ2 Key Findings (for paper)")
    print("=" * 70)
    
    top_categories = category_counts.head(3)
    
    print(f"""
    * Total high-MCI PRs analyzed: {len(high_mci_df):,}
    
    * Most common MCI types:
      1. {top_categories.index[0]}: {category_pcts[top_categories.index[0]]:.1f}%
      2. {top_categories.index[1]}: {category_pcts[top_categories.index[1]]:.1f}%
      3. {top_categories.index[2]}: {category_pcts[top_categories.index[2]]:.1f}%
    
    * Agent-specific patterns: See rq2_category_by_agent.csv
    * Task-specific patterns: See rq2_category_by_task.csv
    """)
    
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Note: mci_category is saved to results files, not back to main data files
    # (It's a derived analysis column, not a core MCI score)
    
    return {
        'category_counts': cat_df,
        'category_by_agent': agent_category,
        'category_by_task': task_category
    }


if __name__ == "__main__":
    results = main()

