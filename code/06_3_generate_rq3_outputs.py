"""
Step 6.3: Generate RQ3 LaTeX Tables
Generate outputs for RQ3: Correlation between PR-MCI and Review/Outcome Signals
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
TABLES_DIR = Path("./tables")

TABLES_DIR.mkdir(parents=True, exist_ok=True)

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

# ==========================================
# LATEX TABLES
# ==========================================

def generate_rq3_tables():
    """Generate RQ3 LaTeX tables"""
    print("\n" + "-" * 50)
    print("Generating RQ3 LaTeX Tables")
    print("-" * 50)
    
    # Table: Summary Statistics (RQ3) - ENHANCED with statistical tests and breakdowns
    print("\n[1] table_summary_stats.tex")
    if (RESULTS_DIR / 'rq3_summary_high_mci.csv').exists() and (RESULTS_DIR / 'rq3_summary_low_mci.csv').exists():
        summary_high = pd.read_csv(RESULTS_DIR / 'rq3_summary_high_mci.csv', index_col=0)
        summary_low = pd.read_csv(RESULTS_DIR / 'rq3_summary_low_mci.csv', index_col=0)
        
        # Load main data to get acceptance rates
        df = load_data_with_mci()
        high_accept = df[df['high_mci'] == True]['is_merged'].mean()
        low_accept = df[df['high_mci'] == False]['is_merged'].mean()
        
        # Load statistical tests
        stat_tests = {}
        if (RESULTS_DIR / 'rq3_statistical_tests.json').exists():
            with open(RESULTS_DIR / 'rq3_statistical_tests.json', 'r') as f:
                stat_tests = json.load(f)
        
        # Load acceptance by agent
        agent_accept = None
        if (RESULTS_DIR / 'rq3_acceptance_by_agent_mci.csv').exists():
            agent_accept = pd.read_csv(RESULTS_DIR / 'rq3_acceptance_by_agent_mci.csv', index_col=0)
        
        # Load acceptance by task
        task_accept = None
        if (RESULTS_DIR / 'rq3_acceptance_by_task_mci.csv').exists():
            task_accept = pd.read_csv(RESULTS_DIR / 'rq3_acceptance_by_task_mci.csv', index_col=0)
        
        # Load time to merge by agent
        agent_time = None
        if (RESULTS_DIR / 'rq3_time_to_merge_by_agent_mci.csv').exists():
            agent_time = pd.read_csv(RESULTS_DIR / 'rq3_time_to_merge_by_agent_mci.csv', index_col=0)
        
        # Load time to merge by task
        task_time = None
        if (RESULTS_DIR / 'rq3_time_to_merge_by_task_mci.csv').exists():
            task_time = pd.read_csv(RESULTS_DIR / 'rq3_time_to_merge_by_task_mci.csv', index_col=0)
        
        # Format p-value and determine if significant
        def format_pvalue(p):
            if p < 0.001:
                return "$<$0.001"
            elif p < 0.01:
                return f"{p:.3f}"
            else:
                return f"{p:.3f}"
        
        def is_significant(p):
            """Check if p-value is significant (p < 0.05)"""
            return not np.isnan(p) and p < 0.05
        
        def format_pvalue_bold(p):
            """Format p-value, bold if significant"""
            p_str = format_pvalue(p)
            if is_significant(p):
                return f"\\textbf{{{p_str}}}"
            return p_str
        
        def classify_effect_size_cliff(delta):
            """Classify Cliff's delta into effect size categories"""
            if np.isnan(delta):
                return "--"
            abs_delta = abs(delta)
            if abs_delta < 0.147:
                return "Negligible"
            elif abs_delta < 0.33:
                return "Small"
            elif abs_delta < 0.474:
                return "Medium"
            else:
                return "Large"
        
        def classify_effect_size_cramers_v(v):
            """Classify Cramér's V into effect size categories"""
            if np.isnan(v):
                return "--"
            if v < 0.1:
                return "Negligible"
            elif v < 0.3:
                return "Small"
            elif v < 0.5:
                return "Medium"
            else:
                return "Large"
        
        def compute_cliffs_delta(x, y):
            """Compute Cliff's delta for two groups"""
            x, y = list(x), list(y)
            n1, n2 = len(x), len(y)
            if n1 == 0 or n2 == 0:
                return np.nan
            greater = sum(1 for xi in x for yi in y if xi > yi)
            less = sum(1 for xi in x for yi in y if xi < yi)
            return (greater - less) / (n1 * n2)
        
        def compute_cramers_v(contingency_table):
            """Compute Cramér's V from a 2x2 contingency table"""
            try:
                from scipy.stats import chi2_contingency
                chi2 = chi2_contingency(contingency_table)[0]
                n = contingency_table.sum().sum()
                min_dim = min(contingency_table.shape)
                return np.sqrt(chi2 / (n * (min_dim - 1)))
            except:
                return np.nan
        
        def is_non_negligible_effect(effect_size_str):
            """Check if effect size is non-negligible"""
            if effect_size_str == "--" or effect_size_str == "Negligible" or effect_size_str == "negligible":
                return False
            return True
        
        def highlight_high_mci(high_val, low_val, p_val, metric_type='lower_is_worse', fmt='.1f', effect_size_str=None):
            """
            Highlight High-MCI cell with red if significantly worse AND effect size is non-negligible.
            metric_type: 'lower_is_worse' (acceptance, reviews, comments) or 'higher_is_worse' (time to merge)
            fmt: format string for the value (e.g., '.1f', '.2f')
            effect_size_str: effect size label (e.g., 'small', 'negligible')
            """
            formatted_val = f"{high_val:{fmt}}"
            # Only color if BOTH p is significant AND effect size is non-negligible
            if not is_significant(p_val):
                return formatted_val
            
            # Check effect size if provided
            if effect_size_str is not None and not is_non_negligible_effect(effect_size_str):
                return formatted_val
            
            is_worse = False
            if metric_type == 'lower_is_worse':
                is_worse = high_val < low_val
            elif metric_type == 'higher_is_worse':
                is_worse = high_val > low_val
            
            if is_worse:
                return f"\\cellcolor{{ored!50}}{formatted_val}"
            return formatted_val
        
        def format_effect_size_bold(effect_size_str):
            """Format effect size, bold if non-negligible"""
            if effect_size_str == "--":
                return "--"
            if is_non_negligible_effect(effect_size_str):
                return f"\\textbf{{{effect_size_str}}}"
            return effect_size_str
        
        # Load regression results for effect sizes
        regression_accept = {}
        regression_time = {}
        regression_comments = {}
        if (RESULTS_DIR / 'rq3_regression_acceptance.json').exists():
            with open(RESULTS_DIR / 'rq3_regression_acceptance.json', 'r') as f:
                regression_accept = json.load(f)
        if (RESULTS_DIR / 'rq3_regression_time_to_merge.json').exists():
            with open(RESULTS_DIR / 'rq3_regression_time_to_merge.json', 'r') as f:
                regression_time = json.load(f)
        if (RESULTS_DIR / 'rq3_regression_comments.json').exists():
            with open(RESULTS_DIR / 'rq3_regression_comments.json', 'r') as f:
                regression_comments = json.load(f)
        
        # Build comprehensive table
        latex = """\\begin{table}[t]
\\centering
\\caption{Review and Outcome Metrics by MCI Level. \\setlength{\\fboxsep}{1.5pt}\\colorbox{ored!50}{Highlighted} values indicate statistically significant differences between High-MCI and Low-MCI PRs with non-negligible effect sizes. See \\S\\ref{sec:methods} for statistical test details.}
\\vspace{-0.4cm}
\\label{tab:summary_stats}
\\begin{adjustbox}{width=\\columnwidth,center}
\\begin{tabular}{p{2.3cm}rrrp{1.2cm}rr}
\\toprule
\\textbf{Metric} & \\textbf{Low-MCI} & \\textbf{High-MCI} & \\textbf{$p$-value} & \\textbf{Effect~Size} & \\textbf{\\# (Low)} & \\textbf{\\# (High)} \\\\
\\midrule
"""
        # Note: We'll need to add \usepackage{xcolor} to the LaTeX preamble for cell coloring
        # Get overall sample sizes
        high_mci_count = len(df[df['high_mci'] == True])
        low_mci_count = len(df[df['high_mci'] == False])
        
        # Overall metrics with consistent statistical tests and effect sizes
        # Acceptance Rate: Chi-square (categorical data) + Cramér's V
        chi2_p = stat_tests.get('chi2_acceptance', {}).get('p_value', np.nan)
        cramers_v = stat_tests.get('cramers_v_acceptance', np.nan)
        high_accept_pct = high_accept * 100
        low_accept_pct = low_accept * 100
        effect_size_str_accept = classify_effect_size_cramers_v(cramers_v)
        high_accept_formatted = highlight_high_mci(high_accept_pct, low_accept_pct, chi2_p, 'lower_is_worse', '.1f', effect_size_str_accept)
        effect_size_str_accept_formatted = format_effect_size_bold(effect_size_str_accept)
        latex += f"Acceptance~Rate~(\\%) & {low_accept_pct:.1f} & {high_accept_formatted} & {format_pvalue_bold(chi2_p)} & {effect_size_str_accept_formatted} & {low_mci_count:,} & {high_mci_count:,} \\\\\n"
        
        # Time to Merge: Mann-Whitney U (continuous, non-normal, merged PRs only) + Cliff's delta
        mw_time_p = stat_tests.get('mw_time_to_merge', {}).get('p_value', np.nan)
        cliffs_delta_time = stat_tests.get('cliffs_delta_time_to_merge', np.nan)
        low_merged_count = len(df[(df['is_merged'] == True) & (df['high_mci'] == False)])
        high_merged_count = len(df[(df['is_merged'] == True) & (df['high_mci'] == True)])
        low_time = summary_low.loc['time_to_merge_hours', 'mean']
        high_time = summary_high.loc['time_to_merge_hours', 'mean']
        if not np.isnan(mw_time_p):
            effect_size_str_time = classify_effect_size_cliff(cliffs_delta_time)
            high_time_formatted = highlight_high_mci(high_time, low_time, mw_time_p, 'higher_is_worse', '.1f', effect_size_str_time)
            effect_size_str_time_formatted = format_effect_size_bold(effect_size_str_time)
            latex += f"Mean~Time~to~Merge~(h) & {low_time:.1f} & {high_time_formatted} & {format_pvalue_bold(mw_time_p)} & {effect_size_str_time_formatted} & {low_merged_count:,} & {high_merged_count:,} \\\\\n"
        else:
            latex += f"Mean~Time~to~Merge~(h) & {low_time:.1f} & {high_time:.1f} & -- & -- & {low_merged_count:,} & {high_merged_count:,} \\\\\n"
        
        # Review Count: Mann-Whitney U (continuous, non-normal) + Cliff's delta
        mw_p = stat_tests.get('mw_reviews', {}).get('p_value', np.nan)
        cliffs_delta_reviews = stat_tests.get('cliffs_delta_reviews', np.nan)
        low_review = summary_low.loc['review_count', 'mean']
        high_review = summary_high.loc['review_count', 'mean']
        effect_size_str_reviews = classify_effect_size_cliff(cliffs_delta_reviews)
        high_review_formatted = highlight_high_mci(high_review, low_review, mw_p, 'lower_is_worse', '.2f', effect_size_str_reviews)
        effect_size_str_reviews_formatted = format_effect_size_bold(effect_size_str_reviews)
        latex += f"Mean~\\#~Review & {low_review:.2f} & {high_review_formatted} & {format_pvalue_bold(mw_p)} & {effect_size_str_reviews_formatted} & {low_mci_count:,} & {high_mci_count:,} \\\\\n"
        
        # Comment Count: Mann-Whitney U (continuous, non-normal) + Cliff's delta
        mw_comments_p = stat_tests.get('mw_comments', {}).get('p_value', np.nan)
        cliffs_delta_comments = stat_tests.get('cliffs_delta_comments', np.nan)
        low_comment = summary_low.loc['comment_count', 'mean']
        high_comment = summary_high.loc['comment_count', 'mean']
        if not np.isnan(mw_comments_p):
            effect_size_str_comments = classify_effect_size_cliff(cliffs_delta_comments)
            high_comment_formatted = highlight_high_mci(high_comment, low_comment, mw_comments_p, 'lower_is_worse', '.2f', effect_size_str_comments)
            effect_size_str_comments_formatted = format_effect_size_bold(effect_size_str_comments)
            latex += f"Mean~\\#~Comment & {low_comment:.2f} & {high_comment_formatted} & {format_pvalue_bold(mw_comments_p)} & {effect_size_str_comments_formatted} & {low_mci_count:,} & {high_mci_count:,} \\\\\n"
        else:
            latex += f"Mean~\\#~Comment & {low_comment:.2f} & {high_comment:.2f} & -- & -- & {low_mci_count:,} & {high_mci_count:,} \\\\\n"
        
        latex += """\\hline
\\hline
\\multicolumn{7}{c}{\\textbf{Acceptance Rate by Agent (\\%)}} \\\\ 
\\hline
"""
        if agent_accept is not None:
            for agent in agent_accept.index:
                low_val = agent_accept.loc[agent, 'Low-MCI'] * 100
                high_val = agent_accept.loc[agent, 'High-MCI'] * 100
                n_low = int(agent_accept.loc[agent, 'n_Low-MCI']) if 'n_Low-MCI' in agent_accept.columns else 0
                n_high = int(agent_accept.loc[agent, 'n_High-MCI']) if 'n_High-MCI' in agent_accept.columns else 0
                agent_name = agent
                # Get statistical test results
                p_val = agent_accept.loc[agent, 'p_value'] if 'p_value' in agent_accept.columns else np.nan
                # Compute effect size (Cramér's V) for this agent
                # Map display name back to internal name
                AGENT_DISPLAY_REVERSE = {
                    'Claude Code': 'Claude_Code',
                    'GitHub Copilot': 'Copilot',
                    'Cursor': 'Cursor',
                    'Devin': 'Devin',
                    'OpenAI Codex': 'OpenAI_Codex'
                }
                agent_internal = AGENT_DISPLAY_REVERSE.get(agent, agent)
                agent_df = df[df['agent'] == agent_internal]
                if len(agent_df) > 0:
                    try:
                        # Use high_mci_heuristic (always available)
                        high_mci_col = 'high_mci_heuristic'
                        contingency = pd.crosstab(agent_df[high_mci_col], agent_df['is_merged'])
                        # Check if we have a valid 2x2 table
                        if contingency.shape[0] == 2 and contingency.shape[1] == 2 and contingency.sum().sum() > 0:
                            v = compute_cramers_v(contingency)
                            if not np.isnan(v) and v >= 0:
                                effect_size_str = classify_effect_size_cramers_v(v)
                            else:
                                effect_size_str = "--"
                        else:
                            effect_size_str = "--"
                    except Exception as e:
                        effect_size_str = "--"
                else:
                    effect_size_str = "--"
                
                effect_size_str_formatted = format_effect_size_bold(effect_size_str)
                if not np.isnan(p_val):
                    high_val_formatted = highlight_high_mci(high_val, low_val, p_val, 'lower_is_worse', '.1f', effect_size_str)
                    latex += f"{agent_name} & {low_val:.1f} & {high_val_formatted} & {format_pvalue_bold(p_val)} & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
                else:
                    latex += f"{agent_name} & {low_val:.1f} & {high_val:.1f} & -- & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
        
        latex += """\\hline
\\hline
\\multicolumn{7}{c}{\\textbf{Acceptance Rate by Task Type (\\%)}} \\\\
\\hline
"""
        if task_accept is not None:
            for task in task_accept.index:
                low_val = task_accept.loc[task, 'Low-MCI'] * 100
                high_val = task_accept.loc[task, 'High-MCI'] * 100
                n_low = int(task_accept.loc[task, 'n_Low-MCI']) if 'n_Low-MCI' in task_accept.columns else 0
                n_high = int(task_accept.loc[task, 'n_High-MCI']) if 'n_High-MCI' in task_accept.columns else 0
                task_name = task
                # Get statistical test results
                p_val = task_accept.loc[task, 'p_value'] if 'p_value' in task_accept.columns else np.nan
                # Compute effect size (Cramér's V) for this task type
                # Map display name back to internal name
                TASK_DISPLAY_REVERSE = {
                    'Feature': 'feat',
                    'Bug Fix': 'fix',
                    'Documentation': 'docs',
                    'Test': 'test',
                    'Refactor': 'refactor',
                    'Chore': 'chore'
                }
                task_internal = TASK_DISPLAY_REVERSE.get(task, task.lower())
                task_df = df[df['task_type'] == task_internal]
                if len(task_df) > 0:
                    try:
                        # Use high_mci_heuristic (always available)
                        high_mci_col = 'high_mci_heuristic'
                        contingency = pd.crosstab(task_df[high_mci_col], task_df['is_merged'])
                        # Check if we have a valid 2x2 table
                        if contingency.shape[0] == 2 and contingency.shape[1] == 2 and contingency.sum().sum() > 0:
                            v = compute_cramers_v(contingency)
                            if not np.isnan(v) and v >= 0:
                                effect_size_str = classify_effect_size_cramers_v(v)
                            else:
                                effect_size_str = "--"
                        else:
                            effect_size_str = "--"
                    except Exception as e:
                        effect_size_str = "--"
                else:
                    effect_size_str = "--"
                
                effect_size_str_formatted = format_effect_size_bold(effect_size_str)
                if not np.isnan(p_val):
                    high_val_formatted = highlight_high_mci(high_val, low_val, p_val, 'lower_is_worse', '.1f', effect_size_str)
                    latex += f"{task_name} & {low_val:.1f} & {high_val_formatted} & {format_pvalue_bold(p_val)} & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
                else:
                    latex += f"{task_name} & {low_val:.1f} & {high_val:.1f} & -- & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
        
        latex += """\\hline
\\hline
\\multicolumn{7}{c}{\\textbf{Time to Merge (h) by Agent (merged PRs only)}} \\\\
\\hline
"""
        if agent_time is not None:
            for agent in agent_time.index:
                low_val = agent_time.loc[agent, 'Low-MCI']
                high_val = agent_time.loc[agent, 'High-MCI']
                n_low = int(agent_time.loc[agent, 'n_Low-MCI']) if 'n_Low-MCI' in agent_time.columns else 0
                n_high = int(agent_time.loc[agent, 'n_High-MCI']) if 'n_High-MCI' in agent_time.columns else 0
                agent_name = agent
                # Get statistical test results
                p_val = agent_time.loc[agent, 'p_value'] if 'p_value' in agent_time.columns else np.nan
                # Compute effect size (Cliff's delta) for this agent's time to merge
                agent_internal = AGENT_DISPLAY_REVERSE.get(agent, agent)
                agent_merged_df = df[(df['agent'] == agent_internal) & (df['is_merged'] == True) & (df['time_to_merge_hours'].notna()) & (df['time_to_merge_hours'] < 720)]
                if len(agent_merged_df) > 0:
                    try:
                        # Use high_mci_heuristic (always available)
                        high_mci_col = 'high_mci_heuristic'
                        high_time = agent_merged_df[agent_merged_df[high_mci_col] == True]['time_to_merge_hours']
                        low_time = agent_merged_df[agent_merged_df[high_mci_col] == False]['time_to_merge_hours']
                        if len(high_time) > 0 and len(low_time) > 0:
                            delta = compute_cliffs_delta(high_time, low_time)
                            if not np.isnan(delta):
                                effect_size_str = classify_effect_size_cliff(delta)
                            else:
                                effect_size_str = "--"
                        else:
                            effect_size_str = "--"
                    except Exception as e:
                        effect_size_str = "--"
                else:
                    effect_size_str = "--"
                
                effect_size_str_formatted = format_effect_size_bold(effect_size_str)
                if not np.isnan(p_val):
                    high_val_formatted = highlight_high_mci(high_val, low_val, p_val, 'higher_is_worse', '.1f', effect_size_str)
                    latex += f"{agent_name} & {low_val:.1f} & {high_val_formatted} & {format_pvalue_bold(p_val)} & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
                else:
                    latex += f"{agent_name} & {low_val:.1f} & {high_val:.1f} & -- & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
        
        latex += """\\hline
\\hline
\\multicolumn{7}{c}{\\textbf{Time to Merge (h) by Task Type (merged PRs only)}} \\\\
\\hline
"""
        if task_time is not None:
            for task in task_time.index:
                low_val = task_time.loc[task, 'Low-MCI']
                high_val = task_time.loc[task, 'High-MCI']
                n_low = int(task_time.loc[task, 'n_Low-MCI']) if 'n_Low-MCI' in task_time.columns else 0
                n_high = int(task_time.loc[task, 'n_High-MCI']) if 'n_High-MCI' in task_time.columns else 0
                task_name = task
                # Get statistical test results
                p_val = task_time.loc[task, 'p_value'] if 'p_value' in task_time.columns else np.nan
                # Compute effect size (Cliff's delta) for this task type's time to merge
                # Map display name back to internal name
                TASK_DISPLAY_REVERSE = {
                    'Feature': 'feat',
                    'Bug Fix': 'fix',
                    'Documentation': 'docs',
                    'Test': 'test',
                    'Refactor': 'refactor',
                    'Chore': 'chore'
                }
                task_internal = TASK_DISPLAY_REVERSE.get(task, task.lower())
                task_merged_df = df[(df['task_type'] == task_internal) & (df['is_merged'] == True) & (df['time_to_merge_hours'].notna()) & (df['time_to_merge_hours'] < 720)]
                if len(task_merged_df) > 0:
                    try:
                        # Use high_mci_heuristic (always available)
                        high_mci_col = 'high_mci_heuristic'
                        high_time = task_merged_df[task_merged_df[high_mci_col] == True]['time_to_merge_hours']
                        low_time = task_merged_df[task_merged_df[high_mci_col] == False]['time_to_merge_hours']
                        if len(high_time) > 0 and len(low_time) > 0:
                            delta = compute_cliffs_delta(high_time, low_time)
                            if not np.isnan(delta):
                                effect_size_str = classify_effect_size_cliff(delta)
                            else:
                                effect_size_str = "--"
                        else:
                            effect_size_str = "--"
                    except Exception as e:
                        effect_size_str = "--"
                else:
                    effect_size_str = "--"
                
                effect_size_str_formatted = format_effect_size_bold(effect_size_str)
                if not np.isnan(p_val):
                    high_val_formatted = highlight_high_mci(high_val, low_val, p_val, 'higher_is_worse', '.1f', effect_size_str)
                    latex += f"{task_name} & {low_val:.1f} & {high_val_formatted} & {format_pvalue_bold(p_val)} & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
                else:
                    latex += f"{task_name} & {low_val:.1f} & {high_val:.1f} & -- & {effect_size_str_formatted} & {n_low:,} & {n_high:,} \\\\\n"
        
        latex += """\\bottomrule
\\end{tabular}
\\end{adjustbox}
\\end{table}
"""
        with open(TABLES_DIR / 'table_summary_stats.tex', 'w') as f:
            f.write(latex)
        print("    Saved!")
    else:
        print("    WARNING: rq3_summary files not found! Run 05_analyze_rq3.py first.")
    
    print(f"\n    All RQ3 tables saved to: {TABLES_DIR}")

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 6.3: Generate RQ3 LaTeX Tables")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Generate outputs
    generate_rq3_tables()
    
    print("\n" + "=" * 70)
    print("  RQ3 Output Generation Complete!")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    print(f"\n  Tables: {TABLES_DIR}")

if __name__ == "__main__":
    main()

