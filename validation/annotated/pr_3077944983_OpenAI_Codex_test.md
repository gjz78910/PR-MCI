# PR Annotation: 3077944983

## 📊 PR Metadata

- **PR ID:** 3077944983
- **PR Number:** #322
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/seasonedcc/remix-forms/pull/322

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +35 / -0 (total churn: 35)
- **File types:** .tsx:1

---

## 📝 PR Title

```
Add SchemaForm tests
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

packages/remix-forms/src/schema-form.test.tsx

---

## 🔧 Code Patches (Full Diffs)

@@ -79,4 +79,39 @@ describe('SchemaForm', () => {
 
     expect(html).toContain('Sending')
   })
+
+  it('uses default values defined in the schema', () => {
+    const schema = z.object({
+      name: z.string().default('John'),
+    })
+
+    const html = renderToStaticMarkup(<SchemaForm schema={schema} />)
+
+    expect(html).toContain('value="John"')
+  })
+
+  it('adds an empty select option for optional enum fields', () => {
+    const schema = z.object({
+      choice: z.enum(['a', 'b']).optional(),
+    })
+
+    const html = renderToStaticMarkup(
+      <SchemaForm schema={schema} emptyOptionLabel="-" />
+    )
+
+    expect(html).toMatch(/<option value=""[^>]*>-<\/option>/)
+  })
+
+  it('focuses the first field with an error', () => {
+    const schema = z.object({
+      first: z.string(),
+      second: z.string(),
+    })
+
+    const html = renderToStaticMarkup(
+      <SchemaForm schema={schema} errors={{ second: ['Required'] }} />
+    )
+
+    expect(html).toMatch(/<input[^>]*autofocus[^>]*name="second"/)
+  })
 })

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title states "Add SchemaForm tests" and the code changes add exactly three new test cases to the schema-form.test.tsx file, matching the title's description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes adding SchemaForm tests, and the implementation adds three test cases covering default values, optional enum fields, and error field focusing, which aligns with the title.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned because the title clearly states "Add SchemaForm tests" and the code changes implement exactly that by adding three new test cases to the existing test file, with the changes directly corresponding to the title's claim.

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
