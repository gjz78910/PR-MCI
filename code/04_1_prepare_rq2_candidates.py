"""
Step 10: Prepare RQ2 Candidates
Extract PRs labeled as partial or misaligned from manual annotations for RQ2 taxonomy analysis.
Also generates markdown files for all 406 high-MCI PRs, excluding those already annotated.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime
import warnings
import re

warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURATION
# ==========================================

VALIDATION_DIR = Path("./validation")
DATA_DIR = Path("./data")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = RESULTS_DIR / "rq2_candidates.csv"

ANNOTATED_DIR = VALIDATION_DIR / 'annotated'
UNANNOTATED_DIR = VALIDATION_DIR / 'unannotated'
ANNOTATED_DIR.mkdir(parents=True, exist_ok=True)
UNANNOTATED_DIR.mkdir(parents=True, exist_ok=True)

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

# Taxonomy categories
TAXONOMY_CATEGORIES = [
    'Scope Understated',
    'Other/Mixed',
    'Placeholder/Incomplete Description',
    'Phantom Changes',
    'Task Type Mismatch',
    'Scope Overstated',
    'Incorrect Claims',
    'Stale/Unrelated Description'
]

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 10: Prepare RQ2 Candidates")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load annotations
    DATA_DIR = Path("./data")
    annotations_path = DATA_DIR / 'manual_annotations_validation.csv'
    print(f"\n[1] Loading annotations from: {annotations_path}")
    
    if not annotations_path.exists():
        print(f"ERROR: {annotations_path} not found!")
        print("       Please run 09_collect_annotations.py first.")
        return None
    
    df_annotations = pd.read_csv(annotations_path)
    print(f"       Loaded {len(df_annotations):,} annotated PRs")
    
    # Filter to partial or misaligned PRs
    print(f"\n[2] Filtering to partial/misaligned PRs...")
    df_filtered = df_annotations[
        df_annotations['consensus_label'].isin(['partial', 'misaligned'])
    ].copy()
    print(f"       Found {len(df_filtered):,} partial/misaligned PRs")
    
    if len(df_filtered) == 0:
        print("ERROR: No partial/misaligned PRs found!")
        return None
    
    # Load PR data to get patch_representation, title, body
    print(f"\n[3] Loading PR data from: {DATA_DIR / 'prepared_pr_data.csv'}")
    pr_data_path = DATA_DIR / 'prepared_pr_data.csv'
    
    if not pr_data_path.exists():
        print(f"ERROR: {pr_data_path} not found!")
        print("       Please run 01_prepare_data.py first.")
        return None
    
    df_pr_data = pd.read_csv(pr_data_path)
    print(f"       Loaded {len(df_pr_data):,} PRs")
    
    # Merge annotations with PR data to get agent, task_type, title, body, and patch_representation
    # Note: annotations_collected.csv may not have agent, task_type, title if validation_sample_full.csv didn't exist
    print(f"\n[4] Merging annotation data with PR data...")
    
    # Start with filtered annotations
    df_merged = df_filtered.copy()
    
    # Merge all needed columns from PR data (agent, task_type, title, body, patch_representation)
    pr_data_to_merge = df_pr_data[['id', 'agent', 'task_type', 'title', 'body', 'patch_representation']].copy()
    df_merged = df_merged.merge(
        pr_data_to_merge,
        left_on='pr_id',
        right_on='id',
        how='left',
        suffixes=('', '_from_pr')
    )
    
    # Use PR data columns, falling back to annotation columns if they exist
    if 'agent_from_pr' in df_merged.columns:
        df_merged['agent'] = df_merged['agent_from_pr'].fillna(df_merged.get('agent', ''))
        df_merged = df_merged.drop(columns=['agent_from_pr'])
    elif 'agent' not in df_merged.columns:
        df_merged['agent'] = ''
    
    if 'task_type_from_pr' in df_merged.columns:
        df_merged['task_type'] = df_merged['task_type_from_pr'].fillna(df_merged.get('task_type', ''))
        df_merged = df_merged.drop(columns=['task_type_from_pr'])
    elif 'task_type' not in df_merged.columns:
        df_merged['task_type'] = ''
    
    if 'title_from_pr' in df_merged.columns:
        df_merged['title'] = df_merged['title_from_pr'].fillna(df_merged.get('title', ''))
        df_merged = df_merged.drop(columns=['title_from_pr'])
    elif 'title' not in df_merged.columns:
        df_merged['title'] = ''
    
    if 'body_from_pr' in df_merged.columns:
        df_merged['body'] = df_merged['body_from_pr'].fillna(df_merged.get('body', ''))
        df_merged = df_merged.drop(columns=['body_from_pr'])
    elif 'body' not in df_merged.columns:
        df_merged['body'] = ''
    
    if 'patch_representation_from_pr' in df_merged.columns:
        df_merged['patch_representation'] = df_merged['patch_representation_from_pr'].fillna(df_merged.get('patch_representation', ''))
        df_merged = df_merged.drop(columns=['patch_representation_from_pr'])
    elif 'patch_representation' not in df_merged.columns:
        df_merged['patch_representation'] = ''
    
    # Clean up duplicate 'id' column if created
    if 'id_from_pr' in df_merged.columns:
        df_merged = df_merged.drop(columns=['id_from_pr'])
    
    # Fill missing values
    df_merged['body'] = df_merged['body'].fillna('')
    df_merged['patch_representation'] = df_merged['patch_representation'].fillna('')
    df_merged['title'] = df_merged['title'].fillna('')
    df_merged['agent'] = df_merged['agent'].fillna('')
    df_merged['task_type'] = df_merged['task_type'].fillna('')
    
    # Check for missing data
    missing_patch = (df_merged['patch_representation'] == '').sum()
    if missing_patch > 0:
        print(f"       WARNING: {missing_patch} PRs missing patch_representation")
    
    # Check for PRs not in prepared dataset
    missing_in_prepared = df_merged['agent'].isna().sum() + (df_merged['agent'] == '').sum()
    if missing_in_prepared > 0:
        print(f"       WARNING: {missing_in_prepared} PRs not found in prepared dataset (will be excluded)")
        df_merged = df_merged[df_merged['agent'].notna() & (df_merged['agent'] != '')].copy()
        print(f"       Kept {len(df_merged)} PRs that are in prepared dataset")
    
    # Verify required columns exist
    required_cols = ['pr_id', 'agent', 'task_type', 'title', 'body', 'patch_representation']
    missing_cols = [col for col in required_cols if col not in df_merged.columns]
    if missing_cols:
        print(f"       ERROR: Missing required columns: {missing_cols}")
        print(f"       Available columns: {list(df_merged.columns)}")
        return None
    
    # Combine annotation notes
    # Prefer consensus_notes, fallback to combining annotator notes
    def combine_notes(row):
        consensus = str(row.get('consensus_notes', '')).strip()
        if consensus and consensus != '' and not consensus.startswith('['):
            return consensus
        
        ann1 = str(row.get('annotator1_notes', '')).strip()
        ann2 = str(row.get('annotator2_notes', '')).strip()
        
        notes = []
        if ann1 and ann1 != '' and not ann1.startswith('['):
            notes.append(f"Annotator 1: {ann1}")
        if ann2 and ann2 != '' and not ann2.startswith('['):
            notes.append(f"Annotator 2: {ann2}")
        
        return ' | '.join(notes) if notes else ''
    
    df_merged['annotator_notes'] = df_merged.apply(combine_notes, axis=1)
    
    # Build output dataframe with required columns
    print(f"\n[5] Building output dataframe...")
    df_output = pd.DataFrame({
        'pr_id': df_merged['pr_id'],
        'agent': df_merged['agent'],
        'task_type': df_merged['task_type'],
        'title': df_merged['title'].fillna(''),
        'body': df_merged['body'].fillna(''),
        'patch_representation': df_merged['patch_representation'].fillna(''),
        'annotator_notes': df_merged['annotator_notes'],
        'manual_label': df_merged['consensus_label'],  # partial or misaligned
        'failure_type': '',  # Empty column for later
        'failure_evidence': ''  # Empty column for later
    })
    
    # Save
    print(f"\n[6] Saving to: {OUTPUT_PATH}")
    df_output.to_csv(OUTPUT_PATH, index=False)
    print(f"       Saved {len(df_output):,} RQ2 candidate PRs")
    
    # Summary
    print(f"\n[7] Summary:")
    print(f"       Total candidates: {len(df_output):,}")
    print(f"\n       By label:")
    for label, count in df_output['manual_label'].value_counts().items():
        print(f"         {label}: {count}")
    
    print(f"\n       By agent:")
    for agent, count in df_output['agent'].value_counts().items():
        print(f"         {agent}: {count}")
    
    print(f"\n       By task type:")
    for task, count in df_output['task_type'].value_counts().items():
        print(f"         {task}: {count}")
    
    print(f"\n       Columns: {list(df_output.columns)}")
    
    print("\n" + "=" * 70)
    print("  RQ2 Candidates Preparation Complete!")
    print("=" * 70)
    print(f"\n  Output: {OUTPUT_PATH}")
    print(f"  Next step: Manually categorize PRs using failure_type and failure_evidence columns")
    
    # --------------------------------------
    # Additional: Generate markdown files for all 406 high-MCI PRs
    # --------------------------------------
    print("\n" + "=" * 70)
    print("  Generating Markdown Files for All High-MCI PRs")
    print("=" * 70)
    
    # Load all high-MCI PRs
    print(f"\n[8] Loading all high-MCI PRs...")
    mci_scores_path = DATA_DIR / 'mci_scores_heuristic.csv'
    if not mci_scores_path.exists():
        print(f"       WARNING: {mci_scores_path} not found! Skipping markdown generation.")
    else:
        df_mci = pd.read_csv(mci_scores_path)
        df_high_mci = df_mci[df_mci['high_mci_heuristic'] == True].copy()
        print(f"       Found {len(df_high_mci):,} high-MCI PRs")
        
        # Load PR details
        pr_data_path = DATA_DIR / 'prepared_pr_data.csv'
        if pr_data_path.exists():
            df_pr_full = pd.read_csv(pr_data_path)
            df_high_mci = df_high_mci.merge(df_pr_full, on='id', how='inner')
            print(f"       Merged with PR details: {len(df_high_mci):,} PRs")
            
            # Check which PRs are already annotated (have markdown files in annotated folder)
            print(f"\n[9] Checking for already annotated PRs...")
            annotated_files = list(ANNOTATED_DIR.glob('pr_*.md'))
            annotated_pr_ids = set()
            for filepath in annotated_files:
                # Extract PR ID from filename: pr_{pr_id}_{agent}_{task_type}.md
                match = re.search(r'pr_(\d+)_', filepath.name)
                if match:
                    annotated_pr_ids.add(int(match.group(1)))
            
            print(f"       Found {len(annotated_pr_ids):,} already annotated PRs in {ANNOTATED_DIR}")
            
            # Filter to unannotated PRs
            df_unannotated = df_high_mci[~df_high_mci['id'].isin(annotated_pr_ids)].copy()
            print(f"       Remaining to annotate: {len(df_unannotated):,} PRs")
            
            if len(df_unannotated) > 0:
                # Load patch data if available
                patch_path = DATA_DIR / 'prepared_pr_patches.parquet'
                if patch_path.exists():
                    print(f"\n[10] Loading patch data...")
                    patch_df = pd.read_parquet(patch_path)
                    df_unannotated = df_unannotated.merge(
                        patch_df[['id', 'file_paths', 'patch']],
                        on='id',
                        how='left',
                        suffixes=('', '_patch')
                    )
                    if 'file_paths_patch' in df_unannotated.columns:
                        df_unannotated['file_paths'] = df_unannotated['file_paths'].fillna(df_unannotated['file_paths_patch'])
                        df_unannotated = df_unannotated.drop(columns=['file_paths_patch'])
                else:
                    df_unannotated['file_paths'] = ""
                    df_unannotated['patch'] = ""
                
                # Format data
                df_unannotated['agent_display'] = df_unannotated['agent'].map(AGENT_DISPLAY).fillna(df_unannotated['agent'])
                df_unannotated['task_display'] = df_unannotated['task_type'].map(TASK_DISPLAY).fillna(df_unannotated['task_type'])
                df_unannotated['title_full'] = df_unannotated['title'].fillna('').astype(str)
                df_unannotated['body_full'] = df_unannotated['body'].fillna('').astype(str)
                df_unannotated['files_all'] = df_unannotated.get('file_paths', pd.Series('')).fillna('').astype(str)
                df_unannotated['patch_full'] = df_unannotated.get('patch', pd.Series('')).fillna('').astype(str)
                
                # If patch is empty, use patch_representation as fallback
                mask_empty_patch = (df_unannotated['patch_full'] == '') | (df_unannotated['patch_full'].isna())
                if 'patch_representation' in df_unannotated.columns:
                    df_unannotated.loc[mask_empty_patch, 'patch_full'] = df_unannotated.loc[mask_empty_patch, 'patch_representation'].fillna('')
                
                # Fill missing values
                for col in ['html_url', 'number', 'files_changed', 'files_src_count', 'files_test_count', 
                           'files_docs_count', 'files_config_count', 'additions', 'deletions', 'total_churn']:
                    if col in df_unannotated.columns:
                        if col == 'html_url':
                            df_unannotated[col] = df_unannotated[col].fillna('')
                        elif col == 'number':
                            df_unannotated[col] = df_unannotated[col].fillna(0).astype(int)
                        else:
                            df_unannotated[col] = df_unannotated[col].fillna(0).astype(int)
                
                df_unannotated['similarity_heuristic'] = df_unannotated['similarity_heuristic'].fillna(0.0)
                
                # Get file extensions
                if 'file_exts_top5' in df_unannotated.columns:
                    df_unannotated['file_exts_display'] = df_unannotated['file_exts_top5'].fillna('N/A')
                else:
                    df_unannotated['file_exts_display'] = 'N/A'
                
                # Generate markdown files
                print(f"\n[11] Generating markdown files in: {UNANNOTATED_DIR}")
                files_created = 0
                for idx, row in df_unannotated.iterrows():
                    pr_id = row['id']
                    agent = row['agent']
                    task_type = row['task_type']
                    
                    # Create filename
                    filename = f"pr_{pr_id}_{agent}_{task_type}.md"
                    filepath = UNANNOTATED_DIR / filename
                    
                    # Skip if already exists
                    if filepath.exists():
                        continue
                    
                    # Generate markdown content (same format as validation annotation, plus taxonomy section)
                    md_content = f"""# PR Annotation: {pr_id}

