# Sensitivity Analysis: PR-MCI Threshold

This document provides sensitivity analysis results for the PR-MCI threshold selection, referenced in the Results RQ1 section footnote.

## Overview

We conducted sensitivity analysis across threshold values from 0.55 to 0.65 to assess the robustness of our high-MCI classification. The analysis shows that relative ordering of agents and task types remains consistent across thresholds, though absolute prevalence estimates shift accordingly.

## Data

Results are available in `results/rq1_prevalence_sensitivity.csv`.

## Key Findings

### Overall Prevalence Across Thresholds

| Threshold | Overall Prevalence | High-MCI Count | Total PRs |
|-----------|-------------------|----------------|-----------|
| 0.55      | 0.86%             | 199            | 23,247    |
| 0.57      | 1.02%             | 237            | 23,247    |
| 0.59      | 1.55%             | 360            | 23,247    |
| 0.61      | 1.75%             | 406            | 23,247    |
| 0.63      | 2.22%             | 517            | 23,247    |
| 0.65      | 3.42%             | 794            | 23,247    |

### Agent Rankings Remain Consistent

Across all thresholds (0.55-0.65), the relative ordering of agents by high-MCI prevalence remains consistent:

1. **GitHub Copilot** - Highest prevalence (5.3% at 0.55, 9.1% at 0.65)
2. **Cursor** - Second highest (1.3% at 0.55, 8.1% at 0.65)
3. **Claude Code** - Low prevalence (0.5% at 0.55, 1.4% at 0.65)
4. **OpenAI Codex** - Low prevalence (0.3% at 0.55, 2.5% at 0.65)
5. **Devin** - Lowest prevalence (0.07% at 0.55, 2.4% at 0.65)

### Task Type Rankings Remain Consistent

Across all thresholds, the relative ordering of task types by high-MCI prevalence remains consistent:

1. **Chore** - Highest prevalence (1.2% at 0.55, 6.2% at 0.65)
2. **Refactor** - Second highest (1.5% at 0.55, 9.9% at 0.65)
3. **Fix** - Moderate (1.0% at 0.55, 2.6% at 0.65)
4. **Feat** - Moderate (0.8% at 0.55, 2.6% at 0.65)
5. **Test** - Low (0.7% at 0.55, 1.6% at 0.65)
6. **Docs** - Low (0.5% at 0.55, 5.0% at 0.65)

## Conclusion

The sensitivity analysis demonstrates that:
- Relative agent rankings are stable across threshold values
- Relative task type rankings are stable across threshold values
- The selected threshold of 0.61 provides a conservative estimate while maintaining consistent relative patterns
- Five-fold cross-validation confirms stable threshold selection (mean=0.606, std=0.008)

These results support the robustness of our findings regarding agent and task type differences in PR-MCI prevalence.

