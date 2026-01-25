"""
Step 6.1: Generate RQ1 Figures and LaTeX Tables
Generate outputs for RQ1: Prevalence and Patterns of PR-MCI

Note: Embedding method uses Qwen3-Embedding-0.6B (optimal threshold: 0.324).
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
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
FIGURES_DIR = Path("./figures")
TABLES_DIR = Path("./tables")
VALIDATION_DIR = Path("./validation")

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# HELPER FUNCTIONS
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
    try:
        from scipy import stats
        z = stats.norm.ppf((1 + confidence) / 2)
    except ImportError:
        # Manual z-scores for common confidence levels
        if confidence == 0.95:
            z = 1.959963984540054
        elif confidence == 0.99:
            z = 2.5758293035489004
        elif confidence == 0.90:
            z = 1.6448536269514722
        else:
            z = 1.96  # Default to 95% CI z-score
    
    p = successes / n
    
    denominator = 1 + (z**2 / n)
    center = (p + (z**2 / (2 * n))) / denominator
    margin = (z / denominator) * np.sqrt((p * (1 - p) / n) + (z**2 / (4 * n**2)))
    
    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)
    
    return (lower, upper)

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
    MCI_THRESHOLD_EMBEDDING = 0.30  # Threshold for all-mpnet-base-v2 scores
    if embedding_path.exists():
        df_embedding = pd.read_csv(embedding_path)
        df = df.merge(df_embedding, on='id', how='left')
        # Compute high_mci_embedding if similarity_embedding exists but flag doesn't
        if 'similarity_embedding' in df.columns and 'high_mci_embedding' not in df.columns:
            df['high_mci_embedding'] = df['similarity_embedding'] < MCI_THRESHOLD_EMBEDDING
    
    # Load agreement flags if available
    if agreement_path.exists():
        df_agreement = pd.read_csv(agreement_path)
        df = df.merge(df_agreement, on='id', how='left')
        # Recompute agreement flags if embedding flags were just computed
        if 'high_mci_embedding' in df.columns and 'high_mci_both' not in df.columns:
            df['high_mci_both'] = (df['high_mci_heuristic'] == True) & (df['high_mci_embedding'] == True)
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
# FIGURES
# ==========================================

def generate_rq1_figures():
    """Generate RQ1 figures"""
    print("\n" + "-" * 50)
    print("Generating RQ1 Figures")
    print("-" * 50)
    
    # Set style
    plt.style.use('seaborn-v0_8-whitegrid')
    sns.set_palette("husl")
    # Set font to serif AFTER style is applied (style.use() resets rcParams)
    matplotlib.rcParams['font.family'] = 'serif'
    
    # Load result files
    if not (RESULTS_DIR / 'rq1_prevalence_matrix.csv').exists():
        print("ERROR: rq1_prevalence_matrix.csv not found! Run 03_analyze_rq1.py first.")
        return
    
    matrix = pd.read_csv(RESULTS_DIR / 'rq1_prevalence_matrix.csv', index_col=0)
    
    # Figure 1: RQ1 Heatmap (Agent × Task) - ESSENTIAL
    print("\n[1] figure_rq1_heatmap.pdf")
    fig, ax = plt.subplots(figsize=(7.5, 5))
    sns.heatmap(matrix, annot=True, fmt='.1f', cmap='OrRd', 
                cbar_kws={'label': 'High-MCI Rate (%)'}, ax=ax)
    # ax.set_title('High-MCI Prevalence by Agent and Task Type', fontsize=14, fontweight='bold')
    ax.set_xlabel('Task Type', fontsize=12)
    ax.set_ylabel('Agent', fontsize=12)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'figure_rq1_heatmap.pdf', dpi=300, format='pdf', bbox_inches='tight', pad_inches=0.1)
    plt.close()
    print("    Saved!")
    
    print(f"\n    All RQ1 figures saved to: {FIGURES_DIR}")

# ==========================================
# LATEX TABLES
# ==========================================

def generate_rq1_tables():
    """Generate RQ1 LaTeX tables"""
    print("\n" + "-" * 50)
    print("Generating RQ1 LaTeX Tables")
    print("-" * 50)
    
    # Table 1: Combined Validation Metrics + Prevalence (RQ1) - COMBINED
    print("\n[1] table_prevalence.tex")
    has_agent = (RESULTS_DIR / 'rq1_prevalence_by_agent.csv').exists()
    has_task = (RESULTS_DIR / 'rq1_prevalence_by_task.csv').exists()
    has_validation = (VALIDATION_DIR / 'validation_metrics.json').exists()
    
    if has_agent and has_task:
        agent_stats = pd.read_csv(RESULTS_DIR / 'rq1_prevalence_by_agent.csv')
        task_stats = pd.read_csv(RESULTS_DIR / 'rq1_prevalence_by_task.csv')
        
        # Load data to compute overall prevalence
        try:
            df = load_data_with_mci()
            
            # Compute overall prevalence
            total_prs = len(df)
            high_mci_count_heuristic = df['high_mci_heuristic'].sum()
            overall_rate_heuristic = high_mci_count_heuristic / total_prs
            ci_lower_heuristic, ci_upper_heuristic = wilson_ci(high_mci_count_heuristic, total_prs)
            
            # Embedding method if available
            if 'high_mci_embedding' in df.columns:
                high_mci_count_embedding = df['high_mci_embedding'].sum()
                overall_rate_embedding = high_mci_count_embedding / total_prs
            else:
                overall_rate_embedding = 0.0
            
            # Both methods agree if available
            if 'high_mci_both' in df.columns:
                high_mci_count_both = df['high_mci_both'].sum()
                overall_rate_both = high_mci_count_both / total_prs
            else:
                overall_rate_both = 0.0
        except Exception as e:
            print(f"    WARNING: Could not load data for overall prevalence: {e}")
            overall_rate_heuristic = 0.0
            overall_rate_embedding = 0.0
            overall_rate_both = 0.0
            ci_lower_heuristic = 0.0
            ci_upper_heuristic = 0.0
            total_prs = 0
        
        # Start building combined table
        latex = """\\begin{table}[t]
