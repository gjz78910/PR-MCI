# PR Annotation: 3131807380

## 📊 PR Metadata

- **PR ID:** 3131807380
- **PR Number:** #1141
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/microsoft/typescript-go/pull/1141

## 📈 Code Change Statistics

- **Files Changed:** 126
  - Source files: 126
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +1515 / -2709 (total churn: 4224)
- **File types:** .js:62|.diff:62|.go:2

---

## 📝 PR Title

```
Port TypeScript PR #60262: Include non-enumerable keys in __importStar helper
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> This repository is a port of microsoft/TypeScript from TypeScript to Go. Since the port began, the following pull request was applied to microsoft/TypeScript. An equivalent change now needs to be applied here.
> 
> ## PR to port
> - PR link: https://github.com/microsoft/TypeScript/pull/60262
> - Squash commit diff: https://github.com/microsoft/TypeScript/commit/2e4f2c72db36c7473d8c1fec0911a1ad6c45dedc.patch
> 
> ## Instructions
> 
> 1. Use `playwright` to view the PR listed above
> 3. Apply the edits made in that PR to this codebase, translating them from TypeScript to Go.
>    - The change may or may not be applicable. It may have already been ported. Do not make any significant changes outside the scope of the diff. If the change cannot be applied without significant out-of-scope changes, explain why and stop working.
>    - Tip: search for functions and identifiers from the diff to find the right location to apply edits. Some files in microsoft/TypeScript have been split into multiple.
>    - Tip: some changes have already been ported, like changes to diagnostic message text. Tests do not need to be ported as they are imported from the submodule.
> 3. Check that the code builds by running `npx hereby build` in the terminal.
> 4. Run tests. **It is expected that tests will fail due to baseline changes.**
>    - Run `npx hereby test` in a terminal. They should fail with messages about baseline changes.
>      - Tip: to run a single baseline test from the submodule, run `go test ./internal/testrunner -run '^TestSubmodule/NAME_OF_TEST_FILE'`
>    - Run `npx hereby baseline-accept` to adopt the baseline changes.
>    - Run `git diff 'testdata/**/*.diff'`. If your change is correct, these diff files will be reduced or completely deleted.
> 5. Iterate until you are satisfied with your change. Commit everything, including the baseline changes in `testdata`, and open a PR.


Fixes #1119.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

internal/printer/helpers.go|internal/transformers/commonjsmodule_test.go|testdata/baselines/reference/submodule/compiler/esModuleInterop.js|testdata/baselines/reference/submodule/compiler/esModuleInterop.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropDefaultImports.js|testdata/baselines/reference/submodule/compiler/esModuleInteropDefaultImports.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropImportCall.js|testdata/baselines/reference/submodule/compiler/esModuleInteropImportCall.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropImportNamespace.js|testdata/baselines/reference/submodule/compiler/esModuleInteropImportNamespace.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropNamedDefaultImports.js|testdata/baselines/reference/submodule/compiler/esModuleInteropNamedDefaultImports.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropPrettyErrorRelatedInformation.js|testdata/baselines/reference/submodule/compiler/esModuleInteropPrettyErrorRelatedInformation.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropUsesExportStarWhenDefaultPlusNames.js|testdata/baselines/reference/submodule/compiler/esModuleInteropUsesExportStarWhenDefaultPlusNames.js.diff|testdata/baselines/reference/submodule/compiler/esModuleInteropWithExportStar.js|testdata/baselines/reference/submodule/compiler/esModuleInteropWithExportStar.js.diff|testdata/baselines/reference/submodule/compiler/esModuleIntersectionCrash.js|testdata/baselines/reference/submodule/compiler/esModuleIntersectionCrash.js.diff|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=node16,moduleresolution=node16).js|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=node16,moduleresolution=node16).js.diff|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=node16,moduleresolution=nodenext).js|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=node16,moduleresolution=nodenext).js.diff|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=nodenext,moduleresolution=node16).js|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=nodenext,moduleresolution=node16).js.diff|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=nodenext,moduleresolution=nodenext).js|testdata/baselines/reference/submodule/compiler/moduleResolutionWithModule(module=nodenext,moduleresolution=nodenext).js.diff|testdata/baselines/reference/submodule/compiler/symlinkedWorkspaceDependenciesNoDirectLinkGeneratesDeepNonrelativeName.js|testdata/baselines/reference/submodule/compiler/symlinkedWorkspaceDependenciesNoDirectLinkGeneratesDeepNonrelativeName.js.diff|testdata/baselines/reference/submodule/conformance/arbitraryModuleNamespaceIdentifiers_module(module=node16).js|testdata/baselines/reference/submodule/conformance/arbitraryModuleNamespaceIdentifiers_module(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/arbitraryModuleNamespaceIdentifiers_module(module=nodenext).js|testdata/baselines/reference/submodule/conformance/arbitraryModuleNamespaceIdentifiers_module(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=amd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=amd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=commonjs).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=commonjs).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=system).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=system).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=umd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace2(module=umd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=amd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=amd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=commonjs).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=commonjs).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=system).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=system).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=umd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace3(module=umd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=amd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=amd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=commonjs).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=commonjs).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=system).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=system).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=umd).js|testdata/baselines/reference/submodule/conformance/exportAsNamespace4(module=umd).js.diff|testdata/baselines/reference/submodule/conformance/exportAsNamespace_exportAssignment.js|testdata/baselines/reference/submodule/conformance/exportAsNamespace_exportAssignment.js.diff|testdata/baselines/reference/submodule/conformance/exportDefault.js|testdata/baselines/reference/submodule/conformance/exportDefault.js.diff|testdata/baselines/reference/submodule/conformance/importEquals1.js|testdata/baselines/reference/submodule/conformance/importEquals1.js.diff|testdata/baselines/reference/submodule/conformance/importEquals2.js|testdata/baselines/reference/submodule/conformance/importEquals2.js.diff|testdata/baselines/reference/submodule/conformance/intersectionsAndEmptyObjects.js|testdata/baselines/reference/submodule/conformance/intersectionsAndEmptyObjects.js.diff|testdata/baselines/reference/submodule/conformance/nodeModules1(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModules1(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModules1(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModules1(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesConditionalPackageExports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesConditionalPackageExports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesConditionalPackageExports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesConditionalPackageExports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesDeclarationEmitWithPackageExports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesDeclarationEmitWithPackageExports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesDeclarationEmitWithPackageExports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesDeclarationEmitWithPackageExports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionIntoExport(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionIntoExport(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionIntoExport(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionIntoExport(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionNoCycle(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionNoCycle(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionNoCycle(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesImportResolutionNoCycle(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackageExports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackageExports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackageExports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackageExports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackageImports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackageImports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackageImports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackageImports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsExclude(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsExclude(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsExclude(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsExclude(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsTrailers(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsTrailers(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsTrailers(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesPackagePatternExportsTrailers(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesResolveJsonModule(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesResolveJsonModule(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesResolveJsonModule(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesResolveJsonModule(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesTypesVersionPackageExports(module=node16).js|testdata/baselines/reference/submodule/conformance/nodeModulesTypesVersionPackageExports(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodeModulesTypesVersionPackageExports(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodeModulesTypesVersionPackageExports(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodePackageSelfName(module=node16).js|testdata/baselines/reference/submodule/conformance/nodePackageSelfName(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodePackageSelfName(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodePackageSelfName(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/nodePackageSelfNameScoped(module=node16).js|testdata/baselines/reference/submodule/conformance/nodePackageSelfNameScoped(module=node16).js.diff|testdata/baselines/reference/submodule/conformance/nodePackageSelfNameScoped(module=nodenext).js|testdata/baselines/reference/submodule/conformance/nodePackageSelfNameScoped(module=nodenext).js.diff|testdata/baselines/reference/submodule/conformance/verbatimModuleSyntaxRestrictionsCJS.js|testdata/baselines/reference/submodule/conformance/verbatimModuleSyntaxRestrictionsCJS.js.diff

---

## 🔧 Code Patches (Full Diffs)

@@ -163,13 +163,23 @@ var importStarHelper = &EmitHelper{
 	Scoped:       false,
 	Dependencies: []*EmitHelper{createBindingHelper, setModuleDefaultHelper},
 	Priority:     &Priority{2},
-	Text: `var __importStar = (this && this.__importStar) || function (mod) {
-    if (mod && mod.__esModule) return mod;
-    var result = {};
-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-    __setModuleDefault(result, mod);
-    return result;
-};`,
+	Text: `var __importStar = (this && this.__importStar) || (function () {
+    var ownKeys = function(o) {
+        ownKeys = Object.getOwnPropertyNames || function (o) {
+            var ar = [];
+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
+            return ar;
+        };
+        return ownKeys(o);
+    };
+    return function (mod) {
+        if (mod && mod.__esModule) return mod;
+        var result = {};
+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
+        __setModuleDefault(result, mod);
+        return result;
+    };
+})();`,
 }
 
 var importDefaultHelper = &EmitHelper{
---FILE---
@@ -91,13 +91,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {
     o["default"] = v;
 });
-var __importStar = (this && this.__importStar) || function (mod) {
-    if (mod && mod.__esModule) return mod;
-    var result = {};
-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-    __setModuleDefault(result, mod);
-    return result;
-};
+var __importStar = (this && this.__importStar) || (function () {
+    var ownKeys = function(o) {
+        ownKeys = Object.getOwnPropertyNames || function (o) {
+            var ar = [];
+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
+            return ar;
+        };
+        return ownKeys(o);
+    };
+    return function (mod) {
+        if (mod && mod.__esModule) return mod;
+        var result = {};
+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
+        __setModuleDefault(result, mod);
+        return result;
+    };
+})();
 Object.defineProperty(exports, "__esModule", { value: true });
 const a = __importStar(require("other"));`,
 			options: &core.CompilerOptions{ESModuleInterop: core.TSTrue},
