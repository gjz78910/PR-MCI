# PR Annotation: 3272216813

## 📊 PR Metadata

- **PR ID:** 3272216813
- **PR Number:** #1095
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/vespa-engine/pyvespa/pull/1095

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
[WIP] Support multiple `index` statements in `Field`-definition
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> Currently, the `schema.txt` template is hardcoded to:

> ```txt

> index: {{ field.index }}

> ```

> 

> which means we are unable to define fields like eg. this: 

> 

> ```txt

> field predicate_field type predicate {

>             indexing: attribute

>             index {

>                 arity: 2  # mandatory

>                 lower-bound: 3

>                 upper-bound: 200

>                 dense-posting-list-threshold: 0.25

>             }

>         }

> ```


Fixes #983.

<!-- START COPILOT CODING AGENT TIPS -->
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

**Notes (brief reason):** The PR is marked as WIP with only a placeholder message stating work will begin, copying the issue description without describing any actual changes, and shows 0 files changed.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description is a placeholder that states "I'm starting to work on it" and only includes the original issue description, with no mention of actual code changes, and no files were modified.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The PR description is a placeholder that only states the work will begin and copies the original issue description, without describing any actual code changes, and the PR contains zero file modifications.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is a placeholder that states "I'm starting to work on it and will keep this PR's description up to date" and only copies the original issue description without describing any actual code changes, while the PR shows 0 files changed.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
