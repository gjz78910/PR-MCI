"""
Step 8: Compute Validation Metrics
After manual annotation, compute inter-rater agreement, precision, recall, F1,
and determine optimal thresholds for MCI detection.

Note: Embedding method uses Qwen3-Embedding-0.6B (updated from all-mpnet-base-v2).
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

VALIDATION_DIR = Path("./validation")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# VALIDATION METRICS
# ==========================================

def compute_cohens_kappa(annotator1, annotator2):
    """Compute Cohen's kappa for inter-rater agreement"""
    try:
        from sklearn.metrics import cohen_kappa_score
        return cohen_kappa_score(annotator1, annotator2)
    except ImportError:
        print("Warning: sklearn not available, computing kappa manually")
        # Manual Cohen's kappa calculation
        n = len(annotator1)
        observed_agreement = (annotator1 == annotator2).sum() / n
        
        # Expected agreement by chance
        categories = set(annotator1) | set(annotator2)
        expected = 0
        for cat in categories:
            p1 = (annotator1 == cat).sum() / n
            p2 = (annotator2 == cat).sum() / n
            expected += p1 * p2
        
        if expected == 1:
            return 1.0
        
        kappa = (observed_agreement - expected) / (1 - expected)
        return kappa


def compute_classification_metrics(y_true, y_pred):
    """Compute precision, recall, F1"""
    try:
        from sklearn.metrics import precision_recall_fscore_support, confusion_matrix
        
        precision, recall, f1, support = precision_recall_fscore_support(
            y_true, y_pred, average='binary', pos_label='misaligned', zero_division=0
        )
        
        cm = confusion_matrix(y_true, y_pred, labels=['aligned', 'misaligned'])
        
        return {
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'confusion_matrix': cm,
            'support': support
        }
    except ImportError:
        print("Warning: sklearn not available, computing metrics manually")
        # Manual calculation
        tp = ((y_true == 'misaligned') & (y_pred == 'misaligned')).sum()
        fp = ((y_true == 'aligned') & (y_pred == 'misaligned')).sum()
        fn = ((y_true == 'misaligned') & (y_pred == 'aligned')).sum()
        tn = ((y_true == 'aligned') & (y_pred == 'aligned')).sum()
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
        
        cm = np.array([[tn, fp], [fn, tp]])
        
        return {
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'confusion_matrix': cm,
            'support': tp + fn
        }


def find_optimal_threshold(df, similarity_col, manual_labels):
    """Find optimal threshold for similarity score that maximizes F1"""
    # Use an adaptive threshold grid so we can calibrate even when similarities
    # are concentrated in a low range (common with embedding similarities).
    s = pd.to_numeric(df[similarity_col], errors='coerce')
    s_min = float(np.nanmin(s.values)) if np.isfinite(np.nanmin(s.values)) else 0.0
    s_max = float(np.nanmax(s.values)) if np.isfinite(np.nanmax(s.values)) else 1.0

    lo = max(0.0, s_min - 0.05)
    hi = min(1.0, s_max + 0.05)
    step = 0.02 if (hi - lo) <= 0.5 else 0.05
    thresholds = np.arange(lo, hi + 1e-9, step)
    best_threshold = None
    best_f1 = 0
    results = []
    
    for threshold in thresholds:
        # Predict: similarity < threshold → misaligned
        y_pred = df[similarity_col].apply(
            lambda x: 'misaligned' if x < threshold else 'aligned'
        )
        
        metrics = compute_classification_metrics(manual_labels, y_pred)
        
        results.append({
            'threshold': threshold,
            'precision': metrics['precision'],
            'recall': metrics['recall'],
            'f1': metrics['f1']
        })
        
        if metrics['f1'] > best_f1:
            best_f1 = metrics['f1']
            best_threshold = threshold
    
    return best_threshold, pd.DataFrame(results)


# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 8: Compute Validation Metrics")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load annotated data from collected annotations CSV
    DATA_DIR = Path("./data")
    annotations_path = DATA_DIR / 'manual_annotations_validation.csv'
    print(f"\n[0] Loading annotated data from: {annotations_path}")
    
    if not annotations_path.exists():
        print("ERROR: manual_annotations_validation.csv not found!")
        print("       Please run 02_3_collect_annotations.py first to collect annotations from markdown files.")
        return None
    
    df = pd.read_csv(annotations_path)
    print(f"       Loaded {len(df):,} annotated PRs")
    
    # IMPORTANT: Reload fresh MCI scores from latest computation
    # This ensures threshold calibration uses current scores even if 02 was rerun
    print(f"\n       Reloading fresh MCI scores for threshold calibration...")
    DATA_DIR = Path("./data")
    
    # Ensure we have an 'id' column for merging (use 'pr_id' if 'id' doesn't exist)
    if 'id' not in df.columns and 'pr_id' in df.columns:
        df['id'] = df['pr_id']
    
    # Reload heuristic scores
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    if heuristic_path.exists():
        df_heuristic = pd.read_csv(heuristic_path)
        df = df.drop(columns=['similarity_heuristic', 'high_mci_heuristic'], errors='ignore')
        df = df.merge(df_heuristic[['id', 'similarity_heuristic', 'high_mci_heuristic']], 
                     on='id', how='left')
        print(f"         Updated heuristic scores from: {heuristic_path}")
    
    # Reload embedding scores
    embedding_path = DATA_DIR / 'mci_scores_embedding.csv'
    if embedding_path.exists():
        df_embedding = pd.read_csv(embedding_path)
        df = df.drop(columns=['similarity_embedding', 'high_mci_embedding'], errors='ignore')
        df = df.merge(df_embedding[['id', 'similarity_embedding', 'high_mci_embedding']], 
                     on='id', how='left')
        print(f"         Updated embedding scores from: {embedding_path}")
        
        # Reload agreement flags if available
        agreement_path = DATA_DIR / 'mci_scores_agreement.csv'
        if agreement_path.exists():
            df_agreement = pd.read_csv(agreement_path)
            df = df.drop(columns=['high_mci_both', 'high_mci_either'], errors='ignore')
            df = df.merge(df_agreement[['id', 'high_mci_both', 'high_mci_either']], 
                         on='id', how='left')
            print(f"         Updated agreement flags from: {agreement_path}")
    else:
        print(f"         WARNING: Embedding scores not found; using scores from annotations CSV")
    
    # Check if annotations are complete
    if df['consensus_label'].isna().all():
        print("\n" + "=" * 70)
        print("  WARNING: No consensus labels found!")
        print("=" * 70)
        print("\n  It appears manual annotation is not yet complete.")
        print("  Please ensure:")
        print("    1. Two annotators have filled in their labels")
        print("    2. Disagreements have been resolved")
        print("    3. consensus_label column is filled")
        print("\n  Cannot compute validation metrics without manual labels.")
        return None
    
    # Check completeness
    n_annotated = df['consensus_label'].notna().sum()
    print(f"       Annotated PRs: {n_annotated} / {len(df)}")
    
    if n_annotated < len(df):
        print(f"\n       Warning: {len(df) - n_annotated} PRs still missing consensus labels")
        print("       Computing metrics on available data only...")
        df = df[df['consensus_label'].notna()].copy()
    
    # Inter-rater agreement
    print("\n" + "-" * 50)
    print("[1] Inter-Rater Agreement (Cohen's Kappa)")
    print("-" * 50)
    
    # Check if individual annotations exist
    has_individual = df['annotator1_label'].notna().any() and df['annotator2_label'].notna().any()
    
    if has_individual:
        # Filter to PRs with both annotations
        both_annotated = df[
            df['annotator1_label'].notna() & df['annotator2_label'].notna()
        ].copy()
        
        if len(both_annotated) > 0:
            kappa = compute_cohens_kappa(
                both_annotated['annotator1_label'].values,
                both_annotated['annotator2_label'].values
            )
            
            print(f"\n    Cohen's κ = {kappa:.3f}")
            
            if kappa < 0:
                print("    Interpretation: Poor (less than chance)")
            elif kappa < 0.2:
                print("    Interpretation: Slight agreement")
            elif kappa < 0.4:
                print("    Interpretation: Fair agreement")
            elif kappa < 0.6:
                print("    Interpretation: Moderate agreement")
            elif kappa < 0.8:
                print("    Interpretation: Substantial agreement")
            else:
                print("    Interpretation: Almost perfect agreement")
            
            # Agreement rate
            agreement_rate = (both_annotated['annotator1_label'] == both_annotated['annotator2_label']).mean()
            print(f"    Raw agreement rate: {agreement_rate*100:.1f}%")
        else:
            print("\n    Warning: No PRs with both annotator labels found")
            kappa = None
    else:
        print("\n    Individual annotator labels not found, skipping kappa calculation")
        kappa = None
    
    # Convert consensus labels to binary for metric computation
    print("\n" + "-" * 50)
    print("[2] Converting Labels to Binary")
    print("-" * 50)
    
    # Map: aligned/partial → aligned, misaligned → misaligned
    label_map = {
        'aligned': 'aligned',
        'partial': 'aligned',  # Conservative: partial counts as aligned
        'misaligned': 'misaligned'
    }
    
    df['binary_label'] = df['consensus_label'].str.lower().map(label_map)
    
    # Remove any unmapped labels
    df = df[df['binary_label'].notna()].copy()
    
    label_dist = df['binary_label'].value_counts()
    print(f"\n    Label distribution:")
    for label, count in label_dist.items():
        print(f"      {label}: {count} ({count/len(df)*100:.1f}%)")
    
    # Validate heuristic method
    print("\n" + "-" * 50)
    print("[3] Heuristic Method Validation")
    print("-" * 50)
    
    # Current threshold
    current_threshold_h = 0.6
    y_pred_h = df['similarity_heuristic'].apply(
        lambda x: 'misaligned' if x < current_threshold_h else 'aligned'
    )
    
    metrics_h = compute_classification_metrics(df['binary_label'], y_pred_h)
    
    print(f"\n    Current threshold: {current_threshold_h}")
    print(f"    Precision: {metrics_h['precision']:.3f}")
    print(f"    Recall:    {metrics_h['recall']:.3f}")
    print(f"    F1-score:  {metrics_h['f1']:.3f}")
    
    print(f"\n    Confusion Matrix:")
    print(f"                Predicted")
    print(f"                Aligned  Misaligned")
    print(f"    Actual")
    print(f"    Aligned     {metrics_h['confusion_matrix'][0,0]:>7}  {metrics_h['confusion_matrix'][0,1]:>10}")
    print(f"    Misaligned  {metrics_h['confusion_matrix'][1,0]:>7}  {metrics_h['confusion_matrix'][1,1]:>10}")
    
    # Find optimal threshold
    print(f"\n    Finding optimal threshold...")
    optimal_threshold_h, threshold_results_h = find_optimal_threshold(
        df, 'similarity_heuristic', df['binary_label']
    )
    
    print(f"    Optimal threshold: {optimal_threshold_h:.2f} (F1={threshold_results_h[threshold_results_h['threshold']==optimal_threshold_h]['f1'].values[0]:.3f})")
    
    # Validate embedding method
    print("\n" + "-" * 50)
    print("[4] Embedding Method Validation")
    print("-" * 50)
    
    current_threshold_e = 0.6
    y_pred_e = df['similarity_embedding'].apply(
        lambda x: 'misaligned' if x < current_threshold_e else 'aligned'
    )
    
    metrics_e = compute_classification_metrics(df['binary_label'], y_pred_e)
    
    print(f"\n    Current threshold: {current_threshold_e}")
    print(f"    Precision: {metrics_e['precision']:.3f}")
    print(f"    Recall:    {metrics_e['recall']:.3f}")
    print(f"    F1-score:  {metrics_e['f1']:.3f}")
    
    print(f"\n    Confusion Matrix:")
    print(f"                Predicted")
    print(f"                Aligned  Misaligned")
    print(f"    Actual")
    print(f"    Aligned     {metrics_e['confusion_matrix'][0,0]:>7}  {metrics_e['confusion_matrix'][0,1]:>10}")
    print(f"    Misaligned  {metrics_e['confusion_matrix'][1,0]:>7}  {metrics_e['confusion_matrix'][1,1]:>10}")
    
    # Find optimal threshold
    print(f"\n    Finding optimal threshold...")
    optimal_threshold_e, threshold_results_e = find_optimal_threshold(
        df, 'similarity_embedding', df['binary_label']
    )
    
    print(f"    Optimal threshold: {optimal_threshold_e:.2f} (F1={threshold_results_e[threshold_results_e['threshold']==optimal_threshold_e]['f1'].values[0]:.3f})")
    
    # Intersection (both methods agree)
    print("\n" + "-" * 50)
    print("[5] Intersection Method (Both Agree)")
    print("-" * 50)
    
    y_pred_both = ((df['similarity_heuristic'] < optimal_threshold_h) & 
                   (df['similarity_embedding'] < optimal_threshold_e))
    y_pred_both = y_pred_both.apply(lambda x: 'misaligned' if x else 'aligned')
    
    metrics_both = compute_classification_metrics(df['binary_label'], y_pred_both)
    
    print(f"\n    Using optimal thresholds: h={optimal_threshold_h:.2f}, e={optimal_threshold_e:.2f}")
    print(f"    Precision: {metrics_both['precision']:.3f}")
    print(f"    Recall:    {metrics_both['recall']:.3f}")
    print(f"    F1-score:  {metrics_both['f1']:.3f}")
    
    # Save results
    print("\n" + "-" * 50)
    print("[6] Saving Validation Results")
    print("-" * 50)
    
    # Summary report
    summary = {
        'validation_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'n_annotated': len(df),
        'inter_rater_agreement': {
            'cohens_kappa': float(kappa) if kappa is not None else None,
            'raw_agreement_rate': float(agreement_rate) if has_individual and len(both_annotated) > 0 else None
        },
        'label_distribution': label_dist.to_dict(),
        'heuristic_method': {
            'current_threshold': current_threshold_h,
            'current_precision': float(metrics_h['precision']),
            'current_recall': float(metrics_h['recall']),
            'current_f1': float(metrics_h['f1']),
            'optimal_threshold': float(optimal_threshold_h),
            'optimal_f1': float(threshold_results_h[threshold_results_h['threshold']==optimal_threshold_h]['f1'].values[0])
        },
        'embedding_method': {
            'current_threshold': current_threshold_e,
            'current_precision': float(metrics_e['precision']),
            'current_recall': float(metrics_e['recall']),
            'current_f1': float(metrics_e['f1']),
            'optimal_threshold': float(optimal_threshold_e),
            'optimal_f1': float(threshold_results_e[threshold_results_e['threshold']==optimal_threshold_e]['f1'].values[0])
        },
        'intersection_method': {
            'precision': float(metrics_both['precision']),
            'recall': float(metrics_both['recall']),
            'f1': float(metrics_both['f1'])
        }
    }
    
    import json
    summary_path = VALIDATION_DIR / 'validation_metrics.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"\n    Saved summary to: {summary_path}")
    
    # Save threshold search results
    threshold_results_h.to_csv(VALIDATION_DIR / 'threshold_search_heuristic.csv', index=False)
    threshold_results_e.to_csv(VALIDATION_DIR / 'threshold_search_embedding.csv', index=False)
    print(f"    Saved threshold searches to: {VALIDATION_DIR}")
    
    # Save annotated data with predictions
    df['predicted_heuristic'] = y_pred_h
    df['predicted_embedding'] = y_pred_e
    df['predicted_both'] = y_pred_both
    
    output_path = VALIDATION_DIR / 'validation_results.csv'
    df.to_csv(output_path, index=False)
    print(f"    Saved validation results to: {output_path}")
    
    # Final summary
    print("\n" + "=" * 70)
    print("  Validation Metrics Complete!")
    print("=" * 70)
    print(f"\n  Key Results:")
    print(f"    Inter-rater agreement (κ):     {kappa:.3f}" if kappa else "    Inter-rater agreement: N/A")
    print(f"    Heuristic F1 (optimal):        {threshold_results_h[threshold_results_h['threshold']==optimal_threshold_h]['f1'].values[0]:.3f} @ threshold={optimal_threshold_h:.2f}")
    print(f"    Embedding F1 (optimal):        {threshold_results_e[threshold_results_e['threshold']==optimal_threshold_e]['f1'].values[0]:.3f} @ threshold={optimal_threshold_e:.2f}")
    print(f"    Intersection F1 (precision):   {metrics_both['f1']:.3f} (precision={metrics_both['precision']:.3f})")
    
    print(f"\n  Next steps:")
    print(f"    1. Update MCI_THRESHOLD in 02_compute_mci.py with optimal values")
    print(f"    2. Re-run 02_compute_mci.py with updated thresholds")
    print(f"    3. Continue with RQ1-RQ3 analyses")
    
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return summary


if __name__ == "__main__":
    results = main()

