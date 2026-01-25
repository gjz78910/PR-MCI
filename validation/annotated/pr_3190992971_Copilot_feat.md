# PR Annotation: 3190992971

## 📊 PR Metadata

- **PR ID:** 3190992971
- **PR Number:** #563
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/EmmyLuaLs/emmylua-analyzer-rust/pull/563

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
[WIP] Support Lua5.5
```

## 📄 PR Description (Body)

```
Support Lua 5.5 by updating LuaLatest mappings

Investigation shows that Lua 5.5 support is mostly implemented, but LuaLatest still points to Lua 5.4 instead of Lua 5.5. 

## Plan:
- [x] Analyze current Lua 5.5 support implementation
- [ ] Update LuaLatest mapping in runtime.rs to point to Lua 5.5 version number
- [ ] Update LuaLatest mapping in config/mod.rs to point to Lua 5.5 language level  
- [ ] Update _VERSION global to reflect Lua 5.5
- [ ] Run tests to verify changes work correctly
- [ ] Test Lua 5.5 global statement parsing manually

**Key findings:**
- LuaLanguageLevel::Lua55 and EmmyrcLuaVersion::Lua55 already exist
- Global statement parsing for Lua 5.5 is already implemented and tested
- Only need to update LuaLatest mappings to complete support

Fixes #562.

<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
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

**Notes (brief reason):** PR title claims "Support Lua5.5" but shows zero files changed, and the description contains a plan with unchecked tasks rather than completed implementation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description outlines a plan to update LuaLatest mappings with most checklist items unchecked, and no code changes exist despite the title claiming Lua 5.5 support.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** PR title claims "Support Lua5.5" but contains zero code changes, and the description presents a work plan with most tasks incomplete rather than describing implemented changes.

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

PR title claims "Support Lua5.5" and description states "Support Lua 5.5 by updating LuaLatest mappings" with a detailed plan, but the code change statistics show 0 files changed and 0 lines modified, indicating no implementation was committed.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