---FILE---
@@ -36,13 +36,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -1,34 +1,6 @@
 --- old.esModuleInterop.js
 +++ new.esModuleInterop.js
-@@= skipped -35, +35 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
+@@= skipped -56, +56 lines =@@
      return (mod && mod.__esModule) ? mod : { "default": mod };
  };
  Object.defineProperty(exports, "__esModule", { value: true });
---FILE---
@@ -62,13 +62,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -9,36 +9,7 @@
  module.exports = mod;
  //// [b.js]
  "use strict";
-@@= skipped -20, +20 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
-     return (mod && mod.__esModule) ? mod : { "default": mod };
+@@= skipped -42, +42 lines =@@
  };
  Object.defineProperty(exports, "__esModule", { value: true });
  exports.def = exports.default = void 0;
---FILE---
@@ -27,13 +27,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Promise.resolve().then(() => __importStar(require("./foo"))).then(f => {

     f.default;

 });

---FILE---
@@ -1,34 +1,10 @@
 --- old.esModuleInteropImportCall.js
 +++ new.esModuleInteropImportCall.js
-@@= skipped -26, +26 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -43, +43 lines =@@
+         return result;
+     };
+ })();
 -Promise.resolve().then(function () { return __importStar(require("./foo")); }).then(function (f) {
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Promise.resolve().then(() => __importStar(require("./foo"))).then(f => {
      f.default;
  });
\ No newline at end of file
---FILE---
@@ -28,13 +28,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./foo"));

 foo.default;

---FILE---
@@ -1,33 +1,8 @@
 --- old.esModuleInteropImportNamespace.js
 +++ new.esModuleInteropImportNamespace.js
-@@= skipped -27, +27 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -45, +45 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var foo = __importStar(require("./foo"));
 +const foo = __importStar(require("./foo"));
---FILE---
@@ -40,13 +40,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -22,35 +22,7 @@
  exports.Bar = Bar;
  //// [idx.js]
  "use strict";
-@@= skipped -30, +24 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
+@@= skipped -51, +45 lines =@@
      return (mod && mod.__esModule) ? mod : { "default": mod };
  };
  Object.defineProperty(exports, "__esModule", { value: true });
---FILE---
@@ -28,13 +28,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./foo"));

 function invoke(f) { f(); }

---FILE---
@@ -1,33 +1,8 @@
 --- old.esModuleInteropPrettyErrorRelatedInformation.js
 +++ new.esModuleInteropPrettyErrorRelatedInformation.js
-@@= skipped -27, +27 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -45, +45 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var foo = __importStar(require("./foo"));
 +const foo = __importStar(require("./foo"));
---FILE---
@@ -23,13 +23,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const dep_1 = __importStar(require("./dep"));

 void dep_1.default;

---FILE---
@@ -1,33 +1,8 @@
 --- old.esModuleInteropUsesExportStarWhenDefaultPlusNames.js
 +++ new.esModuleInteropUsesExportStarWhenDefaultPlusNames.js
-@@= skipped -22, +22 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -40, +40 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var dep_1 = __importStar(require("./dep"));
 +const dep_1 = __importStar(require("./dep"));
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __exportStar = (this && this.__exportStar) || function(m, exports) {

     for (var p in m) if (p !== "default" && !Object.prototype.hasOwnProperty.call(exports, p)) __createBinding(exports, m, p);

 };

---FILE---
@@ -1,35 +1,6 @@
 --- old.esModuleInteropWithExportStar.js
 +++ new.esModuleInteropWithExportStar.js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __exportStar = (this && this.__exportStar) || function(m, exports) {
-     for (var p in m) if (p !== "default" && !Object.prototype.hasOwnProperty.call(exports, p)) __createBinding(exports, m, p);
+@@= skipped -51, +51 lines =@@
  };
  Object.defineProperty(exports, "__esModule", { value: true });
  exports.y = exports.x = void 0;
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const mod = __importStar(require("./mod"));

 mod.a;

---FILE---
@@ -1,33 +1,8 @@
 --- old.esModuleIntersectionCrash.js
 +++ new.esModuleIntersectionCrash.js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -47, +47 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var mod = __importStar(require("./mod"));
 +const mod = __importStar(require("./mod"));
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const p = __importStar(require("pkg"));

 p.thing();

---FILE---
@@ -1,33 +0,0 @@
---- old.moduleResolutionWithModule(module=node16,moduleresolution=node16).js
-+++ new.moduleResolutionWithModule(module=node16,moduleresolution=node16).js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- const p = __importStar(require("pkg"));
- p.thing();
\ No newline at end of file
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const p = __importStar(require("pkg"));

 p.thing();

---FILE---
@@ -1,33 +0,0 @@
---- old.moduleResolutionWithModule(module=node16,moduleresolution=nodenext).js
-+++ new.moduleResolutionWithModule(module=node16,moduleresolution=nodenext).js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- const p = __importStar(require("pkg"));
- p.thing();
\ No newline at end of file
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const p = __importStar(require("pkg"));

 p.thing();

---FILE---
@@ -1,33 +0,0 @@
---- old.moduleResolutionWithModule(module=nodenext,moduleresolution=node16).js
-+++ new.moduleResolutionWithModule(module=nodenext,moduleresolution=node16).js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- const p = __importStar(require("pkg"));
- p.thing();
\ No newline at end of file
---FILE---
@@ -30,13 +30,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const p = __importStar(require("pkg"));

 p.thing();

---FILE---
@@ -1,33 +0,0 @@
---- old.moduleResolutionWithModule(module=nodenext,moduleresolution=nodenext).js
-+++ new.moduleResolutionWithModule(module=nodenext,moduleresolution=nodenext).js
-@@= skipped -29, +29 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- const p = __importStar(require("pkg"));
- p.thing();
\ No newline at end of file
---FILE---
@@ -57,13 +57,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.a = void 0;

 const pkg = __importStar(require("package-b"));

---FILE---
@@ -1,37 +1,6 @@
 --- old.symlinkedWorkspaceDependenciesNoDirectLinkGeneratesDeepNonrelativeName.js
 +++ new.symlinkedWorkspaceDependenciesNoDirectLinkGeneratesDeepNonrelativeName.js
-@@= skipped -56, +56 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.a = void 0;
- const pkg = __importStar(require("package-b"));
-@@= skipped -24, +14 lines =@@
+@@= skipped -80, +80 lines =@@
 
 
  //// [index.d.ts]
---FILE---
@@ -50,13 +50,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports["<Z>"] = exports["<Y>"] = exports["<X>"] = void 0;

 const someValue = "someValue";

---FILE---
@@ -1,37 +1,6 @@
 --- old.arbitraryModuleNamespaceIdentifiers_module(module=node16).js
 +++ new.arbitraryModuleNamespaceIdentifiers_module(module=node16).js
-@@= skipped -49, +49 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports["<Z>"] = exports["<Y>"] = exports["<X>"] = void 0;
- const someValue = "someValue";
-@@= skipped -24, +14 lines =@@
+@@= skipped -73, +73 lines =@@
  const arbitraryModuleNamespaceIdentifiers_module_1 = require("./arbitraryModuleNamespaceIdentifiers_module");
  if (arbitraryModuleNamespaceIdentifiers_module_1["<X>"] !== "someValue")
      throw "should be someValue";
---FILE---
@@ -50,13 +50,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports["<Z>"] = exports["<Y>"] = exports["<X>"] = void 0;

 const someValue = "someValue";

---FILE---
@@ -1,37 +1,6 @@
 --- old.arbitraryModuleNamespaceIdentifiers_module(module=nodenext).js
 +++ new.arbitraryModuleNamespaceIdentifiers_module(module=nodenext).js
-@@= skipped -49, +49 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports["<Z>"] = exports["<Y>"] = exports["<X>"] = void 0;
- const someValue = "someValue";
-@@= skipped -24, +14 lines =@@
+@@= skipped -73, +73 lines =@@
  const arbitraryModuleNamespaceIdentifiers_module_1 = require("./arbitraryModuleNamespaceIdentifiers_module");
  if (arbitraryModuleNamespaceIdentifiers_module_1["<X>"] !== "someValue")
      throw "should be someValue";
---FILE---
@@ -39,13 +39,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -69,13 +79,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -21,27 +21,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -24, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -41, +40 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./0"], function (require, exports, ns) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
@@ -50,13 +33,6 @@
 -    ns.a;
 -    ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -67,41 +43,17 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -42, +30 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -42, +40 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./1"], function (require, exports, foo) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
 -    foo = __importStar(foo);
 -    foo.ns.a;
 -    foo.ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -39,13 +39,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -69,13 +79,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -1,64 +1,8 @@
 --- old.exportAsNamespace2(module=commonjs).js
 +++ new.exportAsNamespace2(module=commonjs).js
-@@= skipped -38, +38 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.ns = void 0;
- exports.ns = __importStar(require("./0"));
-@@= skipped -40, +30 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -96, +96 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var foo = __importStar(require("./1"));
 +const foo = __importStar(require("./1"));
---FILE---
@@ -39,13 +39,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -69,13 +79,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -53,13 +53,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -98,13 +108,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -39,13 +39,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -69,13 +79,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -29,27 +29,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -32, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -49, +40 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -66,13 +49,6 @@
 -    ns.a;
 -    ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -83,27 +59,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -50, +30 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -50, +40 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -119,13 +78,6 @@
 -    foo.ns.a;
 -    foo.ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -42,13 +42,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -75,13 +85,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -21,27 +21,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -24, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -41, +40 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./0"], function (require, exports, ns) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
@@ -53,13 +36,6 @@
 -    ns.a;
 -    ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -73,41 +49,17 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -45, +33 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -45, +43 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./1"], function (require, exports, foo) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
 -    foo = __importStar(foo);
 -    foo.ns.a;
 -    foo.ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -42,13 +42,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -75,13 +85,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -1,35 +1,6 @@
 --- old.exportAsNamespace3(module=commonjs).js
 +++ new.exportAsNamespace3(module=commonjs).js
-@@= skipped -41, +41 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.ns = void 0;
+@@= skipped -63, +63 lines =@@
  exports.ns = __importStar(require("./0"));
  ns.a;
  ns.b;
@@ -38,34 +9,9 @@
  ns.a;
  ns.b;
  //// [2.js]
-@@= skipped -43, +33 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -39, +39 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var foo = __importStar(require("./1"));
 +const foo = __importStar(require("./1"));
---FILE---
@@ -42,13 +42,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -75,13 +85,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -57,13 +57,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -105,13 +115,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -42,13 +42,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./0"));

@@ -75,13 +85,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const foo = __importStar(require("./1"));

 foo.ns.a;

---FILE---
@@ -29,27 +29,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -32, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -49, +40 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -69,13 +52,6 @@
 -    ns.a;
 -    ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.ns = void 0;
 +exports.ns = __importStar(require("./0"));
@@ -89,27 +65,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -53, +33 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -53, +43 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -125,13 +84,6 @@
 -    foo.ns.a;
 -    foo.ns.b;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const foo = __importStar(require("./1"));
 +foo.ns.a;
---FILE---
@@ -45,13 +45,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.default = void 0;

 exports.default = __importStar(require("./0"));

@@ -73,13 +83,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const ns = __importStar(require("./0"));

 exports.default = ns;

---FILE---
@@ -21,40 +21,16 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -24, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -41, +40 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./0"], function (require, exports, _0_1) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
 -    exports.default = void 0;
 -    exports.default = __importStar(_0_1);
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.default = void 0;
 +exports.default = __importStar(require("./0"));
@@ -63,40 +39,16 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -40, +28 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -40, +38 lines =@@
+         return result;
+     };
+ })();
 -define(["require", "exports", "./0"], function (require, exports, ns) {
 -    "use strict";
 -    Object.defineProperty(exports, "__esModule", { value: true });
 -    ns = __importStar(ns);
 -    exports.default = ns;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const ns = __importStar(require("./0"));
 +exports.default = ns;
---FILE---
@@ -45,13 +45,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.default = void 0;

 exports.default = __importStar(require("./0"));

@@ -73,13 +83,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const ns = __importStar(require("./0"));

 exports.default = ns;

---FILE---
@@ -1,71 +1,15 @@
 --- old.exportAsNamespace4(module=commonjs).js
 +++ new.exportAsNamespace4(module=commonjs).js
-@@= skipped -44, +44 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.default = void 0;
- exports.default = __importStar(require("./0"));
-@@= skipped -38, +28 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -100, +100 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var ns = __importStar(require("./0"));
 +const ns = __importStar(require("./0"));
  exports.default = ns;
  //// [2.js]
  "use strict";
-@@= skipped -26, +16 lines =@@
+@@= skipped -8, +8 lines =@@
      return (mod && mod.__esModule) ? mod : { "default": mod };
  };
  Object.defineProperty(exports, "__esModule", { value: true });
---FILE---
@@ -45,13 +45,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.default = void 0;

 exports.default = __importStar(require("./0"));

@@ -73,13 +83,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const ns = __importStar(require("./0"));

 exports.default = ns;

---FILE---
@@ -51,13 +51,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.default = void 0;
 +exports.default = __importStar(require("./0"));
@@ -93,13 +103,23 @@
 +}) : function(o, v) {
 +    o["default"] = v;
  });
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
++var __importStar = (this && this.__importStar) || (function () {
++    var ownKeys = function(o) {
++        ownKeys = Object.getOwnPropertyNames || function (o) {
++            var ar = [];
++            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
++            return ar;
++        };
++        return ownKeys(o);
++    };
++    return function (mod) {
++        if (mod && mod.__esModule) return mod;
++        var result = {};
++        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
++        __setModuleDefault(result, mod);
++        return result;
++    };
++})();
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const ns = __importStar(require("./0"));
 +exports.default = ns;
