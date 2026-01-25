# PR Annotation: 3208519267

## 📊 PR Metadata

- **PR ID:** 3208519267
- **PR Number:** #6059
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/mochilang/mochi/pull/6059

## 📈 Code Change Statistics

- **Files Changed:** 300
  - Source files: 236
  - Test files: 0
  - Doc files: 64
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** .go:235|.md:64

---

## 📝 PR Title

```
Move archived packages
```

## 📄 PR Description (Body)

```
## Summary
- move compiler code to `archived/compiler`
- move `tools/any2mochi` into `archived/tools`

## Testing
- `go test ./...` *(fails: package mochi/tools/any2mochi is not in std)*

------
https://chatgpt.com/codex/tasks/task_e_686ba6076aa48320a1e2a2994b27aeaf
```

---

## 📁 Files Changed

archived/compiler/Readme.md|archived/compiler/go/ERRORS.md|archived/compiler/go/README.md|archived/compiler/go/TASKS.md|archived/compiler/go/cmd/vm_roundtrip/main.go|archived/compiler/go/compiler.go|archived/compiler/go/compiler_test.go|archived/compiler/go/helpers.go|archived/compiler/go/infer.go|archived/compiler/go/runtime.go|archived/compiler/go/tools.go|archived/compiler/go/usage.go|archived/compiler/py/README.md|archived/compiler/py/compiler.go|archived/compiler/py/compiler_test.go|archived/compiler/py/helpers.go|archived/compiler/py/infer.go|archived/compiler/py/runtime.go|archived/compiler/py/statements.go|archived/compiler/py/tools.go|archived/compiler/ts/ERRORS.md|archived/compiler/ts/README.md|archived/compiler/ts/TASKS.md|archived/compiler/ts/cmd/vm_roundtrip/main.go|archived/compiler/ts/compiler.go|archived/compiler/ts/compiler_test.go|archived/compiler/ts/helpers.go|archived/compiler/ts/infer.go|archived/compiler/ts/roundtrip_vm_test.go|archived/compiler/ts/runtime.go|archived/compiler/ts/tools.go|archived/compiler/x/README.md|archived/compiler/x/asm/README.md|archived/compiler/x/asm/TASKS.md|archived/compiler/x/asm/compiler.go|archived/compiler/x/asm/compiler_test.go|archived/compiler/x/asm/tpch_test.go|archived/compiler/x/c/ERRORS.md|archived/compiler/x/c/README.md|archived/compiler/x/c/TASKS.md|archived/compiler/x/c/compiler.go|archived/compiler/x/c/compiler_test.go|archived/compiler/x/c/cosmo_test.go|archived/compiler/x/c/helpers.go|archived/compiler/x/c/infer.go|archived/compiler/x/c/job_golden_test.go|archived/compiler/x/c/job_test.go|archived/compiler/x/c/leetcode_test.go|archived/compiler/x/c/needs.go|archived/compiler/x/c/runtime.go|archived/compiler/x/c/slt_golden_test.go|archived/compiler/x/c/tcc_test.go|archived/compiler/x/c/tools.go|archived/compiler/x/c/tpcds_test.go|archived/compiler/x/c/tpch_golden_test.go|archived/compiler/x/c/tpch_test.go|archived/compiler/x/c/vm_roundtrip_test.go|archived/compiler/x/clj/README.md|archived/compiler/x/clj/TASKS.md|archived/compiler/x/clj/cmd/vm_roundtrip/main.go|archived/compiler/x/clj/compiler.go|archived/compiler/x/clj/compiler_test.go|archived/compiler/x/clj/helpers.go|archived/compiler/x/clj/infer.go|archived/compiler/x/clj/job_test.go|archived/compiler/x/clj/roundtrip_test.go|archived/compiler/x/clj/runtime.go|archived/compiler/x/clj/tools.go|archived/compiler/x/clj/tpch_test.go|archived/compiler/x/cobol/README.md|archived/compiler/x/cobol/TASKS.md|archived/compiler/x/cobol/compiler.go|archived/compiler/x/cobol/compiler_test.go|archived/compiler/x/cobol/control.go|archived/compiler/x/cobol/helpers.go|archived/compiler/x/cobol/infer.go|archived/compiler/x/cobol/job_golden_test.go|archived/compiler/x/cobol/job_test.go|archived/compiler/x/cobol/leetcode_test.go|archived/compiler/x/cobol/lists.go|archived/compiler/x/cobol/loops.go|archived/compiler/x/cobol/roundtrip_vm_test.go|archived/compiler/x/cobol/tools.go|archived/compiler/x/cobol/tpcds_golden_test.go|archived/compiler/x/cobol/tpch_golden_test.go|archived/compiler/x/cobol/tpch_test.go|archived/compiler/x/cobol/update.go|archived/compiler/x/cpp/ERRORS.md|archived/compiler/x/cpp/README.md|archived/compiler/x/cpp/TASKS.md|archived/compiler/x/cpp/cmd/vm_roundtrip/main.go|archived/compiler/x/cpp/compiler.go|archived/compiler/x/cpp/compiler_test.go|archived/compiler/x/cpp/golden_run_test.go|archived/compiler/x/cpp/helpers.go|archived/compiler/x/cpp/inference.go|archived/compiler/x/cpp/job_golden_test.go|archived/compiler/x/cpp/job_test.go|archived/compiler/x/cpp/runtime.go|archived/compiler/x/cpp/slt_golden_test.go|archived/compiler/x/cpp/tools.go|archived/compiler/x/cpp/tpcds_golden_test.go|archived/compiler/x/cpp/tpcds_test.go|archived/compiler/x/cpp/tpch_golden_test.go|archived/compiler/x/cpp/tpch_test.go|archived/compiler/x/cpp/vm_roundtrip_test.go|archived/compiler/x/cs/ERRORS.md|archived/compiler/x/cs/README.md|archived/compiler/x/cs/TASKS.md|archived/compiler/x/cs/compiler.go|archived/compiler/x/cs/compiler_test.go|archived/compiler/x/cs/helpers.go|archived/compiler/x/cs/infer.go|archived/compiler/x/cs/job_test.go|archived/compiler/x/cs/roundtrip_vm_test.go|archived/compiler/x/cs/runtime.go|archived/compiler/x/cs/tools.go|archived/compiler/x/cs/tpch_test.go|archived/compiler/x/dart/ERRORS.md|archived/compiler/x/dart/README.md|archived/compiler/x/dart/TASKS.md|archived/compiler/x/dart/cmd/vm_roundtrip/main.go|archived/compiler/x/dart/compiler.go|archived/compiler/x/dart/compiler_test.go|archived/compiler/x/dart/helpers.go|archived/compiler/x/dart/infer.go|archived/compiler/x/dart/job_test.go|archived/compiler/x/dart/leetcode_test.go|archived/compiler/x/dart/runtime.go|archived/compiler/x/dart/slt_test.go|archived/compiler/x/dart/tools.go|archived/compiler/x/dart/tpcds_test.go|archived/compiler/x/dart/tpch_test.go|archived/compiler/x/erlang/README.md|archived/compiler/x/erlang/TASKS.md|archived/compiler/x/erlang/cmd/vm_roundtrip/main.go|archived/compiler/x/erlang/compiler.go|archived/compiler/x/erlang/compiler_test.go|archived/compiler/x/erlang/helpers.go|archived/compiler/x/erlang/infer.go|archived/compiler/x/erlang/job_q1_test.go|archived/compiler/x/erlang/job_test.go|archived/compiler/x/erlang/runtime.go|archived/compiler/x/erlang/tools.go|archived/compiler/x/erlang/tpch_q1_test.go|archived/compiler/x/erlang/tpch_test.go|archived/compiler/x/ex/ERRORS.md|archived/compiler/x/ex/README.md|archived/compiler/x/ex/TASKS.md|archived/compiler/x/ex/compiler.go|archived/compiler/x/ex/compiler_test.go|archived/compiler/x/ex/expr.go|archived/compiler/x/ex/helpers.go|archived/compiler/x/ex/infer.go|archived/compiler/x/ex/job_golden_test.go|archived/compiler/x/ex/job_test.go|archived/compiler/x/ex/leetcode_test.go|archived/compiler/x/ex/runtime.go|archived/compiler/x/ex/tools.go|archived/compiler/x/ex/tpcds_test.go|archived/compiler/x/ex/tpch_test.go|archived/compiler/x/ex/vm_roundtrip_test.go|archived/compiler/x/fortran/README.md|archived/compiler/x/fortran/TASKS.md|archived/compiler/x/fortran/cmd/vm_compare/main.go|archived/compiler/x/fortran/compiler.go|archived/compiler/x/fortran/compiler_test.go|archived/compiler/x/fortran/format.go|archived/compiler/x/fortran/helpers.go|archived/compiler/x/fortran/infer.go|archived/compiler/x/fortran/leetcode_test.go|archived/compiler/x/fortran/tools.go|archived/compiler/x/fortran/tpch_test.go|archived/compiler/x/fs/ERRORS.md|archived/compiler/x/fs/README.md|archived/compiler/x/fs/TASKS.md|archived/compiler/x/fs/compiler.go|archived/compiler/x/fs/compiler_test.go|archived/compiler/x/fs/job_test.go|archived/compiler/x/fs/runtime.go|archived/compiler/x/fs/tools.go|archived/compiler/x/fs/tpcds_q1_test.go|archived/compiler/x/fs/tpch_test.go|archived/compiler/x/fs/util.go|archived/compiler/x/hs/ERRORS.md|archived/compiler/x/hs/README.md|archived/compiler/x/hs/TASKS.md|archived/compiler/x/hs/cmd/vm_roundtrip/main.go|archived/compiler/x/hs/compiler.go|archived/compiler/x/hs/compiler_test.go|archived/compiler/x/hs/helpers.go|archived/compiler/x/hs/infer.go|archived/compiler/x/hs/job_golden_test.go|archived/compiler/x/hs/runtime.go|archived/compiler/x/hs/tools.go|archived/compiler/x/hs/tpcds_golden_test.go|archived/compiler/x/hs/tpch_golden_test.go|archived/compiler/x/hs/tpch_test.go|archived/compiler/x/java/ERRORS.md|archived/compiler/x/java/README.md|archived/compiler/x/java/TASKS.md|archived/compiler/x/java/compiler.go|archived/compiler/x/java/compiler_test.go|archived/compiler/x/java/expressions.go|archived/compiler/x/java/helpers.go|archived/compiler/x/java/infer.go|archived/compiler/x/java/job_test.go|archived/compiler/x/java/statements.go|archived/compiler/x/java/tools.go|archived/compiler/x/java/tpcds_q1_test.go|archived/compiler/x/java/tpch_q1_test.go|archived/compiler/x/java/tpch_test.go|archived/compiler/x/jvm/TASKS.md|archived/compiler/x/jvm/compiler.go|archived/compiler/x/kt/ERRORS.md|archived/compiler/x/kt/README.md|archived/compiler/x/kt/TASKS.md|archived/compiler/x/kt/cmd/vm_roundtrip/main.go|archived/compiler/x/kt/compiler.go|archived/compiler/x/kt/compiler_test.go|archived/compiler/x/kt/helpers.go|archived/compiler/x/kt/infer.go|archived/compiler/x/kt/job_golden_test.go|archived/compiler/x/kt/job_test.go|archived/compiler/x/kt/runtime.go|archived/compiler/x/kt/tools.go|archived/compiler/x/kt/tpcds_golden_test.go|archived/compiler/x/kt/tpcds_test.go|archived/compiler/x/kt/tpch_golden_test.go|archived/compiler/x/kt/tpch_test.go|archived/compiler/x/lua/ERRORS.md|archived/compiler/x/lua/README.md|archived/compiler/x/lua/TASKS.md|archived/compiler/x/lua/cmd/vm_roundtrip/main.go|archived/compiler/x/lua/compiler.go|archived/compiler/x/lua/compiler_test.go|archived/compiler/x/lua/expressions.go|archived/compiler/x/lua/helpers.go|archived/compiler/x/lua/infer.go|archived/compiler/x/lua/job_golden_test.go|archived/compiler/x/lua/runtime.go|archived/compiler/x/lua/statements.go|archived/compiler/x/lua/tools.go|archived/compiler/x/lua/tpcds_test.go|archived/compiler/x/lua/tpch_q1_test.go|archived/compiler/x/lua/tpch_test.go|archived/compiler/x/mlir/Makefile|archived/compiler/x/mlir/README.md|archived/compiler/x/mlir/TASKS.md|archived/compiler/x/mlir/compiler.go|archived/compiler/x/mlir/compiler_test.go|archived/compiler/x/mlir/tools.go|archived/compiler/x/mlir/tpch_test.go|archived/compiler/x/ocaml/ERRORS.md|archived/compiler/x/ocaml/README.md|archived/compiler/x/ocaml/TASKS.md|archived/compiler/x/ocaml/cmd/vm_roundtrip/main.go|archived/compiler/x/ocaml/compiler.go|archived/compiler/x/ocaml/compiler_test.go|archived/compiler/x/ocaml/roundtrip.go|archived/compiler/x/ocaml/roundtrip_vm_test.go|archived/compiler/x/ocaml/tools.go|archived/compiler/x/ocaml/tpcds_test.go|archived/compiler/x/ocaml/tpch_test.go|archived/compiler/x/pas/ERRORS.md|archived/compiler/x/pas/README.md|archived/compiler/x/pas/TASKS.md|archived/compiler/x/pas/cmd/vm_roundtrip/main.go|archived/compiler/x/pas/compiler.go|archived/compiler/x/pas/compiler_test.go|archived/compiler/x/pas/helpers.go|archived/compiler/x/pas/job_golden_test.go|archived/compiler/x/pas/tools.go|archived/compiler/x/pas/tpcds_golden_test.go|archived/compiler/x/pas/tpch_golden_test.go|archived/compiler/x/pas/tpch_test.go|archived/compiler/x/php/ERRORS.md|archived/compiler/x/php/README.md|archived/compiler/x/php/TASKS.md|archived/compiler/x/php/cmd/vm_roundtrip/main.go|archived/compiler/x/php/compiler.go|archived/compiler/x/php/compiler_test.go|archived/compiler/x/php/helpers.go|archived/compiler/x/php/infer.go|archived/compiler/x/php/job_test.go|archived/compiler/x/php/leetcode_test.go|archived/compiler/x/php/runtime.go|archived/compiler/x/php/tools.go|archived/compiler/x/php/tpcds_test.go|archived/compiler/x/php/tpch_golden_test.go|archived/compiler/x/php/tpch_test.go|archived/compiler/x/pl/ERRORS.md|archived/compiler/x/pl/README.md|archived/compiler/x/pl/TASKS.md|archived/compiler/x/pl/cmd/vm_roundtrip/main.go|archived/compiler/x/pl/compiler.go|archived/compiler/x/pl/compiler_test.go|archived/compiler/x/pl/expressions.go|archived/compiler/x/pl/helpers.go|archived/compiler/x/pl/infer.go

---

## 🔧 Code Patches (Full Diffs)

Task: refactor. Files: src/236, tests/0, docs/64, config/0. Scope: 300 files, +0/-0 lines.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states moving compiler code to archived/compiler, and all 300 files listed are in archived/compiler directory, with zero line changes consistent with pure file moves.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title and description correctly describe moving packages to archived locations, and the file list shows 300 files all moved to archived/compiler, matching the description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The description accurately states moving compiler code to `archived/compiler`, and the file list shows 300 files all located in `archived/compiler/` paths. The zero line changes (+0/-0) are consistent with pure file moves without content modifications, which aligns with a refactoring task that reorganizes code structure.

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
