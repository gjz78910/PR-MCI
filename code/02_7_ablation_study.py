"""
Step 2.7: Ablation Study
Remove each component and show how F1 and RQ trends change.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import json
import warnings
import importlib.util

warnings.filterwarnings('ignore')

# Import functions from 02_compute_mci.py
spec = importlib.util.spec_from_file_location("compute_mci", Path(__file__).parent / "02_compute_mci.py")
compute_mci_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compute_mci_module)

_scope_adequacy_score = compute_mci_module._scope_adequacy_score
_file_type_consistency_score = compute_mci_module._file_type_consistency_score
_task_type_alignment_score = compute_mci_module._task_type_alignment_score
_TASK_KEYWORDS = compute_mci_module._TASK_KEYWORDS

VALIDATION_DIR = Path("./validation")
RESULTS_DIR = Path("./results")
DATA_DIR = Path("./data")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def compute_similarity_variant(df, weights):
    """Compute similarity with given component weights"""
    df_local = df.copy()
    df_local['pr_message_lower'] = df_local['pr_message'].fillna('').astype(str).str.lower()
    
    w_scope, w_filetypes, w_task = weights
    sims = []
    
    for _, row in df_local.iterrows():
        msg = row['pr_message_lower']
        churn = int(row.get('total_churn', 0))
        task = str(row.get('task_type', ''))
        
        scope_score = _scope_adequacy_score(msg, churn, task_type=task) if w_scope > 0 else 0.5
        filetype_score = _file_type_consistency_score(msg, row) if w_filetypes > 0 else 0.5
        task_score = _task_type_alignment_score(msg, task) if w_task > 0 else 0.5
        
        # Normalize weights
        total_weight = w_scope + w_filetypes + w_task
        if total_weight > 0:
            sim = float(np.average([scope_score, filetype_score, task_score], 
                                  weights=[w_scope, w_filetypes, w_task]))
        else:
            sim = 0.5
        
        sims.append(sim)
    
    return pd.Series(sims, index=df.index, name='similarity')

def find_optimal_threshold(df, similarity_col, labels):
    """Find optimal threshold maximizing F1"""
    from sklearn.metrics import precision_recall_fscore_support
    
    s = pd.to_numeric(df[similarity_col], errors='coerce')
    s_min = float(np.nanmin(s.values)) if np.isfinite(np.nanmin(s.values)) else 0.0
    s_max = float(np.nanmax(s.values)) if np.isfinite(np.nanmax(s.values)) else 1.0
    
    thresholds = np.arange(max(0.0, s_min - 0.05), min(1.0, s_max + 0.05) + 0.01, 0.02)
    best_threshold = None
    best_f1 = 0
    
    for threshold in thresholds:
        y_pred = df[similarity_col].apply(
            lambda x: 'misaligned' if x < threshold else 'aligned'
        )
        
        precision, recall, f1, _ = precision_recall_fscore_support(
            labels, y_pred, average='binary', pos_label='misaligned', zero_division=0
        )
        
        if f1 > best_f1:
            best_f1 = f1
            best_threshold = threshold
    
    return best_threshold, best_f1

def compute_rq1_trends(df, similarity_col, threshold):
    """Compute RQ1 prevalence trends by agent and task type"""
    df['high_mci'] = df[similarity_col] < threshold
    
    trends = {
        'by_agent': {},
        'by_task_type': {}
    }
    
    # By agent
    for agent in df['agent'].unique():
        agent_df = df[df['agent'] == agent]
        if len(agent_df) > 0:
            trends['by_agent'][agent] = {
                'prevalence': float(agent_df['high_mci'].mean()),
                'count': int(agent_df['high_mci'].sum()),
                'total': len(agent_df)
            }
    
    # By task type
    for task in df['task_type'].unique():
        task_df = df[df['task_type'] == task]
        if len(task_df) > 0:
            trends['by_task_type'][task] = {
                'prevalence': float(task_df['high_mci'].mean()),
                'count': int(task_df['high_mci'].sum()),
                'total': len(task_df)
            }
    
    return trends

def main():
    print("=" * 70)
    print("  Ablation Study")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load data
    print(f"\n[1] Loading data...")
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    validation_path = VALIDATION_DIR / 'validation_results.csv'
    
    if not features_path.exists():
        print("ERROR: prepared_pr_data.csv not found!")
        return None
    
    df_full = pd.read_csv(features_path)
    print(f"       Loaded {len(df_full):,} PRs")
    
    # Load validation labels
    if validation_path.exists():
        df_val = pd.read_csv(validation_path)
        df_val = df_val[['id', 'binary_label']].copy()
        df_full = df_full.merge(df_val, on='id', how='left')
        print(f"       Merged validation labels ({df_full['binary_label'].notna().sum()} PRs)")
    else:
        print("       WARNING: validation_results.csv not found, skipping validation metrics")
        df_full['binary_label'] = None
    
    # Define ablation variants
    variants = {
        'full': (0.3, 0.4, 0.3),  # Current full method
        'file_type_only': (0.0, 1.0, 0.0),
        'scope_only': (1.0, 0.0, 0.0),
        'task_only': (0.0, 0.0, 1.0),
        'file_type_scope': (0.5, 0.5, 0.0),
        'file_type_task': (0.0, 0.5, 0.5),
        'scope_task': (0.5, 0.0, 0.5)
    }
    
    results = {}
    
    print(f"\n[2] Computing similarity scores for {len(variants)} variants...")
    
    for variant_name, weights in variants.items():
        print(f"       Computing {variant_name}...")
        df_full[f'similarity_{variant_name}'] = compute_similarity_variant(df_full, weights)
    
    # Compute validation metrics for each variant
    print(f"\n[3] Computing validation metrics...")
    
    df_val_subset = df_full[df_full['binary_label'].notna()].copy()
    
    if len(df_val_subset) > 0:
        for variant_name in variants.keys():
            similarity_col = f'similarity_{variant_name}'
            optimal_threshold, optimal_f1 = find_optimal_threshold(
                df_val_subset, similarity_col, df_val_subset['binary_label']
            )
            
            # Compute metrics at optimal threshold
            y_pred = df_val_subset[similarity_col].apply(
                lambda x: 'misaligned' if x < optimal_threshold else 'aligned'
            )
            
            from sklearn.metrics import precision_recall_fscore_support
            precision, recall, f1, _ = precision_recall_fscore_support(
                df_val_subset['binary_label'], y_pred, 
                average='binary', pos_label='misaligned', zero_division=0
            )
            
            results[variant_name] = {
                'weights': list(weights),
                'optimal_threshold': float(optimal_threshold),
                'precision': float(precision),
                'recall': float(recall),
                'f1': float(f1),
                'optimal_f1': float(optimal_f1)
            }
            
            print(f"         {variant_name}: F1={f1:.3f}, threshold={optimal_threshold:.3f}")
    
    # Compute RQ1 trends for each variant
    print(f"\n[4] Computing RQ1 trends...")
    
    rq1_trends = {}
    for variant_name in variants.keys():
        similarity_col = f'similarity_{variant_name}'
        if variant_name in results:
            threshold = results[variant_name]['optimal_threshold']
        else:
            threshold = 0.61  # Default
        
        trends = compute_rq1_trends(df_full, similarity_col, threshold)
        rq1_trends[variant_name] = trends
        print(f"       Computed trends for {variant_name}")
    
    # Save results
    output = {
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'variants': results,
        'rq1_trends': rq1_trends
    }
    
    results_path = RESULTS_DIR / 'ablation_study_results.json'
    with open(results_path, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n[5] Saved results to: {results_path}")
    
    # Save RQ1 trends as CSV
    rq1_data = []
    for variant_name, trends in rq1_trends.items():
        for agent, data in trends['by_agent'].items():
            rq1_data.append({
                'variant': variant_name,
                'dimension': 'agent',
                'category': agent,
                'prevalence': data['prevalence'],
                'count': data['count'],
                'total': data['total']
            })
        for task, data in trends['by_task_type'].items():
            rq1_data.append({
                'variant': variant_name,
                'dimension': 'task_type',
                'category': task,
                'prevalence': data['prevalence'],
                'count': data['count'],
                'total': data['total']
            })
    
    rq1_df = pd.DataFrame(rq1_data)
    rq1_path = RESULTS_DIR / 'ablation_study_rq1_trends.csv'
    rq1_df.to_csv(rq1_path, index=False)
    print(f"       Saved RQ1 trends to: {rq1_path}")
    
    print("\n" + "=" * 70)
    print("  Ablation Study Complete!")
    print("=" * 70)
    
    return output

if __name__ == "__main__":
    results = main()