---FILE---
@@ -45,13 +45,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.default = void 0;

 exports.default = __importStar(require("./0"));

@@ -73,13 +83,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const ns = __importStar(require("./0"));

 exports.default = ns;

---FILE---
@@ -29,27 +29,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -32, +23 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -49, +40 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -64,13 +47,6 @@
 -    exports.default = void 0;
 -    exports.default = __importStar(require("./0"));
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +exports.default = void 0;
 +exports.default = __importStar(require("./0"));
@@ -79,27 +55,10 @@
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
      var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -48, +28 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -48, +38 lines =@@
+         return result;
+     };
+ })();
 -(function (factory) {
 -    if (typeof module === "object" && typeof module.exports === "object") {
 -        var v = factory(require, exports);
@@ -114,13 +73,6 @@
 -    var ns = __importStar(require("./0"));
 -    exports.default = ns;
 -});
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +Object.defineProperty(exports, "__esModule", { value: true });
 +const ns = __importStar(require("./0"));
 +exports.default = ns;
---FILE---
@@ -28,13 +28,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.ns = void 0;

 exports.ns = __importStar(require("./a"));

---FILE---
@@ -1,33 +0,0 @@
---- old.exportAsNamespace_exportAssignment.js
-+++ new.exportAsNamespace_exportAssignment.js
-@@= skipped -27, +27 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.ns = void 0;
- exports.ns = __importStar(require("./a"));
\ No newline at end of file
---FILE---
@@ -56,13 +56,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const types = __importStar(require("./a"));

 exports.default = types;

@@ -93,13 +103,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 const types = __importStar(require("./b"));

 new types.default.A(); // Error

---FILE---
@@ -14,41 +14,16 @@
  exports.A = A;
  //// [b.js]
  "use strict";
-@@= skipped -27, +24 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -45, +42 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var types = __importStar(require("./a"));
 +const types = __importStar(require("./a"));
  exports.default = types;
  //// [d.js]
  "use strict";
-@@= skipped -27, +17 lines =@@
+@@= skipped -9, +9 lines =@@
  //// [e.js]
  "use strict";
  Object.defineProperty(exports, "__esModule", { value: true });
@@ -57,34 +32,9 @@
  new types.A(); // Error
  //// [f.js]
  "use strict";
-@@= skipped -20, +20 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
+@@= skipped -38, +38 lines =@@
+     };
+ })();
  Object.defineProperty(exports, "__esModule", { value: true });
 -var types = __importStar(require("./b"));
 +const types = __importStar(require("./b"));
