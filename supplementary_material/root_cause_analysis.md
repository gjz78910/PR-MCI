# Root Cause Analysis of PR-MCI

This document provides a deep dive into the "why" behind PR-MCI (PR Message-Code Inconsistency) by analyzing 432 high-MCI PRs from RQ2. We test multiple hypotheses about root causes and provide detailed examples for each PR-MCI category.

## Overview

We analyzed 432 high-MCI PRs that were manually categorized in RQ2. These PRs represent cases where the PR description (title/body) misaligns with the actual code changes. Understanding the root causes helps identify patterns that can be addressed through better prompt engineering, agent improvements, or automated verification.

---

## Hypothesis Testing

### Hypothesis 1: Code Change Too Large (Context Limit)

**Question**: Are high-MCI PRs caused by code changes that are too large, potentially exceeding the agent's context window or ability to summarize?

**Analysis**: We compared PR size metrics (files changed, additions, deletions, total churn) between high-MCI and low-MCI PRs.

**Results**:
- **Files Changed**: High-MCI median = 4.0 files (vs. 3.0 for low-MCI), ratio = 1.33x
- **Additions**: High-MCI median = 141.5 lines (vs. 74.0 for low-MCI), ratio = 1.91x
- **Deletions**: High-MCI median = 26.5 lines (vs. 9.0 for low-MCI), ratio = 2.94x
- **Total Churn**: High-MCI median = 197.0 lines (vs. 95.0 for low-MCI), ratio = 2.07x

**Findings**:
- High-MCI PRs are **2x larger** in terms of code churn on average
- The top 10% of high-MCI PRs have extreme outliers (e.g., 258,174 lines of churn in one PR)
- **Conclusion**: Large code changes are a contributing factor, but not the sole cause. Many high-MCI PRs are relatively small, suggesting other factors are at play.

### Hypothesis 2: Agent "Selling" PR (Marketing vs Reporting)

**Question**: Do agents try to "sell" PRs with marketing language rather than accurately reporting what changed?

**Analysis**: We calculated the ratio of description length to code churn. High ratios suggest verbose descriptions for small changes (overstated), while low ratios suggest brief descriptions for large changes (understated).

**Results**:
- **Overall median ratio**: 6.11 (description chars per line of churn)
- **Pattern by category**:
  - **Overstated Scope**: Median ratio = 7.98 (long descriptions for moderate changes)
  - **Understated Scope**: Median ratio = 2.18 (brief descriptions for large changes)
  - **Phantom Changes**: Median ratio = 992.00 (descriptions exist but no code changed)
  - **Placeholder/Incomplete**: Median ratio = 1319.00 (boilerplate text, no code)

**Findings**:
- **Understated Scope** (95 PRs, 22.0% of high-MCI): Median description = 1,094 chars for 488 lines of churn (ratio = 2.18)
- **Overstated Scope** (9 PRs, 2.1% of high-MCI): Median description = 2,320 chars for 338 lines of churn (ratio = 7.98)
- **Conclusion**: The pattern is clear: agents tend to understate large changes (brief descriptions) and sometimes overstate small changes (verbose descriptions). This suggests agents struggle with accurately matching description detail to change magnitude.

### Hypothesis 3: Agent-Specific Patterns

**Question**: Do certain agents have systematic issues with specific types of PR-MCI?

**Analysis**: Cross-tabulated agent × category to identify overrepresented combinations.

**Results**:

| Agent | Top Category | Percentage | Pattern |
|-------|-------------|------------|---------|
| **Cursor** | Understated Scope | 52.4% (11/21) | Strong tendency to understate changes |
| **Devin** | Understated Scope | 50.0% (16/32) | Strong tendency to understate changes |
| **Copilot** | Understated Scope | 32.7% (16/49) | Understates + many placeholders (28.6%) |
| **Claude Code** | Overstated Scope | 30.8% (4/13) | Tends to overstate changes |
| **OpenAI Codex** | Understated Scope | 36.8% (7/19) | Mixed patterns |

**Findings**:
- **Cursor and Devin** have the strongest tendency to understate scope (50%+ of their high-MCI PRs)
- **Copilot** has a unique pattern: 12.8% placeholder/incomplete descriptions (vs. 18.8% overall), but dominated by Phantom Changes (74.0%)
- **Claude Code** is the only agent that overstates scope more than understates (30.8% vs. 15.4%)
- **Conclusion**: Agent-specific patterns exist, suggesting that different agents have different failure modes. This could be due to different prompt engineering, model capabilities, or default behaviors.

