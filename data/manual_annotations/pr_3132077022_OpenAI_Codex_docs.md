# PR Annotation: 3132077022

## 📊 PR Metadata

- **PR ID:** 3132077022
- **PR Number:** #585
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/wei/socialify/pull/585

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 1
- **Lines:** +45 / -2 (total churn: 47)
- **File types:** .yml:1|.md:1

---

## 📝 PR Title

```
📝 Improve release notes
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.github/workflows/auto-tag.yml|.changeset/tender-schools-report.md

---

## 🔧 Code Patches (Full Diffs)

@@ -38,15 +38,53 @@ jobs:
           git tag v${{ steps.get_version.outputs.version }}
           git push origin v${{ steps.get_version.outputs.version }}
 
+      - name: Get Previous Tag
+        if: steps.get_version.outputs.version != ''
+        id: prev_tag
+        env:
+          GH_TOKEN: ${{ secrets.PAT }}
+        run: |
+          PREV=$(gh release list -L 1 --exclude-drafts --json tagName --jq '.[0].tagName')
+          echo "tag=$PREV" >> "$GITHUB_OUTPUT"
+
+      - name: Generate Release Notes
+        if: steps.get_version.outputs.version != ''
+        id: release_notes
+        env:
+          PREVIOUS_TAG: ${{ steps.prev_tag.outputs.tag }}
+          GH_TOKEN: ${{ secrets.PAT }}
+          REPO: ${{ github.repository }}
+        run: |
+          DIFF=$(git diff "$PREVIOUS_TAG"..HEAD -- CHANGELOG.md | grep '^+-' | sed 's/^+//')
+          echo "changelog<<EOF" >> "$GITHUB_OUTPUT"
+          echo "$DIFF" >> "$GITHUB_OUTPUT"
+          echo "EOF" >> "$GITHUB_OUTPUT"
+
+          PR_NUMS=$(git log "$PREVIOUS_TAG"..HEAD --pretty=%s | grep -oE '#[0-9]+' | tr -d '#' | sort -u)
+          PR_LIST=""
+          for pr in $PR_NUMS; do
+            TITLE=$(gh pr view "$pr" --repo "$REPO" --json title --jq .title)
+            PR_LIST="${PR_LIST}\n- [#${pr}](https://github.com/${REPO}/pull/${pr}) ${TITLE}"
+          done
+          echo "prs<<EOF" >> "$GITHUB_OUTPUT"
+          echo -e "$PR_LIST" >> "$GITHUB_OUTPUT"
+          echo "EOF" >> "$GITHUB_OUTPUT"
+
       - name: Create GitHub Release
         if: steps.get_version.outputs.version != ''
         uses: softprops/action-gh-release@v2
         with:
           tag_name: v${{ steps.get_version.outputs.version }}
           name: Release v${{ steps.get_version.outputs.version }}
           body: |
-            https://github.com/${{ github.repository }}/commit/${{ github.sha }}
+            ## What's Changed
+            ${{ steps.release_notes.outputs.changelog }}
+
+            ## Merged Pull Requests
+            ${{ steps.release_notes.outputs.prs }}
 
-            See [CHANGELOG.md](./CHANGELOG.md) for details.
+            ## Links
+            - **Commit**: https://github.com/${{ github.repository }}/commit/${{ github.sha }}
+            - **Full Changelog**: [CHANGELOG.md](./CHANGELOG.md)
           draft: false
           prerelease: ${{ contains(steps.get_version.outputs.version, 'alpha') || contains(steps.get_version.outputs.version, 'beta') || contains(steps.get_version.outputs.version, 'rc') }}
---FILE---
@@ -0,0 +1,5 @@
+---
+"socialify": patch
+---
+
+📝 Improve release notes

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is empty while the code adds automated release note generation with changelog extraction and PR listing functionality, leaving the improvement details unexplained.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description is blank despite significant workflow changes that automate release note generation by extracting changelog diffs and PR information, making it unclear what improvements were made.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR description is empty while the code implements automated release note generation with changelog extraction and PR listing, failing to explain how release notes were improved.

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

The PR description is completely blank, providing no explanation of the changes. The code adds automated release note generation functionality that extracts changelog entries and PR information, and updates the release body format, but none of this is described in the PR body.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
