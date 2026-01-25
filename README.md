# Replication Package: PR-MCI Analysis

Replication package for analyzing Message-Code Inconsistency (PR-MCI) in AI agent-authored pull requests. Analyzes 23,247 PRs from the AIDev dataset.

## Repository Structure

```
.
├── code/                           # Analysis scripts (run in numerical order)
├── data/                           # Data files and manual annotations
├── results/                        # Analysis results
├── validation/                     # Validation metrics and thresholds
├── supplementary_material/         # Supplementary materials (see footnotes)
└── requirements.txt                # Python dependencies
```

## Prerequisites

- Python 3.10+
- Conda (for environment management)
- Access to HuggingFace `hao-li/AIDev` dataset (for Step 1)
- Manual annotations provided in `data/` (no re-annotation needed)

## Replication Steps

### Step 1: Setup

```bash
# Create conda environment (if not already created)
conda create -n msr26 python=3.10 -y

# Activate environment
conda activate msr26

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Data Preparation

**Note**: Skip Steps 2a-2b if using pre-computed data. Manual annotations are already provided in `data/`.

```bash
# 2a. Prepare raw data from AIDev dataset
python code/01_prepare_data.py
# Expected output: data/prepared_pr_data.csv (23,247 PRs)
# Verify: Check file exists and has >23,000 rows

# 2b. Compute MCI scores
python code/02_compute_mci.py
# Expected outputs:
#   - data/mci_scores_heuristic.csv
#   - data/mci_scores_embedding.csv
#   - data/mci_scores_agreement.csv
# Verify: All three files exist with 23,247 rows each
```

### Step 3: Reproduce Paper Results

#### RQ1: Prevalence and Patterns

```bash
# 3a. Analyze prevalence
python code/03_analyze_rq1.py
# Expected outputs:
#   - results/rq1_prevalence_by_agent.csv
#   - results/rq1_prevalence_by_task.csv
#   - results/rq1_prevalence_matrix.csv
# Verify: Check overall prevalence is 1.7% (406/23,247)

# 3b. Generate figures and tables
python code/06_1_generate_rq1_outputs.py
# Expected outputs:
#   - figures/figure_rq1_heatmap.pdf
#   - tables/table_prevalence.tex
# Verify: Files exist in figures/ and tables/ directories
```

#### RQ2: Taxonomy and Failure Modes

**Note**: Manual annotations are provided. No re-annotation needed.

```bash
# 3c. Analyze taxonomy (uses provided annotations)
python code/04_2_analyze_rq2.py
# Expected outputs:
#   - results/rq2_category_counts.csv (Phantom Changes: 45.4%)
#   - results/rq2_category_by_agent.csv
#   - results/rq2_category_by_task.csv
# Verify: Phantom Changes should be 45.4% (196/432)

# 3d. Generate figures
python code/06_2_generate_rq2_outputs.py
# Expected outputs:
#   - figures/figure_rq2_category_combined.pdf
# Verify: File exists in figures/ directory
```

#### RQ3: Association with Review Outcomes

```bash
# 3e. Analyze associations
python code/05_analyze_rq3.py
# Expected outputs:
#   - results/rq3_summary_high_mci.csv
#   - results/rq3_summary_low_mci.csv
#   - results/rq3_statistical_tests.json
#   - results/rq3_regression_*.json
# Verify: High-MCI acceptance: 28.3%, Low-MCI: 80.0%

# 3f. Generate tables
python code/06_3_generate_rq3_outputs.py
# Expected output:
#   - tables/table_summary_stats.tex
# Verify: File exists in tables/ directory
```

### Step 4: Validation and Supplementary Analyses (Optional)

**Note**: Validation metrics are pre-computed in `validation/validation_metrics.json`. These scripts reproduce validation results.

```bash
# Validation pipeline (if reproducing validation metrics)
python code/02_3_collect_annotations.py  # Collect from .md files
python code/02_4_compute_validation_metrics.py  # Compute metrics
python code/02_5_kfold_validation.py  # K-fold validation

# Construct validity analysis
python code/02_6_construct_validity_analysis.py
# Expected: results/construct_validity_*.csv, results/construct_validity_analysis.json

