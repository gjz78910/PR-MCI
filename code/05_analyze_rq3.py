"""
Step 5: RQ3 Analysis - PR-MCI and Review/Outcome Signals
Does PR-MCI correlate with review and outcome signals?
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings
import json

warnings.filterwarnings('ignore')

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
    if embedding_path.exists():
        df_embedding = pd.read_csv(embedding_path)
        df = df.merge(df_embedding, on='id', how='left')
    
    # Load agreement flags if available
    if agreement_path.exists():
        df_agreement = pd.read_csv(agreement_path)
        df = df.merge(df_agreement, on='id', how='left')
        # PRIMARY: heuristic method (validated against 600 manual annotations)
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']
    else:
        # Fallback aliases to heuristic (always primary)
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']
    
    return df

AGENT_DISPLAY = {
    'Claude_Code': 'Claude Code',
    'Copilot': 'GitHub Copilot', 
    'OpenAI_Codex': 'OpenAI Codex',
    'Cursor': 'Cursor',
    'Devin': 'Devin'
}

# ==========================================
# STATISTICAL TESTS
# ==========================================

def run_statistical_tests(high_mci, low_mci, df):
    """Run statistical tests comparing high-MCI vs low-MCI groups"""
    results = {}
    
    try:
        from scipy import stats
        
        print("\n    Statistical Tests:")
        print("    " + "-" * 40)
        
        # Mann-Whitney U for review counts
        stat, p = stats.mannwhitneyu(
            high_mci['review_count'].dropna(),
            low_mci['review_count'].dropna(),
            alternative='two-sided'
        )
        print(f"    Review count (Mann-Whitney U):")
        print(f"      Statistic: {stat:,.0f}, p-value: {p:.4f}")
        results['mw_reviews'] = {'statistic': float(stat), 'p_value': float(p)}
        
        # Mann-Whitney U for comment counts
        stat, p = stats.mannwhitneyu(
            high_mci['comment_count'].dropna(),
            low_mci['comment_count'].dropna(),
            alternative='two-sided'
        )
        print(f"    Comment count (Mann-Whitney U):")
        print(f"      Statistic: {stat:,.0f}, p-value: {p:.4f}")
        results['mw_comments'] = {'statistic': float(stat), 'p_value': float(p)}
        
        # Mann-Whitney U for time to merge (merged PRs only, remove outliers)
        high_merged = high_mci[high_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
        low_merged = low_mci[low_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
        high_merged = high_merged[high_merged < 720]  # < 30 days
        low_merged = low_merged[low_merged < 720]
        
        if len(high_merged) > 0 and len(low_merged) > 0:
            stat, p = stats.mannwhitneyu(
                high_merged,
                low_merged,
                alternative='two-sided'
            )
            print(f"    Time to merge (Mann-Whitney U, merged PRs only):")
            print(f"      Statistic: {stat:,.0f}, p-value: {p:.4f}")
            results['mw_time_to_merge'] = {'statistic': float(stat), 'p_value': float(p)}
        
        # Chi-square for acceptance (PRIMARY: heuristic)
        contingency = pd.crosstab(df['high_mci_heuristic'], df['is_merged'])
        chi2, p, dof, expected = stats.chi2_contingency(contingency)
        print(f"    Acceptance (Chi-square, heuristic PRIMARY):")
        print(f"      chi2 = {chi2:.2f}, p-value: {p:.4f}")
        results['chi2_acceptance'] = {'chi2': float(chi2), 'p_value': float(p)}
        
        # Robustness check: both methods agree
        if 'high_mci_both' in df.columns:
            contingency_both = pd.crosstab(df['high_mci_both'], df['is_merged'])
            chi2_both, p_both, dof_both, expected_both = stats.chi2_contingency(contingency_both)
            print(f"    Acceptance (Chi-square, both methods agree, robustness):")
            print(f"      chi2 = {chi2_both:.2f}, p-value: {p_both:.4f}")
            results['chi2_acceptance_both'] = {'chi2': float(chi2_both), 'p_value': float(p_both)}
        
        # Effect size measures for continuous outcomes (Mann-Whitney U)
        def cliffs_delta(x, y):
            """Cliff's delta: ranges from -1 to 1, 0 = no effect"""
            x, y = list(x), list(y)
            n1, n2 = len(x), len(y)
            if n1 == 0 or n2 == 0:
                return 0
            greater = sum(1 for xi in x for yi in y if xi > yi)
            less = sum(1 for xi in x for yi in y if xi < yi)
            return (greater - less) / (n1 * n2)
        
        def compute_effect_size_label_cliff(delta):
            """Classify effect size based on Cliff's delta thresholds"""
            abs_delta = abs(delta)
            if abs_delta < 0.147:
                return "negligible"
            elif abs_delta < 0.33:
                return "small"
            elif abs_delta < 0.474:
                return "medium"
            else:
                return "large"
        
        # Effect size for Chi-square (Cramér's V)
        def cramers_v(contingency_table):
            """Cramér's V: effect size for chi-square tests, ranges from 0 to 1
            For 2x2 tables, equivalent to |phi| coefficient
            """
            chi2 = stats.chi2_contingency(contingency_table)[0]
            n = contingency_table.sum().sum()
            min_dim = min(contingency_table.shape)
            return np.sqrt(chi2 / (n * (min_dim - 1)))
        
        # Cramér's V for acceptance rate
        contingency = pd.crosstab(df['high_mci_heuristic'], df['is_merged'])
        v_acceptance = cramers_v(contingency)
        print(f"    Acceptance (Cramér's V):")
        print(f"      V = {v_acceptance:.3f}")
        # Interpretation: 0.1 = small, 0.3 = medium, 0.5 = large
        if v_acceptance < 0.1:
            v_label = "negligible"
        elif v_acceptance < 0.3:
            v_label = "small"
        elif v_acceptance < 0.5:
            v_label = "medium"
        else:
            v_label = "large"
        print(f"      ({v_label} effect)")
        results['cramers_v_acceptance'] = float(v_acceptance)
        
        # Effect size for review count (using full dataset)
        high_reviews = high_mci['review_count'].dropna()
        low_reviews = low_mci['review_count'].dropna()
        delta_reviews = cliffs_delta(high_reviews, low_reviews)
        effect_size_reviews = compute_effect_size_label_cliff(delta_reviews)
        print(f"    Review count (Cliff's delta):")
        print(f"      δ = {delta_reviews:.3f} ({effect_size_reviews} effect)")
        results['cliffs_delta_reviews'] = float(delta_reviews)
        
        # Effect size for comment count (using full dataset)
        high_comments = high_mci['comment_count'].dropna()
        low_comments = low_mci['comment_count'].dropna()
        delta_comments = cliffs_delta(high_comments, low_comments)
        effect_size_comments = compute_effect_size_label_cliff(delta_comments)
        print(f"    Comment count (Cliff's delta):")
        print(f"      δ = {delta_comments:.3f} ({effect_size_comments} effect)")
        results['cliffs_delta_comments'] = float(delta_comments)
        
        # Effect size for time to merge (merged PRs only, using full dataset)
        high_merged = high_mci[high_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
        low_merged = low_mci[low_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
        high_merged = high_merged[high_merged < 720]  # Remove outliers
        low_merged = low_merged[low_merged < 720]
        
        if len(high_merged) > 0 and len(low_merged) > 0:
            delta_time = cliffs_delta(high_merged, low_merged)
            effect_size_time = compute_effect_size_label_cliff(delta_time)
            print(f"    Time to merge (Cliff's delta, merged PRs only):")
            print(f"      δ = {delta_time:.3f} ({effect_size_time} effect)")
            results['cliffs_delta_time_to_merge'] = float(delta_time)
        
    except ImportError:
        print("    scipy not available, skipping statistical tests")
    
    return results


# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  RQ3: PR-MCI and Review/Outcome Signals")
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
    
    # Split into groups (PRIMARY: heuristic method)
    high_mci = df[df['high_mci_heuristic'] == True].copy()
    low_mci = df[df['high_mci_heuristic'] == False].copy()
    
    print(f"\n       High-MCI PRs (heuristic, PRIMARY): {len(high_mci):,}")
    print(f"       Low-MCI PRs:                       {len(low_mci):,}")
    
    # Robustness check: both methods agree
    if 'high_mci_both' in df.columns:
        high_mci_both_count = df['high_mci_both'].sum()
        print(f"       High-MCI PRs (both methods agree, robustness): {high_mci_both_count:,}")
    
    results = {}
    
    # 1. Acceptance Rates
    print("\n" + "-" * 50)
    print("[1] Acceptance Rates")
    print("-" * 50)
    
    high_accept = high_mci['is_merged'].mean()
    low_accept = low_mci['is_merged'].mean()
    diff = low_accept - high_accept
    
    print(f"\n    High-MCI acceptance rate: {high_accept*100:.1f}%")
    print(f"    Low-MCI acceptance rate:  {low_accept*100:.1f}%")
    print(f"    Difference: {diff*100:.1f} percentage points (Low-MCI higher)")
    
    results['acceptance'] = {
        'high_mci': high_accept,
        'low_mci': low_accept,
        'difference': diff
    }
    
    # 2. Review Counts
    print("\n" + "-" * 50)
    print("[2] Review Counts")
    print("-" * 50)
    
    high_reviews = high_mci['review_count'].describe()
    low_reviews = low_mci['review_count'].describe()
    
    print(f"\n    High-MCI: mean={high_reviews['mean']:.2f}, median={high_reviews['50%']:.1f}, std={high_reviews['std']:.2f}")
    print(f"    Low-MCI:  mean={low_reviews['mean']:.2f}, median={low_reviews['50%']:.1f}, std={low_reviews['std']:.2f}")
    
    results['reviews'] = {
        'high_mci_mean': high_reviews['mean'],
        'low_mci_mean': low_reviews['mean'],
        'high_mci_median': high_reviews['50%'],
        'low_mci_median': low_reviews['50%']
    }
    
    # 3. Comment Counts
    print("\n" + "-" * 50)
    print("[3] Comment Counts")
    print("-" * 50)
    
    high_comments = high_mci['comment_count'].describe()
    low_comments = low_mci['comment_count'].describe()
    
    print(f"\n    High-MCI: mean={high_comments['mean']:.2f}, median={high_comments['50%']:.1f}")
    print(f"    Low-MCI:  mean={low_comments['mean']:.2f}, median={low_comments['50%']:.1f}")
    
    results['comments'] = {
        'high_mci_mean': high_comments['mean'],
        'low_mci_mean': low_comments['mean']
    }
    
    # 4. Time to Merge
    print("\n" + "-" * 50)
    print("[4] Time to Merge (hours, merged PRs only)")
    print("-" * 50)
    
    # Filter to merged PRs and remove outliers (>30 days)
    high_merged = high_mci[high_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
    low_merged = low_mci[low_mci['is_merged'] == True]['time_to_merge_hours'].dropna()
    
    high_merged = high_merged[high_merged < 720]  # < 30 days
    low_merged = low_merged[low_merged < 720]
    
    if len(high_merged) > 0 and len(low_merged) > 0:
        print(f"\n    High-MCI: mean={high_merged.mean():.1f}h, median={high_merged.median():.1f}h (n={len(high_merged):,})")
        print(f"    Low-MCI:  mean={low_merged.mean():.1f}h, median={low_merged.median():.1f}h (n={len(low_merged):,})")
        
        results['time_to_merge'] = {
            'high_mci_mean': high_merged.mean(),
            'low_mci_mean': low_merged.mean(),
            'high_mci_median': high_merged.median(),
            'low_mci_median': low_merged.median()
        }
    
    # 5. Statistical Tests
    print("\n" + "-" * 50)
    print("[5] Statistical Tests")
    print("-" * 50)
    
    stat_results = run_statistical_tests(high_mci, low_mci, df)
    results.update(stat_results)
    
    # Save statistical test results
    if stat_results:
        stat_data = {}
        if 'chi2_acceptance' in stat_results:
            stat_data['chi2_acceptance'] = {
                'statistic': stat_results['chi2_acceptance'].get('chi2', np.nan),
                'p_value': stat_results['chi2_acceptance'].get('p_value', np.nan)
            }
        if 'mw_reviews' in stat_results:
            stat_data['mw_reviews'] = {
                'statistic': stat_results['mw_reviews'].get('statistic', np.nan),
                'p_value': stat_results['mw_reviews'].get('p_value', np.nan)
            }
        if 'mw_comments' in stat_results:
            stat_data['mw_comments'] = {
                'statistic': stat_results['mw_comments'].get('statistic', np.nan),
                'p_value': stat_results['mw_comments'].get('p_value', np.nan)
            }
        if 'mw_time_to_merge' in stat_results:
            stat_data['mw_time_to_merge'] = {
                'statistic': stat_results['mw_time_to_merge'].get('statistic', np.nan),
                'p_value': stat_results['mw_time_to_merge'].get('p_value', np.nan)
            }
        if 'cliffs_delta_reviews' in stat_results:
            stat_data['cliffs_delta_reviews'] = stat_results['cliffs_delta_reviews']
        if 'cliffs_delta_comments' in stat_results:
            stat_data['cliffs_delta_comments'] = stat_results['cliffs_delta_comments']
        if 'cliffs_delta_time_to_merge' in stat_results:
            stat_data['cliffs_delta_time_to_merge'] = stat_results['cliffs_delta_time_to_merge']
        if 'cramers_v_acceptance' in stat_results:
            stat_data['cramers_v_acceptance'] = stat_results['cramers_v_acceptance']
        
        with open(RESULTS_DIR / 'rq3_statistical_tests.json', 'w') as f:
            json.dump(stat_data, f, indent=2)
        print(f"\n    Saved statistical tests to: {RESULTS_DIR / 'rq3_statistical_tests.json'}")
    
    # 6. By Agent Analysis (PRIMARY: heuristic)
    print("\n" + "-" * 50)
    print("[6] Acceptance Rate by Agent and MCI Level (heuristic, PRIMARY)")
    print("-" * 50)
    
    agent_mci_accept = df.groupby(['agent', 'high_mci_heuristic'])['is_merged'].mean().unstack()
    agent_mci_accept.columns = ['Low-MCI', 'High-MCI']
    agent_mci_accept.index = agent_mci_accept.index.map(AGENT_DISPLAY)
    agent_mci_accept['Difference'] = agent_mci_accept['Low-MCI'] - agent_mci_accept['High-MCI']
    
    # Add sample counts
    agent_counts = df.groupby(['agent', 'high_mci_heuristic']).size().unstack()
    agent_counts.index = agent_counts.index.map(AGENT_DISPLAY)
    agent_mci_accept['n_Low-MCI'] = agent_counts[False] if False in agent_counts.columns else 0
    agent_mci_accept['n_High-MCI'] = agent_counts[True] if True in agent_counts.columns else 0
    agent_mci_accept['n_Total'] = agent_mci_accept['n_Low-MCI'] + agent_mci_accept['n_High-MCI']
    
    # Compute statistical tests for each agent
    from scipy import stats
    agent_tests = {}
    for agent_internal, agent_display in AGENT_DISPLAY.items():
        agent_df = df[df['agent'] == agent_internal]
        if len(agent_df) > 0:
            contingency = pd.crosstab(agent_df['high_mci_heuristic'], agent_df['is_merged'])
            if contingency.shape == (2, 2) and contingency.sum().sum() > 0:
                try:
                    chi2, p, dof, expected = stats.chi2_contingency(contingency)
                    agent_tests[agent_display] = {'chi2': float(chi2), 'p_value': float(p)}
                except:
                    agent_tests[agent_display] = {'chi2': np.nan, 'p_value': np.nan}
            else:
                agent_tests[agent_display] = {'chi2': np.nan, 'p_value': np.nan}
    
    # Add statistical test results to the dataframe
    agent_mci_accept['chi2'] = agent_mci_accept.index.map(lambda x: agent_tests.get(x, {}).get('chi2', np.nan))
    agent_mci_accept['p_value'] = agent_mci_accept.index.map(lambda x: agent_tests.get(x, {}).get('p_value', np.nan))
    
    print("\n" + (agent_mci_accept * 100).round(1).to_string())
    print("\n    Statistical tests by agent:")
    for agent in agent_mci_accept.index:
        chi2_val = agent_mci_accept.loc[agent, 'chi2']
        p_val = agent_mci_accept.loc[agent, 'p_value']
        if not np.isnan(chi2_val):
            print(f"      {agent}: chi2={chi2_val:.2f}, p={p_val:.4f}")
    
    agent_mci_accept.to_csv(RESULTS_DIR / 'rq3_acceptance_by_agent_mci.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq3_acceptance_by_agent_mci.csv'}")
    
    results['acceptance_by_agent'] = agent_mci_accept
    results['agent_tests'] = agent_tests
    
    # 6b. By Task Type Analysis (PRIMARY: heuristic)
    print("\n" + "-" * 50)
    print("[6b] Acceptance Rate by Task Type and MCI Level (heuristic, PRIMARY)")
    print("-" * 50)
    
    TASK_DISPLAY = {
        'feat': 'Feature',
        'fix': 'Bug Fix',
        'docs': 'Documentation',
        'test': 'Test',
        'refactor': 'Refactor',
        'chore': 'Chore'
    }
    
    task_mci_accept = df.groupby(['task_type', 'high_mci_heuristic'])['is_merged'].mean().unstack()
    task_mci_accept.columns = ['Low-MCI', 'High-MCI']
    task_mci_accept.index = task_mci_accept.index.map(TASK_DISPLAY)
    task_mci_accept['Difference'] = task_mci_accept['Low-MCI'] - task_mci_accept['High-MCI']
    
    # Add sample counts
    task_counts = df.groupby(['task_type', 'high_mci_heuristic']).size().unstack()
    task_counts.index = task_counts.index.map(TASK_DISPLAY)
    task_mci_accept['n_Low-MCI'] = task_counts[False] if False in task_counts.columns else 0
    task_mci_accept['n_High-MCI'] = task_counts[True] if True in task_counts.columns else 0
    task_mci_accept['n_Total'] = task_mci_accept['n_Low-MCI'] + task_mci_accept['n_High-MCI']
    
    # Compute statistical tests for each task type
    task_tests = {}
    for task_internal, task_display in TASK_DISPLAY.items():
        task_df = df[df['task_type'] == task_internal]
        if len(task_df) > 0:
            contingency = pd.crosstab(task_df['high_mci_heuristic'], task_df['is_merged'])
            if contingency.shape == (2, 2) and contingency.sum().sum() > 0:
                try:
                    chi2, p, dof, expected = stats.chi2_contingency(contingency)
                    task_tests[task_display] = {'chi2': float(chi2), 'p_value': float(p)}
                except:
                    task_tests[task_display] = {'chi2': np.nan, 'p_value': np.nan}
            else:
                task_tests[task_display] = {'chi2': np.nan, 'p_value': np.nan}
    
    # Add statistical test results to the dataframe
    task_mci_accept['chi2'] = task_mci_accept.index.map(lambda x: task_tests.get(x, {}).get('chi2', np.nan))
    task_mci_accept['p_value'] = task_mci_accept.index.map(lambda x: task_tests.get(x, {}).get('p_value', np.nan))
    
    print("\n" + (task_mci_accept * 100).round(1).to_string())
    print("\n    Statistical tests by task type:")
    for task in task_mci_accept.index:
        chi2_val = task_mci_accept.loc[task, 'chi2']
        p_val = task_mci_accept.loc[task, 'p_value']
        if not np.isnan(chi2_val):
            print(f"      {task}: chi2={chi2_val:.2f}, p={p_val:.4f}")
    
    task_mci_accept.to_csv(RESULTS_DIR / 'rq3_acceptance_by_task_mci.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq3_acceptance_by_task_mci.csv'}")
    
    results['acceptance_by_task'] = task_mci_accept
    results['task_tests'] = task_tests
    
    # 6c. Time to Merge by Agent (merged PRs only)
    print("\n" + "-" * 50)
    print("[6c] Time to Merge by Agent and MCI Level (merged PRs only, <30 days)")
    print("-" * 50)
    
    # Filter to merged PRs and remove outliers
    df_merged = df[df['is_merged'] == True].copy()
    df_merged = df_merged[df_merged['time_to_merge_hours'].notna()]
    df_merged = df_merged[df_merged['time_to_merge_hours'] < 720]  # < 30 days
    
    agent_time = df_merged.groupby(['agent', 'high_mci_heuristic'])['time_to_merge_hours'].mean().unstack()
    agent_time.columns = ['Low-MCI', 'High-MCI']
    agent_time.index = agent_time.index.map(AGENT_DISPLAY)
    agent_time['Difference'] = agent_time['High-MCI'] - agent_time['Low-MCI']
    
    # Add sample counts (for merged PRs only)
    agent_time_counts = df_merged.groupby(['agent', 'high_mci_heuristic']).size().unstack()
    agent_time_counts.index = agent_time_counts.index.map(AGENT_DISPLAY)
    agent_time['n_Low-MCI'] = agent_time_counts[False] if False in agent_time_counts.columns else 0
    agent_time['n_High-MCI'] = agent_time_counts[True] if True in agent_time_counts.columns else 0
    agent_time['n_Total'] = agent_time['n_Low-MCI'] + agent_time['n_High-MCI']
    
    # Compute statistical tests for each agent (Mann-Whitney U)
    agent_time_tests = {}
    for agent_internal, agent_display in AGENT_DISPLAY.items():
        agent_df = df_merged[df_merged['agent'] == agent_internal]
        if len(agent_df) > 0:
            high_agent = agent_df[agent_df['high_mci_heuristic'] == True]['time_to_merge_hours'].dropna()
            low_agent = agent_df[agent_df['high_mci_heuristic'] == False]['time_to_merge_hours'].dropna()
            if len(high_agent) > 0 and len(low_agent) > 0:
                try:
                    stat, p = stats.mannwhitneyu(high_agent, low_agent, alternative='two-sided')
                    agent_time_tests[agent_display] = {'statistic': float(stat), 'p_value': float(p)}
                except:
                    agent_time_tests[agent_display] = {'statistic': np.nan, 'p_value': np.nan}
            else:
                agent_time_tests[agent_display] = {'statistic': np.nan, 'p_value': np.nan}
        else:
            agent_time_tests[agent_display] = {'statistic': np.nan, 'p_value': np.nan}
    
    agent_time['mw_stat'] = agent_time.index.map(lambda x: agent_time_tests.get(x, {}).get('statistic', np.nan))
    agent_time['p_value'] = agent_time.index.map(lambda x: agent_time_tests.get(x, {}).get('p_value', np.nan))
    
    print("\n" + agent_time.round(1).to_string())
    agent_time.to_csv(RESULTS_DIR / 'rq3_time_to_merge_by_agent_mci.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq3_time_to_merge_by_agent_mci.csv'}")
    results['time_to_merge_by_agent'] = agent_time
    
    # 6d. Time to Merge by Task Type (merged PRs only)
    print("\n" + "-" * 50)
    print("[6d] Time to Merge by Task Type and MCI Level (merged PRs only, <30 days)")
    print("-" * 50)
    
    task_time = df_merged.groupby(['task_type', 'high_mci_heuristic'])['time_to_merge_hours'].mean().unstack()
    task_time.columns = ['Low-MCI', 'High-MCI']
    task_time.index = task_time.index.map(TASK_DISPLAY)
    task_time['Difference'] = task_time['High-MCI'] - task_time['Low-MCI']
    
    # Add sample counts (for merged PRs only)
    task_time_counts = df_merged.groupby(['task_type', 'high_mci_heuristic']).size().unstack()
    task_time_counts.index = task_time_counts.index.map(TASK_DISPLAY)
    task_time['n_Low-MCI'] = task_time_counts[False] if False in task_time_counts.columns else 0
    task_time['n_High-MCI'] = task_time_counts[True] if True in task_time_counts.columns else 0
    task_time['n_Total'] = task_time['n_Low-MCI'] + task_time['n_High-MCI']
    
    # Compute statistical tests for each task type (Mann-Whitney U)
    task_time_tests = {}
    for task_internal, task_display in TASK_DISPLAY.items():
        task_df = df_merged[df_merged['task_type'] == task_internal]
        if len(task_df) > 0:
            high_task = task_df[task_df['high_mci_heuristic'] == True]['time_to_merge_hours'].dropna()
            low_task = task_df[task_df['high_mci_heuristic'] == False]['time_to_merge_hours'].dropna()
            if len(high_task) > 0 and len(low_task) > 0:
                try:
                    stat, p = stats.mannwhitneyu(high_task, low_task, alternative='two-sided')
                    task_time_tests[task_display] = {'statistic': float(stat), 'p_value': float(p)}
                except:
                    task_time_tests[task_display] = {'statistic': np.nan, 'p_value': np.nan}
            else:
                task_time_tests[task_display] = {'statistic': np.nan, 'p_value': np.nan}
        else:
            task_time_tests[task_display] = {'statistic': np.nan, 'p_value': np.nan}
    
    task_time['mw_stat'] = task_time.index.map(lambda x: task_time_tests.get(x, {}).get('statistic', np.nan))
    task_time['p_value'] = task_time.index.map(lambda x: task_time_tests.get(x, {}).get('p_value', np.nan))
    
    print("\n" + task_time.round(1).to_string())
    task_time.to_csv(RESULTS_DIR / 'rq3_time_to_merge_by_task_mci.csv')
    print(f"\n    Saved to: {RESULTS_DIR / 'rq3_time_to_merge_by_task_mci.csv'}")
    results['time_to_merge_by_task'] = task_time
    
    # Robustness check: both methods agree
    if 'high_mci_both' in df.columns:
        print("\n" + "-" * 50)
        print("[6b] Acceptance Rate by Agent (both methods agree, robustness)")
        print("-" * 50)
        
        agent_mci_accept_both = df.groupby(['agent', 'high_mci_both'])['is_merged'].mean().unstack()
        agent_mci_accept_both.columns = ['Low-MCI', 'High-MCI']
        agent_mci_accept_both.index = agent_mci_accept_both.index.map(AGENT_DISPLAY)
        agent_mci_accept_both['Difference'] = agent_mci_accept_both['Low-MCI'] - agent_mci_accept_both['High-MCI']
        
        print("\n" + (agent_mci_accept_both * 100).round(1).to_string())
        
        agent_mci_accept_both.to_csv(RESULTS_DIR / 'rq3_acceptance_by_agent_mci_both.csv')
        print(f"\n    Saved to: {RESULTS_DIR / 'rq3_acceptance_by_agent_mci_both.csv'}")
    
    # Save summary statistics
    print("\n" + "-" * 50)
    print("[7] Saving Summary Statistics")
    print("-" * 50)
    
    summary_high = high_mci[['review_count', 'comment_count', 'time_to_merge_hours', 'is_merged']].describe().T
    summary_low = low_mci[['review_count', 'comment_count', 'time_to_merge_hours', 'is_merged']].describe().T
    
    summary_high.to_csv(RESULTS_DIR / 'rq3_summary_high_mci.csv')
    summary_low.to_csv(RESULTS_DIR / 'rq3_summary_low_mci.csv')
    print(f"    Saved to: {RESULTS_DIR / 'rq3_summary_high_mci.csv'}")
    print(f"    Saved to: {RESULTS_DIR / 'rq3_summary_low_mci.csv'}")
    
    # Summary for paper
    print("\n" + "=" * 70)
    print("  RQ3 Key Findings (for paper)")
    print("=" * 70)
    
    print(f"""
    * Acceptance Rate:
      - High-MCI PRs: {high_accept*100:.1f}%
      - Low-MCI PRs: {low_accept*100:.1f}%
      - Difference: {diff*100:.1f} percentage points
    
    * Review Count:
      - High-MCI PRs receive {results['reviews']['high_mci_mean']:.2f} reviews on average
      - Low-MCI PRs receive {results['reviews']['low_mci_mean']:.2f} reviews on average
    """)
    
    if 'time_to_merge' in results:
        print(f"""    * Time to Merge (merged PRs only):
      - High-MCI: {results['time_to_merge']['high_mci_mean']:.1f} hours (median: {results['time_to_merge']['high_mci_median']:.1f}h)
      - Low-MCI: {results['time_to_merge']['low_mci_mean']:.1f} hours (median: {results['time_to_merge']['low_mci_median']:.1f}h)
    """)
    
    if 'chi2_acceptance' in results:
        sig = "significant" if results['chi2_acceptance']['p_value'] < 0.05 else "not significant"
        print(f"""    * Statistical Significance:
      - Acceptance difference is {sig} (chi2 = {results['chi2_acceptance']['chi2']:.2f}, p = {results['chi2_acceptance']['p_value']:.4f})
    """)
    
    # 8. Regression Analysis (controlling for confounds)
    print("\n" + "-" * 50)
    print("[8] Regression Analysis (controlling for confounds)")
    print("-" * 50)
    
    try:
        from sklearn.linear_model import LogisticRegression
        from sklearn.preprocessing import StandardScaler
        import statsmodels.api as sm
        from statsmodels.formula.api import logit, ols
        
        # Prepare data for regression
        reg_df = df.copy()
        reg_df = reg_df.dropna(subset=['is_merged', 'high_mci_heuristic', 'total_churn', 'files_changed', 'task_type', 'agent'])
        
        # Create log-transformed variables
        reg_df['log_churn'] = np.log1p(reg_df['total_churn'])
        reg_df['log_files'] = np.log1p(reg_df['files_changed'])
        reg_df['high_mci_binary'] = reg_df['high_mci_heuristic'].astype(int)
        # Convert is_merged to integer (0/1) for logistic regression
        reg_df['is_merged_int'] = reg_df['is_merged'].astype(int)
        
        # Logistic regression for acceptance rate
        print("\n    [8a] Logistic Regression: Acceptance Rate")
        formula_accept = 'is_merged_int ~ high_mci_binary + log_churn + log_files + C(task_type) + C(agent)'
        try:
            model_accept = logit(formula_accept, data=reg_df).fit(disp=0)
            
            # Calculate pseudo-R² (McFadden's and Nagelkerke's)
            # McFadden's pseudo-R² = 1 - (LL_model / LL_null)
            ll_model = model_accept.llf
            ll_null = model_accept.llnull
            mcfadden_r2 = 1 - (ll_model / ll_null)
            
            # Nagelkerke's pseudo-R² = (1 - (L0/L1)^(2/n)) / (1 - L0^(2/n))
            # Where L0 = exp(LL_null), L1 = exp(LL_model)
            # Simplified: R² = (1 - exp(2*(LL_null - LL_model)/n)) / (1 - exp(2*LL_null/n))
            n = len(reg_df)
            numerator = 1 - np.exp(2 * (ll_null - ll_model) / n)
            denominator = 1 - np.exp(2 * ll_null / n)
            nagelkerke_r2 = numerator / denominator if denominator != 0 else mcfadden_r2
            
            # Calculate odds ratios
            odds_ratios = {k: np.exp(v) for k, v in model_accept.params.items()}
            
            print(f"        Model fit: AIC = {model_accept.aic:.2f}")
            print(f"        Pseudo-R-squared (McFadden) = {mcfadden_r2:.4f}")
            print(f"        Pseudo-R-squared (Nagelkerke) = {nagelkerke_r2:.4f}")
            print(f"        High-MCI coefficient: {model_accept.params['high_mci_binary']:.4f} (p={model_accept.pvalues['high_mci_binary']:.4f})")
            print(f"        High-MCI odds ratio: {odds_ratios['high_mci_binary']:.4f}")
            
            # Save results
            accept_results = {
                'aic': float(model_accept.aic),
                'pseudo_r2_mcfadden': float(mcfadden_r2),
                'pseudo_r2_nagelkerke': float(nagelkerke_r2),
                'coefficients': {k: {'coef': float(v), 'p_value': float(model_accept.pvalues.get(k, np.nan)), 'odds_ratio': float(odds_ratios.get(k, np.nan))} 
                                for k, v in model_accept.params.items()},
                'n_observations': int(len(reg_df))
            }
            with open(RESULTS_DIR / 'rq3_regression_acceptance.json', 'w') as f:
                json.dump(accept_results, f, indent=2)
            print(f"        Saved to: {RESULTS_DIR / 'rq3_regression_acceptance.json'}")
            results['regression_acceptance'] = accept_results
        except Exception as e:
            print(f"        Error fitting logistic regression: {e}")
        
        # Linear regression for time-to-merge (merged PRs only)
        print("\n    [8b] Linear Regression: Time to Merge (merged PRs only)")
        merged_df = reg_df[reg_df['is_merged'] == True].copy()
        merged_df = merged_df[merged_df['time_to_merge_hours'].notna()]
        merged_df = merged_df[merged_df['time_to_merge_hours'] < 720]  # Remove outliers
        
        if len(merged_df) > 100:  # Need sufficient sample size
            merged_df['log_time'] = np.log1p(merged_df['time_to_merge_hours'])
            formula_time = 'log_time ~ high_mci_binary + log_churn + log_files + C(task_type) + C(agent)'
            try:
                model_time = ols(formula_time, data=merged_df).fit()
                
                # Calculate Cohen's f² for overall model
                r2 = model_time.rsquared
                cohens_f2 = r2 / (1 - r2) if r2 < 1 else np.inf
                
                print(f"        Model fit: R-squared = {r2:.4f}, Adjusted R-squared = {model_time.rsquared_adj:.4f}")
                print(f"        Cohen's f-squared = {cohens_f2:.4f}")
                print(f"        High-MCI coefficient: {model_time.params['high_mci_binary']:.4f} (p={model_time.pvalues['high_mci_binary']:.4f})")
                
                # Save results
                time_results = {
                    'rsquared': float(r2),
                    'rsquared_adj': float(model_time.rsquared_adj),
                    'cohens_f2': float(cohens_f2),
                    'coefficients': {k: {'coef': float(v), 'p_value': float(model_time.pvalues.get(k, np.nan))} 
                                    for k, v in model_time.params.items()},
                    'n_observations': int(len(merged_df))
                }
                with open(RESULTS_DIR / 'rq3_regression_time_to_merge.json', 'w') as f:
                    json.dump(time_results, f, indent=2)
                print(f"        Saved to: {RESULTS_DIR / 'rq3_regression_time_to_merge.json'}")
                results['regression_time_to_merge'] = time_results
            except Exception as e:
                print(f"        Error fitting time-to-merge regression: {e}")
        else:
            print(f"        Insufficient merged PRs for regression (n={len(merged_df)})")
        
        # Linear regression for comment count
        print("\n    [8c] Linear Regression: Comment Count")
        comment_df = reg_df[reg_df['comment_count'].notna()].copy()
        comment_df['log_comments'] = np.log1p(comment_df['comment_count'])
        formula_comments = 'log_comments ~ high_mci_binary + log_churn + log_files + C(task_type) + C(agent)'
        try:
            model_comments = ols(formula_comments, data=comment_df).fit()
            
            # Calculate Cohen's f² for overall model
            r2 = model_comments.rsquared
            cohens_f2 = r2 / (1 - r2) if r2 < 1 else np.inf
            
            print(f"        Model fit: R-squared = {r2:.4f}, Adjusted R-squared = {model_comments.rsquared_adj:.4f}")
            print(f"        Cohen's f-squared = {cohens_f2:.4f}")
            print(f"        High-MCI coefficient: {model_comments.params['high_mci_binary']:.4f} (p={model_comments.pvalues['high_mci_binary']:.4f})")
            
            # Save results
            comments_results = {
                'rsquared': float(r2),
                'rsquared_adj': float(model_comments.rsquared_adj),
                'cohens_f2': float(cohens_f2),
                'coefficients': {k: {'coef': float(v), 'p_value': float(model_comments.pvalues.get(k, np.nan))} 
                                for k, v in model_comments.params.items()},
                'n_observations': int(len(comment_df))
            }
            with open(RESULTS_DIR / 'rq3_regression_comments.json', 'w') as f:
                json.dump(comments_results, f, indent=2)
            print(f"        Saved to: {RESULTS_DIR / 'rq3_regression_comments.json'}")
            results['regression_comments'] = comments_results
        except Exception as e:
            print(f"        Error fitting comment count regression: {e}")
            
    except ImportError:
        print("    statsmodels not available, skipping regression analysis")
        print("    Install with: pip install statsmodels")
    
    print(f"\n  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return results


if __name__ == "__main__":
    results = main()