---FILE---
@@ -56,13 +56,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 const types = __importStar(require("./a"));

 module.exports = types;

 //// [d.js]

---FILE---
@@ -14,35 +14,11 @@
  exports.A = A;
  //// [b.js]
  "use strict";
-@@= skipped -27, +24 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -44, +41 lines =@@
+         return result;
+     };
+ })();
 -var types = __importStar(require("./a"));
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +const types = __importStar(require("./a"));
  module.exports = types;
  //// [d.js]
---FILE---
@@ -36,13 +36,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 const a = __importStar(require("./a"));

 module.exports = a;

 //// [c.js]

---FILE---
@@ -14,35 +14,11 @@
  //// [b.js]
  "use strict";
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
-@@= skipped -23, +20 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
+@@= skipped -40, +37 lines =@@
+         return result;
+     };
+ })();
 -var a = __importStar(require("./a"));
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
 +const a = __importStar(require("./a"));
  module.exports = a;
  //// [c.js]
---FILE---
@@ -109,13 +109,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 let x01;

 let x02;

 let x03;

---FILE---
@@ -8,35 +8,4 @@
 -// that contain other object types
  var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
      if (k2 === undefined) k2 = k;
-     var desc = Object.getOwnPropertyDescriptor(m, k);
-@@= skipped -18, +16 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- let x01;
- let x02;
- let x03;
\ No newline at end of file
+     var desc = Object.getOwnPropertyDescriptor(m, k);
\ No newline at end of file
---FILE---
@@ -389,13 +389,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.x = void 0;

 // ESM-format imports below should issue errors

