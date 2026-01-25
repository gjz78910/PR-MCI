# Detailed Regression Results

This document provides detailed regression analysis results, referenced in the Results RQ3 section footnote. We fit regression models to examine associations between PR-MCI and PR outcomes while controlling for confounders.

## Overview

We fit three regression models:
1. **Acceptance Rate** - Logistic regression (binary outcome: merged vs. closed)
2. **Comment Count** - Linear regression (log-transformed)
3. **Time to Merge** - Linear regression (log-transformed, merged PRs only)

All models control for:
- Code churn (log-transformed)
- Files changed (log-transformed)
- Task type (categorical)
- Agent (categorical)
- High-MCI binary indicator

## 1. Acceptance Rate Regression

**Model Type**: Logistic Regression  
**N Observations**: 23,247  
**Data Files**: `results/rq3_regression_acceptance.json`

### Model Fit
- **AIC**: 21,016.76
- **McFadden's Pseudo R²**: 0.118
- **Nagelkerke's Pseudo R²**: 0.178

### Key Findings

**High-MCI Effect**:
- **Coefficient**: -2.120 (p < 0.001)
- **Odds Ratio**: 0.120
- **Interpretation**: High-MCI PRs have 88% lower odds of acceptance compared to low-MCI PRs, controlling for other factors

**Agent Effects** (reference: Claude Code):
- **GitHub Copilot**: OR = 0.578 (p < 0.001) - Lower acceptance
- **Cursor**: OR = 1.228 (p = 0.236) - Not significant
- **Devin**: OR = 0.552 (p < 0.001) - Lower acceptance
- **OpenAI Codex**: OR = 2.574 (p < 0.001) - Higher acceptance

**Task Type Effects** (reference: chore):
- **Docs**: OR = 1.547 (p < 0.001) - Higher acceptance
- **Feature**: OR = 0.730 (p = 0.004) - Lower acceptance
- **Fix**: OR = 0.612 (p < 0.001) - Lower acceptance
- **Refactor**: OR = 0.809 (p = 0.090) - Not significant
- **Test**: OR = 0.752 (p = 0.023) - Lower acceptance

**Code Characteristics**:
- **Log Churn**: OR = 0.877 (p < 0.001) - Larger changes associated with lower acceptance
- **Log Files**: OR = 1.131 (p < 0.001) - More files associated with higher acceptance

## 2. Comment Count Regression

**Model Type**: Linear Regression (log-transformed outcome)  
**N Observations**: 23,247  
**Data Files**: `results/rq3_regression_comments.json`

### Model Fit
- **R²**: 0.212
- **Adjusted R²**: 0.212
- **Cohen's f²**: 0.269 (medium effect size)

### Key Findings

**High-MCI Effect**:
- **Coefficient**: -0.284 (p < 0.001)
- **Interpretation**: High-MCI PRs receive 28.4% fewer comments (on log scale), controlling for other factors

**Agent Effects** (reference: Claude Code):
- **GitHub Copilot**: +0.388 (p < 0.001) - More comments
- **Cursor**: -0.030 (p = 0.423) - Not significant
- **Devin**: -0.104 (p = 0.002) - Fewer comments
- **OpenAI Codex**: -0.290 (p < 0.001) - Fewer comments

**Task Type Effects** (reference: chore):
- **Docs**: +0.072 (p = 0.001) - More comments
- **Feature**: +0.013 (p = 0.526) - Not significant
- **Fix**: -0.006 (p = 0.791) - Not significant
- **Refactor**: +0.014 (p = 0.540) - Not significant
- **Test**: -0.030 (p = 0.190) - Not significant

**Code Characteristics**:
- **Log Churn**: +0.037 (p < 0.001) - Larger changes associated with more comments
- **Log Files**: +0.036 (p < 0.001) - More files associated with more comments

## 3. Time to Merge Regression

**Model Type**: Linear Regression (log-transformed outcome)  
**N Observations**: 18,336 (merged PRs only)  
**Data Files**: `results/rq3_regression_time_to_merge.json`

### Model Fit
- **R²**: 0.357
- **Adjusted R²**: 0.357
- **Cohen's f²**: 0.556 (large effect size)

### Key Findings

**High-MCI Effect**:
- **Coefficient**: +0.556 (p < 0.001)
- **Interpretation**: High-MCI PRs take 55.6% longer to merge (on log scale), controlling for other factors

**Agent Effects** (reference: Claude Code):
- **GitHub Copilot**: +1.067 (p < 0.001) - Much longer merge time
- **Cursor**: -0.385 (p < 0.001) - Shorter merge time
- **Devin**: -0.003 (p = 0.973) - Not significant
- **OpenAI Codex**: -1.257 (p < 0.001) - Much shorter merge time

**Task Type Effects** (reference: chore):
- **Docs**: -0.046 (p = 0.412) - Not significant
- **Feature**: -0.134 (p = 0.011) - Shorter merge time
- **Fix**: +0.125 (p = 0.021) - Longer merge time
- **Refactor**: +0.012 (p = 0.840) - Not significant
- **Test**: -0.213 (p < 0.001) - Shorter merge time

**Code Characteristics**:
- **Log Churn**: +0.077 (p < 0.001) - Larger changes associated with longer merge time
- **Log Files**: +0.148 (p < 0.001) - More files associated with longer merge time

## Summary

The regression analyses confirm that PR-MCI remains significantly associated with PR outcomes after controlling for confounders:

1. **Acceptance Rate**: High-MCI PRs have 88% lower odds of acceptance (p < 0.001)
2. **Comment Count**: High-MCI PRs receive 28.4% fewer comments (p < 0.001)
3. **Time to Merge**: High-MCI PRs take 55.6% longer to merge (p < 0.001)

These associations are not fully explained by code complexity (churn, files changed), task type, or agent differences alone, suggesting that PR-MCI has an independent effect on review outcomes.

