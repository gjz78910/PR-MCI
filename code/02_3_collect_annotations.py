"""
Step 9: Collect Annotations from Markdown Files
Reads annotated markdown files from data/manual_annotations/ and compiles them into a CSV.
"""

import pandas as pd
import re
from pathlib import Path
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("./data")
ANNOTATED_DIR = DATA_DIR / "manual_annotations"
OUTPUT_PATH = DATA_DIR / "manual_annotations_validation.csv"
VALIDATION_DIR = Path("./validation")  # Keep for metadata lookup

# ==========================================
# PARSER
# ==========================================

def parse_annotation_md(filepath: Path) -> dict:
    """Parse a single annotation markdown file and extract annotation fields."""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract PR ID from first line (# PR Annotation: {id})
    pr_id_match = re.search(r'# PR Annotation: (\d+)', content)
    pr_id = int(pr_id_match.group(1)) if pr_id_match else None
    
    # Extract Annotator 1 fields
    # Pattern: **Label (aligned / partial / misaligned):** value
    ann1_label_match = re.search(r'### Annotator 1\s+\*\*Label.*?:\*\*\s*(.+?)(?:\n\*\*|$)', content, re.MULTILINE | re.DOTALL)
    ann1_conf_match = re.search(r'### Annotator 1.*?\*\*Confidence.*?:\*\*\s*(.+?)(?:\n\*\*|$)', content, re.MULTILINE | re.DOTALL)
    ann1_notes_match = re.search(r'### Annotator 1.*?\*\*Notes.*?:\*\*\s*(.+?)(?:\n---|\n###|$)', content, re.MULTILINE | re.DOTALL)
    
    # Extract Annotator 2 fields
    ann2_label_match = re.search(r'### Annotator 2\s+\*\*Label.*?:\*\*\s*(.+?)(?:\n\*\*|$)', content, re.MULTILINE | re.DOTALL)
    ann2_conf_match = re.search(r'### Annotator 2.*?\*\*Confidence.*?:\*\*\s*(.+?)(?:\n\*\*|$)', content, re.MULTILINE | re.DOTALL)
    ann2_notes_match = re.search(r'### Annotator 2.*?\*\*Notes.*?:\*\*\s*(.+?)(?:\n---|\n###|$)', content, re.MULTILINE | re.DOTALL)
    
    # Extract Consensus fields
    consensus_label_match = re.search(r'### Consensus.*?\*\*Consensus Label:\*\*\s*(.+?)(?:\n\*\*|$)', content, re.MULTILINE | re.DOTALL)
    consensus_notes_match = re.search(r'### Consensus.*?\*\*Consensus Notes:\*\*\s*(.+?)(?:\n---|\n##|$)', content, re.MULTILINE | re.DOTALL)
    
    # Clean extracted values (remove markdown formatting, strip whitespace)
    def clean_value(match):
        if not match:
            return ''
        text = match.group(1).strip()
        # Remove markdown code blocks if present
        text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
        # Remove any remaining markdown formatting
        text = re.sub(r'\*\*', '', text)
        return text.strip()
    
    return {
        'pr_id': pr_id,
        'filename': filepath.name,
        'annotator1_label': clean_value(ann1_label_match) if ann1_label_match else '',
        'annotator1_confidence': clean_value(ann1_conf_match) if ann1_conf_match else '',
        'annotator1_notes': clean_value(ann1_notes_match) if ann1_notes_match else '',
        'annotator2_label': clean_value(ann2_label_match) if ann2_label_match else '',
        'annotator2_confidence': clean_value(ann2_conf_match) if ann2_conf_match else '',
        'annotator2_notes': clean_value(ann2_notes_match) if ann2_notes_match else '',
        'consensus_label': clean_value(consensus_label_match) if consensus_label_match else '',
        'consensus_notes': clean_value(consensus_notes_match) if consensus_notes_match else '',
    }

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 9: Collect Annotations from Markdown Files")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    print(f"\n[1] Scanning for annotated files in: {ANNOTATED_DIR}")
    
    if not ANNOTATED_DIR.exists():
        print(f"ERROR: Annotated directory not found: {ANNOTATED_DIR}")
        return None
    
    # Find all markdown files
    md_files = list(ANNOTATED_DIR.glob("*.md"))
    print(f"       Found {len(md_files)} annotated markdown files")
    
    if len(md_files) == 0:
        print("\n       No annotations found.")
        return None
    
    # Parse all files
    print(f"\n[2] Parsing annotation files...")
    annotations = []
    errors = []
    
    for filepath in md_files:
        try:
            ann = parse_annotation_md(filepath)
            if ann['pr_id'] is None:
                errors.append(f"{filepath.name}: Could not parse PR ID")
            elif not ann['annotator1_label'] or ann['annotator1_label'].startswith('['):
                errors.append(f"{filepath.name}: Annotator 1 label not filled (still placeholder)")
            elif not ann['annotator2_label'] or ann['annotator2_label'].startswith('['):
                errors.append(f"{filepath.name}: Annotator 2 label not filled (still placeholder)")
            else:
                annotations.append(ann)
        except Exception as e:
            errors.append(f"{filepath.name}: {str(e)}")
    
    print(f"       Successfully parsed: {len(annotations)}")
    if errors:
        print(f"       Errors/Incomplete: {len(errors)}")
        for err in errors[:10]:  # Show first 10 errors
            print(f"         - {err}")
        if len(errors) > 10:
            print(f"         ... and {len(errors) - 10} more")
    
    if len(annotations) == 0:
        print("\nERROR: No valid annotations collected. Check error messages above.")
        return None
    
    # Convert to dataframe
    df_annotations = pd.DataFrame(annotations)
    
    # Load validation sample metadata to merge back PR information
    print(f"\n[3] Merging with PR metadata...")
    validation_full_path = VALIDATION_DIR / "validation_sample_full.csv"
    
    if validation_full_path.exists():
        df_validation = pd.read_csv(validation_full_path)
        df_result = df_annotations.merge(
            df_validation[['id', 'number', 'agent', 'task_type', 'title', 
                          'similarity_heuristic', 'similarity_embedding',
                          'high_mci_heuristic', 'high_mci_embedding', 'html_url']],
            left_on='pr_id',
            right_on='id',
            how='left'
        )
        print(f"       Merged {len(df_result)} annotations with PR metadata")
    else:
        df_result = df_annotations
        print(f"       WARNING: validation_sample_full.csv not found; saving annotations only")
    
    # Save
    print(f"\n[4] Saving collected annotations...")
    df_result.to_csv(OUTPUT_PATH, index=False)
    print(f"       Saved to: {OUTPUT_PATH}")
    
    # Summary
    print(f"\n[5] Annotation Summary:")
    print(f"       Total annotations: {len(df_result)}")
    
    if 'annotator1_label' in df_result.columns:
        print(f"\n       Annotator 1 - By label:")
        for label, count in df_result['annotator1_label'].value_counts().items():
            print(f"         {label}: {count}")
    
    if 'annotator2_label' in df_result.columns:
        print(f"\n       Annotator 2 - By label:")
        for label, count in df_result['annotator2_label'].value_counts().items():
            print(f"         {label}: {count}")
    
    if 'consensus_label' in df_result.columns:
        consensus_filled = df_result['consensus_label'].notna() & (df_result['consensus_label'] != '') & (~df_result['consensus_label'].str.startswith('['))
        print(f"\n       Consensus - By label ({consensus_filled.sum()} filled):")
        consensus_labels = df_result[consensus_filled]['consensus_label'].value_counts()
        for label, count in consensus_labels.items():
            print(f"         {label}: {count}")
        
        # Check agreement
        if 'annotator1_label' in df_result.columns and 'annotator2_label' in df_result.columns:
            agreement = (df_result['annotator1_label'] == df_result['annotator2_label']).sum()
            total = len(df_result)
            print(f"\n       Inter-annotator agreement: {agreement}/{total} ({agreement/total*100:.1f}%)")
    
    # Summary
    print("\n" + "=" * 70)
    print("  Annotation Collection Complete!")
    print("=" * 70)
    print(f"\n  Next step: Run 08_compute_validation_metrics.py to analyze annotations")
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return df_result


if __name__ == "__main__":
    annotations = main()

