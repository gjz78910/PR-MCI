"""
Step 2.5: K-fold Cross-Validation for Threshold Stability
Performs k-fold cross-validation to assess threshold stability and address circularity concerns.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings
from sklearn.model_selection import KFold
from sklearn.metrics import precision_recall_fscore_support, confusion_matrix

warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURATION
# ==========================================

VALIDATION_DIR = Path("./validation")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

N_FOLDS = 5  # 5-fold cross-validation

# ==========================================
# HELPER FUNCTIONS
# ==========================================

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
    s = pd.to_numeric(df[similarity_col], errors='coerce')
    s_min = float(np.nanmin(s.values)) if np.isfinite(np.nanmin(s.values)) else 0.0
    s_max = float(np.nanmax(s.values)) if np.isfinite(np.nanmax(s.values)) else 1.0
    
    lo = max(0.0, s_min - 0.05)
    hi = min(1.0, s_max + 0.05)
    step = 0.02 if (hi - lo) <= 0.5 else 0.05
    thresholds = np.arange(lo, hi + 1e-9, step)
    best_threshold = None
    best_f1 = 0
    
    for threshold in thresholds:
        y_pred = df[similarity_col].apply(
            lambda x: 'misaligned' if x < threshold else 'aligned'
        )
        
        metrics = compute_classification_metrics(manual_labels, y_pred)
        
        if metrics['f1'] > best_f1:
            best_f1 = metrics['f1']
            best_threshold = threshold
    
    return best_threshold, best_f1


# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  K-fold Cross-Validation for Threshold Stability")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load validation data (try validation_results.csv first, fallback to validation_sample_full.csv)
    validation_results_path = VALIDATION_DIR / 'validation_results.csv'
    validation_full_path = VALIDATION_DIR / 'validation_sample_full.csv'
    
    if validation_results_path.exists():
        print(f"\n[1] Loading validation data from: {validation_results_path}")
        df = pd.read_csv(validation_results_path)
        print(f"       Loaded {len(df):,} annotated PRs")
        # Ensure we have 'id' column (might be 'pr_id' or 'id')
        if 'id' not in df.columns and 'pr_id' in df.columns:
            df['id'] = df['pr_id']
    elif validation_full_path.exists():
        print(f"\n[1] Loading validation data from: {validation_full_path}")
        df = pd.read_csv(validation_full_path)
        print(f"       Loaded {len(df):,} annotated PRs")
        
        # Load MCI scores
        mci_path = Path("./data/mci_scores_heuristic.csv")
        if not mci_path.exists():
            print(f"ERROR: {mci_path} not found!")
            print("       Please run 02_compute_mci.py first.")
            return None
        
        print(f"\n[2] Loading MCI scores from: {mci_path}")
        df_mci = pd.read_csv(mci_path)
        df = df.merge(df_mci[['id', 'similarity_heuristic']], left_on='id', right_on='id', how='left')
        print(f"       Merged MCI scores for {df['similarity_heuristic'].notna().sum():,} PRs")
    else:
        print(f"ERROR: Neither {validation_results_path} nor {validation_full_path} found!")
        print("       Please run 02_4_compute_validation_metrics.py first.")
        return None
    
    # If using validation_results.csv, MCI scores are already included
    if validation_results_path.exists() and 'similarity_heuristic' not in df.columns:
        # Fallback: load MCI scores separately
        mci_path = Path("./data/mci_scores_heuristic.csv")
        if mci_path.exists():
            print(f"\n[2] Loading MCI scores from: {mci_path}")
            df_mci = pd.read_csv(mci_path)
            df = df.merge(df_mci[['id', 'similarity_heuristic']], on='id', how='left')
            print(f"       Merged MCI scores for {df['similarity_heuristic'].notna().sum():,} PRs")
    
    # Prepare binary labels (aligned/partial -> aligned, misaligned -> misaligned)
    df['binary_label'] = df.apply(
        lambda row: 'aligned' if row.get('consensus_label', '') in ['aligned', 'partial'] else 'misaligned',
        axis=1
    )
    
    # Remove rows with missing similarity scores
    df = df[df['similarity_heuristic'].notna()].copy()
    print(f"       PRs with both annotations and MCI scores: {len(df):,}")
    
    # Perform k-fold cross-validation
    print(f"\n[3] Performing {N_FOLDS}-fold cross-validation...")
    kf = KFold(n_splits=N_FOLDS, shuffle=True, random_state=42)
    
    fold_results = []
    thresholds_per_fold = []
    
    for fold_idx, (train_idx, test_idx) in enumerate(kf.split(df), 1):
        print(f"\n       Fold {fold_idx}/{N_FOLDS}:")
        
        df_train = df.iloc[train_idx].copy()
        df_test = df.iloc[test_idx].copy()
        
        # Find optimal threshold on training set
        optimal_threshold, optimal_f1_train = find_optimal_threshold(
            df_train, 'similarity_heuristic', df_train['binary_label']
        )
        
        print(f"         Optimal threshold (train): {optimal_threshold:.3f} (F1={optimal_f1_train:.3f})")
        
        # Evaluate on test set using this threshold
        y_pred_test = df_test['similarity_heuristic'].apply(
            lambda x: 'misaligned' if x < optimal_threshold else 'aligned'
        )
        
        metrics_test = compute_classification_metrics(df_test['binary_label'], y_pred_test)
        
        print(f"         Test set performance: Precision={metrics_test['precision']:.3f}, "
              f"Recall={metrics_test['recall']:.3f}, F1={metrics_test['f1']:.3f}")
        
        fold_results.append({
            'fold': fold_idx,
            'threshold': optimal_threshold,
            'f1_train': optimal_f1_train,
            'precision_test': metrics_test['precision'],
            'recall_test': metrics_test['recall'],
            'f1_test': metrics_test['f1'],
            'n_train': len(df_train),
            'n_test': len(df_test)
        })
        
        thresholds_per_fold.append(optimal_threshold)
    
    # Summary statistics
    print("\n" + "=" * 70)
    print("  K-fold Cross-Validation Results")
    print("=" * 70)
    
    df_results = pd.DataFrame(fold_results)
    
    print(f"\nThreshold Stability Across Folds:")
    print(f"  Mean threshold: {df_results['threshold'].mean():.3f}")
    print(f"  Std threshold: {df_results['threshold'].std():.3f}")
    print(f"  Min threshold: {df_results['threshold'].min():.3f}")
    print(f"  Max threshold: {df_results['threshold'].max():.3f}")
    print(f"  Range: {df_results['threshold'].max() - df_results['threshold'].min():.3f}")
    
    print(f"\nTest Set Performance (mean across folds):")
    print(f"  Mean Precision: {df_results['precision_test'].mean():.3f} (±{df_results['precision_test'].std():.3f})")
    print(f"  Mean Recall: {df_results['recall_test'].mean():.3f} (±{df_results['recall_test'].std():.3f})")
    print(f"  Mean F1: {df_results['f1_test'].mean():.3f} (±{df_results['f1_test'].std():.3f})")
    
    # Save results
    output_path = RESULTS_DIR / 'kfold_validation_results.csv'
    df_results.to_csv(output_path, index=False)
    print(f"\n       Saved results to: {output_path}")
    
    # Also compute threshold on full dataset for comparison
    print(f"\n[4] Computing threshold on full dataset for comparison...")
    optimal_threshold_full, optimal_f1_full = find_optimal_threshold(
        df, 'similarity_heuristic', df['binary_label']
    )
    
    print(f"       Full dataset optimal threshold: {optimal_threshold_full:.3f} (F1={optimal_f1_full:.3f})")
    print(f"       K-fold mean threshold: {df_results['threshold'].mean():.3f}")
    print(f"       Difference: {abs(optimal_threshold_full - df_results['threshold'].mean()):.3f}")
    
    # Save summary
    summary = {
        'k_folds': N_FOLDS,
        'threshold_mean': float(df_results['threshold'].mean()),
        'threshold_std': float(df_results['threshold'].std()),
        'threshold_min': float(df_results['threshold'].min()),
        'threshold_max': float(df_results['threshold'].max()),
        'threshold_range': float(df_results['threshold'].max() - df_results['threshold'].min()),
        'f1_test_mean': float(df_results['f1_test'].mean()),
        'f1_test_std': float(df_results['f1_test'].std()),
        'precision_test_mean': float(df_results['precision_test'].mean()),
        'precision_test_std': float(df_results['precision_test'].std()),
        'recall_test_mean': float(df_results['recall_test'].mean()),
        'recall_test_std': float(df_results['recall_test'].std()),
        'full_dataset_threshold': float(optimal_threshold_full),
        'full_dataset_f1': float(optimal_f1_full),
        'threshold_difference': float(abs(optimal_threshold_full - df_results['threshold'].mean()))
    }
    
    import json
    summary_path = RESULTS_DIR / 'kfold_validation_summary.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"       Saved summary to: {summary_path}")
    
    print("\n" + "=" * 70)
    print("  K-fold Cross-Validation Complete!")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return df_results


if __name__ == "__main__":
    results = main()