---FILE---
@@ -1,37 +1,6 @@
 --- old.nodeModules1(module=node16).js
 +++ new.nodeModules1(module=node16).js
-@@= skipped -388, +388 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.x = void 0;
- // ESM-format imports below should issue errors
-@@= skipped -284, +274 lines =@@
+@@= skipped -672, +672 lines =@@
 
 
  //// [index.d.ts]
---FILE---
@@ -389,13 +389,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.x = void 0;

 // ESM-format imports below should issue errors

---FILE---
@@ -1,37 +1,6 @@
 --- old.nodeModules1(module=nodenext).js
 +++ new.nodeModules1(module=nodenext).js
-@@= skipped -388, +388 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.x = void 0;
- // ESM-format imports below should issue errors
-@@= skipped -284, +274 lines =@@
+@@= skipped -672, +672 lines =@@
 
 
  //// [index.d.ts]
---FILE---
@@ -156,13 +156,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjs = __importStar(require("package/cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesConditionalPackageExports(module=node16).js
-+++ new.nodeModulesConditionalPackageExports(module=node16).js
-@@= skipped -155, +155 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjs = __importStar(require("package/cjs"));
\ No newline at end of file
---FILE---
@@ -156,13 +156,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjs = __importStar(require("package/cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesConditionalPackageExports(module=nodenext).js
-+++ new.nodeModulesConditionalPackageExports(module=nodenext).js
-@@= skipped -155, +155 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjs = __importStar(require("package/cjs"));
\ No newline at end of file
---FILE---
@@ -123,13 +123,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.f = exports.e = exports.d = exports.c = exports.b = exports.a = void 0;

 // cjs format file

---FILE---
@@ -1,37 +1,6 @@
 --- old.nodeModulesDeclarationEmitWithPackageExports(module=node16).js
 +++ new.nodeModulesDeclarationEmitWithPackageExports(module=node16).js
-@@= skipped -122, +122 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.f = exports.e = exports.d = exports.c = exports.b = exports.a = void 0;
- // cjs format file
-@@= skipped -49, +39 lines =@@
+@@= skipped -171, +171 lines =@@
 
 
  //// [index.d.mts]
---FILE---
@@ -123,13 +123,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 exports.f = exports.e = exports.d = exports.c = exports.b = exports.a = void 0;

 // cjs format file

---FILE---
@@ -1,37 +1,6 @@
 --- old.nodeModulesDeclarationEmitWithPackageExports(module=nodenext).js
 +++ new.nodeModulesDeclarationEmitWithPackageExports(module=nodenext).js
-@@= skipped -122, +122 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- exports.f = exports.e = exports.d = exports.c = exports.b = exports.a = void 0;
- // cjs format file
-@@= skipped -49, +39 lines =@@
+@@= skipped -171, +171 lines =@@
 
 
  //// [index.d.mts]
---FILE---
@@ -41,13 +41,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const type = __importStar(require("#type"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesImportResolutionIntoExport(module=node16).js
-+++ new.nodeModulesImportResolutionIntoExport(module=node16).js
-@@= skipped -40, +40 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const type = __importStar(require("#type"));
\ No newline at end of file
---FILE---
@@ -41,13 +41,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const type = __importStar(require("#type"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesImportResolutionIntoExport(module=nodenext).js
-+++ new.nodeModulesImportResolutionIntoExport(module=nodenext).js
-@@= skipped -40, +40 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const type = __importStar(require("#type"));
\ No newline at end of file
---FILE---
@@ -49,13 +49,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const type = __importStar(require("#type"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesImportResolutionNoCycle(module=node16).js
-+++ new.nodeModulesImportResolutionNoCycle(module=node16).js
-@@= skipped -48, +48 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const type = __importStar(require("#type"));
\ No newline at end of file
---FILE---
@@ -49,13 +49,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const type = __importStar(require("#type"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesImportResolutionNoCycle(module=nodenext).js
-+++ new.nodeModulesImportResolutionNoCycle(module=nodenext).js
-@@= skipped -48, +48 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const type = __importStar(require("#type"));
\ No newline at end of file
---FILE---
@@ -120,13 +120,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjs = __importStar(require("package/cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackageExports(module=node16).js
-+++ new.nodeModulesPackageExports(module=node16).js
-@@= skipped -119, +119 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjs = __importStar(require("package/cjs"));
\ No newline at end of file
---FILE---
@@ -120,13 +120,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjs = __importStar(require("package/cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackageExports(module=nodenext).js
-+++ new.nodeModulesPackageExports(module=nodenext).js
-@@= skipped -119, +119 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjs = __importStar(require("package/cjs"));
\ No newline at end of file
---FILE---
@@ -63,13 +63,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const cjs = __importStar(require("#cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackageImports(module=node16).js
-+++ new.nodeModulesPackageImports(module=node16).js
-@@= skipped -62, +62 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const cjs = __importStar(require("#cjs"));
\ No newline at end of file
---FILE---
@@ -63,13 +63,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const cjs = __importStar(require("#cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackageImports(module=nodenext).js
-+++ new.nodeModulesPackageImports(module=nodenext).js
-@@= skipped -62, +62 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const cjs = __importStar(require("#cjs"));
\ No newline at end of file
---FILE---
@@ -99,13 +99,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/index"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExports(module=node16).js
-+++ new.nodeModulesPackagePatternExports(module=node16).js
-@@= skipped -98, +98 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/index"));
\ No newline at end of file
---FILE---
@@ -99,13 +99,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/index"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExports(module=nodenext).js
-+++ new.nodeModulesPackagePatternExports(module=nodenext).js
-@@= skipped -98, +98 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/index"));
\ No newline at end of file
---FILE---
@@ -156,13 +156,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/exclude/index"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExportsExclude(module=node16).js
-+++ new.nodeModulesPackagePatternExportsExclude(module=node16).js
-@@= skipped -155, +155 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/exclude/index"));
\ No newline at end of file
---FILE---
@@ -156,13 +156,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/exclude/index"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExportsExclude(module=nodenext).js
-+++ new.nodeModulesPackagePatternExportsExclude(module=nodenext).js
-@@= skipped -155, +155 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/exclude/index"));
\ No newline at end of file
---FILE---
@@ -99,13 +99,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/index.cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExportsTrailers(module=node16).js
-+++ new.nodeModulesPackagePatternExportsTrailers(module=node16).js
-@@= skipped -98, +98 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/index.cjs"));
\ No newline at end of file
---FILE---
@@ -99,13 +99,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const cjsi = __importStar(require("inner/cjs/index.cjs"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesPackagePatternExportsTrailers(module=nodenext).js
-+++ new.nodeModulesPackagePatternExportsTrailers(module=nodenext).js
-@@= skipped -98, +98 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const cjsi = __importStar(require("inner/cjs/index.cjs"));
\ No newline at end of file
---FILE---
@@ -50,13 +50,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -14,38 +14,7 @@
  //// [index.js]
  import pkg from "./package.json" with { type: "json" };
  export const name = pkg.name;
-@@= skipped -31, +24 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
-     return (mod && mod.__esModule) ? mod : { "default": mod };
- };
-@@= skipped -52, +42 lines =@@
+@@= skipped -83, +76 lines =@@
      name: string;
      version: string;
      type: string;
---FILE---
@@ -50,13 +50,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -14,38 +14,7 @@
  //// [index.js]
  import pkg from "./package.json" with { type: "json" };
  export const name = pkg.name;
-@@= skipped -31, +24 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
-     return (mod && mod.__esModule) ? mod : { "default": mod };
- };
-@@= skipped -52, +42 lines =@@
+@@= skipped -83, +76 lines =@@
      name: string;
      version: string;
      type: string;
---FILE---
@@ -77,13 +77,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const mod = __importStar(require("inner"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesTypesVersionPackageExports(module=node16).js
-+++ new.nodeModulesTypesVersionPackageExports(module=node16).js
-@@= skipped -76, +76 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const mod = __importStar(require("inner"));
\ No newline at end of file
---FILE---
@@ -77,13 +77,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const mod = __importStar(require("inner"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodeModulesTypesVersionPackageExports(module=nodenext).js
-+++ new.nodeModulesTypesVersionPackageExports(module=nodenext).js
-@@= skipped -76, +76 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const mod = __importStar(require("inner"));
\ No newline at end of file
---FILE---
@@ -46,13 +46,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const self = __importStar(require("package"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodePackageSelfName(module=node16).js
-+++ new.nodePackageSelfName(module=node16).js
-@@= skipped -45, +45 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const self = __importStar(require("package"));
\ No newline at end of file
---FILE---
@@ -46,13 +46,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // esm format file

 const self = __importStar(require("package"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodePackageSelfName(module=nodenext).js
-+++ new.nodePackageSelfName(module=nodenext).js
-@@= skipped -45, +45 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // esm format file
- const self = __importStar(require("package"));
\ No newline at end of file
---FILE---
@@ -46,13 +46,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const self = __importStar(require("@scope/package"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodePackageSelfNameScoped(module=node16).js
-+++ new.nodePackageSelfNameScoped(module=node16).js
-@@= skipped -45, +45 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const self = __importStar(require("@scope/package"));
\ No newline at end of file
---FILE---
@@ -46,13 +46,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 Object.defineProperty(exports, "__esModule", { value: true });

 // cjs format file

 const self = __importStar(require("@scope/package"));

---FILE---
@@ -1,33 +0,0 @@
---- old.nodePackageSelfNameScoped(module=nodenext).js
-+++ new.nodePackageSelfNameScoped(module=nodenext).js
-@@= skipped -45, +45 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- Object.defineProperty(exports, "__esModule", { value: true });
- // cjs format file
- const self = __importStar(require("@scope/package"));
\ No newline at end of file
---FILE---
@@ -74,13 +74,23 @@ var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (
 }) : function(o, v) {

     o["default"] = v;

 });

-var __importStar = (this && this.__importStar) || function (mod) {

-    if (mod && mod.__esModule) return mod;

-    var result = {};

-    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);

-    __setModuleDefault(result, mod);

-    return result;

-};

+var __importStar = (this && this.__importStar) || (function () {

+    var ownKeys = function(o) {

+        ownKeys = Object.getOwnPropertyNames || function (o) {

+            var ar = [];

+            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;

+            return ar;

+        };

+        return ownKeys(o);

+    };

+    return function (mod) {

+        if (mod && mod.__esModule) return mod;

+        var result = {};

+        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);

+        __setModuleDefault(result, mod);

+        return result;

+    };

+})();

 var __importDefault = (this && this.__importDefault) || function (mod) {

     return (mod && mod.__esModule) ? mod : { "default": mod };

 };

---FILE---
@@ -1,33 +0,0 @@
---- old.verbatimModuleSyntaxRestrictionsCJS.js
-+++ new.verbatimModuleSyntaxRestrictionsCJS.js
-@@= skipped -73, +73 lines =@@
- }) : function(o, v) {
-     o["default"] = v;
- });
--var __importStar = (this && this.__importStar) || (function () {
--    var ownKeys = function(o) {
--        ownKeys = Object.getOwnPropertyNames || function (o) {
--            var ar = [];
--            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
--            return ar;
--        };
--        return ownKeys(o);
--    };
--    return function (mod) {
--        if (mod && mod.__esModule) return mod;
--        var result = {};
--        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
--        __setModuleDefault(result, mod);
--        return result;
--    };
--})();
-+var __importStar = (this && this.__importStar) || function (mod) {
-+    if (mod && mod.__esModule) return mod;
-+    var result = {};
-+    if (mod != null) for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
-+    __setModuleDefault(result, mod);
-+    return result;
-+};
- var __importDefault = (this && this.__importDefault) || function (mod) {
-     return (mod && mod.__esModule) ? mod : { "default": mod };
- };
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states it ports TypeScript PR #60262 to include non-enumerable keys in __importStar helper, and the code changes modify __importStar to use ownKeys with Object.getOwnPropertyNames to capture non-enumerable properties.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description clearly explains the porting task and the code implementation correctly replaces the for...in loop with ownKeys function that uses Object.getOwnPropertyNames to include non-enumerable keys, matching the stated goal.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately describes porting the TypeScript change to include non-enumerable keys, and the code changes implement this by modifying __importStar helper to use ownKeys with Object.getOwnPropertyNames instead of for...in iteration.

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
