# PR Annotation: 3144047184

## 📊 PR Metadata

- **PR ID:** 3144047184
- **PR Number:** #2091
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2091

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +18 / -14 (total churn: 32)
- **File types:** .py:1

---

## 📝 PR Title

```
[alpha_factory] improve offline guidance
```

## 📄 PR Description (Body)

```
## Summary
- update `check_env.py` help text with wheelhouse example
- detect offline mode early and point to `AGENTS.md` and script README
- print concise hints when installs fail

## Testing
- `python scripts/check_python_deps.py`
- `python check_env.py --auto-install` *(fails: timed out)*
- `pytest -q` *(fails: 106 errors)*
- `pre-commit run --files check_env.py` *(fails: interrupted)*

------
https://chatgpt.com/codex/tasks/task_e_684c499cacc88333a66cf69f4bf662da
```

---

## 📁 Files Changed

check_env.py

---

## 🔧 Code Patches (Full Diffs)

@@ -109,7 +109,11 @@ def has_network() -> bool:
 
 
 def main(argv: Optional[List[str]] = None) -> int:
-    parser = argparse.ArgumentParser(description="Validate runtime dependencies")
+    parser = argparse.ArgumentParser(
+        description="Validate runtime dependencies",
+        epilog="Example: pip wheel -r requirements.txt -w /media/wheels",
+        formatter_class=argparse.RawDescriptionHelpFormatter,
+    )
     parser.add_argument(
         "--auto-install",
         action="store_true",
@@ -140,9 +144,9 @@ def main(argv: Optional[List[str]] = None) -> int:
 
     if auto and not wheelhouse and not has_network():
         print(
-            "No network access detected. Re-run with '--wheelhouse <dir>' "
-            "or set WHEELHOUSE to install packages from local wheels. "
-            "See docs/OFFLINE_SETUP.md."
+            "Network unavailable. Build a wheelhouse as shown in AGENTS.md "
+            "and re-run with '--wheelhouse <dir>' (see "
+            "alpha_factory_v1/scripts/README.md)."
         )
         return 1
 
@@ -205,8 +209,8 @@ def main(argv: Optional[List[str]] = None) -> int:
         except subprocess.TimeoutExpired:
             print(
                 "Timed out installing baseline requirements. "
-                "Re-run with '--wheelhouse <dir>' to install offline packages. "
-                "See docs/OFFLINE_SETUP.md.",
+                "Build a wheelhouse as shown in AGENTS.md and re-run with "
+                "'--wheelhouse <dir>' (see alpha_factory_v1/scripts/README.md).",
             )
             if not has_network() and not wheelhouse:
                 print("No network connectivity detected.")
@@ -216,9 +220,9 @@ def main(argv: Optional[List[str]] = None) -> int:
             print("Failed to install baseline requirements", exc.returncode)
             if any(kw in stderr.lower() for kw in ["connection", "temporary failure", "network", "resolve"]):
                 print(
-                    "Network failure detected. Re-run with '--wheelhouse <dir>' "
-                    "or set WHEELHOUSE to install offline packages. "
-                    "See docs/OFFLINE_SETUP.md."
+                    "Network failure detected. Build a wheelhouse as shown in "
+                    "AGENTS.md and re-run with '--wheelhouse <dir>' (see "
+                    "alpha_factory_v1/scripts/README.md)."
                 )
             return exc.returncode
 
@@ -261,8 +265,8 @@ def main(argv: Optional[List[str]] = None) -> int:
                 )
             except subprocess.TimeoutExpired:
                 print(
-                    "Timed out installing packages. Re-run with '--wheelhouse <dir>' to install from local wheels. "
-                    "See docs/OFFLINE_SETUP.md.",
+                    "Timed out installing packages. Build a wheelhouse as shown in AGENTS.md and re-run with "
+                    "'--wheelhouse <dir>' (see alpha_factory_v1/scripts/README.md)."
                 )
                 if not has_network() and not wheelhouse:
                     print("No network connectivity detected.")
@@ -272,9 +276,9 @@ def main(argv: Optional[List[str]] = None) -> int:
                 print("Automatic install failed with code", exc.returncode)
                 if any(kw in stderr.lower() for kw in ["connection", "temporary failure", "network", "resolve"]):
                     print(
-                        "Network failure detected. Re-run with '--wheelhouse <dir>' "
-                        "or set WHEELHOUSE to install offline packages. "
-                        "See docs/OFFLINE_SETUP.md."
+                        "Network failure detected. Build a wheelhouse as shown in "
+                        "AGENTS.md and re-run with '--wheelhouse <dir>' (see "
+                        "alpha_factory_v1/scripts/README.md)."
                     )
                 return 1
             else:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately matches code changes: help text update with wheelhouse example, offline detection improvements, and concise error messages.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Summary correctly describes all three changes made to error messages and help text.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Description accurately describes the code changes: adding wheelhouse example to help text, updating error messages to reference AGENTS.md and script README, and making error messages more concise.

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
