"""
Step 3: RQ1 Analysis - Prevalence & Patterns of PR-MCI
How common is PR-MCI and how does it vary across agents and task types?
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# Try to import scipy for Wilson CI, fallback to manual calculation
try:
    from scipy import stats
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False
    # Manual z-score for 95% CI
    Z_95 = 1.959963984540054

# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("./data")
RESULTS_DIR = Path("./results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def load_data_with_mci():
    """Load raw features and MCI scores (heuristic + embedding if available), then join them."""
    features_path = DATA_DIR / 'prepared_pr_data.csv'
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    embedding_path = DATA_DIR / 'mci_scores_embedding.csv'
    agreement_path = DATA_DIR / 'mci_scores_agreement.csv'
    
    if not features_path.exists():
        raise FileNotFoundError(f"{features_path} not found! Run 01_prepare_data.py first.")
    if not heuristic_path.exists():
        raise FileNotFoundError(f"{heuristic_path} not found! Run 02_compute_mci.py first.")
    
    # Load features and heuristic (always required)
    df = pd.read_csv(features_path)
    df_heuristic = pd.read_csv(heuristic_path)
    df = df.merge(df_heuristic, on='id', how='inner')
    
    # Load embedding scores if available
    # Note: Current embedding scores are from all-mpnet-base-v2, so use its threshold (0.30)
    # When Qwen3 scores are available, threshold will be 0.324
    MCI_THRESHOLD_EMBEDDING = 0.30  # Original threshold for all-mpnet-base-v2 scores
    
    if embedding_path.exists():
        df_embedding = pd.read_csv(embedding_path)
        df = df.merge(df_embedding, on='id', how='left')
        
        # Recompute high_mci_embedding with appropriate threshold
        # Using 0.30 for all-mpnet-base-v2 scores (current data)
        if 'similarity_embedding' in df.columns:
            df['high_mci_embedding'] = df['similarity_embedding'] < MCI_THRESHOLD_EMBEDDING
            print(f"       Using embedding threshold {MCI_THRESHOLD_EMBEDDING} for all-mpnet-base-v2 scores")
    
    # Load agreement flags if available
    if agreement_path.exists():
        df_agreement = pd.read_csv(agreement_path)
        df = df.merge(df_agreement, on='id', how='left')
        
        # Recompute agreement flags with updated embedding flags
        if 'high_mci_embedding' in df.columns:
            df['high_mci_both'] = (df['high_mci_heuristic'] == True) & (df['high_mci_embedding'] == True)
            df['high_mci_either'] = (df['high_mci_heuristic'] == True) | (df['high_mci_embedding'] == True)
        
        # Add backward-compatible aliases - PRIMARY is heuristic
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']  # PRIMARY: heuristic method
    else:
        # Fallback aliases to heuristic (always primary)
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']  # PRIMARY: heuristic method
    
    return df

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

# ==========================================
# STATISTICAL HELPERS
# ==========================================

def wilson_ci(successes, n, confidence=0.95):
    """
    Calculate Wilson score confidence interval for a proportion.
    
    Args:
        successes: Number of successes
        n: Total number of trials
        confidence: Confidence level (default 0.95 for 95% CI)
    
    Returns:
        (lower_bound, upper_bound) as proportions
    """
    if n == 0:
        return (0.0, 0.0)
    
    # Get z-score for confidence level
    if HAS_SCIPY:
        z = stats.norm.ppf((1 + confidence) / 2)
    else:
        # Manual z-scores for common confidence levels
        if confidence == 0.95:
            z = Z_95
        elif confidence == 0.99:
            z = 2.5758293035489004
        elif confidence == 0.90:
            z = 1.6448536269514722
        else:
            # Approximate for other levels
            z = 1.96  # Default to 95% CI z-score
    
    p = successes / n
    
    denominator = 1 + (z**2 / n)
    center = (p + (z**2 / (2 * n))) / denominator
    margin = (z / denominator) * np.sqrt((p * (1 - p) / n) + (z**2 / (4 * n**2)))
    
    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)
    
    return (lower, upper)

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  RQ1: Prevalence & Patterns of PR-MCI")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load data
    print(f"\n[0] Loading data...")
    try:
        df = load_data_with_mci()
        print(f"       Loaded {len(df):,} PRs (features + MCI scores)")
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        return None
    
    # Overall prevalence (primary: heuristic method)
    print("\n" + "-" * 50)
    print("[1] Overall High-MCI Prevalence")
    print("-" * 50)
    
    # Primary metric: heuristic method
    overall_rate_heuristic = df['high_mci_heuristic'].mean()
    print(f"    High-MCI PRs (heuristic, PRIMARY): {df['high_mci_heuristic'].sum():,} / {len(df):,} ({overall_rate_heuristic*100:.1f}%)")
    
    # Robustness check: both methods agree (high-precision subset)
    if 'high_mci_both' in df.columns:
        overall_rate_both = df['high_mci_both'].mean()
        print(f"    High-MCI PRs (both methods agree, robustness): {df['high_mci_both'].sum():,} / {len(df):,} ({overall_rate_both*100:.1f}%)")
    
    # Diagnostic: embedding method
    if 'high_mci_embedding' in df.columns:
        overall_rate_e = df['high_mci_embedding'].mean()
        print(f"    High-MCI PRs (embedding only, diagnostic):    {df['high_mci_embedding'].sum():,} / {len(df):,} ({overall_rate_e*100:.1f}%)")
    
    # Agreement metrics (if both methods available)
    if 'high_mci_embedding' in df.columns:
        # Overall agreement (includes true negatives - dominated by low-MCI cases)
        overall_agreement = (df['high_mci_heuristic'] == df['high_mci_embedding']).mean()
        print(f"    Method agreement rate (overall, incl. true negatives): {overall_agreement*100:.1f}%")
        
        # Positive-class agreement: when heuristic flags high-MCI, does embedding also flag it?
        heuristic_high_count = df['high_mci_heuristic'].sum()
        if heuristic_high_count > 0:
            pos_agreement = (df['high_mci_heuristic'] & df['high_mci_embedding']).sum() / heuristic_high_count
            print(f"    Positive-class agreement (heuristic→embedding):     {pos_agreement*100:.1f}%")
    
    overall_rate = overall_rate_heuristic  # Use primary for downstream
    
    # By Agent
    print("\n" + "-" * 50)
    print("[2] Prevalence by Agent (Primary: Heuristic Method)")
    print("-" * 50)
    
    # Aggregate with heuristic as primary
    agg_dict = {
        'high_mci_heuristic': ['sum', 'count', 'mean'],
        'similarity_heuristic': ['mean', 'median']
    }
    
    # Add optional columns if available
    if 'high_mci_both' in df.columns:
        agg_dict['high_mci_both'] = 'mean'
    if 'high_mci_embedding' in df.columns:
        agg_dict['high_mci_embedding'] = 'mean'
    if 'similarity_embedding' in df.columns:
        agg_dict['similarity_embedding'] = ['mean', 'median']
    
    agent_stats = df.groupby('agent').agg(agg_dict)
    
    # Flatten column names (handle both MultiIndex and regular Index)
    if isinstance(agent_stats.columns, pd.MultiIndex):
        agent_stats.columns = ['_'.join(str(c) for c in col).strip('_') for col in agent_stats.columns.values]
    else:
        agent_stats.columns = [str(col) for col in agent_stats.columns.values]
    
    # Rename to standard names
    agent_stats = agent_stats.rename(columns={
        'high_mci_heuristic_sum': 'high_mci_count',
        'high_mci_heuristic_count': 'total_prs',
        'high_mci_heuristic_mean': 'high_mci_rate',
        'high_mci_both_mean': 'high_mci_rate_both',
        'high_mci_embedding_mean': 'high_mci_rate_embedding',
        'similarity_heuristic_mean': 'mean_sim_heuristic',
        'similarity_heuristic_median': 'median_sim_heuristic',
        'similarity_embedding_mean': 'mean_sim_embedding',
        'similarity_embedding_median': 'median_sim_embedding'
    })
    
    agent_stats = agent_stats.reset_index()
    agent_stats['agent_display'] = agent_stats['agent'].map(AGENT_DISPLAY)
    
    # Calculate Wilson confidence intervals
    agent_stats['ci_lower'] = agent_stats.apply(
        lambda row: wilson_ci(int(row['high_mci_count']), int(row['total_prs']))[0],
        axis=1
    )
    agent_stats['ci_upper'] = agent_stats.apply(
        lambda row: wilson_ci(int(row['high_mci_count']), int(row['total_prs']))[1],
        axis=1
    )
    
    agent_stats = agent_stats.sort_values('high_mci_rate', ascending=False)
    
    # Print table
    if 'high_mci_rate_both' in agent_stats.columns:
        print(f"\n    {'Agent':<20} {'Total':>8} {'Heur':>8} {'95% CI':>15} {'Both':>8} {'Embed':>8}")
        print("    " + "-" * 75)
        for _, row in agent_stats.iterrows():
            both_pct = row.get('high_mci_rate_both', 0) * 100 if pd.notna(row.get('high_mci_rate_both')) else 0
            embed_pct = row.get('high_mci_rate_embedding', 0) * 100 if pd.notna(row.get('high_mci_rate_embedding')) else 0
            ci_str = f"[{row['ci_lower']*100:.1f}%, {row['ci_upper']*100:.1f}%]"
            print(f"    {row['agent_display']:<20} {row['total_prs']:>8,} "
                  f"{row['high_mci_rate']*100:>7.1f}% "
                  f"{ci_str:>15} "
                  f"{both_pct:>7.1f}% "
                  f"{embed_pct:>7.1f}%")
    else:
        print(f"\n    {'Agent':<20} {'Total':>8} {'Heur':>8} {'95% CI':>15}")
        print("    " + "-" * 55)
        for _, row in agent_stats.iterrows():
            ci_str = f"[{row['ci_lower']*100:.1f}%, {row['ci_upper']*100:.1f}%]"
            print(f"    {row['agent_display']:<20} {row['total_prs']:>8,} "
                  f"{row['high_mci_rate']*100:>7.1f}% "
                  f"{ci_str:>15}")
    
    # Save
    agent_stats.to_csv(RESULTS_DIR / 'rq1_prevalence_by_agent.csv', index=False)
    print(f"\n    Saved to: {RESULTS_DIR / 'rq1_prevalence_by_agent.csv'}")
    
    # By Task Type
    print("\n" + "-" * 50)
    print("[3] Prevalence by Task Type (Primary: Heuristic Method)")
    print("-" * 50)
    
    # Aggregate with heuristic as primary
    agg_dict = {
        'high_mci_heuristic': ['sum', 'count', 'mean'],
        'similarity_heuristic': ['mean', 'median']
    }
    
    # Add optional columns if available
    if 'high_mci_both' in df.columns:
        agg_dict['high_mci_both'] = 'mean'
    if 'high_mci_embedding' in df.columns:
        agg_dict['high_mci_embedding'] = 'mean'
    if 'similarity_embedding' in df.columns:
        agg_dict['similarity_embedding'] = ['mean', 'median']
    
    task_stats = df.groupby('task_type').agg(agg_dict)
    
    # Flatten column names (handle both MultiIndex and regular Index)
    if isinstance(task_stats.columns, pd.MultiIndex):
        task_stats.columns = ['_'.join(str(c) for c in col).strip('_') for col in task_stats.columns.values]
    else:
        task_stats.columns = [str(col) for col in task_stats.columns.values]
    
    # Rename to standard names
    task_stats = task_stats.rename(columns={
        'high_mci_heuristic_sum': 'high_mci_count',
        'high_mci_heuristic_count': 'total_prs',
        'high_mci_heuristic_mean': 'high_mci_rate',
        'high_mci_both_mean': 'high_mci_rate_both',
        'high_mci_embedding_mean': 'high_mci_rate_embedding',
        'similarity_heuristic_mean': 'mean_sim_heuristic',
        'similarity_heuristic_median': 'median_sim_heuristic',
        'similarity_embedding_mean': 'mean_sim_embedding',
        'similarity_embedding_median': 'median_sim_embedding'
    })
    
    task_stats = task_stats.reset_index()
    task_stats['task_display'] = task_stats['task_type'].map(TASK_DISPLAY)
    
    # Calculate Wilson confidence intervals
    task_stats['ci_lower'] = task_stats.apply(
        lambda row: wilson_ci(int(row['high_mci_count']), int(row['total_prs']))[0],
        axis=1
    )
    task_stats['ci_upper'] = task_stats.apply(
        lambda row: wilson_ci(int(row['high_mci_count']), int(row['total_prs']))[1],
        axis=1
    )
    
    task_stats = task_stats.sort_values('high_mci_rate', ascending=False)
    
    # Print table
    if 'high_mci_rate_both' in task_stats.columns:
        print(f"\n    {'Task Type':<20} {'Total':>8} {'Heur':>8} {'95% CI':>15} {'Both':>8} {'Embed':>8}")
        print("    " + "-" * 75)
        for _, row in task_stats.iterrows():
            both_pct = row.get('high_mci_rate_both', 0) * 100 if pd.notna(row.get('high_mci_rate_both')) else 0
            embed_pct = row.get('high_mci_rate_embedding', 0) * 100 if pd.notna(row.get('high_mci_rate_embedding')) else 0
            ci_str = f"[{row['ci_lower']*100:.1f}%, {row['ci_upper']*100:.1f}%]"
            print(f"    {row['task_display']:<20} {row['total_prs']:>8,} "
                  f"{row['high_mci_rate']*100:>7.1f}% "
                  f"{ci_str:>15} "
                  f"{both_pct:>7.1f}% "
                  f"{embed_pct:>7.1f}%")
    else:
        print(f"\n    {'Task Type':<20} {'Total':>8} {'Heur':>8} {'95% CI':>15}")
        print("    " + "-" * 55)
        for _, row in task_stats.iterrows():
            ci_str = f"[{row['ci_lower']*100:.1f}%, {row['ci_upper']*100:.1f}%]"
            print(f"    {row['task_display']:<20} {row['total_prs']:>8,} "
                  f"{row['high_mci_rate']*100:>7.1f}% "
                  f"{ci_str:>15}")
    
    # Save
    task_stats.to_csv(RESULTS_DIR / 'rq1_prevalence_by_task.csv', index=False)
    print(f"\n    Saved to: {RESULTS_DIR / 'rq1_prevalence_by_task.csv'}")
    
    # Agent × Task Matrix
    print("\n" + "-" * 50)
    print("[4] Agent × Task Type Matrix (High-MCI Rate % - Heuristic Method)")
    print("-" * 50)
    
    matrix = df.pivot_table(
        values='high_mci_heuristic', 
        index='agent', 
        columns='task_type', 
        aggfunc='mean'
    ).fillna(0) * 100
    
    # Reorder
    task_order = ['feat', 'fix', 'refactor', 'test', 'docs', 'chore']
    matrix = matrix.reindex(columns=[t for t in task_order if t in matrix.columns])
    matrix.index = matrix.index.map(lambda x: AGENT_DISPLAY.get(x, x))
    
    print("\n" + matrix.round(1).to_string())
    
    # Save
    matrix.to_csv(RESULTS_DIR / 'rq1_prevalence_matrix.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq1_prevalence_matrix.csv'}")
    
    # Summary for paper
    print("\n" + "=" * 70)
    print("  RQ1 Key Findings (for paper)")
    print("=" * 70)
    
    # Find highest and lowest agents
    highest_agent = agent_stats.iloc[0]
    lowest_agent = agent_stats.iloc[-1]
    
    # Find highest and lowest tasks
    highest_task = task_stats.iloc[0]
    lowest_task = task_stats.iloc[-1]
    
    # Build summary text
    summary_lines = [
        f"    * Overall: {overall_rate*100:.1f}% of agentic PRs show high MCI (heuristic method, PRIMARY)",
        "",
        "    * By Agent:",
        f"      - Highest: {highest_agent['agent_display']} ({highest_agent['high_mci_rate']*100:.1f}%)",
        f"      - Lowest: {lowest_agent['agent_display']} ({lowest_agent['high_mci_rate']*100:.1f}%)",
        f"      - Range: {agent_stats['high_mci_rate'].min()*100:.1f}% - {agent_stats['high_mci_rate'].max()*100:.1f}%",
        "",
        "    * By Task Type:",
        f"      - Highest: {highest_task['task_display']} PRs ({highest_task['high_mci_rate']*100:.1f}%)",
        f"      - Lowest: {lowest_task['task_display']} PRs ({lowest_task['high_mci_rate']*100:.1f}%)",
        f"      - Range: {task_stats['high_mci_rate'].min()*100:.1f}% - {task_stats['high_mci_rate'].max()*100:.1f}%",
    ]
    
    # Add robustness check info if available
    if 'high_mci_both' in df.columns:
        both_rate = df['high_mci_both'].mean()
        summary_lines.append("")
        summary_lines.append(f"    * Robustness check (both methods agree): {both_rate*100:.1f}% ({df['high_mci_both'].sum():,} PRs)")
    
    # Add agreement rate if available
    if 'high_mci_embedding' in df.columns:
        agreement = (df['high_mci_heuristic'] == df['high_mci_embedding']).mean()
        summary_lines.append(f"    * Method agreement rate: {agreement*100:.1f}% (heuristic vs embedding)")
    
    print("\n".join(summary_lines))
    
    # Sensitivity Analysis: Prevalence at different thresholds
    print("\n" + "-" * 50)
    print("[5] Sensitivity Analysis: Prevalence at Different Thresholds")
    print("-" * 50)
    
    thresholds = [0.55, 0.57, 0.59, 0.61, 0.63, 0.65]
    sensitivity_results = []
    
    for threshold in thresholds:
        # Compute high-MCI at this threshold
        high_mci_at_threshold = df['similarity_heuristic'] < threshold
        
        # Overall prevalence
        overall_prevalence = high_mci_at_threshold.mean()
        
        # By agent
        agent_prevalence = df.groupby('agent').apply(
            lambda g: (g['similarity_heuristic'] < threshold).mean()
        ).to_dict()
        
        # By task type
        task_prevalence = df.groupby('task_type').apply(
            lambda g: (g['similarity_heuristic'] < threshold).mean()
        ).to_dict()
        
        sensitivity_results.append({
            'threshold': threshold,
            'overall_prevalence': overall_prevalence,
            'high_mci_count': int(high_mci_at_threshold.sum()),
            'total_prs': len(df),
            **{f'agent_{k}': v for k, v in agent_prevalence.items()},
            **{f'task_{k}': v for k, v in task_prevalence.items()}
        })
        
        print(f"    Threshold {threshold:.2f}: {overall_prevalence*100:.2f}% ({high_mci_at_threshold.sum():,} PRs)")
    
    # Save sensitivity analysis
    sensitivity_df = pd.DataFrame(sensitivity_results)
    sensitivity_df.to_csv(RESULTS_DIR / 'rq1_prevalence_sensitivity.csv', index=False)
    print(f"\n    Saved to: {RESULTS_DIR / 'rq1_prevalence_sensitivity.csv'}")
    
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return {
        'overall_prevalence': overall_rate,
        'by_agent': agent_stats,
        'by_task': task_stats,
        'matrix': matrix,
        'sensitivity': sensitivity_df
    }


if __name__ == "__main__":
    results = main()

