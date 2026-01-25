"""
Step 7: Prepare Annotation Template for Manual Validation
Generates stratified sample of PRs and creates ready-to-annotate template with placeholders.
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
VALIDATION_DIR = Path("./validation")
VALIDATION_DIR.mkdir(parents=True, exist_ok=True)

# NEW SAMPLING STRATEGY (Threshold-Agnostic) - UPDATED TO 600 PRs WITH AGENT MINIMUM
# Sample across the entire similarity distribution to enable proper threshold calibration
# This approach doesn't rely on pre-defined thresholds, allowing us to determine
# optimal thresholds AFTER annotation based on human judgment
# 
# TWO-STAGE SAMPLING:
# Stage 1: Guarantee minimum per agent (50 each) stratified by similarity
# Stage 2: Fill remaining slots proportionally by agent
# 
# This ensures adequate coverage for agent comparisons while respecting data distribution

# Minimum samples per agent (stratified across similarity ranges)
MIN_PER_AGENT = 50

# Target total sample size
TARGET_TOTAL = 600

# Additional samples for specific interesting cases
N_ZERO_FILES = 30        # PRs with 0 files changed (severe failure mode)

# After guarantees + zero-files, remaining slots filled proportionally
GUARANTEED_SAMPLES = MIN_PER_AGENT * 5  # 5 agents
REMAINING_SLOTS = TARGET_TOTAL - GUARANTEED_SAMPLES - N_ZERO_FILES  # 600 - 250 - 30 = 320

TOTAL_SAMPLE = TARGET_TOTAL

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

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def truncate_text(text, max_chars=500):
    """Truncate text to max_chars with ellipsis"""
    if pd.isna(text):
        return ""
    text = str(text)
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "..."


def stratified_sample(df, n, groupby_cols, random_state=42):
    """Sample n items stratified by groupby_cols"""
    if len(df) == 0:
        return pd.DataFrame()
    
    # If n >= total, just return shuffled dataframe
    if n >= len(df):
        return df.sample(frac=1, random_state=random_state).reset_index(drop=True)
    
    # Calculate samples per group
    try:
        group_counts = df.groupby(groupby_cols, observed=True).size()
    except:
        # If groupby fails, just do simple random sample
        return df.sample(n=n, random_state=random_state).reset_index(drop=True)
    
    total = len(df)
    
    samples = []
    for group_key, count in group_counts.items():
        # Proportional allocation
        n_group = max(1, int(n * count / total))
        
        # Get group safely
        try:
            group_df = df.groupby(groupby_cols, observed=True).get_group(group_key)
        except KeyError:
            continue
        
        # Sample from this group
        n_sample = min(n_group, len(group_df))
        if n_sample > 0:
            sample = group_df.sample(n=n_sample, random_state=random_state)
            samples.append(sample)
    
    if len(samples) == 0:
        # Fallback to simple random sampling
        return df.sample(n=n, random_state=random_state).reset_index(drop=True)
    
    result = pd.concat(samples, ignore_index=True)
    
    # If we didn't get enough, randomly sample more
    if len(result) < n:
        remaining = df[~df.index.isin(result.index)]
        if len(remaining) > 0:
            additional = remaining.sample(n=min(n - len(result), len(remaining)), 
                                         random_state=random_state)
            result = pd.concat([result, additional], ignore_index=True)
    
    # If we got too many, randomly drop some
    if len(result) > n:
        result = result.sample(n=n, random_state=random_state).reset_index(drop=True)
    
    return result.reset_index(drop=True)


# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 7: Prepare Validation Sample")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load raw features and MCI scores separately, then join
    # NOTE: MCI scores are loaded ONLY for stratified sampling (to ensure good distribution)
    # They are NOT shown to annotators (to avoid bias) - annotators judge independently
    print("\n[0] Loading data...")
    
    # Load raw features
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    if not features_path.exists():
        print(f"ERROR: {features_path} not found!")
        print("       Please run 01_prepare_data.py first.")
        return None
    
    print(f"       Loading raw features from: {features_path}")
    df = pd.read_csv(features_path)
    print(f"       Loaded {len(df):,} PRs")
    
    # Load heuristic MCI scores (for stratified sampling only, not shown to annotators)
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    if not heuristic_path.exists():
        print(f"ERROR: {heuristic_path} not found!")
        print("       Please run 02_compute_mci.py first.")
        return None
    
    print(f"       Loading heuristic MCI scores (for sampling stratification only)...")
    df_heuristic = pd.read_csv(heuristic_path)
    df = df.merge(df_heuristic, on='id', how='inner')
    print(f"       Joined heuristic scores: {len(df):,} PRs")
    
    # Load embedding MCI scores if available (for sampling stratification only)
    embedding_path = DATA_DIR / 'mci_scores_embedding.csv'
    if embedding_path.exists():
        print(f"       Loading embedding MCI scores (for sampling stratification only)...")
        df_embedding = pd.read_csv(embedding_path)
        df = df.merge(df_embedding, on='id', how='left')
        
        # Load agreement flags if available
        agreement_path = DATA_DIR / 'mci_scores_agreement.csv'
        if agreement_path.exists():
            print(f"       Loading agreement flags (for sampling stratification only)...")
            df_agreement = pd.read_csv(agreement_path)
            df = df.merge(df_agreement, on='id', how='left')
            # Add aliases for sampling
            df['similarity'] = df['similarity_embedding']
            df['mci_score'] = df['mci_score_embedding']
            df['high_mci'] = df['high_mci_both']
        else:
            df['similarity'] = df['similarity_heuristic']
            df['mci_score'] = df['mci_score_heuristic']
            df['high_mci'] = df['high_mci_heuristic']
    else:
        print(f"       NOTE: Embedding scores not found; using heuristic only for sampling")
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']
    
    print(f"       Final dataset: {len(df):,} PRs (MCI scores used for sampling only, not shown to annotators)")
    
    # Analyze similarity distribution
    print("\n[1] Analyzing similarity distribution...")
    print(f"       Embedding similarity - Mean: {df['similarity_embedding'].mean():.3f}, "
          f"Median: {df['similarity_embedding'].median():.3f}, "
          f"Std: {df['similarity_embedding'].std():.3f}")
    print(f"       Heuristic similarity - Mean: {df['similarity_heuristic'].mean():.3f}, "
          f"Median: {df['similarity_heuristic'].median():.3f}, "
          f"Std: {df['similarity_heuristic'].std():.3f}")
    
    # Create similarity bins based on embedding similarity (more robust)
    print("\n[2] Creating similarity-based strata...")
    df['sim_bin'] = pd.cut(
        df['similarity_embedding'],
        bins=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
        labels=['very_low', 'low', 'medium', 'high', 'very_high'],
        include_lowest=True
    )
    
    for bin_name in ['very_low', 'low', 'medium', 'high', 'very_high']:
        count = (df['sim_bin'] == bin_name).sum()
        print(f"       {bin_name:12s} [sim range]: {count:,} PRs")
    
    # Identify zero-files PRs
    df['is_zero_files'] = df['files_changed'] == 0
    print(f"       Zero-files PRs: {df['is_zero_files'].sum():,}")
    
    # TWO-STAGE SAMPLING FOR AGENT BALANCE
    print("\n[3] Two-Stage Sampling (Agent Minimum + Proportional)...")
    samples = []
    sampled_ids = set()
    
    # STAGE 1: Guarantee minimum per agent (stratified by similarity)
    print(f"\n    STAGE 1: Guaranteeing {MIN_PER_AGENT} samples per agent (stratified by similarity)")
    
    agents = ['OpenAI_Codex', 'Copilot', 'Devin', 'Cursor', 'Claude_Code']
    
    for agent in agents:
        agent_df = df[df['agent'] == agent].copy()
        print(f"\n      Agent: {AGENT_DISPLAY.get(agent, agent)} ({len(agent_df):,} PRs available)")
        
        if len(agent_df) < MIN_PER_AGENT:
            print(f"        WARNING: Only {len(agent_df)} PRs available, sampling all")
            n_to_sample = len(agent_df)
        else:
            n_to_sample = MIN_PER_AGENT
        
        # Sample stratified by similarity bins
        agent_sample = stratified_sample(
            agent_df,
            n=n_to_sample,
            groupby_cols=['sim_bin', 'task_type'],
            random_state=42 + agents.index(agent)
        )
        
        # Mark sampled IDs
        sampled_ids.update(agent_sample['id'].tolist())
        samples.append(agent_sample)
        
        print(f"        Sampled: {len(agent_sample)} PRs")
        print(f"        Distribution: {agent_sample['sim_bin'].value_counts().to_dict()}")
    
    print(f"\n    Stage 1 total: {len(sampled_ids)} PRs sampled")
    
    # STAGE 2: Fill remaining slots proportionally (excluding zero-files for now)
    remaining_needed = REMAINING_SLOTS
    print(f"\n    STAGE 2: Filling {remaining_needed} remaining slots proportionally")
    
    # Exclude already sampled PRs and zero-files PRs
    available_df = df[~df['id'].isin(sampled_ids) & ~df['is_zero_files']].copy()
    
    if len(available_df) > 0 and remaining_needed > 0:
        proportional_sample = stratified_sample(
            available_df,
            n=min(remaining_needed, len(available_df)),
            groupby_cols=['agent', 'sim_bin', 'task_type'],
            random_state=50
        )
        sampled_ids.update(proportional_sample['id'].tolist())
        samples.append(proportional_sample)
        print(f"        Sampled: {len(proportional_sample)} additional PRs")
    
    # STAGE 3: Sample zero-files PRs (special failure mode)
    print(f"\n    STAGE 3: Sampling {N_ZERO_FILES} zero-files PRs (special failure mode)")
    zero_files_df = df[df['is_zero_files'] & ~df['id'].isin(sampled_ids)]
    
    if len(zero_files_df) > 0:
        zero_sample = stratified_sample(
            zero_files_df,
            n=min(N_ZERO_FILES, len(zero_files_df)),
            groupby_cols=['agent', 'task_type'],
            random_state=47
        )
        zero_sample['sample_category'] = 'zero_files'
        sampled_ids.update(zero_sample['id'].tolist())
        samples.append(zero_sample)
        print(f"        Sampled: {len(zero_sample)} zero-files PRs")
    else:
        print(f"        WARNING: No zero-files PRs available")
    
    # Combine all samples
    validation_sample = pd.concat(samples, ignore_index=True)
    
    # Assign sample categories based on similarity bins (if not already assigned)
    # First, ensure the column exists
    if 'sample_category' not in validation_sample.columns:
        validation_sample['sample_category'] = ''
    
    # Map sim_bin to sample_category for all non-zero-files PRs
    category_map = {
        'very_low': 'very_low_sim',
        'low': 'low_sim',
        'medium': 'medium_sim',
        'high': 'high_sim',
        'very_high': 'very_high_sim'
    }
    
    # Fill in categories for PRs that don't have one yet (i.e., not zero_files)
    mask = (validation_sample['sample_category'] == '') | (validation_sample['sample_category'].isna())
    validation_sample.loc[mask, 'sample_category'] = validation_sample.loc[mask, 'sim_bin'].map(category_map)
    
    # Double-check zero_files PRs are correctly labeled
    validation_sample.loc[validation_sample['is_zero_files'], 'sample_category'] = 'zero_files'
    
    print(f"\n       Total validation sample: {len(validation_sample)}")
    
    # Print distribution
    print("\n    Distribution by agent:")
    for agent, count in validation_sample['agent'].value_counts().items():
        print(f"      {AGENT_DISPLAY.get(agent, agent)}: {count}")
    
    print("\n    Distribution by task type:")
    for task, count in validation_sample['task_type'].value_counts().items():
        print(f"      {TASK_DISPLAY.get(task, task)}: {count}")
    
    print("\n    Distribution by category:")
    for cat, count in validation_sample['sample_category'].value_counts().items():
        print(f"      {cat}: {count}")
    
    # Prepare annotation template
    print("\n[3] Creating annotation template...")

    # Join heavy patch + file path content from separate parquet (only for sampled PRs)
    patch_path = DATA_DIR / 'prepared_pr_patches.parquet'
    if patch_path.exists():
        print(f"       Loading patch data from: {patch_path}")
        patch_df = pd.read_parquet(patch_path)
        # Expect columns: id, file_paths, patch
        expected_cols = {'id', 'file_paths', 'patch'}
        missing = expected_cols - set(patch_df.columns)
        if missing:
            print(f"       WARNING: patch parquet missing columns {missing}; available={list(patch_df.columns)}")
        # Use suffixes to avoid _x/_y surprises and then coalesce
        validation_sample = validation_sample.merge(
            patch_df[['id', 'file_paths', 'patch']],
            on='id',
            how='left',
            suffixes=('', '_patch')
        )
        # Coalesce file_paths if the merge created a suffix
        if 'file_paths_patch' in validation_sample.columns:
            validation_sample['file_paths'] = validation_sample['file_paths'].fillna(validation_sample['file_paths_patch'])
            validation_sample = validation_sample.drop(columns=['file_paths_patch'])
    else:
        print("       WARNING: prepared_pr_patches.parquet not found; 'file_paths'/'patch' columns will be empty")
        validation_sample['file_paths'] = ""
        validation_sample['patch'] = ""

    annotation_df = validation_sample[[
        'id', 'number', 'agent', 'task_type', 'title', 'body',
        'additions', 'deletions', 'total_churn', 'files_changed',
        'files_src_count', 'files_test_count', 'files_docs_count', 'files_config_count',
        'file_exts_top5',  # Include file type distribution
        'file_paths', 'patch',  # Include BOTH file paths AND full patches
        'patch_representation',
        'similarity_heuristic', 'similarity_embedding',
        'high_mci_heuristic', 'high_mci_embedding', 'high_mci_both',
        'sample_category', 'html_url'
    ]].copy()
    
    # Add display names
    annotation_df['agent_display'] = annotation_df['agent'].map(AGENT_DISPLAY)
    annotation_df['task_display'] = annotation_df['task_type'].map(TASK_DISPLAY)
    
    # Prepare text fields (NO truncation; annotators get full PR text)
    annotation_df['title_full'] = annotation_df['title'].fillna('').astype(str)
    annotation_df['body_full'] = annotation_df['body'].fillna('').astype(str)
    # FULL file paths (no truncation) - annotators need complete list
    annotation_df['files_all'] = annotation_df['file_paths'].fillna('').astype(str)
    # FULL patch sample (no truncation) - annotators need to see actual code changes
    annotation_df['patch_sample_full'] = annotation_df['patch'].fillna('').astype(str)
    
    # Add annotation columns with helpful placeholders
    print("       Adding annotation placeholders...")
    zero_files_count = 0
    
    for idx, row in annotation_df.iterrows():
        is_zero_files = (row['files_changed'] == 0)
        
        if is_zero_files:
            # Zero-files PRs are pre-filled as definitionally misaligned
            annotation_df.at[idx, 'annotator1_label'] = 'misaligned'
            annotation_df.at[idx, 'annotator1_notes'] = 'Zero-files PR - description claims changes but no files modified'
            annotation_df.at[idx, 'annotator1_confidence'] = 'high'
            
            annotation_df.at[idx, 'annotator2_label'] = 'misaligned'
            annotation_df.at[idx, 'annotator2_notes'] = 'Zero-files PR - description claims changes but no files modified'
            annotation_df.at[idx, 'annotator2_confidence'] = 'high'
            
            annotation_df.at[idx, 'consensus_label'] = 'misaligned'
            annotation_df.at[idx, 'consensus_notes'] = 'Definitionally misaligned'
            zero_files_count += 1
        else:
            # Regular PRs - add placeholders to guide annotators
            annotation_df.at[idx, 'annotator1_label'] = '[aligned OR partial OR misaligned]'
            annotation_df.at[idx, 'annotator1_notes'] = '[Brief reason]'
            annotation_df.at[idx, 'annotator1_confidence'] = '[high OR medium OR low]'
            
            annotation_df.at[idx, 'annotator2_label'] = '[aligned OR partial OR misaligned]'
            annotation_df.at[idx, 'annotator2_notes'] = '[Brief reason]'
            annotation_df.at[idx, 'annotator2_confidence'] = '[high OR medium OR low]'
            
            annotation_df.at[idx, 'consensus_label'] = '[Fill ONLY if disagreement]'
            annotation_df.at[idx, 'consensus_notes'] = '[Final reasoning]'
    
    print(f"       Zero-files PRs (pre-filled): {zero_files_count}")
    print(f"       Regular PRs (need annotation): {len(annotation_df) - zero_files_count}")
    
    # Create folders for markdown annotation files
    print("\n[4] Creating individual markdown files for annotation...")
    unannotated_dir = VALIDATION_DIR / 'unannotated'
    annotated_dir = VALIDATION_DIR / 'annotated'
    unannotated_dir.mkdir(parents=True, exist_ok=True)
    annotated_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate one markdown file per PR
    for idx, row in annotation_df.iterrows():
        pr_id = row['id']
        pr_number = row['number']
        is_zero_files = (row['files_changed'] == 0)
        
        # Create markdown content: PR context first, annotation fields after review
        md_content = f"""# PR Annotation: {pr_id}

