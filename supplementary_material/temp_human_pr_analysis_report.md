# Human-PR Dataset Analysis Report

Generated: 2025-12-26T11:38:29.736003

## Executive Summary

**Status**: ❌ Human-PR dataset **cannot** be used for PR-MCI analysis due to critical data limitations.

## Dataset Characteristics

- **Total Human-PRs**: 6,618
- **Date Range**: 2025-01-01 00:22:59+00:00 to 2025-06-28 19:44:33+00:00
- **Closed PRs**: 6,149 / 6,618 (92.9%)
- **Unique Repositories**: 818
- **Task Types**: 11 types identified
  - Most common: feat (1,946 PRs)

## Data Completeness Assessment

### Column Availability

- **human_pull_request**: ✅
- **human_pr_task_type**: ✅
- **commit_data**: ❌
- **repository**: ✅

### Critical Findings

#### ❌ **No Commit Data Available**

**Finding**: 0% of human-PRs have commit data in `pr_commit_details` table.

**Impact**: Cannot compute PR-MCI scores because:
- Cannot extract file types changed (source, test, docs, config)
- Cannot compute code churn metrics (additions, deletions, files changed)
- Cannot generate patch representations for similarity computation

**This is a critical blocker for PR-MCI analysis.**

#### ⚠️ **Task Type Confidence Missing**

**Finding**: Task type confidence column is 100% null for human-PRs.

**Impact**: Cannot filter by confidence threshold (≥0.8) as done for agentic-PRs.

**Workaround**: Can still use task types but cannot apply confidence filtering.

#### ✅ **High Repository Overlap**

**Finding**: 99.0% of human-PR repositories overlap with agentic-PR repositories.

**Impact**: Good potential for matched comparison if commit data were available.


## Feasibility Assessment

**Can Compute PR-MCI**: No

### Blockers

- Only 0.0% of human-PRs have commit data - cannot compute PR-MCI

### Warnings

- Task type confidence is 100% null - cannot filter by confidence threshold

### Sample Size Estimates

After applying filters (same as agentic-PR analysis):

- **After Closed Filter**: 6,149 PRs
- **After Desc Filter**: 6,618 PRs
- **After Task Filter**: 5,642 PRs
- **After License Filter**: 4,575 PRs


## Potential Analyses (If Data Were Available)

If commit data were available, we could:

### RQ1: Prevalence Comparison

- Compare overall PR-MCI prevalence: human vs agent
- Compare prevalence by task type: human vs agent
- Compare prevalence by repository (matched comparison)
- Statistical tests: Chi-square for prevalence difference

### RQ2: Taxonomy Comparison

- Classify human high-MCI PRs into same taxonomy categories
- Compare category distribution: human vs agent
- Identify if humans and agents have different failure modes

### RQ3: Outcome Comparison

- Compare acceptance rates: human high-MCI vs agent high-MCI
- Compare time to merge: human vs agent
- Compare comment counts: human vs agent
- Test if PR-MCI has different impact on human vs agent PRs


## Recommendations

### For Current Paper

1. **Focus on agentic-PRs only**: The human-PR dataset lacks commit data, making PR-MCI computation impossible.
2. **Acknowledge limitation**: Note in paper that human baseline comparison was not possible due to data availability.
3. **Future work**: Mention that human baseline comparison would be valuable if commit data becomes available.

### Alternative Approaches (If Human Comparison is Critical)

1. **Fetch commit data separately**: Use GitHub API to fetch commit/patch data for human-PRs
   - Would require API access and rate limit management
   - Time-consuming for 6,618 PRs
   - May not be feasible within paper timeline

2. **Use different metric**: Develop a PR-MCI metric that doesn't require commit data
   - Would require validation and may not be comparable to agentic-PR results
   - Not recommended as it would change the methodology

3. **Focus on description quality only**: Compare description characteristics (length, structure) without code comparison
   - Would be a different research question
   - Not directly comparable to PR-MCI findings


## Conclusion

**The human-PR dataset cannot be used for PR-MCI analysis** due to the critical lack of commit data. While the dataset has good repository overlap (99%) and sufficient sample size after filtering, the absence of commit/patch data makes it impossible to compute PR-MCI scores using our current methodology.

**Recommendation**: Focus the paper on agentic-PRs only, and acknowledge this limitation in the discussion section.

## Data Sources

- Dataset: [AIDev on HuggingFace](https://huggingface.co/datasets/hao-li/AIDev)
- Human-PR tables: `human_pull_request`, `human_pr_task_type`
- Commit data: `pr_commit_details` (no overlap with human-PRs)
- Repository data: `repository` (good overlap)
