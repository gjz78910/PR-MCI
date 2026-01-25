# Justification for Combining "Other" and "Mixed" PR-MCI Categories

This document justifies why "Other" and "Mixed" PR-MCI categories are combined into a single category.

## Overview

Of 432 manually classified high-MCI PRs, 29 (6.7%) were classified as "Other/Mixed", making it the fourth most common category after Phantom Changes (45.4%), Scope Understated (22.0%), and Placeholder/Incomplete (18.8%).

## Rationale

### 1. Most Cases Are Mixed

Analysis shows 83% (24 of 29) exhibit multiple failure modes simultaneously (e.g., scope issues combined with task type mismatches). The remaining 17% (5 PRs) represent inconsistencies that don't fit other categories but share similar characteristics.

### 2. Classification Ambiguity

Annotators found it difficult to consistently distinguish between:
- **"Mixed"**: Multiple identifiable inconsistency types
- **"Other"**: Inconsistencies that don't clearly match existing categories

Many PRs could be classified as either, suggesting they represent a continuum rather than distinct categories.

### 3. Sample Size Considerations

Splitting into "Other" and "Mixed" would create an imbalanced distribution, limiting reliable pattern analysis by agent or task type.

### 4. Consistency with Prior Work

Combining catch-all categories is standard practice in inconsistency studies when cases don't fit existing categories cleanly or multiple failure modes co-occur. Prior work on code-comment inconsistencies [Wen et al., 2019](https://scholar.google.com/scholar?q=wen+2019+large+scale+empirical+study+code+comment+inconsistencies) and commit message inconsistency detection [Zhang et al., 2025](https://scholar.google.com/scholar?q=zhang+2025+codefuse+commit+message+inconsistency) use similar taxonomy development approaches where catch-all categories accommodate cases that don't fit existing categories or exhibit multiple failure modes.

## Category Definition

**Other/Mixed**: PRs with multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories. Common patterns include scope issues combined with task type mismatches, title-description mismatches, or partially accurate descriptions that omit significant aspects.