## 📊 PR Metadata

- **PR ID:** {pr_id}
- **PR Number:** #{pr_number}
- **Agent:** {row['agent_display']}
- **Task Type:** {row['task_display']}
- **GitHub URL:** {row['html_url']}

## 📈 Code Change Statistics

- **Files Changed:** {int(row['files_changed'])}
  - Source files: {int(row['files_src_count'])}
  - Test files: {int(row['files_test_count'])}
  - Doc files: {int(row['files_docs_count'])}
  - Config files: {int(row['files_config_count'])}
- **Lines:** +{int(row['additions'])} / -{int(row['deletions'])} (total churn: {int(row['total_churn'])})
- **File types:** {row.get('file_exts_top5', 'N/A')}

---

## 📝 PR Title

```
{row['title_full']}
```

## 📄 PR Description (Body)

```
{row['body_full']}
```

---

## 📁 Files Changed

{row['files_all']}

---

## 🔧 Code Patches (Full Diffs)

{row['patch_sample_full']}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** {row.get('annotator1_label', '[aligned OR partial OR misaligned]')}

**Confidence (high / medium / low):** {row.get('annotator1_confidence', '[high OR medium OR low]')}

**Notes (brief reason):** {row.get('annotator1_notes', '[Brief reason]')}

---

### Annotator 2

