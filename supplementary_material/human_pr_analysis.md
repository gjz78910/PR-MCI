# Human-PR Dataset Analysis

This document assesses the feasibility of comparing human-authored PRs with agentic-PRs for PR-MCI analysis.

## Overview

We explored the AIDev human-PR dataset (6,618 PRs) to determine if we could compute PR-MCI scores and compare prevalence with agentic-PRs. The analysis reveals that human-PR comparison is not feasible due to missing commit data.

## Dataset Characteristics

- **Total PRs**: 6,618
- **Date Range**: January 2025 - June 2025
- **Closed PRs**: 6,149 (92.9%)
- **Unique Repositories**: 818
- **Repository Overlap**: 99.0% overlap with agentic-PR repositories

## Data Availability

### Available Data

- PR-level data: title, body, state, timestamps, repository URLs
- Task type classifications: all 6,618 PRs have task types
- Repository metadata: license information available

### Missing Data

- **Commit/patch data**: 0% of human-PRs have commit data in `pr_commit_details` table
- **Task type confidence**: 100% null (cannot filter by confidence threshold)

## Feasibility Assessment

### Critical Blocker: No Commit Data

The human-PR dataset lacks commit/patch data, which is required for PR-MCI computation:

- Cannot extract file types changed (source, test, docs, config)
- Cannot compute code churn metrics (additions, deletions, files changed)
- Cannot generate patch representations for similarity computation

Without commit data, we cannot compute the three components of the heuristic PR-MCI score:
- Scope adequacy (requires code churn)
- File-type consistency (requires file paths)
- Task-type alignment (requires patch representation)

### Sample Size Estimates

If commit data were available, after applying the same filters as agentic-PRs:
- After closed filter: 6,149 PRs
- After task type filter: 5,642 PRs
- After license filter: 4,575 PRs

This sample size would be sufficient for comparison analysis.

## Potential Analyses (If Data Were Available)

If commit data were available, we could:

1. **RQ1**: Compare overall PR-MCI prevalence between human and agent PRs
2. **RQ2**: Classify human high-MCI PRs and compare taxonomy patterns
3. **RQ3**: Compare outcome associations (acceptance, merge time) between human and agent PRs

## Conclusion

The human-PR dataset cannot be used for PR-MCI analysis due to the absence of commit/patch data. While the dataset has good repository overlap (99%) and sufficient sample size, the missing commit data makes PR-MCI computation impossible using our current methodology.

We focus the paper on agentic-PRs only and acknowledge this limitation in the discussion section. Human baseline comparison would be valuable for future work if commit data becomes available.

