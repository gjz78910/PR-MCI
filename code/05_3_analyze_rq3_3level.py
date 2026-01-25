"""
Step 5.3: RQ3 Analysis with 3-Level MCI
Rerun RQ3 analysis with 3-level MCI (aligned vs partial vs misaligned) to show partial is intermediate.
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

def load_data_with_3level_mci():
    """Load data with 3-level MCI mapping"""
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    mapping_path = DATA_DIR / 'mci_3level_mapping.csv'
    
    if not features_path.exists():
        raise FileNotFoundError(f"{features_path} not found!")
    if not mapping_path.exists():
        raise FileNotFoundError(f"{mapping_path} not found! Run 05_2_map_3level_mci.py first.")
    
    df = pd.read_csv(features_path)
    df_mapping = pd.read_csv(mapping_path)
    df = df.merge(df_mapping, on='id', how='inner')
    
    return df

def compute_cliffs_delta(x, y):
    """Compute Cliff's delta effect size"""
    n_x = len(x)
    n_y = len(y)
    
    dominance = 0
    for xi in x:
        for yi in y:
            if xi > yi:
                dominance += 1
            elif xi < yi:
                dominance -= 1
    
    delta = dominance / (n_x * n_y)
    return delta

def main():
    print("=" * 70)
    print("  RQ3 Analysis with 3-Level MCI")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load data
    print(f"\n[0] Loading data...")
    try:
        df = load_data_with_3level_mci()
        print(f"       Loaded {len(df):,} PRs")
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        return None
    
    # Split into groups
    aligned = df[df['mci_3level'] == 'aligned'].copy()
    partial = df[df['mci_3level'] == 'partial'].copy()
    misaligned = df[df['mci_3level'] == 'misaligned'].copy()
    
    print(f"\n       3-Level MCI Distribution:")
    print(f"         Aligned:    {len(aligned):,} ({len(aligned)/len(df)*100:.1f}%)")
    print(f"         Partial:    {len(partial):,} ({len(partial)/len(df)*100:.1f}%)")
    print(f"         Misaligned: {len(misaligned):,} ({len(misaligned)/len(df)*100:.1f}%)")
    
    results = {}
    
    # 1. Acceptance Rates
    print("\n" + "-" * 50)
    print("[1] Acceptance Rates")
    print("-" * 50)
    
    aligned_accept = aligned['is_merged'].mean()
    partial_accept = partial['is_merged'].mean()
    misaligned_accept = misaligned['is_merged'].mean()
    
    print(f"\n    Aligned:    {aligned_accept*100:.1f}%")
    print(f"    Partial:    {partial_accept*100:.1f}%")
    print(f"    Misaligned: {misaligned_accept*100:.1f}%")
    
    # Check if partial is intermediate
    is_intermediate = (aligned_accept > partial_accept > misaligned_accept) or \
                     (aligned_accept < partial_accept < misaligned_accept)
    
    if is_intermediate:
        print(f"\n    [OK] Partial is intermediate between aligned and misaligned")
    else:
        print(f"\n    [WARNING] Partial is not clearly intermediate")
    
    results['acceptance'] = {
        'aligned': float(aligned_accept),
        'partial': float(partial_accept),
        'misaligned': float(misaligned_accept),
        'is_intermediate': bool(is_intermediate)
    }
    
    # Statistical test: Chi-square
    try:
        from scipy.stats import chi2_contingency
        contingency = pd.crosstab(df['mci_3level'], df['is_merged'])
        chi2, p, dof, expected = chi2_contingency(contingency)
        print(f"\n    Chi-square test: chi2={chi2:.2f}, p={p:.4f}, df={dof}")
        results['acceptance']['chi2'] = float(chi2)
        results['acceptance']['p_value'] = float(p)
    except:
        print(f"\n    Statistical test not available")
    
    # 2. Comment Counts
    print("\n" + "-" * 50)
    print("[2] Comment Counts")
    print("-" * 50)
    
    aligned_comments = aligned['comment_count'].dropna()
    partial_comments = partial['comment_count'].dropna()
    misaligned_comments = misaligned['comment_count'].dropna()
    
    print(f"\n    Aligned:    mean={aligned_comments.mean():.2f}, median={aligned_comments.median():.1f} (n={len(aligned_comments):,})")
    print(f"    Partial:    mean={partial_comments.mean():.2f}, median={partial_comments.median():.1f} (n={len(partial_comments):,})")
    print(f"    Misaligned: mean={misaligned_comments.mean():.2f}, median={misaligned_comments.median():.1f} (n={len(misaligned_comments):,})")
    
    # Check if partial is intermediate
    aligned_med = aligned_comments.median()
    partial_med = partial_comments.median()
    misaligned_med = misaligned_comments.median()
    
    is_intermediate_comments = (aligned_med < partial_med < misaligned_med) or \
                              (aligned_med > partial_med > misaligned_med)
    
    if is_intermediate_comments:
        print(f"\n    [OK] Partial is intermediate between aligned and misaligned")
    else:
        print(f"\n    [WARNING] Partial is not clearly intermediate")
    
    results['comments'] = {
        'aligned_mean': float(aligned_comments.mean()),
        'partial_mean': float(partial_comments.mean()),
        'misaligned_mean': float(misaligned_comments.mean()),
        'aligned_median': float(aligned_med),
        'partial_median': float(partial_med),
        'misaligned_median': float(misaligned_med),
        'is_intermediate': bool(is_intermediate_comments)
    }
    
    # Statistical test: Kruskal-Wallis
    try:
        from scipy.stats import kruskal
        stat, p = kruskal(aligned_comments, partial_comments, misaligned_comments)
        print(f"\n    Kruskal-Wallis test: H={stat:.2f}, p={p:.4f}")
        results['comments']['kruskal_wallis'] = {'statistic': float(stat), 'p_value': float(p)}
    except:
        print(f"\n    Statistical test not available")
    
    # 3. Time to Merge
    print("\n" + "-" * 50)
    print("[3] Time to Merge (hours, merged PRs only, <30 days)")
    print("-" * 50)
    
    aligned_merged = aligned[aligned['is_merged'] == True]['time_to_merge_hours'].dropna()
    partial_merged = partial[partial['is_merged'] == True]['time_to_merge_hours'].dropna()
    misaligned_merged = misaligned[misaligned['is_merged'] == True]['time_to_merge_hours'].dropna()
    
    aligned_merged = aligned_merged[aligned_merged < 720]
    partial_merged = partial_merged[partial_merged < 720]
    misaligned_merged = misaligned_merged[misaligned_merged < 720]
    
    if len(aligned_merged) > 0 and len(partial_merged) > 0 and len(misaligned_merged) > 0:
        print(f"\n    Aligned:    mean={aligned_merged.mean():.1f}h, median={aligned_merged.median():.1f}h (n={len(aligned_merged):,})")
        print(f"    Partial:    mean={partial_merged.mean():.1f}h, median={partial_merged.median():.1f}h (n={len(partial_merged):,})")
        print(f"    Misaligned: mean={misaligned_merged.mean():.1f}h, median={misaligned_merged.median():.1f}h (n={len(misaligned_merged):,})")
        
        aligned_med_time = aligned_merged.median()
        partial_med_time = partial_merged.median()
        misaligned_med_time = misaligned_merged.median()
        
        is_intermediate_time = (aligned_med_time < partial_med_time < misaligned_med_time) or \
                              (aligned_med_time > partial_med_time > misaligned_med_time)
        
        if is_intermediate_time:
            print(f"\n    [OK] Partial is intermediate between aligned and misaligned")
        else:
            print(f"\n    [WARNING] Partial is not clearly intermediate")
        
        results['time_to_merge'] = {
            'aligned_mean': float(aligned_merged.mean()),
            'partial_mean': float(partial_merged.mean()),
            'misaligned_mean': float(misaligned_merged.mean()),
            'aligned_median': float(aligned_med_time),
            'partial_median': float(partial_med_time),
            'misaligned_median': float(misaligned_med_time),
            'is_intermediate': bool(is_intermediate_time)
        }
        
        # Statistical test: Kruskal-Wallis
        try:
            from scipy.stats import kruskal
            stat, p = kruskal(aligned_merged, partial_merged, misaligned_merged)
            print(f"\n    Kruskal-Wallis test: H={stat:.2f}, p={p:.4f}")
            results['time_to_merge']['kruskal_wallis'] = {'statistic': float(stat), 'p_value': float(p)}
        except:
            print(f"\n    Statistical test not available")
    
    # 4. Summary Table
    print("\n" + "-" * 50)
    print("[4] Summary: Partial as Intermediate")
    print("-" * 50)
    
    summary_data = []
    summary_data.append({
        'outcome': 'Acceptance Rate',
        'aligned': f"{aligned_accept*100:.1f}%",
        'partial': f"{partial_accept*100:.1f}%",
        'misaligned': f"{misaligned_accept*100:.1f}%",
        'is_intermediate': 'Yes' if is_intermediate else 'No'
    })
    summary_data.append({
        'outcome': 'Comment Count (median)',
        'aligned': f"{aligned_med:.1f}",
        'partial': f"{partial_med:.1f}",
        'misaligned': f"{misaligned_med:.1f}",
        'is_intermediate': 'Yes' if is_intermediate_comments else 'No'
    })
    if 'time_to_merge' in results:
        summary_data.append({
            'outcome': 'Time to Merge (median, hours)',
            'aligned': f"{aligned_med_time:.1f}",
            'partial': f"{partial_med_time:.1f}",
            'misaligned': f"{misaligned_med_time:.1f}",
            'is_intermediate': 'Yes' if is_intermediate_time else 'No'
        })
    
    summary_df = pd.DataFrame(summary_data)
    print("\n" + summary_df.to_string(index=False))
    
    # Save results
    output = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'results': results,
        'summary': summary_data
    }
    
    results_path = RESULTS_DIR / 'rq3_3level_results.json'
    with open(results_path, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n[5] Saved results to: {results_path}")
    
    summary_df.to_csv(RESULTS_DIR / 'rq3_3level_summary.csv', index=False)
    print(f"       Saved summary to: {RESULTS_DIR / 'rq3_3level_summary.csv'}")
    
    print("\n" + "=" * 70)
    print("  RQ3 3-Level Analysis Complete!")
    print("=" * 70)
    
    return output

if __name__ == "__main__":
    results = main()