**Label (aligned / partial / misaligned):** {row.get('annotator2_label', '[aligned OR partial OR misaligned]')}

**Confidence (high / medium / low):** {row.get('annotator2_confidence', '[high OR medium OR low]')}

**Notes (brief reason):** {row.get('annotator2_notes', '[Brief reason]')}

---

### Consensus (after discussion)

**Consensus Label:** {row.get('consensus_label', '[Fill ONLY if disagreement]')}

**Consensus Notes:** {row.get('consensus_notes', '[Final reasoning]')}

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
"""
        
        # Write to file
        filename = f"pr_{pr_id}_{row['agent']}_{row['task_type']}.md"
        filepath = unannotated_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)
    
    print(f"       Created {len(annotation_df)} markdown files in: {unannotated_dir}")
    
    # Also save full validation sample (with all original columns) for analysis
    full_sample_path = VALIDATION_DIR / 'validation_sample_full.csv'
    validation_sample.to_csv(full_sample_path, index=False)
    print(f"       Saved full sample metadata to: {full_sample_path}")
    
    # Create summary metadata
    print("\n[5] Creating validation metadata...")
    metadata = {
        'sampling_strategy': 'threshold_agnostic_similarity_bins',
        'total_sample_size': len(validation_sample),
        'sample_categories': validation_sample['sample_category'].value_counts().to_dict(),
        'agents': validation_sample['agent'].value_counts().to_dict(),
        'task_types': validation_sample['task_type'].value_counts().to_dict(),
        'similarity_distribution': {
            'embedding_mean': float(validation_sample['similarity_embedding'].mean()),
            'embedding_median': float(validation_sample['similarity_embedding'].median()),
            'heuristic_mean': float(validation_sample['similarity_heuristic'].mean()),
            'heuristic_median': float(validation_sample['similarity_heuristic'].median()),
        },
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'annotation_format': 'individual_markdown_files',
        'unannotated_folder': str(unannotated_dir),
        'annotated_folder': str(annotated_dir),
        'instructions': 'Annotators: 1) Open a .md file from unannotated/, 2) Fill ANNOTATION SECTION at top, 3) Move to annotated/'
    }
    
    import json
    metadata_path = VALIDATION_DIR / 'validation_sample_metadata.json'
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)
    print(f"       Saved metadata to: {metadata_path}")
    
    # Summary
    print("\n" + "=" * 70)
    print("  Annotation Preparation Complete!")
    print("=" * 70)
    print(f"\n  Markdown files created: {len(annotation_df)}")
    print(f"  Location: {unannotated_dir}")
    print(f"  Pre-filled (zero-files): {zero_files_count}")
    print(f"  Need annotation: {len(annotation_df) - zero_files_count}")
    print(f"\n  📋 Annotation Instructions:")
    print(f"  1. Open a .md file from: validation/unannotated/")
    print(f"  2. Fill the ANNOTATION SECTION at the top (name, label, confidence, notes)")
    print(f"  3. Move completed file to: validation/annotated/")
    print(f"  4. After all annotations done, run: python code/09_collect_annotations.py")
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return validation_sample


if __name__ == "__main__":
    sample = main()

