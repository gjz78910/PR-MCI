"""
Step 6.2: Generate RQ2 Figures and LaTeX Tables
Generate outputs for RQ2: Taxonomy and Failure Modes of PR-MCI
"""

import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURATION
# ==========================================

# Paths relative to project root (script may be run from code/ directory)
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
RESULTS_DIR = PROJECT_ROOT / "results"
FIGURES_DIR = PROJECT_ROOT / "figures"
TABLES_DIR = PROJECT_ROOT / "tables"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)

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
# FIGURES
# ==========================================

def generate_rq2_figures():
    """Generate RQ2 figures"""
    print("\n" + "-" * 50)
    print("Generating RQ2 Figures")
    print("-" * 50)
    
    # Set style
    plt.style.use('seaborn-v0_8-whitegrid')
    sns.set_palette("husl")
    # Set font to serif AFTER style is applied (style.use() resets rcParams)
    matplotlib.rcParams['font.family'] = 'serif'
    
    # # Figure 1: RQ2 Category stacked bar by Agent - ESSENTIAL
    # print("\n[1] figure_rq2_category_by_agent.pdf")
    # if (RESULTS_DIR / 'rq2_category_by_agent.csv').exists():
    #     cat_by_agent = pd.read_csv(RESULTS_DIR / 'rq2_category_by_agent.csv', index_col=0)
        
    #     # Get PR counts per agent
    #     if (RESULTS_DIR / 'rq2_categorized_prs.csv').exists():
    #         categorized_prs = pd.read_csv(RESULTS_DIR / 'rq2_categorized_prs.csv')
    #         agent_counts = categorized_prs['agent'].value_counts().to_dict()
    #         # Map display names back to internal names for lookup
    #         agent_display_to_internal = {v: k for k, v in AGENT_DISPLAY.items()}
    #         # Create mapping from display name to count
    #         agent_count_map = {}
    #         for display_name in cat_by_agent.index:
    #             # Find internal name
    #             internal_name = None
    #             for int_name, disp_name in AGENT_DISPLAY.items():
    #                 if disp_name == display_name:
    #                     internal_name = int_name
    #                     break
    #             if internal_name and internal_name in agent_counts:
    #                 agent_count_map[display_name] = agent_counts[internal_name]
    #             else:
    #                 agent_count_map[display_name] = 0
    #     else:
    #         agent_count_map = {agent: 0 for agent in cat_by_agent.index}
        
    #     fig, ax = plt.subplots(figsize=(10, 6))
    #     cat_by_agent.plot(kind='bar', stacked=True, ax=ax, colormap='Set3', width=0.7)
    #     ax.set_ylabel('Proportion (%)', fontsize=12)
    #     ax.set_xlabel('Agent', fontsize=12)
    #     ax.set_title('Distribution of MCI Categories by Agent', fontsize=14, fontweight='bold')
        
    #     # Add text annotations for each stack segment
    #     for i, (agent, row) in enumerate(cat_by_agent.iterrows()):
    #         cumulative = 0
    #         for col in cat_by_agent.columns:
    #             value = row[col]
    #             if value > 3:  # Only annotate if segment is > 3% for readability
    #                 # Calculate y position (middle of segment)
    #                 y_pos = cumulative + value / 2
    #                 ax.text(i, y_pos, f'{value:.1f}%', ha='center', va='center',
    #                        fontsize=10, fontweight='bold', color='white')
    #             cumulative += value
        
    #     # Update x-axis labels to include PR counts
    #     new_labels = [f"{agent} ({agent_count_map.get(agent, 0)})" for agent in cat_by_agent.index]
    #     ax.set_xticklabels(new_labels)
        
    #     # Put legend above the figure in multiple rows
    #     ax.legend(title='MCI Category', loc='upper center', bbox_to_anchor=(0.5, 1.25), 
    #              ncol=4, frameon=True, fontsize=10, title_fontsize=10)
        
    #     # Center x-axis labels and make them horizontal
    #     plt.xticks(rotation=0, ha='center')
    #     plt.tight_layout()
    #     plt.savefig(FIGURES_DIR / 'figure_rq2_category_by_agent.pdf', dpi=300, format='pdf', bbox_inches='tight', pad_inches=0.1)
    #     plt.close()
    #     print("    Saved!")
    # else:
    #     print("    WARNING: rq2_category_by_agent.csv not found! Run 04_2_analyze_rq2.py first.")
    
    # # Figure 2: RQ2 Category stacked bar by Task Type - ESSENTIAL
    # print("\n[2] figure_rq2_category_by_task.pdf")
    # if (RESULTS_DIR / 'rq2_category_by_task.csv').exists():
    #     cat_by_task = pd.read_csv(RESULTS_DIR / 'rq2_category_by_task.csv', index_col=0)
        
    #     # Get PR counts per task type
    #     if (RESULTS_DIR / 'rq2_categorized_prs.csv').exists():
    #         categorized_prs = pd.read_csv(RESULTS_DIR / 'rq2_categorized_prs.csv')
    #         task_counts = categorized_prs['task_type'].value_counts().to_dict()
    #         # Map display names back to internal names for lookup
    #         task_display_to_internal = {v: k for k, v in TASK_DISPLAY.items()}
    #         # Create mapping from display name to count
    #         task_count_map = {}
    #         for display_name in cat_by_task.index:
    #             # Find internal name
    #             internal_name = None
    #             for int_name, disp_name in TASK_DISPLAY.items():
    #                 if disp_name == display_name:
    #                     internal_name = int_name
    #                     break
    #             if internal_name and internal_name in task_counts:
    #                 task_count_map[display_name] = task_counts[internal_name]
    #             else:
    #                 task_count_map[display_name] = 0
    #     else:
    #         task_count_map = {task: 0 for task in cat_by_task.index}
        
    #     fig, ax = plt.subplots(figsize=(10, 6))
    #     cat_by_task.plot(kind='bar', stacked=True, ax=ax, colormap='Set3', width=0.7)
    #     ax.set_ylabel('Proportion (%)', fontsize=12)
    #     ax.set_xlabel('Task Type', fontsize=12)
    #     ax.set_title('Distribution of MCI Categories by Task Type', fontsize=14, fontweight='bold')
        
    #     # Add text annotations for each stack segment
    #     for i, (task, row) in enumerate(cat_by_task.iterrows()):
    #         cumulative = 0
    #         for col in cat_by_task.columns:
    #             value = row[col]
    #             if value > 3:  # Only annotate if segment is > 3% for readability
    #                 # Calculate y position (middle of segment)
    #                 y_pos = cumulative + value / 2
    #                 ax.text(i, y_pos, f'{value:.1f}%', ha='center', va='center',
    #                        fontsize=10, fontweight='bold', color='white')
    #             cumulative += value
        
    #     # Update x-axis labels to include PR counts
    #     new_labels = [f"{task} ({task_count_map.get(task, 0)})" for task in cat_by_task.index]
    #     ax.set_xticklabels(new_labels)
        
    #     # Put legend above the figure in multiple rows
    #     ax.legend(title='MCI Category', loc='upper center', bbox_to_anchor=(0.5, 1.25), 
    #              ncol=4, frameon=True, fontsize=10, title_fontsize=10)
        
    #     # Center x-axis labels and make them horizontal
    #     plt.xticks(rotation=0, ha='center')
    #     plt.tight_layout()
    #     plt.savefig(FIGURES_DIR / 'figure_rq2_category_by_task.pdf', dpi=300, format='pdf', bbox_inches='tight', pad_inches=0.1)
    #     plt.close()
    #     print("    Saved!")
    # else:
    #     print("    WARNING: rq2_category_by_task.csv not found! Run 04_2_analyze_rq2.py first.")
    
    # Combined Figure: RQ2 Category stacked bars (Overall + Agent + Task) - COMBINED
    print("\n[3] figure_rq2_category_combined.pdf")
    if (RESULTS_DIR / 'rq2_category_by_agent.csv').exists() and (RESULTS_DIR / 'rq2_category_by_task.csv').exists() and (RESULTS_DIR / 'rq2_category_counts.csv').exists():
        cat_by_agent = pd.read_csv(RESULTS_DIR / 'rq2_category_by_agent.csv', index_col=0)
        cat_by_task = pd.read_csv(RESULTS_DIR / 'rq2_category_by_task.csv', index_col=0)
        cat_counts = pd.read_csv(RESULTS_DIR / 'rq2_category_counts.csv')
        
        # Category display names mapping
        CATEGORY_DISPLAY = {
            'understated_scope': 'Scope Understated',
            'phantom_changes': 'Phantom Changes',
            'placeholder_or_incomplete_description': 'Placeholder/Incomplete',
            'misleading_specifics': 'Misleading Specifics',
            'overstated_scope': 'Scope Overstated',
            'intent_or_change_type_mismatch': 'Intent/Change Type Mismatch',
            'vague_or_generic_claim': 'Vague/Generic',
            'other_mixed': 'Other/Mixed'
        }
        
        # Prepare overall distribution data (single bar)
        # Get category order from cat_by_agent columns (they should be the same across all)
        category_order = list(cat_by_agent.columns)
        overall_data = {}
        total_prs = cat_counts['count'].sum()
        for _, row in cat_counts.iterrows():
            cat_display = CATEGORY_DISPLAY.get(row['category'], row['category'])
            if cat_display in category_order:
                overall_data[cat_display] = row['percentage']
        
        # Create DataFrame for overall distribution (single row)
        overall_df = pd.DataFrame([overall_data], index=['Overall'])
        # Reorder columns to match category_order
        overall_df = overall_df.reindex(columns=category_order, fill_value=0)
        
        # Get PR counts per agent
        agent_count_map = {}
        if (RESULTS_DIR / 'rq2_categorized_prs.csv').exists():
            categorized_prs = pd.read_csv(RESULTS_DIR / 'rq2_categorized_prs.csv')
            agent_counts = categorized_prs['agent'].value_counts().to_dict()
            for display_name in cat_by_agent.index:
                internal_name = None
                for int_name, disp_name in AGENT_DISPLAY.items():
                    if disp_name == display_name:
                        internal_name = int_name
                        break
                if internal_name and internal_name in agent_counts:
                    agent_count_map[display_name] = agent_counts[internal_name]
                else:
                    agent_count_map[display_name] = 0
        else:
            agent_count_map = {agent: 0 for agent in cat_by_agent.index}
        
        # Get PR counts per task type
        task_count_map = {}
        if (RESULTS_DIR / 'rq2_categorized_prs.csv').exists():
            categorized_prs = pd.read_csv(RESULTS_DIR / 'rq2_categorized_prs.csv')
            task_counts = categorized_prs['task_type'].value_counts().to_dict()
            for display_name in cat_by_task.index:
                internal_name = None
                for int_name, disp_name in TASK_DISPLAY.items():
                    if disp_name == display_name:
                        internal_name = int_name
                        break
                if internal_name and internal_name in task_counts:
                    task_count_map[display_name] = task_counts[internal_name]
                else:
                    task_count_map[display_name] = 0
        else:
            task_count_map = {task: 0 for task in cat_by_task.index}
        
        # Create figure with three subplots (overall bar is narrower since it only has one bar)
        fig, (ax0, ax1, ax2) = plt.subplots(1, 3, figsize=(20, 6), width_ratios=[0.4, 2.5, 2.5])
        
        # Plot 0: Overall Distribution (single bar)
        overall_df.plot(kind='bar', stacked=True, ax=ax0, colormap='Set3', width=0.9, legend=False)
        ax0.set_ylabel('Proportion (%)', fontsize=12)
        # ax0.set_xlabel('Overall (\# PRs)', fontsize=12)
        
        # Add text annotations for overall plot
        cumulative = 0
        for col in overall_df.columns:
            value = overall_df[col].iloc[0]
            if value > 3:
                y_pos = cumulative + value / 2
                ax0.text(0, y_pos, f'{value:.1f}%', ha='center', va='center',
                       fontsize=9, fontweight='bold', color='black')
            cumulative += value
        
        # Update x-axis label for overall plot
        ax0.set_xticklabels([f"Overall ({int(total_prs)})"], rotation=0)
        ax0.tick_params(axis='x', rotation=0)
        ax0.set_ylim(ymax=100)
        
        # Plot 1: By Agent
        cat_by_agent.plot(kind='bar', stacked=True, ax=ax1, colormap='Set3', width=0.7, legend=False)
        ax1.set_xlabel('Agent (# PRs)', fontsize=12)
        # Share y-axis with ax0, so no separate ylabel
        
        # Add text annotations for agent plot
        for i, (agent, row) in enumerate(cat_by_agent.iterrows()):
            cumulative = 0
            for col in cat_by_agent.columns:
                value = row[col]
                if value > 3:
                    y_pos = cumulative + value / 2
                    ax1.text(i, y_pos, f'{value:.1f}%', ha='center', va='center',
                           fontsize=9, fontweight='bold', color='black')
                cumulative += value
        
        # Update x-axis labels for agent plot
        new_labels_agent = [f"{agent} ({agent_count_map.get(agent, 0)})" for agent in cat_by_agent.index]
        ax1.set_xticklabels(new_labels_agent)
        ax1.tick_params(axis='x', rotation=0)
        ax1.set_ylim(ymax=100)
        
        # Plot 2: By Task Type
        cat_by_task.plot(kind='bar', stacked=True, ax=ax2, colormap='Set3', width=0.7, legend=False)
        ax2.set_xlabel('Task Type (# PRs)', fontsize=12)
        # Share y-axis with ax0, so no separate ylabel
        
        # Add text annotations for task plot
        for i, (task, row) in enumerate(cat_by_task.iterrows()):
            cumulative = 0
            for col in cat_by_task.columns:
                value = row[col]
                if value > 3:
                    y_pos = cumulative + value / 2
                    ax2.text(i, y_pos, f'{value:.1f}%', ha='center', va='center',
                           fontsize=9, fontweight='bold', color='black')
                cumulative += value
        
        # Update x-axis labels for task plot
        new_labels_task = [f"{task} ({task_count_map.get(task, 0)})" for task in cat_by_task.index]
        ax2.set_xticklabels(new_labels_task)
        ax2.tick_params(axis='x', rotation=0)
        ax2.set_ylim(ymax=100)
        
        # Remove top and right spines, keep only bottom and left axes
        # Set axis colors - gray shade (can use hex codes for different shades: '#808080' = medium gray, '#666666' = darker gray, '#999999' = lighter gray)
        axis_color = 'black'  # Options: 'gray', '#808080' (medium), '#666666' (darker), '#999999' (lighter), 'black'
        x_tick_color = 'black'  # X-axis tick color (can be different from axis color)
        y_tick_color = axis_color  # Y-axis tick color (matches axis)
        
        for ax in [ax0, ax1, ax2]:
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_visible(True)
            ax.spines['bottom'].set_visible(True)
            # Set color of visible axes
            ax.spines['left'].set_color(axis_color)
            ax.spines['bottom'].set_color(axis_color)
            # Set tick colors separately for x and y axes
            ax.tick_params(axis='x', colors=x_tick_color)  # X-axis ticks and labels
            ax.tick_params(axis='y', colors=y_tick_color)  # Y-axis ticks and labels
        
        # Get the legend handles and labels from one of the plots (they should be the same)
        handles, labels = ax0.get_legend_handles_labels()
        
        # Add shared legend at the top with 8 columns in 1 row
        fig.legend(handles, labels, title='PR-MCI Category', loc='upper center', 
                  bbox_to_anchor=(0.5, 1.02), ncol=8, frameon=True, 
                  fontsize=10, title_fontsize=11, columnspacing=0.8)
        
        # Adjust layout to make room for legend
        plt.tight_layout(rect=[0, 0, 1, 0.95])
        plt.savefig(FIGURES_DIR / 'figure_rq2_category_combined.pdf', dpi=300, format='pdf', bbox_inches='tight', pad_inches=0.05)
        plt.close()
        print("    Saved!")
    else:
        print("    WARNING: rq2_category files not found! Run 04_2_analyze_rq2.py first.")
    
    print(f"\n    All RQ2 figures saved to: {FIGURES_DIR}")

# ==========================================
# LATEX TABLES
# ==========================================

def generate_rq2_tables():
    """Generate RQ2 LaTeX tables"""
    print("\n" + "-" * 50)
    print("Generating RQ2 LaTeX Tables")
    print("-" * 50)
    
    # No tables generated for RQ2 (category counts table removed)
    print("\n    No RQ2 tables generated.")

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 6.2: Generate RQ2 Figures and LaTeX Tables")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Generate outputs
    generate_rq2_figures()
    generate_rq2_tables()
    
    print("\n" + "=" * 70)
    print("  RQ2 Output Generation Complete!")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    print(f"\n  Figures: {FIGURES_DIR}")
    print(f"  Tables: {TABLES_DIR}")

if __name__ == "__main__":
    main()

