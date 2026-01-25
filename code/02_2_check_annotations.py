"""Quick script to check annotation quality"""
import pandas as pd
from pathlib import Path

VALIDATION_DIR = Path("./validation")
DATA_DIR = Path("./data")
df = pd.read_csv(DATA_DIR / 'manual_annotations_validation.csv')

# Try to load validation sample to get GitHub URLs
validation_full_path = VALIDATION_DIR / "validation_sample_full.csv"
if validation_full_path.exists():
    df_validation = pd.read_csv(validation_full_path)
    # Merge to get html_url if available
    if 'html_url' in df_validation.columns:
        df = df.merge(df_validation[['id', 'html_url']], 
                     left_on='pr_id', right_on='id', how='left')

print("=" * 70)
print("ANNOTATION QUALITY CHECK")
print("=" * 70)
print(f"\nTotal annotated PRs: {len(df)}")

# Check for missing labels
print("\n" + "=" * 70)
print("1. MISSING LABELS")
print("=" * 70)
print(f"Missing annotator1_label: {df['annotator1_label'].isna().sum()}")
print(f"Missing annotator2_label: {df['annotator2_label'].isna().sum()}")
print(f"Missing consensus_label: {df['consensus_label'].isna().sum()}")

# Check for placeholder values
print("\n" + "=" * 70)
print("2. PLACEHOLDER VALUES (not replaced)")
print("=" * 70)
placeholders = [
    '[aligned OR partial OR misaligned]',
    '[Fill ONLY if disagreement]',
    'aligned OR partial OR misaligned',
    '[high OR medium OR low]',
    '[Brief reason]',
    '[Final reasoning]'
]

for col in df.columns:
    if 'label' in col.lower() or 'confidence' in col.lower() or 'notes' in col.lower():
        for p in placeholders:
            matches = df[col].astype(str).str.contains(p, case=False, na=False, regex=False)
            if matches.any():
                print(f"  {col} contains placeholder \"{p}\": {matches.sum()} rows")
                if matches.sum() <= 5:  # Show details if few matches
                    print(f"    PR IDs: {df.loc[matches, 'pr_id'].tolist()}")

# Check for invalid label values
print("\n" + "=" * 70)
print("3. INVALID LABEL VALUES")
print("=" * 70)
valid_labels = ['aligned', 'partial', 'misaligned']
valid_confidence = ['high', 'medium', 'low']

for col in ['annotator1_label', 'annotator2_label', 'consensus_label']:
    if col in df.columns:
        invalid = df[~df[col].isin(valid_labels) & df[col].notna()]
        if len(invalid) > 0:
            print(f"\n{col} - Invalid values found ({len(invalid)} PRs):")
            print(f"  PR IDs: {invalid['pr_id'].tolist()}")
            if 'filename' in invalid.columns:
                print(f"  Filenames:")
                for filename in invalid['filename'].tolist():
                    print(f"    {filename}")
        else:
            print(f"{col}: OK - All valid")

for col in ['annotator1_confidence', 'annotator2_confidence']:
    if col in df.columns:
        invalid = df[~df[col].isin(valid_confidence) & df[col].notna()]
        if len(invalid) > 0:
            print(f"\n{col} - Invalid values found:")
            print(invalid[[col, 'pr_id']].to_string())
        else:
            print(f"{col}: OK - All valid")

# Check for missing confidence
print("\n" + "=" * 70)
print("4. MISSING CONFIDENCE LEVELS")
print("=" * 70)
for col in ['annotator1_confidence', 'annotator2_confidence']:
    if col in df.columns:
        missing = df[col].isna().sum()
        print(f"{col} missing: {missing}")
        if missing > 0:
            print(f"  PR IDs with missing {col}: {df.loc[df[col].isna(), 'pr_id'].tolist()}")

# Check for empty notes (optional, but good to know)
print("\n" + "=" * 70)
print("5. EMPTY NOTES (optional check)")
print("=" * 70)
for col in ['annotator1_notes', 'annotator2_notes', 'consensus_notes']:
    if col in df.columns:
        empty = (df[col].isna() | (df[col].astype(str).str.strip() == '')).sum()
        print(f"{col} empty: {empty}")

# Check for agreement issues
print("\n" + "=" * 70)
print("6. ANNOTATOR AGREEMENT CHECK")
print("=" * 70)
agreement = (df['annotator1_label'] == df['annotator2_label']).sum()
disagreement = len(df) - agreement
print(f"Agreement: {agreement}/{len(df)} ({agreement/len(df)*100:.1f}%)")
print(f"Disagreement: {disagreement}/{len(df)} ({disagreement/len(df)*100:.1f}%)")

if disagreement > 0:
    print("\nDisagreements (where consensus should be filled):")
    disagree_df = df[df['annotator1_label'] != df['annotator2_label']]
    print(f"  Total disagreements: {len(disagree_df)}")
    print(f"  Consensus label filled: {disagree_df['consensus_label'].notna().sum()}")
    print(f"  Consensus label missing: {disagree_df['consensus_label'].isna().sum()}")
    
    if disagree_df['consensus_label'].isna().any():
        print(f"\n  WARNING: PRs with disagreement but missing consensus:")
        missing_consensus = disagree_df[disagree_df['consensus_label'].isna()]
        print(f"    PR IDs: {missing_consensus['pr_id'].tolist()}")

# Summary
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
issues = []
if df['annotator1_label'].isna().any():
    issues.append(f"Missing annotator1_label: {df['annotator1_label'].isna().sum()}")
if df['annotator2_label'].isna().any():
    issues.append(f"Missing annotator2_label: {df['annotator2_label'].isna().sum()}")
if df['consensus_label'].isna().any():
    issues.append(f"Missing consensus_label: {df['consensus_label'].isna().sum()}")

for col in df.columns:
    if 'label' in col.lower() or 'confidence' in col.lower():
        for p in placeholders:
            if df[col].astype(str).str.contains(p, case=False, na=False, regex=False).any():
                issues.append(f"Placeholder values in {col}")

if issues:
    print("WARNING: ISSUES FOUND:")
    for issue in issues:
        print(f"  - {issue}")
else:
    print("OK - No issues found! All annotations are complete and valid.")

