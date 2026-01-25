# PR Annotation: 3125000701

## 📊 PR Metadata

- **PR ID:** 3125000701
- **PR Number:** #29859
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/dotnet/maui/pull/29859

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
[WIP] Tooltip Delay and Tooltip Duration Settings
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ### Description
> 
> It would be so cool if you could add a couple properties so we could set how long before it pops up and how long before it fades away.
> 
> Thanks for all your hard work!
> 
> ### Public API Changes
> 
> ToolTipProperties.Delay="10"
> ToolTipProperties.Duration="20"
> 
> ### Intended Use-Case
> 
> Sometimes you need to let your users know what to do, but after they know it, they don't want to see the information popup immediately every time they hover.
> 


Fixes #29416.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

(File list not available)

---

## 🔧 Code Patches (Full Diffs)

Task: feat. Files: src/0, tests/0, docs/0, config/0. Scope: 0 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description describes implementing tooltip delay and duration properties, but zero files were changed, indicating no actual implementation exists.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR is marked as WIP and describes a feature implementation, but no code changes are present in the repository.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree this is misaligned. The PR description clearly states intent to implement tooltip delay and duration settings with specific API properties, but the codebase shows zero files changed and zero lines modified, making this a clear case of phantom changes.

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

The PR description explicitly describes implementing ToolTipProperties.Delay and ToolTipProperties.Duration properties, references the original issue with specific API examples, and states "I'm starting to work on it", yet the code statistics show 0 files changed, 0 lines added/removed, and no code patches are present.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