## 📊 PR Metadata

- **PR ID:** {pr_id}
- **PR Number:** #{int(row.get('number', 0))}
- **Agent:** {row['agent_display']}
- **Task Type:** {row['task_display']}
- **GitHub URL:** {row.get('html_url', '')}

## 📈 Code Change Statistics

- **Files Changed:** {int(row.get('files_changed', 0))}
  - Source files: {int(row.get('files_src_count', 0))}
  - Test files: {int(row.get('files_test_count', 0))}
  - Doc files: {int(row.get('files_docs_count', 0))}
  - Config files: {int(row.get('files_config_count', 0))}
- **Lines:** +{int(row.get('additions', 0))} / -{int(row.get('deletions', 0))} (total churn: {int(row.get('total_churn', 0))})
- **File types:** {row.get('file_exts_display', 'N/A')}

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

{row['files_all'] if row['files_all'] else '(File list not available)'}

---

## 🔧 Code Patches (Full Diffs)

{row['patch_full'] if row['patch_full'] else '(Patch data not available)'}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** [aligned OR partial OR misaligned]

**Confidence (high / medium / low):** [high OR medium OR low]

**Notes (brief reason):** [Brief reason]

---

### Annotator 2

**Label (aligned / partial / misaligned):** [aligned OR partial OR misaligned]

**Confidence (high / medium / low):** [high OR medium OR low]

**Notes (brief reason):** [Brief reason]

---

### Consensus (after discussion)

**Consensus Label:** [aligned OR partial OR misaligned]

**Consensus Notes:** [Final reasoning after discussion]

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

[Brief description of how the PR description fails to match the code changes]

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
"""
                    
                    # Write file
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(md_content)
                    
                    files_created += 1
                
                print(f"       Created {files_created:,} new markdown files")
                print(f"       Total high-MCI PRs: {len(df_high_mci):,}")
                print(f"       Already annotated: {len(annotated_pr_ids):,}")
                print(f"       Remaining to annotate: {len(df_unannotated):,}")
                
                print(f"\n       Distribution by agent:")
                for agent, count in df_unannotated['agent'].value_counts().items():
                    agent_display = AGENT_DISPLAY.get(agent, agent)
                    print(f"         {agent_display}: {count}")
                
                print(f"\n       Distribution by task type:")
                for task, count in df_unannotated['task_type'].value_counts().items():
                    task_display = TASK_DISPLAY.get(task, task)
                    print(f"         {task_display}: {count}")
    
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return df_output


if __name__ == "__main__":
    candidates = main()

