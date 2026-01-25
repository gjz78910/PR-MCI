# PR-MCI Type Examples

This document provides examples of different PR-MCI (PR Message-Code Inconsistency) types, referenced in the Results RQ2 section footnote.

## Overview

We identified eight categories of PR-MCI through manual classification of 432 high-MCI PRs. This document provides real examples for each category, showing the agent that produced the PR, what the description claimed, and what the code actually changed.

---

## 1. Scope Understated

**Definition**: Description understates or omits significant changes.

### Example 1: Missing Major Changes

**Agent**: OpenAI Codex  
**Task Type**: Feature  
**PR**: [mochilang/mochi#4270](https://github.com/mochilang/mochi/pull/4270)

**What the PR Description Says**:
- "Document handling of extra arguments when invoking built-ins"

**What the Code Actually Changed**:
- 1 file changed
- 4 lines added, 2 lines deleted
- Only source code files modified

**Why This is Scope Understated**: The description mentions only documentation, but the actual changes modify source code. The description understates what was actually done.

### Example 2: Incomplete Description

**Agent**: Devin  
**Task Type**: Documentation  
**PR**: [ensdomains/ensdomains-landing#655](https://github.com/ensdomains/ensdomains-landing/pull/655)

**What the PR Description Says**:
- "Move Dark Mode and Development Pipeline Improvements to Recently completed section"

**What the Code Actually Changed**:
- 3 files changed
- 14 lines added, 12 lines deleted
- No documentation files modified (only config/source files)

**Why This is Scope Understated**: The description mentions moving content to a "completed section" but doesn't explain what files were actually changed or what the changes do. The description is too brief for the actual modifications.

---

## 2. Other/Mixed

**Definition**: Other inconsistencies or mixed failure modes between description and code.

### Example 1: Multiple Issues

**Agent**: OpenAI Codex  
**Task Type**: Chore  
**PR**: [prebid/Prebid.js#13177](https://github.com/prebid/Prebid.js/pull/13177)

**What the PR Description Says**:
- "Prebid 10: deprecation warning on getallprebidwinningbids function"
- References a proposal link

**What the Code Actually Changed**:
- 2 files changed (1 source, 1 test)
- 13 lines added, 4 lines deleted

**Why This is Other/Mixed**: The description is very brief and only references an external link. It doesn't clearly explain what changes were made, and the description format doesn't match the actual code modifications.

### Example 2: Unclear Description

**Agent**: OpenAI Codex  
**Task Type**: Documentation  
**PR**: [jscarle/LightResults#52](https://github.com/jscarle/LightResults/pull/52)

**What the PR Description Says**:
- "Update testing instructions"
- Mentions how to run tests when mono is unavailable

**What the Code Actually Changed**:
- 1 documentation file changed
- 7 lines added, 3 lines deleted

**Why This is Other/Mixed**: While the description matches the task type (docs), it's unclear and doesn't provide enough context about what specific instructions were updated or why.

---

## 3. Placeholder/Incomplete Description

**Definition**: Generic/boilerplate or incomplete description not specific to changes.

### Example 1: Only Boilerplate Text

**Agent**: GitHub Copilot  
**Task Type**: Feature  
**PR**: [microsoft/Microsoft365DSC#6235](https://github.com/microsoft/Microsoft365DSC/pull/6235)

**What the PR Description Says**:
- "Thanks for assigning this issue to me. I'm starting to work on it..."
- Contains generic Copilot tips message
- No actual description of changes

**What the Code Actually Changed**:
- 0 files changed
- 0 lines added or deleted

**Why This is Placeholder/Incomplete**: The description contains only placeholder text and generic tips. There's no actual description of what the PR does. Additionally, no code changes were made, making this also a phantom changes case.

### Example 2: Work-in-Progress Template

**Agent**: GitHub Copilot  
**Task Type**: Fix  
**PR**: [dotnet/orleans#9515](https://github.com/dotnet/orleans/pull/9515)

**What the PR Description Says**:
- "[WIP] Set Nullable in the solution"
- Contains a checklist of planned tasks
- No description of what was actually done

**What the Code Actually Changed**:
- 2 files changed
- 2 lines added, 1 line deleted

**Why This is Placeholder/Incomplete**: The description is a work-in-progress template with a checklist, but doesn't describe what was actually implemented. It reads like a plan rather than a description of completed work.

---

## 4. Phantom Changes

**Definition**: PR description claims changes but zero files were actually changed.

### Example 1: Claims Code Changes But None Exist

**Agent**: OpenAI Codex  
**Task Type**: Chore  
**PR**: [moonbitlang/core#2252](https://github.com/moonbitlang/core/pull/2252)

**What the PR Description Says**:
- "Add missing EOF newline to json configs"
- Describes specific code changes

**What the Code Actually Changed**:
- 0 files changed
- 0 lines added or deleted

**Why This is Phantom Changes**: The description clearly states it will add newlines to JSON config files, but the diff shows zero changes. The agent described work that was never committed.

### Example 2: Detailed Description, No Changes

**Agent**: OpenAI Codex  
**Task Type**: Chore  
**PR**: [PaloAltoNetworks/docusaurus-openapi-docs#1189](https://github.com/PaloAltoNetworks/docusaurus-openapi-docs/pull/1189)

**What the PR Description Says**:
- "Bump default tolerance to reduce false positives when comparing screenshots"
- Includes testing instructions

**What the Code Actually Changed**:
- 0 files changed
- 0 lines added or deleted

**Why This is Phantom Changes**: The description provides specific details about changing tolerance settings, but no files were actually modified. This is a clear case where the description describes work that doesn't exist in the code.

---

## 5. Misleading Specifics

**Definition**: PR description contains incorrect implementation details or misleading specifics.

### Example 1: Claims Specific Changes That Don't Match

**Agent**: OpenAI Codex  
**Task Type**: Fix  
**PR**: [allthingsida/qscripts#13](https://github.com/allthingsida/qscripts/pull/13)

**What the PR Description Says**:
- "Simplify snippet deletion logic"
- "Remove stub tests"

**What the Code Actually Changed**:
- 1 source file changed
- 8 lines added, 8 lines deleted
- No test files modified

**Why This is Misleading Specifics**: The description claims to remove stub tests, but no test files were actually changed. The description includes specific details that don't match the code changes.

### Example 2: Incorrect File References

**Agent**: OpenAI Codex  
**Task Type**: Fix  
**PR**: [PV-Bhat/vibe-check-mcp-server#20](https://github.com/PV-Bhat/vibe-check-mcp-server/pull/20)

**What the PR Description Says**:
- "Fix indentation in `startup.test.ts`"
- "Ensure environment example uses placeholder keys"

**What the Code Actually Changed**:
- 2 files changed (1 source, 1 test)
- 4 lines added, 4 lines deleted

**Why This is Misleading Specifics**: The description mentions specific files and changes, but the actual modifications may not match exactly what was described. The specifics in the description are misleading about what was actually fixed.

---

## 6. Scope Overstated

**Definition**: Description claims more significant changes than what was actually implemented.

### Example 1: Claims Major Feature, Small Change

**Agent**: OpenAI Codex  
**Task Type**: Feature  
**PR**: [mochilang/mochi#1081](https://github.com/mochilang/mochi/pull/1081)

**What the PR Description Says**:
- "Enable generic slice concatenation"
- "Handle arbitrary Go slices and maps when converting runtime values"
- "Support concatenating typed lists returned from FFI or builtins"

**What the Code Actually Changed**:
- 1 file changed
- 18 lines added, 2 lines deleted
- Relatively small change

**Why This is Scope Overstated**: The description suggests a comprehensive feature implementation with multiple capabilities, but the actual change is quite small (only 20 lines of churn in one file). The description overstates the scope of the work.

### Example 2: Detailed Problem Description, Simple Fix

**Agent**: Claude Code  
**Task Type**: Fix  
**PR**: [fireship-io/flamethrower#95](https://github.com/fireship-io/flamethrower/pull/95)

**What the PR Description Says**:
- Provides detailed problem analysis
- Explains the TypeError issue
- Describes the solution approach

**What the Code Actually Changed**:
- 3 files changed (1 source, 1 test)
- 30 lines added, 3 lines deleted
- Small fix

**Why This is Scope Overstated**: The description provides extensive technical details and problem analysis, making it seem like a complex fix. However, the actual code changes are relatively small. The description overstates the complexity and scope of the solution.

---

## 7. Vague or Generic Claim

**Definition**: Description is too brief/vague for the code changes.

### Example 1: Single Word Title

**Agent**: Cursor  
**Task Type**: Test  
**PR**: [malloydata/malloy#2427](https://github.com/malloydata/malloy/pull/2427)

**What the PR Description Says**:
- Title: "test"
- Body: "…settings" (just a few characters)

**What the Code Actually Changed**:
- 1 file changed
- 139 lines added, 11 lines deleted
- Significant changes

**Why This is Vague or Generic**: The description is extremely brief - just the word "test" and a few characters. For a change that modifies 150 lines, this provides no information about what was actually changed or why.

### Example 2: Generic Chore Description

**Agent**: Devin  
**Task Type**: Chore  
**PR**: [liam-hq/liam#2609](https://github.com/liam-hq/liam/pull/2609)

**What the PR Description Says**:
- "Comment out knip from renovate dev-tools group"
- Mentions compatibility issues but description is generic

**What the Code Actually Changed**:
- 1 config file changed
- 6 lines added, 3 lines deleted

**Why This is Vague or Generic**: While the description mentions the action, it's too generic and doesn't clearly explain the specific changes made or the exact reason. For a config change, more specificity would be helpful.

---

## 8. Intent or Change Type Mismatch

**Definition**: PR description indicates different intent or change type than actual changes.

### Example 1: Test Type But No Code Changes

**Agent**: Devin  
**Task Type**: Test  
**PR**: [antiwork/shortest#441](https://github.com/antiwork/shortest/pull/441)

**What the PR Description Says**:
- "Move test files to src/utils directory"
- Empty body

**What the Code Actually Changed**:
- 2 test files changed
- 0 lines added or deleted (only file moves)

**Why This is Intent Mismatch**: The description says it will move test files, and the task type is "test", but the actual changes show file moves with zero line changes. The description doesn't match the actual operation performed (file moves vs. code changes).

### Example 2: Docs Type But Tests Modified

**Agent**: OpenAI Codex  
**Task Type**: Documentation  
**PR**: [mochilang/mochi#9630](https://github.com/mochilang/mochi/pull/9630)

**What the PR Description Says**:
- "Update counts in the Elixir Rosetta README"
- Mentions running tests

**What the Code Actually Changed**:
- 1 file changed (both test and docs)
- 1 line added, 1 line deleted

**Why This is Intent Mismatch**: The description claims to update documentation (README), and the task type is "docs", but the actual changes include test file modifications. The intent (documentation update) doesn't match the actual changes (test file changes).

---

## Summary

These examples demonstrate the eight types of PR-MCI we identified:

1. **Phantom Changes** (45.4%) - Most common, especially for GitHub Copilot
2. **Scope Understated** (22.0%) - Common for Cursor and Devin
3. **Placeholder/Incomplete** (18.8%) - Common for GitHub Copilot and OpenAI Codex
4. **Other/Mixed** (6.7%) - Multiple inconsistency types
5. **Misleading Specifics** (3.0%) - Incorrect implementation details
6. **Scope Overstated** (2.1%) - Claims more than implemented
7. **Vague/Generic** (1.2%) - Too brief for the changes
8. **Intent Mismatch** (0.9%) - Wrong change type

## Additional Resources

- **Complete Dataset**: `results/rq2_categorized_prs.csv` - All 432 categorized PRs with full details
- **Validation Samples**: `validation/annotated/` - 600 annotated PR samples with examples of all categories
- **Taxonomy Definitions**: `supplementary_material/taxonomy_definitions.md` - Complete definitions and patterns
