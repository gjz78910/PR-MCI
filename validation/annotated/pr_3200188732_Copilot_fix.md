# PR Annotation: 3200188732

## 📊 PR Metadata

- **PR ID:** 3200188732
- **PR Number:** #19909
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/eslint/eslint/pull/19909

## 📈 Code Change Statistics

- **Files Changed:** 0
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** N/A

---

## 📝 PR Title

```
[WIP] Change Request: `context.markVariableAsUsed()` prevents usage with `defineConfig()`
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ### ESLint version
> 
> v9.30.0
> 
> ### What problem do you want to solve?
> 
> This code should be valid
> 
> ```ts
> const myRuleThatUsesDeprecatedButStillPresentAPIs = {
>    create(context: { markVariableAsUsed(name: string): boolean } ) {
>       context.markVariableAsUsed('lol');
>       return {};
>    }
> }
> 
> defineConfig({
>   plugins: {
>     'some-plugin': {
>       rules: {
>         'some-rule': myRuleThatUsesDeprecatedButStillPresentAPIs // <-- TS ERROR
>       }
>     }
>   }
> });
> ```
> 
> note that this _is_ valid:
> 
> ```ts
> import { defineConfig } from 'eslint/config';
> import { Rule } from 'eslint';
> 
> const ruleDefinedUsingESLintType: Rule.RuleModule = {
>   create(
>     context
>   ) {
>     // this call is allowed!
>     context.markVariableAsUsed('lol');
>     return {};
>   }
> }
> 
> defineConfig({
>   plugins: {
>     'some-plugin': {
>       rules: {
>         'some-rule': ruleDefinedUsingESLintType
>       }
>     }
>   }
> })
> ```
> 
> Here is a [TS Playground link](https://www.typescriptlang.org/play/?#code/JYWwDg9gTgLgBAbzgEwKYDNgDtUGEJaYDmcAvnOlBCHAOSoDOANtjAPQDGBxtA3AFChIsRHABKAVyaoyFKjXrNWffvzZs4Ad2gBrBvy5YG8KFNQARDNlTIAqg2xEAogGUAMqwAqATzCoAXOJmAHSS0gCyEMhmcAC8iPxwcBxQqACGMKgAFIlJyQSZAB4wuQCUCXlw6nAwABbADMlpTExwDXDNTBCaNgCEuUmGRTDBIGlQOgBq48BpAEbSAIIM9jZZtF1MtKUClakwElBYiKS7ZPyk-GiYOPiEwERZCLlgTBJE2AyBz5W0DNSoAC0r3e2Fo3wGeVM0i+FUqeT+AMB0NQ4LgKMsNxs9kcrg8WBgPj8kKSl0qZPOpFKqmq-wANDV6o0GLUIFJkB0mP8tLoDARjHAQN4wqhPLUMqsGJYwKkOBkbAAhCQwFwwYAtAAKqQYqAJiw1AElGvEfoNUvKskNUMVvoLxlMZvMlisdcgslg0iAAnBjFBHKVAnMIBBpGljuRyqbKlbiqN7dM-U7UMtVm6NiHtmc9qgDkcTlnLpdrtY7sQni83h8jBDfv8vcDK2Ca-CUbCo-DEfWUWihSKxRKdVLUDLUHLMsglSq1ZrtbqYPqjSTzuTcoXqWoNGL2u06jIJDqmge6hk7TBMlBGuhoDVfIwUsAwDBAYwWAT-PwYLe4OFhWYiTITVyFJ0kyS0CmtGBbTGCYE1mBZkxdNYPS9QJfX9QNg1DcMAxOC4rlHJhxhkQwBV7MxAh-PtbwEYtbm4B5yySEEqzbSFOyBZimzhPYzFY+EETrIFu0CMjpDpJcKVJVcLh2IA) with more demos.
> 
> ### What do you think is the correct solution?
> 
> A rule with a context object that has `markVariableAsUsed(name): string` declared should be able to be assigned to the types used in `defineConfig()`.
> 
> ### Participation
> 
> - [ ] I am willing to submit a pull request for this change.
> 
> ### Additional comments
> 
> This is a blocker for https://github.com/typescript-eslint/typescript-eslint/pull/11337


Fixes #19903.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

(File list not available)

---

## 🔧 Code Patches (Full Diffs)

Task: fix. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR is marked as a bug fix but contains no code changes, only a WIP description and issue details.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Despite being labeled as a fix PR, zero files were modified and the description only contains planning notes and the original issue.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The PR is classified as a bug fix but contains no actual code changes, only a work-in-progress note stating the author will update the description as they make progress, along with the original issue description.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [x] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR is labeled as a bug fix but contains zero files changed and zero lines modified. The description only includes a WIP note and the original issue description, with no actual implementation changes committed.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
