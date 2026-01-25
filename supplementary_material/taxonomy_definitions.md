# PR-MCI Taxonomy: Definitions and Examples

This document provides complete taxonomy definitions and examples for all eight PR-MCI categories, referenced in the Methods section footnote.

## Overview

We developed a taxonomy of PR-MCI types through an iterative process:
1. GPT-5.2 generated an initial codebook
2. Two annotators refined the codebook through discussion
3. 432 high-MCI PRs were manually classified into eight categories

The taxonomy reflects the analyzed subset and may not capture all inconsistency types that could occur in practice.

## Taxonomy Categories

### 1. Phantom Changes (45.4% - 196 PRs)

**Definition**: PR description claims changes that were never implemented.

**Characteristics**:
- Description explicitly describes code modifications
- Actual diff shows zero files changed, zero lines modified, or changes don't match description
- May occur when agent opens PR but fails to commit, or commits were reverted

**Example**: See `supplementary_material/pr_mci_examples.md` for detailed examples.

**Prevalence**: Most common category, especially for GitHub Copilot (74.0% of Copilot's high-MCI PRs) and Test tasks (55.0%)

---

### 2. Scope Understated (22.0% - 95 PRs)

**Definition**: Description understates or omits significant changes.

**Characteristics**:
- PR description fails to mention substantial code modifications
- Description may focus on one aspect while ignoring other major changes
- Common in refactoring PRs where description mentions only type conversion but code also restructures APIs

**Example**:
- **Description**: "Migrate components to TypeScript"
- **Actual Changes**: Type conversion + API restructuring + logic rewrites + iterative development artifacts
- **Issue**: Description omits major restructuring work

**Prevalence**: Second most common category, especially for Cursor (52.8%) and Devin (41.0%)

---

### 3. Placeholder/Incomplete Description (18.8% - 81 PRs)

**Definition**: Generic/boilerplate or incomplete description not specific to changes.

**Characteristics**:
- Description contains only generic text (e.g., Copilot tips, survey links)
- No actual description of what was changed
- Description is clearly a template or placeholder

**Example**:
- **Description**: "💡 You can make Copilot smarter by setting up custom instructions..."
- **Actual Changes**: 0 files (or substantial changes not described)
- **Issue**: No actual PR description, only boilerplate text

**Prevalence**: Third most common category, especially for OpenAI Codex (39.8% of Codex's high-MCI PRs) and Documentation tasks (26.5%)

---

### 4. Other/Mixed (6.7% - 29 PRs)

**Definition**: Other inconsistencies or mixed failure modes between description and code.

**Characteristics**:
- Multiple inconsistency types present in the same PR
- Does not fit cleanly into other categories
- May combine scope issues, task type mismatches, and incomplete descriptions

**Example**:
- **Description**: Auto-generated release notes
- **Actual Changes**: Massive changes (126 files, +245K/-12K lines)
- **Issue**: Multiple problems: scope mismatch, incomplete description, misalignment

**Prevalence**: Fourth most common category overall

---

### 5. Misleading Specifics (3.0% - 13 PRs)

**Definition**: PR description contains incorrect implementation details or misleading specifics.

**Characteristics**:
- Description includes specific technical claims about implementation
- These claims don't match what the code actually does
- More specific than vague claims - includes concrete but incorrect details

**Example**:
- **Description**: Claims specific implementation approach with detailed technical steps
- **Actual Changes**: Different implementation approach
- **Issue**: Description provides specific but incorrect implementation details

**Prevalence**: Moderate frequency across agents

---

### 6. Scope Overstated (2.1% - 9 PRs)

**Definition**: Description claims more significant changes than what was actually implemented.

**Characteristics**:
- Description suggests comprehensive fixes or major improvements
- Actual changes are relatively small or limited in scope
- Opposite of "Scope Understated"

**Example**:
- **Description**: Claims "all critical issues fixed" with extensive improvements
- **Actual Changes**: 5 files, +331/-52 lines (relatively small patch)
- **Issue**: Description overstates the scope and impact of changes

**Prevalence**: Less common than understated scope

---

### 7. Vague or Generic Claim (1.2% - 5 PRs)

**Definition**: Description is too brief/vague for the code changes.

**Characteristics**:
- Description lacks specificity about what was changed
- Too brief given the scope of changes
- Generic language that doesn't capture the actual modifications

**Example**:
- **Description**: "Minor updates" or "Small fixes"
- **Actual Changes**: Significant changes across multiple files
- **Issue**: Description is too vague to understand what was actually changed

**Prevalence**: Least common specific category

---

### 8. Intent or Change Type Mismatch (0.9% - 4 PRs)

**Definition**: PR description indicates different intent or change type than actual changes.

**Characteristics**:
- Description claims one type of change (e.g., "bug fix")
- Actual changes represent a different type (e.g., feature addition or refactoring)
- Task type label may also be inconsistent

**Example**:
- **Description**: Claims to fix a bug
- **Actual Changes**: Adds new functionality (feature addition)
- **Issue**: Description misrepresents the intent/type of changes

**Prevalence**: Least common category

---

## Category Distribution Summary

| Category | Count | Percentage | Description |
|----------|-------|------------|-------------|
| Phantom Changes | 196 | 45.4% | Claims changes that were never implemented |
| Scope Understated | 95 | 22.0% | Description omits significant changes |
| Placeholder/Incomplete | 81 | 18.8% | Generic/boilerplate description |
| Other/Mixed | 29 | 6.7% | Multiple inconsistency types |
| Misleading Specifics | 13 | 3.0% | Incorrect implementation details |
| Scope Overstated | 9 | 2.1% | Claims more than implemented |
| Vague/Generic | 5 | 1.2% | Too brief/vague description |
| Intent Mismatch | 4 | 0.9% | Wrong change type/intent |

## Agent-Specific Patterns

- **GitHub Copilot**: Dominated by Phantom Changes (74.0%)
- **Cursor**: Dominated by Scope Understated (52.8%)
- **Devin**: Dominated by Scope Understated (41.0%)
- **OpenAI Codex**: Balanced: Placeholder/Incomplete (39.8%) and Scope Understated (41.9%)
- **Other agents**: See `results/rq2_category_by_agent.csv` for detailed breakdowns

## Task Type Patterns

- **Test**: Most prone to Phantom Changes (55.0%)
- **Bug Fix**: Most prone to Phantom Changes (53.5%)
- **Refactoring**: Most prone to Scope Understated (40.5%)
- **Other task types**: See `results/rq2_category_by_task.csv` for detailed breakdowns

## Additional Resources

- **Codebook**: `results/rq2_codebook.xlsx` - Complete codebook with definitions
- **Categorized PRs**: `results/rq2_categorized_prs.csv` - All 432 classified PRs with failure evidence
- **Examples**: `supplementary_material/pr_mci_examples.md` - Detailed examples for each category
- **Validation Samples**: `validation/annotated/` - 600 annotated PR samples with examples

