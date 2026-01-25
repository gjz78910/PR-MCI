# PR Annotation: 3071661822

## 📊 PR Metadata

- **PR ID:** 3071661822
- **PR Number:** #59
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/sqlrooms/sqlrooms/pull/59

## 📈 Code Change Statistics

- **Files Changed:** 217
  - Source files: 124
  - Test files: 0
  - Doc files: 43
  - Config files: 50
- **Lines:** +15434 / -5640 (total churn: 21074)
- **File types:** .tsx:62|.ts:48|.json:46|.md:39|.js:9

---

## 📝 PR Title

```
chore: Add AGENTS usage guide
```

## 📄 PR Description (Body)

```
## Summary
- add `AGENTS.md` with instructions for using the repo

## Testing
- `git status --short`
```

---

## 📁 Files Changed

AGENTS.md|examples/ai/package.json|examples/cosmos-embedding/package.json|examples/cosmos/package.json|examples/mosaic/package.json|package.json|packages/ai/package.json|packages/cosmos/package.json|packages/data-table/package.json|packages/dropzone/package.json|packages/layout/package.json|packages/monaco-editor/package.json|packages/mosaic/package.json|packages/project-builder/package.json|packages/project-config/package.json|packages/project/package.json|packages/recharts/package.json|packages/s3-browser/package.json|packages/sql-editor/package.json|packages/ui/package.json|packages/utils/package.json|packages/vega/package.json|turbo.json|.github/workflows/deploy-docs.yml|.github/workflows/sync-examples.yml|CHANGELOG.md|README.md|docs/.vitepress/config.ts|docs/.vitepress/theme/Layout.vue|docs/architecture.md|docs/examples.md|docs/getting-started.md|docs/index.md|docs/media/examples/deckgl-discuss.webp|docs/overview.md|docs/public/foursquare-logo.svg|docs/upgrade-guide.md|examples/ai/tailwind.config.ts|examples/cosmos-embedding/tailwind.config.ts|examples/cosmos/tailwind.config.ts|examples/deckgl-discuss/eslint.config.js|examples/deckgl-discuss/index.html|examples/deckgl-discuss/package.json|examples/deckgl-discuss/postcss.config.js|examples/deckgl-discuss/src/app.tsx|examples/deckgl-discuss/src/components/DiscussionPanel.tsx|examples/deckgl-discuss/src/components/MainView.tsx|examples/deckgl-discuss/src/components/MapView.tsx|examples/deckgl-discuss/src/index.css|examples/deckgl-discuss/src/main.tsx|examples/deckgl-discuss/src/store.ts|examples/deckgl-discuss/src/vite-env.d.ts|examples/deckgl-discuss/tailwind.config.ts|examples/deckgl-discuss/tsconfig.app.json|examples/deckgl-discuss/tsconfig.json|examples/deckgl-discuss/tsconfig.node.json|examples/deckgl-discuss/vite.config.ts|examples/get-started/README.md|examples/get-started/eslint.config.js|examples/get-started/index.html|examples/get-started/package.json|examples/get-started/postcss.config.js|examples/get-started/src/app.tsx|examples/get-started/src/components/MainView.tsx|examples/get-started/src/index.css|examples/get-started/src/main.tsx|examples/get-started/src/store.ts|examples/get-started/src/vite-env.d.ts|examples/get-started/tailwind.config.ts|examples/get-started/tsconfig.app.json|examples/get-started/tsconfig.json|examples/get-started/tsconfig.node.json|examples/get-started/vite.config.ts|examples/mosaic/tailwind.config.ts|examples/nextjs/package.json|examples/sql-editor/.gitignore|examples/sql-editor/README.md|examples/sql-editor/components.json|examples/sql-editor/eslint.config.js|examples/sql-editor/index.html|examples/sql-editor/package.json|examples/sql-editor/src/MainView.tsx|examples/sql-editor/src/index.css|examples/sql-editor/src/main.tsx|examples/sql-editor/src/store.ts|examples/sql-editor/src/vite-env.d.ts|examples/sql-editor/tsconfig.app.json|examples/sql-editor/tsconfig.json|examples/sql-editor/tsconfig.node.json|examples/sql-editor/vite.config.ts|lerna.json|packages/ai/CHANGELOG.md|packages/ai/src/analysis.ts|packages/ai/src/hooks/useScrollToBottom.ts|packages/cosmos/CHANGELOG.md|packages/data-table/CHANGELOG.md|packages/data-table/README.md|packages/data-table/src/ColumnTypeBadge.tsx|packages/data-table/src/DataTableArrowPaginated.tsx|packages/data-table/src/DataTablePaginated.tsx|packages/data-table/src/DataTableVirtualized.tsx|packages/data-table/src/QueryDataTable.tsx|packages/data-table/src/QueryDataTableActionsMenu.tsx|packages/data-table/src/index.ts|packages/data-table/src/useArrowDataTable.tsx|packages/data-table/src/utils.ts|packages/discuss/CHANGELOG.md|packages/discuss/README.md|packages/discuss/eslint.config.js|packages/discuss/package.json|packages/discuss/src/DiscussSlice.ts|packages/discuss/src/DiscussionList.tsx|packages/discuss/src/components/CommentItem.tsx|packages/discuss/src/components/DeleteConfirmDialog.tsx|packages/discuss/src/components/DiscussionItem.tsx|packages/discuss/src/components/EditCommentForm.tsx|packages/discuss/src/index.ts|packages/discuss/tsconfig.json|packages/discuss/typedoc.js|packages/dropzone/CHANGELOG.md|packages/duckdb/CHANGELOG.md|packages/duckdb/README_query_cancellation.md|packages/duckdb/package.json|packages/duckdb/src/DuckDbSlice.ts|packages/duckdb/src/connectors/BaseDuckDbConnector.ts|packages/duckdb/src/connectors/DuckDbConnector.ts|packages/duckdb/src/connectors/WasmDuckDbConnector.ts|packages/duckdb/src/duckdb-utils.ts|packages/duckdb/src/exportToCsv.ts|packages/duckdb/src/index.ts|packages/duckdb/src/schemaTree.ts|packages/duckdb/src/typeCategories.ts|packages/duckdb/src/types.ts|packages/duckdb/src/useSql.ts|packages/eslint-config/CHANGELOG.md|packages/eslint-config/package.json|packages/jest-config/CHANGELOG.md|packages/jest-config/package.json|packages/layout/CHANGELOG.md|packages/monaco-editor/CHANGELOG.md|packages/monaco-editor/src/components/MonacoEditor.tsx|packages/mosaic/CHANGELOG.md|packages/project-builder/CHANGELOG.md|packages/project-builder/src/ProjectBuilder.tsx|packages/project-builder/src/ProjectBuilderStore.ts|packages/project-config/CHANGELOG.md|packages/project/CHANGELOG.md|packages/recharts/CHANGELOG.md|packages/s3-browser/CHANGELOG.md|packages/schema-tree/CHANGELOG.md|packages/schema-tree/README.md|packages/schema-tree/eslint.config.js|packages/schema-tree/package.json|packages/schema-tree/src/TableSchemaTree.tsx|packages/schema-tree/src/index.ts|packages/schema-tree/src/nodes/BaseTreeNode.tsx|packages/schema-tree/src/nodes/ColumnTreeNode.tsx|packages/schema-tree/src/nodes/DatabaseTreeNode.tsx|packages/schema-tree/src/nodes/SchemaTreeNode.tsx|packages/schema-tree/src/nodes/TableTreeNode.tsx|packages/schema-tree/src/nodes/TreeNodeActionsMenu.tsx|packages/schema-tree/tsconfig.json|packages/schema-tree/typedoc.js|packages/sql-editor/CHANGELOG.md|packages/sql-editor/README.md|packages/sql-editor/src/SqlEditor.tsx|packages/sql-editor/src/SqlEditorModal.tsx|packages/sql-editor/src/SqlEditorSlice.tsx|packages/sql-editor/src/SqlMonacoEditor.tsx|packages/sql-editor/src/components/CreateTableModal.tsx|packages/sql-editor/src/components/DeleteSqlQueryModal.tsx|packages/sql-editor/src/components/QueryEditorPanel.tsx|packages/sql-editor/src/components/QueryEditorPanelActions.tsx|packages/sql-editor/src/components/QueryEditorPanelEditor.tsx|packages/sql-editor/src/components/QueryEditorPanelTabsList.tsx|packages/sql-editor/src/components/QueryResultPanel.tsx|packages/sql-editor/src/components/RenameSqlQueryModal.tsx|packages/sql-editor/src/components/SqlEditorHeader.tsx|packages/sql-editor/src/components/SqlQueryDataSourcesPanel.tsx|packages/sql-editor/src/components/SqlReferenceButton.tsx|packages/sql-editor/src/components/TableStructurePanel.tsx|packages/sql-editor/src/hooks/index.ts|packages/sql-editor/src/hooks/useMonacoEditor.ts|packages/sql-editor/src/hooks/useQueryExecution.ts|packages/sql-editor/src/hooks/useQueryTabManagement.ts|packages/sql-editor/src/hooks/useTableManagement.ts|packages/sql-editor/src/index.ts|packages/typedoc-config/CHANGELOG.md|packages/typedoc-config/package.json|packages/typescript-config/CHANGELOG.md|packages/typescript-config/package.json|packages/ui/CHANGELOG.md|packages/ui/src/components/combobox.tsx|packages/ui/src/components/command.tsx|packages/ui/src/components/context-menu.tsx|packages/ui/src/components/dialog.tsx|packages/ui/src/components/error-pane.tsx|packages/ui/src/components/menu-bar.tsx|packages/ui/src/components/pagination.tsx|packages/ui/src/components/progress-modal.tsx|packages/ui/src/components/progress.tsx|packages/ui/src/components/resizable.tsx|packages/ui/src/components/scroll-area.tsx|packages/ui/src/components/separator.tsx|packages/ui/src/components/sheet.tsx|packages/ui/src/components/tree.tsx|packages/ui/src/hooks/useAspectRatioDimensions.ts|packages/ui/src/hooks/useRelativeCoordinates.ts|packages/ui/src/index.ts|packages/ui/src/tailwind-preset.ts|packages/utils/CHANGELOG.md|packages/utils/src/browser.ts|packages/utils/src/helpers.ts|packages/utils/src/index.ts|packages/vega/CHANGELOG.md|packages/vega/src/VegaLiteChart.tsx|pnpm-lock.yaml

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,49 @@
+# AGENTS Usage Guide
+
+This repository is a monorepo managed with pnpm and Turbo. The top-level directories are:
+
+- `packages/` – individual packages that make up the SQLRooms framework
+- `examples/` – runnable sample applications
+- `docs/` – VitePress documentation source and generated API docs
+
+Each package under `packages/` contains its own `README.md` and `tsconfig.json` for TypeScript configuration.
+
+## Key scripts
+
+The root `package.json` exposes several important scripts:
+
+- `pnpm build` – builds all packages via Turbo
+- `pnpm test` – runs Jest tests across packages
+- `pnpm lint` – checks code with ESLint
+- `pnpm format` – formats files using Prettier
+- `pnpm docs:dev` – starts local documentation with hot reload
+- `pnpm docs:build` – builds the documentation site
+- `pnpm docs:preview` – previews the built docs
+
+Node.js version **>=22** is required.
+
+## Running example apps
+
+To run an example application:
+
+```bash
+pnpm build          # build all packages
+cd examples/ai      # or another example directory
+pnpm dev            # start the example
+```
+
+## Git LFS for documentation media
+
+Media under `docs/media/` is stored using Git LFS. After cloning the repository run:
+
+```bash
+git lfs install
+git lfs pull
+```
+
+New files added to `docs/media/` will be tracked automatically.
+
+## Contributing
+
+When adding features, update the relevant documentation and verify that example applications work with your changes. See `CONTRIBUTING.md` for full guidelines.
+
---FILE---
@@ -27,23 +27,13 @@ Node.js version **>=22** is required.
 To run an example application:
 
 ```bash
-pnpm build          # build all packages
+pnpm build          # build all sqlrooms packages
+pnpm build:examples # build all examples
+pnpm build:all      # build all sqlrooms packages and examples
 cd examples/ai      # or another example directory
 pnpm dev            # start the example
 ```
 
-## Git LFS for documentation media
-
-Media under `docs/media/` is stored using Git LFS. After cloning the repository run:
-
-```bash
-git lfs install
-git lfs pull
-```
-
-New files added to `docs/media/` will be tracked automatically.
-
 ## Contributing
 
 When adding features, update the relevant documentation and verify that example applications work with your changes. See `CONTRIBUTING.md` for full guidelines.
-
---FILE---
@@ -13,12 +13,12 @@ Each package under `packages/` contains its own `README.md` and `tsconfig.json`
 The root `package.json` exposes several important scripts:
 
 - `pnpm build` – builds all packages via Turbo
+- `pnpm typecheck` - runs typescript --noEmit
 - `pnpm test` – runs Jest tests across packages
 - `pnpm lint` – checks code with ESLint
 - `pnpm format` – formats files using Prettier
 - `pnpm docs:dev` – starts local documentation with hot reload
 - `pnpm docs:build` – builds the documentation site
-- `pnpm docs:preview` – previews the built docs
 
 Node.js version **>=22** is required.
 
---FILE---
@@ -7,6 +7,7 @@
     "dev": "vite",
     "build": "tsc -b && vite build",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "preview": "vite preview"
   },
   "dependencies": {
---FILE---
@@ -7,6 +7,7 @@
     "dev": "vite",
     "build": "tsc -b && vite build",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "preview": "vite preview"
   },
   "dependencies": {
---FILE---
@@ -7,6 +7,7 @@
     "dev": "vite",
     "build": "tsc -b && vite build",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "preview": "vite preview"
   },
   "dependencies": {
---FILE---
@@ -7,6 +7,7 @@
     "dev": "vite",
     "build": "tsc -b && vite build",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "preview": "vite preview"
   },
   "dependencies": {
---FILE---
@@ -22,6 +22,7 @@
     "prepare": "husky",
     "lint": "turbo lint --filter=@sqlrooms/* --",
     "typedoc": "turbo typedoc",
+    "typecheck": "turbo typecheck",
     "typedoc:watch": "turbo typedoc --concurrency=20 -- -watch",
     "graph": "turbo run build --filter=@sqlrooms/* --graph | sed 's/\\[root\\] @sqlrooms\\///g' | sed 's/#build//g' | grep -v '___ROOT___'",
     "format": "prettier --write \"**/*.{ts,tsx,md}\"",
---FILE---
@@ -44,6 +44,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -36,6 +36,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -36,6 +36,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -29,6 +29,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   },
   "dependencies": {
---FILE---
@@ -30,6 +30,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -31,6 +31,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -33,6 +33,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -22,6 +22,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   },
   "dependencies": {
---FILE---
@@ -28,6 +28,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -30,6 +30,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -30,6 +30,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -32,6 +32,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -22,6 +22,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   },
   "dependencies": {
---FILE---
@@ -23,6 +23,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   },
   "dependencies": {
---FILE---
@@ -24,6 +24,7 @@
     "_test": "jest",
     "_test:watch": "jest --watch",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   },
   "dependencies": {
---FILE---
@@ -36,6 +36,7 @@
     "dev": "tsc -w",
     "build": "tsc",
     "lint": "eslint .",
+    "typecheck": "tsc --noEmit",
     "typedoc": "typedoc"
   }
 }
---FILE---
@@ -19,6 +19,9 @@
       "dependsOn": ["^build"],
       "outputs": ["dist/**"]
     },
+    "typecheck": {
+      "dependsOn": ["^typecheck"]
+    },
     "lint": {
       "dependsOn": ["^lint"]
     },
---FILE---
@@ -1,6 +1,5 @@
 name: Deploy docs
 
-# Commenting out the trigger section to temporarily disable the workflow
 on:
   push:
     branches:
@@ -9,8 +8,9 @@ on:
       - 'packages/**'
       - 'docs/**'
       - '.github/workflows/deploy-docs.yml'
+  workflow_dispatch:
 
-# Sets permissions of the GITHUB_TOKEN to allow deployment to GitHub Pages
+# Sets permissions of the GITHUB_TOKEN to allow deployment to GitHub Pages
 permissions:
   contents: read
   pages: write
@@ -22,10 +22,7 @@ concurrency:
   cancel-in-progress: true
 
 jobs:
-  deploy:
-    environment:
-      name: github-pages
-      url: ${{ steps.deployment.outputs.page_url }}
+  build-docs:
     runs-on: ubuntu-latest
     steps:
       - name: Checkout
@@ -49,23 +46,48 @@ jobs:
           node-version: 22
           cache: 'pnpm'
 
-      - name: Setup Pages
-        uses: actions/configure-pages@v4
-
       - name: Install dependencies
         # See https://github.com/pnpm/pnpm/issues/8840
         run: pnpm install --shamefully-hoist --no-frozen-lockfile
 
+      - name: Print TypeScript, TypeDoc, and plugin versions
+        run: |
+          pnpm list typescript typedoc typedoc-vitepress-theme typedoc-plugin-markdown typedoc-plugin-zod || true
+          npx tsc --version
+          npx typedoc --version
+
+      - name: List files in packages/duckdb/src
+        run: ls -l packages/duckdb/src
       - name: Build packages
         run: pnpm build
 
       - name: Build docs
         run: pnpm docs:build
 
+      - name: Upload docs artifact
+        uses: actions/upload-artifact@v4
+        with:
+          name: docs-dist
+          path: docs/.vitepress/dist
+
+  deploy-docs:
+    needs: build-docs
+    if: github.ref == 'refs/heads/main'
+    runs-on: ubuntu-latest
+    environment:
+      name: github-pages
+      url: ${{ steps.deployment.outputs.page_url }}
+    steps:
+      - name: Download docs artifact
+        uses: actions/download-artifact@v4
+        with:
+          name: docs-dist
+          path: docs/.vitepress/dist
+
       - name: Create CNAME file
         run: echo "sqlrooms.org" > docs/.vitepress/dist/CNAME
 
-      - name: Upload artifact
+      - name: Upload artifact to GitHub Pages
         uses: actions/upload-pages-artifact@v3
         with:
           path: docs/.vitepress/dist
---FILE---
@@ -7,7 +7,7 @@ on:
       - 'examples/**'
       - 'docs/media/examples/**'
       - '.github/workflows/sync-examples.yml'
-      - 'lerna.json'
+  workflow_dispatch:
 
 jobs:
   sync:
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -38,9 +38,11 @@ Check out our [example projects](https://sqlrooms.org/examples.html) to see what
 - **[@sqlrooms/vega](/packages/vega/)**: Data visualization integration with Vega-Lite
 - **[@sqlrooms/ai](/packages/ai/)**: Optional AI integration for natural language querying
 - **[@sqlrooms/cosmos](/packages/cosmos/)**: Graph visualization capabilities
+- **[@sqlrooms/discuss](/packages/discuss/)**: Commenting and annotation
 - **[@sqlrooms/dropzone](/packages/dropzone/)**: Drag-and-drop file upload functionality
 - **[@sqlrooms/mosaic](/packages/mosaic/)**: Integration with UW Interactive Data Lab's Mosaic library
 - **[@sqlrooms/monaco-editor](/packages/monaco-editor/)**: Monaco Editor integration with specialized JSON editing support
+- **[@sqlrooms/schema-tree](/packages/schema-tree/)**: Visualizes and explores database schemas as interactive trees
 - **[@sqlrooms/utils](/packages/utils/)**: Shared helper functions for various operations
 
 ### Use Cases
---FILE---
@@ -6,7 +6,7 @@ const CORE_PACKAGES = ['project-builder', 'project-config', 'duckdb', 'ui'];
 export default defineConfig({
   ignoreDeadLinks: true,
   title: 'SQLRooms',
-  description: 'Build powerful analytics apps with DuckDB in browser',
+  description: 'Build powerful analytics apps with DuckDB',
   base: '/',
   head: [
     ['link', {rel: 'icon', href: '/logo.png'}],
@@ -110,12 +110,12 @@ export default defineConfig({
   transformPageData(pageData) {
     const canonicalUrl = `https://sqlrooms.org/${pageData.relativePath}`
       .replace(/index\.md$/, '')
-      .replace(/\.md$/, '.html')
+      .replace(/\.md$/, '.html');
 
-    pageData.frontmatter.head ??= []
+    pageData.frontmatter.head ??= [];
     pageData.frontmatter.head.push([
       'link',
-      { rel: 'canonical', href: canonicalUrl }
-    ])
-  }
+      {rel: 'canonical', href: canonicalUrl},
+    ]);
+  },
 });
---FILE---
@@ -22,6 +22,25 @@ import DefaultTheme from 'vitepress/theme';
         />
       </a>
     </template>
+
+    <template #layout-bottom>
+      <div class="foursquare-footer">
+        Supported by
+        <a
+          href="https://location.foursquare.com"
+          target="_blank"
+          rel="noopener noreferrer"
+        >
+          <img
+            width="100"
+            height="32"
+            src="/public/foursquare-logo.svg"
+            alt="Foursquare Logo"
+            decoding="async"
+          />
+        </a>
+      </div>
+    </template>
   </DefaultTheme.Layout>
 </template>
 
@@ -42,6 +61,40 @@ html:not(.dark) .video.dark {
   display: none;
 }
 
+.foursquare-footer {
+  display: flex;
+  flex-direction: column;
+  gap: 0.5rem;
+  align-items: center;
+  justify-content: center;
+  text-align: center;
+  font-size: 0.8rem;
+  color: var(--vp-c-text-2);
+  padding: 2rem 0;
+  border-top: 1px solid var(--vp-c-divider);
+  margin-top: 2rem;
+}
+
+.foursquare-footer p {
+  margin: 0;
+  color: var(--vp-c-text-2);
+  font-size: 0.9rem;
+}
+
+.foursquare-footer a {
+  color: var(--vp-c-brand-1);
+  text-decoration: none;
+  font-weight: 500;
+}
+
+.foursquare-footer a:hover {
+  text-decoration: underline;
+}
+
+html:not(.dark) .foursquare-footer img {
+  filter: invert(1);
+}
+
 @media (min-width: 640px) {
   .video {
     max-height: 256px;
---FILE---
@@ -51,44 +51,47 @@ SQLRooms is organized into several categories of packages:
 
 These packages form the foundation of any SQLRooms application:
 
-- **[@sqlrooms/project-builder](https://sqlrooms.github.io/api/project-builder/)**: The central package that provides the foundation for building analytics applications with Zustand-based state management. It handles project state management using a composable slice-based architecture, allowing applications to combine and extend functionality from different modules. The package integrates the panel system and includes DuckDB integration to keep track of database tables created as part of the project.
+- **[@sqlrooms/project-builder](/api/project-builder/)**: The central package that provides the foundation for building analytics applications with Zustand-based state management. It handles project state management using a composable slice-based architecture, allowing applications to combine and extend functionality from different modules. The package integrates the panel system and includes DuckDB integration to keep track of database tables created as part of the project.
 
-- **[@sqlrooms/project-config](https://sqlrooms.github.io/api/project-config/)**: Defines central configuration and type definitions using Zod schemas. It provides TypeScript types and interfaces along with essential constants and utilities used throughout the framework.
+- **[@sqlrooms/project-config](/api/project-config/)**: Defines central configuration and type definitions using Zod schemas. It provides TypeScript types and interfaces along with essential constants and utilities used throughout the framework.
 
-- **[@sqlrooms/duckdb](https://sqlrooms.github.io/api/duckdb/)**: Provides DuckDB integration for query execution and data source connections. It manages DuckDB-WASM instances and handles query execution with robust data source connection capabilities and ensures type-safe query results for reliable data operations.
+- **[@sqlrooms/duckdb](/api/duckdb/)**: Provides DuckDB integration for query execution and data source connections. It manages DuckDB-WASM instances and handles query execution with robust data source connection capabilities and ensures type-safe query results for reliable data operations.
 
-- **[@sqlrooms/ui](https://sqlrooms.github.io/api/ui/)**: Offers a comprehensive UI toolkit based on shadcn/ui with Tailwind preset. It includes a carefully crafted Tailwind preset configuration, a library of common UI components, robust theme management capabilities, and a collection of icons and assets.
+- **[@sqlrooms/ui](/api/ui/)**: Offers a comprehensive UI toolkit based on shadcn/ui with Tailwind preset. It includes a carefully crafted Tailwind preset configuration, a library of common UI components, robust theme management capabilities, and a collection of icons and assets.
 
 ### Feature Packages
 
 These packages provide specific functionality that can be added as needed:
 
-- **[@sqlrooms/data-table](https://sqlrooms.github.io/api/data-table/)**: An advanced interactive data grid component designed for SQL query result visualization. The table supports dynamic column sorting and pagination features for efficient data exploration and analysis.
+- **[@sqlrooms/ai](/api/ai/)**: An AI integration package that enables natural language querying and analysis capabilities. It provides tools for query generation, result interpretation, and interactive AI-powered analytics workflows.
 
-- **[@sqlrooms/sql-editor](https://sqlrooms.github.io/api/sql-editor/)**: A powerful SQL query editor that enhances the development experience with syntax highlighting and intelligent auto-completion. It maintains a query history for easy reference and provides integrated result visualization capabilities.
+- **[@sqlrooms/cosmos](/api/cosmos/)**: A graph visualization package that integrates [Cosmos](https://github.com/cosmograph-org/cosmos) for creating interactive network visualizations. It provides high-performance WebGL-based graph rendering capabilities with support for large-scale networks.
 
-- **[@sqlrooms/layout](https://sqlrooms.github.io/api/layout/)**: A sophisticated layout system and panel management solution based on [react-mosaic](https://nomcopter.github.io/react-mosaic/) that enables flexible panel layouts with intuitive sidebar and main view management. It supports smooth panel resize functionality and ensures layout persistence across sessions.
+- **[@sqlrooms/data-table](/api/data-table/)**: An advanced interactive data grid component designed for SQL query result visualization. The table supports dynamic column sorting and pagination features for efficient data exploration and analysis.
 
-- **[@sqlrooms/s3-browser](https://sqlrooms.github.io/api/s3-browser/)**: A feature-rich S3-compatible storage browser that provides an intuitive file browsing interface. It supports file upload and download operations, comprehensive directory management, and seamless S3 bucket integration.
+- **[@sqlrooms/discuss](/api/discuss/)**: A discussion system for collaborative analytics applications. It provides threaded conversations, anchor-based discussions linked to data points, real-time state management, and customizable rendering components. The package includes built-in forms for adding, editing, and replying to comments with delete confirmation dialogs.
 
-- **[@sqlrooms/vega](https://sqlrooms.github.io/api/vega/)**: A data visualization package that integrates [Vega-Lite](https://vega.github.io/vega-lite/) for creating sophisticated interactive visualizations. It provides React components for rendering Vega specifications and handling visualization interactions.
+- **[@sqlrooms/dropzone](/api/dropzone/)**: A comprehensive file upload solution that implements drag-and-drop functionality. It provides sophisticated file upload handling with built-in file type validation and upload progress tracking to enhance the user experience.
 
-- **[@sqlrooms/ai](https://sqlrooms.github.io/api/ai/)**: An AI integration package that enables natural language querying and analysis capabilities. It provides tools for query generation, result interpretation, and interactive AI-powered analytics workflows.
+- **[@sqlrooms/layout](/api/layout/)**: A sophisticated layout system and panel management solution based on [react-mosaic](https://nomcopter.github.io/react-mosaic/) that enables flexible panel layouts with intuitive sidebar and main view management. It supports smooth panel resize functionality and ensures layout persistence across sessions.
 
-- **[@sqlrooms/cosmos](https://sqlrooms.github.io/api/cosmos/)**: A graph visualization package that integrates [Cosmos](https://github.com/cosmograph-org/cosmos) for creating interactive network visualizations. It provides high-performance WebGL-based graph rendering capabilities with support for large-scale networks.
+- **[@sqlrooms/monaco-editor](/api/monaco-editor/)**: A powerful code editing package that integrates [Monaco Editor](https://microsoft.github.io/monaco-editor/) (the editor that powers VS Code). It provides customizable text editing components with features like syntax highlighting, code completion, and theming. The package includes specialized editors for JSON with schema validation support.
 
-- **[@sqlrooms/dropzone](https://sqlrooms.github.io/api/dropzone/)**: A comprehensive file upload solution that implements drag-and-drop functionality. It provides sophisticated file upload handling with built-in file type validation and upload progress tracking to enhance the user experience.
+- **[@sqlrooms/mosaic](/api/mosaic/)**: A visualization package that integrates with [UW Interactive Data Lab's Mosaic library](https://idl.uw.edu/mosaic/). It provides declarative chart specifications and interactive visualization capabilities for data analysis.
 
-- **[@sqlrooms/mosaic](https://sqlrooms.github.io/api/mosaic/)**: A visualization package that integrates with [UW Interactive Data Lab's Mosaic library](https://idl.uw.edu/mosaic/). It provides declarative chart specifications and interactive visualization capabilities for data analysis.
+- **[@sqlrooms/recharts](/api/recharts/)**: A charting package that integrates [Recharts](https://recharts.org/) for creating responsive and customizable data visualizations. It provides React components for rendering various chart types including line charts, bar charts, pie charts, and more with built-in interactivity and animation support.
 
-- **[@sqlrooms/monaco-editor](https://sqlrooms.github.io/api/monaco-editor/)**: A powerful code editing package that integrates [Monaco Editor](https://microsoft.github.io/monaco-editor/) (the editor that powers VS Code). It provides customizable text editing components with features like syntax highlighting, code completion, and theming. The package includes specialized editors for JSON with schema validation support.
+- **[@sqlrooms/s3-browser](/api/s3-browser/)**: A feature-rich S3-compatible storage browser that provides an intuitive file browsing interface. It supports file upload and download operations, comprehensive directory management, and seamless S3 bucket integration.
+
+- **[@sqlrooms/schema-tree](/api/schema-tree/)**: Visualizes and explores database schemas as interactive trees.
+
+- **[@sqlrooms/sql-editor](/api/sql-editor/)**: A powerful SQL query editor that enhances the development experience with syntax highlighting and intelligent auto-completion. It maintains a query history for easy reference and provides integrated result visualization capabilities.
+
+- **[@sqlrooms/vega](/api/vega/)**: A data visualization package that integrates [Vega-Lite](https://vega.github.io/vega-lite/) for creating sophisticated interactive visualizations. It provides React components for rendering Vega specifications and handling visualization interactions.
 
 ### Utility Packages
 
-- **[@sqlrooms/utils](https://sqlrooms.github.io/api/utils/)**: A utility package providing shared helper functions for color manipulation, data formatting, random generation, and string operations used across the framework.
-- **[@sqlrooms/typescript-config](https://sqlrooms.github.io/api/typescript-config/)**: Shared TypeScript configuration
-- **[@sqlrooms/eslint-config](https://sqlrooms.github.io/api/eslint-config/)**: Shared ESLint configuration
-- **[@sqlrooms/typedoc-config](https://sqlrooms.github.io/api/typedoc-config/)**: Shared TypeDoc configuration
+- **[@sqlrooms/utils](/api/utils/)**: A utility package providing shared helper functions for color manipulation, data formatting, random generation, and string operations used across the framework.
 
 ## Extension Points
 
---FILE---
@@ -6,6 +6,26 @@ outline: deep
 
 All example applications are available in our [Examples Repository](https://github.com/sqlrooms/examples). Here's a list of examples:
 
+## [Get Started Example](https://github.com/sqlrooms/examples/tree/main/get-started)
+
+[Github repo](https://github.com/sqlrooms/examples/tree/main/get-started)
+| [Open in StackBlitz](https://stackblitz.com/github/sqlrooms/examples/tree/main/get-started?embed=1)
+
+<!-- <img src="/media/examples/get-started.webp" alt="SQLRooms get started example" width=450> -->
+
+A minimal Vite application demonstrating the basic usage of SQLRooms. Features include:
+
+- Sets up an app store and a single main panel using SQLRooms' project builder utilities
+- Loads a CSV file of California earthquakes as a data source
+- Runs a SQL query in the browser (DuckDB WASM) to show summary statistics
+- Simple UI with loading, error, and result states
+
+To create a new project from the get-started example run this:
+
+```bash
+npx degit sqlrooms/examples/get-started my-new-app/
+```
+
 ## [AI-Powered Analytics](https://sqlrooms-ai.netlify.app/)
 
 [Try live](https://sqlrooms-ai.netlify.app/)
@@ -37,7 +57,23 @@ An advanced example showing how to build an AI-powered analytics application wit
 A minimalistic [Next.js](https://nextjs.org/) app example featuring:
 
 - [Recharts module](/api/recharts) for data visualization
-- [Tailwind 4](https://tailwindcss.com/blog/tailwindcss-v4) for styling
+- [Tailwind 4](https://tailwindcss.com/blog/tailwindcss-v4) for styling (experimental)
+
+## [Deck.gl + Commenting & Annotation](https://sqlrooms-deckgl-discuss.netlify.app/)
+
+[Try live](https://sqlrooms-deckgl-discuss.netlify.app/)
+| [Github repo](https://github.com/sqlrooms/examples/tree/main/deckgl-discuss)
+| [Open in StackBlitz](https://stackblitz.com/github/sqlrooms/examples/tree/main/deckgl-discuss?embed=1&file=src/app.tsx)
+
+<a href="https://sqlrooms-deckgl-discuss.netlify.app/" target="_blank">
+  <img src="/media/examples/deckgl-discuss.webp" alt="SQLRooms Deck.gl with commenting and annotation example" width=450>
+</a>
+
+An example showcasing integration with [deck.gl](https://deck.gl/) for geospatial data visualization combined with the [@sqlrooms/discuss](/api/discuss) module for collaborative features. Features include:
+
+- High-performance WebGL-based geospatial visualizations
+- Real-time commenting and annotation system
+- Contextual discussions tied to specific data points
 
 ## [Cosmos – Graph Visualization](http://sqlrooms-cosmos.netlify.app/)
 
---FILE---
@@ -6,7 +6,22 @@ outline: deep
 
 SQLRooms is a powerful framework and a set of building blocks for creating DuckDB-backed analytics applications in React. This guide will help you integrate SQLRooms into your application. For a detailed overview of the framework's architecture, check out the [Overview](/overview) page.
 
-## Prerequisites
+## Try the Minimal Example
+
+To create a new project from the get-started example run this:
+
+```bash
+npx degit sqlrooms/examples/get-started myapp/
+cd myapp
+npm install
+npm run dev
+```
+
+This basic Vite application demonstrates loading a CSV data source and running SQL queries with `useSql()`.
+
+## Manual Setup
+
+### Prerequisites
 
 Your application should have the following dependencies:
 
@@ -16,7 +31,7 @@ Your application should have the following dependencies:
 - [Zod](https://zod.dev) for schema validation
 - [Node.js](https://nodejs.org/) >= 20
 
-## Installation
+### Installation
 
 Install the required SQLRooms packages:
 
@@ -36,15 +51,15 @@ yarn add @sqlrooms/project-builder @sqlrooms/project-config @sqlrooms/layout @sq
 
 :::
 
-## Configure Tailwind CSS
+### Configure Tailwind CSS
 
 SQLRooms provides a Tailwind preset that includes all the necessary styles. Update your `tailwind.config.js` or `tailwind.config.ts`:
 
 ```typescript
 import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
 import type {Config} from 'tailwindcss';
 
-const preset = sqlroomsTailwindPreset({prefix: ''});
+const preset = sqlroomsTailwindPreset();
 const config = {
   ...preset,
   content: [
@@ -71,7 +86,7 @@ Make sure to import the preset Tailwind styles in your main CSS file:
 @import '@sqlrooms/ui/tailwind-preset.css';
 ```
 
-## Setting Up the Project Store
+### Setting Up the Project Store
 
 1. First, define your panel types and project configuration:
 
@@ -194,7 +209,7 @@ export const {projectStore, useProjectStore} = createProjectStore<
 );
 ```
 
-## Using the Project Store
+### Using the Project Store
 
 Wrap your application with the project store provider:
 
---FILE---
@@ -4,8 +4,8 @@ layout: home
 
 hero:
   name: 'SQLRooms'
-  text: 'Build powerful analytics apps with DuckDB in browser'
-  tagline: React app framework for small to mid-sized data analytics powered by DuckDB-WASM
+  text: 'Build data-centric apps with DuckDB'
+  tagline: Modular React framework for data analytics powered by DuckDB – in browser or backend
   actions:
     - theme: brand
       text: What is SQLRooms?
@@ -22,16 +22,16 @@ hero:
     alt: SQLRooms AI
 
 features:
-  - title: DuckDB-WASM Integration
-    details: Leverage DuckDB's powerful SQL capabilities directly in the browser with WebAssembly, enabling fast data processing without a backend
+  - title: DuckDB Integration
+    details: Leverage DuckDB's powerful SQL capabilities, enabling fast data processing with or without a backend
+  - title: Modular Architecture
+    details: Pick and choose exactly the functionality you need for composable, extensible applications
+  - title: AI Integration
+    details: Build AI-powered analytics workflows with interactive agents that can write and execute SQL queries, and generate insights
   - title: Interactive SQL Editor
     details: Built-in SQL editor with syntax highlighting, query history, and real-time results visualization
-  - title: Modern UI Components
-    details: Comprehensive set of React components including data tables, layouts, and visualization tools for building beautiful analytics interfaces
-  - title: Project Builder
-    details: Intuitive tools for structuring and managing your analytics projects, with support for multiple data sources and queries
   - title: Flexible Layouts
     details: Customizable mosaic-style layouts for creating responsive and user-friendly analytics dashboards
-  - title: Developer-Friendly
-    details: Built with TypeScript, React, and modern tooling for a great developer experience
+  - title: Modern UI Components
+    details: Comprehensive set of React components including data tables, layouts, and visualization tools for building beautiful analytics interfaces
 ---
---FILE---
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:f75d52a67d489072dcc23ea6085516ad9951c2b3d681906746b88d92256d25d2
+size 79540
---FILE---
@@ -4,7 +4,7 @@ outline: deep
 
 # What is SQLRooms?
 
-SQLRooms provides a foundation and set of building blocks for creating data analytics applications that run entirely in the browser. It combines essential components like a SQL query engine (DuckDB), data visualization tools, state management, and UI components into a cohesive toolkit, making it significantly easier to create powerful analytics tools without a backend.
+SQLRooms provides a foundation and set of building blocks for creating data analytics applications that run entirely in the browser. It combines essential components like a SQL query engine (DuckDB), data visualization tools, state management, and UI components into a cohesive toolkit, making it significantly easier to create powerful analytics tools with or without a backend.
 
 <a href="/examples">
   <img src="/media/overview/collage.webp" alt="SQLRooms example apps" width=600>
---FILE---
@@ -0,0 +1,12 @@
+<svg width="221" height="27" viewBox="0 0 221 27" fill="none" xmlns="http://www.w3.org/2000/svg">
+<path d="M0.5 0.773438H16.9921V3.61415H3.36232V11.0154H15.4613V13.8562H3.36232V24.7616H0.5V0.773438Z" fill="white"/>
+<path d="M18.5938 12.8568C18.5938 5.74537 23.2442 0.199219 30.3775 0.199219C37.4786 0.199219 42.0648 5.77757 42.0648 12.8568C42.0648 20.0649 37.2213 25.3598 30.3775 25.3598C23.4951 25.3598 18.5938 20.0649 18.5938 12.8568ZM39.0031 12.8246C39.0031 7.27845 35.6262 3.06569 30.3711 3.06569C25.116 3.06569 21.7069 7.27201 21.7069 12.8246C21.7069 18.4996 25.3668 22.5191 30.3711 22.5191C35.3432 22.5191 39.0031 18.5318 39.0031 12.8246Z" fill="white"/>
+<path d="M45.5625 15.6984V0.773438H48.457V15.6984C48.457 20.1624 50.7147 22.4878 54.7927 22.4878C58.9672 22.4878 61.2892 20.1946 61.2892 15.7306V0.773438H64.1837V15.7306C64.1837 21.9467 60.6202 25.3607 54.7927 25.3607C49.0037 25.3607 45.5625 22.0111 45.5625 15.6984Z" fill="white"/>
+<path d="M68.7578 0.773438H78.6955C83.3138 0.773438 86.3691 3.67212 86.3691 7.65942C86.3691 10.3713 84.9347 12.5679 82.2654 13.6565C85.3207 15.4408 84.2722 19.5247 86.9802 24.7552H83.7319C81.8537 21.1866 82.2654 14.423 77.9365 14.423H71.633V24.7552H68.7707V0.773438H68.7578ZM78.6312 11.5823C81.4678 11.5823 83.436 9.92683 83.436 7.53059C83.436 5.17299 81.5578 3.6077 78.6312 3.6077H71.6266V11.5823H78.6312Z" fill="white"/>
+<path d="M89.457 17.8941L92.3258 17.3208C92.8982 20.7348 95.0659 22.4869 98.6615 22.4869C102.135 22.4869 104.553 20.8314 104.553 18.4674C104.553 16.3932 102.675 14.9567 98.089 13.6233C92.5187 12.0258 90.126 9.66825 90.126 6.35087C90.126 2.55681 93.2456 0.199219 98.2434 0.199219C103.113 0.199219 106.046 2.43443 107.03 6.70515L104.071 7.34286C103.434 4.46994 101.524 3.03993 98.1791 3.03993C95.0595 3.03993 93.1169 4.25093 93.1169 6.3251C93.1169 8.23823 94.7378 9.54586 99.2918 10.9501C105.28 12.7666 107.506 15.1242 107.506 18.4738C107.506 22.6543 104.097 25.3598 98.8094 25.3598C93.5222 25.3598 90.2546 22.7445 89.457 17.8941Z" fill="white"/>
+<path d="M110.02 12.8568C110.02 5.74537 114.67 0.199219 121.803 0.199219C128.904 0.199219 133.491 5.77757 133.491 12.8568C133.491 16.3674 132.346 19.4271 130.371 21.6237C131.329 22.577 132.249 23.5368 133.143 24.5224L131.104 26.5321C130.178 25.5466 129.194 24.5224 128.203 23.5046C126.389 24.6834 124.222 25.3533 121.803 25.3533C114.927 25.3598 110.02 20.0649 110.02 12.8568ZM126.036 21.4047C125.077 20.5093 124.157 19.6204 123.199 18.7894L125.206 16.7797C126.222 17.6751 127.245 18.5962 128.229 19.5238C129.599 17.8361 130.429 15.5365 130.429 12.8246C130.429 7.27845 127.052 3.06569 121.797 3.06569C116.542 3.06569 113.133 7.27201 113.133 12.8246C113.133 18.4996 116.793 22.5191 121.797 22.5191C123.366 22.5191 124.794 22.139 126.036 21.4047Z" fill="white"/>
+<path d="M137.129 15.6984V0.773438H140.023V15.6984C140.023 20.1624 142.281 22.4878 146.359 22.4878C150.534 22.4878 152.856 20.1946 152.856 15.7306V0.773438H155.75V15.7306C155.75 21.9467 152.187 25.3607 146.359 25.3607C140.564 25.3607 137.129 22.0111 137.129 15.6984Z" fill="white"/>
+<path d="M166.496 0.773438H169.872L179.173 24.7552H176.118L173.442 17.837H162.9L160.256 24.7552H157.137L166.496 0.773438ZM172.291 15.0285L168.213 4.25186L164.038 15.0285H172.291Z" fill="white"/>
+<path d="M181.73 0.773438H191.668C196.286 0.773438 199.342 3.67212 199.342 7.65942C199.342 10.3713 197.907 12.5679 195.238 13.6565C198.293 15.4408 197.245 19.5247 199.953 24.7552H196.705C194.826 21.1866 195.238 14.423 190.909 14.423H184.606V24.7552H181.743V0.773438H181.73ZM191.597 11.5823C194.434 11.5823 196.402 9.92683 196.402 7.53059C196.402 5.17299 194.524 3.6077 191.597 3.6077H184.593V11.5823H191.597Z" fill="white"/>
+<path d="M203.527 0.773438H220.212V3.61415H206.396V11.0154H219.164V13.8562H206.396V21.8887H220.502V24.7616H203.527V0.773438Z" fill="white"/>
+</svg>
---FILE---
@@ -4,6 +4,30 @@ This document provides detailed guidance for upgrading between different version
 
 When upgrading, please follow the version-specific instructions below that apply to your project. If you encounter any issues during the upgrade process, please refer to our [GitHub issues](https://github.com/sqlrooms/sqlrooms/issues) or contact support.
 
+## 0.16.0
+
+### @sqlrooms/duckdb
+
+The DuckDbConnector now supports query cancellation through a unified `QueryHandle` interface with full composability support. All query methods (`execute`, `query`, `queryJson`) now return a `QueryHandle` that provides immediate access to cancellation functionality and signal composability. [Read more…](https://github.com/sqlrooms/sqlrooms/blob/main/packages/duckdb/README_query_cancellation.md)
+
+#### Before
+
+```
+const result = await connector.query('SELECT * FROM some_table');
+```
+
+#### After
+
+```
+const result = await connector.query('SELECT * FROM some_table').result;
+```
+
+## 0.14.0
+
+### @sqlrooms/ui
+
+- `sqlroomsTailwindPreset` prefix parameter was removed
+
 ## 0.9.0
 
 ### @sqlrooms/project-builder
---FILE---
@@ -11,10 +11,10 @@
     "preview": "vite preview"
   },
   "dependencies": {
-    "@ai-sdk/anthropic": "^1.2.1",
-    "@ai-sdk/deepseek": "^0.2.1",
-    "@ai-sdk/google": "^1.2.3",
-    "@ai-sdk/openai": "^1.3.2",
+    "@ai-sdk/anthropic": "^1.2.12",
+    "@ai-sdk/deepseek": "^0.2.14",
+    "@ai-sdk/google": "^1.2.19",
+    "@ai-sdk/openai": "^1.3.22",
     "@paralleldrive/cuid2": "^2.2.2",
     "@sqlrooms/ai": "workspace:*",
     "@sqlrooms/dropzone": "workspace:*",
@@ -25,32 +25,29 @@
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
     "@sqlrooms/vega": "workspace:*",
-    "ai": "^4.1.24",
+    "ai": "^4.3.16",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
-    "react": "^19.0.0",
-    "react-dom": "^19.0.0",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
     "superjson": "^2.2.2",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "devDependencies": {
-    "@eslint/js": "^9.17.0",
-    "@types/react": "^18.3.18",
-    "@types/react-dom": "^18.3.5",
-    "@vitejs/plugin-react": "^4.3.4",
-    "autoprefixer": "^10.4.20",
-    "eslint": "^9.17.0",
-    "eslint-plugin-react-hooks": "^5.0.0",
-    "eslint-plugin-react-refresh": "^0.4.16",
-    "globals": "^15.14.0",
-    "postcss": "^8",
+    "@eslint/js": "^9.28.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
     "tailwindcss": "^3.4.17",
-    "typescript": "^5.8.2",
-    "typescript-eslint": "^8.18.2",
-    "vite": "^6.2.0"
-  },
-  "overrides": {
-    "apache-arrow": "18.1.0"
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
   }
 }
---FILE---
@@ -1,10 +1,10 @@
 import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
 import type {Config} from 'tailwindcss';
 
-const preset = sqlroomsTailwindPreset({prefix: ''});
+const preset = sqlroomsTailwindPreset();
 const config = {
   ...preset,
-  content: ['src/**/*.{ts,tsx}', './node_modules/@sqlrooms/*/dist/**/*.js'],
+  content: ['src/**/*.{ts,tsx}', '**/node_modules/@sqlrooms/*/dist/**/*.js'],
   theme: {
     ...preset.theme,
     extend: {
---FILE---
@@ -23,27 +23,27 @@
     "d3-scale-chromatic": "^3.1.0",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
-    "react": "^18.3.1",
-    "react-dom": "^18.3.1",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "devDependencies": {
-    "@eslint/js": "^9.17.0",
+    "@eslint/js": "^9.28.0",
     "@types/d3-scale": "^4.0.9",
     "@types/d3-scale-chromatic": "^3.1.0",
-    "@types/react": "^18.3.18",
-    "@types/react-dom": "^18.3.5",
-    "@vitejs/plugin-react": "^4.3.4",
-    "autoprefixer": "^10.4.20",
-    "eslint": "^9.17.0",
-    "eslint-plugin-react-hooks": "^5.0.0",
-    "eslint-plugin-react-refresh": "^0.4.16",
-    "globals": "^15.14.0",
-    "postcss": "^8",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
     "tailwindcss": "^3.4.17",
-    "typescript": "^5.8.2",
-    "typescript-eslint": "^8.18.2",
-    "vite": "^6.2.0"
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
   }
 }
---FILE---
@@ -1,10 +1,10 @@
 import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
 import type {Config} from 'tailwindcss';
 
-const preset = sqlroomsTailwindPreset({prefix: ''});
+const preset = sqlroomsTailwindPreset();
 const config = {
   ...preset,
-  content: ['src/**/*.{ts,tsx}', './node_modules/@sqlrooms/*/dist/**/*.js'],
+  content: ['src/**/*.{ts,tsx}', '**/node_modules/@sqlrooms/*/dist/**/*.js'],
   theme: {
     ...preset.theme,
     extend: {
---FILE---
@@ -23,27 +23,27 @@
     "d3-scale-chromatic": "^3.1.0",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
-    "react": "^18.3.1",
-    "react-dom": "^18.3.1",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "devDependencies": {
-    "@eslint/js": "^9.17.0",
+    "@eslint/js": "^9.28.0",
     "@types/d3-scale": "^4.0.9",
     "@types/d3-scale-chromatic": "^3.1.0",
-    "@types/react": "^18.3.18",
-    "@types/react-dom": "^18.3.5",
-    "@vitejs/plugin-react": "^4.3.4",
-    "autoprefixer": "^10.4.20",
-    "eslint": "^9.17.0",
-    "eslint-plugin-react-hooks": "^5.0.0",
-    "eslint-plugin-react-refresh": "^0.4.16",
-    "globals": "^15.14.0",
-    "postcss": "^8",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
     "tailwindcss": "^3.4.17",
-    "typescript": "^5.8.2",
-    "typescript-eslint": "^8.18.2",
-    "vite": "^6.2.0"
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
   }
 }
---FILE---
@@ -1,10 +1,10 @@
 import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
 import type {Config} from 'tailwindcss';
 
-const preset = sqlroomsTailwindPreset({prefix: ''});
+const preset = sqlroomsTailwindPreset();
 const config = {
   ...preset,
-  content: ['src/**/*.{ts,tsx}', './node_modules/@sqlrooms/*/dist/**/*.js'],
+  content: ['src/**/*.{ts,tsx}', '**/node_modules/@sqlrooms/*/dist/**/*.js'],
   theme: {
     ...preset.theme,
     extend: {
---FILE---
@@ -0,0 +1,28 @@
+import js from '@eslint/js';
+import globals from 'globals';
+import reactHooks from 'eslint-plugin-react-hooks';
+import reactRefresh from 'eslint-plugin-react-refresh';
+import tseslint from 'typescript-eslint';
+
+export default tseslint.config(
+  { ignores: ['dist'] },
+  {
+    extends: [js.configs.recommended, ...tseslint.configs.recommended],
+    files: ['**/*.{ts,tsx}'],
+    languageOptions: {
+      ecmaVersion: 2020,
+      globals: globals.browser,
+    },
+    plugins: {
+      'react-hooks': reactHooks,
+      'react-refresh': reactRefresh,
+    },
+    rules: {
+      ...reactHooks.configs.recommended.rules,
+      'react-refresh/only-export-components': [
+        'warn',
+        { allowConstantExport: true },
+      ],
+    },
+  },
+);
---FILE---
@@ -0,0 +1,12 @@
+<!doctype html>
+<html lang="en">
+  <head>
+    <meta charset="UTF-8" />
+    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
+    <title>SQLRooms Discussion Demo</title>
+  </head>
+  <body>
+    <div id="root"></div>
+    <script type="module" src="/src/main.tsx"></script>
+  </body>
+</html>
---FILE---
@@ -0,0 +1,45 @@
+{
+  "name": "sqlrooms-deckgl-discuss",
+  "private": true,
+  "version": "0.0.0",
+  "type": "module",
+  "scripts": {
+    "dev": "vite",
+    "build": "tsc -b && vite build",
+    "lint": "eslint .",
+    "preview": "vite preview"
+  },
+  "dependencies": {
+    "@deck.gl/mapbox": "^9.1.12",
+    "@sqlrooms/discuss": "workspace:*",
+    "@sqlrooms/duckdb": "workspace:*",
+    "@sqlrooms/project-builder": "workspace:*",
+    "@sqlrooms/project-config": "workspace:*",
+    "@sqlrooms/ui": "workspace:*",
+    "deck.gl": "^9.1.12",
+    "immer": "^10.1.1",
+    "lucide-react": "^0.474.0",
+    "maplibre-gl": "^5.6.0",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
+    "react-map-gl": "^8.0.4",
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
+  },
+  "devDependencies": {
+    "@eslint/js": "^9.28.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
+    "tailwindcss": "^3.4.17",
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
+  }
+}
---FILE---
@@ -0,0 +1,6 @@
+export default {
+  plugins: {
+    tailwindcss: {},
+    autoprefixer: {},
+  },
+};
---FILE---
@@ -0,0 +1,17 @@
+import {
+  ProjectBuilder,
+  ProjectBuilderSidebarButtons,
+} from '@sqlrooms/project-builder';
+import {ThemeSwitch} from '@sqlrooms/ui';
+
+export const App = () => (
+  <div className="flex h-screen w-full">
+    <div className="bg-muted/50 flex w-[46px] flex-col items-center gap-5 pb-4 pt-5">
+      <ProjectBuilderSidebarButtons />
+      <ThemeSwitch />
+    </div>
+    <div className="flex flex-grow flex-col">
+      <ProjectBuilder />
+    </div>
+  </div>
+);
---FILE---
@@ -0,0 +1,75 @@
+import {CommentItem, DiscussionList} from '@sqlrooms/discuss';
+import {useSql} from '@sqlrooms/duckdb';
+import {ProjectBuilderPanel} from '@sqlrooms/project-builder';
+import {formatTimeRelative} from '@sqlrooms/utils';
+import {PlaneIcon} from 'lucide-react';
+import {useMemo} from 'react';
+import {ProjectPanelTypes, useProjectStore} from '../store';
+
+/**
+ * The DiscussionPanel component displays a list of discussions
+ * with highlighting functionality.
+ */
+const DiscussionPanel = () => {
+  const discussions = useProjectStore(
+    (state) => state.config.discuss.discussions,
+  );
+
+  const table = useProjectStore((s) => s.db.findTableByName('airports'));
+  const {data} = useSql<{name: string; abbrev: string}>({
+    query: `SELECT name, abbrev FROM airports`,
+    enabled: Boolean(table),
+  });
+  const airportNamesByCode = useMemo(
+    () =>
+      new Map<string, string>(
+        data?.toArray().map((row) => [row.abbrev, row.name]),
+      ),
+    [data],
+  );
+
+  return (
+    <ProjectBuilderPanel type={ProjectPanelTypes.enum['discuss']}>
+      {discussions.length === 0 ? (
+        <div className="py-10 text-center text-gray-400">
+          <p>No comments yet. Click on an airport to add one.</p>
+        </div>
+      ) : null}
+      <div className="h-full py-2">
+        <DiscussionList
+          className="flex flex-col gap-4"
+          // renderDiscussion={(props) => (
+          //   <DiscussionItem
+          //     {...props}
+          //   />
+          // )}
+          renderComment={(props) => {
+            const {comment, discussion} = props;
+            const {anchorId} = discussion;
+            const isRootComment = comment.id === discussion.rootComment.id;
+            return (
+              <CommentItem {...props}>
+                <div className="flex flex-col gap-1">
+                  {anchorId && isRootComment ? (
+                    <div className="text-md flex items-center gap-2 font-medium">
+                      <PlaneIcon size="20px" />
+                      {airportNamesByCode?.get(anchorId)} ({anchorId})
+                    </div>
+                  ) : null}
+                  <div className="text-muted-foreground text-xs">
+                    {comment.userId} - {formatTimeRelative(comment.timestamp)}
+                  </div>
+                  <div className="whitespace-pre-wrap text-sm">
+                    {comment.text}
+                  </div>
+                </div>
+              </CommentItem>
+            );
+          }}
+        />
+      </div>
+    </ProjectBuilderPanel>
+  );
+};
+
+export default DiscussionPanel;
---FILE---
@@ -0,0 +1,50 @@
+import {useSql} from '@sqlrooms/duckdb';
+import {SpinnerPane} from '@sqlrooms/ui';
+import {useMemo} from 'react';
+import {useProjectStore} from '../store';
+import {AirportFeature, MapView} from './MapView';
+
+export const MainView: React.FC = () => {
+  const table = useProjectStore((s) => s.db.findTableByName('airports'));
+  const {data, isLoading, error} = useSql<{
+    name: string;
+    abbrev: string;
+    scalerank: number;
+    geometry: string;
+  }>({
+    query: `
+      SELECT 
+        name,
+        abbrev,
+        scalerank,
+        ST_AsGeoJSON(geom) AS geometry
+      FROM airports`,
+    enabled: Boolean(table),
+  });
+
+  const features = useMemo(
+    () =>
+      data?.toArray().map(
+        ({geometry, ...properties}) =>
+          ({
+            type: 'Feature',
+            geometry: JSON.parse(geometry),
+            properties,
+          }) satisfies AirportFeature,
+      ),
+    [data],
+  );
+
+  if (!table) return null;
+  return (
+    <div className="flex h-full w-full items-center justify-center">
+      {isLoading ? (
+        <SpinnerPane className="h-full w-full" />
+      ) : error ? (
+        <div>Error: {error.message}</div>
+      ) : features ? (
+        <MapView features={features} />
+      ) : null}
+    </div>
+  );
+};
---FILE---
@@ -0,0 +1,249 @@
+import {
+  MapboxOverlay as DeckOverlay,
+  MapboxOverlayProps,
+} from '@deck.gl/mapbox';
+import {GeoJsonLayer} from 'deck.gl';
+import {MessageCircle, PlusCircle} from 'lucide-react';
+import 'maplibre-gl/dist/maplibre-gl.css';
+import {FC, useMemo, useState} from 'react';
+import {Map, NavigationControl, Popup, useControl} from 'react-map-gl/maplibre';
+import {useProjectStore} from '../store';
+import {cn} from '@sqlrooms/ui';
+
+const INITIAL_VIEW_STATE = {
+  latitude: 51.47,
+  longitude: 0.45,
+  zoom: 4,
+  bearing: 0,
+  pitch: 0,
+};
+
+const MAP_STYLE =
+  'https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json';
+function DeckGLOverlay(props: MapboxOverlayProps) {
+  const overlay = useControl(() => new DeckOverlay(props));
+  overlay.setProps(props);
+  return null;
+}
+
+export type AirportFeature = GeoJSON.Feature<
+  GeoJSON.Point,
+  {name: string; abbrev: string; scalerank: number}
+>;
+
+type PopupInfo = {
+  featureId: string;
+  longitude: number;
+  latitude: number;
+  name: string;
+  discussionCount: number;
+  rootDiscussionText: string;
+};
+
+export const MapView: FC<{features: AirportFeature[]}> = ({features}) => {
+  const [selected, setSelected] = useState<AirportFeature>();
+  const [commentText, setCommentText] = useState('');
+
+  // Get state from store
+  const discussions = useProjectStore(
+    (state) => state.config.discuss.discussions,
+  );
+  const addDiscussion = useProjectStore((state) => state.discuss.addDiscussion);
+  const setReplyToItem = useProjectStore(
+    (state) => state.discuss.setReplyToItem,
+  );
+  const setHighlightedDiscussionId = useProjectStore(
+    (state) => state.discuss.setHighlightedDiscussionId,
+  );
+  const highlightedDiscussion = useProjectStore((state) =>
+    state.config.discuss.discussions.find(
+      (d) => d.id === state.discuss.highlightedDiscussionId,
+    ),
+  );
+
+  // Create a map of airport abbrev -> discussions
+  const discussionsByAirport = useMemo(() => {
+    // Group discussions by anchorId (which is the airport abbreviation)
+    return discussions.reduce(
+      (acc, discussion) => {
+        if (discussion.anchorId) {
+          if (!acc[discussion.anchorId]) {
+            acc[discussion.anchorId] = [];
+          }
+          acc[discussion.anchorId].push(discussion);
+        }
+        return acc;
+      },
+      {} as Record<string, typeof discussions>,
+    );
+  }, [discussions]);
+
+  // Create popup info for airports with discussions
+  const airportsWithDiscussions = useMemo(() => {
+    return features
+      .filter((feature) => discussionsByAirport[feature.properties.abbrev])
+      .map((feature) => {
+        const [longitude, latitude] = feature.geometry.coordinates;
+        const airportDiscussions =
+          discussionsByAirport[feature.properties.abbrev] || [];
+        const firstDiscussion = airportDiscussions[0];
+        return {
+          featureId: feature.properties.abbrev,
+          longitude,
+          latitude,
+          name: feature.properties.name,
+          discussionCount: airportDiscussions.length,
+          rootDiscussionText: firstDiscussion
+            ? firstDiscussion.rootComment.text
+            : '',
+        } satisfies PopupInfo;
+      });
+  }, [features, discussionsByAirport]);
+
+  // Handle clicking on an airport
+  const handleAirportClick = (feature: AirportFeature) => {
+    setSelected(feature);
+  };
+
+  // Start a new discussion for the selected airport
+  const handleAddDiscussion = () => {
+    if (!selected) return;
+
+    // Use the airport abbrev as the anchorId
+    const anchorId = selected.properties.abbrev;
+
+    // Get the comment text and reset input
+    const text = commentText;
+    setCommentText('');
+
+    // Close the feature popup to avoid UI clutter
+    setSelected(undefined);
+
+    // Add a new discussion with the anchorId
+    addDiscussion(text, anchorId);
+
+    // Set UI to reply to the new discussion
+    setTimeout(() => {
+      const discussionWithAnchor = discussions.find(
+        (d) => d.anchorId === anchorId,
+      );
+      if (discussionWithAnchor) {
+        setReplyToItem({
+          discussionId: discussionWithAnchor.id,
+        });
+      }
+    }, 10);
+  };
+
+  // Open the discussion panel for an existing annotation
+  const handleViewDiscussions = (airportId: string) => {
+    // Find first discussion with this anchorId
+    const discussionWithAnchor = discussions.find(
+      (d) => d.anchorId === airportId,
+    );
+    if (discussionWithAnchor) {
+      // Set the highlighted discussion ID
+      setHighlightedDiscussionId(discussionWithAnchor.id);
+    }
+  };
+
+  const layers = [
+    new GeoJsonLayer({
+      id: 'airports',
+      data: features,
+      filled: true,
+      pointRadiusMinPixels: 2,
+      pointRadiusScale: 4000,
+      getPointRadius: (f) => 11 - f.properties.scalerank,
+      getFillColor: [200, 0, 80, 180],
+      pickable: true,
+      autoHighlight: true,
+      onClick: (info) => handleAirportClick(info.object),
+    }),
+  ];
+
+  return (
+    <Map initialViewState={INITIAL_VIEW_STATE} mapStyle={MAP_STYLE}>
+      {/* Selected airport popup */}
+      {selected && (
+        <Popup
+          key={`selected-${selected.properties.abbrev}`}
+          anchor="bottom"
+          style={{zIndex: 10, color: '#000'}}
+          longitude={selected.geometry.coordinates[0]}
+          latitude={selected.geometry.coordinates[1]}
+          onClose={() => setSelected(undefined)}
+          closeOnClick={false}
+        >
+          <div className="px-1 py-2">
+            <div className="font-semibold">{selected.properties.name}</div>
+            <div className="mb-2 text-sm text-gray-600">
+              {selected.properties.abbrev}
+            </div>
+            <div className="flex flex-col gap-2">
+              <textarea
+                value={commentText}
+                onChange={(e) => setCommentText(e.target.value)}
+                placeholder="Add a comment..."
+                className="w-full min-w-[200px] rounded border border-gray-300 p-2 text-sm"
+                rows={2}
+              />
+              <button
+                onClick={handleAddDiscussion}
+                disabled={!commentText.trim()}
+                className="mt-1 flex items-center justify-center gap-1 rounded-md bg-blue-500 px-2 py-1 text-sm text-white hover:bg-blue-600 disabled:bg-blue-300"
+              >
+                <PlusCircle size={14} />
+                Add Comment
+              </button>
+            </div>
+          </div>
+        </Popup>
+      )}
+
+      {/* Annotation discussion popups */}
+      {airportsWithDiscussions.map((airport) => (
+        <Popup
+          key={`discussion-${airport.featureId}`}
+          anchor="bottom"
+          longitude={airport.longitude}
+          latitude={airport.latitude}
+          closeOnClick={false}
+          closeButton={false}
+          className={cn(
+            'z-10 text-black',
+            '[&_.maplibregl-popup-close-button]:p-2 [&_.maplibregl-popup-content]:p-0',
+            'cursor-pointer',
+          )}
+        >
+          <div
+            className={cn(
+              'duration-50 rounded bg-white p-2 transition-all hover:bg-blue-200',
+              highlightedDiscussion?.anchorId === airport.featureId &&
+                'border-2 border-blue-500',
+            )}
+            onClick={(e) => {
+              e.stopPropagation();
+              handleViewDiscussions(airport.featureId);
+            }}
+          >
+            <div className="text-sm font-medium">{airport.name}</div>
+            {airport.rootDiscussionText && (
+              <div className="mt-1 max-w-[200px] truncate text-sm text-gray-600">
+                {airport.rootDiscussionText}
+              </div>
+            )}
+            <div className="mt-2 flex items-center gap-1 rounded-md px-2 py-1 text-sm text-blue-600 hover:bg-blue-50">
+              <MessageCircle size={14} />
+              {airport.discussionCount}{' '}
+              {airport.discussionCount === 1 ? 'Comment' : 'Comments'}
+            </div>
+          </div>
+        </Popup>
+      ))}
+
+      <DeckGLOverlay layers={layers} />
+      <NavigationControl position="top-left" />
+    </Map>
+  );
+};
---FILE---
@@ -0,0 +1 @@
+@import '@sqlrooms/ui/tailwind-preset.css';
---FILE---
@@ -0,0 +1,17 @@
+import {ProjectBuilderProvider} from '@sqlrooms/project-builder';
+import {ThemeProvider} from '@sqlrooms/ui';
+import {StrictMode} from 'react';
+import {createRoot} from 'react-dom/client';
+import {App} from './app';
+import './index.css';
+import {projectStore} from './store';
+
+createRoot(document.getElementById('root')!).render(
+  <StrictMode>
+    <ThemeProvider defaultTheme="light" storageKey="sqlrooms-ui-theme">
+      <ProjectBuilderProvider projectStore={projectStore}>
+        <App />
+      </ProjectBuilderProvider>
+    </ThemeProvider>
+  </StrictMode>,
+);
---FILE---
@@ -0,0 +1,98 @@
+import {
+  createDefaultDiscussConfig,
+  createDiscussSlice,
+  DiscussSliceConfig,
+  DiscussSliceState,
+} from '@sqlrooms/discuss';
+import {WasmDuckDbConnector} from '@sqlrooms/duckdb';
+import {
+  BaseProjectConfig,
+  createProjectBuilderSlice,
+  createProjectBuilderStore,
+  ProjectBuilderState,
+  StateCreator,
+} from '@sqlrooms/project-builder';
+import {LayoutTypes, MAIN_VIEW} from '@sqlrooms/project-config';
+import {MessageCircleIcon} from 'lucide-react';
+import {z} from 'zod';
+import {persist} from 'zustand/middleware';
+import DiscussionPanel from './components/DiscussionPanel';
+import {MainView} from './components/MainView';
+
+export const ProjectPanelTypes = z.enum([
+  'data-sources',
+  'discuss',
+  MAIN_VIEW,
+] as const);
+export type ProjectPanelTypes = z.infer<typeof ProjectPanelTypes>;
+
+export const AppConfig = BaseProjectConfig.merge(DiscussSliceConfig);
+export type AppConfig = z.infer<typeof AppConfig>;
+
+export type AppState = ProjectBuilderState<AppConfig> & DiscussSliceState;
+
+export const {projectStore, useProjectStore} = createProjectBuilderStore<
+  AppConfig,
+  AppState
+>(
+  persist(
+    (set, get, store) => ({
+      ...createDiscussSlice({userId: 'user1'})(set, get, store),
+
+      ...createProjectBuilderSlice<AppConfig>({
+        connector: new WasmDuckDbConnector({
+          initializationQuery: 'LOAD spatial',
+        }),
+        config: {
+          ...createDefaultDiscussConfig(),
+          layout: {
+            type: LayoutTypes.enum.mosaic,
+            nodes: {
+              direction: 'row',
+              first: ProjectPanelTypes.enum['discuss'],
+              second: ProjectPanelTypes.enum['main'],
+              splitPercentage: 30,
+            },
+          },
+          dataSources: [
+            {
+              type: 'url',
+              // source: Natural Earth http://www.naturalearthdata.com/ via geojson.xyz
+              url: 'https://d2ad6b4ur7yvpq.cloudfront.net/naturalearth-3.3.0/ne_10m_airports.geojson',
+              tableName: 'airports',
+              loadOptions: {
+                method: 'st_read',
+              },
+            },
+          ],
+        },
+        project: {
+          panels: {
+            [ProjectPanelTypes.enum['discuss']]: {
+              title: 'Discuss',
+              icon: MessageCircleIcon,
+              component: DiscussionPanel,
+              placement: 'sidebar',
+            },
+            main: {
+              title: 'Main view',
+              icon: () => null,
+              component: MainView,
+              placement: 'main',
+            },
+          },
+        },
+      })(set, get, store),
+    }),
+
+    // Persist settings
+    {
+      // Local storage key
+      name: 'discuss-example-app-state-storage',
+      // Subset of the state to persist
+      partialize: (state) => ({
+        config: AppConfig.parse(state.config),
+      }),
+    },
+  ) as StateCreator<AppState>,
+);
---FILE---
@@ -0,0 +1 @@
+/// <reference types="vite/client" />
---FILE---
@@ -0,0 +1,16 @@
+import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
+import type {Config} from 'tailwindcss';
+
+const preset = sqlroomsTailwindPreset({prefix: ''});
+const config = {
+  ...preset,
+  content: ['src/**/*.{ts,tsx}', './node_modules/@sqlrooms/*/dist/**/*.js'],
+  theme: {
+    ...preset.theme,
+    extend: {
+      ...preset.theme?.extend,
+    },
+  },
+} satisfies Config;
+
+export default config;
---FILE---
@@ -0,0 +1,22 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
+    "target": "ES2020",
+    "useDefineForClassFields": true,
+    "lib": ["ES2020", "DOM", "DOM.Iterable"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+    "jsx": "react-jsx",
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["src"]
+}
---FILE---
@@ -0,0 +1,7 @@
+{
+  "files": [],
+  "references": [
+    { "path": "./tsconfig.app.json" },
+    { "path": "./tsconfig.node.json" }
+  ]
+}
---FILE---
@@ -0,0 +1,20 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
+    "target": "ES2022",
+    "lib": ["ES2023"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["vite.config.ts"]
+}
---FILE---
@@ -0,0 +1,6 @@
+import {defineConfig} from 'vite';
+import react from '@vitejs/plugin-react';
+
+export default defineConfig({
+  plugins: [react()],
+});
---FILE---
@@ -0,0 +1,16 @@
+# SQLRooms minimal example
+
+A tiny Vite application demonstrating the basic usage of SQLRooms.
+
+This example contains:
+
+- **A project store** that sets up a single main panel ("MainView") using SQLRooms' project builder utilities. The store also defines a data source: a CSV file of California earthquakes loaded from a public URL.
+- **A MainView panel** that uses a SQL query (executed in the browser using DuckDB WASM) to calculate and display summary statistics about the earthquake data.
+- The UI is built with simple components and shows loading and error states for the data and query.
+
+## Running locally
+
+```
+npm install
+npm run dev
+```
---FILE---
@@ -0,0 +1,28 @@
+import js from '@eslint/js'
+import globals from 'globals'
+import reactHooks from 'eslint-plugin-react-hooks'
+import reactRefresh from 'eslint-plugin-react-refresh'
+import tseslint from 'typescript-eslint'
+
+export default tseslint.config(
+  { ignores: ['dist'] },
+  {
+    extends: [js.configs.recommended, ...tseslint.configs.recommended],
+    files: ['**/*.{ts,tsx}'],
+    languageOptions: {
+      ecmaVersion: 2020,
+      globals: globals.browser,
+    },
+    plugins: {
+      'react-hooks': reactHooks,
+      'react-refresh': reactRefresh,
+    },
+    rules: {
+      ...reactHooks.configs.recommended.rules,
+      'react-refresh/only-export-components': [
+        'warn',
+        { allowConstantExport: true },
+      ],
+    },
+  },
+)
---FILE---
@@ -0,0 +1,12 @@
+<!doctype html>
+<html lang="en">
+  <head>
+    <meta charset="UTF-8" />
+    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
+    <title>SQLRooms Getting Started Example</title>
+  </head>
+  <body>
+    <div id="root"></div>
+    <script type="module" src="/src/main.tsx"></script>
+  </body>
+</html>
---FILE---
@@ -0,0 +1,36 @@
+{
+  "name": "sqlrooms-get-started",
+  "private": true,
+  "version": "0.0.0",
+  "type": "module",
+  "scripts": {
+    "dev": "vite",
+    "build": "tsc -b && vite build",
+    "lint": "eslint .",
+    "preview": "vite preview"
+  },
+  "dependencies": {
+    "@sqlrooms/duckdb": "workspace:*",
+    "@sqlrooms/project-builder": "workspace:*",
+    "@sqlrooms/ui": "workspace:*",
+    "lucide-react": "^0.474.0",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0"
+  },
+  "devDependencies": {
+    "@eslint/js": "^9.28.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
+    "tailwindcss": "^3.4.17",
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
+  }
+}
---FILE---
@@ -0,0 +1,6 @@
+export default {
+  plugins: {
+    tailwindcss: {},
+    autoprefixer: {},
+  },
+};
---FILE---
@@ -0,0 +1,16 @@
+import {
+  ProjectBuilder,
+  ProjectBuilderProvider,
+} from '@sqlrooms/project-builder';
+import {ThemeProvider} from '@sqlrooms/ui';
+import {projectStore} from './store';
+
+export const App = () => (
+  <ThemeProvider defaultTheme="light" storageKey="sqlrooms-ui-theme">
+    <ProjectBuilderProvider projectStore={projectStore}>
+      <div className="h-screen w-full">
+        <ProjectBuilder />
+      </div>
+    </ProjectBuilderProvider>
+  </ThemeProvider>
+);
---FILE---
@@ -0,0 +1,78 @@
+import {useSql} from '@sqlrooms/duckdb';
+import {
+  Card,
+  CardContent,
+  CardHeader,
+  CardTitle,
+  SpinnerPane,
+} from '@sqlrooms/ui';
+import {useProjectStore} from '../store.js';
+
+export function MainView() {
+  const tableReady = useProjectStore((s) =>
+    s.db.findTableByName('earthquakes'),
+  );
+  const {data, isLoading, error} = useSql<{
+    count: number;
+    maxMag: number;
+    avgDepth: number;
+    fromDate: string;
+    toDate: string;
+    maxMagDate: string;
+  }>({
+    query: `
+      WITH max_magnitude AS (
+        SELECT max(Magnitude) as max_mag
+        FROM earthquakes
+      )
+      SELECT 
+        COUNT(*)::int AS count,
+        max(Magnitude) AS maxMag,
+        (SELECT DateTime FROM earthquakes WHERE Magnitude = (SELECT max(Magnitude) FROM earthquakes) LIMIT 1) AS maxMagDate,
+        avg(Depth) AS avgDepth,
+        min(DateTime) AS fromDate,
+        max(DateTime) AS toDate
+      FROM earthquakes`,
+    enabled: Boolean(tableReady),
+  });
+
+  if (isLoading) {
+    return <SpinnerPane />;
+  }
+  if (error) {
+    return (
+      <div className="whitespace-pre-wrap p-4 font-mono text-xs text-red-500">
+        Error: {error.message}
+      </div>
+    );
+  }
+
+  const row = data?.toArray()[0];
+  return (
+    <div className="flex h-full w-full items-center justify-center p-4">
+      <Card className="w-64">
+        <CardHeader>
+          <CardTitle>California Earthquakes Stats</CardTitle>
+        </CardHeader>
+        {row ? (
+          <CardContent className="space-y-1 text-xs">
+            <div>Total records: {row.count}</div>
+            <div>
+              Date range: {new Date(row.fromDate).toLocaleDateString()}-{' '}
+              {new Date(row.toDate).toLocaleDateString()}
+            </div>
+            <div>
+              Max magnitude:{' '}
+              {`${row.maxMag.toFixed(2)} on ${new Date(row.maxMagDate).toLocaleDateString()}`}
+            </div>
+            <div>Avg depth: {row.avgDepth.toFixed(2)}</div>
+          </CardContent>
+        ) : (
+          <CardContent>
+            <div>No data loaded</div>
+          </CardContent>
+        )}
+      </Card>
+    </div>
+  );
+}
---FILE---
@@ -0,0 +1 @@
+@import '@sqlrooms/ui/tailwind-preset.css';
---FILE---
@@ -0,0 +1,10 @@
+import {StrictMode} from 'react';
+import {createRoot} from 'react-dom/client';
+import {App} from './app';
+import './index.css';
+
+createRoot(document.getElementById('root')!).render(
+  <StrictMode>
+    <App />
+  </StrictMode>,
+);
---FILE---
@@ -0,0 +1,57 @@
+import {
+  BaseProjectConfig,
+  createProjectBuilderSlice,
+  createProjectBuilderStore,
+  ProjectBuilderState,
+} from '@sqlrooms/project-builder';
+import {MapIcon} from 'lucide-react';
+import {z} from 'zod';
+import {MainView} from './components/MainView';
+
+/**
+ * Project config schema is the part of the app state meant for saving.
+ */
+export const AppConfig = BaseProjectConfig.extend({
+  // Add your project config here
+});
+export type AppConfig = z.infer<typeof AppConfig>;
+
+/**
+ * The whole app state.
+ */
+export type AppState = ProjectBuilderState<AppConfig> & {
+  // Add your app state here
+};
+
+/**
+ * Create the project store. You can combine your custom state and logic
+ * with the slices from the SQLRooms modules.
+ */
+export const {projectStore, useProjectStore} = createProjectBuilderStore<
+  AppConfig,
+  AppState
+>((set, get, store) => ({
+  ...createProjectBuilderSlice<AppConfig>({
+    config: {
+      title: 'Minimal SQLRooms App',
+      dataSources: [
+        {
+          tableName: 'earthquakes',
+          type: 'url',
+          url: 'https://raw.githubusercontent.com/keplergl/kepler.gl-data/refs/heads/master/earthquakes/data.csv',
+        },
+      ],
+    },
+    project: {
+      panels: {
+        // For the minimal example we only define the main panel, no side panels
+        main: {
+          title: 'Main view',
+          icon: MapIcon,
+          component: MainView,
+          placement: 'main',
+        },
+      },
+    },
+  })(set, get, store),
+}));
---FILE---
@@ -0,0 +1 @@
+/// <reference types="vite/client" />
---FILE---
@@ -0,0 +1,13 @@
+import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
+import type {Config} from 'tailwindcss';
+
+const config = {
+  presets: [sqlroomsTailwindPreset({})],
+  content: [
+    'src/**/*.{ts,tsx}',
+    './node_modules/@sqlrooms/*/dist/**/*.js',
+    '../../node_modules/@sqlrooms/*/dist/**/*.js',
+  ],
+} satisfies Config;
+
+export default config;
---FILE---
@@ -0,0 +1,22 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
+    "target": "ES2020",
+    "useDefineForClassFields": true,
+    "lib": ["ES2020", "DOM", "DOM.Iterable"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+    "jsx": "react-jsx",
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["src"]
+}
---FILE---
@@ -0,0 +1,7 @@
+{
+  "files": [],
+  "references": [
+    { "path": "./tsconfig.app.json" },
+    { "path": "./tsconfig.node.json" }
+  ]
+}
---FILE---
@@ -0,0 +1,20 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
+    "target": "ES2022",
+    "lib": ["ES2023"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["vite.config.ts"]
+}
---FILE---
@@ -0,0 +1,6 @@
+import {defineConfig} from 'vite';
+import react from '@vitejs/plugin-react';
+
+export default defineConfig({
+  plugins: [react()],
+});
---FILE---
@@ -14,38 +14,38 @@
     "@sqlrooms/data-table": "workspace:*",
     "@sqlrooms/dropzone": "workspace:*",
     "@sqlrooms/duckdb": "workspace:*",
+    "@sqlrooms/mosaic": "workspace:*",
     "@sqlrooms/project-builder": "workspace:*",
     "@sqlrooms/project-config": "workspace:*",
     "@sqlrooms/sql-editor": "workspace:*",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "@sqlrooms/mosaic": "workspace:*",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
-    "react-dropzone": "^14.3.5",
-    "react-icons": "^5.4.0",
+    "react-dropzone": "^14.3.8",
+    "react-icons": "^5.5.0",
     "react-mosaic-component": "5.3.0",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "devDependencies": {
-    "@eslint/js": "^9.17.0",
-    "@types/react": "^18.3.18",
-    "@types/react-dom": "^18.3.5",
-    "@vitejs/plugin-react": "^4.3.4",
-    "autoprefixer": "^10.4.20",
-    "eslint": "^9.17.0",
-    "eslint-plugin-react-hooks": "^5.0.0",
-    "eslint-plugin-react-refresh": "^0.4.16",
-    "globals": "^15.14.0",
-    "postcss": "^8",
+    "@eslint/js": "^9.28.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "autoprefixer": "^10.4.21",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^15.15.0",
+    "postcss": "^8.5.4",
     "tailwindcss": "^3.4.17",
-    "typescript": "^5.8.2",
-    "typescript-eslint": "^8.18.2",
-    "vite": "^6.2.0"
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
   }
 }
---FILE---
@@ -1,10 +1,10 @@
 import {sqlroomsTailwindPreset} from '@sqlrooms/ui';
 import type {Config} from 'tailwindcss';
 
-const preset = sqlroomsTailwindPreset({prefix: ''});
+const preset = sqlroomsTailwindPreset();
 const config = {
   ...preset,
-  content: ['src/**/*.{ts,tsx}', './node_modules/@sqlrooms/*/dist/**/*.js'],
+  content: ['src/**/*.{ts,tsx}', '**/node_modules/@sqlrooms/*/dist/**/*.js'],
   theme: {
     ...preset.theme,
     extend: {
---FILE---
@@ -19,18 +19,18 @@
     "lucide-react": "^0.487.0",
     "next": "15.2.4",
     "next-themes": "^0.4.6",
-    "react": "^19.0.0",
-    "react-dom": "^19.0.0",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
     "tailwind-merge": "^2.6.0",
-    "tw-animate-css": "^1.2.5",
-    "zod": "^3.24.1"
+    "zod": "^3.25.57"
   },
   "devDependencies": {
-    "@tailwindcss/postcss": "^4",
-    "@types/node": "^20",
-    "@types/react": "^19",
-    "@types/react-dom": "^19",
-    "tailwindcss": "^4",
-    "typescript": "^5"
+    "@tailwindcss/postcss": "^4.1.8",
+    "@types/node": "^20.19.0",
+    "@types/react": "19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "tailwindcss": "^4.1.8",
+    "tw-animate-css": "^1.3.4",
+    "typescript": "5.8.3"
   }
 }
---FILE---
@@ -0,0 +1,24 @@
+# Logs
+logs
+*.log
+npm-debug.log*
+yarn-debug.log*
+yarn-error.log*
+pnpm-debug.log*
+lerna-debug.log*
+
+node_modules
+dist
+dist-ssr
+*.local
+
+# Editor directories and files
+.vscode/*
+!.vscode/extensions.json
+.idea
+.DS_Store
+*.suo
+*.ntvs*
+*.njsproj
+*.sln
+*.sw?
---FILE---
@@ -0,0 +1,54 @@
+# React + TypeScript + Vite
+
+This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.
+
+Currently, two official plugins are available:
+
+- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) for Fast Refresh
+- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh
+
+## Expanding the ESLint configuration
+
+If you are developing a production application, we recommend updating the configuration to enable type-aware lint rules:
+
+```js
+export default tseslint.config({
+  extends: [
+    // Remove ...tseslint.configs.recommended and replace with this
+    ...tseslint.configs.recommendedTypeChecked,
+    // Alternatively, use this for stricter rules
+    ...tseslint.configs.strictTypeChecked,
+    // Optionally, add this for stylistic rules
+    ...tseslint.configs.stylisticTypeChecked,
+  ],
+  languageOptions: {
+    // other options...
+    parserOptions: {
+      project: ['./tsconfig.node.json', './tsconfig.app.json'],
+      tsconfigRootDir: import.meta.dirname,
+    },
+  },
+})
+```
+
+You can also install [eslint-plugin-react-x](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-x) and [eslint-plugin-react-dom](https://github.com/Rel1cx/eslint-react/tree/main/packages/plugins/eslint-plugin-react-dom) for React-specific lint rules:
+
+```js
+// eslint.config.js
+import reactX from 'eslint-plugin-react-x'
+import reactDom from 'eslint-plugin-react-dom'
+
+export default tseslint.config({
+  plugins: {
+    // Add the react-x and react-dom plugins
+    'react-x': reactX,
+    'react-dom': reactDom,
+  },
+  rules: {
+    // other rules...
+    // Enable its recommended typescript rules
+    ...reactX.configs['recommended-typescript'].rules,
+    ...reactDom.configs.recommended.rules,
+  },
+})
+```
---FILE---
@@ -0,0 +1,21 @@
+{
+  "$schema": "https://ui.shadcn.com/schema.json",
+  "style": "new-york",
+  "rsc": false,
+  "tsx": true,
+  "tailwind": {
+    "config": "",
+    "css": "src/index.css",
+    "baseColor": "neutral",
+    "cssVariables": true,
+    "prefix": ""
+  },
+  "aliases": {
+    "components": "@/components",
+    "utils": "@/lib/utils",
+    "ui": "@/components/ui",
+    "lib": "@/lib",
+    "hooks": "@/hooks"
+  },
+  "iconLibrary": "lucide"
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,28 @@
+import js from '@eslint/js'
+import globals from 'globals'
+import reactHooks from 'eslint-plugin-react-hooks'
+import reactRefresh from 'eslint-plugin-react-refresh'
+import tseslint from 'typescript-eslint'
+
+export default tseslint.config(
+  { ignores: ['dist'] },
+  {
+    extends: [js.configs.recommended, ...tseslint.configs.recommended],
+    files: ['**/*.{ts,tsx}'],
+    languageOptions: {
+      ecmaVersion: 2020,
+      globals: globals.browser,
+    },
+    plugins: {
+      'react-hooks': reactHooks,
+      'react-refresh': reactRefresh,
+    },
+    rules: {
+      ...reactHooks.configs.recommended.rules,
+      'react-refresh/only-export-components': [
+        'warn',
+        { allowConstantExport: true },
+      ],
+    },
+  },
+)
---FILE---
@@ -0,0 +1,13 @@
+<!doctype html>
+<html lang="en">
+  <head>
+    <meta charset="UTF-8" />
+    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
+    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
+    <title>Vite + React + TS</title>
+  </head>
+  <body>
+    <div id="root"></div>
+    <script type="module" src="/src/main.tsx"></script>
+  </body>
+</html>
---FILE---
@@ -0,0 +1,41 @@
+{
+  "name": "sqlrooms-sql-editor",
+  "private": true,
+  "version": "0.0.0",
+  "type": "module",
+  "scripts": {
+    "dev": "vite",
+    "build": "tsc -b && vite build",
+    "lint": "eslint .",
+    "preview": "vite preview"
+  },
+  "dependencies": {
+    "@sqlrooms/project-builder": "workspace:*",
+    "@sqlrooms/sql-editor": "workspace:*",
+    "@sqlrooms/ui": "workspace:*",
+    "@tailwindcss/vite": "^4.1.8",
+    "class-variance-authority": "^0.7.1",
+    "clsx": "^2.1.1",
+    "lucide-react": "^0.501.0",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
+    "tailwind-merge": "^2.6.0",
+    "tailwindcss": "^4.1.8",
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
+  },
+  "devDependencies": {
+    "@eslint/js": "^9.28.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
+    "@vitejs/plugin-react": "^4.5.2",
+    "eslint": "^9.28.0",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-react-refresh": "^0.4.20",
+    "globals": "^16.2.0",
+    "tw-animate-css": "^1.3.4",
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0",
+    "vite": "^6.3.5"
+  }
+}
---FILE---
@@ -0,0 +1,79 @@
+import {
+  CreateTableModal,
+  QueryEditorPanel,
+  QueryResultPanel,
+  SqlReferenceButton,
+  TableStructurePanel,
+} from '@sqlrooms/sql-editor';
+import {useStoreWithSqlEditor} from '@sqlrooms/sql-editor/dist/SqlEditorSlice';
+import {
+  Button,
+  ResizableHandle,
+  ResizablePanel,
+  ResizablePanelGroup,
+  ThemeSwitch,
+  useDisclosure,
+} from '@sqlrooms/ui';
+import {PlusIcon} from 'lucide-react';
+import {FC} from 'react';
+import {useProjectStore} from './store';
+
+export const MainView: FC = () => {
+  const createTableModal = useDisclosure();
+  const lastQueryStatement = useProjectStore((s) =>
+    s.sqlEditor.queryResult?.status === 'success' &&
+    s.sqlEditor.queryResult?.type === 'select'
+      ? s.sqlEditor.queryResult.lastQueryStatement
+      : '',
+  );
+  const addOrUpdateSqlQueryDataSource = useStoreWithSqlEditor(
+    (state) => state.project.addOrUpdateSqlQueryDataSource,
+  );
+  return (
+    <>
+      <div className="bg-muted flex h-full flex-col">
+        <div className="flex items-center justify-stretch gap-2 border-b p-2">
+          <div className="text-md font-bold">SQL Editor</div>
+          <div className="flex-1" />
+          <SqlReferenceButton text="SQL docs" className="text-xs" />
+          <ThemeSwitch />
+        </div>
+
+        <ResizablePanelGroup direction="horizontal" className="flex-grow">
+          <ResizablePanelGroup direction="vertical">
+            <ResizablePanel defaultSize={50} className="flex flex-row">
+              <ResizablePanelGroup direction="horizontal">
+                <ResizablePanel defaultSize={20}>
+                  <TableStructurePanel />
+                </ResizablePanel>
+                <ResizableHandle withHandle />
+                <ResizablePanel defaultSize={80}>
+                  <QueryEditorPanel />
+                </ResizablePanel>
+              </ResizablePanelGroup>
+            </ResizablePanel>
+            <ResizableHandle withHandle />
+            <ResizablePanel defaultSize={50}>
+              <QueryResultPanel
+                renderActions={() => (
+                  <div className="flex gap-2">
+                    <Button size="xs" onClick={createTableModal.onToggle}>
+                      <PlusIcon className="h-4 w-4" />
+                      New table
+                    </Button>
+                  </div>
+                )}
+              />
+            </ResizablePanel>
+          </ResizablePanelGroup>
+        </ResizablePanelGroup>
+      </div>
+      <CreateTableModal
+        query={lastQueryStatement ?? ''}
+        isOpen={createTableModal.isOpen}
+        onClose={createTableModal.onClose}
+        onAddOrUpdateSqlQuery={addOrUpdateSqlQueryDataSource}
+      />
+    </>
+  );
+};
---FILE---
@@ -0,0 +1,122 @@
+@import 'tailwindcss';
+@import 'tw-animate-css';
+
+@custom-variant dark (&:is(.dark *));
+@source '../node_modules/@sqlrooms/*/dist/*.js';
+@source '../../../packages/*/src/*.tsx';
+
+@theme inline {
+  --radius-sm: calc(var(--radius) - 4px);
+  --radius-md: calc(var(--radius) - 2px);
+  --radius-lg: var(--radius);
+  --radius-xl: calc(var(--radius) + 4px);
+  --color-background: var(--background);
+  --color-foreground: var(--foreground);
+  --color-card: var(--card);
+  --color-card-foreground: var(--card-foreground);
+  --color-popover: var(--popover);
+  --color-popover-foreground: var(--popover-foreground);
+  --color-primary: var(--primary);
+  --color-primary-foreground: var(--primary-foreground);
+  --color-secondary: var(--secondary);
+  --color-secondary-foreground: var(--secondary-foreground);
+  --color-muted: var(--muted);
+  --color-muted-foreground: var(--muted-foreground);
+  --color-accent: var(--accent);
+  --color-accent-foreground: var(--accent-foreground);
+  --color-destructive: var(--destructive);
+  --color-border: var(--border);
+  --color-input: var(--input);
+  --color-ring: var(--ring);
+  --color-chart-1: var(--chart-1);
+  --color-chart-2: var(--chart-2);
+  --color-chart-3: var(--chart-3);
+  --color-chart-4: var(--chart-4);
+  --color-chart-5: var(--chart-5);
+  --color-sidebar: var(--sidebar);
+  --color-sidebar-foreground: var(--sidebar-foreground);
+  --color-sidebar-primary: var(--sidebar-primary);
+  --color-sidebar-primary-foreground: var(--sidebar-primary-foreground);
+  --color-sidebar-accent: var(--sidebar-accent);
+  --color-sidebar-accent-foreground: var(--sidebar-accent-foreground);
+  --color-sidebar-border: var(--sidebar-border);
+  --color-sidebar-ring: var(--sidebar-ring);
+}
+
+:root {
+  --radius: 0.5rem;
+  --background: oklch(1 0 0);
+  --foreground: oklch(0.141 0.005 285.823);
+  --card: oklch(1 0 0);
+  --card-foreground: oklch(0.141 0.005 285.823);
+  --popover: oklch(1 0 0);
+  --popover-foreground: oklch(0.141 0.005 285.823);
+  --primary: oklch(0.623 0.214 259.815);
+  --primary-foreground: oklch(0.97 0.014 254.604);
+  --secondary: oklch(0.967 0.001 286.375);
+  --secondary-foreground: oklch(0.21 0.006 285.885);
+  --muted: oklch(0.967 0.001 286.375);
+  --muted-foreground: oklch(0.552 0.016 285.938);
+  --accent: oklch(0.967 0.001 286.375);
+  --accent-foreground: oklch(0.21 0.006 285.885);
+  --destructive: oklch(0.577 0.245 27.325);
+  --border: oklch(0.92 0.004 286.32);
+  --input: oklch(0.92 0.004 286.32);
+  --ring: oklch(0.623 0.214 259.815);
+  --chart-1: oklch(0.646 0.222 41.116);
+  --chart-2: oklch(0.6 0.118 184.704);
+  --chart-3: oklch(0.398 0.07 227.392);
+  --chart-4: oklch(0.828 0.189 84.429);
+  --chart-5: oklch(0.769 0.188 70.08);
+  --sidebar: oklch(0.985 0 0);
+  --sidebar-foreground: oklch(0.141 0.005 285.823);
+  --sidebar-primary: oklch(0.623 0.214 259.815);
+  --sidebar-primary-foreground: oklch(0.97 0.014 254.604);
+  --sidebar-accent: oklch(0.967 0.001 286.375);
+  --sidebar-accent-foreground: oklch(0.21 0.006 285.885);
+  --sidebar-border: oklch(0.92 0.004 286.32);
+  --sidebar-ring: oklch(0.623 0.214 259.815);
+}
+
+.dark {
+  --background: oklch(0.141 0.005 285.823);
+  --foreground: oklch(0.985 0 0);
+  --card: oklch(0.21 0.006 285.885);
+  --card-foreground: oklch(0.985 0 0);
+  --popover: oklch(0.21 0.006 285.885);
+  --popover-foreground: oklch(0.985 0 0);
+  --primary: oklch(0.546 0.245 262.881);
+  --primary-foreground: oklch(0.379 0.146 265.522);
+  --secondary: oklch(0.274 0.006 286.033);
+  --secondary-foreground: oklch(0.985 0 0);
+  --muted: oklch(0.274 0.006 286.033);
+  --muted-foreground: oklch(0.705 0.015 286.067);
+  --accent: oklch(0.274 0.006 286.033);
+  --accent-foreground: oklch(0.985 0 0);
+  --destructive: oklch(0.704 0.191 22.216);
+  --border: oklch(1 0 0 / 10%);
+  --input: oklch(1 0 0 / 15%);
+  --ring: oklch(0.488 0.243 264.376);
+  --chart-1: oklch(0.488 0.243 264.376);
+  --chart-2: oklch(0.696 0.17 162.48);
+  --chart-3: oklch(0.769 0.188 70.08);
+  --chart-4: oklch(0.627 0.265 303.9);
+  --chart-5: oklch(0.645 0.246 16.439);
+  --sidebar: oklch(0.21 0.006 285.885);
+  --sidebar-foreground: oklch(0.985 0 0);
+  --sidebar-primary: oklch(0.546 0.245 262.881);
+  --sidebar-primary-foreground: oklch(0.379 0.146 265.522);
+  --sidebar-accent: oklch(0.274 0.006 286.033);
+  --sidebar-accent-foreground: oklch(0.985 0 0);
+  --sidebar-border: oklch(1 0 0 / 10%);
+  --sidebar-ring: oklch(0.488 0.243 264.376);
+}
+
+@layer base {
+  * {
+    @apply border-border outline-ring/50;
+  }
+  body {
+    @apply bg-background text-foreground;
+  }
+}
---FILE---
@@ -0,0 +1,19 @@
+import {ProjectBuilderProvider} from '@sqlrooms/project-builder';
+import {ThemeProvider} from '@sqlrooms/ui';
+import {StrictMode} from 'react';
+import {createRoot} from 'react-dom/client';
+import './index.css';
+import {MainView} from './MainView';
+import {projectStore} from './store';
+
+createRoot(document.getElementById('root')!).render(
+  <StrictMode>
+    <div className="absolute inset-0">
+      <ThemeProvider defaultTheme="dark" storageKey="sqlrooms-ui-theme">
+        <ProjectBuilderProvider projectStore={projectStore}>
+          <MainView />
+        </ProjectBuilderProvider>
+      </ThemeProvider>
+    </div>
+  </StrictMode>,
+);
---FILE---
@@ -0,0 +1,83 @@
+import {
+  BaseProjectConfig,
+  createProjectBuilderSlice,
+  createProjectBuilderStore,
+  LayoutTypes,
+  MAIN_VIEW,
+  ProjectBuilderState,
+  StateCreator,
+} from '@sqlrooms/project-builder';
+import {
+  createDefaultSqlEditorConfig,
+  createSqlEditorSlice,
+  SqlEditorSliceConfig,
+  SqlEditorSliceState,
+} from '@sqlrooms/sql-editor';
+import {z} from 'zod';
+import {persist} from 'zustand/middleware';
+
+/**
+ * Project config for saving
+ */
+export const AppConfig = BaseProjectConfig.merge(SqlEditorSliceConfig);
+export type AppConfig = z.infer<typeof AppConfig>;
+
+/**
+ * Project state
+ */
+
+export type AppState = ProjectBuilderState<AppConfig> &
+  SqlEditorSliceState & {
+    // Add your own state here
+  };
+
+/**
+ * Create a customized project store
+ */
+export const {projectStore, useProjectStore} = createProjectBuilderStore<
+  AppConfig,
+  AppState
+>(
+  persist(
+    (set, get, store) => ({
+      // Base project slice
+      ...createProjectBuilderSlice<AppConfig>({
+        config: {
+          layout: {
+            type: LayoutTypes.enum.mosaic,
+            nodes: MAIN_VIEW,
+          },
+          dataSources: [
+            {
+              tableName: 'earthquakes',
+              type: 'url',
+              url: 'https://raw.githubusercontent.com/keplergl/kepler.gl-data/refs/heads/master/earthquakes/data.csv',
+            },
+          ],
+          ...createDefaultSqlEditorConfig(),
+        },
+        project: {
+          panels: {
+            // main: {
+            //   component: MainView,
+            //   placement: 'main',
+            // },
+          },
+        },
+      })(set, get, store),
+
+      // Sql editor slice
+      ...createSqlEditorSlice()(set, get, store),
+    }),
+
+    // Persist settings
+    {
+      // Local storage key
+      name: 'sql-editor-example-app-state-storage',
+      // Subset of the state to persist
+      partialize: (state) => ({
+        config: AppConfig.parse(state.config),
+      }),
+    },
+  ) as StateCreator<AppState>,
+);
---FILE---
@@ -0,0 +1 @@
+/// <reference types="vite/client" />
---FILE---
@@ -0,0 +1,30 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
+    "target": "ES2020",
+    "useDefineForClassFields": true,
+    "lib": ["ES2020", "DOM", "DOM.Iterable"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+
+    /* Bundler mode */
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+    "jsx": "react-jsx",
+
+    /* Linting */
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["src"],
+  "baseUrl": ".",
+  "paths": {
+    "@/*": ["./src/*"]
+  }
+}
---FILE---
@@ -0,0 +1,13 @@
+{
+  "files": [],
+  "references": [
+    {"path": "./tsconfig.app.json"},
+    {"path": "./tsconfig.node.json"}
+  ],
+  "compilerOptions": {
+    "baseUrl": ".",
+    "paths": {
+      "@/*": ["./src/*"]
+    }
+  }
+}
---FILE---
@@ -0,0 +1,24 @@
+{
+  "compilerOptions": {
+    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
+    "target": "ES2022",
+    "lib": ["ES2023"],
+    "module": "ESNext",
+    "skipLibCheck": true,
+
+    /* Bundler mode */
+    "moduleResolution": "bundler",
+    "allowImportingTsExtensions": true,
+    "isolatedModules": true,
+    "moduleDetection": "force",
+    "noEmit": true,
+
+    /* Linting */
+    "strict": true,
+    "noUnusedLocals": true,
+    "noUnusedParameters": true,
+    "noFallthroughCasesInSwitch": true,
+    "noUncheckedSideEffectImports": true
+  },
+  "include": ["vite.config.ts"]
+}
---FILE---
@@ -0,0 +1,13 @@
+import {defineConfig} from 'vite';
+import tailwindcss from '@tailwindcss/vite';
+import react from '@vitejs/plugin-react';
+import path from 'path';
+// https://vite.dev/config/
+export default defineConfig({
+  plugins: [react(), tailwindcss()],
+  resolve: {
+    alias: {
+      '@': path.resolve(__dirname, './src'),
+    },
+  },
+});
---FILE---
@@ -1,5 +1,5 @@
 {
-  "version": "0.13.1",
+  "version": "0.16.2",
   "npmClient": "pnpm",
   "command": {
     "version": {
---FILE---
@@ -4,7 +4,7 @@
   "repository": "git@github.com:sqlrooms/sqlrooms.git",
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "private": true,
-  "packageManager": "pnpm@10.10.0",
+  "packageManager": "pnpm@10.11.0",
   "workspaces": [
     "packages/*",
     "examples/*"
@@ -41,51 +41,53 @@
     "node": ">=22"
   },
   "devDependencies": {
-    "@eslint/js": "^9.21.0",
-    "@lerna-lite/cli": "^3.12.1",
-    "@lerna-lite/publish": "^3.12.1",
-    "@lerna-lite/version": "^3.12.1",
+    "@eslint/js": "^9.28.0",
+    "@lerna-lite/cli": "^3.12.3",
+    "@lerna-lite/publish": "^3.12.3",
+    "@lerna-lite/version": "^3.12.3",
     "@sqlrooms/eslint-config": "workspace:*",
     "@sqlrooms/jest-config": "workspace:*",
     "@sqlrooms/typedoc-config": "workspace:*",
     "@sqlrooms/typescript-config": "workspace:*",
     "@types/glob": "^8.1.0",
     "@types/jest": "^29.5.14",
     "@types/mocha": "^10.0.10",
-    "@types/react": "18.3.18",
-    "@types/react-dom": "18.3.5",
-    "apache-arrow": "^18.1.0",
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6",
     "concurrently": "^9.1.2",
-    "eslint": "^9.21.0",
-    "framer-motion": "10.18.0",
-    "gh-pages": "^6.1.1",
-    "glob": "^11.0.1",
-    "husky": "^9.0.11",
+    "eslint": "^9.28.0",
+    "gh-pages": "^6.3.0",
+    "glob": "^11.0.2",
+    "husky": "^9.1.7",
     "jest": "^29.7.0",
-    "lint-staged": "^15.4.3",
-    "prettier": "^3.5.2",
-    "prettier-plugin-tailwindcss": "^0.6.11",
-    "react": "^18.0.0",
-    "react-dom": "^18.0.0",
+    "lint-staged": "^15.5.2",
+    "prettier": "^3.5.3",
+    "prettier-plugin-tailwindcss": "^0.6.12",
+    "react": "^19.1.0",
+    "react-dom": "^19.1.0",
     "remove": "^0.1.5",
     "shx": "^0.3.4",
-    "turbo": "^2.5.3",
-    "typedoc": "^0.27.9",
-    "typescript": "^5.8.2",
+    "turbo": "^2.5.4",
+    "typedoc": "0.27.9",
+    "typedoc-plugin-markdown": "4.4.2",
+    "typedoc-plugin-zod": "1.4.1",
+    "typedoc-vitepress-theme": "1.1.2",
+    "typescript": "^5.8.3",
     "vitepress": "^1.6.3"
   },
   "pnpm": {
     "overrides": {
-      "apache-arrow": "18.1.0",
-      "@types/react": "18.3.18",
-      "typescript": "5.8.2"
+      "typescript": "5.8.3",
+      "react": "19.1.0",
+      "react-dom": "19.1.0"
     },
     "onlyBuiltDependencies": [
       "@swc/core",
       "esbuild",
       "msw"
     ],
     "ignoredBuiltDependencies": [
+      "@tailwindcss/oxide",
       "sharp"
     ]
   }
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/ai",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,8 +18,7 @@
     "access": "public"
   },
   "dependencies": {
-    "@ai-sdk/provider": "^1.0.7",
-    "@duckdb/duckdb-wasm": "1.29.0",
+    "@ai-sdk/provider": "^1.1.3",
     "@openassistant/core": "^0.2.7",
     "@paralleldrive/cuid2": "^2.2.2",
     "@sqlrooms/data-table": "workspace:*",
@@ -30,15 +28,15 @@
     "@sqlrooms/project-config": "workspace:*",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "ai": "^4.1.28",
+    "ai": "^4.3.16",
     "immer": "^10.1.1",
     "lucide-react": "^0.475.0",
-    "react-markdown": "^9.0.3",
-    "zod": "^3.24.1"
+    "react-markdown": "^9.1.0",
+    "zod": "^3.25.57"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -9,7 +9,6 @@ import {
   DataTable,
   DuckDbConnector,
   DuckDbSliceState,
-  DuckQueryError,
 } from '@sqlrooms/duckdb';
 
 import type {StoreApi} from '@sqlrooms/project-builder';
@@ -91,7 +90,7 @@ async function getQuerySummary(connector: DuckDbConnector, sqlQuery: string) {
   try {
     const viewName = `temp_result_${Date.now()}`; // unique view name to avoid conflicts
     await connector.query(`CREATE TEMPORARY VIEW ${viewName} AS ${sqlQuery}`);
-    const summaryResult = await connector.query(`SUMMARIZE ${viewName}`);
+    const summaryResult = await connector.query(`SUMMARIZE ${viewName}`).result;
     const summaryData = arrowTableToJson(summaryResult);
     await connector.query(`DROP VIEW IF EXISTS ${viewName}`);
     return summaryData;
@@ -226,7 +225,7 @@ If a query fails, please don't try to run it again with the same syntax.`,
         try {
           const connector = await store.getState().db.getConnector();
           // TODO use options.abortSignal: maybe call db.cancelPendingQuery
-          const result = await connector.query(sqlQuery);
+          const result = await connector.query(sqlQuery).result;
           // Only get summary if the query isn't already a SUMMARIZE query
           const summaryData = sqlQuery.toLowerCase().includes('summarize')
             ? arrowTableToJson(result)
@@ -256,11 +255,7 @@ If a query fails, please don't try to run it again with the same syntax.`,
               success: false,
               details: 'Query execution failed.',
               errorMessage:
-                error instanceof DuckQueryError
-                  ? error.getMessageForUser()
-                  : error instanceof Error
-                    ? error.message
-                    : 'Unknown error',
+                error instanceof Error ? error.message : 'Unknown error',
             },
           };
         }
---FILE---
@@ -1,6 +1,6 @@
 import {useEffect, useRef, type RefObject, useState, useCallback} from 'react';
 
-interface ScrollToBottomResult<T extends HTMLElement> {
+interface ScrollToBottomResult<T extends HTMLElement | null> {
   showScrollButton: boolean;
   scrollToBottom: () => void;
 }
@@ -70,7 +70,7 @@ const AT_BOTTOM_TOLERANCE = 100;
  * }
  * ```
  */
-export function useScrollToBottom<T extends HTMLElement>({
+export function useScrollToBottom<T extends HTMLElement | null>({
   /**
    * The data to observe. Can be an array of items or a single item.
    * When the data changes, the hook will scroll to the bottom of the container.
@@ -85,8 +85,8 @@ export function useScrollToBottom<T extends HTMLElement>({
   scrollOnInitialLoad = false,
 }: {
   dataToObserve: unknown;
-  containerRef: RefObject<T>;
-  endRef: RefObject<T>;
+  containerRef: RefObject<T | null>;
+  endRef: RefObject<T | null>;
   scrollOnInitialLoad?: boolean;
 }): ScrollToBottomResult<T> {
   const [showScrollButton, setShowButton] = useState(false);
@@ -99,6 +99,7 @@ export function useScrollToBottom<T extends HTMLElement>({
 
   // Check if the container is scrolled to the bottom
   const checkIfAtBottom = useCallback((container: T) => {
+    if (!container) return false;
     const {scrollTop, scrollHeight, clientHeight} = container;
     return scrollHeight - scrollTop - clientHeight <= AT_BOTTOM_TOLERANCE;
   }, []);
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/cosmos",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -25,12 +24,12 @@
     "@sqlrooms/ui": "workspace:*",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -50,34 +50,6 @@ function MyDataTable() {
 }
 ```
 
-### Virtualized Data Table for Large Datasets
-
-```tsx
-import {DataTableVirtualized} from '@sqlrooms/data-table';
-
-function LargeDataTable() {
-  // Imagine this is a very large dataset
-  const largeDataset = generateLargeDataset(10000);
-
-  const columns = [
-    {accessorKey: 'id', header: 'ID'},
-    {accessorKey: 'name', header: 'Name'},
-    {accessorKey: 'email', header: 'Email'},
-    {accessorKey: 'status', header: 'Status'},
-    {accessorKey: 'lastActive', header: 'Last Active'},
-  ];
-
-  return (
-    <DataTableVirtualized
-      data={largeDataset}
-      columns={columns}
-      height={500}
-      width="100%"
-    />
-  );
-}
-```
-
 ### Working with SQL Query Results
 
 ```tsx
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/data-table",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,18 +18,18 @@
     "access": "public"
   },
   "dependencies": {
-    "@heroicons/react": "*",
     "@sqlrooms/duckdb": "workspace:*",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "@tanstack/react-table": "^8.10.7",
-    "@tanstack/table-core": "^8.10.7",
+    "@tanstack/react-table": "^8.21.3",
+    "@tanstack/table-core": "^8.21.3",
+    "lucide-react": "^0.503.0",
     "react-virtual": "2.10.4"
   },
   "peerDependencies": {
-    "apache-arrow": "*",
-    "react": "*",
-    "react-dom": "*"
+    "apache-arrow": "17.0.0",
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -0,0 +1,39 @@
+import {ColumnTypeCategory} from '@sqlrooms/duckdb';
+import {cn} from '@sqlrooms/ui';
+import {FC} from 'react';
+
+/**∏
+ * A badge that displays the type of a database table column.
+ */
+export const ColumnTypeBadge: FC<{
+  className?: string;
+  columnType: unknown;
+  typeCategory?: ColumnTypeCategory;
+}> = ({className, columnType, typeCategory}) => (
+  <div
+    title={String(columnType)}
+    className={cn(
+      'py-0.25 w-[55px] flex-shrink-0 overflow-hidden text-ellipsis rounded-sm px-1 text-center text-[9px]',
+      'cursor-default lowercase',
+      {
+        'bg-gray-200 text-gray-500 dark:bg-gray-700 dark:text-gray-400':
+          !typeCategory,
+        'bg-blue-100 text-blue-500 dark:bg-blue-900 dark:text-blue-400':
+          typeCategory === 'string',
+        'bg-green-100 text-green-500 dark:bg-green-900 dark:text-green-400':
+          typeCategory === 'number',
+        'bg-yellow-100 text-yellow-500 dark:bg-yellow-900 dark:text-yellow-400':
+          typeCategory === 'datetime',
+        'bg-red-100 text-red-500 dark:bg-red-900 dark:text-red-400':
+          typeCategory === 'boolean',
+        'bg-orange-100 text-orange-400 dark:bg-orange-900 dark:text-orange-400':
+          typeCategory === 'binary' || typeCategory === 'geometry',
+        'bg-purple-100 text-purple-500 dark:bg-purple-900 dark:text-purple-400':
+          typeCategory === 'json' || typeCategory === 'struct',
+      },
+      className,
+    )}
+  >
+    {String(columnType)}
+  </div>
+);
---FILE---
@@ -0,0 +1,38 @@
+import * as arrow from 'apache-arrow';
+import {FC, useState} from 'react';
+import DataTablePaginated, {
+  DataTablePaginatedProps,
+} from './DataTablePaginated';
+import useArrowDataTable from './useArrowDataTable';
+import {PaginationState} from '@tanstack/react-table';
+
+export const DataTableArrowPaginated: FC<{
+  className?: string;
+  table: arrow.Table | undefined;
+  fontSize?: DataTablePaginatedProps<any>['fontSize'];
+  footerActions?: DataTablePaginatedProps<any>['footerActions'];
+  pageSize?: number;
+}> = ({className, table, fontSize, footerActions, pageSize = 100}) => {
+  const adt = useArrowDataTable(table);
+  const [pagination, setPagination] = useState<PaginationState | undefined>(
+    // If the table has less than pageSize rows, don't show pagination.
+    table?.numRows && table.numRows <= pageSize
+      ? undefined
+      : {pageIndex: 0, pageSize},
+  );
+  if (!adt) {
+    return <div className="p-4 text-xs">No data</div>;
+  }
+  return (
+    <DataTablePaginated
+      className={className}
+      data={adt.data}
+      columns={adt.columns}
+      numRows={table?.numRows}
+      pagination={pagination}
+      onPaginationChange={setPagination}
+      fontSize={fontSize}
+      footerActions={footerActions}
+    />
+  );
+};
---FILE---
@@ -1,12 +1,11 @@
 import {
   ChevronDownIcon,
   ChevronUpIcon,
-  ArrowDownIcon,
-  ChevronDoubleLeftIcon,
-  ChevronDoubleRightIcon,
+  ChevronsLeftIcon as ChevronDoubleLeftIcon,
+  ChevronsRightIcon as ChevronDoubleRightIcon,
   ChevronLeftIcon,
   ChevronRightIcon,
-} from '@heroicons/react/24/solid';
+} from 'lucide-react';
 import {
   Button,
   Input,
@@ -22,6 +21,7 @@ import {
   TableHeader,
   TableRow,
   Badge,
+  cn,
 } from '@sqlrooms/ui';
 import {formatCount} from '@sqlrooms/utils';
 import {
@@ -37,45 +37,57 @@ import {useEffect, useMemo, useState} from 'react';
 import {ArrowColumnMeta} from './useArrowDataTable';
 
 export type DataTablePaginatedProps<Data extends object> = {
+  className?: string;
+  /** Custom font size for the table e.g. text-xs, text-sm, text-md, text-lg, text-base */
+  fontSize?: string;
   data?: ArrayLike<Data> | undefined;
   columns?: ColumnDef<Data, any>[] | undefined;
   pageCount?: number | undefined;
   numRows?: number | undefined;
   isFetching?: boolean;
-  isExporting?: boolean;
-  pagination?: PaginationState;
+  pagination?: PaginationState | undefined;
   sorting?: SortingState;
+  footerActions?: React.ReactNode;
   onPaginationChange?: (pagination: PaginationState) => void;
   onSortingChange?: (sorting: SortingState) => void;
-  onExport?: () => void;
 };
 
+/**
+ * Data table with pagination, sorting, and custom actions.
+ * @param props
+ * @returns
+ */
 export default function DataTablePaginated<Data extends object>({
+  className,
+  fontSize = 'text-base',
   data,
   columns,
-  pageCount,
   numRows,
   pagination,
   sorting,
   onPaginationChange,
   onSortingChange,
-  onExport,
-  isExporting,
+  footerActions,
   isFetching,
 }: DataTablePaginatedProps<Data>) {
   const defaultData = useMemo(() => [], []);
+  const pageCount =
+    pagination && numRows !== undefined
+      ? Math.ceil(numRows / pagination.pageSize)
+      : undefined;
+
   const table = useReactTable({
     data: (data ?? defaultData) as any[],
     columns: columns ?? [],
-    pageCount: pageCount ?? -1,
+    pageCount: pageCount ?? 0,
     getSortedRowModel: getSortedRowModel(),
     onSortingChange: (update) => {
       if (onSortingChange && sorting && typeof update === 'function') {
         onSortingChange(update(sorting));
       }
     },
     onPaginationChange: (update) => {
-      if (onPaginationChange && pagination && typeof update === 'function') {
+      if (pagination && onPaginationChange && typeof update === 'function') {
         onPaginationChange(update(pagination));
       }
     },
@@ -95,15 +107,15 @@ export default function DataTablePaginated<Data extends object>({
   }, [pagination?.pageIndex]);
 
   return (
-    <div className="relative flex h-full w-full flex-col">
+    <div className={cn(`relative flex h-full w-full flex-col`, className)}>
       <div className="border-border flex-1 overflow-hidden border font-mono">
         <div className="h-full overflow-auto">
           <Table disableWrapper>
             <TableHeader>
               {table.getHeaderGroups().map((headerGroup) => (
                 <TableRow key={headerGroup.id}>
                   <TableHead
-                    className={`bg-background sticky left-0 top-[-1px] z-20 w-auto whitespace-nowrap border-r py-2 text-center`}
+                    className={`bg-background sticky left-0 top-[-1px] z-10 w-auto whitespace-nowrap border-r py-2 text-center`}
                   >
                     {isFetching ? (
                       <div className="border-primary h-4 w-4 animate-spin rounded-full border-2 border-t-transparent" />
@@ -116,7 +128,12 @@ export default function DataTablePaginated<Data extends object>({
                       <TableHead
                         key={header.id}
                         colSpan={header.colSpan}
-                        className={`bg-background hover:bg-muted sticky top-[-1px] z-10 w-auto cursor-pointer whitespace-nowrap border-r py-2 ${meta?.isNumeric ? 'text-right' : 'text-left'} `}
+                        className={cn(
+                          'bg-background hover:bg-muted sticky top-[-1px] z-10 w-auto whitespace-nowrap border-r py-2',
+                          pagination ? 'cursor-pointer' : '',
+                          meta?.isNumeric ? 'text-right' : 'text-left',
+                          fontSize,
+                        )}
                         onClick={header.column.getToggleSortingHandler()}
                       >
                         <div className="flex items-center gap-2">
@@ -138,7 +155,7 @@ export default function DataTablePaginated<Data extends object>({
                           <div className="flex-1" />
                           <Badge
                             variant="outline"
-                            className="max-w-[400px] truncate text-xs opacity-30"
+                            className={`max-w-[400px] truncate text-xs opacity-30`}
                           >
                             {String(meta?.type)}
                           </Badge>
@@ -153,17 +170,23 @@ export default function DataTablePaginated<Data extends object>({
             <TableBody>
               {table.getRowModel().rows.map((row, i) => (
                 <TableRow key={row.id} className="hover:bg-muted bg-background">
-                  <TableCell className="bg-background text-muted-foreground sticky left-0 border-r text-center text-xs">
+                  <TableCell
+                    className={`bg-background text-muted-foreground sticky left-0 border-r text-center ${fontSize}`}
+                  >
                     {pagination
                       ? `${pagination.pageIndex * pagination.pageSize + i + 1}`
-                      : ''}
+                      : `${i + 1}`}
                   </TableCell>
                   {row.getVisibleCells().map((cell) => {
                     const meta = cell.column.columnDef.meta as ArrowColumnMeta;
                     return (
                       <TableCell
                         key={cell.id}
-                        className={`max-w-[500px] overflow-hidden truncate border-r px-7 text-xs ${meta?.isNumeric ? 'text-right' : 'text-left'} `}
+                        className={cn(
+                          'max-w-[500px] overflow-hidden truncate border-r px-7',
+                          fontSize,
+                          meta?.isNumeric ? 'text-right' : 'text-left',
+                        )}
                       >
                         {flexRender(
                           cell.column.columnDef.cell,
@@ -179,105 +202,100 @@ export default function DataTablePaginated<Data extends object>({
           </Table>
         </div>
       </div>
-      <div className="bg-background sticky bottom-0 left-0 flex flex-wrap items-center gap-2 border border-t-0 p-2">
-        <Button
-          variant="outline"
-          size="icon"
-          onClick={() => table.setPageIndex(0)}
-          disabled={!table.getCanPreviousPage()}
-        >
-          <ChevronDoubleLeftIcon className="h-4 w-4" />
-        </Button>
-        <Button
-          variant="outline"
-          size="icon"
-          onClick={() => table.previousPage()}
-          disabled={!table.getCanPreviousPage()}
-        >
-          <ChevronLeftIcon className="h-4 w-4" />
-        </Button>
-        <div className="ml-1 flex items-center gap-1 text-sm">
-          <div>Page</div>
-          <Input
-            type="number"
-            min={1}
-            max={table.getPageCount()}
-            className="h-8 w-16"
-            value={internalPageIndex + 1}
-            onChange={(e) => {
-              const value = e.target.value;
-              if (value) {
-                const page = Math.max(
-                  0,
-                  Math.min(table.getPageCount() - 1, Number(value) - 1),
-                );
-                setInternalPageIndex(page);
-              }
-            }}
-            onBlur={() => {
-              if (internalPageIndex !== pagination?.pageIndex) {
-                table.setPageIndex(internalPageIndex);
-              }
-            }}
-          />
-          <div>{`of ${formatCount(table.getPageCount())}`}</div>
-        </div>
-        <Button
-          variant="outline"
-          size="icon"
-          onClick={() => table.nextPage()}
-          disabled={!table.getCanNextPage()}
-        >
-          <ChevronRightIcon className="h-4 w-4" />
-        </Button>
-        <Button
-          variant="outline"
-          size="icon"
-          onClick={() => table.setPageIndex(table.getPageCount() - 1)}
-          disabled={!table.getCanNextPage()}
-        >
-          <ChevronDoubleRightIcon className="h-4 w-4" />
-        </Button>
-        <Select
-          value={String(table.getState().pagination.pageSize)}
-          onValueChange={(value) => table.setPageSize(Number(value))}
-        >
-          <SelectTrigger className="h-8 w-[110px]">
-            <SelectValue />
-          </SelectTrigger>
-          <SelectContent>
-            {[10, 50, 100, 500, 1000].map((pageSize) => (
-              <SelectItem key={pageSize} value={String(pageSize)}>
-                {`${pageSize} rows`}
-              </SelectItem>
-            ))}
-          </SelectContent>
-        </Select>
+      {pagination || footerActions ? (
+        <div className="bg-background sticky bottom-0 left-0 flex flex-wrap items-center gap-2 border border-t-0 p-2">
+          {pagination ? (
+            <>
+              <div className="flex flex-wrap items-center gap-2">
+                <Button
+                  variant="outline"
+                  size="icon"
+                  onClick={() => table.setPageIndex(0)}
+                  disabled={!table.getCanPreviousPage()}
+                >
+                  <ChevronDoubleLeftIcon className="h-4 w-4" />
+                </Button>
+                <Button
+                  variant="outline"
+                  size="icon"
+                  onClick={() => table.previousPage()}
+                  disabled={!table.getCanPreviousPage()}
+                >
+                  <ChevronLeftIcon className="h-4 w-4" />
+                </Button>
+                <div className={`ml-1 flex items-center gap-1 ${fontSize}`}>
+                  <div>Page</div>
+                  <Input
+                    type="number"
+                    min={1}
+                    max={table.getPageCount()}
+                    className="h-8 w-16"
+                    value={internalPageIndex + 1}
+                    onChange={(e) => {
+                      const value = e.target.value;
+                      if (value) {
+                        const page = Math.max(
+                          0,
+                          Math.min(table.getPageCount() - 1, Number(value) - 1),
+                        );
+                        setInternalPageIndex(page);
+                      }
+                    }}
+                    onBlur={() => {
+                      if (internalPageIndex !== pagination?.pageIndex) {
+                        table.setPageIndex(internalPageIndex);
+                      }
+                    }}
+                  />
+                  <div>{`of ${formatCount(table.getPageCount())}`}</div>
+                </div>
+                <Button
+                  variant="outline"
+                  size="icon"
+                  onClick={() => table.nextPage()}
+                  disabled={!table.getCanNextPage()}
+                >
+                  <ChevronRightIcon className="h-4 w-4" />
+                </Button>
+                <Button
+                  variant="outline"
+                  size="icon"
+                  onClick={() => table.setPageIndex(table.getPageCount() - 1)}
+                  disabled={!table.getCanNextPage()}
+                >
+                  <ChevronDoubleRightIcon className="h-4 w-4" />
+                </Button>
+                <Select
+                  value={String(table.getState().pagination.pageSize)}
+                  onValueChange={(value) => table.setPageSize(Number(value))}
+                >
+                  <SelectTrigger className="h-8 w-[110px]">
+                    <SelectValue />
+                  </SelectTrigger>
+                  <SelectContent>
+                    {[10, 50, 100, 500, 1000].map((pageSize) => (
+                      <SelectItem key={pageSize} value={String(pageSize)}>
+                        {`${pageSize} rows`}
+                      </SelectItem>
+                    ))}
+                  </SelectContent>
+                </Select>
+              </div>
+              <div className="flex-1" />
+            </>
+          ) : null}
 
-        <div className="flex-1" />
-
-        {numRows !== undefined && isFinite(numRows) ? (
-          <div className="text-sm font-normal">
-            {`${formatCount(numRows)} rows`}
-          </div>
-        ) : null}
+          <>
+            {numRows !== undefined && isFinite(numRows) ? (
+              <div className={`font-normal ${fontSize}`}>
+                {`${formatCount(numRows)} rows`}
+              </div>
+            ) : null}
+          </>
+          {footerActions}
+        </div>
+      ) : null}
 
-        {onExport ? (
-          <Button
-            variant="outline"
-            size="sm"
-            onClick={onExport}
-            disabled={isExporting}
-          >
-            {isExporting ? (
-              <div className="border-primary mr-2 h-4 w-4 animate-spin rounded-full border-2 border-t-transparent" />
-            ) : (
-              <ArrowDownIcon className="mr-2 h-4 w-4" />
-            )}
-            Export CSV
-          </Button>
-        ) : null}
-      </div>
       {isFetching ? (
         <div className="bg-background/80 absolute inset-0 animate-pulse" />
       ) : null}
---FILE---
@@ -1,4 +1,4 @@
-import {ChevronDownIcon, ChevronUpIcon} from '@heroicons/react/24/solid';
+import {ChevronDownIcon, ChevronUpIcon} from 'lucide-react';
 import {
   Table,
   TableBody,
@@ -161,6 +161,9 @@ const DataTableVirtualized = React.memo(function DataTableVirtualized<
   );
 });
 
+/**
+ * @deprecated Use `DataTablePaginated` instead.
+ */
 export default function DataTableWithLoader<Data extends object>(
   props: DataTableVirtualizedProps<Data>,
 ) {
---FILE---
@@ -1,129 +1,71 @@
-import {SpinnerPane} from '@sqlrooms/ui';
-import {
-  escapeId,
-  useExportToCsv,
-  getColValAsNumber,
-  useDuckDb,
-} from '@sqlrooms/duckdb';
-import {genRandomStr} from '@sqlrooms/utils';
+import {sanitizeQuery, useSql} from '@sqlrooms/duckdb';
 import {PaginationState, SortingState} from '@tanstack/table-core';
-import {FC, Suspense, useEffect, useMemo, useState} from 'react';
-import DataTablePaginated from './DataTablePaginated';
+import {FC, useMemo, useState} from 'react';
+import DataTablePaginated, {
+  DataTablePaginatedProps,
+} from './DataTablePaginated';
+import {QueryDataTableActionsMenu} from './QueryDataTableActionsMenu';
 import useArrowDataTable from './useArrowDataTable';
+import {makePagedQuery} from './utils';
 
 export type QueryDataTableProps = {
+  className?: string;
+  /** Custom font size for the table e.g. text-xs, text-sm, text-md, text-lg, text-base */
+  fontSize?: DataTablePaginatedProps<any>['fontSize'];
   query: string;
   queryKeyComponents?: unknown[];
+  renderActions?: (query: string) => React.ReactNode;
 };
 
-const QueryDataTable: FC<QueryDataTableProps> = ({query}) => {
-  const connector = useDuckDb();
-  const {exportToCsv} = useExportToCsv();
+const QueryDataTable: FC<QueryDataTableProps> = ({
+  className,
+  fontSize = 'text-base',
+  query,
+  renderActions = (query) => <QueryDataTableActionsMenu query={query} />,
+}) => {
   const [sorting, setSorting] = useState<SortingState>([]);
   const [pagination, setPagination] = useState<PaginationState>({
     pageIndex: 0,
     pageSize: 100,
   });
 
-  const [count, setCount] = useState<number | undefined>(undefined);
-  const [data, setData] = useState<any>(null);
-  const [isFetching, setIsFetching] = useState(false);
-  const [isExporting, setIsExporting] = useState(false);
-
   // Sanitize the query generated by LLM to remove trailing semicolons, comments, and extra spaces
-  const sanitizedQuery = useMemo(() => {
-    return query
-      .trim() // Remove leading/trailing whitespace
-      .replace(/;+$/, '') // Remove all trailing semicolons
-      .replace(/--.*$/gm, '') // Remove single-line comments
-      .replace(/\/\*[\s\S]*?\*\//g, '') // Remove multi-line comments
-      .replace(/\s+/g, ' '); // Normalize whitespace to single spaces
-  }, [query]);
-
-  // Fetch row count
-  useEffect(() => {
-    const fetchCount = async () => {
-      try {
-        setIsFetching(true);
-        const countQuery = `SELECT COUNT(*)::int FROM (${sanitizedQuery})`;
-        const result = await connector.query(countQuery);
-        setCount(getColValAsNumber(result));
-      } catch (error) {
-        console.error('Error fetching count:', error);
-      } finally {
-        setIsFetching(false);
-      }
-    };
-
-    fetchCount();
-  }, [connector, sanitizedQuery]);
-
-  // Fetch data
-  useEffect(() => {
-    const fetchData = async () => {
-      try {
-        setIsFetching(true);
-        const result = await connector.query(
-          `SELECT * FROM (
-            ${sanitizedQuery}
-          ) ${
-            sorting.length > 0
-              ? `ORDER BY ${sorting
-                  .map((d) => `${escapeId(d.id)}${d.desc ? ' DESC' : ''}`)
-                  .join(', ')}`
-              : ''
-          }
-          OFFSET ${pagination.pageIndex * pagination.pageSize}
-          LIMIT ${pagination.pageSize}`,
-        );
-        setData(result);
-      } catch (error) {
-        console.error('Error fetching data:', error);
-      } finally {
-        setIsFetching(false);
-      }
-    };
-
-    fetchData();
-  }, [pagination, sorting, connector, sanitizedQuery]);
+  const sanitizedQuery = useMemo(() => sanitizeQuery(query), [query]);
+  const pagedQuery = makePagedQuery(sanitizedQuery, sorting, pagination);
+  const queryResult = useSql({query: pagedQuery});
+  const countQueryResult = useSql<{count: number}>({
+    query: `SELECT COUNT(*)::int AS count FROM (${sanitizedQuery})`,
+  });
+  const arrowTableData = useArrowDataTable(queryResult.data?.arrowTable);
 
-  const arrowTableData = useArrowDataTable(data);
+  if (queryResult.error) {
+    return (
+      <div className="h-full w-full overflow-auto p-5">
+        <pre className="text-xs leading-tight text-red-500">
+          {queryResult.error?.message ?? 'Unknown error'}
+        </pre>
+      </div>
+    );
+  }
 
-  const handleExport = async () => {
-    if (!query) return;
-    try {
-      setIsExporting(true);
-      await exportToCsv(query, `export-${genRandomStr(5)}.csv`);
-    } finally {
-      setIsExporting(false);
-    }
-  };
+  const numRows = countQueryResult.data
+    ? (countQueryResult.data.toArray()[0]?.count ?? 0)
+    : undefined;
 
   return (
     <DataTablePaginated
       {...arrowTableData}
-      pageCount={Math.ceil((count ?? 0) / pagination.pageSize)}
-      numRows={count}
-      isFetching={isFetching}
+      className={className}
+      fontSize={fontSize}
+      numRows={numRows}
+      isFetching={queryResult.isLoading}
       pagination={pagination}
       onPaginationChange={setPagination}
       sorting={sorting}
       onSortingChange={setSorting}
-      onExport={handleExport}
-      isExporting={isExporting}
+      footerActions={renderActions ? renderActions(sanitizedQuery) : null}
     />
   );
 };
 
-const QueryDataTableWithSuspense: FC<QueryDataTableProps> = (props) => {
-  return (
-    <Suspense fallback={<SpinnerPane className="h-full w-full" />}>
-      <QueryDataTable
-        {...props}
-        key={props.query} // reset state when query changes
-      />
-    </Suspense>
-  );
-};
-
-export default QueryDataTableWithSuspense;
+export default QueryDataTable;
---FILE---
@@ -0,0 +1,47 @@
+import {useExportToCsv} from '@sqlrooms/duckdb';
+import {
+  DropdownMenu,
+  DropdownMenuTrigger,
+  Button,
+  DropdownMenuContent,
+  DropdownMenuItem,
+} from '@sqlrooms/ui';
+import {formatTimestampForFilename} from '@sqlrooms/utils';
+import {DownloadIcon} from 'lucide-react';
+import {FC, useState} from 'react';
+
+const makeExportFilename = (extension: string) => {
+  return `export-${formatTimestampForFilename()}.${extension}`;
+};
+
+export const QueryDataTableActionsMenu: FC<{
+  query: string;
+}> = ({query}) => {
+  const {exportToCsv} = useExportToCsv();
+  const [isExporting, setIsExporting] = useState(false);
+  const handleExport = async () => {
+    if (!query) return;
+    try {
+      setIsExporting(true);
+      await exportToCsv(query, makeExportFilename('csv'));
+    } finally {
+      setIsExporting(false);
+    }
+  };
+  return (
+    <DropdownMenu>
+      <DropdownMenuTrigger asChild>
+        <Button variant="outline" size="xs" disabled={isExporting}>
+          {isExporting ? (
+            <div className="border-primary h-4 w-4 animate-spin rounded-full border-2 border-t-transparent" />
+          ) : (
+            <DownloadIcon className="h-4 w-4" />
+          )}
+        </Button>
+      </DropdownMenuTrigger>
+      <DropdownMenuContent align="end">
+        <DropdownMenuItem onClick={handleExport}>Export CSV</DropdownMenuItem>
+      </DropdownMenuContent>
+    </DropdownMenu>
+  );
+};
---FILE---
@@ -9,3 +9,7 @@ export {default as DataTablePaginated} from './DataTablePaginated';
 export {default as DataTableVirtualized} from './DataTableVirtualized';
 export {default as QueryDataTable} from './QueryDataTable';
 export {default as useArrowDataTable} from './useArrowDataTable';
+export {ColumnTypeBadge} from './ColumnTypeBadge';
+export {DataTableArrowPaginated} from './DataTableArrowPaginated';
+export {QueryDataTableActionsMenu} from './QueryDataTableActionsMenu';
+export {makePagedQuery} from './utils';
---FILE---
@@ -1,5 +1,5 @@
 import {Button, Popover, PopoverContent, PopoverTrigger} from '@sqlrooms/ui';
-import {ClipboardIcon} from '@heroicons/react/24/outline';
+import {ClipboardIcon} from 'lucide-react';
 import {shorten} from '@sqlrooms/utils';
 import {createColumnHelper} from '@tanstack/react-table';
 import {ColumnDef} from '@tanstack/table-core';
@@ -54,7 +54,12 @@ function valueToString(type: arrow.DataType, value: unknown): string {
 // Only use for small tables or in combination with pagination
 export default function useArrowDataTable(
   table: arrow.Table | undefined,
+  options: {
+    /** Custom font size for the table e.g. xs, sm, md, lg, base */
+    fontSize?: string;
+  } = {},
 ): UseArrowDataTableResult | undefined {
+  const {fontSize = 'base'} = options ?? {};
   const data = useMemo(() => ({length: table?.numRows ?? 0}), [table]);
   const columns = useMemo(() => {
     if (!table) return undefined;
@@ -73,11 +78,15 @@ export default function useArrowDataTable(
                     {shorten(`${valueStr}`, MAX_VALUE_LENGTH)}
                   </span>
                 </PopoverTrigger>
-                <PopoverContent className="w-auto max-w-[500px] font-mono text-xs">
+                <PopoverContent
+                  className={`w-auto max-w-[500px] text-${fontSize}`}
+                >
                   <div className="space-y-2">
                     <div className="font-medium">{`"${field.name}" (${field.type})`}</div>
                     <div className="relative">
-                      {valueStr}
+                      <pre className="whitespace-pre-wrap text-xs">
+                        {valueStr}
+                      </pre>
                       <Button
                         variant="ghost"
                         size="icon"
@@ -106,7 +115,7 @@ export default function useArrowDataTable(
       );
     }
     return columns;
-  }, [table]);
+  }, [table, fontSize]);
 
   return data && columns ? {data, columns} : undefined;
 }
---FILE---
@@ -0,0 +1,27 @@
+import {escapeId} from '@sqlrooms/duckdb';
+import {PaginationState, SortingState} from '@tanstack/table-core';
+
+/**
+ * Make a paged query from a query and pagination/sorting state.
+ * @param query - The query to make paged.
+ * @param sorting - The sorting state.
+ * @param pagination - The pagination state.
+ * @returns The paged query.
+ */
+export function makePagedQuery(
+  query: string,
+  sorting: SortingState,
+  pagination: PaginationState,
+) {
+  return `SELECT * FROM (
+    ${query}
+    ) ${
+      sorting.length > 0
+        ? `ORDER BY ${sorting
+            .map((d) => `${escapeId(d.id)}${d.desc ? ' DESC' : ''}`)
+            .join(', ')}`
+        : ''
+    }
+    OFFSET ${pagination.pageIndex * pagination.pageSize}
+    LIMIT ${pagination.pageSize}`;
+}
---FILE---
@@ -0,0 +1,34 @@
+# Change Log
+
+All notable changes to this project will be documented in this file.
+See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
+
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
---FILE---
@@ -0,0 +1,361 @@
+A simple discussion system for SQLRooms applications. Can be used for commenting and annotation with support for threaded conversations, real-time updates, and anchor-based discussions.
+
+## Overview
+
+The `@sqlrooms/discuss` module provides a complete discussion system with the following key features:
+
+- **Threaded conversations**: Support for replies to discussions and comments
+- **Anchor-based discussions**: Link discussions to specific data points or UI elements
+- **Real-time state management**: Built on Zustand for reactive updates
+- **Customizable rendering**: Flexible component system for custom UI implementations
+- **Delete confirmation**: Built-in confirmation dialogs for safe content removal
+- **Highlighting**: Visual highlighting of specific discussions
+
+## Main Components
+
+### Core Components
+
+#### `DiscussionList`
+
+The main container component that renders all discussions with built-in forms for adding, editing, and replying to content.
+
+```tsx
+import {DiscussionList} from '@sqlrooms/discuss';
+
+<DiscussionList
+  className="flex flex-col gap-4"
+  renderComment={(props) => <CustomCommentRenderer {...props} />}
+  renderDiscussion={(props) => <CustomDiscussionRenderer {...props} />}
+/>;
+```
+
+#### `CommentItem`
+
+Individual comment renderer with built-in edit/delete actions.
+
+```tsx
+import {CommentItem} from '@sqlrooms/discuss';
+
+<CommentItem comment={comment} discussion={discussion}>
+  <div className="flex flex-col gap-1">
+    <div className="text-muted-foreground text-xs">
+      {comment.userId} - {formatTimeRelative(comment.timestamp)}
+    </div>
+    <div className="whitespace-pre-wrap text-sm">{comment.text}</div>
+  </div>
+</CommentItem>;
+```
+
+#### `DiscussionItem`
+
+Container for a complete discussion thread including root comment and replies.
+
+```tsx
+import {DiscussionItem} from '@sqlrooms/discuss';
+
+<DiscussionItem
+  discussion={discussion}
+  renderComment={customCommentRenderer}
+  className="rounded border p-4"
+/>;
+```
+
+### Store Integration
+
+#### Store Setup with `createDiscussSlice`
+
+To use the discussion system, you need to integrate it with your project store using `createDiscussSlice`:
+
+```tsx
+import {
+  createDefaultDiscussConfig,
+  createDiscussSlice,
+  DiscussSliceConfig,
+  DiscussSliceState,
+} from '@sqlrooms/discuss';
+import {
+  BaseProjectConfig,
+  createProjectBuilderSlice,
+  createProjectBuilderStore,
+  ProjectBuilderState,
+} from '@sqlrooms/project-builder';
+import {z} from 'zod';
+
+// 1. Extend your app config with DiscussSliceConfig
+export const AppConfig = BaseProjectConfig.merge(DiscussSliceConfig);
+export type AppConfig = z.infer<typeof AppConfig>;
+
+// 2. Extend your app state with DiscussSliceState
+export type AppState = ProjectBuilderState<AppConfig> & DiscussSliceState;
+
+// 3. Create the store with discuss slice
+export const {projectStore, useProjectStore} = createProjectBuilderStore<
+  AppConfig,
+  AppState
+>((set, get, store) => ({
+  // Add the discuss slice with a user ID
+  ...createDiscussSlice({userId: 'current-user-id'})(set, get, store),
+
+  // Add your project builder slice
+  ...createProjectBuilderSlice<AppConfig>({
+    connector: yourDatabaseConnector,
+    config: {
+      // Include default discuss config
+      ...createDefaultDiscussConfig(),
+      // Your other config...
+      layout: {
+        /* your layout */
+      },
+      dataSources: [
+        /* your data sources */
+      ],
+    },
+    project: {
+      // Your project configuration
+    },
+  })(set, get, store),
+}));
+```
+
+#### Using the Store Hook
+
+Access discussion state and actions using the provided hook:
+
+```tsx
+import {useStoreWithDiscussion} from '@sqlrooms/discuss';
+
+function MyComponent() {
+  // Get discussions
+  const discussions = useStoreWithDiscussion(
+    (state) => state.config.discuss.discussions,
+  );
+
+  // Get actions
+  const addDiscussion = useStoreWithDiscussion(
+    (state) => state.discuss.addDiscussion,
+  );
+  const setReplyToItem = useStoreWithDiscussion(
+    (state) => state.discuss.setReplyToItem,
+  );
+
+  // Add a new discussion
+  const handleAddDiscussion = (text: string, anchorId?: string) => {
+    addDiscussion(text, anchorId);
+  };
+
+  // Start replying to a discussion
+  const handleReply = (discussionId: string) => {
+    setReplyToItem({discussionId});
+  };
+}
+```
+
+## Usage Examples
+
+### Basic Discussion Panel
+
+```tsx
+import {DiscussionList, CommentItem} from '@sqlrooms/discuss';
+import {useStoreWithDiscussion} from '@sqlrooms/discuss';
+import {formatTimeRelative} from '@sqlrooms/utils';
+
+const DiscussionPanel = () => {
+  const discussions = useStoreWithDiscussion(
+    (state) => state.config.discuss.discussions,
+  );
+
+  return (
+    <div className="h-full">
+      {discussions.length === 0 ? (
+        <div className="py-10 text-center text-gray-400">
+          <p>No comments yet. Start a discussion!</p>
+        </div>
+      ) : (
+        <DiscussionList
+          className="flex flex-col gap-4"
+          renderComment={(props) => {
+            const {comment, discussion} = props;
+            const {anchorId} = discussion;
+            const isRootComment = comment.id === discussion.rootComment.id;
+
+            return (
+              <CommentItem {...props}>
+                <div className="flex flex-col gap-1">
+                  {anchorId && isRootComment && (
+                    <div className="text-md flex items-center gap-2 font-medium">
+                      📍 Linked to: {anchorId}
+                    </div>
+                  )}
+                  <div className="text-muted-foreground text-xs">
+                    {comment.userId} - {formatTimeRelative(comment.timestamp)}
+                  </div>
+                  <div className="whitespace-pre-wrap text-sm">
+                    {comment.text}
+                  </div>
+                </div>
+              </CommentItem>
+            );
+          }}
+        />
+      )}
+    </div>
+  );
+};
+```
+
+### Anchor-Based Discussions
+
+Link discussions to specific data points or UI elements:
+
+```tsx
+import {useStoreWithDiscussion} from '@sqlrooms/discuss';
+
+function DataVisualization() {
+  const addDiscussion = useStoreWithDiscussion(
+    (state) => state.discuss.addDiscussion,
+  );
+  const setHighlightedDiscussionId = useStoreWithDiscussion(
+    (state) => state.discuss.setHighlightedDiscussionId,
+  );
+
+  // Handle clicking on a data point
+  const handleDataPointClick = (dataId: string) => {
+    // Add a discussion linked to this data point
+    addDiscussion('What do you think about this data point?', dataId);
+  };
+
+  // Highlight related discussion when hovering over data
+  const handleDataPointHover = (dataId: string) => {
+    const discussions =
+      useStoreWithDiscussion.getState().config.discuss.discussions;
+    const relatedDiscussion = discussions.find((d) => d.anchorId === dataId);
+    if (relatedDiscussion) {
+      setHighlightedDiscussionId(relatedDiscussion.id);
+    }
+  };
+
+  return (
+    <div>
+      {/* Your data visualization with clickable elements */}
+      <div
+        onClick={() => handleDataPointClick('airport-LAX')}
+        onMouseEnter={() => handleDataPointHover('airport-LAX')}
+        className="cursor-pointer hover:bg-blue-100"
+      >
+        LAX Airport
+      </div>
+    </div>
+  );
+}
+```
+
+### Custom Comment Rendering
+
+```tsx
+import {DiscussionList, CommentItem} from '@sqlrooms/discuss';
+import {Avatar, Badge} from '@sqlrooms/ui';
+
+const CustomDiscussionPanel = () => {
+  return (
+    <DiscussionList
+      renderComment={(props) => {
+        const {comment, discussion} = props;
+
+        return (
+          <CommentItem {...props}>
+            <div className="flex gap-3">
+              <Avatar className="h-8 w-8">
+                {comment.userId.charAt(0).toUpperCase()}
+              </Avatar>
+              <div className="flex-1">
+                <div className="mb-1 flex items-center gap-2">
+                  <span className="font-medium">{comment.userId}</span>
+                  <Badge variant="secondary" className="text-xs">
+                    {formatTimeRelative(comment.timestamp)}
+                  </Badge>
+                </div>
+                <div className="text-sm leading-relaxed">{comment.text}</div>
+              </div>
+            </div>
+          </CommentItem>
+        );
+      }}
+    />
+  );
+};
+```
+
+### Programmatic Discussion Management
+
+```tsx
+import {useStoreWithDiscussion} from '@sqlrooms/discuss';
+
+function DiscussionManager() {
+  const {
+    addDiscussion,
+    removeDiscussion,
+    addComment,
+    setReplyToItem,
+    setEditingItem,
+    submitEdit,
+  } = useStoreWithDiscussion((state) => state.discuss);
+
+  // Add a new discussion
+  const createDiscussion = () => {
+    addDiscussion('New discussion topic', 'optional-anchor-id');
+  };
+
+  // Reply to a discussion
+  const replyToDiscussion = (discussionId: string) => {
+    setReplyToItem({discussionId});
+    // User can now type in the form and call submitEdit
+  };
+
+  // Edit a comment
+  const editComment = (discussionId: string, commentId: string) => {
+    setEditingItem({discussionId, commentId});
+    // User can now edit in the form and call submitEdit
+  };
+
+  // Direct comment addition (bypassing UI state)
+  const addDirectComment = (discussionId: string, text: string) => {
+    addComment(discussionId, text);
+  };
+
+  return (
+    <div className="flex gap-2">
+      <button onClick={createDiscussion}>New Discussion</button>
+      <button onClick={() => replyToDiscussion('discussion-id')}>Reply</button>
+      <button onClick={() => editComment('discussion-id', 'comment-id')}>
+        Edit
+      </button>
+    </div>
+  );
+}
+```
+
+## API Reference
+
+### Types
+
+- `Comment`: Individual comment with id, userId, text, timestamp, and optional parentId
+- `Discussion`: Container with id, optional anchorId, rootComment, and array of reply comments
+- `DiscussSliceConfig`: Configuration type for the discuss slice
+- `DiscussSliceState`: State type including all discussion actions and UI state
+
+### Key Functions
+
+- `createDiscussSlice({ userId })`: Creates the discussion slice for your store
+- `createDefaultDiscussConfig()`: Returns default configuration for discussions
+- `useStoreWithDiscussion(selector)`: Hook to access discussion state and actions
+
+### Main Actions
+
+- `submitEdit(text)`: Submit based on current UI state (add/reply/edit)
+- `addDiscussion(text, anchorId?)`: Add new discussion
+- `addComment(discussionId, text, parentId?)`: Add reply to discussion
+- `setReplyToItem(item)`: Set reply context for UI
+- `setEditingItem(item)`: Set editing context for UI
+- `setHighlightedDiscussionId(id)`: Highlight specific discussion
+
+This module integrates seamlessly with the SQLRooms ecosystem and provides a complete foundation for building collaborative discussion features in your applications.
---FILE---
@@ -0,0 +1,4 @@
+import {config} from '@sqlrooms/eslint-config/react-internal';
+
+/** @type {import("eslint").Linter.Config} */
+export default config;
---FILE---
@@ -0,0 +1,35 @@
+{
+  "name": "@sqlrooms/discuss",
+  "version": "0.16.2",
+  "private": false,
+  "type": "module",
+  "main": "dist/index.js",
+  "types": "dist/index.d.ts",
+  "module": "dist/index.js",
+  "author": "Ilya Boyandin <ilya@boyandin.me>",
+  "license": "MIT",
+  "files": [
+    "dist"
+  ],
+  "publishConfig": {
+    "access": "public"
+  },
+  "dependencies": {
+    "@paralleldrive/cuid2": "^2.2.2",
+    "@sqlrooms/project-builder": "workspace:*",
+    "@sqlrooms/ui": "workspace:*",
+    "@sqlrooms/utils": "workspace:*",
+    "immer": "^10.1.1",
+    "zod": "^3.25.57"
+  },
+  "peerDependencies": {
+    "react": ">=18",
+    "react-dom": ">=18"
+  },
+  "scripts": {
+    "dev": "tsc -w",
+    "build": "tsc",
+    "lint": "eslint .",
+    "typedoc": "typedoc"
+  }
+}
---FILE---
@@ -0,0 +1,520 @@
+import {createId} from '@paralleldrive/cuid2';
+import {
+  createSlice,
+  useBaseProjectBuilderStore,
+  type ProjectBuilderState,
+  type StateCreator,
+  BaseProjectConfig,
+} from '@sqlrooms/project-builder';
+import {produce} from 'immer';
+import {z} from 'zod';
+
+// Base type with common fields
+export const CommentBase = z.object({
+  id: z.string().cuid2(),
+  userId: z.string(),
+  text: z.string(),
+  timestamp: z.coerce.date(),
+});
+export type CommentBase = z.infer<typeof CommentBase>;
+
+// Comment type extends base with parentId
+export const Comment = CommentBase.extend({
+  parentId: z.string().optional(),
+});
+export type Comment = z.infer<typeof Comment>;
+
+// Discussion is a container with a rootComment and collection of reply comments
+export const Discussion = z.object({
+  id: z.string().cuid2(),
+  anchorId: z.string().optional(),
+  rootComment: Comment,
+  comments: z.array(Comment),
+});
+export type Discussion = z.infer<typeof Discussion>;
+
+export const DiscussSliceConfig = z.object({
+  discuss: z.object({
+    discussions: z.array(Discussion),
+  }),
+});
+export type DiscussSliceConfig = z.infer<typeof DiscussSliceConfig>;
+
+export function createDefaultDiscussConfig(): DiscussSliceConfig {
+  return {
+    discuss: {
+      discussions: [],
+    },
+  };
+}
+
+// UI state for discussions
+export type ReplyToItem = {
+  discussionId: string;
+  commentId?: string;
+};
+
+export type EditingItem = {
+  discussionId: string;
+  commentId?: string;
+};
+
+export type DeleteItem = {
+  discussionId: string;
+  commentId?: string;
+  itemType: string;
+};
+
+export type DiscussSliceState = {
+  discuss: {
+    userId: string;
+
+    // UI-connected actions - preferred API for most use cases
+    /**
+     * Submit content based on current UI state (add discussion, reply to discussion/comment, or edit).
+     * This automatically handles state management and is the preferred way to submit content.
+     */
+    submitEdit: (text: string) => void;
+
+    // UI state management
+    /**
+     * Current discussion or comment being replied to.
+     * Used by the form to determine context when submitting.
+     */
+    replyToItem: ReplyToItem | undefined;
+    /**
+     * Sets the discussion or comment being replied to.
+     * Will clear editing state if set.
+     */
+    setReplyToItem: (replyToItem: ReplyToItem | undefined) => void;
+
+    /**
+     * Current discussion or comment being edited.
+     * Used by the form to determine context when submitting.
+     */
+    editingItem: EditingItem | undefined;
+    /**
+     * Sets the discussion or comment being edited.
+     * Will clear replyTo state if set.
+     */
+    setEditingItem: (editingItem: EditingItem | undefined) => void;
+
+    /**
+     * Item currently targeted for deletion.
+     * Used by the delete confirmation dialog.
+     */
+    itemToDelete: DeleteItem | undefined;
+    /**
+     * Sets the discussion or comment to be deleted.
+     * Should be used before showing the confirmation dialog.
+     */
+    setItemToDelete: (item: DeleteItem | undefined) => void;
+
+    /**
+     * Currently highlighted discussion.
+     * Used to visually highlight a discussion in the UI.
+     */
+    highlightedDiscussionId: string | undefined;
+    /**
+     * Sets the highlighted discussion.
+     */
+    setHighlightedDiscussionId: (discussionId: string | undefined) => void;
+
+    // Delete confirmation handler
+    /**
+     * Handles the confirmation of a delete operation.
+     * Should be called after the user confirms deletion in the UI.
+     */
+    handleDeleteConfirm: () => void;
+
+    // Helpers
+    /**
+     * Helper function to get the user ID of the entity being replied to.
+     * Returns '' if no reply context is set, or the user ID if a valid reply context exists.
+     */
+    getReplyToUserId: () => string;
+
+    /**
+     * Helper function to get the text of the item being edited.
+     * Returns '' if no editing context is set, or the text content if a valid editing context exists.
+     */
+    getEditingItemText: () => string;
+
+    // Direct CRUD operations - use these only for custom integrations
+    // that don't use the built-in UI state management
+    addDiscussion: (text: string, anchorId?: string) => void;
+    editDiscussion: (id: string, text: string) => void;
+    removeDiscussion: (id: string) => void;
+    addComment: (discussionId: string, text: string, parentId?: string) => void;
+    editComment: (
+      discussionId: string,
+      commentId: string,
+      text: string,
+    ) => void;
+    removeComment: (discussionId: string, commentId: string) => void;
+  };
+};
+
+export type ProjectStateWithDiscussion =
+  ProjectBuilderState<BaseProjectConfig> & DiscussSliceState;
+
+export function createDiscussSlice<
+  PC extends BaseProjectConfig & DiscussSliceConfig,
+>({userId}: {userId: string}): StateCreator<DiscussSliceState> {
+  return createSlice<PC, DiscussSliceState>((set, get) => ({
+    discuss: {
+      userId,
+
+      // Direct CRUD operations - These are exposed for advanced use cases
+      // For normal usage with UI integration, prefer submitEdit
+
+      /**
+       * Directly adds a new discussion without managing UI state.
+       * For UI-integrated usage, prefer submitEdit.
+       */
+      addDiscussion: (text, anchorId) => {
+        const id = createId();
+        const rootComment: Comment = {
+          id: createId(),
+          userId,
+          text,
+          timestamp: new Date(),
+        };
+
+        const newDiscussion: Discussion = {
+          id,
+          anchorId,
+          rootComment,
+          comments: [],
+        };
+
+        set((state) =>
+          produce(state, (draft) => {
+            draft.config.discuss.discussions.push(newDiscussion);
+          }),
+        );
+      },
+
+      /**
+       * Directly removes an discussion without managing UI state.
+       * For UI-integrated usage, prefer setting itemToDelete and using handleDeleteConfirm.
+       */
+      removeDiscussion: (id) => {
+        set((state) =>
+          produce(state, (draft) => {
+            const index = draft.config.discuss.discussions.findIndex(
+              (a) => a.id === id,
+            );
+            if (index !== -1) {
+              draft.config.discuss.discussions.splice(index, 1);
+            }
+          }),
+        );
+      },
+
+      /**
+       * Directly edits an discussion without managing UI state.
+       * For UI-integrated usage, prefer submitEdit.
+       */
+      editDiscussion: (id, text) => {
+        set((state) =>
+          produce(state, (draft) => {
+            const discussion = draft.config.discuss.discussions.find(
+              (a) => a.id === id,
+            );
+            if (discussion) {
+              discussion.rootComment.text = text;
+            }
+          }),
+        );
+      },
+
+      /**
+       * Directly adds a comment without managing UI state.
+       * For UI-integrated usage, prefer submitEdit.
+       */
+      addComment: (discussionId, text, parentId) => {
+        const newComment: Comment = {
+          id: createId(),
+          userId,
+          text,
+          timestamp: new Date(),
+          parentId,
+        };
+
+        set((state) =>
+          produce(state, (draft) => {
+            const discussion = draft.config.discuss.discussions.find(
+              (a) => a.id === discussionId,
+            );
+            if (discussion) {
+              discussion.comments.push(newComment);
+            }
+          }),
+        );
+      },
+
+      /**
+       * Directly edits a comment without managing UI state.
+       * For UI-integrated usage, prefer submitEdit.
+       */
+      editComment: (discussionId, commentId, text) => {
+        set((state) =>
+          produce(state, (draft) => {
+            const discussion = draft.config.discuss.discussions.find(
+              (a) => a.id === discussionId,
+            );
+            if (discussion) {
+              if (discussion.rootComment.id === commentId) {
+                discussion.rootComment.text = text;
+              } else {
+                const comment = discussion.comments.find(
+                  (c) => c.id === commentId,
+                );
+                if (comment) {
+                  comment.text = text;
+                }
+              }
+            }
+          }),
+        );
+      },
+
+      /**
+       * Directly removes a comment without managing UI state.
+       * For UI-integrated usage, prefer setting itemToDelete and using handleDeleteConfirm.
+       */
+      removeComment: (discussionId, commentId) => {
+        set((state) =>
+          produce(state, (draft) => {
+            const discussion = draft.config.discuss.discussions.find(
+              (a) => a.id === discussionId,
+            );
+            if (discussion) {
+              // Cannot remove the root comment
+              if (discussion.rootComment.id !== commentId) {
+                const index = discussion.comments.findIndex(
+                  (c) => c.id === commentId,
+                );
+                if (index !== -1) {
+                  discussion.comments.splice(index, 1);
+                }
+              }
+            }
+          }),
+        );
+      },
+
+      // UI state management
+      /**
+       * Current discussion or comment being replied to.
+       * Used by the form to determine context when submitting.
+       */
+      replyToItem: undefined,
+      /**
+       * Sets the discussion or comment being replied to.
+       * Will clear editing state if set.
+       */
+      setReplyToItem: (replyToItem) => {
+        set((state) =>
+          produce(state, (draft) => {
+            draft.discuss.replyToItem = replyToItem;
+            if (replyToItem) {
+              draft.discuss.editingItem = undefined;
+            }
+          }),
+        );
+      },
+
+      /**
+       * Current discussion or comment being edited.
+       * Used by the form to determine context when submitting.
+       */
+      editingItem: undefined,
+      /**
+       * Sets the discussion or comment being edited.
+       * Will clear replyTo state if set.
+       */
+      setEditingItem: (editingItem) => {
+        set((state) =>
+          produce(state, (draft) => {
+            draft.discuss.editingItem = editingItem;
+            if (editingItem) {
+              draft.discuss.replyToItem = undefined;
+            }
+          }),
+        );
+      },
+
+      /**
+       * Item currently targeted for deletion.
+       * Used by the delete confirmation dialog.
+       */
+      itemToDelete: undefined,
+      /**
+       * Sets the discussion or comment to be deleted.
+       * Should be used before showing the confirmation dialog.
+       */
+      setItemToDelete: (item) => {
+        set((state) =>
+          produce(state, (draft) => {
+            draft.discuss.itemToDelete = item;
+          }),
+        );
+      },
+
+      /**
+       * Currently highlighted discussion.
+       * Used to visually highlight a discussion in the UI.
+       */
+      highlightedDiscussionId: undefined,
+      /**
+       * Sets the highlighted discussion.
+       */
+      setHighlightedDiscussionId: (discussionId) => {
+        set((state) =>
+          produce(state, (draft) => {
+            draft.discuss.highlightedDiscussionId = discussionId;
+          }),
+        );
+      },
+
+      /**
+       * Main form submission handler that processes content based on UI state.
+       * This is the preferred method to submit discussion/comment content.
+       *
+       * Will automatically:
+       * - Add a new discussion if no context is set
+       * - Add a comment as a reply if replyToItem is set
+       * - Edit an discussion or comment if editing is set
+       * - Clear UI state after submission
+       */
+      submitEdit: (text) => {
+        const state = get();
+        const {
+          editingItem,
+          replyToItem,
+          addDiscussion,
+          editDiscussion,
+          editComment,
+          addComment,
+        } = state.discuss;
+
+        if (editingItem) {
+          if (editingItem.commentId) {
+            editComment(editingItem.discussionId, editingItem.commentId, text);
+          } else {
+            editDiscussion(editingItem.discussionId, text);
+          }
+          state.discuss.setEditingItem(undefined);
+        } else if (replyToItem) {
+          if (replyToItem.commentId) {
+            addComment(replyToItem.discussionId, text, replyToItem.commentId);
+          } else {
+            addComment(replyToItem.discussionId, text);
+          }
+          state.discuss.setReplyToItem(undefined);
+        } else {
+          addDiscussion(text);
+        }
+      },
+
+      /**
+       * Handles the confirmation of a delete operation.
+       * Should be called after the user confirms deletion in the UI.
+       *
+       * Will:
+       * - Delete the discussion or comment specified in itemToDelete
+       * - Clear the itemToDelete state
+       */
+      handleDeleteConfirm: () => {
+        const state = get();
+        const {itemToDelete, removeComment, removeDiscussion} = state.discuss;
+
+        if (itemToDelete) {
+          if (itemToDelete.commentId) {
+            removeComment(itemToDelete.discussionId, itemToDelete.commentId);
+          } else {
+            removeDiscussion(itemToDelete.discussionId);
+          }
+          state.discuss.setItemToDelete(undefined);
+        }
+      },
+
+      /**
+       * Helper function to get the user ID of the entity being replied to.
+       * Returns '' if no reply context is set, or the user ID if a valid reply context exists.
+       */
+      getReplyToUserId: () => {
+        const state = get();
+        const {replyToItem} = state.discuss;
+        const {discussions} = state.config.discuss;
+
+        if (!replyToItem) return '';
+
+        const discussion = discussions.find(
+          (a) => a.id === replyToItem.discussionId,
+        );
+
+        if (discussion) {
+          if (replyToItem.commentId) {
+            if (discussion.rootComment.id === replyToItem.commentId) {
+              return discussion.rootComment.userId;
+            }
+            const comment = discussion.comments.find(
+              (c) => c.id === replyToItem.commentId,
+            );
+            if (comment) return comment.userId;
+          } else {
+            return discussion.rootComment.userId;
+          }
+        }
+
+        return '';
+      },
+
+      /**
+       * Helper function to get the text of the item being edited.
+       * Returns '' if no editing context is set, or the text content if a valid editing context exists.
+       */
+      getEditingItemText: () => {
+        const state = get();
+        const {editingItem} = state.discuss;
+        const {discussions} = state.config.discuss;
+
+        if (!editingItem) return '';
+
+        // Look for the discussion
+        const discussion = discussions.find(
+          (a) => a.id === editingItem.discussionId,
+        );
+        if (!discussion) return '';
+
+        // If editing a comment, find the comment
+        if (editingItem.commentId) {
+          const comment = discussion.comments.find(
+            (c) => c.id === editingItem.commentId,
+          );
+          return comment ? comment.text : '';
+        }
+
+        // If editing the discussion itself
+        return discussion.rootComment.text;
+      },
+    },
+  }));
+}
+
+type ProjectConfigWithDiscuss = BaseProjectConfig & DiscussSliceConfig;
+type ProjectStateWithDiscuss = ProjectBuilderState<ProjectConfigWithDiscuss> &
+  DiscussSliceState;
+
+export function useStoreWithDiscussion<T>(
+  selector: (state: ProjectStateWithDiscuss) => T,
+): T {
+  return useBaseProjectBuilderStore<
+    BaseProjectConfig & DiscussSliceConfig,
+    ProjectStateWithDiscuss,
+    T
+  >((state) => selector(state as ProjectStateWithDiscuss));
+}
---FILE---
@@ -0,0 +1,229 @@
+import {cn} from '@sqlrooms/ui';
+import {
+  ComponentPropsWithoutRef,
+  forwardRef,
+  Fragment,
+  ReactNode,
+  useEffect,
+  useRef,
+} from 'react';
+import {CommentItemProps, defaultRenderComment} from './components/CommentItem';
+import {DeleteConfirmDialog} from './components/DeleteConfirmDialog';
+import {DiscussionItem, DiscussionItemProps} from './components/DiscussionItem';
+import {EditCommentForm} from './components/EditCommentForm';
+import {useStoreWithDiscussion} from './DiscussSlice';
+
+// Main DiscussionList component
+type DiscussionListProps = ComponentPropsWithoutRef<'div'> & {
+  renderDiscussion?: (props: DiscussionItemProps) => ReactNode;
+  renderComment?: (props: CommentItemProps) => ReactNode;
+};
+
+const defaultRenderDiscussion = (props: DiscussionItemProps) => (
+  <DiscussionItem {...props} />
+);
+
+export const DiscussionList = forwardRef<HTMLDivElement, DiscussionListProps>(
+  (
+    {
+      className,
+      renderComment = defaultRenderComment,
+      renderDiscussion = defaultRenderDiscussion,
+
+      ...props
+    },
+    ref,
+  ) => {
+    const highlightedDiscussionId = useStoreWithDiscussion(
+      (state) => state.discuss.highlightedDiscussionId,
+    );
+    const discussions = useStoreWithDiscussion(
+      (state) => state.config.discuss.discussions,
+    );
+    const replyToItem = useStoreWithDiscussion(
+      (state) => state.discuss.replyToItem,
+    );
+    const editingItem = useStoreWithDiscussion(
+      (state) => state.discuss.editingItem,
+    );
+    const itemToDelete = useStoreWithDiscussion(
+      (state) => state.discuss.itemToDelete,
+    );
+    const setReplyToItem = useStoreWithDiscussion(
+      (state) => state.discuss.setReplyToItem,
+    );
+    const setEditingItem = useStoreWithDiscussion(
+      (state) => state.discuss.setEditingItem,
+    );
+    const setItemToDelete = useStoreWithDiscussion(
+      (state) => state.discuss.setItemToDelete,
+    );
+    const submitEdit = useStoreWithDiscussion(
+      (state) => state.discuss.submitEdit,
+    );
+    const handleDeleteConfirm = useStoreWithDiscussion(
+      (state) => state.discuss.handleDeleteConfirm,
+    );
+    const getEditingItemText = useStoreWithDiscussion(
+      (state) => state.discuss.getEditingItemText,
+    );
+
+    // Reference to highlighted discussion
+    const highlightedRef = useRef<HTMLDivElement>(null);
+
+    // Scroll to highlighted discussion
+    useEffect(() => {
+      if (highlightedDiscussionId && highlightedRef.current) {
+        highlightedRef.current.scrollIntoView({
+          behavior: 'smooth',
+          block: 'start',
+        });
+      }
+    }, [highlightedDiscussionId]);
+
+    // Get the context content (the post being replied to or edited)
+    const getContextContent = (): ReactNode => {
+      if (editingItem) {
+        // When editing, show the original content
+        const discussion = discussions.find(
+          (d) => d.id === editingItem.discussionId,
+        );
+        if (!discussion) return null;
+
+        if (editingItem.commentId) {
+          // Editing a comment
+          const comment = discussion.comments.find(
+            (c) => c.id === editingItem.commentId,
+          );
+          if (!comment) return null;
+
+          return renderComment({comment, discussion});
+        } else {
+          // Editing the root discussion
+          return renderComment({
+            comment: discussion.rootComment,
+            discussion,
+          });
+        }
+      }
+
+      if (replyToItem) {
+        // When replying, show what we're replying to
+        const discussion = discussions.find(
+          (d) => d.id === replyToItem.discussionId,
+        );
+        if (!discussion) return null;
+
+        if (replyToItem.commentId) {
+          // Replying to a comment
+          const comment = discussion.comments.find(
+            (c) => c.id === replyToItem.commentId,
+          );
+          if (!comment) return null;
+
+          return renderComment({comment, discussion});
+        } else {
+          // Replying to the root discussion
+          return renderComment({
+            comment: discussion.rootComment,
+            discussion,
+          });
+        }
+      }
+
+      return null;
+    };
+
+    const editingContext = getContextContent();
+
+    return (
+      <div
+        ref={ref}
+        className={cn('flex h-full flex-col overflow-hidden', className)}
+        {...props}
+      >
+        {/* Scrollable discussion list */}
+        <div className="flex-1 overflow-y-auto">
+          <div className="flex flex-col gap-4 p-2">
+            {discussions.map((discussion) => (
+              <Fragment key={discussion.id}>
+                {renderDiscussion({
+                  discussion,
+                  renderComment,
+                  ref:
+                    highlightedDiscussionId === discussion.id
+                      ? highlightedRef
+                      : undefined,
+                  className: cn(
+                    'flex flex-col gap-4 rounded border p-2',
+                    highlightedDiscussionId === discussion.id &&
+                      'border-blue-500 shadow-md transition-all duration-500',
+                  ),
+                })}
+              </Fragment>
+            ))}
+
+            {/* Add padding at the bottom to prevent content from being hidden behind sticky form */}
+            <div className="h-20" />
+          </div>
+        </div>
+
+        {/* Sticky form at the bottom */}
+        <div className="bg-background sticky bottom-0 border-t p-2 shadow-lg">
+          {editingContext ? (
+            <div className="flex flex-col gap-2 p-1">
+              <div className="text-muted-foreground text-xs">
+                {replyToItem ? 'Replying to:' : 'Editing:'}
+              </div>
+              <div className="bg-muted rounded border p-2">
+                {editingContext}
+              </div>
+            </div>
+          ) : null}
+          {/* Show editing form when editing */}
+          {editingItem && (
+            <EditCommentForm
+              onSubmit={submitEdit}
+              initialText={getEditingItemText()}
+              submitLabel="Save"
+              onCancel={() => {
+                setEditingItem(undefined);
+              }}
+            />
+          )}
+
+          {/* Show reply form when replying */}
+          {!editingItem && replyToItem && (
+            <EditCommentForm
+              onSubmit={submitEdit}
+              initialText=""
+              submitLabel="Reply"
+              onCancel={() => {
+                setReplyToItem(undefined);
+              }}
+            />
+          )}
+
+          {/* Show form for new discussions only when not replying or editing */}
+          {!editingItem && !replyToItem && (
+            <EditCommentForm
+              onSubmit={submitEdit}
+              initialText=""
+              submitLabel="Post"
+            />
+          )}
+        </div>
+
+        <DeleteConfirmDialog
+          open={!!itemToDelete}
+          onOpenChange={(open) => {
+            if (!open) setItemToDelete(undefined);
+          }}
+          onConfirm={handleDeleteConfirm}
+          itemType={itemToDelete?.itemType || 'Item'}
+        />
+      </div>
+    );
+  },
+);
+DiscussionList.displayName = 'DiscussionList';
---FILE---
@@ -0,0 +1,124 @@
+import {
+  Button,
+  cn,
+  Tooltip,
+  TooltipContent,
+  TooltipProvider,
+  TooltipTrigger,
+} from '@sqlrooms/ui';
+import {formatTimeRelative} from '@sqlrooms/utils';
+import {Edit, MessageSquareReply, Trash2} from 'lucide-react';
+import {ComponentPropsWithRef, forwardRef, ReactNode} from 'react';
+import type {Comment, Discussion} from '../DiscussSlice';
+import {useStoreWithDiscussion} from '../DiscussSlice';
+
+export type CommentItemProps = ComponentPropsWithRef<'div'> & {
+  discussion: Discussion;
+  comment: Comment;
+  isRootComment?: boolean;
+  className?: string;
+};
+
+// Default implementation for rendering a comment's content
+export const defaultRenderComment = (props: CommentItemProps): ReactNode => {
+  const {comment} = props;
+  return (
+    <CommentItem {...props}>
+      <div className="flex flex-col gap-1">
+        <div className="text-muted-foreground text-xs">
+          Anonymous - {formatTimeRelative(comment.timestamp)}
+        </div>
+        <div className="whitespace-pre-wrap text-sm">{comment.text}</div>
+      </div>
+    </CommentItem>
+  );
+};
+
+export const CommentItem = forwardRef<HTMLDivElement, CommentItemProps>(
+  ({discussion, comment, isRootComment = false, className, children}, ref) => {
+    const userId = useStoreWithDiscussion((state) => state.discuss.userId);
+    const discussionId = discussion.id;
+    const setReplyToItem = useStoreWithDiscussion(
+      (state) => state.discuss.setReplyToItem,
+    );
+    const setEditingItem = useStoreWithDiscussion(
+      (state) => state.discuss.setEditingItem,
+    );
+    const setItemToDelete = useStoreWithDiscussion(
+      (state) => state.discuss.setItemToDelete,
+    );
+
+    const handleReply = () => {
+      if (isRootComment) {
+        setReplyToItem({discussionId});
+      } else {
+        setReplyToItem({discussionId, commentId: comment.id});
+      }
+    };
+
+    const handleEdit = () => {
+      if (isRootComment) {
+        setEditingItem({discussionId});
+      } else {
+        setEditingItem({discussionId, commentId: comment.id});
+      }
+    };
+
+    const handleDelete = () => {
+      if (isRootComment) {
+        setItemToDelete({discussionId, itemType: 'Discussion'});
+      } else {
+        setItemToDelete({
+          discussionId,
+          commentId: comment.id,
+          itemType: 'Comment',
+        });
+      }
+    };
+
+    return (
+      <TooltipProvider>
+        <div ref={ref} className={cn('flex flex-col gap-2', className)}>
+          {children}
+          <div className="mt-1 flex justify-end gap-1 text-xs">
+            <Tooltip>
+              <TooltipTrigger asChild>
+                <Button variant="ghost" size="xs" onClick={handleReply}>
+                  <MessageSquareReply className="h-3 w-3" />
+                </Button>
+              </TooltipTrigger>
+              <TooltipContent>
+                <p>Reply</p>
+              </TooltipContent>
+            </Tooltip>
+            {comment.userId === userId && (
+              <>
+                <Tooltip>
+                  <TooltipTrigger asChild>
+                    <Button variant="ghost" size="xs" onClick={handleEdit}>
+                      <Edit className="h-3 w-3" />
+                    </Button>
+                  </TooltipTrigger>
+                  <TooltipContent>
+                    <p>Edit</p>
+                  </TooltipContent>
+                </Tooltip>
+                <Tooltip>
+                  <TooltipTrigger asChild>
+                    <Button variant="ghost" size="xs" onClick={handleDelete}>
+                      <Trash2 className="h-3 w-3" />
+                    </Button>
+                  </TooltipTrigger>
+                  <TooltipContent>
+                    <p>Delete</p>
+                  </TooltipContent>
+                </Tooltip>
+              </>
+            )}
+          </div>
+        </div>
+      </TooltipProvider>
+    );
+  },
+);
+CommentItem.displayName = 'CommentItem';
---FILE---
@@ -0,0 +1,51 @@
+import {Button} from '@sqlrooms/ui';
+import {
+  Dialog,
+  DialogContent,
+  DialogHeader,
+  DialogFooter,
+  DialogTitle,
+  DialogDescription,
+} from '@sqlrooms/ui';
+
+export type DeleteConfirmDialogProps = {
+  open: boolean;
+  onOpenChange: (open: boolean) => void;
+  onConfirm: () => void;
+  itemType: string;
+};
+
+export const DeleteConfirmDialog = ({
+  open,
+  onOpenChange,
+  onConfirm,
+  itemType,
+}: DeleteConfirmDialogProps) => {
+  return (
+    <Dialog open={open} onOpenChange={onOpenChange}>
+      <DialogContent>
+        <DialogHeader>
+          <DialogTitle>Delete {itemType}</DialogTitle>
+          <DialogDescription>
+            Are you sure you want to delete this {itemType.toLowerCase()}? This
+            action cannot be undone.
+          </DialogDescription>
+        </DialogHeader>
+        <DialogFooter>
+          <Button variant="outline" onClick={() => onOpenChange(false)}>
+            Cancel
+          </Button>
+          <Button
+            variant="destructive"
+            onClick={() => {
+              onConfirm();
+              onOpenChange(false);
+            }}
+          >
+            Delete
+          </Button>
+        </DialogFooter>
+      </DialogContent>
+    </Dialog>
+  );
+};
---FILE---
@@ -0,0 +1,51 @@
+import {cn} from '@sqlrooms/ui';
+import React, {ComponentPropsWithRef, forwardRef, ReactNode} from 'react';
+import {useStoreWithDiscussion, type Discussion} from '../DiscussSlice';
+import {CommentItemProps, defaultRenderComment} from './CommentItem';
+
+export type DiscussionItemProps = ComponentPropsWithRef<'div'> & {
+  discussion: Discussion;
+  className?: string;
+  renderComment?: (props: CommentItemProps) => ReactNode;
+};
+
+export const DiscussionItem = forwardRef<HTMLDivElement, DiscussionItemProps>(
+  ({discussion, className, renderComment = defaultRenderComment}, ref) => {
+    const setHighlightedDiscussionId = useStoreWithDiscussion(
+      (state) => state.discuss.setHighlightedDiscussionId,
+    );
+
+    return (
+      <div
+        ref={ref}
+        className={cn(
+          'flex flex-col gap-4 rounded border p-2 shadow-md',
+          'transition-all duration-200 hover:border-blue-300',
+          className,
+        )}
+        onClick={() => {
+          setHighlightedDiscussionId(discussion.id);
+        }}
+      >
+        {/* Root comment (the discussion itself) */}
+        {renderComment({
+          discussion,
+          comment: discussion.rootComment,
+          isRootComment: true,
+        })}
+
+        {/* Replies */}
+        {discussion.comments.length > 0 && (
+          <div className="border-muted ml-6 flex flex-col gap-4 border-l-2 pl-4">
+            {discussion.comments.map((comment) => (
+              <React.Fragment key={comment.id}>
+                {renderComment({discussion, comment, isRootComment: false})}
+              </React.Fragment>
+            ))}
+          </div>
+        )}
+      </div>
+    );
+  },
+);
+DiscussionItem.displayName = 'DiscussionItem';
---FILE---
@@ -0,0 +1,88 @@
+import {Button, cn, Textarea} from '@sqlrooms/ui';
+import {SendHorizonalIcon} from 'lucide-react';
+import {
+  ComponentPropsWithoutRef,
+  forwardRef,
+  useEffect,
+  useRef,
+  useState,
+} from 'react';
+
+export type EditCommentFormProps = Omit<
+  ComponentPropsWithoutRef<'div'>,
+  'onSubmit'
+> & {
+  onSubmit: (text: string) => void;
+  initialText?: string;
+  submitLabel?: string;
+  onCancel?: () => void;
+};
+
+export const EditCommentForm = forwardRef<HTMLDivElement, EditCommentFormProps>(
+  (
+    {
+      onSubmit,
+      initialText = '',
+      submitLabel = 'Post',
+      onCancel,
+      className,
+      ...props
+    },
+    ref,
+  ) => {
+    const [text, setText] = useState(initialText);
+    const textareaRef = useRef<HTMLTextAreaElement>(null);
+
+    // Update text state when initialText changes
+    useEffect(() => {
+      setText(initialText);
+    }, [initialText]);
+
+    // Focus textarea when mounted
+    useEffect(() => {
+      textareaRef.current?.focus();
+    }, []);
+
+    const handleSubmit = () => {
+      if (!text.trim()) return;
+      onSubmit(text);
+      setText('');
+    };
+
+    return (
+      <div
+        ref={ref}
+        className={cn('mt-2 flex flex-col gap-2', className)}
+        {...props}
+      >
+        <Textarea
+          ref={textareaRef}
+          className="min-h-[60px]"
+          value={text}
+          onChange={(e) => setText(e.target.value)}
+          onKeyDown={(e) => {
+            if (e.key === 'Enter' && !e.shiftKey) {
+              e.preventDefault();
+              handleSubmit();
+            } else if (e.key === 'Escape' && onCancel) {
+              e.preventDefault();
+              onCancel();
+            }
+          }}
+        />
+        <div className="flex items-center gap-2 self-end">
+          {onCancel && (
+            <Button variant="ghost" size="xs" onClick={onCancel}>
+              Cancel
+            </Button>
+          )}
+          <Button onClick={handleSubmit} variant="outline" size="xs">
+            <SendHorizonalIcon className="h-4 w-4" />
+            {submitLabel}
+          </Button>
+        </div>
+      </div>
+    );
+  },
+);
+EditCommentForm.displayName = 'EditCommentForm';
---FILE---
@@ -0,0 +1,20 @@
+/**
+ * {@include ../README.md}
+ * @packageDocumentation
+ */
+
+export {DiscussionList} from './DiscussionList';
+export {
+  Comment,
+  createDefaultDiscussConfig,
+  createDiscussSlice,
+  Discussion,
+  DiscussSliceConfig,
+  useStoreWithDiscussion,
+  type DiscussSliceState,
+  type ProjectStateWithDiscussion,
+} from './DiscussSlice';
+
+export {CommentItem} from './components/CommentItem';
+export {DeleteConfirmDialog} from './components/DeleteConfirmDialog';
+export {DiscussionItem} from './components/DiscussionItem';
---FILE---
@@ -0,0 +1,8 @@
+{
+  "extends": "@sqlrooms/typescript-config/react-library.json",
+  "compilerOptions": {
+    "outDir": "dist"
+  },
+  "include": ["src"],
+  "exclude": ["node_modules", "dist"]
+}
---FILE---
@@ -0,0 +1,3 @@
+import config from '@sqlrooms/typedoc-config';
+
+export default config(import.meta.url);
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,8 +1,7 @@
 {
   "name": "@sqlrooms/dropzone",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -35,6 +34,6 @@
   "dependencies": {
     "@sqlrooms/ui": "workspace:*",
     "lucide-react": "^0.474.0",
-    "react-dropzone": "^14.3.5"
+    "react-dropzone": "^14.3.8"
   }
 }
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -0,0 +1,242 @@
+# Query Cancellation in DuckDbConnector
+
+The DuckDbConnector now supports query cancellation through a unified `QueryHandle` interface with full composability support. All query methods (`execute`, `query`, `queryJson`) now return a `QueryHandle` that provides immediate access to cancellation functionality and signal composability.
+
+## QueryHandle Interface
+
+```typescript
+interface QueryOptions {
+  signal?: AbortSignal; // Optional external abort signal
+}
+
+interface QueryHandle<T = any> {
+  result: Promise<T>; // Promise that resolves with query results
+  cancel: () => Promise<void>; // Method to cancel the query
+  signal: AbortSignal; // Read-only access to the abort signal for composability
+}
+```
+
+## Usage Examples
+
+### Basic Query with Cancellation
+
+```typescript
+import {WasmDuckDbConnector} from './connectors/WasmDuckDbConnector';
+
+const connector = new WasmDuckDbConnector();
+await connector.initialize();
+
+// Start a query and get immediate access to cancellation
+const queryHandle = connector.query('SELECT * FROM large_table');
+console.log('Query started');
+
+// Cancel the query if needed (e.g., user clicks cancel button)
+setTimeout(() => {
+  queryHandle.cancel();
+}, 5000);
+
+try {
+  const result = await queryHandle.result;
+  console.log('Query completed:', result.numRows);
+} catch (error) {
+  console.log('Query was cancelled or failed:', error.message);
+}
+```
+
+### Composable Cancellation - Multiple Queries with Shared Controller
+
+```typescript
+// Create a master abort controller for a series of operations
+const masterController = new AbortController();
+
+// Start multiple queries that can all be cancelled together
+const query1 = connector.query('SELECT COUNT(*) FROM table1', {
+  signal: masterController.signal,
+});
+const query2 = connector.query('SELECT AVG(price) FROM products', {
+  signal: masterController.signal,
+});
+const query3 = connector.queryJson('SELECT * FROM users LIMIT 100', {
+  signal: masterController.signal,
+});
+
+// Cancel all queries at once
+setTimeout(() => {
+  console.log('Cancelling all queries...');
+  masterController.abort(); // This cancels all three queries
+}, 3000);
+
+try {
+  const results = await Promise.allSettled([
+    query1.result,
+    query2.result,
+    query3.result,
+  ]);
+
+  results.forEach((result, index) => {
+    if (result.status === 'fulfilled') {
+      console.log(`Query ${index + 1} completed`);
+    } else {
+      console.log(`Query ${index + 1} failed:`, result.reason.message);
+    }
+  });
+} catch (error) {
+  console.log('Error in query execution:', error.message);
+}
+```
+
+### Integration with Other Cancellable Operations
+
+```typescript
+// Create a shared abort controller for the entire operation
+const operationController = new AbortController();
+
+async function performComplexOperation() {
+  try {
+    // Step 1: Run a query
+    const queryHandle = connector.query(
+      'SELECT id, data FROM source_table WHERE condition = ?',
+      {signal: operationController.signal},
+    );
+
+    const queryResult = await queryHandle.result;
+
+    // Step 2: Make HTTP requests using the same signal
+    const response = await fetch('/api/process-data', {
+      method: 'POST',
+      body: JSON.stringify(queryResult),
+      signal: operationController.signal, // Same signal!
+    });
+
+    // Step 3: Another query with the same cancellation
+    const finalQuery = connector.execute(
+      'INSERT INTO results SELECT * FROM processed_data',
+      {signal: operationController.signal},
+    );
+
+    await finalQuery.result;
+    console.log('Complex operation completed');
+  } catch (error) {
+    if (error.name === 'AbortError') {
+      console.log('Operation was cancelled');
+    } else {
+      console.log('Operation failed:', error.message);
+    }
+  }
+}
+
+// Start the operation
+performComplexOperation();
+
+// Cancel the entire operation (queries + HTTP requests) after 10 seconds
+setTimeout(() => {
+  operationController.abort();
+}, 10000);
+```
+
+### Advanced Signal Composition
+
+```typescript
+// Create timeout-based cancellation
+function createTimeoutSignal(ms: number): AbortSignal {
+  const controller = new AbortController();
+  setTimeout(() => controller.abort(), ms);
+  return controller.signal;
+}
+
+// Combine multiple signals
+function combineSignals(...signals: AbortSignal[]): AbortSignal {
+  const controller = new AbortController();
+
+  signals.forEach((signal) => {
+    if (signal.aborted) {
+      controller.abort();
+    } else {
+      signal.addEventListener('abort', () => controller.abort());
+    }
+  });
+
+  return controller.signal;
+}
+
+// Usage: Query with both user cancellation and timeout
+const userController = new AbortController();
+const timeoutSignal = createTimeoutSignal(30000); // 30 second timeout
+const combinedSignal = combineSignals(userController.signal, timeoutSignal);
+
+const queryHandle = connector.query('SELECT * FROM very_large_table', {
+  signal: combinedSignal,
+});
+
+// User can still cancel manually
+document.getElementById('cancel-btn').onclick = () => {
+  userController.abort();
+};
+
+try {
+  const result = await queryHandle.result;
+  console.log('Query completed within timeout');
+} catch (error) {
+  console.log('Query cancelled or timed out:', error.message);
+}
+```
+
+### Listening to Cancellation Events
+
+```typescript
+const queryHandle = connector.query('SELECT * FROM table');
+
+// Listen for cancellation
+queryHandle.signal.addEventListener('abort', () => {
+  console.log('Query was cancelled');
+  // Update UI, clean up resources, etc.
+});
+
+// Check if already cancelled
+if (queryHandle.signal.aborted) {
+  console.log('Query was already cancelled');
+}
+
+// Cancel after some condition
+if (someCondition) {
+  await queryHandle.cancel();
+}
+```
+
+## Migration from Old API
+
+### Before (Old API)
+
+```typescript
+const {data, qid} = await connector.query('SELECT * FROM table');
+console.log('Query ID:', qid);
+console.log('Results:', data.numRows);
+```
+
+### After (New API)
+
+```typescript
+// Simple usage (no external signal)
+const queryHandle = connector.query('SELECT * FROM table');
+console.log('Query started');
+const data = await queryHandle.result;
+console.log('Results:', data.numRows);
+
+// With external cancellation control
+const controller = new AbortController();
+const queryHandle = connector.query('SELECT * FROM table', {
+  signal: controller.signal,
+});
+// controller.abort() to cancel
+const data = await queryHandle.result;
+```
+
+## Implementation Notes
+
+- **Hybrid Approach**: Combines the simplicity of `.cancel()` with the composability of `AbortSignal`
+- **Optional External Control**: Pass your own `AbortSignal` for coordinated cancellation across multiple operations
+- **Automatic Internal Management**: If no signal is provided, one is created internally
+- **Signal Chaining**: External signals are chained to internal controllers for proper cleanup
+- **Web Standards Compliant**: Uses standard `AbortController`/`AbortSignal` APIs
+- **Composable**: Signals can be shared across queries, HTTP requests, and other cancellable operations
+- **Event-Driven**: Listen for abort events to update UI or perform cleanup
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/duckdb",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,20 +18,22 @@
     "access": "public"
   },
   "dependencies": {
-    "@duckdb/duckdb-wasm": "1.29.0",
+    "@duckdb/duckdb-wasm": "1.29.1-dev204.0",
     "@sqlrooms/project": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "apache-arrow": "^18.1.0",
     "fast-deep-equal": "^3.1.3",
     "immer": "^10.1.1",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "devDependencies": {
     "@sqlrooms/project-config": "workspace:*",
-    "@types/jest": "^29.5.12",
+    "@types/jest": "^29.5.14",
     "jest": "^29.7.0",
-    "ts-jest": "^29.1.2"
+    "ts-jest": "^29.3.4"
+  },
+  "peerDependencies": {
+    "apache-arrow": "17.0.0"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -4,20 +4,34 @@ import {
   useBaseProjectStore,
 } from '@sqlrooms/project';
 import * as arrow from 'apache-arrow';
-import {produce} from 'immer';
 import deepEquals from 'fast-deep-equal';
+import {produce} from 'immer';
 import {z} from 'zod';
 import {StateCreator} from 'zustand';
-import {DuckDbConnector} from './connectors/DuckDbConnector';
+import {DuckDbConnector, QueryHandle} from './connectors/DuckDbConnector';
 import {WasmDuckDbConnector} from './connectors/WasmDuckDbConnector';
-import {getColValAsNumber} from './duckdb-utils';
-import {DataTable, TableColumn} from './types';
+import {
+  escapeId,
+  escapeVal,
+  getColValAsNumber,
+  isQualifiedTableName,
+  makeQualifiedTableName,
+  QualifiedTableName,
+  splitSqlStatements,
+} from './duckdb-utils';
+import {createDbSchemaTrees as createDbSchemaTrees} from './schemaTree';
+import {DataTable, TableColumn, DbSchemaNode} from './types';
 
 export const DuckDbSliceConfig = z.object({
   // nothing yet
 });
 export type DuckDbSliceConfig = z.infer<typeof DuckDbSliceConfig>;
 
+export type SchemaAndDatabase = {
+  schema?: string;
+  database?: string;
+};
+
 export function createDefaultDuckDbConfig(): DuckDbSliceConfig {
   return {
     // nothing yet
@@ -33,10 +47,34 @@ export type DuckDbSliceState = {
      * The DuckDB connector instance
      */
     connector: DuckDbConnector;
+    /**
+     * @deprecated We shouldn't limit the schema to a single one.
+     */
     schema: string;
 
+    currentSchema: string | undefined;
+    currentDatabase: string | undefined;
+
+    /**
+     * Cache of refreshed table schemas
+     */
     tables: DataTable[];
+    /**
+     * Cache of row counts for tables
+     */
     tableRowCounts: {[tableName: string]: number};
+    /**
+     * Cache of schema trees for tables
+     */
+    schemaTrees?: DbSchemaNode[];
+    /**
+     * Cache of currently running query handles
+     */
+    queryCache: {[key: string]: QueryHandle};
+    /**
+     * Whether the table schemas are being refreshed
+     */
+    isRefreshingTableSchemas: boolean;
 
     /**
      * Set a new DuckDB connector
@@ -60,12 +98,41 @@ export type DuckDbSliceState = {
      * @returns A promise that resolves to the table that was added.
      */
     addTable(
-      tableName: string,
+      tableName: string | QualifiedTableName,
       data: arrow.Table | Record<string, unknown>[],
     ): Promise<DataTable>;
+
+    /**
+     * Load the schemas of the tables in the database.
+     */
+    loadTableSchemas(
+      filter?: SchemaAndDatabase & {table?: string},
+    ): Promise<DataTable[]>;
+
+    /**
+     * @deprecated Use findTableByName instead
+     */
     getTable(tableName: string): DataTable | undefined;
-    setTableRowCount(tableName: string, rowCount: number): void;
-    findTableByName(tableName: string): DataTable | undefined;
+
+    /**
+     * @internal Avoid using this directly, it's for internal use.
+     */
+    setTableRowCount(
+      tableName: string | QualifiedTableName,
+      rowCount: number,
+    ): void;
+
+    /**
+     * Find a table by name in the last refreshed table schemas.
+     * If no schema or database is provided, the table will be found in the current schema
+     * and database (from last table schemas refresh).
+     * @param tableName - The name of the table to find or a qualified table name.
+     * @returns The table or undefined if not found.
+     */
+    findTableByName(
+      tableName: string | QualifiedTableName,
+    ): DataTable | undefined;
+
     /**
      * Refresh table schemas from the database.
      * @returns A promise that resolves to the updated tables.
@@ -77,40 +144,55 @@ export type DuckDbSliceState = {
     getConnector: () => Promise<DuckDbConnector>;
 
     /**
-     * Get the tables in the database
-     *
-     * @param schema - The schema to get the tables from. Defaults to 'main'. Pass '*' to get all tables.
-     * @returns The tables in the database.
+     * @deprecated Use .loadTableRowCount() instead
      */
-    getTables: (schema?: string) => Promise<string[]>;
+    getTableRowCount: (table: string, schema?: string) => Promise<number>;
+
+    /**
+     * Load the row count of a table
+     */
+    loadTableRowCount: (
+      tableName: string | QualifiedTableName,
+    ) => Promise<number>;
 
     /**
-     * Get the row count of a table
+     * Execute a query with query handle (not result) caching and deduplication
+     * @param query - The SQL query to execute
+     * @returns The QueryHandle for the query or null if disabled
      */
-    getTableRowCount: (tableName: string, schema?: string) => Promise<number>;
+    executeSql: (query: string) => Promise<QueryHandle | null>;
 
     /**
-     * Get the schema of a table
+     * @deprecated Use .tables or .loadTableSchemas() instead
      */
-    getTableSchema: (tableName: string, schema?: string) => Promise<DataTable>;
+    getTables: (schema?: string) => Promise<string[]>;
 
     /**
-     * Get the schemas of all tables in the database.
-     *
-     * @param schema - The schema to get the tables from. Defaults to 'main'. Pass '*' to get all schemas.
-     * @returns The schemas of all tables in the database.
+     * @deprecated Use .loadTableSchemas() instead
+     */
+    getTableSchema: (
+      tableName: string,
+      schema?: string,
+    ) => Promise<DataTable | undefined>;
+
+    /**
+     * @deprecated Use .tables or .loadTableSchemas() instead
      */
     getTableSchemas: (schema?: string) => Promise<DataTable[]>;
 
     /**
      * Check if a table exists
      */
-    checkTableExists: (tableName: string, schema?: string) => Promise<boolean>;
+    checkTableExists: (
+      tableName: string | QualifiedTableName,
+    ) => Promise<boolean>;
 
     /**
-     * Drop a table
+     * Delete a table with optional schema and database
+     * @param tableName - The name of the table to delete
+     * @param options - Optional parameters including schema and database
      */
-    dropTable: (tableName: string) => Promise<void>;
+    dropTable: (tableName: string | QualifiedTableName) => Promise<void>;
 
     /**
      * Create a table from a query.
@@ -119,9 +201,37 @@ export type DuckDbSliceState = {
      * @returns The table that was created.
      */
     createTableFromQuery: (
-      tableName: string,
+      tableName: string | QualifiedTableName,
       query: string,
-    ) => Promise<{tableName: string; rowCount: number}>;
+    ) => Promise<{tableName: string | QualifiedTableName; rowCount: number}>;
+
+    /**
+     * Parse a SQL SELECT statement to JSON
+     * @param sql - The SQL SELECT statement to parse.
+     * @returns A promise that resolves to the parsed JSON.
+     */
+    sqlSelectToJson: (sql: string) => Promise<
+      | {
+          error: true;
+          error_type: string;
+          error_message: string;
+          error_subtype: string;
+          position: string;
+        }
+      | {
+          error: false;
+          statements: {
+            node: {
+              from_table: {
+                alias: string;
+                show_type: string;
+                table_name: string;
+              };
+              select_list: Record<string, unknown>[];
+            };
+          }[];
+        }
+    >;
   };
 };
 
@@ -137,9 +247,14 @@ export function createDuckDbSlice({
     return {
       db: {
         connector, // Will be initialized during init
-        schema: 'main',
+        schema: 'main', // TODO: remove schema, we should not limit the schema to a single one.
+        currentSchema: undefined,
+        currentDatabase: undefined,
+        isRefreshingTableSchemas: false,
         tables: [],
         tableRowCounts: {},
+        schemaTree: undefined,
+        queryCache: {},
 
         setConnector: (connector: DuckDbConnector) => {
           set(
@@ -152,10 +267,10 @@ export function createDuckDbSlice({
 
         initialize: async () => {
           await get().db.connector.initialize();
+          await get().db.refreshTableSchemas();
         },
 
         getConnector: async () => {
-          await get().db.initialize();
           return get().db.connector;
         },
 
@@ -169,141 +284,294 @@ export function createDuckDbSlice({
           }
         },
 
-        async createTableFromQuery(tableName: string, query: string) {
+        async createTableFromQuery(
+          tableName: string | QualifiedTableName,
+          query: string,
+        ) {
+          const qualifiedName = isQualifiedTableName(tableName)
+            ? tableName
+            : makeQualifiedTableName({table: tableName});
+
           const connector = await get().db.getConnector();
+
+          const statements = splitSqlStatements(query);
+          if (statements.length !== 1) {
+            throw new Error('Query must contain exactly one statement');
+          }
+          const statement = statements[0] as string;
+          const parsedQuery = await get().db.sqlSelectToJson(statement);
+          if (parsedQuery.error) {
+            throw new Error('Query is not a valid SELECT statement');
+          }
+
           const rowCount = getColValAsNumber(
             await connector.query(
-              `CREATE OR REPLACE TABLE main.${tableName} AS (
-              ${query}
+              `CREATE OR REPLACE TABLE ${qualifiedName} AS (
+              ${statements[0]}
             )`,
-            ),
+            ).result,
           );
           return {tableName, rowCount};
         },
 
-        async getTables(schema = 'main'): Promise<string[]> {
-          const connector = await get().db.getConnector();
-          const tablesResults = await connector.query(
-            `SELECT * FROM information_schema.tables 
-           ${schema === '*' ? '' : `WHERE table_schema = '${schema}'`}
-           ORDER BY table_name`,
-          );
-          const tableNames: string[] = [];
-          for (let i = 0; i < tablesResults.numRows; i++) {
-            tableNames.push(tablesResults.getChild('table_name')?.get(i));
-          }
-          return tableNames;
+        /**
+         * @deprecated Use .tables or .loadTableSchemas() instead
+         */
+        async getTables(schema) {
+          const tableSchemas = await get().db.loadTableSchemas({schema});
+          return tableSchemas.map((t) => t.table.table);
         },
 
-        async getTableSchema(
-          tableName: string,
-          schema = 'main',
-        ): Promise<DataTable> {
-          const connector = await get().db.getConnector();
-          const describeResults = await connector.query(
-            `DESCRIBE ${schema}.${tableName}`,
-          );
-          const columnNames = describeResults.getChild('column_name');
-          const columnTypes = describeResults.getChild('column_type');
-          const columns: TableColumn[] = [];
-          for (let di = 0; di < describeResults.numRows; di++) {
-            const columnName = columnNames?.get(di);
-            const columnType = columnTypes?.get(di);
-            columns.push({name: columnName, type: columnType});
-          }
-          return {
-            tableName,
-            columns,
-          };
+        /**
+         * @deprecated Use .loadTableSchemas() instead
+         */
+        async getTableSchema(tableName: string, schema = 'main') {
+          const newLocal = await get().db.loadTableSchemas({
+            schema,
+            table: tableName,
+          });
+          return newLocal[0];
         },
 
-        async getTableRowCount(
-          tableName: string,
-          schema = 'main',
-        ): Promise<number> {
+        /**
+         * @deprecated Use .loadTableRowCount() instead
+         */
+        async getTableRowCount(table, schema = 'main') {
+          return get().db.loadTableRowCount({table, schema});
+        },
+
+        async loadTableRowCount(tableName: string | QualifiedTableName) {
+          const {schema, database, table} =
+            typeof tableName === 'string'
+              ? {table: tableName}
+              : tableName || {};
           const connector = await get().db.getConnector();
           const result = await connector.query(
-            `SELECT COUNT(*) FROM ${schema}.${tableName}`,
-          );
+            `SELECT COUNT(*) FROM ${makeQualifiedTableName({
+              schema,
+              database,
+              table,
+            })}`,
+          ).result;
           return getColValAsNumber(result);
         },
 
-        async getTableSchemas(schema = 'main'): Promise<DataTable[]> {
-          const tableNames = await get().db.getTables(schema);
-          const tablesInfo: DataTable[] = [];
-          for (const tableName of tableNames) {
-            tablesInfo.push(await get().db.getTableSchema(tableName, schema));
+        /**
+         * @deprecated Use .loadTableSchemas() instead
+         */
+        async getTableSchemas(schema) {
+          return await get().db.loadTableSchemas({schema});
+        },
+
+        async loadTableSchemas(
+          filter?: SchemaAndDatabase & {table?: string},
+        ): Promise<DataTable[]> {
+          const {schema, database, table} = filter || {};
+          const describeResults = await connector.query(
+            `FROM (DESCRIBE)
+             SELECT 
+                database, schema,
+                name, column_names, column_types
+            ${
+              schema || database || table
+                ? `WHERE ${[
+                    schema ? `schema = '${escapeId(schema)}'` : '',
+                    database ? `database = '${escapeId(database)}'` : '',
+                    table ? `name = '${escapeId(table)}'` : '',
+                  ]
+                    .filter(Boolean)
+                    .join(' AND ')}`
+                : ''
+            }`,
+          ).result;
+
+          const newTables: DataTable[] = [];
+          for (let i = 0; i < describeResults.numRows; i++) {
+            const database = describeResults.getChild('database')?.get(i);
+            const schema = describeResults.getChild('schema')?.get(i);
+            const table = describeResults.getChild('name')?.get(i);
+            const columnNames = describeResults
+              .getChild('column_names')
+              ?.get(i);
+            const columnTypes = describeResults
+              .getChild('column_types')
+              ?.get(i);
+            const columns: TableColumn[] = [];
+            for (let di = 0; di < columnNames.length; di++) {
+              columns.push({
+                name: columnNames.get(di),
+                type: columnTypes.get(di),
+              });
+            }
+            newTables.push({
+              table: makeQualifiedTableName({database, schema, table}),
+              database,
+              schema,
+              tableName: table,
+              columns,
+            });
           }
-          return tablesInfo;
+          return newTables;
         },
 
-        async checkTableExists(
-          tableName: string,
-          schema = 'main',
-        ): Promise<boolean> {
-          const connector = await get().db.getConnector();
-          const res = await connector.query(
-            `SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = '${schema}' AND table_name = '${tableName}'`,
-          );
-          return getColValAsNumber(res) > 0;
+        async checkTableExists(tableName: string | QualifiedTableName) {
+          const qualifiedName = isQualifiedTableName(tableName)
+            ? tableName
+            : makeQualifiedTableName({table: tableName});
+          const table = (await get().db.loadTableSchemas(qualifiedName))[0];
+          if (!table) {
+            return false;
+          }
+          return true;
         },
 
-        async dropTable(tableName: string): Promise<void> {
+        async dropTable(tableName): Promise<void> {
           const connector = await get().db.getConnector();
-          await connector.query(`DROP TABLE IF EXISTS ${tableName};`);
+          const qualifiedTable = isQualifiedTableName(tableName)
+            ? tableName
+            : makeQualifiedTableName({table: tableName});
+          await connector.query(`DROP TABLE IF EXISTS ${qualifiedTable};`)
+            .result;
+          await get().db.refreshTableSchemas();
         },
 
         async addTable(tableName, data) {
-          const {tables} = get().db;
-          const table = tables.find((t) => t.tableName === tableName);
-          if (table) {
-            return table;
-          }
+          const qualifiedName = isQualifiedTableName(tableName)
+            ? tableName
+            : makeQualifiedTableName({table: tableName});
 
           const {db} = get();
           if (data instanceof arrow.Table) {
-            await db.connector.loadArrow(data, tableName);
+            // TODO: make sure the table is replaced
+            await db.connector.loadArrow(data, qualifiedName.toString());
           } else {
-            await db.connector.loadObjects(data, tableName);
+            await db.connector.loadObjects(data, qualifiedName.toString(), {
+              replace: true,
+            });
+          }
+          const newTable = (await db.loadTableSchemas(qualifiedName))[0];
+          if (!newTable) {
+            throw new Error('Failed to add table');
           }
-          const newTable = await db.getTableSchema(tableName);
-
           set((state) =>
             produce(state, (draft) => {
               draft.db.tables.push(newTable);
             }),
           );
+          await get().db.refreshTableSchemas();
           return newTable;
         },
 
-        setTableRowCount: (tableName, rowCount) =>
+        async setTableRowCount(tableName, rowCount) {
+          const qualifiedName = isQualifiedTableName(tableName)
+            ? tableName
+            : makeQualifiedTableName({table: tableName});
           set((state) =>
             produce(state, (draft) => {
-              draft.db.tableRowCounts[tableName] = rowCount;
+              draft.db.tableRowCounts[qualifiedName.toString()] = rowCount;
             }),
-          ),
+          );
+        },
 
         getTable(tableName) {
-          return get().db.tables.find((t) => t.tableName === tableName);
+          return get().db.findTableByName(tableName);
         },
 
-        findTableByName(tableName: string) {
-          return get().db.tables.find((t) => t.tableName === tableName);
+        findTableByName(tableName: string | QualifiedTableName) {
+          const {table, schema, database} = {
+            schema: get().db.currentSchema,
+            database: get().db.currentDatabase,
+            ...(typeof tableName === 'string' ? {table: tableName} : tableName),
+          };
+          return get().db.tables.find(
+            (t) =>
+              t.table.table === table &&
+              (!schema || t.table.schema === schema) &&
+              (!database || t.table.database === database),
+          );
         },
 
         async refreshTableSchemas(): Promise<DataTable[]> {
-          const newTables = await get().db.getTableSchemas();
-          const currentTables = get().db.tables;
-
-          // Only update if there's an actual change in the schemas
-          if (!deepEquals(newTables, currentTables)) {
+          set((state) =>
+            produce(state, (draft) => {
+              draft.db.isRefreshingTableSchemas = true;
+            }),
+          );
+          try {
+            const connector = await get().db.getConnector();
+            const result = await connector.query(
+              `SELECT current_schema() AS schema, current_database() AS database`,
+            ).result;
             set((state) =>
               produce(state, (draft) => {
-                draft.db.tables = newTables;
+                draft.db.currentSchema = result.getChild('schema')?.get(0);
+                draft.db.currentDatabase = result.getChild('database')?.get(0);
+              }),
+            );
+            const newTables = await get().db.loadTableSchemas();
+            // Only update if there's an actual change in the schemas
+            if (!deepEquals(newTables, get().db.tables)) {
+              set((state) =>
+                produce(state, (draft) => {
+                  draft.db.tables = newTables;
+                  draft.db.schemaTrees = createDbSchemaTrees(newTables);
+                }),
+              );
+            }
+            return newTables;
+          } catch (err) {
+            get().project.captureException(err);
+            return [];
+          } finally {
+            set((state) =>
+              produce(state, (draft) => {
+                draft.db.isRefreshingTableSchemas = false;
               }),
             );
           }
-          return newTables;
+        },
+
+        async sqlSelectToJson(sql: string) {
+          const connector = await get().db.getConnector();
+          const parsedQuery = (
+            await connector.query(
+              `SELECT json_serialize_sql(${escapeVal(sql)})`,
+            ).result
+          )
+            .getChildAt(0)
+            ?.get(0);
+          return JSON.parse(parsedQuery);
+        },
+
+        async executeSql(query: string): Promise<QueryHandle | null> {
+          // Create a unique key for this query
+          const queryKey = `${query}`;
+          const connector = await get().db.getConnector();
+
+          // Check if we already have a cached query for this key
+          const existingQuery = get().db.queryCache[queryKey];
+          if (existingQuery) {
+            return existingQuery;
+          }
+
+          const queryHandle = connector.query(query);
+          // Cache the query handle immediately
+          set((state) =>
+            produce(state, (draft) => {
+              draft.db.queryCache[queryKey] = queryHandle;
+            }),
+          );
+
+          queryHandle.result.finally(() => {
+            // remove from cache after completion
+            set((state) =>
+              produce(state, (draft) => {
+                delete draft.db.queryCache[queryKey];
+              }),
+            );
+          });
+
+          return queryHandle;
         },
       },
     };
---FILE---
@@ -4,16 +4,17 @@ import {
   StandardLoadOptions,
 } from '@sqlrooms/project-config';
 import * as arrow from 'apache-arrow';
-import {DuckDbConnector} from './DuckDbConnector';
+import {TypeMap} from 'apache-arrow';
+import {DuckDbConnector, QueryHandle, QueryOptions} from './DuckDbConnector';
 import {load, loadObjects, loadSpatial} from './load/load';
 import {createTypedRowAccessor} from '../typedRowAccessor';
-import {TypeMap} from 'apache-arrow';
 
-export class BaseDuckDbConnector implements DuckDbConnector {
+export abstract class BaseDuckDbConnector implements DuckDbConnector {
   protected dbPath: string;
   protected initializationQuery: string;
   protected initialized = false;
   protected initializing: Promise<void> | null = null;
+  protected activeQueries = new Map<string, AbortController>();
 
   constructor({
     initializationQuery = '',
@@ -46,25 +47,100 @@ export class BaseDuckDbConnector implements DuckDbConnector {
   }
 
   protected async ensureInitialized(): Promise<void> {
-    if (!this.initialized) {
-      await this.initialize();
+    if (!this.initialized && this.initializing) {
+      await this.initializing;
     }
   }
 
-  async execute(query: string): Promise<void> {
-    await this.query(query);
+  /**
+   * Cancel a query by its internal ID
+   * @param queryId Internal query ID to cancel
+   */
+  protected async cancelQueryInternal(queryId: string): Promise<void> {
+    const abortController = this.activeQueries.get(queryId);
+    if (abortController) {
+      abortController.abort();
+      this.activeQueries.delete(queryId);
+    }
+    // Subclasses can override this for additional cleanup
   }
 
-  async query<T extends TypeMap = any>(query: string): Promise<arrow.Table<T>> {
-    // To be implemented by subclasses
-    throw new Error('Not implemented', {cause: query});
+  /**
+   * Abstract method for executing a query with abort signal support.
+   * Subclasses must implement this to handle the actual query execution.
+   */
+  protected abstract executeQueryInternal<T extends TypeMap = any>(
+    query: string,
+    signal: AbortSignal,
+    queryId?: string,
+  ): Promise<arrow.Table<T>>;
+
+  /**
+   * Creates a QueryHandle with common signal handling logic.
+   * This method handles the AbortController setup, signal chaining, and cleanup.
+   */
+  protected createQueryHandleInternal<T>(
+    queryPromiseFactory: (signal: AbortSignal, queryId: string) => Promise<T>,
+    options?: QueryOptions,
+  ): QueryHandle<T> {
+    const abortController = new AbortController();
+    const queryId = this.generateQueryId();
+
+    // If user provided a signal, listen for its abort event
+    if (options?.signal) {
+      const userSignal = options.signal;
+      if (userSignal.aborted) {
+        abortController.abort();
+      } else {
+        userSignal.addEventListener('abort', () => {
+          abortController.abort();
+        });
+      }
+    }
+
+    this.activeQueries.set(queryId, abortController);
+
+    // Execute the query with abort signal support
+    const resultPromise = queryPromiseFactory(abortController.signal, queryId).finally(
+      () => {
+        this.activeQueries.delete(queryId);
+      },
+    );
+
+    return {
+      result: resultPromise,
+      signal: abortController.signal,
+      cancel: async () => {
+        await this.cancelQueryInternal(queryId);
+      },
+    };
+  }
+
+  execute(sql: string, options?: QueryOptions): QueryHandle {
+    return this.createQueryHandleInternal(
+      (signal, queryId) => this.executeQueryInternal(sql, signal, queryId),
+      options,
+    );
+  }
+
+  query<T extends TypeMap = any>(
+    query: string,
+    options?: QueryOptions,
+  ): QueryHandle<arrow.Table<T>> {
+    return this.createQueryHandleInternal(
+      (signal, queryId) => this.executeQueryInternal<T>(query, signal, queryId),
+      options,
+    );
   }
 
-  async queryJson<T = Record<string, any>>(
+  queryJson<T = Record<string, any>>(
     query: string,
-  ): Promise<Iterable<T>> {
-    const arrowTable = await this.query(query);
-    return createTypedRowAccessor({arrowTable});
+    options?: QueryOptions,
+  ): QueryHandle<Iterable<T>> {
+    return this.createQueryHandleInternal(async (signal, queryId) => {
+      const table = await this.executeQueryInternal(query, signal, queryId);
+      return createTypedRowAccessor({arrowTable: table});
+    }, options);
   }
 
   async loadFile(
@@ -77,19 +153,22 @@ export class BaseDuckDbConnector implements DuckDbConnector {
     }
     const fileName = file;
     if (opts && isSpatialLoadFileOptions(opts)) {
-      await this.query(loadSpatial(tableName, fileName, opts));
+      const queryHandle = this.query(loadSpatial(tableName, fileName, opts));
+      await queryHandle.result;
     } else {
-      await this.query(load(opts?.method ?? 'auto', tableName, fileName, opts));
+      const queryHandle = this.query(
+        load(opts?.method ?? 'auto', tableName, fileName, opts),
+      );
+      await queryHandle.result;
     }
   }
 
   async loadArrow(
     file: arrow.Table | Uint8Array,
     tableName: string,
-    opts?: {schema?: string},
-  ) {
-    // To be implemented by subclasses
-    throw new Error('Not implemented', {cause: {file, tableName, opts}});
+    opts?: {schema?: string}
+  ): Promise<void> {
+    throw new Error('Not implemented');
   }
 
   async loadObjects(
@@ -98,6 +177,11 @@ export class BaseDuckDbConnector implements DuckDbConnector {
     opts?: StandardLoadOptions,
   ) {
     await this.ensureInitialized();
-    await this.query(loadObjects(tableName, file, opts));
+    const queryHandle = this.query(loadObjects(tableName, file, opts));
+    await queryHandle.result;
+  }
+
+  protected generateQueryId(): string {
+    return `q_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
   }
 }
---FILE---
@@ -2,6 +2,158 @@ import {LoadFileOptions, StandardLoadOptions} from '@sqlrooms/project-config';
 import * as arrow from 'apache-arrow';
 import {TypeMap} from 'apache-arrow';
 
+/**
+ * Options for query execution
+ */
+export interface QueryOptions {
+  /**
+   * Optional external abort signal for coordinated cancellation.
+   * When provided, the query will be cancelled if this signal is aborted.
+   * This enables powerful composition patterns like cancelling multiple
+   * queries together or integrating with other cancellable operations.
+   */
+  signal?: AbortSignal;
+}
+
+/**
+ * Handle for managing query execution and cancellation
+ *
+ * @example
+ * ```typescript
+ * // Simple usage
+ * const handle = connector.query('SELECT * FROM table');
+ * await handle.result;
+ *
+ * // With cancellation
+ * const handle = connector.query('SELECT * FROM large_table');
+ * setTimeout(() => handle.cancel(), 5000);
+ *
+ * // Composable cancellation
+ * const controller = new AbortController();
+ * const handle1 = connector.query('SELECT * FROM table1', { signal: controller.signal });
+ * const handle2 = connector.query('SELECT * FROM table2', { signal: controller.signal });
+ * controller.abort(); // Cancels both queries
+ * ```
+ */
+export interface QueryHandle<T = any> {
+  /** Promise that resolves with query results */
+  result: Promise<T>;
+
+  /**
+   * Method to cancel the query with optional cleanup.
+   * This provides a clean abstraction over the underlying cancellation mechanism.
+   */
+  cancel: () => Promise<void>;
+
+  /**
+   * Read-only access to the abort signal for composability.
+   *
+   * Key benefits:
+   * - **Event-driven**: Listen for abort events to update UI or perform cleanup
+   * - **Integration**: Use with other Web APIs like fetch() that accept AbortSignal
+   * - **Status checking**: Check if query is already cancelled with signal.aborted
+   *
+   * @example
+   * ```typescript
+   * // Listen for cancellation events
+   * handle.signal.addEventListener('abort', () => {
+   *   console.log('Query cancelled');
+   *   updateUI('Operation cancelled');
+   * });
+   *
+   * // Check cancellation status
+   * if (handle.signal.aborted) {
+   *   console.log('Query was already cancelled');
+   * }
+   *
+   * // Use with other APIs
+   * const response = await fetch('/api/data', { signal: handle.signal });
+   * ```
+   */
+  signal: AbortSignal;
+}
+
+/**
+ * DuckDB connector interface with advanced query cancellation support
+ *
+ * This interface provides a hybrid approach that combines the simplicity of method-based
+ * cancellation with the composability of Web Standards (AbortController/AbortSignal).
+ *
+ * ## Key Benefits of This Design
+ *
+ * ### 🔗 Composability
+ * Cancel multiple queries with a single controller:
+ * ```typescript
+ * const controller = new AbortController();
+ * const query1 = connector.query('SELECT * FROM table1', { signal: controller.signal });
+ * const query2 = connector.query('SELECT * FROM table2', { signal: controller.signal });
+ * controller.abort(); // Cancels both queries
+ * ```
+ *
+ * ### 🌐 Integration with Web APIs
+ * Use the same signal for queries and HTTP requests:
+ * ```typescript
+ * const controller = new AbortController();
+ * const queryHandle = connector.query('SELECT * FROM table', { signal: controller.signal });
+ * const response = await fetch('/api/data', { signal: controller.signal });
+ * // controller.abort() cancels both the query and the HTTP request
+ * ```
+ *
+ * ### 🎛️ Flexibility
+ * Simple usage when you don't need external control, advanced when you do:
+ * ```typescript
+ * // Simple - internal cancellation management
+ * const handle = connector.query('SELECT * FROM table');
+ * handle.cancel();
+ *
+ * // Advanced - external cancellation control
+ * const controller = new AbortController();
+ * const handle = connector.query('SELECT * FROM table', { signal: controller.signal });
+ * controller.abort();
+ * ```
+ *
+ * ### 📡 Event-Driven
+ * React to cancellation events for better UX:
+ * ```typescript
+ * handle.signal.addEventListener('abort', () => {
+ *   showNotification('Query cancelled');
+ *   hideLoadingSpinner();
+ * });
+ * ```
+ *
+ * ### ⏱️ Timeout Support
+ * Built-in timeout capability with manual override:
+ * ```typescript
+ * const timeoutController = new AbortController();
+ * setTimeout(() => timeoutController.abort(), 30000); // 30s timeout
+ *
+ * const handle = connector.query('SELECT * FROM large_table', {
+ *   signal: timeoutController.signal
+ * });
+ *
+ * // User can still cancel manually
+ * cancelButton.onclick = () => timeoutController.abort();
+ * ```
+ *
+ * ### 🏗️ Signal Composition
+ * Combine multiple cancellation sources:
+ * ```typescript
+ * function combineSignals(...signals: AbortSignal[]): AbortSignal {
+ *   const controller = new AbortController();
+ *   signals.forEach(signal => {
+ *     if (signal.aborted) controller.abort();
+ *     else signal.addEventListener('abort', () => controller.abort());
+ *   });
+ *   return controller.signal;
+ * }
+ *
+ * const userSignal = userController.signal;
+ * const timeoutSignal = createTimeoutSignal(30000);
+ * const combinedSignal = combineSignals(userSignal, timeoutSignal);
+ *
+ * const handle = connector.query('SELECT * FROM table', { signal: combinedSignal });
+ * ```
+ */
 export interface DuckDbConnector {
   /**
    * Initialize the connector
@@ -15,21 +167,112 @@ export interface DuckDbConnector {
 
   /**
    * Execute a SQL query without returning a result
+   *
    * @param sql SQL query to execute
+   * @param options Optional query options including abort signal for coordinated cancellation
+   * @returns QueryHandle containing:
+   * - result: Promise that resolves when execution completes
+   * - cancel: Method to cancel the query with cleanup
+   * - signal: AbortSignal for composability with other cancellable operations
+   *
+   * @example
+   * ```typescript
+   * // Simple execution
+   * const handle = connector.execute('CREATE TABLE test AS SELECT * FROM source');
+   * await handle.result;
+   *
+   * // With external cancellation control
+   * const controller = new AbortController();
+   * const handle = connector.execute('DROP TABLE large_table', {
+   *   signal: controller.signal
+   * });
+   *
+   * // Cancel if it takes too long
+   * setTimeout(() => controller.abort(), 5000);
+   * ```
    */
-  execute(sql: string): Promise<void>;
+  execute(sql: string, options?: QueryOptions): QueryHandle;
 
   /**
    * Execute a SQL query and return the result as an Arrow table
+   *
    * @param query SQL query to execute
+   * @param options Optional query options including abort signal for coordinated cancellation
+   * @returns QueryHandle containing:
+   * - result: Promise that resolves with Arrow table
+   * - cancel: Method to cancel the query with cleanup
+   * - signal: AbortSignal for composability with other cancellable operations
+   *
+   * @example
+   * ```typescript
+   * // Basic query
+   * const handle = connector.query('SELECT * FROM users WHERE active = true');
+   * const table = await handle.result;
+   * console.log(`Found ${table.numRows} active users`);
+   *
+   * // Query with timeout
+   * const controller = new AbortController();
+   * setTimeout(() => controller.abort(), 30000); // 30s timeout
+   *
+   * const handle = connector.query('SELECT * FROM very_large_table', {
+   *   signal: controller.signal
+   * });
+   *
+   * try {
+   *   const result = await handle.result;
+   *   console.log('Query completed within timeout');
+   * } catch (error) {
+   *   if (error.name === 'AbortError') {
+   *     console.log('Query timed out');
+   *   }
+   * }
+   * ```
    */
-  query<T extends TypeMap = any>(query: string): Promise<arrow.Table<T>>;
+  query<T extends TypeMap = any>(
+    query: string,
+    options?: QueryOptions,
+  ): QueryHandle<arrow.Table<T>>;
 
   /**
    * Execute a SQL query and return the result as a JSON object
-   * @param query
+   *
+   * @param query SQL query to execute
+   * @param options Optional query options including abort signal for coordinated cancellation
+   * @returns QueryHandle containing:
+   * - result: Promise that resolves with iterable of JSON objects
+   * - cancel: Method to cancel the query with cleanup
+   * - signal: AbortSignal for composability with other cancellable operations
+   *
+   * @example
+   * ```typescript
+   * // Simple JSON query
+   * const handle = connector.queryJson('SELECT name, email FROM users LIMIT 10');
+   * const users = await handle.result;
+   * for (const user of users) {
+   *   console.log(`${user.name}: ${user.email}`);
+   * }
+   *
+   * // Coordinated cancellation with multiple operations
+   * const operationController = new AbortController();
+   *
+   * const usersHandle = connector.queryJson('SELECT * FROM users', {
+   *   signal: operationController.signal
+   * });
+   *
+   * const ordersHandle = connector.queryJson('SELECT * FROM orders', {
+   *   signal: operationController.signal
+   * });
+   *
+   * // Cancel both queries if user navigates away
+   * window.addEventListener('beforeunload', () => {
+   *   operationController.abort();
+   * });
+   * ```
    */
-  queryJson<T = Record<string, any>>(query: string): Promise<Iterable<T>>;
+  queryJson<T = Record<string, any>>(
+    query: string,
+    options?: QueryOptions,
+  ): QueryHandle<Iterable<T>>;
 
   /**
    * Load a file into DuckDB and create a table
---FILE---
@@ -71,19 +71,7 @@ export class WasmDuckDbConnector extends BaseDuckDbConnector {
         query: this.queryConfig,
       });
 
-      const conn = await db.connect();
-
-      // Add error handling to conn.query
-      const originalQuery = conn.query;
-      conn.query = (async (q: string) => {
-        const stack = new Error().stack;
-        try {
-          return await originalQuery.call(conn, q);
-        } catch (err) {
-          throw new DuckQueryError(err, q, stack);
-        }
-      }) as typeof conn.query;
-
+      const conn = augmentConnectionQueryError(await db.connect());
       if (this.initializationQuery) {
         await conn.query(this.initializationQuery);
       }
@@ -124,14 +112,91 @@ export class WasmDuckDbConnector extends BaseDuckDbConnector {
     }
   }
 
-  async query<T extends arrow.TypeMap = any>(
+  protected async executeQueryInternal<T extends arrow.TypeMap = any>(
     query: string,
+    signal: AbortSignal,
   ): Promise<arrow.Table<T>> {
+    // Make sure the WASM runtime is ready.
     await this.ensureInitialized();
-    if (!this.conn) {
-      throw new Error('DuckDB connection not initialized');
+    if (!this.db) {
+      throw new Error('DuckDB not initialized');
+    }
+
+    // Short‑circuit if the caller already aborted.
+    if (signal.aborted) {
+      throw new Error('Query aborted before execution');
+    }
+
+    // 👉  Open a *fresh* connection dedicated to this request.
+    const conn = augmentConnectionQueryError(await this.db.connect());
+
+    // 1️⃣ Kick‑off the statement using the *cancellable* streaming API
+    const streamPromise = conn.send<T>(query, /* allowStreamResult */ true);
+
+    // Handle to the Arrow reader so we can cancel it later.
+    let reader: arrow.RecordBatchReader<T> | null = null;
+
+    // 2️⃣ Helper to materialise all batches into one Arrow Table.
+    const buildTable = async () => {
+      reader = await streamPromise;
+
+      const batches: arrow.RecordBatch<T>[] = [];
+      let rowCount = 0;
+
+      for await (const batch of reader) {
+        // DuckDB‑wasm may emit an empty placeholder batch when connections
+        // race.  Ignore any batch whose `numRows` is zero.
+        if (batch.numRows === 0) continue;
+
+        batches.push(batch);
+        rowCount += batch.numRows;
+      }
+
+      if (rowCount === 0) {
+        return arrow.tableFromArrays({}) as unknown as arrow.Table<T>;
+      }
+      return new arrow.Table(batches);
+    };
+
+    // 3️⃣ Wire the AbortSignal → DuckDB interrupt.
+    let abortHandler: (() => void) | undefined;
+    const abortPromise = new Promise<never>((_, reject) => {
+      abortHandler = () => {
+        // Interrupt DuckDB *and* stop the Arrow stream
+        conn.cancelSent().catch(() => {
+          /* ignore if nothing to cancel */
+        });
+        reader?.cancel?.();
+        reject(new Error('Query cancelled'));
+      };
+      signal.addEventListener('abort', abortHandler);
+    });
+
+    try {
+      // Whichever finishes first (query or cancel) wins.
+      return await Promise.race([buildTable(), abortPromise]);
+    } finally {
+      if (abortHandler) {
+        signal.removeEventListener('abort', abortHandler);
+      }
+      // Always close the per‑query connection.
+      await conn.close();
+    }
+  }
+
+  protected async cancelQueryInternal(queryId: string): Promise<void> {
+    // First, invoke the base‑class logic (removes AbortController listeners, etc.)
+    await super.cancelQueryInternal(queryId);
+
+    // Then, interrupt the running statement on the DuckDB side.
+    if (this.conn) {
+      try {
+        await this.conn.cancelSent();
+      } catch (err) {
+        // If no statement is active or interrupt fails, just log and move on.
+        console.warn('DuckDB cancelSent failed:', err);
+      }
     }
-    return await this.conn.query(query);
   }
 
   async loadFile(
@@ -140,7 +205,7 @@ export class WasmDuckDbConnector extends BaseDuckDbConnector {
     opts?: LoadFileOptions,
   ) {
     await this.withTempRegisteredFile(file, async (fileName) => {
-      super.loadFile(fileName, tableName, opts);
+      await super.loadFile(fileName, tableName, opts);
     });
   }
 
@@ -224,6 +289,24 @@ export class WasmDuckDbConnector extends BaseDuckDbConnector {
   }
 }
 
+/**
+ * Augment the connection query method to include the full query and stack trace in the error.
+ * @param conn - The connection to augment.
+ * @returns The augmented connection.
+ */
+function augmentConnectionQueryError(conn: duckdb.AsyncDuckDBConnection) {
+  const originalQuery = conn.query;
+  conn.query = (async (q: string) => {
+    const stack = new Error().stack;
+    try {
+      return await originalQuery.call(conn, q);
+    } catch (err) {
+      throw new DuckQueryError(err, q, stack);
+    }
+  }) as typeof conn.query;
+  return conn;
+}
+
 export class DuckQueryError extends Error {
   readonly cause: unknown;
   readonly query: string | undefined;
---FILE---
@@ -1,5 +1,42 @@
 import * as arrow from 'apache-arrow';
 
+export type QualifiedTableName = {
+  database?: string;
+  schema?: string;
+  table: string;
+  toString: () => string;
+};
+
+export function isQualifiedTableName(
+  tableName: string | QualifiedTableName,
+): tableName is QualifiedTableName {
+  return typeof tableName === 'object' && 'toString' in tableName;
+}
+
+/**
+ * Get a qualified table name from a table name, schema, and database.
+ * @param table - The name of the table.
+ * @param schema - The schema of the table.
+ * @param database - The database of the table.
+ * @returns The qualified table name.
+ */
+export function makeQualifiedTableName({
+  database,
+  schema,
+  table,
+}: QualifiedTableName) {
+  const qualifiedTableName = [database, schema, table]
+    .filter((id) => id !== undefined && id !== null)
+    .map((id) => escapeId(id))
+    .join('.');
+  return {
+    database,
+    schema,
+    table,
+    toString: () => qualifiedTableName,
+  };
+}
+
 /**
  * Escapes a value for use in DuckDB SQL queries by wrapping it in single quotes
  * and escaping any existing single quotes by doubling them.
@@ -74,3 +111,207 @@ export function getColValAsNumber(
   // if it's an array (can be returned by duckdb as bigint)
   return Number(v[0] ?? v);
 }
+
+/**
+ * Function given a query and position finds the line and column of the console.error();
+ *
+ * @param query - The query to parse
+ * @param position - The position of the error
+ * @returns The line and column of the error
+ */
+export const getSqlErrorWithPointer = (query: string, position: number) => {
+  // Clamp position to be within the string bounds
+  const safePos = Math.max(0, Math.min(position, query.length));
+  // Get the substring up to the error position
+  const upToPos = query.slice(0, safePos);
+  // Split by newlines
+  const lines = upToPos.split('\n');
+  const line = lines.length; // 1-based
+  // Defensive: lines[lines.length - 1] is always defined, but add fallback for linter
+  const lastLine = lines[lines.length - 1] ?? '';
+  const column = lastLine.length + 1; // 1-based
+
+  // Get the full line text from the original query
+  const queryLines = query.split('\n');
+  const lineText = queryLines[line - 1] ?? '';
+  // Pointer line: spaces up to column-1, then ^
+  const pointerLine = ' '.repeat(Math.max(0, column - 1)) + '^';
+
+  // Formatted output as requested
+  const formatted = `LINE ${line}: ${lineText}\n${' '.repeat(`LINE ${line}: `.length)}${pointerLine}`;
+
+  return {line, column, lineText, pointerLine, formatted};
+};
+
+//
+// const queries = splitSqlStatements(`
+//   SELECT * FROM users WHERE name = 'John;Doe';
+//   SELECT * FROM orders -- This comment; won't break;
+//   /*
+//      Multi-line comment;
+//      With semicolons;
+//   */
+//   SELECT "Quoted;identifier" FROM table;
+//`);
+
+// Returns:
+// [
+//   "SELECT * FROM users WHERE name = 'John;Doe'",
+//   "SELECT * FROM orders -- This comment; won't break",
+//   "SELECT \"Quoted;identifier\" FROM table"
+// ]
+
+/**
+ * Split a string with potentially multiple SQL queries (separated as usual by ';')
+ * into an array of queries.
+ * This implementation:
+ *  - Handles single and double quoted strings with proper escaping
+ *  - Removes all comments: line comments (--) and block comments (/* ... *\/)
+ *  - Ignores semicolons in quoted strings and comments
+ *  - Trims whitespace from queries
+ *  - Handles SQL-style escaped quotes ('' inside strings)
+ *  - Returns only non-empty queries
+ *
+ * @param input - The SQL string containing one or more statements
+ * @returns An array of SQL statements with all comments removed
+ */
+export function splitSqlStatements(input: string): string[] {
+  const queries: string[] = [];
+  let currentQuery = '';
+  let inSingleQuote = false;
+  let inDoubleQuote = false;
+  let inLineComment = false;
+  let inBlockComment = false;
+
+  for (let i = 0; i < input.length; i++) {
+    const char = input[i];
+
+    if (inLineComment) {
+      if (char === '\n') {
+        inLineComment = false;
+        currentQuery += char; // preserve newlines for line numbers
+      }
+      // else: skip comment chars
+      continue;
+    }
+
+    if (inBlockComment) {
+      if (char === '*' && input[i + 1] === '/') {
+        inBlockComment = false;
+        i++; // skip '/'
+      }
+      // else: skip comment chars
+      continue;
+    }
+
+    if (inSingleQuote) {
+      currentQuery += char;
+      if (char === "'") {
+        // Handle escaped single quotes in SQL
+        if (i + 1 < input.length && input[i + 1] === "'") {
+          currentQuery += input[++i];
+        } else {
+          inSingleQuote = false;
+        }
+      }
+      continue;
+    }
+
+    if (inDoubleQuote) {
+      currentQuery += char;
+      if (char === '"') {
+        // Handle escaped double quotes
+        if (i + 1 < input.length && input[i + 1] === '"') {
+          currentQuery += input[++i];
+        } else {
+          inDoubleQuote = false;
+        }
+      }
+      continue;
+    }
+
+    // Check for comment starts
+    if (char === '-' && input[i + 1] === '-') {
+      inLineComment = true;
+      i++; // skip next '-'
+      continue;
+    }
+
+    if (char === '/' && input[i + 1] === '*') {
+      inBlockComment = true;
+      i++; // skip next '*'
+      continue;
+    }
+
+    // Check for quote starts
+    if (char === "'") {
+      inSingleQuote = true;
+      currentQuery += char;
+      continue;
+    }
+
+    if (char === '"') {
+      inDoubleQuote = true;
+      currentQuery += char;
+      continue;
+    }
+
+    // Handle query separator
+    if (char === ';') {
+      const trimmed = currentQuery.trim();
+      if (trimmed.length > 0) {
+        queries.push(trimmed);
+      }
+      currentQuery = '';
+      continue;
+    }
+
+    currentQuery += char;
+  }
+
+  // Add the final query
+  const trimmed = currentQuery.trim();
+  if (trimmed.length > 0) {
+    queries.push(trimmed);
+  }
+
+  return queries;
+}
+
+/**
+ * Sanitizes a SQL query by removing trailing semicolons, comments, and normalizing whitespace
+ */
+export function sanitizeQuery(query: string): string {
+  return query
+    .trim() // Remove leading/trailing whitespace
+    .replace(/;+$/, '') // Remove all trailing semicolons
+    .replace(/--.*$/gm, '') // Remove single-line comments
+    .replace(/\/\*[\s\S]*?\*\//g, '') // Remove multi-line comments
+    .replace(/\s+/g, ' '); // Normalize whitespace to single spaces
+}
+
+/**
+ * Make a limit query from a query and a limit.
+ * @param query - The SELECT query to make limited.
+ * @param options - The options for the limit query.
+ * @param options.limit - The number of rows to limit the query to.
+ * @param options.offset - The number of rows to offset the query by.
+ * @param options.sanitize - Whether to sanitize the query.
+ * @returns The limited query.
+ */
+export function makeLimitQuery(
+  query: string,
+  {
+    limit = 100,
+    offset = 0,
+    sanitize = true,
+  }: {
+    limit?: number;
+    offset?: number;
+    sanitize?: boolean;
+  } = {},
+) {
+  return `SELECT * FROM (
+    ${sanitize ? sanitizeQuery(query) : query}
+  ) LIMIT ${limit} OFFSET ${offset}`;
+}
---FILE---
@@ -15,7 +15,7 @@ export function useExportToCsv() {
         const currentQuery = `(
           ${query}
         ) LIMIT ${pageSize} OFFSET ${offset}`;
-        const results = await dbConnector.query(currentQuery);
+        const results = await dbConnector.query(currentQuery).result;
 
         // Check if we received any results; if not, we are done.
         if (results.numRows === 0) {
---FILE---
@@ -6,13 +6,18 @@
 export * from './types';
 export * from './useDuckDb';
 export * from './exportToCsv';
-export * from './arrow-utils';
+export {arrowTableToJson} from './arrow-utils';
+export {
+  getDuckDbTypeCategory,
+  getArrowColumnTypeCategory,
+} from './typeCategories';
 export * from './useSql';
 export {
   createDuckDbSlice,
   createDefaultDuckDbConfig,
   DuckDbSliceConfig,
   type DuckDbSliceState,
+  useStoreWithDuckDb,
 } from './DuckDbSlice';
 export * from './connectors/DuckDbConnector';
 export * from './connectors/BaseDuckDbConnector';
---FILE---
@@ -0,0 +1,110 @@
+import {getDuckDbTypeCategory} from './typeCategories';
+import {DbSchemaNode, DataTable} from './types';
+
+/**
+ * Group tables by database, schema and create a tree of databases, schemas, tables, and columns.
+ * @param tables - The tables to group
+ * @returns An array of database nodes containing schemas, tables and columns
+ */
+export function createDbSchemaTrees(tables: DataTable[]): DbSchemaNode[] {
+  const databaseMap = new Map<string, Map<string, DbSchemaNode[]>>();
+
+  for (const table of tables) {
+    const database = table.database ?? 'default';
+    const schema = table.schema;
+    const tableName = table.tableName;
+
+    const columnNodes = table.columns.map((column) =>
+      createColumnNode(schema, tableName, column.name, column.type),
+    );
+
+    const tableNode = createTableNode(database, schema, tableName, columnNodes);
+
+    if (!databaseMap.has(database)) {
+      databaseMap.set(database, new Map<string, DbSchemaNode[]>());
+    }
+
+    const schemaMap = databaseMap.get(database)!;
+
+    if (!schemaMap.has(schema)) {
+      schemaMap.set(schema, []);
+    }
+
+    schemaMap.get(schema)?.push(tableNode);
+  }
+
+  // Create database nodes
+  return Array.from(databaseMap.entries()).map(([database, schemaMap]) => {
+    const schemaNodes = Array.from(schemaMap.entries()).map(
+      ([schema, tables]) => createSchemaTreeNode(schema, tables),
+    );
+
+    return createDatabaseTreeNode(database, schemaNodes);
+  });
+}
+
+function createColumnNode(
+  schema: string,
+  tableName: string,
+  columnName: string,
+  columnType: string,
+): DbSchemaNode {
+  return {
+    key: `${schema}.${tableName}.${columnName}`,
+    object: {
+      type: 'column',
+      name: columnName,
+      columnType,
+      columnTypeCategory: getDuckDbTypeCategory(columnType),
+    },
+  };
+}
+
+function createTableNode(
+  database: string,
+  schema: string,
+  tableName: string,
+  columnNodes: DbSchemaNode[],
+): DbSchemaNode {
+  return {
+    key: `${schema}.${tableName}`,
+    object: {
+      type: 'table',
+      schema,
+      database,
+      name: tableName,
+    },
+    isInitialOpen: false,
+    children: columnNodes,
+  };
+}
+
+function createSchemaTreeNode(
+  schema: string,
+  tables: DbSchemaNode[],
+): DbSchemaNode {
+  return {
+    key: schema,
+    object: {
+      type: 'schema',
+      name: schema,
+    },
+    isInitialOpen: true,
+    children: tables,
+  };
+}
+
+function createDatabaseTreeNode(
+  database: string,
+  schemas: DbSchemaNode[],
+): DbSchemaNode {
+  return {
+    key: database,
+    object: {
+      type: 'database',
+      name: database,
+    },
+    isInitialOpen: true,
+    children: schemas,
+  };
+}
---FILE---
@@ -0,0 +1,85 @@
+import {ColumnTypeCategory} from './types';
+import {DataType} from 'apache-arrow';
+
+const DUCKDB_TYPE_CATEGORIES = {
+  string: [/^varchar/, /^char/, /^text/, /^string/, /^uuid/, /^bit/],
+  number: [
+    /^tinyint/,
+    /^smallint/,
+    /^integer/,
+    /^bigint/,
+    /^hugeint/,
+    /^utinyint/,
+    /^usmallint/,
+    /^uinteger/,
+    /^ubigint/,
+    /^uhugeint/,
+    /^decimal/,
+    /^numeric/,
+    /^double/,
+    /^float/,
+  ],
+  boolean: [/^bool(ean)?/],
+  binary: [/^blob/, /^bytea/, /^binary/, /^varbinary/],
+  datetime: [/^date$/, /^time$/, /^timestamp$/, /^timestamptz$/, /^interval$/],
+  json: [/^json$/],
+  struct: [/^struct$/, /^list$/, /^map$/, /^array$/, /^union$/],
+  geometry: [/^geometry/],
+} satisfies Record<ColumnTypeCategory, RegExp[]>;
+
+/**
+ * Get the category of a column type
+ * @param columnType - The type of the column
+ * @returns The category of the column type
+ */
+export function getDuckDbTypeCategory(
+  columnType: string,
+): ColumnTypeCategory | undefined {
+  const type = columnType.toLowerCase();
+  for (const [category, patterns] of Object.entries(DUCKDB_TYPE_CATEGORIES)) {
+    if (patterns.some((pattern) => type.match(pattern))) {
+      return category as ColumnTypeCategory;
+    }
+  }
+  return undefined;
+}
+/**
+ * This function is used to get the type category of a column from an Arrow table.
+ *
+ * @param type - The Arrow DataType of the column.
+ * @returns The type category of the column.
+ */
+export function getArrowColumnTypeCategory(type: DataType): ColumnTypeCategory {
+  if (
+    DataType.isInt(type) ||
+    DataType.isFloat(type) ||
+    DataType.isDecimal(type)
+  ) {
+    return 'number';
+  }
+
+  if (
+    DataType.isDate(type) ||
+    DataType.isTime(type) ||
+    DataType.isTimestamp(type)
+  ) {
+    return 'datetime';
+  }
+
+  if (DataType.isBool(type)) {
+    return 'boolean';
+  }
+
+  if (DataType.isBinary(type)) {
+    return 'binary';
+  }
+
+  // Note: Arrow doesn't have built-in geometry types, so we'll need to check the type name
+  // if your geometry types are custom implementations
+  if (type.toString().toLowerCase().includes('geometry')) {
+    return 'geometry';
+  }
+
+  // Default to string type for all other cases
+  return 'string';
+}
---FILE---
@@ -1,11 +1,65 @@
+import {QualifiedTableName} from './duckdb-utils';
+
 export type TableColumn = {
   name: string;
   type: string;
 };
 
 export type DataTable = {
+  table: QualifiedTableName;
+  /** @deprecated Use table.database instead */
+  database?: string;
+  /** @deprecated Use table.schema instead */
+  schema: string;
+  /** @deprecated Use table.table instead */
   tableName: string;
   columns: TableColumn[];
   rowCount?: number;
   inputFileName?: string;
 };
+export type ColumnTypeCategory =
+  | 'number'
+  | 'string'
+  | 'datetime'
+  | 'boolean'
+  | 'binary'
+  | 'json'
+  | 'struct'
+  | 'geometry';
+
+export type DbSchemaNode<T extends NodeObject = NodeObject> = {
+  key: string;
+  object: T;
+  children?: DbSchemaNode[];
+  isInitialOpen?: boolean;
+};
+
+export type NodeObject =
+  | ColumnNodeObject
+  | TableNodeObject
+  | SchemaNodeObject
+  | DatabaseNodeObject;
+
+type BaseNodeObject = {
+  name: string;
+};
+
+export type ColumnNodeObject = BaseNodeObject & {
+  type: 'column';
+  columnType: string;
+  columnTypeCategory?: ColumnTypeCategory;
+};
+
+export type TableNodeObject = BaseNodeObject & {
+  type: 'table';
+  schema: string;
+  database: string;
+};
+
+export type SchemaNodeObject = BaseNodeObject & {
+  type: 'schema';
+};
+
+export type DatabaseNodeObject = BaseNodeObject & {
+  type: 'database';
+};
---FILE---
@@ -3,6 +3,7 @@ import {useEffect, useState} from 'react';
 import {z} from 'zod';
 import {useStoreWithDuckDb} from './DuckDbSlice';
 import {createTypedRowAccessor, TypedRowAccessor} from './typedRowAccessor';
+import {QueryHandle} from './connectors/DuckDbConnector';
 
 /**
  * A wrapper interface that exposes the underlying Arrow table,
@@ -200,7 +201,8 @@ export function useSql<
   const [error, setError] = useState<Error | null>(null);
   const [isLoading, setIsLoading] = useState(false);
 
-  const getConnector = useStoreWithDuckDb((state) => state.db.getConnector);
+  const executeSql = useStoreWithDuckDb((state) => state.db.executeSql);
+
   useEffect(() => {
     let isMounted = true;
 
@@ -213,18 +215,23 @@ export function useSql<
       setError(null);
 
       try {
-        const connector = await getConnector();
-        const result = await connector.query(options.query);
+        const queryHandle = await executeSql(options.query);
+        if (!queryHandle || !isMounted) {
+          return;
+        }
+
+        const result = await queryHandle.result;
+        if (!isMounted) {
+          return;
+        }
 
         // Create a row accessor that optionally validates with the schema
         const rowAccessor = createTypedRowAccessor<Row>({
           arrowTable: result,
           validate: schema ? (row: unknown) => schema.parse(row) : undefined,
         });
 
-        if (isMounted) {
-          setData({...rowAccessor, arrowTable: result});
-        }
+        setData({...rowAccessor, arrowTable: result});
       } catch (err) {
         if (isMounted) {
           setError(err instanceof Error ? err : new Error(String(err)));
@@ -241,7 +248,7 @@ export function useSql<
     return () => {
       isMounted = false;
     };
-  }, [options.query, options.enabled]);
+  }, [options.query, options.enabled, executeSql]);
 
   return {
     data,
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@sqlrooms/eslint-config",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "type": "module",
   "private": true,
   "exports": {
@@ -9,17 +9,17 @@
     "./react-internal": "./react-internal.js"
   },
   "devDependencies": {
-    "@next/eslint-plugin-next": "^15.1.0",
-    "@typescript-eslint/eslint-plugin": "^8.15.0",
-    "@typescript-eslint/parser": "^8.15.0",
-    "eslint": "^9.15.0",
+    "@next/eslint-plugin-next": "^15.3.3",
+    "@typescript-eslint/eslint-plugin": "^8.34.0",
+    "@typescript-eslint/parser": "^8.34.0",
+    "eslint": "^9.28.0",
     "eslint-config-prettier": "^9.1.0",
     "eslint-plugin-only-warn": "^1.1.0",
-    "eslint-plugin-react": "^7.37.2",
-    "eslint-plugin-react-hooks": "^5.0.0",
-    "eslint-plugin-turbo": "^2.3.0",
-    "globals": "^15.12.0",
-    "typescript": "^5.8.2",
-    "typescript-eslint": "^8.15.0"
+    "eslint-plugin-react": "^7.37.5",
+    "eslint-plugin-react-hooks": "^5.2.0",
+    "eslint-plugin-turbo": "^2.5.4",
+    "globals": "^15.15.0",
+    "typescript": "5.8.3",
+    "typescript-eslint": "^8.34.0"
   }
 }
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@sqlrooms/jest-config",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "private": true,
   "main": "index.js",
   "type": "module",
@@ -10,12 +10,12 @@
     "react.js"
   ],
   "dependencies": {
-    "@testing-library/jest-dom": "^6.4.2",
-    "@testing-library/react": "^14.2.1",
-    "@types/jest": "^29.5.12",
+    "@testing-library/jest-dom": "^6.6.3",
+    "@testing-library/react": "^16.3.0",
+    "@types/jest": "^29.5.14",
     "identity-obj-proxy": "^3.0.0",
     "jest": "^29.7.0",
     "jest-environment-jsdom": "^29.7.0",
-    "ts-jest": "^29.1.2"
+    "ts-jest": "^29.3.4"
   }
 }
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/layout",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -23,7 +22,7 @@
     "@sqlrooms/ui": "workspace:*"
   },
   "peerDependencies": {
-    "react": "*",
+    "react": ">=18",
     "react-mosaic-component": "5.3.0"
   },
   "scripts": {
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/monaco-editor",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -24,8 +23,8 @@
     "monaco-editor": "^0.52.2"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -77,6 +77,7 @@ export const MonacoEditor: React.FC<MonacoEditorProps> = ({
 }) => {
   // Get the app theme from the ThemeProvider
   const {theme: appTheme} = useTheme();
+  const [renderKey, setRenderKey] = React.useState(0);
 
   // If a theme is explicitly provided, use it. Otherwise, determine from the app theme
   const theme =
@@ -205,6 +206,9 @@ export const MonacoEditor: React.FC<MonacoEditorProps> = ({
           isDark ? 'sqlrooms-dark' : 'sqlrooms-light',
         );
       }
+
+      // Force re-render to apply the new theme
+      setRenderKey((key) => key + 1);
     }
   }, [appTheme, explicitTheme, language]);
 
@@ -224,6 +228,8 @@ export const MonacoEditor: React.FC<MonacoEditorProps> = ({
               mediaQuery.matches ? 'sqlrooms-dark' : 'sqlrooms-light',
             );
           }
+          // Force re-render to apply the new theme
+          setRenderKey((key) => key + 1);
         }
       };
 
@@ -262,6 +268,7 @@ export const MonacoEditor: React.FC<MonacoEditorProps> = ({
         onMount={handleEditorDidMount}
         onChange={onChange}
         loading={<Spinner />}
+        key={renderKey}
         {...props}
       />
     </div>
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/mosaic",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,15 +18,15 @@
     "access": "public"
   },
   "dependencies": {
-    "@ai-sdk/provider": "^1.0.7",
+    "@ai-sdk/provider": "^1.1.3",
     "@sqlrooms/duckdb": "workspace:*",
     "@uwdata/mosaic-core": "^0.12.2",
     "@uwdata/mosaic-spec": "^0.12.2",
     "@uwdata/vgplot": "^0.12.2"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/project-builder",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -26,22 +25,21 @@
     "typedoc": "typedoc"
   },
   "dependencies": {
-    "@duckdb/duckdb-wasm": "^1.29.1-dev68.0",
     "@sqlrooms/data-table": "workspace:*",
     "@sqlrooms/duckdb": "workspace:*",
     "@sqlrooms/layout": "workspace:*",
     "@sqlrooms/project": "workspace:*",
     "@sqlrooms/project-config": "workspace:*",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "apache-arrow": "^18.1.0",
+    "apache-arrow": "17.0.0",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
     "react-mosaic-component": "5.3.0",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "peerDependencies": {
-    "react": "*"
+    "react": ">=18"
   }
 }
---FILE---
@@ -62,7 +62,8 @@ const ProjectBuilder: React.FC = () => {
           isOpen={loadingProgress !== undefined}
           title="Loading"
           loadingStage={loadingProgress?.message}
-          progress={loadingProgress?.progress}
+          indeterminate={true}
+          // progress={loadingProgress?.progress}
         />
       </Suspense>
     </ErrorBoundary>
---FILE---
@@ -49,8 +49,8 @@ export type ProjectBuilderStore<PC extends BaseProjectConfig> = StoreApi<
 >;
 
 export type ProjectPanelInfo = {
-  title: string;
-  icon: React.ComponentType<{className?: string}>;
+  title?: string;
+  icon?: React.ComponentType<{className?: string}>;
   component: React.ComponentType;
   placement: 'sidebar' | 'sidebar-bottom' | 'main' | 'top-bar';
 };
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/project-config",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,10 +18,10 @@
     "access": "public"
   },
   "dependencies": {
-    "zod": "^3.24.1"
+    "zod": "^3.25.57"
   },
   "peerDependencies": {
-    "react": "*"
+    "react": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/project",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -20,11 +19,11 @@
   },
   "dependencies": {
     "immer": "^10.1.1",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "peerDependencies": {
-    "react": "*"
+    "react": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/recharts",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -20,11 +19,11 @@
   },
   "dependencies": {
     "@sqlrooms/ui": "workspace:*",
-    "recharts": "^2.15.2"
+    "recharts": "^2.15.3"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/s3-browser",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -19,14 +18,14 @@
     "access": "public"
   },
   "dependencies": {
-    "@aws-sdk/client-s3": "^3.726.1",
+    "@aws-sdk/client-s3": "^3.826.0",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
     "lucide-react": "^0.474.0",
-    "zod": "^3.24.1"
+    "zod": "^3.25.57"
   },
   "peerDependencies": {
-    "react": "*"
+    "react": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -0,0 +1,22 @@
+# Change Log
+
+All notable changes to this project will be documented in this file.
+See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
+
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
---FILE---
@@ -0,0 +1,19 @@
+This package is part of the SQLRooms framework.
+
+# DuckDB schema tree
+
+A React component library for rendering DuckDB schema trees in a hierarchical view. It provides components to display database schemas, tables, and columns in an interactive tree structure with features like:
+
+- Expandable/collapsible tree nodes
+- Column type badges
+- Context menus for actions (e.g. copying column names)
+- Customizable node rendering
+- Hover states and visual feedback
+
+The main components are:
+
+- `TableSchemaTree`: The root tree component that renders the full schema hierarchy
+- `ColumnTreeNode`: Specialized node for displaying column information
+- `TreeNodeActionsMenu`: Reusable menu component for node actions
+
+This package is used by SQLRooms to provide schema browsing capabilities in the database explorer interface.
---FILE---
@@ -0,0 +1,4 @@
+import {config} from '@sqlrooms/eslint-config/react-internal';
+
+/** @type {import("eslint").Linter.Config} */
+export default config;
---FILE---
@@ -0,0 +1,40 @@
+{
+  "name": "@sqlrooms/schema-tree",
+  "version": "0.16.2",
+  "author": "Ilya Boyandin <ilya@boyandin.me>",
+  "license": "MIT",
+  "repository": {
+    "type": "git",
+    "url": "https://github.com/sqlrooms/sqlrooms.git"
+  },
+  "files": [
+    "dist"
+  ],
+  "publishConfig": {
+    "access": "public"
+  },
+  "main": "dist/index.js",
+  "types": "dist/index.d.ts",
+  "module": "dist/index.js",
+  "type": "module",
+  "scripts": {
+    "dev": "tsc -w",
+    "build": "tsc",
+    "lint": "eslint .",
+    "typedoc": "typedoc"
+  },
+  "dependencies": {
+    "@sqlrooms/data-table": "workspace:*",
+    "@sqlrooms/duckdb": "workspace:*",
+    "@sqlrooms/ui": "workspace:*",
+    "lucide-react": "^0.474.0"
+  },
+  "peerDependencies": {
+    "react": ">=18",
+    "react-dom": ">=18"
+  },
+  "devDependencies": {
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6"
+  }
+}
---FILE---
@@ -0,0 +1,57 @@
+import {DbSchemaNode} from '@sqlrooms/duckdb';
+import {cn, Tree} from '@sqlrooms/ui';
+import {FC} from 'react';
+import {ColumnTreeNode} from './nodes/ColumnTreeNode';
+import {DatabaseTreeNode} from './nodes/DatabaseTreeNode';
+import {SchemaTreeNode} from './nodes/SchemaTreeNode';
+import {TableTreeNode} from './nodes/TableTreeNode';
+
+export const defaultRenderTableSchemaNode = (node: DbSchemaNode) => {
+  const {object: nodeObject} = node;
+  switch (nodeObject.type) {
+    case 'database':
+      return <DatabaseTreeNode nodeObject={nodeObject} />;
+    case 'schema':
+      return <SchemaTreeNode nodeObject={nodeObject} />;
+    case 'table':
+      return <TableTreeNode nodeObject={nodeObject} />;
+    case 'column':
+      return <ColumnTreeNode nodeObject={nodeObject} />;
+    default:
+      return null;
+  }
+};
+
+export const TableSchemaTree: FC<{
+  className?: string;
+  schemaTrees: DbSchemaNode[];
+  renderNode?: (node: DbSchemaNode, isOpen: boolean) => React.ReactNode;
+  skipSingleDatabaseOrSchema?: boolean;
+}> = ({
+  className,
+  schemaTrees,
+  renderNode = defaultRenderTableSchemaNode,
+  skipSingleDatabaseOrSchema = false,
+}) => {
+  const trees = skipSingleDatabaseOrSchema
+    ? schemaTrees.length > 1
+      ? schemaTrees
+      : schemaTrees[0]?.children && schemaTrees[0]?.children?.length > 1
+        ? schemaTrees[0].children
+        : schemaTrees[0]?.children?.[0]?.children
+    : schemaTrees;
+
+  return (
+    <div
+      className={cn('flex h-full flex-col gap-2 overflow-auto p-0', className)}
+    >
+      {trees?.map((subtree) => (
+        <Tree
+          key={subtree.object.name}
+          treeData={subtree}
+          renderNode={renderNode}
+        />
+      ))}
+    </div>
+  );
+};
---FILE---
@@ -0,0 +1,18 @@
+/**
+ * {@include ../README.md}
+ * @packageDocumentation
+ */
+
+export {BaseTreeNode} from './nodes/BaseTreeNode';
+export {ColumnTreeNode} from './nodes/ColumnTreeNode';
+export {
+  TableTreeNode,
+  defaultRenderTableNodeMenuItems,
+} from './nodes/TableTreeNode';
+export {SchemaTreeNode} from './nodes/SchemaTreeNode';
+export {DatabaseTreeNode} from './nodes/DatabaseTreeNode';
+export {TableSchemaTree, defaultRenderTableSchemaNode} from './TableSchemaTree';
+export {
+  TreeNodeActionsMenu,
+  TreeNodeActionsMenuItem,
+} from './nodes/TreeNodeActionsMenu';
---FILE---
@@ -0,0 +1,31 @@
+import {Slot} from '@radix-ui/react-slot';
+import {cn} from '@sqlrooms/ui';
+import {PropsWithChildren} from 'react';
+
+export function BaseTreeNode<T>(
+  props: PropsWithChildren<{
+    className?: string;
+    nodeObject: T;
+    asChild?: boolean;
+  }>,
+) {
+  const {className, asChild, children} = props;
+  const Comp = asChild ? Slot : 'div';
+  return (
+    <Comp
+      className={cn(
+        'hover:bg-foreground/10 w-full flex-grow cursor-pointer select-none rounded-sm p-[1px]',
+        className,
+      )}
+    >
+      <div
+        className={cn(
+          'group relative flex w-full items-center overflow-hidden',
+          className,
+        )}
+      >
+        {children}
+      </div>
+    </Comp>
+  );
+}
---FILE---
@@ -0,0 +1,40 @@
+// Copyright 2022 Foursquare Labs, Inc. All Rights Reserved.
+
+import {ColumnTypeBadge} from '@sqlrooms/data-table';
+import {ColumnNodeObject} from '@sqlrooms/duckdb';
+import {CopyIcon} from 'lucide-react';
+import {FC} from 'react';
+import {BaseTreeNode} from './BaseTreeNode';
+import {
+  TreeNodeActionsMenu,
+  TreeNodeActionsMenuItem,
+} from './TreeNodeActionsMenu';
+
+export const ColumnTreeNode: FC<{
+  className?: string;
+  nodeObject: ColumnNodeObject;
+  additionalMenuItems?: React.ReactNode;
+}> = (props) => {
+  const {className, nodeObject, additionalMenuItems} = props;
+  return (
+    <BaseTreeNode asChild className={className} nodeObject={nodeObject}>
+      <div className="flex w-full items-center space-x-2">
+        <ColumnTypeBadge
+          className="opacity-50"
+          columnType={nodeObject.columnType}
+          typeCategory={nodeObject.columnTypeCategory}
+        />
+        <span className="text-xs">{nodeObject.name}</span>
+      </div>
+      <TreeNodeActionsMenu>
+        <TreeNodeActionsMenuItem
+          onClick={() => navigator.clipboard.writeText(nodeObject.name)}
+        >
+          <CopyIcon width="15px" />
+          Copy column name
+        </TreeNodeActionsMenuItem>
+        {additionalMenuItems}
+      </TreeNodeActionsMenu>
+    </BaseTreeNode>
+  );
+};
---FILE---
@@ -0,0 +1,35 @@
+// Copyright 2022 Foursquare Labs, Inc. All Rights Reserved.
+
+import {DatabaseNodeObject} from '@sqlrooms/duckdb';
+import {CopyIcon, DatabaseIcon} from 'lucide-react';
+import {FC} from 'react';
+import {BaseTreeNode} from './BaseTreeNode';
+import {
+  TreeNodeActionsMenu,
+  TreeNodeActionsMenuItem,
+} from './TreeNodeActionsMenu';
+
+export const DatabaseTreeNode: FC<{
+  className?: string;
+  nodeObject: DatabaseNodeObject;
+  additionalMenuItems?: React.ReactNode;
+}> = (props) => {
+  const {className, nodeObject, additionalMenuItems} = props;
+  return (
+    <BaseTreeNode asChild className={className} nodeObject={nodeObject}>
+      <div className="flex w-full items-center space-x-2">
+        <DatabaseIcon size="16px" className="shrink-0 text-green-500" />
+        <span className="text-sm">{nodeObject.name}</span>
+      </div>
+      <TreeNodeActionsMenu>
+        <TreeNodeActionsMenuItem
+          onClick={() => navigator.clipboard.writeText(nodeObject.name)}
+        >
+          <CopyIcon width="15px" />
+          Copy database name
+        </TreeNodeActionsMenuItem>
+        {additionalMenuItems}
+      </TreeNodeActionsMenu>
+    </BaseTreeNode>
+  );
+};
---FILE---
@@ -0,0 +1,35 @@
+// Copyright 2022 Foursquare Labs, Inc. All Rights Reserved.
+
+import {SchemaNodeObject} from '@sqlrooms/duckdb';
+import {CopyIcon, FolderIcon} from 'lucide-react';
+import {FC} from 'react';
+import {BaseTreeNode} from './BaseTreeNode';
+import {
+  TreeNodeActionsMenu,
+  TreeNodeActionsMenuItem,
+} from './TreeNodeActionsMenu';
+
+export const SchemaTreeNode: FC<{
+  className?: string;
+  nodeObject: SchemaNodeObject;
+  additionalMenuItems?: React.ReactNode;
+}> = (props) => {
+  const {className, nodeObject, additionalMenuItems} = props;
+  return (
+    <BaseTreeNode asChild className={className} nodeObject={nodeObject}>
+      <div className="flex w-full items-center space-x-2">
+        <FolderIcon size="16px" className="shrink-0 text-yellow-500" />
+        <span className="text-sm">{nodeObject.name}</span>
+      </div>
+      <TreeNodeActionsMenu>
+        <TreeNodeActionsMenuItem
+          onClick={() => navigator.clipboard.writeText(nodeObject.name)}
+        >
+          <CopyIcon width="15px" />
+          Copy schema name
+        </TreeNodeActionsMenuItem>
+        {additionalMenuItems}
+      </TreeNodeActionsMenu>
+    </BaseTreeNode>
+  );
+};
---FILE---
@@ -0,0 +1,71 @@
+// Copyright 2022 Foursquare Labs, Inc. All Rights Reserved.
+
+import {TableNodeObject} from '@sqlrooms/duckdb';
+import {CopyIcon, SquareTerminalIcon, TableIcon} from 'lucide-react';
+import {FC} from 'react';
+import {BaseTreeNode} from './BaseTreeNode';
+import {
+  TreeNodeActionsMenu,
+  TreeNodeActionsMenuItem,
+} from './TreeNodeActionsMenu';
+
+export const defaultRenderTableNodeMenuItems = (
+  nodeObject: TableNodeObject,
+) => {
+  const {database, schema, name} = nodeObject;
+  return (
+    <>
+      <TreeNodeActionsMenuItem
+        onClick={(evt) => {
+          evt.stopPropagation();
+          navigator.clipboard.writeText(
+            nodeObject.schema == 'main'
+              ? nodeObject.name
+              : `${nodeObject.schema}.${nodeObject.name}`,
+          );
+        }}
+      >
+        <CopyIcon width="15px" />
+        Copy table name
+      </TreeNodeActionsMenuItem>
+
+      <TreeNodeActionsMenuItem
+        onClick={(evt) => {
+          evt.stopPropagation();
+          navigator.clipboard.writeText(
+            [
+              `SELECT * FROM `,
+              database === 'memory' ? '' : `${database}.`,
+              schema === 'main' ? '' : `${schema}.`,
+              name,
+            ].join(''),
+          );
+        }}
+      >
+        <SquareTerminalIcon width="15px" />
+        Copy SELECT query
+      </TreeNodeActionsMenuItem>
+    </>
+  );
+};
+
+export const TableTreeNode: FC<{
+  className?: string;
+  nodeObject: TableNodeObject;
+  renderMenuItems?: (nodeObject: TableNodeObject) => React.ReactNode;
+}> = (props) => {
+  const {
+    className,
+    nodeObject,
+    renderMenuItems = defaultRenderTableNodeMenuItems,
+  } = props;
+  return (
+    <BaseTreeNode asChild className={className} nodeObject={nodeObject}>
+      <div className="flex w-full items-center space-x-2">
+        <TableIcon size="16px" className="shrink-0 text-blue-500" />
+        <span className="text-sm">{nodeObject.name}</span>
+      </div>
+      <TreeNodeActionsMenu>{renderMenuItems(nodeObject)}</TreeNodeActionsMenu>
+    </BaseTreeNode>
+  );
+};
---FILE---
@@ -0,0 +1,61 @@
+// Copyright 2022 Foursquare Labs, Inc. All Rights Reserved.
+
+import {
+  DropdownMenu,
+  DropdownMenuTrigger,
+  DropdownMenuContent,
+  DropdownMenuItem,
+  cn,
+} from '@sqlrooms/ui';
+import {
+  ComponentPropsWithoutRef,
+  ElementRef,
+  FC,
+  forwardRef,
+  PropsWithChildren,
+} from 'react';
+import {EllipsisVerticalIcon} from 'lucide-react';
+
+export type TreeNodeActionsMenuProps = PropsWithChildren<{
+  className?: string;
+}>;
+
+/**
+ * Component that renders a tree node "more actions" menu.
+ * The menu items are passed as children.
+ *
+ * The menu is hidden by default and is shown when the user hovers over the node.
+ * For this to work the parent element must have the `group` class.
+ * It should also have classes `relative overflow-hidden`.
+ *
+ * @param children - The menu items.
+ */
+export const TreeNodeActionsMenu: FC<TreeNodeActionsMenuProps> = (props) => {
+  const {children} = props;
+  return (
+    <div className="absolute right-0 top-[1px] opacity-0 outline-none group-hover:opacity-100">
+      <DropdownMenu>
+        <DropdownMenuTrigger asChild>
+          <div className="hover:bg-foreground/10 flex h-5 w-7 items-center justify-center p-0 outline-none transition-colors">
+            <EllipsisVerticalIcon size="16px" />
+          </div>
+        </DropdownMenuTrigger>
+        <DropdownMenuContent align="start" side="bottom">
+          {children}
+        </DropdownMenuContent>
+      </DropdownMenu>
+    </div>
+  );
+};
+
+export const TreeNodeActionsMenuItem = forwardRef<
+  ElementRef<typeof DropdownMenuItem>,
+  ComponentPropsWithoutRef<typeof DropdownMenuItem>
+>(({className, ...props}, ref) => (
+  <DropdownMenuItem
+    ref={ref}
+    className={cn('gap-2 text-xs', className)}
+    {...props}
+  />
+));
+TreeNodeActionsMenuItem.displayName = 'TreeNodeActionsMenuItem';
---FILE---
@@ -0,0 +1,8 @@
+{
+  "extends": "@sqlrooms/typescript-config/react-library.json",
+  "compilerOptions": {
+    "outDir": "dist"
+  },
+  "include": ["src", "../data-table/src/ColumnTypeBadge.ts"],
+  "exclude": ["node_modules", "dist"]
+}
---FILE---
@@ -0,0 +1,3 @@
+import config from '@sqlrooms/typedoc-config';
+
+export default config(import.meta.url);
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -215,14 +215,14 @@ export const {projectStore, useProjectStore} = createProjectStore<
 // 4. Use the store in components
 function MyComponent() {
   // Access SQL editor state and actions
-  const executeQuery = useProjectStore((state) => state.sqlEditor.executeQuery);
+  const runQuery = useProjectStore((state) => state.sqlEditor.runQuery);
   const createQueryTab = useProjectStore(
     (state) => state.sqlEditor.createQueryTab,
   );
 
   // Use actions
   const handleExecute = () => {
-    executeQuery('SELECT * FROM users LIMIT 10');
+    runQuery('SELECT * FROM users LIMIT 10');
   };
 
   return (
@@ -238,8 +238,7 @@ function MyComponent() {
 
 ### Available State Actions
 
-- `sqlEditor.executeQuery(query: string, schema?: string)`: Execute a SQL query
-- `sqlEditor.exportResultsToCsv(results: Table, filename?: string)`: Export results to CSV
+- `sqlEditor.runQuery(query: string)`: Execute a SQL query
 - `sqlEditor.createQueryTab(initialQuery?: string)`: Create a new query tab
 - `sqlEditor.deleteQueryTab(queryId: string)`: Delete a query tab
 - `sqlEditor.renameQueryTab(queryId: string, newName: string)`: Rename a query tab
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@sqlrooms/sql-editor",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
@@ -34,26 +34,27 @@
     "@sqlrooms/monaco-editor": "workspace:*",
     "@sqlrooms/project-builder": "workspace:*",
     "@sqlrooms/project-config": "workspace:*",
+    "@sqlrooms/schema-tree": "workspace:*",
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
-    "apache-arrow": "^18.1.0",
     "d3-dsv": "^3.0.1",
     "file-saver": "^2.0.5",
     "immer": "^10.1.1",
     "lucide-react": "^0.474.0",
     "monaco-editor": "^0.52.2",
-    "react-hook-form": "^7.54.2",
-    "zod": "^3.24.1",
-    "zustand": "^5.0.3"
+    "react-hook-form": "^7.57.0",
+    "zod": "^3.25.57",
+    "zustand": "^5.0.5"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "apache-arrow": "17.0.0",
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "devDependencies": {
     "@types/d3-dsv": "^3.0.7",
     "@types/file-saver": "^2.0.7",
-    "@types/react": "^18.2.48",
-    "@types/react-dom": "^18.2.18"
+    "@types/react": "^19.1.7",
+    "@types/react-dom": "^19.1.6"
   }
 }
---FILE---
@@ -1,476 +1,113 @@
-import {DataTableVirtualized, QueryDataTable} from '@sqlrooms/data-table';
-import {escapeId} from '@sqlrooms/duckdb';
+import {useBaseProjectBuilderStore} from '@sqlrooms/project-builder';
 import {
   Button,
-  DropdownMenu,
-  DropdownMenuContent,
-  DropdownMenuItem,
-  DropdownMenuTrigger,
   ResizableHandle,
   ResizablePanel,
   ResizablePanelGroup,
-  SpinnerPane,
-  Tabs,
-  TabsContent,
-  TabsList,
-  TabsTrigger,
 } from '@sqlrooms/ui';
-import {
-  BookOpenIcon,
-  DownloadIcon,
-  MoreVerticalIcon,
-  PlayIcon,
-  PlusIcon,
-} from 'lucide-react';
-import React, {useCallback, useEffect, useState} from 'react';
-import CreateTableModal from './CreateTableModal';
-import DeleteSqlQueryModal from './DeleteSqlQueryModal';
-import RenameSqlQueryModal from './RenameSqlQueryModal';
+import {PlusIcon} from 'lucide-react';
+import React, {useCallback, useState} from 'react';
+import CreateTableModal from './components/CreateTableModal';
+import {QueryEditorPanel} from './components/QueryEditorPanel';
+import {QueryResultPanel} from './components/QueryResultPanel';
+import {SqlEditorHeader} from './components/SqlEditorHeader';
+import {TableStructurePanel} from './components/TableStructurePanel';
 import {useStoreWithSqlEditor} from './SqlEditorSlice';
-import {TablesList} from './TablesList';
-import {SqlMonacoEditor} from './SqlMonacoEditor';
-import type * as Monaco from 'monaco-editor';
-import {useTableManagement, useQueryExecution, useMonacoEditor} from './hooks';
-import {useBaseProjectBuilderStore} from '@sqlrooms/project-builder';
-
-// Define the types for Monaco Editor
-type EditorInstance = Monaco.editor.IStandaloneCodeEditor;
-type MonacoInstance = typeof Monaco;
-
-const DEFAULT_QUERY = '';
-
 export type SqlEditorProps = {
   /** The database schema to use for queries. Defaults to 'main' */
   schema?: string;
-
   /** Whether the SQL editor is currently visible */
   isOpen: boolean;
-
   /** Optional component to render SQL documentation in the side panel */
   documentationPanel?: React.ReactNode;
-
   /** Callback fired when the SQL editor should be closed */
   onClose: () => void;
 };
 
-/**
- * A full-featured SQL editor component with query execution, table management, and results visualization.
- *
- * Features:
- * - Multiple query tabs with save/rename/delete functionality
- * - Query execution with results displayed in a data table
- * - Table browser showing available tables in the schema
- * - Export results to CSV
- * - Create new tables from query results
- * - Optional SQL documentation panel
- * - Keyboard shortcuts (Cmd/Ctrl + Enter to run queries)
- *
- */
 const SqlEditorBase: React.FC<SqlEditorProps> = (props) => {
-  const {schema = 'main', documentationPanel} = props;
+  const {schema = '*', documentationPanel} = props;
 
-  // Store access - directly use the selector
+  // Store access
   const addOrUpdateSqlQueryDataSource = useBaseProjectBuilderStore(
     (state) => state.project.addOrUpdateSqlQueryDataSource,
   );
-
-  // Get query data and methods directly from the store
-  const queries = useStoreWithSqlEditor((s) => s.config.sqlEditor.queries);
-  const selectedQueryId = useStoreWithSqlEditor(
-    (s) => s.config.sqlEditor.selectedQueryId,
-  );
-  const getCurrentQuery = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.getCurrentQuery,
-  );
-  const setSelectedQueryId = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.setSelectedQueryId,
-  );
-  const updateQueryText = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.updateQueryText,
-  );
-  const createQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.createQueryTab,
-  );
-  const deleteQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.deleteQueryTab,
-  );
-  const renameQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.renameQueryTab,
+  const lastQueryStatement = useStoreWithSqlEditor((s) =>
+    s.sqlEditor.queryResult?.status === 'success' &&
+    s.sqlEditor.queryResult?.type === 'select'
+      ? s.sqlEditor.queryResult.lastQueryStatement
+      : '',
   );
+  // const currentQuery = useStoreWithSqlEditor((s) =>
+  //   s.sqlEditor.getCurrentQuery(),
+  // );
 
   // UI state
   const [showDocs, setShowDocs] = useState(false);
   const [createTableModalOpen, setCreateTableModalOpen] = useState(false);
-  const [lastExecutedQuery, setLastExecutedQuery] = useState<string>('');
-
-  // Local state for modals
-  const [queryToDelete, setQueryToDelete] = useState<string | null>(null);
-  const [queryToRename, setQueryToRename] = useState<{
-    id: string;
-    name: string;
-  } | null>(null);
-
-  // Custom hooks
-  const {
-    tables,
-    tablesLoading,
-    tablesError,
-    tableSchemas,
-    selectedTable,
-    fetchTables,
-    handleSelectTable,
-  } = useTableManagement();
-
-  const {results, resultsTableData, loading, error, runQuery, exportResults} =
-    useQueryExecution(schema);
-
-  const {handleEditorMount, getQueryText, setRunQueryHandler} =
-    useMonacoEditor();
-
-  // Get the current query text
-  const currentQuery = getCurrentQuery(DEFAULT_QUERY);
 
-  // Handler functions for query tab management
-  const handleTabChange = useCallback(
-    (value: string) => {
-      setSelectedQueryId(value);
-    },
-    [setSelectedQueryId],
-  );
-
-  const handleUpdateQuery = useCallback(
-    (value: string | undefined) => {
-      if (!value) return;
-      updateQueryText(selectedQueryId, value);
-    },
-    [selectedQueryId, updateQueryText],
-  );
-
-  const handleNewQuery = useCallback(() => {
-    return createQueryTab(DEFAULT_QUERY);
-  }, [createQueryTab]);
-
-  const handleStartRename = useCallback(
-    (queryId: string, currentName: string, event: React.MouseEvent) => {
-      event.preventDefault();
-      setQueryToRename({id: queryId, name: currentName});
-    },
-    [],
-  );
-
-  const handleFinishRename = useCallback(
-    (newName: string) => {
-      if (queryToRename) {
-        renameQueryTab(queryToRename.id, newName);
-      }
-      setQueryToRename(null);
-    },
-    [queryToRename, renameQueryTab],
-  );
-
-  const handleDeleteQuery = useCallback(
-    (queryId: string, event: React.MouseEvent) => {
-      event.stopPropagation();
-      setQueryToDelete(queryId);
-    },
-    [],
-  );
-
-  const handleConfirmDeleteQuery = useCallback(() => {
-    if (queryToDelete) {
-      deleteQueryTab(queryToDelete);
-      setQueryToDelete(null);
-    }
-  }, [queryToDelete, deleteQueryTab]);
-
-  // Handle run query logic
-  const handleRunQuery = useCallback(async () => {
-    // Clear selected table when running a query
-    handleSelectTable(undefined);
-
-    // Get the query text (either selected text or the entire query)
-    const queryToRun = getQueryText(selectedQueryId, currentQuery);
-
-    // Store the query that's being executed
-    setLastExecutedQuery(queryToRun);
-
-    // Run the query and refresh tables list
-    await runQuery(queryToRun);
-  }, [
-    handleSelectTable,
-    getQueryText,
-    selectedQueryId,
-    currentQuery,
-    runQuery,
-    setLastExecutedQuery,
-  ]);
-
-  // Set up the run query handler reference for keyboard shortcuts
-  useEffect(() => {
-    setRunQueryHandler(handleRunQuery);
-  }, [handleRunQuery, setRunQueryHandler]);
-
-  // Check if table schemas are empty and refetch if needed
-  useEffect(() => {
-    if (Object.keys(tableSchemas).length === 0) {
-      void fetchTables();
-    }
-  }, [fetchTables, tableSchemas]);
-
-  // Handle toggle documentation panel
-  const handleToggleDocs = useCallback(() => {
-    setShowDocs(!showDocs);
-  }, [showDocs]);
+  // Handlers
+  const handleToggleDocs = useCallback((show: boolean) => {
+    setShowDocs(show);
+  }, []);
 
-  // Handle create table from query results
   const handleCreateTable = useCallback(() => {
     setCreateTableModalOpen(true);
   }, []);
 
   return (
     <div className="relative flex h-full w-full flex-col overflow-hidden">
-      <div className="absolute right-12 top-0">
-        {documentationPanel ? (
-          <Button
-            size="sm"
-            variant={showDocs ? 'secondary' : 'outline'}
-            onClick={handleToggleDocs}
-          >
-            <BookOpenIcon className="mr-2 h-4 w-4" />
-            SQL reference
-          </Button>
-        ) : (
-          <a
-            href="https://duckdb.org/docs/sql/introduction"
-            target="_blank"
-            rel="noreferrer"
-          >
-            <Button size="sm" variant={'outline'}>
-              <BookOpenIcon className="mr-2 h-4 w-4" />
-              SQL reference
-            </Button>
-          </a>
-        )}
-      </div>
-      <div className="flex h-full w-full flex-col gap-2">
-        <div className="mb-2 ml-1 mr-10 flex items-center gap-2">
-          <h2 className="text-lg font-semibold">SQL Editor</h2>
-        </div>
-        <div className="bg-muted h-full flex-grow">
-          <ResizablePanelGroup direction="horizontal" className="h-full">
-            {/* Main panel - takes full width when docs not shown, or 70% when docs shown */}
-            <ResizablePanel defaultSize={showDocs ? 70 : 100}>
-              <ResizablePanelGroup direction="vertical" className="h-full">
-                <ResizablePanel defaultSize={50} className="flex flex-row">
-                  <ResizablePanelGroup direction="horizontal">
-                    <ResizablePanel defaultSize={20}>
-                      {tablesLoading ? (
-                        <SpinnerPane h="100%" />
-                      ) : tablesError ? (
-                        <div className="p-4 text-red-500">
-                          Error loading tables: {tablesError.message}
-                        </div>
-                      ) : (
-                        <TablesList
-                          schema="information_schema"
-                          tableNames={tables}
-                          selectedTable={selectedTable}
-                          onSelect={handleSelectTable}
-                        />
-                      )}
-                    </ResizablePanel>
-                    <ResizableHandle withHandle />
-                    <ResizablePanel
-                      defaultSize={80}
-                      className="flex flex-col overflow-hidden"
-                    >
-                      <Tabs
-                        value={selectedQueryId}
-                        onValueChange={handleTabChange}
-                        className="flex h-full flex-col overflow-hidden"
-                      >
-                        <div className="border-border flex items-center gap-2 border-b">
-                          <Button
-                            size="sm"
-                            onClick={() => void handleRunQuery()}
-                            className="uppercase"
-                          >
-                            <PlayIcon className="mr-2 h-4 w-4" />
-                            Run
-                          </Button>
-                          <TabsList className="flex-1">
-                            {queries.map((q: any) => (
-                              <div key={q.id} className="relative">
-                                <TabsTrigger
-                                  value={q.id}
-                                  className="min-w-[60px] px-6 pr-8"
-                                >
-                                  {q.name}
-                                </TabsTrigger>
-                                <DropdownMenu>
-                                  <DropdownMenuTrigger asChild>
-                                    <div
-                                      className="hover:bg-accent absolute right-0 top-1/2 flex h-6 w-6 -translate-y-1/2 cursor-pointer items-center justify-center rounded-sm"
-                                      onClick={(e) => e.stopPropagation()}
-                                    >
-                                      <MoreVerticalIcon className="h-3 w-3" />
-                                    </div>
-                                  </DropdownMenuTrigger>
-                                  <DropdownMenuContent>
-                                    <DropdownMenuItem
-                                      onClick={(e) => {
-                                        e.stopPropagation();
-                                        handleStartRename(q.id, q.name, e);
-                                      }}
-                                    >
-                                      Rename
-                                    </DropdownMenuItem>
-                                    {queries.length > 1 && (
-                                      <DropdownMenuItem
-                                        onClick={(e) => {
-                                          e.stopPropagation();
-                                          handleDeleteQuery(q.id, e);
-                                        }}
-                                        className="text-red-500"
-                                      >
-                                        Delete
-                                      </DropdownMenuItem>
-                                    )}
-                                  </DropdownMenuContent>
-                                </DropdownMenu>
-                              </div>
-                            ))}
-                          </TabsList>
-                          <Button
-                            size="icon"
-                            variant="ghost"
-                            onClick={handleNewQuery}
-                            className="ml-2"
-                          >
-                            <PlusIcon className="h-4 w-4" />
-                          </Button>
-                        </div>
-                        {queries.map((q: any) => (
-                          <TabsContent
-                            key={q.id}
-                            value={q.id}
-                            className="relative h-full flex-grow flex-col data-[state=active]:flex"
-                          >
-                            <div className="absolute inset-0 h-full w-full flex-grow">
-                              <SqlMonacoEditor
-                                value={q.query}
-                                onChange={handleUpdateQuery}
-                                className="h-full w-full flex-grow"
-                                options={{
-                                  scrollBeyondLastLine: false,
-                                  automaticLayout: true,
-                                  minimap: {enabled: false},
-                                  wordWrap: 'on',
-                                  // Enable keyboard shortcuts
-                                  quickSuggestions: true,
-                                  suggestOnTriggerCharacters: true,
-                                }}
-                                onMount={(
-                                  editor: EditorInstance,
-                                  monaco: MonacoInstance,
-                                ) => {
-                                  handleEditorMount(
-                                    editor,
-                                    monaco,
-                                    q.id,
-                                    handleRunQuery,
-                                  );
-                                }}
-                                tableSchemas={tableSchemas}
-                                getLatestSchemas={() => {
-                                  // If tableSchemas is empty, try to fetch tables
-                                  if (Object.keys(tableSchemas).length === 0) {
-                                    // We can't await here, but we can trigger the fetch
-                                    // This will update the state for next time
-                                    void fetchTables();
-                                  }
-                                  return {tableSchemas};
-                                }}
-                              />
-                            </div>
-                          </TabsContent>
-                        ))}
-                      </Tabs>
-                    </ResizablePanel>
-                  </ResizablePanelGroup>
-                </ResizablePanel>
-                <ResizableHandle withHandle />
-                <ResizablePanel
-                  defaultSize={50}
-                  className="bg-muted overflow-hidden text-sm"
-                >
-                  {loading ? (
-                    <SpinnerPane h="100%" />
-                  ) : selectedTable ? (
-                    <QueryDataTable
-                      query={`SELECT * FROM ${schema}.${escapeId(selectedTable)}`}
-                    />
-                  ) : error ? (
-                    <div className="h-full w-full overflow-auto p-5">
-                      <pre className="text-xs leading-tight text-red-500">
-                        {error}
-                      </pre>
-                    </div>
-                  ) : resultsTableData ? (
-                    <div className="relative flex h-full w-full flex-grow flex-col overflow-hidden">
-                      <DataTableVirtualized {...resultsTableData} />
-                      <div className="absolute bottom-0 right-0 flex gap-2">
-                        <Button
-                          size="sm"
-                          disabled={!resultsTableData}
-                          onClick={handleCreateTable}
-                        >
-                          <PlusIcon className="mr-2 h-4 w-4" />
-                          Create table
-                        </Button>
-                        <Button
-                          size="sm"
-                          disabled={!results}
-                          onClick={exportResults}
-                        >
-                          <DownloadIcon className="mr-2 h-4 w-4" />
-                          Export
-                        </Button>
-                      </div>
+      <SqlEditorHeader
+        title="SQL Editor"
+        showDocs={showDocs}
+        documentationPanel={documentationPanel}
+        onToggleDocs={handleToggleDocs}
+      />
+      <div className="bg-muted h-full flex-grow">
+        <ResizablePanelGroup direction="horizontal" className="h-full">
+          <ResizablePanel defaultSize={showDocs ? 70 : 100}>
+            <ResizablePanelGroup direction="vertical" className="h-full">
+              <ResizablePanel defaultSize={50} className="flex flex-row">
+                <ResizablePanelGroup direction="horizontal">
+                  <ResizablePanel defaultSize={20}>
+                    <TableStructurePanel schema={schema} />
+                  </ResizablePanel>
+                  <ResizableHandle withHandle />
+                  <ResizablePanel defaultSize={80}>
+                    <QueryEditorPanel schema={schema} />
+                  </ResizablePanel>
+                </ResizablePanelGroup>
+              </ResizablePanel>
+              <ResizableHandle withHandle />
+              <ResizablePanel defaultSize={50}>
+                <QueryResultPanel
+                  renderActions={() => (
+                    <div className="flex gap-2">
+                      <Button size="xs" onClick={handleCreateTable}>
+                        <PlusIcon className="h-4 w-4" />
+                        New table
+                      </Button>
                     </div>
-                  ) : null}
-                </ResizablePanel>
-              </ResizablePanelGroup>
-            </ResizablePanel>
-            {showDocs && (
-              <>
-                <ResizableHandle withHandle />
-                {/* Documentation panel - 30% width */}
-                <ResizablePanel defaultSize={30}>
-                  {documentationPanel}
-                </ResizablePanel>
-              </>
-            )}
-          </ResizablePanelGroup>
-        </div>
-        <CreateTableModal
-          query={lastExecutedQuery || currentQuery}
-          isOpen={createTableModalOpen}
-          onClose={() => setCreateTableModalOpen(false)}
-          onAddOrUpdateSqlQuery={addOrUpdateSqlQueryDataSource}
-        />
-        <DeleteSqlQueryModal
-          isOpen={queryToDelete !== null}
-          onClose={() => setQueryToDelete(null)}
-          onConfirm={handleConfirmDeleteQuery}
-        />
-        <RenameSqlQueryModal
-          isOpen={queryToRename !== null}
-          onClose={() => setQueryToRename(null)}
-          initialName={queryToRename?.name ?? ''}
-          onRename={handleFinishRename}
-        />
+                  )}
+                />
+              </ResizablePanel>
+            </ResizablePanelGroup>
+          </ResizablePanel>
+          {showDocs && (
+            <>
+              <ResizableHandle withHandle />
+              <ResizablePanel defaultSize={30}>
+                {documentationPanel}
+              </ResizablePanel>
+            </>
+          )}
+        </ResizablePanelGroup>
       </div>
+      <CreateTableModal
+        query={lastQueryStatement}
+        isOpen={createTableModalOpen}
+        onClose={() => setCreateTableModalOpen(false)}
+        onAddOrUpdateSqlQuery={addOrUpdateSqlQueryDataSource}
+      />
     </div>
   );
 };
---FILE---
@@ -31,7 +31,7 @@ import SqlEditor, {SqlEditorProps} from './SqlEditor';
  *
  * @see {@link SqlEditor} for detailed documentation of all available props
  *
- * @props {@link SqlEditorProps}
+ * @see {@link SqlEditorProps}
  * The component accepts all props from SqlEditorProps:
  * - `isOpen` - Whether the SQL editor modal is currently visible
  * - `onClose` - Callback fired when the modal should be closed
---FILE---
@@ -1,18 +1,24 @@
-import {DuckDbSliceConfig, DuckQueryError} from '@sqlrooms/duckdb';
 import {
+  DuckDbSliceConfig,
+  getSqlErrorWithPointer,
+  splitSqlStatements,
+  makeLimitQuery,
+} from '@sqlrooms/duckdb';
+import {
+  BaseProjectConfig,
   createSlice,
   ProjectBuilderState,
   StateCreator,
   useBaseProjectBuilderStore,
-  BaseProjectConfig,
 } from '@sqlrooms/project-builder';
 import {generateUniqueName, genRandomStr} from '@sqlrooms/utils';
-import {Table} from 'apache-arrow';
+import * as arrow from 'apache-arrow';
 import {csvFormat} from 'd3-dsv';
 import {saveAs} from 'file-saver';
 import {produce} from 'immer';
 import {z} from 'zod';
 
+// Saved state (persisted)
 export const SqlEditorSliceConfig = z.object({
   sqlEditor: z.object({
     queries: z.array(
@@ -26,6 +32,7 @@ export const SqlEditorSliceConfig = z.object({
       .string()
       .default('default')
       .describe('The id of the currently selected query.'),
+    lastExecutedQuery: z.string().optional().describe('Last executed query'),
   }),
 });
 export type SqlEditorSliceConfig = z.infer<typeof SqlEditorSliceConfig>;
@@ -39,27 +46,69 @@ export function createDefaultSqlEditorConfig(): SqlEditorSliceConfig {
   };
 }
 
+export type QueryResult =
+  | {status: 'loading'; isBeingAborted?: boolean; controller: AbortController}
+  | {status: 'aborted'}
+  | {status: 'error'; error: string}
+  | {
+      status: 'success';
+      type: 'pragma' | 'explain' | 'select';
+      result: arrow.Table | undefined;
+      lastQueryStatement: string;
+    }
+  | {
+      status: 'success';
+      type: 'exec';
+      lastQueryStatement: string;
+    };
+
+export function isQueryWithResult(
+  queryResult: QueryResult | undefined,
+): queryResult is QueryResult & {
+  status: 'success';
+  type: 'pragma' | 'explain' | 'select';
+} {
+  return (
+    queryResult?.status === 'success' &&
+    (queryResult.type === 'pragma' ||
+      queryResult.type === 'explain' ||
+      queryResult.type === 'select')
+  );
+}
+
 export type SqlEditorSliceState = {
   sqlEditor: {
+    // Runtime state
+    queryResult?: QueryResult;
+    /** @deprecated  */
+    selectedTable?: string;
+    /** @deprecated Use `useStoreWithSqlEditor((s) => s.db.isRefreshingTableSchemas)` instead. */
+    isTablesLoading: boolean;
+    /** @deprecated */
+    tablesError?: string;
+
+    queryResultLimit: number;
+
     /**
-     * Execute a SQL query and return the results.
-     * @param query - The SQL query to execute.
-     * @param schema - The schema to use (default: main).
+     * Run the currently selected query.
      */
-    executeQuery(
-      query: string,
-      schema?: string,
-    ): Promise<{
-      results?: Table;
-      error?: string;
-    }>;
+    parseAndRunQuery(query: string): Promise<void>;
+
+    /**
+     * Run the currently selected query.
+     */
+    parseAndRunCurrentQuery(): Promise<void>;
+
+    /**
+     * Abort the currently running query.
+     */
+    abortCurrentQuery(): void;
 
     /**
      * Export query results to CSV.
-     * @param results - The query results to export.
-     * @param filename - Optional filename (default is generated).
+     * @deprecated Use `useExportToCsv` from `@sqlrooms/duckdb` instead.
      */
-    exportResultsToCsv(results: Table, filename?: string): void;
+    exportResultsToCsv(results: arrow.Table, filename?: string): void;
 
     /**
      * Create a new query tab.
@@ -99,146 +148,334 @@ export type SqlEditorSliceState = {
 
     /**
      * Get the currently selected query's SQL text.
-     * @param defaultQuery - Optional default query text to return if no query is found.
      */
-    getCurrentQuery(defaultQuery?: string): string;
+    getCurrentQuery(): string;
+
+    /** @deprecated */
+    selectTable(table: string | undefined): void;
+
+    clearQueryResults(): void;
+
+    setQueryResultLimit(limit: number): void;
   };
 };
 
 export function createSqlEditorSlice<
   PC extends BaseProjectConfig & DuckDbSliceConfig & SqlEditorSliceConfig,
->(): StateCreator<SqlEditorSliceState> {
-  return createSlice<PC, SqlEditorSliceState>((set, get) => ({
-    sqlEditor: {
-      executeQuery: async (query, schema = 'main') => {
-        const connector = await get().db.getConnector();
-
-        try {
-          await connector.query(`SET search_path = ${schema}`);
-          const results = await connector.query(query);
-          await connector.query(`SET search_path = main`);
-
-          // Refresh table schemas after query execution
-          await get().db.refreshTableSchemas();
-
-          return {results};
-        } catch (e) {
-          console.error(e);
-          const errorMessage =
-            e instanceof DuckQueryError
-              ? e.getMessageForUser()
-              : 'Query failed';
-
-          return {error: errorMessage || String(e)};
-        }
-      },
+>({
+  queryResultLimit = 100,
+}: {
+  queryResultLimit?: number;
+} = {}): StateCreator<SqlEditorSliceState> {
+  return createSlice<PC, SqlEditorSliceState>((set, get) => {
+    return {
+      sqlEditor: {
+        // Initialize runtime state
+        isTablesLoading: false,
+        queryResultLimit,
 
-      exportResultsToCsv: (results, filename) => {
-        if (!results) return;
-        const blob = new Blob([csvFormat(results.toArray())], {
-          type: 'text/plain;charset=utf-8',
-        });
-        saveAs(blob, filename || `export-${genRandomStr(5)}.csv`);
-      },
+        exportResultsToCsv: (results, filename) => {
+          if (!results) return;
+          const blob = new Blob([csvFormat(results.toArray())], {
+            type: 'text/plain;charset=utf-8',
+          });
+          saveAs(blob, filename || `export-${genRandomStr(5)}.csv`);
+        },
 
-      createQueryTab: (initialQuery = '') => {
-        const sqlEditorConfig = get().config.sqlEditor;
-        const newQuery = {
-          id: genRandomStr(8),
-          name: generateUniqueName(
-            'Untitled',
-            sqlEditorConfig.queries.map((q) => q.name),
-          ),
-          query: initialQuery,
-        };
-
-        set((state) =>
-          produce(state, (draft) => {
-            draft.config.sqlEditor.queries.push(newQuery);
-            draft.config.sqlEditor.selectedQueryId = newQuery.id;
-          }),
-        );
-
-        return newQuery;
-      },
+        createQueryTab: (initialQuery = '') => {
+          const sqlEditorConfig = get().config.sqlEditor;
+          const newQuery = {
+            id: genRandomStr(8),
+            name: generateUniqueName(
+              'Untitled',
+              sqlEditorConfig.queries.map((q) => q.name),
+            ),
+            query: initialQuery,
+          };
+
+          set((state) =>
+            produce(state, (draft) => {
+              draft.config.sqlEditor.queries.push(newQuery);
+              draft.config.sqlEditor.selectedQueryId = newQuery.id;
+            }),
+          );
+
+          return newQuery;
+        },
+
+        deleteQueryTab: (queryId) => {
+          const sqlEditorConfig = get().config.sqlEditor;
+          const queries = sqlEditorConfig.queries;
+
+          if (queries.length <= 1) {
+            // Don't delete the last query
+            return;
+          }
+
+          const index = queries.findIndex((q) => q.id === queryId);
+          if (index === -1) return;
 
-      deleteQueryTab: (queryId) => {
-        const sqlEditorConfig = get().config.sqlEditor;
-        const queries = sqlEditorConfig.queries;
-
-        if (queries.length <= 1) {
-          // Don't delete the last query
-          return;
-        }
-
-        const index = queries.findIndex((q) => q.id === queryId);
-        if (index === -1) return;
-
-        const isSelected = sqlEditorConfig.selectedQueryId === queryId;
-        const filteredQueries = queries.filter((q) => q.id !== queryId);
-
-        set((state) =>
-          produce(state, (draft) => {
-            draft.config.sqlEditor.queries = filteredQueries;
-
-            // If we're deleting the selected tab, select the previous one or the first one
-            if (isSelected && filteredQueries.length > 0) {
-              const newSelectedIndex = Math.max(0, index - 1);
-              // Safely access the ID with fallback to the first query if needed
-              const newSelectedId =
-                filteredQueries[newSelectedIndex]?.id ?? filteredQueries[0]?.id;
-              if (newSelectedId) {
-                draft.config.sqlEditor.selectedQueryId = newSelectedId;
+          const isSelected = sqlEditorConfig.selectedQueryId === queryId;
+          const filteredQueries = queries.filter((q) => q.id !== queryId);
+
+          set((state) =>
+            produce(state, (draft) => {
+              draft.config.sqlEditor.queries = filteredQueries;
+
+              // If we're deleting the selected tab, select the previous one or the first one
+              if (isSelected && filteredQueries.length > 0) {
+                const newSelectedIndex = Math.max(0, index - 1);
+                // Safely access the ID with fallback to the first query if needed
+                const newSelectedId =
+                  filteredQueries[newSelectedIndex]?.id ??
+                  filteredQueries[0]?.id;
+                if (newSelectedId) {
+                  draft.config.sqlEditor.selectedQueryId = newSelectedId;
+                }
+              }
+            }),
+          );
+        },
+
+        renameQueryTab: (queryId, newName) => {
+          set((state) =>
+            produce(state, (draft) => {
+              const query = draft.config.sqlEditor.queries.find(
+                (q) => q.id === queryId,
+              );
+              if (query) {
+                query.name = newName || query.name;
               }
+            }),
+          );
+        },
+
+        updateQueryText: (queryId, queryText) => {
+          set((state) =>
+            produce(state, (draft) => {
+              const query = draft.config.sqlEditor.queries.find(
+                (q) => q.id === queryId,
+              );
+              if (query) {
+                query.query = queryText;
+              }
+            }),
+          );
+        },
+
+        setSelectedQueryId: (queryId) => {
+          set((state) =>
+            produce(state, (draft) => {
+              draft.config.sqlEditor.selectedQueryId = queryId;
+            }),
+          );
+        },
+
+        getCurrentQuery: () => {
+          const sqlEditorConfig = get().config.sqlEditor;
+          const selectedId = sqlEditorConfig.selectedQueryId;
+          const query = sqlEditorConfig.queries.find(
+            (q) => q.id === selectedId,
+          );
+          return query?.query || '';
+        },
+
+        /** @deprecated */
+        selectTable: (table) => {
+          set((state) =>
+            produce(state, (draft) => {
+              draft.sqlEditor.selectedTable = table;
+            }),
+          );
+        },
+
+        clearQueryResults: () => {
+          // Update state without using Immer for the Table type
+          set((state) => ({
+            ...state,
+            sqlEditor: {
+              ...state.sqlEditor,
+              queryResults: null,
+              queryError: undefined,
+            },
+          }));
+        },
+
+        parseAndRunCurrentQuery: async (): Promise<void> =>
+          get().sqlEditor.parseAndRunQuery(get().sqlEditor.getCurrentQuery()),
+
+        abortCurrentQuery: () => {
+          const currentResult = get().sqlEditor.queryResult;
+          if (currentResult?.status === 'loading' && currentResult.controller) {
+            currentResult.controller.abort();
+          }
+
+          set((state) =>
+            produce(state, (draft) => {
+              if (draft.sqlEditor.queryResult?.status === 'loading') {
+                draft.sqlEditor.queryResult.isBeingAborted = true;
+              }
+            }),
+          );
+        },
+
+        setQueryResultLimit: (limit) => {
+          set((state) =>
+            produce(state, (draft) => {
+              draft.sqlEditor.queryResultLimit = limit;
+            }),
+          );
+        },
+
+        parseAndRunQuery: async (query): Promise<void> => {
+          if (get().sqlEditor.queryResult?.status === 'loading') {
+            throw new Error('Query already running');
+          }
+          if (!query.trim()) {
+            return;
+          }
+
+          // Create abort controller for this query execution
+          const queryController = new AbortController();
+
+          // First update loading state and clear results
+          set((state) =>
+            produce(state, (draft) => {
+              draft.sqlEditor.selectedTable = undefined;
+              draft.sqlEditor.queryResult = {
+                status: 'loading',
+                isBeingAborted: false,
+                controller: queryController,
+              };
+              draft.config.sqlEditor.lastExecutedQuery = query;
+            }),
+          );
+
+          let queryResult: QueryResult;
+          try {
+            const connector = await get().db.getConnector();
+            const signal = queryController.signal;
+
+            const statements = splitSqlStatements(query);
+            const allButLastStatements = statements.slice(0, -1);
+            const lastQueryStatement = statements[
+              statements.length - 1
+            ] as string;
+
+            if (!statements?.length) {
+              throw new Error('Empty query');
             }
-          }),
-        );
-      },
 
-      renameQueryTab: (queryId, newName) => {
-        set((state) =>
-          produce(state, (draft) => {
-            const query = draft.config.sqlEditor.queries.find(
-              (q) => q.id === queryId,
-            );
-            if (query) {
-              query.name = newName || query.name;
+            // Execute all but the last statements with cancellation support
+            for (const statement of allButLastStatements) {
+              if (signal.aborted) {
+                throw new Error('Query aborted');
+              }
+              await connector.query(statement, {signal}).result;
             }
-          }),
-        );
-      },
 
-      updateQueryText: (queryId, queryText) => {
-        set((state) =>
-          produce(state, (draft) => {
-            const query = draft.config.sqlEditor.queries.find(
-              (q) => q.id === queryId,
-            );
-            if (query) {
-              query.query = queryText;
+            if (signal.aborted) {
+              throw new Error('Query aborted');
             }
-          }),
-        );
-      },
 
-      setSelectedQueryId: (queryId) => {
-        set((state) =>
-          produce(state, (draft) => {
-            draft.config.sqlEditor.selectedQueryId = queryId;
-          }),
-        );
-      },
+            const parsedLastStatement =
+              await get().db.sqlSelectToJson(lastQueryStatement);
+
+            if (signal.aborted) {
+              throw new Error('Query aborted');
+            }
 
-      getCurrentQuery: (defaultQuery = '') => {
-        const sqlEditorConfig = get().config.sqlEditor;
-        const selectedId = sqlEditorConfig.selectedQueryId;
-        // Find query by ID
-        const query = sqlEditorConfig.queries.find((q) => q.id === selectedId);
-        // If found, return its query text, otherwise default
-        return query?.query || defaultQuery;
+            const isValidSelectQuery = !parsedLastStatement.error;
+
+            if (isValidSelectQuery) {
+              const result = await connector.query(
+                makeLimitQuery(lastQueryStatement, {
+                  sanitize: false, // should already be sanitized
+                  limit: get().sqlEditor.queryResultLimit,
+                }),
+                {signal},
+              ).result;
+              queryResult = {
+                status: 'success',
+                type: 'select',
+                lastQueryStatement,
+                result,
+              };
+            } else {
+              if (
+                parsedLastStatement.error &&
+                parsedLastStatement.error_type !== 'not implemented'
+              ) {
+                throw (
+                  `${parsedLastStatement.error_type} ${parsedLastStatement.error_subtype}: ${parsedLastStatement.error_message}` +
+                  `\n${getSqlErrorWithPointer(lastQueryStatement, Number(parsedLastStatement.position)).formatted}`
+                );
+              }
+
+              const result = await connector.query(lastQueryStatement, {signal})
+                .result;
+
+              // EXPLAIN and PRAGMA are not detected as select queries
+              // and we cannot wrap them in a SELECT * FROM,
+              // but we can still execute them and return the result
+              if (/^(EXPLAIN)/i.test(lastQueryStatement)) {
+                queryResult = {
+                  status: 'success',
+                  type: 'explain',
+                  lastQueryStatement,
+                  result,
+                };
+              } else if (/^(PRAGMA)/i.test(lastQueryStatement)) {
+                queryResult = {
+                  status: 'success',
+                  type: 'pragma',
+                  lastQueryStatement,
+                  result,
+                };
+              } else {
+                queryResult = {
+                  status: 'success',
+                  type: 'exec',
+                  lastQueryStatement,
+                };
+              }
+            }
+            if (signal.aborted) {
+              throw new Error('Query aborted');
+            }
+            // Refresh table schemas if there are multiple statements or if the
+            // last statement is not a select query
+            if (statements.length > 1 || !isValidSelectQuery) {
+              get().db.refreshTableSchemas();
+            }
+            if (signal.aborted) {
+              throw new Error('Query aborted');
+            }
+          } catch (e) {
+            console.error(e);
+            const errorMessage = e instanceof Error ? e.message : String(e);
+
+            if (
+              errorMessage === 'Query aborted' ||
+              queryController.signal.aborted
+            ) {
+              queryResult = {status: 'aborted'};
+            } else {
+              queryResult = {
+                status: 'error',
+                error: errorMessage,
+              };
+            }
+          }
+
+          set((state) => ({
+            ...state,
+            sqlEditor: {...state.sqlEditor, queryResult},
+          }));
+        },
       },
-    },
-  }));
+    };
+  });
 }
 
 type ProjectConfigWithSqlEditor = BaseProjectConfig & SqlEditorSliceConfig;
---FILE---
@@ -9,6 +9,7 @@ import {
   SQL_LANGUAGE_CONFIGURATION,
 } from './constants/duckdb-dialect';
 import type {DataTable} from '@sqlrooms/duckdb';
+import {cn} from '@sqlrooms/ui';
 
 export interface SqlMonacoEditorProps
   extends Omit<MonacoEditorProps, 'language'> {
@@ -274,7 +275,7 @@ export const SqlMonacoEditor: React.FC<SqlMonacoEditorProps> = ({
     <MonacoEditor
       language="sql"
       onMount={handleEditorDidMount}
-      className={className}
+      className={cn('h-full', className)}
       options={{
         formatOnPaste: true,
         formatOnType: true,
---FILE---
@@ -21,7 +21,7 @@ import {
 import {FC, useCallback} from 'react';
 import {useForm} from 'react-hook-form';
 import * as z from 'zod';
-import {SqlMonacoEditor} from './SqlMonacoEditor';
+import {SqlMonacoEditor} from '../SqlMonacoEditor';
 
 const VALID_TABLE_OR_COLUMN_REGEX = /^[a-zA-Z_][a-zA-Z0-9_]{0,62}$/;
 
@@ -52,8 +52,9 @@ const CreateTableModal: FC<CreateTableModalProps> = (props) => {
   const {editDataSource, isOpen, onClose, onAddOrUpdateSqlQuery} = props;
 
   const form = useForm<z.infer<typeof formSchema>>({
-    resolver: zodResolver(formSchema),
-    values: {
+    // eslint-disable-next-line @typescript-eslint/no-explicit-any
+    resolver: zodResolver(formSchema as any),
+    defaultValues: {
       tableName: editDataSource?.tableName ?? '',
       query: editDataSource?.sqlQuery ?? props.query.trim(),
     },
@@ -80,7 +81,6 @@ const CreateTableModal: FC<CreateTableModalProps> = (props) => {
   return (
     <Dialog open={isOpen} onOpenChange={(open) => !open && onClose()}>
       <DialogContent className="sm:max-w-[800px]">
-        {/* @ts-ignore */}
         <Form {...form}>
           <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
             <DialogHeader>
@@ -98,14 +98,13 @@ const CreateTableModal: FC<CreateTableModalProps> = (props) => {
 
             {form.formState.errors.root && (
               <Alert variant="destructive">
-                <AlertDescription>
+                <AlertDescription className="whitespace-pre-wrap font-mono text-xs">
                   {form.formState.errors.root.message}
                 </AlertDescription>
               </Alert>
             )}
 
             <FormField
-              // @ts-ignore
               control={form.control}
               name="tableName"
               render={({field}) => (
@@ -120,17 +119,16 @@ const CreateTableModal: FC<CreateTableModalProps> = (props) => {
             />
 
             <FormField
-              // @ts-ignore
               control={form.control}
               name="query"
               render={({field}) => (
-                <FormItem>
+                <FormItem className="flex flex-col">
                   <FormLabel>SQL query:</FormLabel>
                   <FormControl>
                     <SqlMonacoEditor
                       value={field.value}
                       onChange={field.onChange}
-                      className="min-h-[200px]"
+                      className="h-[200px] w-full"
                       options={{
                         scrollBeyondLastLine: false,
                         automaticLayout: true,
---FILE---
@@ -0,0 +1,53 @@
+import React from 'react';
+import {cn, Tabs, TabsContent} from '@sqlrooms/ui';
+import {useStoreWithSqlEditor} from '../SqlEditorSlice';
+import {QueryEditorPanelActions} from './QueryEditorPanelActions';
+import {QueryEditorPanelEditor} from './QueryEditorPanelEditor';
+import {QueryEditorPanelTabsList} from './QueryEditorPanelTabsList';
+
+export interface QueryEditorPanelProps {
+  /** Custom class name for styling */
+  className?: string;
+  /** The database schema to use. Defaults to 'main' */
+  schema?: string;
+}
+
+export const QueryEditorPanel: React.FC<QueryEditorPanelProps> = ({
+  className,
+}) => {
+  // Get state and actions from store in a single call
+
+  const selectedQueryId = useStoreWithSqlEditor(
+    (s) => s.config.sqlEditor.selectedQueryId,
+  );
+  const queries = useStoreWithSqlEditor((s) => s.config.sqlEditor.queries);
+  const setSelectedQueryId = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.setSelectedQueryId,
+  );
+
+  return (
+    <Tabs
+      value={selectedQueryId}
+      onValueChange={setSelectedQueryId}
+      className={cn('flex h-full flex-col overflow-hidden', className)}
+    >
+      <div className="border-border flex items-center border-b p-1">
+        <QueryEditorPanelActions />
+        <QueryEditorPanelTabsList />
+      </div>
+      {queries.map((q) => (
+        <TabsContent
+          key={q.id}
+          value={q.id}
+          className="relative h-full flex-grow flex-col data-[state=active]:flex"
+        >
+          <div className="absolute inset-0 h-full w-full flex-grow">
+            {q.id === selectedQueryId && (
+              <QueryEditorPanelEditor queryId={q.id} />
+            )}
+          </div>
+        </TabsContent>
+      ))}
+    </Tabs>
+  );
+};
---FILE---
@@ -0,0 +1,92 @@
+import {
+  Button,
+  cn,
+  Tooltip,
+  TooltipContent,
+  TooltipTrigger,
+} from '@sqlrooms/ui';
+import {isMacOS} from '@sqlrooms/utils';
+import {Loader2, OctagonXIcon, PlayIcon} from 'lucide-react';
+import React from 'react';
+import {useStoreWithSqlEditor} from '../SqlEditorSlice';
+
+export const QueryEditorPanelActions: React.FC<{className?: string}> = ({
+  className,
+}) => {
+  const runCurrentQuery = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.parseAndRunCurrentQuery,
+  );
+  const abortCurrentQuery = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.abortCurrentQuery,
+  );
+  const queryResult = useStoreWithSqlEditor((s) => s.sqlEditor.queryResult);
+  const isMac = isMacOS();
+
+  const isLoading = queryResult?.status === 'loading';
+  const isAborted =
+    queryResult?.status === 'loading' && queryResult.isBeingAborted;
+
+  const handleClick = () => {
+    if (isLoading) {
+      abortCurrentQuery();
+    } else {
+      runCurrentQuery();
+    }
+  };
+
+  const getButtonContent = (): {
+    icon: React.ReactNode;
+    text: string;
+    disabled: boolean;
+    rightIcon?: React.ReactNode;
+  } => {
+    if (isLoading) {
+      if (isAborted) {
+        return {
+          icon: <Loader2 className="h-3 w-3 animate-spin" />,
+          text: 'Cancelling...',
+          disabled: true,
+        };
+      } else {
+        return {
+          icon: <Loader2 className="h-3 w-3 animate-spin" />,
+          text: 'Cancel',
+          disabled: false,
+          rightIcon: <OctagonXIcon className="h-3 w-3" />,
+        };
+      }
+    } else {
+      return {
+        icon: <PlayIcon className="h-3 w-3" />,
+        text: 'Run',
+        disabled: false,
+        rightIcon: <span>{isMac ? '⌘↵' : '⌃↵'}</span>,
+      };
+    }
+  };
+
+  const buttonContent = getButtonContent();
+
+  return (
+    <Tooltip>
+      <TooltipTrigger asChild>
+        <Button
+          className={cn('flex w-[110px] items-center gap-2', className)}
+          variant={'outline'}
+          size="xs"
+          onClick={handleClick}
+          disabled={buttonContent.disabled}
+        >
+          {buttonContent.icon}
+          <span>{buttonContent.text}</span>
+          {buttonContent.rightIcon}
+        </Button>
+      </TooltipTrigger>
+      <TooltipContent>
+        {isLoading
+          ? 'Cancel the running query'
+          : `Use ${isMac ? 'Cmd' : 'Ctrl'}+Enter to run query or selected text`}
+      </TooltipContent>
+    </Tooltip>
+  );
+};
---FILE---
@@ -0,0 +1,75 @@
+import {useRef, useCallback} from 'react';
+import {useStoreWithSqlEditor} from '../SqlEditorSlice';
+import {SqlMonacoEditor} from '../SqlMonacoEditor';
+import type * as Monaco from 'monaco-editor';
+import {cn} from '@sqlrooms/ui';
+
+type EditorInstance = Monaco.editor.IStandaloneCodeEditor;
+type MonacoInstance = typeof Monaco;
+
+export const QueryEditorPanelEditor: React.FC<{
+  className?: string;
+  queryId: string;
+}> = ({className, queryId}) => {
+  const tableSchemas = useStoreWithSqlEditor((s) => s.db.tables);
+  const runQuery = useStoreWithSqlEditor((s) => s.sqlEditor.parseAndRunQuery);
+
+  const queryText = useStoreWithSqlEditor(
+    (s) => s.config.sqlEditor.queries.find((q) => q.id === queryId)?.query,
+  );
+  const updateQueryText = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.updateQueryText,
+  );
+  // Editor instance ref for keyboard shortcuts
+  const editorRef = useRef<{
+    [key: string]: EditorInstance;
+  }>({});
+
+  // Handle query text update
+  const handleUpdateQuery = useCallback(
+    (value: string | undefined) => {
+      if (!value) return;
+      updateQueryText(queryId, value);
+    },
+    [queryId, updateQueryText],
+  );
+
+  // Handle editor mount
+  const handleEditorMount = useCallback(
+    (editor: EditorInstance, monaco: MonacoInstance, queryId: string) => {
+      editorRef.current[queryId] = editor;
+      // Add keyboard shortcut for running query
+      editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => {
+        const model = editor.getModel();
+        const selection = editor.getSelection();
+        if (model && selection && !selection.isEmpty()) {
+          runQuery(model.getValueInRange(selection));
+        } else {
+          runQuery(editor.getValue());
+        }
+      });
+    },
+    [runQuery],
+  );
+
+  return (
+    <SqlMonacoEditor
+      value={queryText ?? ''}
+      onChange={handleUpdateQuery}
+      className={cn('h-full w-full flex-grow', className)}
+      options={{
+        scrollBeyondLastLine: false,
+        automaticLayout: true,
+        minimap: {enabled: false},
+        wordWrap: 'on',
+        quickSuggestions: true,
+        suggestOnTriggerCharacters: true,
+      }}
+      onMount={(editor: EditorInstance, monaco: MonacoInstance) => {
+        handleEditorMount(editor, monaco, queryId);
+      }}
+      tableSchemas={tableSchemas}
+      getLatestSchemas={() => ({tableSchemas})}
+    />
+  );
+};
---FILE---
@@ -0,0 +1,186 @@
+import {
+  Button,
+  cn,
+  DropdownMenu,
+  DropdownMenuContent,
+  DropdownMenuItem,
+  DropdownMenuTrigger,
+  EditableText,
+  TabsList,
+  TabsTrigger,
+} from '@sqlrooms/ui';
+import {MoreVerticalIcon, PlusIcon} from 'lucide-react';
+import React, {useCallback} from 'react';
+import {useStoreWithSqlEditor} from '../SqlEditorSlice';
+import DeleteSqlQueryModal from './DeleteSqlQueryModal';
+import RenameSqlQueryModal from './RenameSqlQueryModal';
+
+export const QueryEditorPanelTabsList: React.FC<{className?: string}> = ({
+  className,
+}) => {
+  const queries = useStoreWithSqlEditor((s) => s.config.sqlEditor.queries);
+
+  const renameQueryTab = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.renameQueryTab,
+  );
+
+  // Local state for modals and editing
+  const [queryToDelete, setQueryToDelete] = React.useState<string | null>(null);
+  const [editingQueryId, setEditingQueryId] = React.useState<string | null>(
+    null,
+  );
+  const [queryToRename, setQueryToRename] = React.useState<{
+    id: string;
+    name: string;
+  } | null>(null);
+
+  const createQueryTab = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.createQueryTab,
+  );
+  const deleteQueryTab = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.deleteQueryTab,
+  );
+
+  // Handle rename query
+  const handleStartRename = useCallback(
+    (queryId: string, currentName: string) => {
+      setQueryToRename({id: queryId, name: currentName});
+    },
+    [],
+  );
+
+  const handleFinishRename = useCallback(
+    (newName: string) => {
+      if (queryToRename) {
+        renameQueryTab(queryToRename.id, newName);
+      }
+      setQueryToRename(null);
+    },
+    [queryToRename, renameQueryTab],
+  );
+  // Handle rename query
+  const handleRename = useCallback(
+    (queryId: string, newName: string) => {
+      if (newName.trim() !== '') {
+        renameQueryTab(queryId, newName.trim());
+      }
+      setEditingQueryId(null);
+    },
+    [renameQueryTab],
+  );
+
+  // Handle double click to start editing
+  const handleDoubleClick = useCallback((queryId: string) => {
+    setEditingQueryId(queryId);
+  }, []);
+
+  // Handle delete query
+  const handleDeleteQuery = useCallback(
+    (queryId: string) => {
+      // Find the query to check if it's empty
+      const queryToDelete = queries.find((q) => q.id === queryId);
+
+      // If query is empty (no content), delete immediately without confirmation
+      if (queryToDelete && queryToDelete.query.trim() === '') {
+        deleteQueryTab(queryId);
+      } else {
+        // Otherwise, show confirmation modal
+        setQueryToDelete(queryId);
+      }
+    },
+    [queries, deleteQueryTab],
+  );
+
+  // Handle new query creation
+  const handleNewQuery = useCallback(() => {
+    return createQueryTab();
+  }, [createQueryTab]);
+
+  const handleConfirmDeleteQuery = useCallback(() => {
+    if (queryToDelete) {
+      deleteQueryTab(queryToDelete);
+      setQueryToDelete(null);
+    }
+  }, [queryToDelete, deleteQueryTab]);
+
+  return (
+    <>
+      <TabsList className={cn('h-auto flex-1 flex-wrap', className)}>
+        {queries.map((q) => (
+          <div key={q.id} className="relative">
+            <TabsTrigger
+              value={q.id}
+              className="hover:bg-accent min-w-[60px] max-w-[150px] overflow-hidden px-6 py-0 pr-8"
+            >
+              <div
+                className="flex h-6 items-center"
+                onDoubleClick={() => handleDoubleClick(q.id)}
+              >
+                {editingQueryId !== q.id ? (
+                  <div>{q.name}</div>
+                ) : (
+                  <EditableText
+                    value={q.name}
+                    onChange={(newName: string) => handleRename(q.id, newName)}
+                    className="h-6 truncate text-sm"
+                    isEditing={editingQueryId === q.id}
+                    onEditingChange={(isEditing) => {
+                      if (!isEditing) {
+                        setEditingQueryId(null);
+                      }
+                    }}
+                  />
+                )}
+              </div>
+            </TabsTrigger>
+            <DropdownMenu>
+              <DropdownMenuTrigger>
+                <div className="hover:bg-accent absolute right-0 top-1/2 flex h-6 w-6 -translate-y-1/2 cursor-pointer items-center justify-center rounded-sm">
+                  <MoreVerticalIcon className="h-3 w-3" />
+                </div>
+              </DropdownMenuTrigger>
+              <DropdownMenuContent>
+                <DropdownMenuItem
+                  onClick={() => {
+                    handleStartRename(q.id, q.name);
+                  }}
+                >
+                  Rename
+                </DropdownMenuItem>
+                {queries.length > 1 && (
+                  <DropdownMenuItem
+                    onClick={() => {
+                      handleDeleteQuery(q.id);
+                    }}
+                    className="text-red-500"
+                  >
+                    Delete
+                  </DropdownMenuItem>
+                )}
+              </DropdownMenuContent>
+            </DropdownMenu>
+          </div>
+        ))}
+      </TabsList>
+      <Button
+        size="icon"
+        variant="ghost"
+        onClick={handleNewQuery}
+        className="ml-2"
+      >
+        <PlusIcon className="h-4 w-4" />
+      </Button>
+      <DeleteSqlQueryModal
+        isOpen={queryToDelete !== null}
+        onClose={() => setQueryToDelete(null)}
+        onConfirm={handleConfirmDeleteQuery}
+      />
+      <RenameSqlQueryModal
+        isOpen={queryToRename !== null}
+        onClose={() => setQueryToRename(null)}
+        initialName={queryToRename?.name ?? ''}
+        onRename={handleFinishRename}
+      />
+    </>
+  );
+};
---FILE---
@@ -0,0 +1,128 @@
+import {
+  DataTablePaginated,
+  DataTablePaginatedProps,
+  useArrowDataTable,
+} from '@sqlrooms/data-table';
+import {
+  cn,
+  Select,
+  SelectContent,
+  SelectItem,
+  SelectTrigger,
+  SpinnerPane,
+} from '@sqlrooms/ui';
+import {formatCount} from '@sqlrooms/utils';
+import React from 'react';
+import {isQueryWithResult, useStoreWithSqlEditor} from '../SqlEditorSlice';
+
+export interface QueryResultPanelProps {
+  /** Custom class name for styling */
+  className?: string;
+  /** Custom actions to render in the query result panel */
+  renderActions?: (query: string) => React.ReactNode;
+  /** Custom font size for the table e.g. text-xs, text-sm, text-md, text-lg, text-base */
+  fontSize?: DataTablePaginatedProps<any>['fontSize'];
+}
+
+export const QueryResultPanel: React.FC<QueryResultPanelProps> = ({
+  className,
+  renderActions,
+  fontSize = 'text-xs',
+}) => {
+  const queryResult = useStoreWithSqlEditor((s) => s.sqlEditor.queryResult);
+  const setQueryResultLimit = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.setQueryResultLimit,
+  );
+  const queryResultLimit = useStoreWithSqlEditor(
+    (s) => s.sqlEditor.queryResultLimit,
+  );
+  const arrowTableData = useArrowDataTable(
+    isQueryWithResult(queryResult) ? queryResult.result : undefined,
+  );
+
+  if (!queryResult) {
+    return null;
+  }
+
+  if (queryResult?.status === 'loading') {
+    return <SpinnerPane h="100%" />;
+  }
+
+  if (queryResult?.status === 'aborted') {
+    return (
+      <div className="p-5 font-mono text-xs leading-tight text-red-500">
+        Query was aborted
+      </div>
+    );
+  }
+  if (queryResult?.status === 'error') {
+    return (
+      <div className="h-full w-full overflow-auto p-5">
+        <pre className="whitespace-pre-line text-xs leading-tight text-red-500">
+          {queryResult.error}
+        </pre>
+      </div>
+    );
+  }
+
+  if (queryResult?.status === 'success') {
+    return (
+      <div
+        className={cn(
+          'relative flex h-full w-full flex-grow flex-col overflow-hidden',
+          className,
+        )}
+      >
+        {isQueryWithResult(queryResult) ? (
+          <div className="flex h-full w-full flex-col">
+            <DataTablePaginated
+              {...arrowTableData}
+              className="flex-grow overflow-hidden"
+              fontSize={fontSize}
+              isFetching={false}
+            />
+            <div className="bg-background flex w-full items-center gap-2 px-4 py-1">
+              {queryResult.result ? (
+                <>
+                  <div className="font-mono text-xs">
+                    {`${formatCount(queryResult.result.numRows ?? 0)} rows`}
+                  </div>
+
+                  <Select
+                    value={queryResultLimit.toString()}
+                    onValueChange={(value) =>
+                      setQueryResultLimit(parseInt(value))
+                    }
+                  >
+                    <SelectTrigger className="h-6 w-fit">
+                      <div className="text-xs text-gray-500">
+                        {`Limit results to ${formatCount(queryResultLimit)} rows`}
+                      </div>
+                    </SelectTrigger>
+                    <SelectContent>
+                      {[100, 500, 1000].map((limit) => (
+                        <SelectItem key={limit} value={limit.toString()}>
+                          {`${formatCount(limit)} rows`}
+                        </SelectItem>
+                      ))}
+                    </SelectContent>
+                  </Select>
+                </>
+              ) : null}
+              <div className="flex-1" />
+              {renderActions
+                ? renderActions(queryResult.lastQueryStatement)
+                : undefined}
+            </div>
+          </div>
+        ) : (
+          <pre className="p-4 text-xs leading-tight text-green-500">
+            Successfully executed query
+          </pre>
+        )}
+      </div>
+    );
+  }
+
+  return null;
+};
---FILE---
@@ -12,8 +12,9 @@ import {
   FormLabel,
   FormMessage,
   Input,
+  DialogDescription,
 } from '@sqlrooms/ui';
-import React from 'react';
+import React, {useEffect} from 'react';
 import {useForm} from 'react-hook-form';
 import * as z from 'zod';
 import {zodResolver} from '@hookform/resolvers/zod';
@@ -31,12 +32,19 @@ const RenameSqlQueryModal: React.FC<{
   onRename: (newName: string) => void;
 }> = ({isOpen, onClose, initialName, onRename}) => {
   const form = useForm<FormData>({
-    resolver: zodResolver(formSchema),
+    // eslint-disable-next-line @typescript-eslint/no-explicit-any
+    resolver: zodResolver(formSchema as any),
     defaultValues: {
       queryName: initialName,
     },
   });
 
+  useEffect(() => {
+    if (isOpen) {
+      form.reset({queryName: initialName});
+    }
+  }, [isOpen, initialName, form]);
+
   function onSubmit(values: FormData) {
     onRename(values.queryName);
     onClose();
@@ -46,13 +54,12 @@ const RenameSqlQueryModal: React.FC<{
     <Dialog open={isOpen} onOpenChange={(open) => !open && onClose()}>
       <DialogContent>
         <DialogHeader>
-          <DialogTitle>Rename Query</DialogTitle>
+          <DialogTitle>Rename</DialogTitle>
+          <DialogDescription>Rename the query to a new name.</DialogDescription>
         </DialogHeader>
-        {/* @ts-ignore */}
         <Form {...form}>
           <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
             <FormField
-              // @ts-ignore
               control={form.control}
               name="queryName"
               render={({field}) => (
---FILE---
@@ -0,0 +1,47 @@
+import {Button, cn} from '@sqlrooms/ui';
+import React, {PropsWithChildren} from 'react';
+import {
+  SqlReferenceButton,
+  SqlReferenceButtonContent,
+} from './SqlReferenceButton';
+
+export type SqlEditorHeaderProps = PropsWithChildren<{
+  /** Custom class name for styling */
+  className?: string;
+  /** The title of the SQL editor */
+  title?: string;
+  /** Whether to show the documentation panel */
+  showDocs?: boolean;
+  /** Optional documentation panel component */
+  documentationPanel?: React.ReactNode;
+  /** Callback when the documentation visibility is toggled */
+  onToggleDocs?: (show: boolean) => void;
+}>;
+
+export const SqlEditorHeader: React.FC<SqlEditorHeaderProps> = ({
+  className,
+  title,
+  showDocs,
+  documentationPanel,
+  onToggleDocs,
+  children,
+}) => {
+  return (
+    <div className={cn('flex w-full items-center gap-2 px-2 py-1', className)}>
+      {title && <h2 className="text-md ml-1 font-semibold">{title}</h2>}
+      {children}
+      <div className="flex-grow" />
+      {documentationPanel ? (
+        <Button
+          size="sm"
+          variant={showDocs ? 'secondary' : 'outline'}
+          onClick={() => onToggleDocs?.(!showDocs)}
+        >
+          <SqlReferenceButtonContent />
+        </Button>
+      ) : (
+        <SqlReferenceButton />
+      )}
+    </div>
+  );
+};
---FILE---
@@ -0,0 +1,34 @@
+import React from 'react';
+import {Button, cn} from '@sqlrooms/ui';
+import {BookOpenIcon} from 'lucide-react';
+
+export const SqlReferenceButton: React.FC<{
+  className?: string;
+  text?: string;
+  icon?: React.ReactNode;
+}> = ({className, text, icon}) => {
+  return (
+    <Button asChild size="sm" variant="outline" className={cn(className)}>
+      <a
+        href="https://duckdb.org/docs/sql/introduction"
+        target="_blank"
+        rel="noreferrer"
+      >
+        <SqlReferenceButtonContent text={text} icon={icon} />
+      </a>
+    </Button>
+  );
+};
+
+export const SqlReferenceButtonContent: React.FC<{
+  className?: string;
+  text?: string;
+  icon?: React.ReactNode;
+}> = ({className, text = 'SQL reference', icon = <BookOpenIcon />}) => {
+  return (
+    <div className={cn('flex items-center gap-2', className)}>
+      {icon}
+      <span className="text-xs">{text}</span>
+    </div>
+  );
+};
---FILE---
@@ -0,0 +1,52 @@
+import {TableSchemaTree} from '@sqlrooms/schema-tree';
+import {cn, SpinnerPane} from '@sqlrooms/ui';
+import React, {useMemo} from 'react';
+import {useStoreWithSqlEditor} from '../SqlEditorSlice';
+
+export interface TableStructurePanelProps {
+  /** Custom class name for styling */
+  className?: string;
+  /** The database schema to use. Defaults to 'main'.
+   * If '*' is provided, all tables will be shown.
+   * If a function is provided, it will be used to filter the tables. */
+  schema?: string | ((name: string) => boolean);
+  /** Callback when a table is selected */
+  onTableSelect?: (table: string | undefined) => void;
+}
+
+export const TableStructurePanel: React.FC<TableStructurePanelProps> = ({
+  className,
+  schema = '*',
+}) => {
+  // Get state from store
+  const schemaTrees = useStoreWithSqlEditor((s) => s.db.schemaTrees);
+  const filteredSchemaTrees = useMemo(() => {
+    if (schema === '*') {
+      return schemaTrees;
+    }
+    if (typeof schema === 'function') {
+      return schemaTrees?.filter((tree) => schema(tree.object.name));
+    }
+    return schemaTrees?.filter((tree) => tree.object.name === schema);
+  }, [schema, schemaTrees]);
+
+  const isRefreshing = useStoreWithSqlEditor(
+    (s) => s.db.isRefreshingTableSchemas,
+  );
+
+  return (
+    <div
+      className={cn(
+        'relative flex h-full flex-col gap-2 overflow-auto px-1 py-2',
+        className,
+      )}
+    >
+      {filteredSchemaTrees && (
+        <TableSchemaTree schemaTrees={filteredSchemaTrees} />
+      )}
+      {isRefreshing && (
+        <SpinnerPane className="bg-background/80 absolute inset-0 h-full" />
+      )}
+    </div>
+  );
+};
---FILE---
@@ -1,4 +0,0 @@
-export * from './useQueryTabManagement'; // Deprecated - use SqlEditorSlice methods directly
-export * from './useTableManagement';
-export * from './useQueryExecution';
-export * from './useMonacoEditor';
---FILE---
@@ -1,109 +0,0 @@
-import {useRef, useState, useEffect, useCallback} from 'react';
-
-type EditorInstance = any;
-type MonacoInstance = any;
-
-/**
- * Hook for managing Monaco editor instances and keyboard shortcuts
- */
-export function useMonacoEditor() {
-  // Store editor instances for each query tab
-  const [editorInstances, setEditorInstances] = useState<
-    Record<string, EditorInstance>
-  >({});
-
-  // Use a ref for the run query function to avoid dependency issues
-  // This ref is NOT for Zustand selectors, it's for function reference stability
-  const handleRunQueryRef = useRef<() => Promise<void>>(async () => {});
-
-  /**
-   * Set the run query handler reference
-   */
-  const setRunQueryHandler = useCallback((handler: () => Promise<void>) => {
-    handleRunQueryRef.current = handler;
-  }, []);
-
-  /**
-   * Handle editor mounting and setup keyboard shortcuts
-   */
-  const handleEditorMount = useCallback(
-    (
-      editor: EditorInstance,
-      monaco: MonacoInstance,
-      queryId: string,
-      onRunQuery: () => Promise<void>,
-    ) => {
-      // Store the editor instance
-      setEditorInstances((prev) => ({
-        ...prev,
-        [queryId]: editor,
-      }));
-
-      // Add Cmd/Ctrl+Enter keyboard shortcut to run query
-      editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => {
-        void handleRunQueryRef.current();
-      });
-    },
-    [],
-  );
-
-  /**
-   * Get selected text or entire query from the editor
-   */
-  const getQueryText = useCallback(
-    (queryId: string, defaultQuery: string): string => {
-      const editor = editorInstances[queryId];
-      if (!editor) return defaultQuery;
-
-      const selection = editor.getSelection();
-      if (
-        selection &&
-        !selection.isEmpty() &&
-        typeof editor.getModel().getValueInRange === 'function'
-      ) {
-        // Return selected text
-        return editor.getModel().getValueInRange(selection);
-      }
-
-      // Return the entire query if no selection
-      return defaultQuery;
-    },
-    [editorInstances],
-  );
-
-  /**
-   * Setup global keyboard shortcuts for running queries
-   */
-  useEffect(() => {
-    // This global event listener is a fallback for when the editor doesn't have focus
-    const handleKeyDown = (evt: Event) => {
-      if (
-        evt instanceof KeyboardEvent &&
-        evt.key === 'Enter' &&
-        (evt.metaKey || evt.ctrlKey || evt.shiftKey)
-      ) {
-        // Check if the event target is not part of the Monaco editor
-        const target = evt.target as HTMLElement;
-        const isMonacoEditor = target.closest('.monaco-editor');
-
-        // Only handle the event if it's not already being handled by Monaco
-        if (!isMonacoEditor) {
-          void handleRunQueryRef.current();
-        }
-      }
-    };
-
-    globalThis.addEventListener('keydown', handleKeyDown);
-
-    return () => {
-      globalThis.removeEventListener('keydown', handleKeyDown);
-    };
-  }, []);
-
-  return {
-    editorInstances,
-    handleEditorMount,
-    getQueryText,
-    setRunQueryHandler,
-  };
-}
---FILE---
@@ -1,75 +0,0 @@
-import {useState, useCallback} from 'react';
-import {Table} from 'apache-arrow';
-import {useArrowDataTable} from '@sqlrooms/data-table';
-import {useStoreWithSqlEditor} from '../SqlEditorSlice';
-
-/**
- * Hook for executing SQL queries and managing results
- */
-export function useQueryExecution(schema: string = 'main') {
-  const [results, setResults] = useState<Table>();
-  const resultsTableData = useArrowDataTable(results);
-  const [loading, setLoading] = useState(false);
-  const [error, setError] = useState<string | null>(null);
-
-  // Get functions from SqlEditorSlice directly
-  const executeQueryFromSlice = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.executeQuery,
-  );
-  const exportResultsToCsv = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.exportResultsToCsv,
-  );
-
-  /**
-   * Execute a SQL query
-   */
-  const runQuery = useCallback(
-    async (q: string) => {
-      try {
-        setLoading(true);
-        setError(null);
-
-        const {results: queryResults, error: queryError} =
-          await executeQueryFromSlice(q, schema);
-
-        if (queryError) {
-          setError(queryError);
-          setResults(undefined);
-        } else if (queryResults) {
-          setResults(queryResults);
-        }
-
-        return queryResults;
-      } finally {
-        setLoading(false);
-      }
-    },
-    [executeQueryFromSlice, schema],
-  );
-
-  /**
-   * Export query results to CSV
-   */
-  const exportResults = useCallback(() => {
-    if (!results) return;
-    exportResultsToCsv(results);
-  }, [exportResultsToCsv, results]);
-
-  /**
-   * Clear current query results
-   */
-  const clearResults = useCallback(() => {
-    setResults(undefined);
-    setError(null);
-  }, []);
-
-  return {
-    results,
-    resultsTableData,
-    loading,
-    error,
-    runQuery,
-    exportResults,
-    clearResults,
-  };
-}
---FILE---
@@ -1,140 +0,0 @@
-import {useState, useCallback} from 'react';
-import {useStoreWithSqlEditor} from '../SqlEditorSlice';
-
-export type SqlQuery = {
-  id: string;
-  name: string;
-  query: string;
-};
-
-/**
- * Hook for managing query tabs (adding, renaming, deleting)
- *
- * @deprecated Use the methods directly from SqlEditorSlice instead
- */
-export function useQueryTabManagement(defaultQuery: string = '') {
-  // Get SQL editor config and functions from the store
-  const sqlEditorConfig = useStoreWithSqlEditor((s) => s.config.sqlEditor);
-  const createQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.createQueryTab,
-  );
-  const deleteQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.deleteQueryTab,
-  );
-  const renameQueryTab = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.renameQueryTab,
-  );
-  const updateQueryText = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.updateQueryText,
-  );
-  const setSelectedQueryId = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.setSelectedQueryId,
-  );
-  const getCurrentQueryFn = useStoreWithSqlEditor(
-    (s) => s.sqlEditor.getCurrentQuery,
-  );
-
-  // Local state for modals
-  const [queryToDelete, setQueryToDelete] = useState<string | null>(null);
-  const [queryToRename, setQueryToRename] = useState<{
-    id: string;
-    name: string;
-  } | null>(null);
-
-  /**
-   * Get the currently selected query's SQL text
-   */
-  const getCurrentQuery = useCallback(() => {
-    return getCurrentQueryFn(defaultQuery);
-  }, [getCurrentQueryFn, defaultQuery]);
-
-  /**
-   * Change the selected tab
-   */
-  const handleTabChange = useCallback(
-    (value: string) => {
-      setSelectedQueryId(value);
-    },
-    [setSelectedQueryId],
-  );
-
-  /**
-   * Update a query's SQL text
-   */
-  const handleUpdateQuery = useCallback(
-    (value: string | undefined) => {
-      if (!value) return;
-      updateQueryText(sqlEditorConfig.selectedQueryId, value);
-    },
-    [sqlEditorConfig.selectedQueryId, updateQueryText],
-  );
-
-  /**
-   * Create a new query tab
-   */
-  const handleNewQuery = useCallback(() => {
-    return createQueryTab(defaultQuery);
-  }, [createQueryTab, defaultQuery]);
-
-  /**
-   * Begin the rename process for a query
-   */
-  const handleStartRename = useCallback(
-    (queryId: string, currentName: string, event: React.MouseEvent) => {
-      event.preventDefault();
-      setQueryToRename({id: queryId, name: currentName});
-    },
-    [],
-  );
-
-  /**
-   * Complete the rename process for a query
-   */
-  const handleFinishRename = useCallback(
-    (newName: string) => {
-      if (queryToRename) {
-        renameQueryTab(queryToRename.id, newName);
-      }
-      setQueryToRename(null);
-    },
-    [queryToRename, renameQueryTab],
-  );
-
-  /**
-   * Begin the delete process for a query
-   */
-  const handleDeleteQuery = useCallback(
-    (queryId: string, event: React.MouseEvent) => {
-      event.stopPropagation();
-      setQueryToDelete(queryId);
-    },
-    [],
-  );
-
-  /**
-   * Confirm and execute the deletion of a query
-   */
-  const handleConfirmDeleteQuery = useCallback(() => {
-    if (queryToDelete) {
-      deleteQueryTab(queryToDelete);
-      setQueryToDelete(null);
-    }
-  }, [queryToDelete, deleteQueryTab]);
-
-  return {
-    queries: sqlEditorConfig.queries,
-    selectedQueryId: sqlEditorConfig.selectedQueryId,
-    queryToDelete,
-    queryToRename,
-    getCurrentQuery,
-    handleTabChange,
-    handleUpdateQuery,
-    handleNewQuery,
-    handleStartRename,
-    handleFinishRename,
-    handleDeleteQuery,
-    handleConfirmDeleteQuery,
-    setQueryToDelete,
-    setQueryToRename,
-  };
-}
---FILE---
@@ -1,54 +0,0 @@
-import {DataTable} from '@sqlrooms/duckdb';
-import {useCallback, useMemo, useState} from 'react';
-import {useStoreWithSqlEditor} from '../SqlEditorSlice';
-
-/**
- * Hook to manage SQL tables, their schemas, and sample data
- */
-export function useTableManagement() {
-  // Get data from the store without refs
-  const rawTables = useStoreWithSqlEditor((s) => s.db.tables);
-  const tables = useMemo(
-    () => rawTables.map((t: DataTable) => t.tableName),
-    [rawTables],
-  );
-  const refreshTableSchemas = useStoreWithSqlEditor(
-    (s) => s.db.refreshTableSchemas,
-  );
-
-  // Use the DataTable[] directly without transforming it
-  const tableSchemas = useMemo(() => rawTables || [], [rawTables]);
-
-  const [tablesLoading, setTablesLoading] = useState(false);
-  const [tablesError, setTablesError] = useState<Error | null>(null);
-  const [selectedTable, setSelectedTable] = useState<string | undefined>();
-
-  // Handler for selecting a table
-  const handleSelectTable = useCallback((table: string | undefined) => {
-    setSelectedTable(table);
-  }, []);
-
-  // The fetchTables method now just refreshes the schemas from ProjectStore
-  const fetchTables = useCallback(async () => {
-    try {
-      setTablesLoading(true);
-      setTablesError(null);
-      if (refreshTableSchemas) await refreshTableSchemas();
-    } catch (error) {
-      console.error('Error refreshing tables:', error);
-      setTablesError(error as Error);
-    } finally {
-      setTablesLoading(false);
-    }
-  }, [refreshTableSchemas]);
-
-  return {
-    tables,
-    tablesLoading,
-    tablesError,
-    tableSchemas,
-    selectedTable,
-    fetchTables,
-    handleSelectTable,
-  };
-}
---FILE---
@@ -2,15 +2,42 @@
  * {@include ../README.md}
  * @packageDocumentation
  */
-export {default as CreateTableModal} from './CreateTableModal';
+export {
+  default as CreateTableModal,
+  type CreateTableModalProps,
+} from './components/CreateTableModal';
 export {default as SqlEditor} from './SqlEditor';
 export type {SqlEditorProps as Props} from './SqlEditor';
 export {default as SqlEditorModal} from './SqlEditorModal';
 export {
   createDefaultSqlEditorConfig,
   createSqlEditorSlice,
   SqlEditorSliceConfig,
+  type QueryResult,
 } from './SqlEditorSlice';
 export type {SqlEditorSliceState} from './SqlEditorSlice';
-export {SqlQueryDataSourcesPanel} from './SqlQueryDataSourcesPanel';
-export {SqlMonacoEditor} from './SqlMonacoEditor';
+export {SqlQueryDataSourcesPanel} from './components/SqlQueryDataSourcesPanel';
+export {SqlMonacoEditor, type SqlMonacoEditorProps} from './SqlMonacoEditor';
+export {
+  TableStructurePanel,
+  type TableStructurePanelProps,
+} from './components/TableStructurePanel';
+export {
+  QueryResultPanel,
+  type QueryResultPanelProps,
+} from './components/QueryResultPanel';
+export {
+  SqlEditorHeader,
+  type SqlEditorHeaderProps,
+} from './components/SqlEditorHeader';
+export {
+  SqlReferenceButton,
+  SqlReferenceButtonContent,
+} from './components/SqlReferenceButton';
+export {
+  QueryEditorPanel,
+  type QueryEditorPanelProps,
+} from './components/QueryEditorPanel';
+export {QueryEditorPanelActions} from './components/QueryEditorPanelActions';
+export {QueryEditorPanelTabsList} from './components/QueryEditorPanelTabsList';
+export {QueryEditorPanelEditor} from './components/QueryEditorPanelEditor';
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,17 +1,15 @@
 {
   "name": "@sqlrooms/typedoc-config",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "type": "module",
   "private": true,
   "exports": {
     "default": "./typedoc-base-config.js"
   },
-  "devDependencies": {
-    "typedoc": "^0.27.9",
-    "typedoc-plugin-markdown": "^4.4.2",
-    "typedoc-vitepress-theme": "^1.1.2"
-  },
-  "dependencies": {
-    "typedoc-plugin-zod": "^1.3.1"
+  "peerDependencies": {
+    "typedoc": "0.28.5",
+    "typedoc-plugin-markdown": "4.4.2",
+    "typedoc-plugin-zod": "1.4.1",
+    "typedoc-vitepress-theme": "1.1.2"
   }
 }
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@sqlrooms/typescript-config",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "private": true,
   "publishConfig": {
     "access": "public"
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,8 +1,7 @@
 {
   "name": "@sqlrooms/ui",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -28,37 +27,42 @@
   },
   "dependencies": {
     "@hookform/resolvers": "^3.10.0",
-    "@radix-ui/react-accordion": "^1.2.2",
-    "@radix-ui/react-aspect-ratio": "^1.1.2",
-    "@radix-ui/react-checkbox": "^1.1.3",
-    "@radix-ui/react-collapsible": "^1.1.3",
-    "@radix-ui/react-dialog": "^1.1.4",
-    "@radix-ui/react-dropdown-menu": "^2.1.4",
-    "@radix-ui/react-label": "^2.1.1",
-    "@radix-ui/react-popover": "^1.1.4",
-    "@radix-ui/react-progress": "^1.1.1",
-    "@radix-ui/react-radio-group": "^1.2.4",
-    "@radix-ui/react-select": "^2.1.4",
-    "@radix-ui/react-slider": "^1.2.3",
-    "@radix-ui/react-slot": "^1.1.1",
-    "@radix-ui/react-switch": "^1.1.2",
-    "@radix-ui/react-tabs": "^1.1.2",
-    "@radix-ui/react-toast": "^1.2.5",
-    "@radix-ui/react-toggle": "^1.1.2",
-    "@radix-ui/react-toggle-group": "^1.1.2",
-    "@radix-ui/react-tooltip": "^1.1.6",
+    "@radix-ui/react-accordion": "^1.2.11",
+    "@radix-ui/react-aspect-ratio": "^1.1.7",
+    "@radix-ui/react-checkbox": "^1.3.2",
+    "@radix-ui/react-collapsible": "^1.1.11",
+    "@radix-ui/react-context-menu": "^2.2.15",
+    "@radix-ui/react-dialog": "^1.1.14",
+    "@radix-ui/react-dropdown-menu": "^2.1.15",
+    "@radix-ui/react-label": "^2.1.7",
+    "@radix-ui/react-menubar": "^1.1.15",
+    "@radix-ui/react-popover": "^1.1.14",
+    "@radix-ui/react-progress": "^1.1.7",
+    "@radix-ui/react-radio-group": "^1.3.7",
+    "@radix-ui/react-scroll-area": "^1.2.9",
+    "@radix-ui/react-select": "^2.2.5",
+    "@radix-ui/react-separator": "^1.1.7",
+    "@radix-ui/react-slider": "^1.3.5",
+    "@radix-ui/react-slot": "^1.2.3",
+    "@radix-ui/react-switch": "^1.2.5",
+    "@radix-ui/react-tabs": "^1.1.12",
+    "@radix-ui/react-toast": "^1.2.14",
+    "@radix-ui/react-toggle": "^1.1.9",
+    "@radix-ui/react-toggle-group": "^1.1.10",
+    "@radix-ui/react-tooltip": "^1.2.7",
     "@tailwindcss/typography": "^0.5.16",
     "class-variance-authority": "^0.7.1",
     "clsx": "^2.1.1",
+    "cmdk": "^1.1.1",
     "date-fns": "^4.1.0",
     "lucide-react": "^0.474.0",
     "react-day-picker": "^8.10.1",
-    "react-hook-form": "^7.54.2",
-    "react-resizable-panels": "^2.1.7",
+    "react-hook-form": "^7.57.0",
+    "react-resizable-panels": "^2.1.9",
     "tailwind-merge": "^2.6.0",
     "tailwindcss-animate": "^1.0.7",
     "usehooks-ts": "^3.1.1",
-    "zod": "^3.24.1"
+    "zod": "^3.25.57"
   },
   "peerDependencies": {
     "autoprefixer": "^10.4.20",
---FILE---
@@ -0,0 +1,90 @@
+'use client';
+
+import * as React from 'react';
+import {Check, ChevronsUpDown} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+import {Button} from './button';
+import {
+  Command,
+  CommandEmpty,
+  CommandGroup,
+  CommandInput,
+  CommandItem,
+  CommandList,
+} from './command';
+import {Popover, PopoverContent, PopoverTrigger} from './popover';
+
+const frameworks = [
+  {
+    value: 'next.js',
+    label: 'Next.js',
+  },
+  {
+    value: 'sveltekit',
+    label: 'SvelteKit',
+  },
+  {
+    value: 'nuxt.js',
+    label: 'Nuxt.js',
+  },
+  {
+    value: 'remix',
+    label: 'Remix',
+  },
+  {
+    value: 'astro',
+    label: 'Astro',
+  },
+];
+
+export function ComboboxDemo() {
+  const [open, setOpen] = React.useState(false);
+  const [value, setValue] = React.useState('');
+
+  return (
+    <Popover open={open} onOpenChange={setOpen}>
+      <PopoverTrigger asChild>
+        <Button
+          variant="outline"
+          role="combobox"
+          aria-expanded={open}
+          className="w-[200px] justify-between"
+        >
+          {value
+            ? frameworks.find((framework) => framework.value === value)?.label
+            : 'Select framework...'}
+          <ChevronsUpDown className="ml-2 h-4 w-4 shrink-0 opacity-50" />
+        </Button>
+      </PopoverTrigger>
+      <PopoverContent className="w-[200px] p-0">
+        <Command>
+          <CommandInput placeholder="Search framework..." />
+          <CommandList>
+            <CommandEmpty>No framework found.</CommandEmpty>
+            <CommandGroup>
+              {frameworks.map((framework) => (
+                <CommandItem
+                  key={framework.value}
+                  value={framework.value}
+                  onSelect={(currentValue) => {
+                    setValue(currentValue === value ? '' : currentValue);
+                    setOpen(false);
+                  }}
+                >
+                  <Check
+                    className={cn(
+                      'mr-2 h-4 w-4',
+                      value === framework.value ? 'opacity-100' : 'opacity-0',
+                    )}
+                  />
+                  {framework.label}
+                </CommandItem>
+              ))}
+            </CommandGroup>
+          </CommandList>
+        </Command>
+      </PopoverContent>
+    </Popover>
+  );
+}
---FILE---
@@ -0,0 +1,153 @@
+'use client';
+
+import * as React from 'react';
+import {type DialogProps} from '@radix-ui/react-dialog';
+import {Command as CommandPrimitive} from 'cmdk';
+import {Search} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+import {Dialog, DialogContent} from './dialog';
+
+const Command = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive>
+>(({className, ...props}, ref) => (
+  <CommandPrimitive
+    ref={ref}
+    className={cn(
+      'bg-popover text-popover-foreground flex h-full w-full flex-col overflow-hidden rounded-md',
+      className,
+    )}
+    {...props}
+  />
+));
+Command.displayName = CommandPrimitive.displayName;
+
+const CommandDialog = ({children, ...props}: DialogProps) => {
+  return (
+    <Dialog {...props}>
+      <DialogContent className="overflow-hidden p-0">
+        <Command className="[&_[cmdk-group-heading]]:text-muted-foreground [&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group]:not([hidden])_~[cmdk-group]]:pt-0 [&_[cmdk-group]]:px-2 [&_[cmdk-input-wrapper]_svg]:h-5 [&_[cmdk-input-wrapper]_svg]:w-5 [&_[cmdk-input]]:h-12 [&_[cmdk-item]]:px-2 [&_[cmdk-item]]:py-3 [&_[cmdk-item]_svg]:h-5 [&_[cmdk-item]_svg]:w-5">
+          {children}
+        </Command>
+      </DialogContent>
+    </Dialog>
+  );
+};
+
+const CommandInput = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.Input>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Input>
+>(({className, ...props}, ref) => (
+  <div className="flex items-center border-b px-3" cmdk-input-wrapper="">
+    <Search className="mr-2 h-4 w-4 shrink-0 opacity-50" />
+    <CommandPrimitive.Input
+      ref={ref}
+      className={cn(
+        'placeholder:text-muted-foreground flex h-10 w-full rounded-md bg-transparent py-3 text-sm outline-none disabled:cursor-not-allowed disabled:opacity-50',
+        className,
+      )}
+      {...props}
+    />
+  </div>
+));
+
+CommandInput.displayName = CommandPrimitive.Input.displayName;
+
+const CommandList = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.List>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.List>
+>(({className, ...props}, ref) => (
+  <CommandPrimitive.List
+    ref={ref}
+    className={cn('max-h-[300px] overflow-y-auto overflow-x-hidden', className)}
+    {...props}
+  />
+));
+
+CommandList.displayName = CommandPrimitive.List.displayName;
+
+const CommandEmpty = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.Empty>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Empty>
+>((props, ref) => (
+  <CommandPrimitive.Empty
+    ref={ref}
+    className="py-6 text-center text-sm"
+    {...props}
+  />
+));
+
+CommandEmpty.displayName = CommandPrimitive.Empty.displayName;
+
+const CommandGroup = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.Group>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Group>
+>(({className, ...props}, ref) => (
+  <CommandPrimitive.Group
+    ref={ref}
+    className={cn(
+      'text-foreground [&_[cmdk-group-heading]]:text-muted-foreground overflow-hidden p-1 [&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:py-1.5 [&_[cmdk-group-heading]]:text-xs [&_[cmdk-group-heading]]:font-medium',
+      className,
+    )}
+    {...props}
+  />
+));
+
+CommandGroup.displayName = CommandPrimitive.Group.displayName;
+
+const CommandSeparator = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.Separator>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Separator>
+>(({className, ...props}, ref) => (
+  <CommandPrimitive.Separator
+    ref={ref}
+    className={cn('bg-border -mx-1 h-px', className)}
+    {...props}
+  />
+));
+CommandSeparator.displayName = CommandPrimitive.Separator.displayName;
+
+const CommandItem = React.forwardRef<
+  React.ElementRef<typeof CommandPrimitive.Item>,
+  React.ComponentPropsWithoutRef<typeof CommandPrimitive.Item>
+>(({className, ...props}, ref) => (
+  <CommandPrimitive.Item
+    ref={ref}
+    className={cn(
+      'data-[selected=true]:bg-accent data-[selected=true]:text-accent-foreground relative flex cursor-default select-none items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none data-[disabled=true]:pointer-events-none data-[disabled=true]:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0',
+      className,
+    )}
+    {...props}
+  />
+));
+
+CommandItem.displayName = CommandPrimitive.Item.displayName;
+
+const CommandShortcut = ({
+  className,
+  ...props
+}: React.HTMLAttributes<HTMLSpanElement>) => {
+  return (
+    <span
+      className={cn(
+        'text-muted-foreground ml-auto text-xs tracking-widest',
+        className,
+      )}
+      {...props}
+    />
+  );
+};
+CommandShortcut.displayName = 'CommandShortcut';
+
+export {
+  Command,
+  CommandDialog,
+  CommandInput,
+  CommandList,
+  CommandEmpty,
+  CommandGroup,
+  CommandItem,
+  CommandShortcut,
+  CommandSeparator,
+};
---FILE---
@@ -0,0 +1,200 @@
+'use client';
+
+import * as React from 'react';
+import * as ContextMenuPrimitive from '@radix-ui/react-context-menu';
+import {Check, ChevronRight, Circle} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+
+const ContextMenu = ContextMenuPrimitive.Root;
+
+const ContextMenuTrigger = ContextMenuPrimitive.Trigger;
+
+const ContextMenuGroup = ContextMenuPrimitive.Group;
+
+const ContextMenuPortal = ContextMenuPrimitive.Portal;
+
+const ContextMenuSub = ContextMenuPrimitive.Sub;
+
+const ContextMenuRadioGroup = ContextMenuPrimitive.RadioGroup;
+
+const ContextMenuSubTrigger = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.SubTrigger>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubTrigger> & {
+    inset?: boolean;
+  }
+>(({className, inset, children, ...props}, ref) => (
+  <ContextMenuPrimitive.SubTrigger
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  >
+    {children}
+    <ChevronRight className="ml-auto h-4 w-4" />
+  </ContextMenuPrimitive.SubTrigger>
+));
+ContextMenuSubTrigger.displayName = ContextMenuPrimitive.SubTrigger.displayName;
+
+const ContextMenuSubContent = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.SubContent>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubContent>
+>(({className, ...props}, ref) => (
+  <ContextMenuPrimitive.SubContent
+    ref={ref}
+    className={cn(
+      'bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 z-50 min-w-[8rem] origin-[--radix-context-menu-content-transform-origin] overflow-hidden rounded-md border p-1 shadow-lg',
+      className,
+    )}
+    {...props}
+  />
+));
+ContextMenuSubContent.displayName = ContextMenuPrimitive.SubContent.displayName;
+
+const ContextMenuContent = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.Content>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Content>
+>(({className, ...props}, ref) => (
+  <ContextMenuPrimitive.Portal>
+    <ContextMenuPrimitive.Content
+      ref={ref}
+      className={cn(
+        'bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 z-50 max-h-[--radix-context-menu-content-available-height] min-w-[8rem] origin-[--radix-context-menu-content-transform-origin] overflow-y-auto overflow-x-hidden rounded-md border p-1 shadow-md',
+        className,
+      )}
+      {...props}
+    />
+  </ContextMenuPrimitive.Portal>
+));
+ContextMenuContent.displayName = ContextMenuPrimitive.Content.displayName;
+
+const ContextMenuItem = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.Item>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Item> & {
+    inset?: boolean;
+  }
+>(({className, inset, ...props}, ref) => (
+  <ContextMenuPrimitive.Item
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  />
+));
+ContextMenuItem.displayName = ContextMenuPrimitive.Item.displayName;
+
+const ContextMenuCheckboxItem = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.CheckboxItem>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.CheckboxItem>
+>(({className, children, checked, ...props}, ref) => (
+  <ContextMenuPrimitive.CheckboxItem
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      className,
+    )}
+    checked={checked}
+    {...props}
+  >
+    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
+      <ContextMenuPrimitive.ItemIndicator>
+        <Check className="h-4 w-4" />
+      </ContextMenuPrimitive.ItemIndicator>
+    </span>
+    {children}
+  </ContextMenuPrimitive.CheckboxItem>
+));
+ContextMenuCheckboxItem.displayName =
+  ContextMenuPrimitive.CheckboxItem.displayName;
+
+const ContextMenuRadioItem = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.RadioItem>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.RadioItem>
+>(({className, children, ...props}, ref) => (
+  <ContextMenuPrimitive.RadioItem
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      className,
+    )}
+    {...props}
+  >
+    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
+      <ContextMenuPrimitive.ItemIndicator>
+        <Circle className="h-4 w-4 fill-current" />
+      </ContextMenuPrimitive.ItemIndicator>
+    </span>
+    {children}
+  </ContextMenuPrimitive.RadioItem>
+));
+ContextMenuRadioItem.displayName = ContextMenuPrimitive.RadioItem.displayName;
+
+const ContextMenuLabel = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.Label>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Label> & {
+    inset?: boolean;
+  }
+>(({className, inset, ...props}, ref) => (
+  <ContextMenuPrimitive.Label
+    ref={ref}
+    className={cn(
+      'text-foreground px-2 py-1.5 text-sm font-semibold',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  />
+));
+ContextMenuLabel.displayName = ContextMenuPrimitive.Label.displayName;
+
+const ContextMenuSeparator = React.forwardRef<
+  React.ElementRef<typeof ContextMenuPrimitive.Separator>,
+  React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Separator>
+>(({className, ...props}, ref) => (
+  <ContextMenuPrimitive.Separator
+    ref={ref}
+    className={cn('bg-border -mx-1 my-1 h-px', className)}
+    {...props}
+  />
+));
+ContextMenuSeparator.displayName = ContextMenuPrimitive.Separator.displayName;
+
+const ContextMenuShortcut = ({
+  className,
+  ...props
+}: React.HTMLAttributes<HTMLSpanElement>) => {
+  return (
+    <span
+      className={cn(
+        'text-muted-foreground ml-auto text-xs tracking-widest',
+        className,
+      )}
+      {...props}
+    />
+  );
+};
+ContextMenuShortcut.displayName = 'ContextMenuShortcut';
+
+export {
+  ContextMenu,
+  ContextMenuTrigger,
+  ContextMenuContent,
+  ContextMenuItem,
+  ContextMenuCheckboxItem,
+  ContextMenuRadioItem,
+  ContextMenuLabel,
+  ContextMenuSeparator,
+  ContextMenuShortcut,
+  ContextMenuGroup,
+  ContextMenuPortal,
+  ContextMenuSub,
+  ContextMenuSubContent,
+  ContextMenuSubTrigger,
+  ContextMenuRadioGroup,
+};
---FILE---
@@ -29,10 +29,15 @@ const DialogOverlay = React.forwardRef<
 ));
 DialogOverlay.displayName = DialogPrimitive.Overlay.displayName;
 
+interface DialogContentProps
+  extends React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content> {
+  showCloseButton?: boolean;
+}
+
 const DialogContent = React.forwardRef<
   React.ElementRef<typeof DialogPrimitive.Content>,
-  React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
->(({className, children, ...props}, ref) => (
+  DialogContentProps
+>(({className, children, showCloseButton = true, ...props}, ref) => (
   <DialogPortal>
     <DialogOverlay />
     <DialogPrimitive.Content
@@ -44,10 +49,12 @@ const DialogContent = React.forwardRef<
       {...props}
     >
       {children}
-      <DialogPrimitive.Close className="ring-offset-background focus:ring-ring data-[state=open]:bg-accent data-[state=open]:text-muted-foreground absolute right-4 top-4 rounded-sm opacity-70 transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:pointer-events-none">
-        <X className="h-4 w-4" />
-        <span className="sr-only">Close</span>
-      </DialogPrimitive.Close>
+      {showCloseButton && (
+        <DialogPrimitive.Close className="ring-offset-background focus:ring-ring data-[state=open]:bg-accent data-[state=open]:text-muted-foreground absolute right-4 top-4 rounded-sm opacity-70 transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:pointer-events-none">
+          <X className="h-4 w-4" />
+          <span className="sr-only">Close</span>
+        </DialogPrimitive.Close>
+      )}
     </DialogPrimitive.Content>
   </DialogPortal>
 ));
---FILE---
@@ -20,8 +20,7 @@ const ErrorPane = React.forwardRef<HTMLDivElement, ErrorPaneProps>(
       className,
       embed,
       title = 'Something went wrong',
-      text = `We are sorry, but something unexpected happened. We were notified
-              and will be working on resolving the issue as soon as possible.`,
+      text = `We are sorry, but something unexpected happened.`,
       onRetry,
       actions = false,
       onGoToStart,
---FILE---
@@ -0,0 +1,256 @@
+'use client';
+
+import * as React from 'react';
+import * as MenubarPrimitive from '@radix-ui/react-menubar';
+import {Check, ChevronRight, Circle} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+
+function MenubarMenu({
+  ...props
+}: React.ComponentProps<typeof MenubarPrimitive.Menu>) {
+  return <MenubarPrimitive.Menu {...props} />;
+}
+
+function MenubarGroup({
+  ...props
+}: React.ComponentProps<typeof MenubarPrimitive.Group>) {
+  return <MenubarPrimitive.Group {...props} />;
+}
+
+function MenubarPortal({
+  ...props
+}: React.ComponentProps<typeof MenubarPrimitive.Portal>) {
+  return <MenubarPrimitive.Portal {...props} />;
+}
+
+function MenubarRadioGroup({
+  ...props
+}: React.ComponentProps<typeof MenubarPrimitive.RadioGroup>) {
+  return <MenubarPrimitive.RadioGroup {...props} />;
+}
+
+function MenubarSub({
+  ...props
+}: React.ComponentProps<typeof MenubarPrimitive.Sub>) {
+  return <MenubarPrimitive.Sub data-slot="menubar-sub" {...props} />;
+}
+
+const Menubar = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Root>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Root>
+>(({className, ...props}, ref) => (
+  <MenubarPrimitive.Root
+    ref={ref}
+    className={cn(
+      'bg-background flex h-9 items-center space-x-1 rounded-md border p-1 shadow-sm',
+      className,
+    )}
+    {...props}
+  />
+));
+Menubar.displayName = MenubarPrimitive.Root.displayName;
+
+const MenubarTrigger = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Trigger>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Trigger>
+>(({className, ...props}, ref) => (
+  <MenubarPrimitive.Trigger
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground flex cursor-default select-none items-center rounded-sm px-3 py-1 text-sm font-medium outline-none',
+      className,
+    )}
+    {...props}
+  />
+));
+MenubarTrigger.displayName = MenubarPrimitive.Trigger.displayName;
+
+const MenubarSubTrigger = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.SubTrigger>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubTrigger> & {
+    inset?: boolean;
+  }
+>(({className, inset, children, ...props}, ref) => (
+  <MenubarPrimitive.SubTrigger
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  >
+    {children}
+    <ChevronRight className="ml-auto h-4 w-4" />
+  </MenubarPrimitive.SubTrigger>
+));
+MenubarSubTrigger.displayName = MenubarPrimitive.SubTrigger.displayName;
+
+const MenubarSubContent = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.SubContent>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubContent>
+>(({className, ...props}, ref) => (
+  <MenubarPrimitive.SubContent
+    ref={ref}
+    className={cn(
+      'bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 z-50 min-w-[8rem] origin-[--radix-menubar-content-transform-origin] overflow-hidden rounded-md border p-1 shadow-lg',
+      className,
+    )}
+    {...props}
+  />
+));
+MenubarSubContent.displayName = MenubarPrimitive.SubContent.displayName;
+
+const MenubarContent = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Content>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Content>
+>(
+  (
+    {className, align = 'start', alignOffset = -4, sideOffset = 8, ...props},
+    ref,
+  ) => (
+    <MenubarPrimitive.Portal>
+      <MenubarPrimitive.Content
+        ref={ref}
+        align={align}
+        alignOffset={alignOffset}
+        sideOffset={sideOffset}
+        className={cn(
+          'bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 z-50 min-w-[12rem] origin-[--radix-menubar-content-transform-origin] overflow-hidden rounded-md border p-1 shadow-md',
+          className,
+        )}
+        {...props}
+      />
+    </MenubarPrimitive.Portal>
+  ),
+);
+MenubarContent.displayName = MenubarPrimitive.Content.displayName;
+
+const MenubarItem = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Item>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Item> & {
+    inset?: boolean;
+  }
+>(({className, inset, ...props}, ref) => (
+  <MenubarPrimitive.Item
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  />
+));
+MenubarItem.displayName = MenubarPrimitive.Item.displayName;
+
+const MenubarCheckboxItem = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.CheckboxItem>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.CheckboxItem>
+>(({className, children, checked, ...props}, ref) => (
+  <MenubarPrimitive.CheckboxItem
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      className,
+    )}
+    checked={checked}
+    {...props}
+  >
+    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
+      <MenubarPrimitive.ItemIndicator>
+        <Check className="h-4 w-4" />
+      </MenubarPrimitive.ItemIndicator>
+    </span>
+    {children}
+  </MenubarPrimitive.CheckboxItem>
+));
+MenubarCheckboxItem.displayName = MenubarPrimitive.CheckboxItem.displayName;
+
+const MenubarRadioItem = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.RadioItem>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.RadioItem>
+>(({className, children, ...props}, ref) => (
+  <MenubarPrimitive.RadioItem
+    ref={ref}
+    className={cn(
+      'focus:bg-accent focus:text-accent-foreground relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
+      className,
+    )}
+    {...props}
+  >
+    <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
+      <MenubarPrimitive.ItemIndicator>
+        <Circle className="h-4 w-4 fill-current" />
+      </MenubarPrimitive.ItemIndicator>
+    </span>
+    {children}
+  </MenubarPrimitive.RadioItem>
+));
+MenubarRadioItem.displayName = MenubarPrimitive.RadioItem.displayName;
+
+const MenubarLabel = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Label>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Label> & {
+    inset?: boolean;
+  }
+>(({className, inset, ...props}, ref) => (
+  <MenubarPrimitive.Label
+    ref={ref}
+    className={cn(
+      'px-2 py-1.5 text-sm font-semibold',
+      inset && 'pl-8',
+      className,
+    )}
+    {...props}
+  />
+));
+MenubarLabel.displayName = MenubarPrimitive.Label.displayName;
+
+const MenubarSeparator = React.forwardRef<
+  React.ElementRef<typeof MenubarPrimitive.Separator>,
+  React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Separator>
+>(({className, ...props}, ref) => (
+  <MenubarPrimitive.Separator
+    ref={ref}
+    className={cn('bg-muted -mx-1 my-1 h-px', className)}
+    {...props}
+  />
+));
+MenubarSeparator.displayName = MenubarPrimitive.Separator.displayName;
+
+const MenubarShortcut = ({
+  className,
+  ...props
+}: React.HTMLAttributes<HTMLSpanElement>) => {
+  return (
+    <span
+      className={cn(
+        'text-muted-foreground ml-auto text-xs tracking-widest',
+        className,
+      )}
+      {...props}
+    />
+  );
+};
+MenubarShortcut.displayname = 'MenubarShortcut';
+
+export {
+  Menubar,
+  MenubarMenu,
+  MenubarTrigger,
+  MenubarContent,
+  MenubarItem,
+  MenubarSeparator,
+  MenubarLabel,
+  MenubarCheckboxItem,
+  MenubarRadioGroup,
+  MenubarRadioItem,
+  MenubarPortal,
+  MenubarSubContent,
+  MenubarSubTrigger,
+  MenubarGroup,
+  MenubarSub,
+  MenubarShortcut,
+};
---FILE---
@@ -0,0 +1,117 @@
+import * as React from 'react';
+import {ChevronLeft, ChevronRight, MoreHorizontal} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+import {ButtonProps, buttonVariants} from './button';
+
+const Pagination = ({className, ...props}: React.ComponentProps<'nav'>) => (
+  <nav
+    role="navigation"
+    aria-label="pagination"
+    className={cn('mx-auto flex w-full justify-center', className)}
+    {...props}
+  />
+);
+Pagination.displayName = 'Pagination';
+
+const PaginationContent = React.forwardRef<
+  HTMLUListElement,
+  React.ComponentProps<'ul'>
+>(({className, ...props}, ref) => (
+  <ul
+    ref={ref}
+    className={cn('flex flex-row items-center gap-1', className)}
+    {...props}
+  />
+));
+PaginationContent.displayName = 'PaginationContent';
+
+const PaginationItem = React.forwardRef<
+  HTMLLIElement,
+  React.ComponentProps<'li'>
+>(({className, ...props}, ref) => (
+  <li ref={ref} className={cn('', className)} {...props} />
+));
+PaginationItem.displayName = 'PaginationItem';
+
+type PaginationLinkProps = {
+  isActive?: boolean;
+} & Pick<ButtonProps, 'size'> &
+  React.ComponentProps<'a'>;
+
+const PaginationLink = ({
+  className,
+  isActive,
+  size = 'icon',
+  ...props
+}: PaginationLinkProps) => (
+  <a
+    aria-current={isActive ? 'page' : undefined}
+    className={cn(
+      buttonVariants({
+        variant: isActive ? 'outline' : 'ghost',
+        size,
+      }),
+      className,
+    )}
+    {...props}
+  />
+);
+PaginationLink.displayName = 'PaginationLink';
+
+const PaginationPrevious = ({
+  className,
+  ...props
+}: React.ComponentProps<typeof PaginationLink>) => (
+  <PaginationLink
+    aria-label="Go to previous page"
+    size="default"
+    className={cn('gap-1 pl-2.5', className)}
+    {...props}
+  >
+    <ChevronLeft className="h-4 w-4" />
+    <span>Previous</span>
+  </PaginationLink>
+);
+PaginationPrevious.displayName = 'PaginationPrevious';
+
+const PaginationNext = ({
+  className,
+  ...props
+}: React.ComponentProps<typeof PaginationLink>) => (
+  <PaginationLink
+    aria-label="Go to next page"
+    size="default"
+    className={cn('gap-1 pr-2.5', className)}
+    {...props}
+  >
+    <span>Next</span>
+    <ChevronRight className="h-4 w-4" />
+  </PaginationLink>
+);
+PaginationNext.displayName = 'PaginationNext';
+
+const PaginationEllipsis = ({
+  className,
+  ...props
+}: React.ComponentProps<'span'>) => (
+  <span
+    aria-hidden
+    className={cn('flex h-9 w-9 items-center justify-center', className)}
+    {...props}
+  >
+    <MoreHorizontal className="h-4 w-4" />
+    <span className="sr-only">More pages</span>
+  </span>
+);
+PaginationEllipsis.displayName = 'PaginationEllipsis';
+
+export {
+  Pagination,
+  PaginationContent,
+  PaginationLink,
+  PaginationItem,
+  PaginationPrevious,
+  PaginationNext,
+  PaginationEllipsis,
+};
---FILE---
@@ -15,19 +15,26 @@ const ProgressModal: FC<{
   title?: string;
   loadingStage?: string;
   progress?: number;
+  indeterminate?: boolean;
 }> = (props) => {
-  const {isOpen, title, loadingStage, progress} = props;
-
+  const {isOpen, title, loadingStage, progress, indeterminate} = props;
   return (
     <Dialog open={isOpen} onOpenChange={() => {}}>
-      <DialogContent className="sm:max-w-[425px]">
+      <DialogContent
+        className="rounded-md border-none focus:outline-none sm:max-w-[425px]"
+        showCloseButton={false}
+      >
         <DialogHeader>
           <DialogTitle>{title ?? ''}</DialogTitle>
         </DialogHeader>
         <div className="flex flex-col gap-2">
-          <Progress value={progress} className="w-full" />
+          <Progress
+            value={progress}
+            className="h-2 w-full"
+            indeterminate={indeterminate}
+          />
           <DialogDescription className="text-muted-foreground flex justify-between text-sm">
-            <span>{loadingStage ?? ''}</span>
+            <span className="text-sm">{loadingStage ?? ''}</span>
             {progress ? <span>{progress}%</span> : null}
           </DialogDescription>
         </div>
---FILE---
@@ -5,20 +5,28 @@ import * as ProgressPrimitive from '@radix-ui/react-progress';
 
 import {cn} from '../lib/utils';
 
+interface ProgressProps
+  extends React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root> {
+  indeterminate?: boolean;
+}
+
 const Progress = React.forwardRef<
   React.ElementRef<typeof ProgressPrimitive.Root>,
-  React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root>
->(({className, value, ...props}, ref) => (
+  ProgressProps
+>(({className, value, indeterminate = false, ...props}, ref) => (
   <ProgressPrimitive.Root
     ref={ref}
     className={cn(
-      'bg-primary/20 relative h-2 w-full overflow-hidden rounded-full',
+      'bg-secondary relative h-4 w-full overflow-hidden rounded-full',
       className,
     )}
     {...props}
   >
     <ProgressPrimitive.Indicator
-      className="bg-primary h-full w-full flex-1 transition-all"
+      className={cn(
+        'bg-primary h-full w-full flex-1 transition-all',
+        indeterminate && 'animate-sqlrooms-progress origin-left',
+      )}
       style={{transform: `translateX(-${100 - (value || 0)}%)`}}
     />
   </ProgressPrimitive.Root>
---FILE---
@@ -35,7 +35,7 @@ const ResizableHandle = ({
     {...props}
   >
     {withHandle && (
-      <div className="bg-border z-10 flex h-4 w-3 items-center justify-center rounded-sm border">
+      <div className="bg-border z-20 flex h-4 w-3 items-center justify-center rounded-sm border">
         <GripVertical className="h-2.5 w-2.5" />
       </div>
     )}
---FILE---
@@ -0,0 +1,48 @@
+'use client';
+
+import * as React from 'react';
+import * as ScrollAreaPrimitive from '@radix-ui/react-scroll-area';
+
+import {cn} from '../lib/utils';
+
+const ScrollArea = React.forwardRef<
+  React.ElementRef<typeof ScrollAreaPrimitive.Root>,
+  React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.Root>
+>(({className, children, ...props}, ref) => (
+  <ScrollAreaPrimitive.Root
+    ref={ref}
+    className={cn('relative overflow-hidden', className)}
+    {...props}
+  >
+    <ScrollAreaPrimitive.Viewport className="h-full w-full rounded-[inherit]">
+      {children}
+    </ScrollAreaPrimitive.Viewport>
+    <ScrollBar />
+    <ScrollAreaPrimitive.Corner />
+  </ScrollAreaPrimitive.Root>
+));
+ScrollArea.displayName = ScrollAreaPrimitive.Root.displayName;
+
+const ScrollBar = React.forwardRef<
+  React.ElementRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>,
+  React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>
+>(({className, orientation = 'vertical', ...props}, ref) => (
+  <ScrollAreaPrimitive.ScrollAreaScrollbar
+    ref={ref}
+    orientation={orientation}
+    className={cn(
+      'flex touch-none select-none transition-colors',
+      orientation === 'vertical' &&
+        'h-full w-2.5 border-l border-l-transparent p-[1px]',
+      orientation === 'horizontal' &&
+        'h-2.5 flex-col border-t border-t-transparent p-[1px]',
+      className,
+    )}
+    {...props}
+  >
+    <ScrollAreaPrimitive.ScrollAreaThumb className="bg-border relative flex-1 rounded-full" />
+  </ScrollAreaPrimitive.ScrollAreaScrollbar>
+));
+ScrollBar.displayName = ScrollAreaPrimitive.ScrollAreaScrollbar.displayName;
+
+export {ScrollArea, ScrollBar};
---FILE---
@@ -0,0 +1,31 @@
+'use client';
+
+import * as React from 'react';
+import * as SeparatorPrimitive from '@radix-ui/react-separator';
+
+import {cn} from '../lib/utils';
+
+const Separator = React.forwardRef<
+  React.ElementRef<typeof SeparatorPrimitive.Root>,
+  React.ComponentPropsWithoutRef<typeof SeparatorPrimitive.Root>
+>(
+  (
+    {className, orientation = 'horizontal', decorative = true, ...props},
+    ref,
+  ) => (
+    <SeparatorPrimitive.Root
+      ref={ref}
+      decorative={decorative}
+      orientation={orientation}
+      className={cn(
+        'bg-border shrink-0',
+        orientation === 'horizontal' ? 'h-[1px] w-full' : 'h-full w-[1px]',
+        className,
+      )}
+      {...props}
+    />
+  ),
+);
+Separator.displayName = SeparatorPrimitive.Root.displayName;
+
+export {Separator};
---FILE---
@@ -0,0 +1,140 @@
+'use client';
+
+import * as React from 'react';
+import * as SheetPrimitive from '@radix-ui/react-dialog';
+import {cva, type VariantProps} from 'class-variance-authority';
+import {X} from 'lucide-react';
+
+import {cn} from '../lib/utils';
+
+const Sheet = SheetPrimitive.Root;
+
+const SheetTrigger = SheetPrimitive.Trigger;
+
+const SheetClose = SheetPrimitive.Close;
+
+const SheetPortal = SheetPrimitive.Portal;
+
+const SheetOverlay = React.forwardRef<
+  React.ElementRef<typeof SheetPrimitive.Overlay>,
+  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Overlay>
+>(({className, ...props}, ref) => (
+  <SheetPrimitive.Overlay
+    className={cn(
+      'data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 fixed inset-0 z-50 bg-black/80',
+      className,
+    )}
+    {...props}
+    ref={ref}
+  />
+));
+SheetOverlay.displayName = SheetPrimitive.Overlay.displayName;
+
+const sheetVariants = cva(
+  'fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out',
+  {
+    variants: {
+      side: {
+        top: 'inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top',
+        bottom:
+          'inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom',
+        left: 'inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm',
+        right:
+          'inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm',
+      },
+    },
+    defaultVariants: {
+      side: 'right',
+    },
+  },
+);
+
+interface SheetContentProps
+  extends React.ComponentPropsWithoutRef<typeof SheetPrimitive.Content>,
+    VariantProps<typeof sheetVariants> {}
+
+const SheetContent = React.forwardRef<
+  React.ElementRef<typeof SheetPrimitive.Content>,
+  SheetContentProps
+>(({side = 'right', className, children, ...props}, ref) => (
+  <SheetPortal>
+    <SheetOverlay />
+    <SheetPrimitive.Content
+      ref={ref}
+      className={cn(sheetVariants({side}), className)}
+      {...props}
+    >
+      <SheetPrimitive.Close className="ring-offset-background focus:ring-ring data-[state=open]:bg-secondary absolute right-4 top-4 rounded-sm opacity-70 transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:pointer-events-none">
+        <X className="h-4 w-4" />
+        <span className="sr-only">Close</span>
+      </SheetPrimitive.Close>
+      {children}
+    </SheetPrimitive.Content>
+  </SheetPortal>
+));
+SheetContent.displayName = SheetPrimitive.Content.displayName;
+
+const SheetHeader = ({
+  className,
+  ...props
+}: React.HTMLAttributes<HTMLDivElement>) => (
+  <div
+    className={cn(
+      'flex flex-col space-y-2 text-center sm:text-left',
+      className,
+    )}
+    {...props}
+  />
+);
+SheetHeader.displayName = 'SheetHeader';
+
+const SheetFooter = ({
+  className,
+  ...props
+}: React.HTMLAttributes<HTMLDivElement>) => (
+  <div
+    className={cn(
+      'flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2',
+      className,
+    )}
+    {...props}
+  />
+);
+SheetFooter.displayName = 'SheetFooter';
+
+const SheetTitle = React.forwardRef<
+  React.ElementRef<typeof SheetPrimitive.Title>,
+  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Title>
+>(({className, ...props}, ref) => (
+  <SheetPrimitive.Title
+    ref={ref}
+    className={cn('text-foreground text-lg font-semibold', className)}
+    {...props}
+  />
+));
+SheetTitle.displayName = SheetPrimitive.Title.displayName;
+
+const SheetDescription = React.forwardRef<
+  React.ElementRef<typeof SheetPrimitive.Description>,
+  React.ComponentPropsWithoutRef<typeof SheetPrimitive.Description>
+>(({className, ...props}, ref) => (
+  <SheetPrimitive.Description
+    ref={ref}
+    className={cn('text-muted-foreground text-sm', className)}
+    {...props}
+  />
+));
+SheetDescription.displayName = SheetPrimitive.Description.displayName;
+
+export {
+  Sheet,
+  SheetPortal,
+  SheetOverlay,
+  SheetTrigger,
+  SheetClose,
+  SheetContent,
+  SheetHeader,
+  SheetFooter,
+  SheetTitle,
+  SheetDescription,
+};
---FILE---
@@ -11,7 +11,7 @@ export type TreeNodeData<T> = {
   key: string;
   object: T;
   children?: TreeNodeData<T>[];
-  isOpen?: boolean;
+  isInitialOpen?: boolean;
 };
 
 type TreeProps<T> = {
@@ -45,10 +45,10 @@ type TreeNodeProps<T> = {
 function TreeNode<T>(props: TreeNodeProps<T>): React.ReactElement | null {
   const {treeData, renderNode} = props;
   const {children} = treeData;
-  const [isOpen, setIsOpen] = useState(Boolean(treeData.isOpen));
+  const [isOpen, setIsOpen] = useState(Boolean(treeData.isInitialOpen));
   useEffect(() => {
-    setIsOpen(Boolean(treeData.isOpen));
-  }, [treeData.isOpen]);
+    setIsOpen(Boolean(treeData.isInitialOpen));
+  }, [treeData.isInitialOpen]);
   if (!children) {
     return <>{renderNode(treeData, isOpen)}</>;
   }
---FILE---
@@ -1,4 +1,4 @@
-import {useMemo} from 'react';
+import {RefObject, useMemo} from 'react';
 import {useResizeObserver} from 'usehooks-ts';
 
 /**
@@ -24,7 +24,7 @@ export interface UseAspectRatioDimensionsProps {
   width: number | 'auto';
   height: number | 'auto';
   aspectRatio: number;
-  containerRef: React.RefObject<HTMLElement>;
+  containerRef: React.RefObject<HTMLElement | null>;
 }
 
 /**
@@ -58,7 +58,7 @@ export function useAspectRatioDimensions({
   containerRef,
 }: UseAspectRatioDimensionsProps): Dimensions {
   const {width: containerWidth = 0} = useResizeObserver({
-    ref: containerRef,
+    ref: containerRef as RefObject<HTMLElement>,
     box: 'border-box',
   });
 
---FILE---
@@ -46,7 +46,7 @@ import {useCallback} from 'react';
  * ```
  */
 export const useRelativeCoordinates = (
-  containerRef: React.RefObject<HTMLElement>,
+  containerRef: React.RefObject<HTMLElement | null>,
 ) => {
   return useCallback(
     (x: number, y: number): [number, number] => {
---FILE---
@@ -12,7 +12,10 @@ export * from './components/button';
 export * from './components/calendar';
 export * from './components/card';
 export * from './components/checkbox';
+export * from './components/combobox';
 export * from './components/collapsible';
+export * from './components/command';
+export * from './components/context-menu';
 export * from './components/dialog';
 export * from './components/dropdown-menu';
 export * from './components/editable-text';
@@ -21,12 +24,17 @@ export * from './components/error-pane';
 export * from './components/form';
 export * from './components/input';
 export * from './components/label';
+export * from './components/menu-bar';
+export * from './components/pagination';
 export * from './components/popover';
 export * from './components/progress-modal';
 export * from './components/progress';
 export * from './components/radio-group';
 export * from './components/resizable';
 export * from './components/select';
+export * from './components/scroll-area';
+export * from './components/separator';
+export * from './components/sheet';
 export * from './components/skeleton-pane';
 export * from './components/skeleton';
 export * from './components/slider';
---FILE---
@@ -2,12 +2,10 @@ import {Config} from 'tailwindcss';
 import tailwindAnimate from 'tailwindcss-animate';
 import typography from '@tailwindcss/typography';
 
-export const sqlroomsTailwindPreset = ({
-  prefix = '',
-}: {
-  prefix?: string;
-}): Partial<Config> => ({
-  prefix,
+export const sqlroomsTailwindPreset = (
+  // eslint-disable-next-line @typescript-eslint/no-unused-vars
+  _options?: Record<string, unknown>,
+): Partial<Config> => ({
   darkMode: ['class'],
   theme: {
     extend: {
@@ -140,6 +138,16 @@ export const sqlroomsTailwindPreset = ({
           },
         },
       },
+      keyframes: {
+        'sqlrooms-progress': {
+          '0%': {transform: 'translateX(0) scaleX(0)'},
+          '40%': {transform: 'translateX(0) scaleX(0.4)'},
+          '100%': {transform: 'translateX(100%) scaleX(0.5)'},
+        },
+      },
+      animation: {
+        'sqlrooms-progress': 'sqlrooms-progress 1s infinite linear',
+      },
     },
   },
   plugins: [tailwindAnimate, typography],
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/utils",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -39,7 +38,10 @@
     "@types/d3-format": "^3.0.4",
     "@types/d3-time-format": "^4.0.3",
     "@types/seedrandom": "^3.0.8",
-    "react": "^19.0.0",
     "usehooks-ts": "^3.1.1"
+  },
+  "peerDependencies": {
+    "react": ">=18",
+    "react-dom": ">=18"
   }
 }
---FILE---
@@ -0,0 +1,7 @@
+/**
+ * Function to detect if the user is on a Mac device
+ * @returns boolean indicating if the user is on a Mac
+ */
+export function isMacOS(): boolean {
+  return navigator.platform.toLowerCase().includes('mac');
+}
---FILE---
@@ -82,6 +82,18 @@ export const formatTimeRelative = (d: ConfigType) => {
   return dayjs().to(d);
 };
 
+/**
+ * Formats the current timestamp for use in filenames (filesystem-safe)
+ * @returns Timestamp string in YYYY-MM-DDTHH-mm-ss format
+ * @example
+ * ```ts
+ * formatTimestampForFilename(); // "2024-03-13T14-30-25"
+ * ```
+ */
+export const formatTimestampForFilename = () => {
+  return dayjs().format('YYYY-MM-DDTHH-mm-ss');
+};
+
 /**
  * Extracts and formats an error message for display, removing common prefixes and truncating at first newline
  * @param e - Error object or any other value that can be converted to string
---FILE---
@@ -6,6 +6,7 @@
 export * from './color';
 export * from './format';
 export * from './helpers';
+export {isMacOS} from './browser';
 export * from './random';
 export * from './str';
 export * from './xhr';
---FILE---
@@ -3,6 +3,42 @@
 All notable changes to this project will be documented in this file.
 See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.
 
+## 0.16.2 (2025-06-11)
+
+### Bug Fixes
+
+* Pin apache-arrow to 17 to align with duckdb-wasm ([#68](https://github.com/sqlrooms/sqlrooms/issues/68)) ([dcf973d](https://github.com/sqlrooms/sqlrooms/commit/dcf973de4ba975a326f778509766169faf3ac4b7))
+
+## 0.16.1 (2025-06-11)
+
+### Bug Fixes
+
+* DuckDbSlice: Table schemas loading omitted database and schema ([#67](https://github.com/sqlrooms/sqlrooms/issues/67)) ([8157a9a](https://github.com/sqlrooms/sqlrooms/commit/8157a9ac3367c22643b1af9304f5314e85760a80))
+
+# 0.16.0 (2025-06-10)
+
+### Features
+
+* SqlEditor improvements and schema tree ([#45](https://github.com/sqlrooms/sqlrooms/issues/45)) ([3ca951d](https://github.com/sqlrooms/sqlrooms/commit/3ca951d3115132266414b8cd6302c24d1f95d301))
+
+# 0.15.0 (2025-05-29)
+
+### Features
+
+* Adding more components to ui module ([#64](https://github.com/sqlrooms/sqlrooms/issues/64)) ([b26cca1](https://github.com/sqlrooms/sqlrooms/commit/b26cca1b7c6c9b3bd962715b912e72a0282de655))
+
+# 0.14.0 (2025-05-26)
+
+### Features
+
+* Add `@sqlrooms/discuss` providing basic commenting slice and UI ([#60](https://github.com/sqlrooms/sqlrooms/issues/60)) ([d386bcf](https://github.com/sqlrooms/sqlrooms/commit/d386bcff02cc546bdf39ac63345ff7ebbb9cdb30))
+
+## 0.13.2 (2025-05-23)
+
+### Bug Fixes
+
+* monaco editor force rerender when update theme ([#62](https://github.com/sqlrooms/sqlrooms/issues/62)) ([4851220](https://github.com/sqlrooms/sqlrooms/commit/485122096f3af7a0fe2ab03d146cd3f1e1574528))
+
 ## 0.13.1 (2025-05-18)
 
 ### Bug Fixes
---FILE---
@@ -1,11 +1,10 @@
 {
   "name": "@sqlrooms/vega",
-  "version": "0.13.1",
+  "version": "0.16.2",
   "main": "dist/index.js",
   "types": "dist/index.d.ts",
   "module": "dist/index.js",
   "type": "module",
-  "private": false,
   "author": "Ilya Boyandin <ilya@boyandin.me>",
   "license": "MIT",
   "repository": {
@@ -24,13 +23,13 @@
     "@sqlrooms/ui": "workspace:*",
     "@sqlrooms/utils": "workspace:*",
     "react-vega": "^7.6.0",
-    "vega": "^5.31.0",
+    "vega": "^5.33.0",
     "vega-lite": "^5.23.0",
-    "zod": "^3.24.1"
+    "zod": "^3.25.57"
   },
   "peerDependencies": {
-    "react": "*",
-    "react-dom": "*"
+    "react": ">=18",
+    "react-dom": ">=18"
   },
   "scripts": {
     "dev": "tsc -w",
---FILE---
@@ -99,7 +99,7 @@ export const VegaLiteChart: React.FC<{
 
   useEffect(() => {
     const fetchData = async () => {
-      const result = await connector.query(sqlQuery);
+      const result = await connector.query(sqlQuery).result;
       setData({[DATA_NAME]: arrowTableToJson(result)});
     };
     fetchData();

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description only mentions adding AGENTS.md, but the PR includes 217 files changed with extensive modifications to package.json files, documentation, examples, and source code.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description severely understates the scope, mentioning only AGENTS.md while the PR contains massive changes across 217 files including package updates, documentation changes, and code modifications.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The description only mentions adding AGENTS.md, but the PR includes 217 files changed with over 15,000 lines added, including extensive package.json updates, documentation changes, example applications, and source code modifications that are completely omitted from the description.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [x] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The description only mentions adding AGENTS.md, but the PR includes 217 files changed with over 15,000 lines added, including package.json updates across multiple packages, documentation changes, new example applications, source code modifications, and configuration file updates that are completely omitted from the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