\\centering
\\caption{High-MCI Prevalence and Validation Metrics. [lower, upper] show 95\% Wilson confidence intervals. \\setlength{\\fboxsep}{1.5pt}\\colorbox{ored!50}{Highlighted} values are from the primary Heuristic MCI scoring method.}
\\vspace{-0.4cm}
\\label{tab:prevalence}
\\begin{adjustbox}{width=\\columnwidth,center}
\\begin{tabular}{lrrr}
\\toprule
\\textbf{Category} & \\textbf{Heuristic (PRIMARY)} & \\textbf{Embedding} & \\textbf{Agreement} \\\\
\\midrule
"""
        
        # Prepare validation metrics data if available (will be added at the end)
        validation_latex = ""
        if has_validation:
            with open(VALIDATION_DIR / 'validation_metrics.json', 'r') as f:
                val_metrics = json.load(f)
            
            n_annotated = val_metrics.get('n_annotated', 600)
            
            # Check for Qwen3 test results (new model)
            qwen3_results_path = RESULTS_DIR / 'qwen3_embedding_test_results.json'
            use_qwen3 = False
            if qwen3_results_path.exists():
                with open(qwen3_results_path, 'r') as f:
                    qwen3_results = json.load(f)
                if 'qwen3_method' in qwen3_results:
                    use_qwen3 = True
            
            # Get metrics for each method
            h_metrics = val_metrics['heuristic_method']
            e_metrics = val_metrics['embedding_method']
            
            if use_qwen3:
                qwen3_metrics = qwen3_results['qwen3_method']
                embed_precision = qwen3_metrics['optimal_precision']
                embed_recall = qwen3_metrics['optimal_recall']
                embed_f1 = qwen3_metrics['optimal_f1']
            else:
                # Use embedding metrics at optimal threshold from threshold search CSV
                # This ensures we get the exact precision/recall at optimal threshold (0.30)
                optimal_threshold_e = e_metrics['optimal_threshold']
                embed_f1 = e_metrics['optimal_f1']
                
                # Try to read precision/recall from threshold search CSV
                threshold_search_path = VALIDATION_DIR / 'threshold_search_embedding.csv'
                if threshold_search_path.exists():
                    threshold_df = pd.read_csv(threshold_search_path)
                    # Find row with optimal threshold (with small tolerance for floating point)
                    optimal_row = threshold_df[
                        abs(threshold_df['threshold'] - optimal_threshold_e) < 0.001
                    ]
                    if len(optimal_row) > 0:
                        embed_precision = float(optimal_row.iloc[0]['precision'])
                        embed_recall = float(optimal_row.iloc[0]['recall'])
                    else:
                        # Fallback to current values if optimal threshold not found
                        embed_precision = e_metrics['current_precision']
                        embed_recall = e_metrics['current_recall']
                else:
                    # Fallback to current values if CSV doesn't exist
                    embed_precision = e_metrics['current_precision']
                    embed_recall = e_metrics['current_recall']
            
            agreement_metrics = val_metrics['intersection_method']
            
            # Build validation metrics section (will be added at the end)
            validation_latex += "\\hline\n"
            validation_latex += "\\hline\n"
            validation_latex += f"\\multicolumn{{4}}{{c}}{{\\textbf{{Validation Metrics (n={n_annotated})}}}} \\\\\n"
            validation_latex += "\\hline\n"
            
            # Transposed: metrics as rows, methods as columns (highlight heuristic column with ored background)
            validation_latex += f"Precision & \\cellcolor{{ored!50}}{h_metrics['current_precision']:.3f} & {embed_precision:.3f} & {agreement_metrics['precision']:.3f} \\\\\n"
            validation_latex += f"Recall & \\cellcolor{{ored!50}}{h_metrics['current_recall']:.3f} & {embed_recall:.3f} & {agreement_metrics['recall']:.3f} \\\\\n"
            validation_latex += f"F1 & \\cellcolor{{ored!50}}{h_metrics['current_f1']:.3f} & {embed_f1:.3f} & {agreement_metrics['f1']:.3f} \\\\\n"
        
        # Add overall prevalence FIRST (most important)
        overall_heur_pct = overall_rate_heuristic * 100
        overall_ci_lower = ci_lower_heuristic * 100
        overall_ci_upper = ci_upper_heuristic * 100
        overall_embed_pct = overall_rate_embedding * 100
        overall_both_pct = overall_rate_both * 100
        latex += f"Overall Prevalence & \\cellcolor{{ored!50}}{overall_heur_pct:.1f}\\% [{overall_ci_lower:.1f}, {overall_ci_upper:.1f}] & {overall_embed_pct:.1f}\\% & {overall_both_pct:.1f}\\% \\\\\n"
        
        latex += "\\hline\n"
        latex += "\\hline\n"
        
        # Add prevalence section
        latex += """\\multicolumn{4}{c}{\\textbf{High-MCI Prevalence by Agent (\\%)}} \\\\ 
        \\hline
