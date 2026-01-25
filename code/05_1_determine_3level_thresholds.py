"""
Step 5.1: Determine 3-Level MCI Thresholds
Find optimal thresholds for 3-level classification (aligned, partial, misaligned) from validation data.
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
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def find_optimal_thresholds(df, similarity_col, labels):
    """
    Find two thresholds for 3-level classification:
    - threshold_low: separates aligned from (partial + misaligned)
    - threshold_high: separates (aligned + partial) from misaligned
    """
    from sklearn.metrics import cohen_kappa_score
    
    s = pd.to_numeric(df[similarity_col], errors='coerce')
    s_min = float(np.nanmin(s.values)) if np.isfinite(np.nanmin(s.values)) else 0.0
    s_max = float(np.nanmax(s.values)) if np.isfinite(np.nanmax(s.values)) else 1.0
    
    thresholds = np.arange(max(0.0, s_min - 0.05), min(1.0, s_max + 0.05) + 0.01, 0.01)
    
    best_kappa = -1
    best_threshold_low = None
    best_threshold_high = None
    
    # Try all pairs of thresholds
    for thresh_low in thresholds:
        for thresh_high in thresholds:
            if thresh_low >= thresh_high:
                continue  # Low threshold must be < high threshold
            
            # Predict: similarity >= thresh_high -> aligned
            #          thresh_low <= similarity < thresh_high -> partial
            #          similarity < thresh_low -> misaligned
            y_pred = df[similarity_col].apply(
                lambda x: 'aligned' if x >= thresh_high 
                         else ('partial' if x >= thresh_low else 'misaligned')
            )
            
            # Compute Cohen's kappa
            try:
                kappa = cohen_kappa_score(labels, y_pred)
                if kappa > best_kappa:
                    best_kappa = kappa
                    best_threshold_low = thresh_low
                    best_threshold_high = thresh_high
            except:
                continue
    
    return best_threshold_low, best_threshold_high, best_kappa

def main():
    print("=" * 70)
    print("  Determine 3-Level MCI Thresholds")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load validation results
    validation_path = VALIDATION_DIR / 'validation_results.csv'
    print(f"\n[1] Loading validation results from: {validation_path}")
    
    if not validation_path.exists():
        print("ERROR: validation_results.csv not found!")
        return None
    
    df = pd.read_csv(validation_path)
    print(f"       Loaded {len(df):,} annotated PRs")
    
    # Check consensus labels
    df = df[df['consensus_label'].notna()].copy()
    print(f"       PRs with consensus labels: {len(df):,}")
    
    label_dist = df['consensus_label'].value_counts()
    print(f"\n    Label distribution:")
    for label, count in label_dist.items():
        print(f"      {label}: {count} ({count/len(df)*100:.1f}%)")
    
    # Find optimal thresholds
    print(f"\n[2] Finding optimal thresholds for 3-level classification...")
    print(f"       This may take a few minutes...")
    
    threshold_low, threshold_high, kappa = find_optimal_thresholds(
        df, 'similarity_heuristic', df['consensus_label'].str.lower()
    )
    
    print(f"\n    Optimal thresholds:")
    print(f"      Threshold High (aligned/partial boundary):  {threshold_high:.3f}")
    print(f"      Threshold Low (partial/misaligned boundary): {threshold_low:.3f}")
    print(f"      Cohen's Kappa: {kappa:.3f}")
    
    # Apply thresholds and show confusion matrix
    print(f"\n[3] Applying thresholds and computing confusion matrix...")
    
    df['predicted_3level'] = df['similarity_heuristic'].apply(
        lambda x: 'aligned' if x >= threshold_high 
                 else ('partial' if x >= threshold_low else 'misaligned')
    )
    
    from sklearn.metrics import confusion_matrix, classification_report
    
    cm = confusion_matrix(
        df['consensus_label'].str.lower(), 
        df['predicted_3level'],
        labels=['aligned', 'partial', 'misaligned']
    )
    
    print(f"\n    Confusion Matrix:")
    print(f"                    Predicted")
    print(f"                    Aligned  Partial  Misaligned")
    print(f"    Actual")
    print(f"    Aligned         {cm[0,0]:>7}  {cm[0,1]:>7}  {cm[0,2]:>10}")
    print(f"    Partial         {cm[1,0]:>7}  {cm[1,1]:>7}  {cm[1,2]:>10}")
    print(f"    Misaligned      {cm[2,0]:>7}  {cm[2,1]:>7}  {cm[2,2]:>10}")
    
    print(f"\n    Classification Report:")
    print(classification_report(
        df['consensus_label'].str.lower(),
        df['predicted_3level'],
        labels=['aligned', 'partial', 'misaligned']
    ))
    
    # Save results
    results = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'threshold_low': float(threshold_low),
        'threshold_high': float(threshold_high),
        'cohens_kappa': float(kappa),
        'label_distribution': label_dist.to_dict(),
        'confusion_matrix': cm.tolist(),
        'note': 'threshold_high separates aligned from partial, threshold_low separates partial from misaligned'
    }
    
    results_path = RESULTS_DIR / 'rq3_3level_thresholds.json'
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\n[4] Saved thresholds to: {results_path}")
    
    print("\n" + "=" * 70)
    print("  3-Level Threshold Determination Complete!")
    print("=" * 70)
    
    return results

if __name__ == "__main__":
    results = main()

