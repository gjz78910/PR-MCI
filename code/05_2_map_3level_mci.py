"""
Step 5.2: Map Full Dataset to 3-Level MCI Categories
Apply determined thresholds to map similarity scores to 3-level MCI categories.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import json
import warnings

warnings.filterwarnings('ignore')

DATA_DIR = Path("./data")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def main():
    print("=" * 70)
    print("  Map Full Dataset to 3-Level MCI Categories")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load thresholds
    thresholds_path = RESULTS_DIR / 'rq3_3level_thresholds.json'
    print(f"\n[1] Loading thresholds from: {thresholds_path}")
    
    if not thresholds_path.exists():
        print("ERROR: rq3_3level_thresholds.json not found!")
        print("       Please run 05_1_determine_3level_thresholds.py first.")
        return None
    
    with open(thresholds_path, 'r') as f:
        thresholds = json.load(f)
    
    threshold_high = thresholds['threshold_high']  # aligned/partial boundary
    threshold_low = thresholds['threshold_low']     # partial/misaligned boundary
    
    print(f"       Threshold High (aligned/partial): {threshold_high:.3f}")
    print(f"       Threshold Low (partial/misaligned): {threshold_low:.3f}")
    
    # Load full dataset
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    
    print(f"\n[2] Loading full dataset...")
    
    if not features_path.exists():
        print("ERROR: prepared_pr_data.csv not found!")
        return None
    if not heuristic_path.exists():
        print("ERROR: mci_scores_heuristic.csv not found!")
        return None
    
    df = pd.read_csv(features_path)
    df_heuristic = pd.read_csv(heuristic_path)
    df = df.merge(df_heuristic[['id', 'similarity_heuristic']], on='id', how='inner')
    
    print(f"       Loaded {len(df):,} PRs")
    
    # Map to 3-level categories
    print(f"\n[3] Mapping similarity scores to 3-level MCI categories...")
    
    df['mci_3level'] = df['similarity_heuristic'].apply(
        lambda x: 'aligned' if x >= threshold_high 
                 else ('partial' if x >= threshold_low else 'misaligned')
    )
    
    # Distribution
    dist = df['mci_3level'].value_counts()
    print(f"\n    3-Level MCI Distribution:")
    for level, count in dist.items():
        print(f"      {level}: {count:,} ({count/len(df)*100:.1f}%)")
    
    # Save mapped dataset (add column to existing or create new)
    output_path = DATA_DIR / 'prepared_pr_data.csv'
    # Add the 3-level column
    df[['id', 'mci_3level']].to_csv(DATA_DIR / 'mci_3level_mapping.csv', index=False)
    print(f"\n[4] Saved 3-level mapping to: {DATA_DIR / 'mci_3level_mapping.csv'}")
    
    # Also save summary
    summary = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'threshold_high': float(threshold_high),
        'threshold_low': float(threshold_low),
        'distribution': dist.to_dict(),
        'total_prs': len(df)
    }
    
    summary_path = RESULTS_DIR / 'rq3_3level_mapping_summary.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"       Saved summary to: {summary_path}")
    
    print("\n" + "=" * 70)
    print("  3-Level MCI Mapping Complete!")
    print("=" * 70)
    
    return df

if __name__ == "__main__":
    df = main()

