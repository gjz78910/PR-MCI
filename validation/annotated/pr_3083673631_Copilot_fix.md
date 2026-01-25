# PR Annotation: 3083673631

## 📊 PR Metadata

- **PR ID:** 3083673631
- **PR Number:** #1367
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/MikePopoloski/slang/pull/1367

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
[WIP] [slang-tidy] OnlyAssignedOnReset triggered incorrectly with structs and for loops
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ```

> module test;

>     struct {

>         logic x;

>         logic z;

>     } k [1:0];

>     logic clk_i;

>     logic rst_ni;

>     logic a, b, c, d;

> 

>     always_ff @(posedge clk_i or negedge rst_ni) begin

>         if (~rst_ni) begin

>             k <= '{default: 0};

>         end else begin

>             for (int i = 0; i < 2; i++) begin

>                 if (d) begin

>                     k[i].x <= 1'b1;

>                     k[i].z <= 1'b1;

>                 end

>             end

>         end

>     end

> endmodule

> ```

> 

> Even if `k` is assigned on the `else` reset clause, the `OnlyAssignedOnReset` check is triggered.


Fixes #1121.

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

**Notes (brief reason):** PR description claims to fix a bug but contains zero code changes, indicating no implementation was actually made.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR is marked as [WIP] and describes a fix, but no files were modified, suggesting the work was never completed or committed.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** PR description indicates a bug fix is being worked on, but zero files were changed, making this a clear case of phantom changes where the description doesn't match the actual code state.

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

PR description explicitly states "Fixes #1121" and describes a bug fix for OnlyAssignedOnReset check, but the code statistics show 0 files changed with +0/-0 lines, indicating no actual code modifications were made.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
