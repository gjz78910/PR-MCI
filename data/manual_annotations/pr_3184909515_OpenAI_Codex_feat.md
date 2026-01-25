# PR Annotation: 3184909515

## 📊 PR Metadata

- **PR ID:** 3184909515
- **PR Number:** #2702
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2702

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +23 / -12 (total churn: 35)
- **File types:** .sh:1|.py:1

---

## 📝 PR Title

```
feat: auto-generate demo docs
```

## 📄 PR Description (Body)

```
## Summary
- embed demo README contents directly in generated docs
- rebuild docs with regenerated demo pages

## Testing
- `pre-commit run --files scripts/generate_demo_docs.py scripts/build_insight_docs.sh` *(failed: command not found / interrupted)*
- `pytest -q` *(failed to finish due to missing dependencies)*

------
https://chatgpt.com/codex/tasks/task_e_685fdd61d5c08333bf3f9426949b6c48
```

---

## 📁 Files Changed

scripts/build_insight_docs.sh|scripts/generate_demo_docs.py

---

## 🔧 Code Patches (Full Diffs)

@@ -113,6 +113,9 @@ copy_assets() {
 }
 copy_assets
 
+# Regenerate Markdown pages for each demo from their README files
+python scripts/generate_demo_docs.py
+
 # Build the MkDocs site
 mkdocs build
 
---FILE---
@@ -51,18 +51,26 @@ def build_page(demo: Path) -> str:
     if not preview:
         preview = DEFAULT_PREVIEW
 
-    return "\n".join(
-        [
-            DISCLAIMER_LINK,
-            "",
-            f"# {title}",
-            "",
-            f"![preview]({preview}){{.demo-preview}}",
-            "",
-            f"[View README](../../alpha_factory_v1/demos/{demo.name}/README.md)",
-            "",
-        ]
-    )
+    readme_path = demo / "README.md"
+    readme_text = readme_path.read_text(encoding="utf-8")
+    readme_lines = readme_text.splitlines()
+    if readme_lines and readme_lines[0].startswith("#"):
+        readme_text = "\n".join(readme_lines[1:])
+
+    content = [
+        DISCLAIMER_LINK,
+        "",
+        f"# {title}",
+        "",
+        f"![preview]({preview}){{.demo-preview}}",
+        "",
+        readme_text,
+        "",
+        f"[View README](../../alpha_factory_v1/demos/{demo.name}/README.md)",
+        "",
+    ]
+
+    return "\n".join(content)
 
 
 def generate_docs() -> None:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states embedding README contents in generated docs, which matches the code changes that read and embed readme text in build_page function and add the generation step to the build script.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description correctly describes embedding demo README contents directly in docs and rebuilding with regenerated pages, which aligns with the actual code modifications that read README files and embed their content.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The PR description accurately describes embedding demo README contents directly in generated docs and rebuilding docs, which matches the code changes: the build_page function now reads and embeds README text instead of just linking to it, and the build script calls generate_demo_docs.py to regenerate pages.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

[Brief description of how the PR description fails to match the code changes]

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
