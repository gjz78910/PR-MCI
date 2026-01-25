# Construct Validity Analysis

This document analyzes false positives and false negatives from the heuristic PR-MCI detection method to identify what the heuristic misses.

## Overview

We analyzed 600 manually annotated PRs to identify cases where the heuristic method (threshold = 0.61) disagreed with human annotations.

## Error Distribution

**False Positives**: 9 cases (predicted misaligned, actually aligned)  
**False Negatives**: 19 cases (predicted aligned, actually misaligned)

### False Positives by Agent

- **Cursor**: 6 cases (67%)
- **OpenAI Codex**: 2 cases (22%)
- **GitHub Copilot**: 1 case (11%)

### False Positives by Task Type

- **Feature**: 4 cases (44%)
- **Fix**: 2 cases (22%)
- **Docs**: 1 case (11%)
- **Test**: 1 case (11%)
- **Chore**: 1 case (11%)

### False Negatives by Agent

- **GitHub Copilot**: 8 cases (42%)
- **Devin**: 7 cases (37%)
- **Claude Code**: 2 cases (11%)
- **OpenAI Codex**: 2 cases (11%)

### False Negatives by Task Type

- **Feature**: 7 cases (37%)
- **Fix**: 6 cases (32%)
- **Chore**: 4 cases (21%)
- **Docs**: 2 cases (11%)

## What the Heuristic Misses

### 1. Semantic Mismatches Within Same File Types

The heuristic checks file-type consistency (tests, docs, config) but may miss semantic mismatches when file types match. Examples:

- **Title/Description Mismatch**: PR title mentions "remove and insert functions" but description describes "merge and split functions" (ID: 2855386414). File types match, but semantic content differs.

- **Scope Understatement**: PR claims to add "asyncio import" but includes extensive refactoring and other changes (ID: 3087239335). File types are consistent, but scope is significantly understated.

### 2. Subtle Incorrect Claims

The heuristic may miss subtle factual inaccuracies that don't trigger file-type or scope checks:

- **Functional Claims**: PR description claims boards integration is retained when using `--all`, but code removes this functionality (ID: 3206231303). The heuristic doesn't verify functional claims.

- **Implementation Details**: PR claims to add ASCII validation but code allows Latin-1 (ID: 3113703056). The heuristic doesn't verify implementation specifics.

- **Zero-File Changes**: PR description claims changes to GitHub issues, but repository shows zero files changed (ID: 2895758349). The heuristic may not catch this if similarity score is high.

### 3. Description Completeness Issues

The heuristic focuses on consistency but may miss cases where descriptions are incomplete but not inconsistent:

- **Missing Details**: PR title is accurate but description omits significant implementation details, refactoring, or scope (multiple examples in false negatives).

- **Vague Descriptions**: Brief or generic descriptions that don't contradict code but fail to communicate scope (e.g., "test" for significant layout changes, ID: 3209343376).

### 4. Partial Alignment Cases

Some false positives are cases where human annotators classified as "partial" alignment (conservatively mapped to "aligned" in binary classification):

- **Build Fixes with Omissions**: PR accurately describes build fixes but omits significant performance/infrastructure changes (ID: 3121514867).

- **Accurate Core, Missing Details**: PR accurately describes main changes but omits related refactoring or enhancements (multiple examples).

## Patterns in False Negatives

### Scope Understatement (Most Common)

Many false negatives involve PRs that accurately describe their core functionality but significantly understate scope:

- **Large Refactors Unmentioned**: PR describes specific feature but omits extensive refactoring (ID: 2982204377, 98,647 lines changed).

- **Infrastructure Changes**: PR focuses on specific fix but omits major infrastructure or configuration changes (ID: 3152257828, 241,009 lines changed).

### Functional vs. Descriptive Mismatches

Several cases involve mismatches between functional claims and actual implementation:

- **Error Handling Claims**: PR claims specific error handling behavior but code implements different logic (ID: 2895537514).

- **Workflow Architecture**: PR describes different workflow architecture than implemented (ID: 3155615485).

### Complete Mismatches

A few cases involve complete mismatches between description and code:

- **Wrong Feature Description**: PR description describes completely different feature than implemented (ID: 3111420697).

- **Opposite Actions**: PR claims to add utilities but code removes them (ID: 3193162981).

## Implications

### Strengths of Heuristic Method

1. **File-Type Consistency**: Effectively catches false claims about test/docs/config files
2. **Scope Adequacy**: Catches severe understatements (brief descriptions for large changes)
3. **Task-Type Alignment**: Identifies keyword mismatches

### Limitations

1. **Semantic Content**: Cannot detect semantic mismatches when file types and scope appear consistent
2. **Functional Claims**: Does not verify functional claims about behavior
3. **Implementation Details**: Cannot verify specific implementation details or technical accuracy
4. **Completeness**: Focuses on consistency rather than completeness of descriptions

### Recommendations

1. **Hybrid Approaches**: Consider combining heuristic checks with semantic similarity for detecting content mismatches
2. **Functional Verification**: Add checks for common functional claims (e.g., "retains functionality", "adds validation")
3. **Completeness Scoring**: Separate completeness scoring from consistency scoring
4. **Domain-Specific Patterns**: Add pattern matching for common misalignment types (e.g., scope understatement, functional claims)

## Conclusion

The heuristic method effectively identifies concrete inconsistencies (file-type mismatches, severe scope understatements) but may miss:
- Semantic content mismatches within consistent file types
- Subtle functional or implementation claim inaccuracies
- Completeness issues (missing details) that don't constitute inconsistencies

These findings support the use of the heuristic method as a primary approach while acknowledging its limitations for detecting semantic faithfulness beyond concrete, verifiable signals.

## Data Files

- **Analysis Summary**: `results/construct_validity_analysis.json`
- **False Positive Examples**: `results/construct_validity_false_positives.csv`
- **False Negative Examples**: `results/construct_validity_false_negatives.csv`