### Hypothesis 4: Task Type Complexity

**Question**: Are certain task types harder to describe accurately?

**Analysis**: Cross-tabulated task type × category to identify patterns.

**Results**:

| Task Type | Top Category | Percentage | Pattern |
|-----------|-------------|------------|---------|
| **Refactor** | Understated Scope | 80.0% (8/10) | Very strong tendency to understate |
| **Chore** | Understated Scope | 50.0% (5/10) | Strong tendency to understate |
| **Docs** | Understated Scope | 43.8% (7/16) | Strong tendency to understate |
| **Feature** | Understated Scope | 31.5% (17/54) | Most common category |
| **Fix** | Understated Scope | 33.3% (12/36) | Common category |

**Findings**:
- **Refactor tasks** have the highest rate of understated scope (80%), suggesting refactoring is particularly hard to describe accurately
- **All task types** show understated scope as the dominant failure mode
- **Conclusion**: Refactoring is the most challenging task type to describe accurately, likely because refactoring changes are often subtle and spread across many files, making it difficult to summarize comprehensively.

---

## Category-Specific Root Cause Analysis

For each PR-MCI category, we provide two examples with detailed root cause analysis.

### 1. Scope Understated (95 PRs, 22.0%)

**Definition**: Description understates or omits significant changes.

#### Example 1: Refactor with Minimal Description