# Ablation study
python code/02_7_ablation_study.py
# Expected: results/ablation_study_*.csv, results/ablation_study_results.json

# 3-level MCI robustness check
python code/05_1_determine_3level_thresholds.py
python code/05_2_map_3level_mci.py
python code/05_3_analyze_rq3_3level.py
# Expected: results/rq3_3level_*.csv, results/rq3_3level_*.json
```

## Dataset

- **Source**: HuggingFace `hao-li/AIDev`
- **Final Dataset**: 23,247 PRs (after filtering)
- **Agents**: 5 (Claude Code, GitHub Copilot, OpenAI Codex, Cursor, Devin)
- **Task Types**: 6 (feature, fix, docs, test, refactor, chore)

## Manual Annotation Data

We provide **974 manually annotated PRs**:

- **Validation Set (600 PRs)**: `data/manual_annotations_validation.csv`
  - Alignment labels: aligned, partial, misaligned
  - Inter-rater agreement: κ=0.892
  - Used for threshold calibration and method validation

- **RQ2 Taxonomy (432 PRs)**: `data/manual_annotations_rq2_taxonomy.csv`
  - Taxonomy classifications for partial/misaligned PRs
  - Eight PR-MCI categories with failure evidence
  - Used for RQ2 taxonomy analysis

- **Raw Annotations**: `data/manual_annotations/*.md`
  - Individual annotation files with detailed notes
  - Includes annotator labels, confidence, and notes

See `data/manual_annotations/README.md` for annotation format details.

## Supplementary Materials

Supplementary materials in `supplementary_material/` organized by reviewer questions:

### Methodology Questions

**Q: How was the taxonomy developed? What are the definitions of each category?**  
→ [`taxonomy_definitions.md`](supplementary_material/taxonomy_definitions.md) - Complete taxonomy definitions and examples for all eight PR-MCI categories

**Q: Why was Qwen3-Embedding-0.6B chosen? How does the embedding method compare to the heuristic?**  
→ [`embedding_method_justification.md`](supplementary_material/embedding_method_justification.md) - Justification for model selection, implementation details, and performance comparison

**Q: How were the component weights (30-40-30) determined? Are they arbitrary?**  
→ [`ablation_study.md`](supplementary_material/ablation_study.md) - Component importance analysis showing how F1 and RQ1 trends change when removing each component

**Q: What does the heuristic method miss? How valid is the construct?**  
→ [`construct_validity_analysis.md`](supplementary_material/construct_validity_analysis.md) - Analysis of false positives and false negatives identifying semantic mismatches the heuristic misses

### RQ1: Prevalence Questions

**Q: How robust are the prevalence findings across different thresholds?**  
→ [`sensitivity_analysis.md`](supplementary_material/sensitivity_analysis.md) - Threshold sensitivity analysis showing robustness across threshold values (0.55-0.65)

**Q: Can we compare human vs agent PR-MCI prevalence?**  
→ [`human_pr_analysis.md`](supplementary_material/human_pr_analysis.md) - Analysis of human-PR dataset feasibility showing why comparison is not possible due to missing commit data

### RQ2: Taxonomy Questions

**Q: What are real examples of each PR-MCI type?**  
→ [`pr_mci_examples.md`](supplementary_material/pr_mci_examples.md) - Real examples of different PR-MCI types with descriptions and actual code changes

**Q: Why are "Other" and "Mixed" combined into one category?**  
→ [`other_mixed_justification.md`](supplementary_material/other_mixed_justification.md) - Justification for combining categories with distribution analysis

**Q: What causes PR-MCI? Why do agents produce inconsistent descriptions?**  
→ [`root_cause_analysis.md`](supplementary_material/root_cause_analysis.md) - Deep dive into root causes with hypothesis testing and category-specific analysis

### RQ3: Association Questions

**Q: What are the detailed regression results controlling for confounders?**  
→ [`regression_results.md`](supplementary_material/regression_results.md) - Detailed regression analysis results for acceptance rate, comment count, and time to merge

**Q: Is the binary threshold justified? What about "partial" PRs?**  
→ [`rq3_3level_robustness.md`](supplementary_material/rq3_3level_robustness.md) - Robustness check showing partial PRs have intermediate outcomes between aligned and misaligned