"""
        # Agent rows (highlight heuristic column with ored background, include CI for heuristic)
        for _, row in agent_stats.iterrows():
            agent = row['agent_display']
            heur_pct = row['high_mci_rate'] * 100
            ci_lower = row.get('ci_lower', 0) * 100 if pd.notna(row.get('ci_lower')) else 0
            ci_upper = row.get('ci_upper', 0) * 100 if pd.notna(row.get('ci_upper')) else 0
            embed_pct = row.get('high_mci_rate_embedding', 0) * 100 if pd.notna(row.get('high_mci_rate_embedding')) else 0
            both_pct = row.get('high_mci_rate_both', 0) * 100 if pd.notna(row.get('high_mci_rate_both')) else 0
            latex += f"{agent} & \\cellcolor{{ored!50}}{heur_pct:.1f}\\% [{ci_lower:.1f}, {ci_upper:.1f}] & {embed_pct:.1f}\\% & {both_pct:.1f}\\% \\\\\n"
        
        latex += """\\hline
\\hline
\\multicolumn{4}{c}{\\textbf{High-MCI Prevalence by Task Type (\\%)}} \\\\ 
\\hline
"""
        # Task rows (highlight heuristic column with ored background, include CI for heuristic)
        for _, row in task_stats.iterrows():
            task = row['task_display']
            heur_pct = row['high_mci_rate'] * 100
            ci_lower = row.get('ci_lower', 0) * 100 if pd.notna(row.get('ci_lower')) else 0
            ci_upper = row.get('ci_upper', 0) * 100 if pd.notna(row.get('ci_upper')) else 0
            embed_pct = row.get('high_mci_rate_embedding', 0) * 100 if pd.notna(row.get('high_mci_rate_embedding')) else 0
            both_pct = row.get('high_mci_rate_both', 0) * 100 if pd.notna(row.get('high_mci_rate_both')) else 0
            latex += f"{task} & \\cellcolor{{ored!50}}{heur_pct:.1f}\\% [{ci_lower:.1f}, {ci_upper:.1f}] & {embed_pct:.1f}\\% & {both_pct:.1f}\\% \\\\\n"
        
        # Add validation metrics at the end
        latex += validation_latex
        
        latex += """\\bottomrule
\\end{tabular}
\\end{adjustbox}
\\end{table}
"""
        with open(TABLES_DIR / 'table_prevalence.tex', 'w') as f:
            f.write(latex)
        print("    Saved!")
    else:
        if not has_agent:
            print("    WARNING: rq1_prevalence_by_agent.csv not found! Run 03_analyze_rq1.py first.")
        if not has_task:
            print("    WARNING: rq1_prevalence_by_task.csv not found! Run 03_analyze_rq1.py first.")
    
    print(f"\n    All RQ1 tables saved to: {TABLES_DIR}")

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 6.1: Generate RQ1 Figures and LaTeX Tables")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Generate outputs
    generate_rq1_figures()
    generate_rq1_tables()
    
    print("\n" + "=" * 70)
    print("  RQ1 Output Generation Complete!")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    print(f"\n  Figures: {FIGURES_DIR}")
    print(f"  Tables: {TABLES_DIR}")

if __name__ == "__main__":
    main()