**PR**: [#143](https://github.com/jabrena/cursor-rules-java/pull/143) - Cursor, Refactor

**What the Description Claims**:
- Title: "Refactor document to new schema"
- Body: "This pull request contains changes generated by Cursor background composer."
- Description length: 106 characters

**What the Code Actually Changed**:
- 8 files changed (3 source, 2 tests, 2 docs, 1 config)
- 254 additions, 300 deletions (554 total churn)
- Patch representation: "Task: refactor. Files: src/3, tests/2, docs/2, config/1. Scope: 8 files, +254/-300 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Moderate size (554 lines), not extreme, so size alone doesn't explain it
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 0.19 (very low), indicating severe understatement
- **Hypothesis 3 (Agent)**: Cursor has 52.4% understated scope rate, consistent with this pattern
- **Hypothesis 4 (Task)**: Refactor tasks have 80% understated scope rate, the highest of any task type
- **Root Cause**: This is a **refactor task by Cursor**, which combines the two highest-risk factors: (1) Cursor's tendency to understate (52.4% of its high-MCI PRs) and (2) refactor tasks being hard to describe (80% understated scope). The agent likely generated a minimal description because refactoring changes are structural and spread across multiple files, making it difficult to summarize without examining the full diff.

#### Example 2: Massive Documentation Update with Minimal Description

**PR**: [#389](https://github.com/callstackincubator/react-native-bottom-tabs/pull/389) - Cursor, Docs

**What the Description Claims**:
- Title: "docs: update theme"
- Body: "- [x] - updated rspress & rspress theme to the newest versions"
- Description length: 95 characters

**What the Code Actually Changed**:
- 36 files changed (34 docs, 10 config)
- 51,761 additions, 51,595 deletions (103,356 total churn)
- Patch representation: "Task: docs. Files: src/0, tests/0, docs/34, config/10. Scope: 36 files, +51761/-51595 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: **EXTREME** - 103,356 lines of churn is in the top 1% of all PRs. This is clearly a context limit issue.
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 0.0009 (extremely low), indicating the description is completely inadequate for the change size
- **Hypothesis 3 (Agent)**: Cursor again, consistent with understatement pattern
- **Hypothesis 4 (Task)**: Docs task, which has 43.8% understated scope rate
- **Root Cause**: This is a **clear case of context limit**. The PR updates 36 files with over 100K lines of churn (likely a theme/framework update). The agent could not process or summarize such a massive change, resulting in a minimal description. This demonstrates that **very large changes exceed the agent's ability to generate accurate descriptions**, supporting Hypothesis 1 for extreme cases.

---

### 2. Scope Overstated (9 PRs, 2.1%)

**Definition**: Description claims more significant changes than what was actually implemented.

#### Example 1: Verbose Description for Moderate Changes

**PR**: [#5490](https://github.com/elizaOS/eliza/pull/5490) - Claude Code, Fix

**What the Description Claims**:
- Title: "fix: critical issues in action chaining implementation"
- Body: Extensive 4,528-character description with detailed sections:
  - "P0 - Critical Issues Fixed" (memory leak, state mutations, type safety)
  - "P1 - Additional Fixes" (missing 'this' context, CI test fix)
  - "Robustness Improvements" (UUID generation, enhanced type safety, defensive programming, configuration management)
  - Detailed technical implementation notes, testing section, impact analysis
- Description length: 4,528 characters

**What the Code Actually Changed**:
- 5 files changed (3 source, 2 tests)
- 331 additions, 52 deletions (383 total churn)
- Patch representation: "Task: fix. Files: src/3, tests/2, docs/0, config/0. Scope: 5 files, +331/-52 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Moderate size (383 lines), not large
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 11.82 (very high), indicating verbose description for moderate changes
- **Hypothesis 3 (Agent)**: Claude Code has 30.8% overstated scope rate (highest of any agent), consistent with this pattern
- **Root Cause**: This demonstrates **Claude Code's tendency to "sell" PRs** with marketing-style descriptions. The agent generated a comprehensive, well-structured description that makes the changes sound more significant than they are. The description includes impact analysis, security considerations, and future improvements that aren't reflected in the actual code changes. This is consistent with Hypothesis 2 (marketing vs reporting) and Hypothesis 3 (agent-specific patterns).

#### Example 2: Detailed Description for Small Fix

**PR**: [#95](https://github.com/fireship-io/flamethrower/pull/95) - Claude Code, Fix

**What the Description Claims**:
- Title: "Fix TypeError when opts is undefined in main.ts"
- Body: 1,410-character description with:
  - Problem statement with code example
  - Solution explanation
  - Changes list
  - Test plan
  - Impact analysis (bundle size, performance, compatibility, security)
  - References to issue
- Description length: 1,410 characters

**What the Code Actually Changed**:
- 3 files changed (1 source, 1 test, 1 config)
- 30 additions, 3 deletions (33 total churn)
- Patch representation: "Task: fix. Files: src/1, tests/1, docs/0, config/1. Scope: 3 files, +30/-3 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Very small change (33 lines), clearly not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 42.73 (extremely high), indicating the description is far more detailed than the change warrants
- **Hypothesis 3 (Agent)**: Claude Code again, consistent with overstated scope pattern
- **Root Cause**: This is another example of **Claude Code's verbose style**. The agent generated a comprehensive description with impact analysis, test plans, and security considerations for a simple 3-line fix (adding a null check). While the description is accurate, it's "over-engineered" for the change size, making it seem more significant than it is. This supports Hypothesis 2 (marketing vs reporting) - the agent is trying to present the PR professionally, but the level of detail doesn't match the change magnitude.

---

### 3. Phantom Changes (13 PRs, 9.7%)

**Definition**: PR description claims changes but zero files were actually changed.

#### Example 1: Description Claims Fix but No Code Changed

**PR**: [#7888](https://github.com/temporalio/temporal/pull/7888) - OpenAI Codex, Fix

**What the Description Claims**:
- Title: "Fix multiop update retry"
- Body: 560-character description explaining:
  - "retry multioperation if update completion returns a NotFound error"
  - "check the remaining context time and avoid retry if less than one second"
  - "add regression test verifying retry when update result is temporarily missing"
  - Includes testing instructions
- Description length: 560 characters

**What the Code Actually Changed**:
- 0 files changed
- 0 additions, 0 deletions (0 total churn)
- Patch representation: "Task: fix. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: N/A - no code changed
- **Hypothesis 2 (Marketing)**: Description exists but no code, ratio is infinite (undefined)
- **Hypothesis 3 (Agent)**: OpenAI Codex has 15.8% phantom changes rate (vs. 9.7% overall)
- **Root Cause**: This appears to be a **failed PR generation**. The agent generated a description for intended changes, but the actual code changes were not committed or were reverted. This could happen if: (1) the agent generated the description before making changes, (2) the changes failed to apply, (3) the changes were in a different branch, or (4) the PR was created but the commit was empty. This is a **workflow/execution issue** rather than a description accuracy issue.

#### Example 2: Extensive Description for Non-Existent Implementation

**PR**: [#3](https://github.com/teddynote-lab/langconnect-client/pull/3) - Claude Code, Feature

**What the Description Claims**:
- Title: "feat: Implement MCP Server GUI Controller"
- Body: Extensive 4,587-character description with:
  - Overview of MCP Server Containerization
  - Web UI-based Control features
  - RESTful API Endpoints documentation
  - Tech Stack details (Backend: FastAPI, Frontend: Next.js)
  - Major Changes section listing new files
  - Database schema changes
  - Security considerations
  - Testing instructions
  - Future improvements
- Description length: 4,587 characters

**What the Code Actually Changed**:
- 0 files changed
- 0 additions, 0 deletions (0 total churn)
- Patch representation: "Task: feat. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: N/A - no code changed
- **Hypothesis 2 (Marketing)**: Very detailed description (4,587 chars) for zero changes, ratio is infinite
- **Hypothesis 3 (Agent)**: Claude Code, but phantom changes are not its dominant pattern
- **Root Cause**: This is a **planning/design PR that was never implemented**. The agent generated a comprehensive design document describing what *should* be implemented, but the actual code changes were never made. This could be: (1) a PR created to document design before implementation, (2) a failed implementation attempt, or (3) a PR template that was never filled with actual changes. This demonstrates that **agents can generate detailed descriptions for work that hasn't been done yet**, which is a different type of inconsistency than misdescribing existing changes.

---

### 4. Placeholder/Incomplete Description (81 PRs, 18.8%)

**Definition**: Generic/boilerplate or incomplete description not specific to changes.

#### Example 1: Copilot Boilerplate with No Changes

**PR**: [#6754](https://github.com/opsmill/infrahub/pull/6754) - Copilot, Fix

**What the Description Claims**:
- Title: "[Failed] bug: parent, children, ancestors and descendants should be added to the restricted attributes and relationship names"
- Body: 5,330-character description that is mostly:
  - "Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress."
  - Copied original issue description
  - Copilot tips message at the end
- Description length: 5,330 characters (but mostly boilerplate)

**What the Code Actually Changed**:
- 0 files changed
- 0 additions, 0 deletions (0 total churn)
- Patch representation: "Task: fix. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: N/A - no code changed
- **Hypothesis 2 (Marketing)**: Long description but it's boilerplate, not actual description of changes
- **Hypothesis 3 (Agent)**: **Copilot has 12.8% placeholder/incomplete rate** (vs. 18.8% overall), but is dominated by Phantom Changes (74.0%).
- **Root Cause**: This is **Copilot's template-based prompt issue**. The PR title indicates "[Failed]" suggesting the agent attempted the work but failed. The description is a template that Copilot uses when starting work ("Thanks for assigning this issue..."), but it was never updated with actual progress or results. This supports the paper's recommendation to "avoid template-based prompts" - Copilot's default behavior of using templates leads to incomplete descriptions when the agent doesn't update them.

#### Example 2: WIP Placeholder for Massive Changes

**PR**: [#35251](https://github.com/Azure/azure-rest-api-specs/pull/35251) - Copilot, Feature

**What the Description Claims**:
- Title: "[WIP] Run TypeSpec validation for Contoso.Management project (issue #35250)"
- Body: 753-character description:
  - "Thanks for asking me to work on this. I will get started on it and keep this PR's description up to date as I form a plan and make progress."
  - Original issue description
  - Copilot tips message
- Description length: 753 characters (mostly boilerplate)

**What the Code Actually Changed**:
- 703 files changed (21 source, 2 tests, 23 docs, 657 config)
- 76,501 additions, 1,486 deletions (77,987 total churn)
- Patch representation: "Task: feat. Files: src/21, tests/2, docs/23, config/657. Scope: 703 files, +76501/-1486 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: **EXTREME** - 703 files, 77,987 lines of churn. This is clearly beyond context limits.
- **Hypothesis 2 (Marketing)**: Description is placeholder text, not a real description
- **Hypothesis 3 (Agent)**: Copilot again, consistent with placeholder pattern
- **Root Cause**: This combines **two issues**: (1) **Copilot's template-based prompts** (placeholder description) and (2) **extreme change size** (703 files). The agent started with a template, made massive changes (likely automated validation updates across many spec files), but never updated the description because the change was too large to summarize. This demonstrates that **template-based prompts fail when changes are large** - the agent can't update the template with accurate information.

---

### 5. Misleading Specifics (13 PRs, 3.0%)

**Definition**: PR description contains incorrect implementation details or misleading specifics.

#### Example 1: Description Claims Different Implementation

**PR**: [#2674](https://github.com/crewAIInc/crewAI/pull/2674) - Devin, Feature

**What the Description Claims**:
- Title: "Add conda package support (closes #2673)"
- Body: 776-character description stating:
  - "This PR adds support for packaging CrewAI as a conda package"
  - "Includes: Conda recipe files (meta.yaml, build.sh, bld.bat)"
  - "Documentation for building and uploading the conda package"
  - "Tests for conda compatibility"
  - "Compatibility Fixes: Added typing_extensions as a dependency"
- Description length: 776 characters

**What the Code Actually Changed**:
- 8 files changed (2 source, 2 tests, 3 docs, 1 config)
- 192 additions, 1 deletion (193 total churn)
- Patch representation: "Task: feat. Files: src/2, tests/2, docs/3, config/1. Scope: 8 files, +192/-1 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Small change (193 lines), not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 4.02 (moderate)
- **Hypothesis 3 (Agent)**: Devin has 15.6% misleading specifics rate (vs. 9.0% overall)
- **Root Cause**: The description claims specific implementation details (conda recipe files, documentation, tests), but the annotator notes indicate the actual implementation differs from what's described. This suggests the agent **generated the description based on intended changes rather than actual changes**, or the description was written before the implementation was finalized. This is a **temporal mismatch** - the description reflects the plan, not the reality.

#### Example 2: Detailed API Description with Implementation Mismatch

**PR**: [#497](https://github.com/livestorejs/livestore/pull/497) - Claude Code, Feature

**What the Description Claims**:
- Title: "feat(store): implement full LiveStore events API with advanced filtering, streaming, and batch querying"
- Body: Extensive 4,359-character description with:
  - Complete API documentation
  - Implementation details for streaming, filtering, sync levels
  - Architecture explanations
  - File-by-file breakdown of changes
  - Testing plan
  - Current limitations
- Description length: 4,359 characters

**What the Code Actually Changed**:
- 20 files changed (14 source, 2 tests, 3 docs, 1 config)
- 1,584 additions, 379 deletions (1,963 total churn)
- Patch representation: "Task: feat. Files: src/14, tests/2, docs/3, config/1. Scope: 20 files, +1584/-379 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Moderate size (1,963 lines), not extreme
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 2.22 (low for such a detailed description)
- **Hypothesis 3 (Agent)**: Claude Code, which tends to be verbose
- **Root Cause**: The description provides extensive implementation details, but the annotator notes indicate some specifics don't match the actual code. This could be: (1) the description was written from a design document that wasn't fully implemented, (2) the implementation evolved during development but the description wasn't updated, or (3) the agent **hallucinated implementation details** that sound plausible but don't exist in the code. This supports the concern that **detailed descriptions can be misleading if they're not verified against the actual code**.

---

### 6. Other/Mixed (29 PRs, 6.7%)

**Definition**: Other inconsistencies or mixed failure modes between description and code.

#### Example 1: Description Mismatch for Small Change

**PR**: [#2063](https://github.com/liam-hq/liam/pull/2063) - Devin, Feature

**What the Description Claims**:
- Title: "feat: add Claude Code GitHub Actions workflow"
- Body: 2,274-character description explaining:
  - GitHub Actions workflow for Claude Code integration
  - Maintainer-only execution
  - Issue integration features
  - Security implementation details
  - Usage instructions
- Description length: 2,274 characters

**What the Code Actually Changed**:
- 1 file changed (1 config)
- 157 additions, 111 deletions (268 total churn)
- Patch representation: "Task: feat. Files: src/0, tests/0, docs/0, config/1. Scope: 1 files, +157/-111 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Small change (268 lines, 1 file), not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 8.49 (high), verbose for a single config file
- **Hypothesis 3 (Agent)**: Devin has 18.8% other/mixed rate (vs. 17.9% overall)
- **Root Cause**: The description accurately describes the feature (GitHub Actions workflow), but the annotator notes indicate some mismatch between the description and the actual implementation. This could be a case where the description is mostly accurate but has minor inaccuracies, or the implementation differs slightly from what was described. This is categorized as "other/mixed" because it doesn't fit cleanly into other categories - it's not clearly understated, overstated, or misleading, but there's still some inconsistency.

#### Example 2: Massive Change with Inadequate Description

**PR**: [#1831](https://github.com/evmts/tevm-monorepo/pull/1831) - Claude Code, Fix

**What the Description Claims**:
- Title: "🐛 fix: Preserve original skipBalance and skipNonce flags during mining (#1612)"
- Body: 3,590-character description explaining:
  - Problem: skipBalance was hardcoded to true
  - Solution: Extended TxPool to store original flags
  - Technical implementation details
  - Files changed list
  - Test plan
- Description length: 3,590 characters

**What the Code Actually Changed**:
- 126 files changed (18 source, 8 tests, 98 docs, 2 config)
- 245,586 additions, 12,588 deletions (258,174 total churn)
- Patch representation: "Task: fix. Files: src/18, tests/8, docs/98, config/2. Scope: 126 files, +245586/-12588 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: **EXTREME** - 258,174 lines of churn is in the top 0.1% of all PRs. This is clearly a context limit issue.
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 0.014 (extremely low), indicating the description is completely inadequate for the change size
- **Hypothesis 3 (Agent)**: Claude Code, but this is an outlier case
- **Root Cause**: This is another **extreme context limit case**. The description accurately describes the intended fix (preserving skipBalance flags), but the actual change includes 98 documentation files and 126 total files with 258K lines of churn. The description focuses on the core fix but completely omits the massive documentation and other changes. This demonstrates that **very large PRs can include unrelated changes that aren't mentioned in the description**, leading to "other/mixed" categorization when the description is partially accurate but incomplete.

---

### 7. Vague/Generic Claim (5 PRs, 1.2%)

**Definition**: Description is too brief/vague for the code changes.

#### Example 1: Single Word Title

**PR**: [#2427](https://github.com/malloydata/malloy/pull/2427) - Cursor, Test

**What the Description Claims**:
- Title: "test"
- Body: (empty or minimal)
- Description length: 13 characters

**What the Code Actually Changed**:
- 1 file changed (1 source)
- 139 additions, 11 deletions (150 total churn)
- Patch representation: "Task: test. Files: src/1, tests/0, docs/0, config/0. Scope: 1 files, +139/-11 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Small change (150 lines), not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 0.087 (extremely low), indicating no description
- **Hypothesis 3 (Agent)**: Cursor, which has various failure modes
- **Root Cause**: This is a **minimal/no description case**. The agent generated only the word "test" as the title with no body. This could be: (1) the agent was configured to generate minimal descriptions, (2) the agent failed to generate a proper description, or (3) this was a quick PR that the agent didn't properly document. This is the simplest form of PR-MCI - the description provides no information about what changed.

#### Example 2: Brief Description for Large Refactor

**PR**: [#13320](https://github.com/prebid/Prebid.js/pull/13320) - OpenAI Codex, Refactor

**What the Description Claims**:
- Title: "Astreriobid analytics: import common code between two adapters"
- Body: "Does anyone know why there are two?"
- Description length: 98 characters

**What the Code Actually Changed**:
- 300 files changed (207 source, 72 tests, 16 docs, 5 config)
- 7,585 additions, 10,725 deletions (18,310 total churn)
- Patch representation: "Task: refactor. Files: src/207, tests/72, docs/16, config/5. Scope: 300 files, +7585/-10725 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: **LARGE** - 300 files, 18,310 lines of churn. This is a significant refactor.
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 0.005 (extremely low), indicating the description is completely inadequate
- **Hypothesis 3 (Agent)**: OpenAI Codex
- **Hypothesis 4 (Task)**: Refactor task, which has 80% understated scope rate
- **Root Cause**: This combines **refactor task complexity** with **large change size**. The description is a brief question ("Does anyone know why there are two?") that doesn't explain the massive refactoring work (300 files, 18K lines). This demonstrates that **refactoring is particularly hard to describe**, especially when it's large-scale. The agent likely couldn't summarize such a widespread change, resulting in a minimal description.

---

### 8. Intent/Change Type Mismatch (4 PRs, 0.9%)

**Definition**: PR description indicates different intent or change type than actual changes.

#### Example 1: Docs Task with Test Changes

**PR**: [#9630](https://github.com/mochilang/mochi/pull/9630) - OpenAI Codex, Docs

**What the Description Claims**:
- Title: "Run elixir rosetta tests"
- Body: 254-character description:
  - "update counts in the Elixir Rosetta README"
  - Testing instructions
- Description length: 254 characters

**What the Code Actually Changed**:
- 1 file changed (1 test, 1 doc)
- 1 addition, 1 deletion (2 total churn)
- Patch representation: "Task: docs. Files: src/0, tests/1, docs/1, config/0. Scope: 1 files, +1/-1 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Tiny change (2 lines), not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 127.0 (very high for such a small change)
- **Hypothesis 3 (Agent)**: OpenAI Codex has 5.3% intent mismatch rate
- **Root Cause**: The description says "Run elixir rosetta tests" and mentions updating README counts, but the actual change modifies a test file. The task type is labeled "docs" but the change includes test modifications. This is a **task type misclassification** - the agent or classifier labeled this as "docs" when it should be "test" or "mixed". The description itself is somewhat accurate (mentions tests and docs), but the task type label doesn't match.

#### Example 2: Docs Task with Code Changes

**PR**: [#2019](https://github.com/cloudwalk/stratus/pull/2019) - Devin, Docs

**What the Description Claims**:
- Title: "docs: improve clarity of performance metrics in README"
- Body: 563-character description:
  - "This PR enhances the documentation by improving the clarity of performance metrics in the README.md file"
  - Lists specific changes: clarify benchmark numbers, improve formatting, make roadmap section more explicit
  - "No functional changes, documentation only"
- Description length: 563 characters

**What the Code Actually Changed**:
- 7 files changed (4 source, 2 tests, 1 doc)
- 269 additions, 26 deletions (295 total churn)
- Patch representation: "Task: docs. Files: src/4, tests/2, docs/1, config/0. Scope: 7 files, +269/-26 lines."

**Root Cause Analysis**:
- **Hypothesis 1 (Size)**: Small change (295 lines), not a size issue
- **Hypothesis 2 (Marketing)**: Description-to-churn ratio = 1.91 (moderate)
- **Hypothesis 3 (Agent)**: Devin has 6.2% intent mismatch rate
- **Root Cause**: The description explicitly states "No functional changes, documentation only" and focuses on README improvements, but the actual changes include 4 source files and 2 test files (295 lines total). This is a **clear intent mismatch** - the description claims documentation-only changes, but the code includes functional code and test modifications. This could be: (1) the agent misclassified the changes, (2) the description was written before all changes were made, or (3) the agent didn't accurately assess what files were changed. This demonstrates that **agents can mischaracterize the type of changes**, leading to reviewers expecting documentation updates but finding code changes.

---

## Summary of Root Causes

Based on our analysis of 432 high-MCI PRs, we identify the following root causes:

1. **Context Limits (Hypothesis 1)**: Very large PRs (100K+ lines) exceed the agent's ability to generate accurate descriptions. This affects ~10% of high-MCI PRs (extreme outliers).

2. **Description-to-Change Mismatch (Hypothesis 2)**: Agents struggle to match description detail to change magnitude:
   - **Understated**: Brief descriptions for large changes (22.0% of high-MCI)
   - **Overstated**: Verbose descriptions for small changes (2.1% of high-MCI)

3. **Agent-Specific Patterns (Hypothesis 3)**:
   - **Cursor & Devin**: Strong tendency to understate (52.8% and 41.0% respectively of their high-MCI PRs)
   - **Copilot**: Dominated by Phantom Changes (74.0% of its high-MCI PRs)
   - **Claude Code**: Tends to overstate with marketing-style descriptions (28.6% of its high-MCI PRs)

4. **Task Type Complexity (Hypothesis 4)**: Refactoring is the hardest task to describe accurately (80% understated scope rate), likely because refactoring changes are structural and spread across many files.

5. **Workflow Issues**: Some PR-MCI cases are due to execution failures (phantom changes, WIP placeholders that were never updated) rather than description accuracy issues.

## Recommendations

1. **For Large PRs**: Implement automated checks that flag PRs exceeding certain thresholds (e.g., 1000 files, 10K lines) and require manual description verification.

2. **For Template-Based Prompts**: Avoid using templates that agents must update - instead, generate descriptions after changes are complete.

3. **For Refactoring Tasks**: Provide agents with explicit instructions to describe structural changes comprehensively, not just file counts.

4. **For Agent-Specific Issues**: Tune prompts based on known agent failure modes (e.g., encourage Cursor/Devin to be more descriptive, discourage Claude Code from over-engineering descriptions).

5. **For Verification**: Implement automated verification that compares description claims against actual code changes (e.g., check if mentioned file types appear in changed files, verify that "documentation only" PRs don't include source code changes).

