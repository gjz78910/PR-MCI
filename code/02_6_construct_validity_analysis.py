"""
Step 2.6: Construct Validity Analysis
Analyze false positives and false negatives to identify what the heuristic method misses.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import json
import warnings

warnings.filterwarnings('ignore')

VALIDATION_DIR = Path("./validation")
RESULTS_DIR = Path("./results")
DATA_DIR = Path("./data")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def main():
    print("=" * 70)
    print("  Construct Validity Analysis")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load validation results
    validation_path = VALIDATION_DIR / 'validation_results.csv'
    print(f"\n[1] Loading validation results from: {validation_path}")
    
    if not validation_path.exists():
        print("ERROR: validation_results.csv not found!")
        print("       Please run 02_4_compute_validation_metrics.py first.")
        return None
    
    df = pd.read_csv(validation_path)
    print(f"       Loaded {len(df):,} annotated PRs")
    
    # Load full PR data for context
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    if features_path.exists():
        df_features = pd.read_csv(features_path)
        df = df.merge(df_features[['id', 'agent', 'task_type', 'title', 'body', 'pr_message', 
                                   'files_src_count', 'files_test_count', 'files_docs_count', 
                                   'files_config_count', 'total_churn', 'patch_representation']], 
                     on='id', how='left')
        print(f"       Merged with PR features")
    
    # Identify false positives and false negatives
    # Using optimal threshold 0.61
    threshold = 0.61
    df['predicted_heuristic_optimal'] = df['similarity_heuristic'].apply(
        lambda x: 'misaligned' if x < threshold else 'aligned'
    )
    
    # False positives: predicted misaligned, actually aligned
    false_positives = df[
        (df['predicted_heuristic_optimal'] == 'misaligned') & 
        (df['binary_label'] == 'aligned')
    ].copy()
    
    # False negatives: predicted aligned, actually misaligned
    false_negatives = df[
        (df['predicted_heuristic_optimal'] == 'aligned') & 
        (df['binary_label'] == 'misaligned')
    ].copy()
    
    print(f"\n[2] Error Analysis")
    print(f"       False Positives: {len(false_positives)}")
    print(f"       False Negatives: {len(false_negatives)}")
    
    # Sample up to 100 of each
    sample_size = 100
    fp_sample = false_positives.sample(n=min(sample_size, len(false_positives)), random_state=42) if len(false_positives) > 0 else pd.DataFrame()
    fn_sample = false_negatives.sample(n=min(sample_size, len(false_negatives)), random_state=42) if len(false_negatives) > 0 else pd.DataFrame()
    
    print(f"       Sampling {len(fp_sample)} false positives and {len(fn_sample)} false negatives for analysis")
    
    # Analyze patterns
    print(f"\n[3] Pattern Analysis")
    
    # False Positive Analysis
    fp_analysis = {
        'total_count': len(false_positives),
        'sampled_count': len(fp_sample),
        'by_agent': false_positives['agent'].value_counts().to_dict() if 'agent' in false_positives.columns else {},
        'by_task_type': false_positives['task_type'].value_counts().to_dict() if 'task_type' in false_positives.columns else {},
        'avg_similarity': float(false_positives['similarity_heuristic'].mean()) if len(false_positives) > 0 else 0.0,
        'patterns': []
    }
    
    # False Negative Analysis
    fn_analysis = {
        'total_count': len(false_negatives),
        'sampled_count': len(fn_sample),
        'by_agent': false_negatives['agent'].value_counts().to_dict() if 'agent' in false_negatives.columns else {},
        'by_task_type': false_negatives['task_type'].value_counts().to_dict() if 'task_type' in false_negatives.columns else {},
        'avg_similarity': float(false_negatives['similarity_heuristic'].mean()) if len(false_negatives) > 0 else 0.0,
        'patterns': []
    }
    
    # Save examples
    if len(fp_sample) > 0:
        fp_examples = fp_sample[[col for col in ['id', 'agent', 'task_type', 'title', 'pr_message', 
                                                  'similarity_heuristic', 'consensus_label', 'consensus_notes',
                                                  'files_src_count', 'files_test_count', 'files_docs_count',
                                                  'total_churn', 'patch_representation'] if col in fp_sample.columns]].copy()
        fp_examples_path = RESULTS_DIR / 'construct_validity_false_positives.csv'
        fp_examples.to_csv(fp_examples_path, index=False)
        print(f"       Saved false positive examples to: {fp_examples_path}")
    
    if len(fn_sample) > 0:
        fn_examples = fn_sample[[col for col in ['id', 'agent', 'task_type', 'title', 'pr_message',
                                                  'similarity_heuristic', 'consensus_label', 'consensus_notes',
                                                  'files_src_count', 'files_test_count', 'files_docs_count',
                                                  'total_churn', 'patch_representation'] if col in fn_sample.columns]].copy()
        fn_examples_path = RESULTS_DIR / 'construct_validity_false_negatives.csv'
        fn_examples.to_csv(fn_examples_path, index=False)
        print(f"       Saved false negative examples to: {fn_examples_path}")
    
    # Save summary
    summary = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'threshold_used': threshold,
        'false_positives': fp_analysis,
        'false_negatives': fn_analysis
    }
    
    summary_path = RESULTS_DIR / 'construct_validity_analysis.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"\n[4] Saved analysis summary to: {summary_path}")
    
    print("\n" + "=" * 70)
    print("  Construct Validity Analysis Complete!")
    print("=" * 70)
    
    return summary

if __name__ == "__main__":
    results = main()

