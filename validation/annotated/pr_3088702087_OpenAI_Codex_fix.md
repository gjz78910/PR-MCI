# PR Annotation: 3088702087

## 📊 PR Metadata

- **PR ID:** 3088702087
- **PR Number:** #2447
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/angular-eslint/angular-eslint/pull/2447

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 1
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +216 / -13 (total churn: 229)
- **File types:** .ts:2|.md:1

---

## 📝 PR Title

```
fix(eslint-plugin-template): [cyclomatic-complexity] handle new control flow syntax
```

## 📄 PR Description (Body)

```
Fixes #2252
```

---

## 📁 Files Changed

packages/eslint-plugin-template/docs/rules/cyclomatic-complexity.md|packages/eslint-plugin-template/src/rules/cyclomatic-complexity.ts|packages/eslint-plugin-template/tests/rules/cyclomatic-complexity/cases.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -132,6 +132,42 @@ interface Options {
 </div>
 ```
 
+<br>
+
+---
+
+<br>
+
+#### Custom Config
+
+```json
+{
+  "rules": {
+    "@angular-eslint/template/cyclomatic-complexity": [
+      "error",
+      {
+        "maxComplexity": 3
+      }
+    ]
+  }
+}
+```
+
+<br>
+
+#### ❌ Invalid Code
+
+```html
+@if (cond) {
+  @for (item of items; track item.id) {
+    @switch (item) {
+      @case ('a') {}
+      @default {}
+    }
+  }
+}
+```
+
 </details>
 
 <br>
@@ -241,6 +277,103 @@ interface Options {
 </div>
 ```
 
+<br>
+
+---
+
+<br>
+
+#### Custom Config
+
+```json
+{
+  "rules": {
+    "@angular-eslint/template/cyclomatic-complexity": [
+      "error",
+      {
+        "maxComplexity": 1
+      }
+    ]
+  }
+}
+```
+
+<br>
+
+#### ✅ Valid Code
+
+```html
+@if (condition) {
+  <div>Content</div>
+} @else {
+  <div>Other</div>
+}
+```
+
+<br>
+
+---
+
+<br>
+
+#### Custom Config
+
+```json
+{
+  "rules": {
+    "@angular-eslint/template/cyclomatic-complexity": [
+      "error",
+      {
+        "maxComplexity": 1
+      }
+    ]
+  }
+}
+```
+
+<br>
+
+#### ✅ Valid Code
+
+```html
+@for (item of items; track item.id) {
+  {{ item }}
+}
+```
+
+<br>
+
+---
+
+<br>
+
+#### Custom Config
+
+```json
+{
+  "rules": {
+    "@angular-eslint/template/cyclomatic-complexity": [
+      "error",
+      {
+        "maxComplexity": 3
+      }
+    ]
+  }
+}
+```
+
+<br>
+
+#### ✅ Valid Code
+
+```html
+@switch (value) {
+  @case ('a') { <span>A</span> }
+  @case ('b') { <span>B</span> }
+  @default { <span>Default</span> }
+}
+```
+
 </details>
 
 <br>
---FILE---
@@ -1,6 +1,11 @@
-import type {
+import {
+  Node,
   TmplAstBoundAttribute,
   TmplAstTextAttribute,
+  TmplAstIfBlock,
+  TmplAstForLoopBlock,
+  TmplAstSwitchBlockCase,
+  ParseSourceSpan,
 } from '@angular-eslint/bundled-angular-compiler';
 import { getTemplateParserServices } from '@angular-eslint/utils';
 import { createESLintRule } from '../utils/create-eslint-rule';
@@ -40,21 +45,39 @@ export default createESLintRule<Options, MessageIds>({
     let totalComplexity = 0;
     const parserServices = getTemplateParserServices(context);
 
-    return {
-      'BoundAttribute[name=/^(ngForOf|ngIf|ngSwitchCase)$/], TextAttribute[name="ngSwitchDefault"]'({
-        sourceSpan,
-      }: TmplAstBoundAttribute | TmplAstTextAttribute) {
-        totalComplexity += 1;
+    function increment(node: { sourceSpan: ParseSourceSpan }): void {
+      totalComplexity += 1;
+
+      if (totalComplexity <= maxComplexity) return;
 
-        if (totalComplexity <= maxComplexity) return;
+      const loc = parserServices.convertNodeSourceSpanToLoc(node.sourceSpan);
 
-        const loc = parserServices.convertNodeSourceSpanToLoc(sourceSpan);
+      context.report({
+        messageId: 'cyclomaticComplexity',
+        loc,
+        data: { maxComplexity, totalComplexity },
+      });
+    }
 
-        context.report({
-          messageId: 'cyclomaticComplexity',
-          loc,
-          data: { maxComplexity, totalComplexity },
-        });
+    return {
+      '*': (node: Node) => {
+        if (
+          node instanceof TmplAstBoundAttribute &&
+          /^(ngForOf|ngIf|ngSwitchCase)$/.test(node.name)
+        ) {
+          increment(node);
+        } else if (
+          node instanceof TmplAstTextAttribute &&
+          node.name === 'ngSwitchDefault'
+        ) {
+          increment(node);
+        } else if (
+          node instanceof TmplAstIfBlock ||
+          node instanceof TmplAstForLoopBlock ||
+          node instanceof TmplAstSwitchBlockCase
+        ) {
+          increment(node);
+        }
       },
     };
   },
---FILE---
@@ -44,6 +44,34 @@ export const valid: readonly (string | ValidTestCase<Options>)[] = [
       `,
     options: [{ maxComplexity: 5 }],
   },
+  {
+    code: `
+        @if (condition) {
+          <div>Content</div>
+        } @else {
+          <div>Other</div>
+        }
+      `,
+    options: [{ maxComplexity: 1 }],
+  },
+  {
+    code: `
+        @for (item of items; track item.id) {
+          {{ item }}
+        }
+      `,
+    options: [{ maxComplexity: 1 }],
+  },
+  {
+    code: `
+        @switch (value) {
+          @case ('a') { <span>A</span> }
+          @case ('b') { <span>B</span> }
+          @default { <span>Default</span> }
+        }
+      `,
+    options: [{ maxComplexity: 3 }],
+  },
 ];
 
 export const invalid: readonly InvalidTestCase<MessageIds, Options>[] = [
@@ -124,4 +152,23 @@ export const invalid: readonly InvalidTestCase<MessageIds, Options>[] = [
     ],
     options: [{ maxComplexity: 6 }],
   }),
+  {
+    code: `
+        @if (cond) {
+          @for (item of items; track item.id) {
+            @switch (item) {
+              @case ('a') {}
+              @default {}
+            }
+          }
+        }
+      `,
+    options: [{ maxComplexity: 3 }],
+    errors: [
+      {
+        messageId,
+        data: { maxComplexity: 3, totalComplexity: 4 },
+      },
+    ],
+  },
 ];

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes adding support for new Angular control flow syntax in cyclomatic complexity rule, and code changes implement exactly that by handling @if, @for, and @switch blocks.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes directly implement the fix described in the title - updating the rule to handle new control flow syntax with corresponding tests and documentation examples.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** PR title states the fix handles new control flow syntax, and the code changes add support for TmplAstIfBlock, TmplAstForLoopBlock, and TmplAstSwitchBlockCase nodes, along with tests and documentation for @if, @for, and @switch syntax, perfectly matching the description.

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
