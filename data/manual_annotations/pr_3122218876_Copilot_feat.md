# PR Annotation: 3122218876

## 📊 PR Metadata

- **PR ID:** 3122218876
- **PR Number:** #5144
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/microsoft/msquic/pull/5144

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
[WIP] Use clang-format to consistently format the codebase
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ### Describe the feature you'd like supported
> 
> We should use clang-format to format the codebase to easily keep a consistent style in the codebase and in contributions.
> 
> 
> 
> ### Proposed solution
> 
> - Create a .clang-format matching the style of the existing codebase as closely as possible
>    - We should target less than 10% of line changed
> - Update the CI on PRs to check that the format is correct (output of clang-format is empty) 
> 
> ### Additional context
> 
> Here is a base clang-format file that can serve as a base and be modified
> 
> ```
> ---
> Language: Cpp
> # BasedOnStyle: LLVM
> 
> AccessModifierOffset: -4
> AlignAfterOpenBracket: AlwaysBreak
> AlignConsecutiveAssignments: false
> AlignEscapedNewlines: DontAlign
> AlignOperands: true
> AlignTrailingComments: true
> AllowAllParametersOfDeclarationOnNextLine: true
> AllowShortBlocksOnASingleLine: false
> AllowShortCaseLabelsOnASingleLine: false
> AllowShortFunctionsOnASingleLine: None
> AllowShortIfStatementsOnASingleLine: false
> AllowShortLambdasOnASingleLine: Empty
> AllowShortLoopsOnASingleLine: false
> AlwaysBreakAfterDefinitionReturnType: None
> AlwaysBreakAfterReturnType: None
> AlwaysBreakBeforeMultilineStrings: true
> AlwaysBreakTemplateDeclarations: true
> BinPackArguments: false
> BinPackParameters: false
> BraceWrapping:
>   AfterCaseLabel: true
>   AfterClass: true
>   AfterControlStatement: true
>   AfterEnum: true
>   AfterFunction: true
>   AfterNamespace: true
>   AfterStruct: true
>   AfterUnion: true
>   AfterExternBlock: true
>   BeforeCatch: true
>   BeforeElse: true
>   SplitEmptyFunction: true
>   SplitEmptyRecord: true
>   SplitEmptyNamespace: true
> BreakBeforeBinaryOperators: None
> BreakBeforeBraces: Custom
> BreakBeforeTernaryOperators: true
> BreakConstructorInitializers: AfterColon
> BreakStringLiterals: false
> ColumnLimit: 130
> CommentPragmas: '^ IWYU pragma:'
> CompactNamespaces: true
> ConstructorInitializerAllOnOneLineOrOnePerLine: true
> ConstructorInitializerIndentWidth: 4
> ContinuationIndentWidth: 4
> Cpp11BracedListStyle: true
> DerivePointerAlignment: false
> DisableFormat: false
> FixNamespaceComments: true
> ForEachMacros: [ foreach, Q_FOREACH, BOOST_FOREACH ]
> IncludeBlocks: Regroup
> IndentCaseLabels: false
> IncludeCategories:
>   - Regex: '^"(stdafx.h|pch.h|precomp.h)"$'
>     Priority: -1
> IndentWidth: 4
> IndentWrappedFunctionNames: false
> KeepEmptyLinesAtTheStartOfBlocks: true
> MacroBlockBegin: '^BEGIN_COM_MAP$|^BEGIN_CONNECTION_POINT_MAP$|^BEGIN_HELPER_NODEMAP$|^BEGIN_MODULE$|^BEGIN_MSG_MAP$|^BEGIN_OBJECT_MAP$|^BEGIN_TEST_CLASS$|^BEGIN_TEST_METHOD$|^BEGIN_TEST_METHOD_PROPERTIES$'
> MacroBlockEnd: '^END_COM_MAP$|^END_CONNECTION_POINT_MAP$|^END_HELPER_NODEMAP$|^END_MODULE$|^END_MSG_MAP$|^END_OBJECT_MAP$|^END_TEST_CLASS$|^END_TEST_METHOD$|^END_TEST_METHOD_PROPERTIES$'
> MaxEmptyLinesToKeep: 1
> NamespaceIndentation: Inner
> ObjCBlockIndentWidth: 2
> ObjCSpaceAfterProperty: false
> ObjCSpaceBeforeProtocolList: true
> PenaltyBreakBeforeFirstCallParameter: 19
> PenaltyBreakComment: 300
> PenaltyBreakFirstLessLess: 120
> PenaltyBreakString: 2000
> PenaltyExcessCharacter: 2
> PenaltyReturnTypeOnItsOwnLine: 1000
> PointerAlignment: Left
> SortIncludes: false
> SpaceAfterCStyleCast: false
> SpaceBeforeAssignmentOperators: true
> SpaceBeforeParens: ControlStatements
> SpaceInEmptyParentheses: false
> SpacesBeforeTrailingComments: 1
> SpacesInAngles: Never
> SpacesInContainerLiterals: true
> SpacesInCStyleCastParentheses: false
> SpacesInParentheses: false
> SpacesInSquareBrackets: false
> Standard: Latest
> TabWidth: 4
> UseTab: Never
> 
> AttributeMacros: [
>   CALLBACK,
> ]
> 
> StatementMacros: [
>   _Acquires_exclusive_lock_,
>   _Acquires_lock_,
>   _Acquires_nonreentrant_lock_,
>   _Acquires_shared_lock_,
>   _Analysis_assume_smart_lock_acquired_,
>   _Analysis_assume_smart_lock_released_,
>   _Create_lock_level_,
>   _Detaches_lock_,
>   _Function_class_,
>   _Global_cancel_spin_lock_,
>   _Global_critical_region_,
>   _Global_interlock_,
>   _Global_priority_region_,
>   _Has_lock_kind_,
>   _Has_lock_level_,
>   _IRQL_always_function_max_,
>   _IRQL_always_function_min_,
>   _IRQL_raises_,
>   _IRQL_requires_,
>   _IRQL_requires_max_,
>   _IRQL_requires_min_,
>   _IRQL_requires_same_,
>   _IRQL_restores_,
>   _IRQL_restores_global_,
>   _IRQL_saves_,
>   _IRQL_saves_global_,
>   _Lock_level_order_,
>   _Moves_lock_,
>   _Must_inspect_result_,
>   _No_competing_thread_,
>   _Post_same_lock_,
>   _Post_writable_byte_size_,
>   _Pre_satisfies_,
>   _Releases_exclusive_lock_,
>   _Releases_lock_,
>   _Releases_nonreentrant_lock_,
>   _Releases_shared_lock_,
>   _Replaces_lock_,
>   _Requires_exclusive_lock_held_,
>   _Requires_lock_held_,
>   _Requires_lock_not_held_,
>   _Requires_no_locks_held_,
>   _Requires_shared_lock_held_,
>   _Ret_maybenull_,
>   _Ret_range_,
>   _Struct_size_bytes_,
>   _Success_,
>   _Swaps_locks_,
>   _Use_decl_annotations_,
>   _When_,
> 
>   DECLARE_ORDINAL_MAP,
>   DECLARE_PROCNAME_MAP,
>   DEFINE_ORDINAL_ENTRIES,
>   DEFINE_ORDINAL_ENTRIES_ALTNAME,
>   DEFINE_ORDINAL_ENTRIES_APISET,
>   DEFINE_ORDINAL_MAP,
>   DEFINE_PROCNAME_ENTRIES,
>   DEFINE_PROCNAME_ENTRIES_ALTNAME,
>   DEFINE_PROCNAME_ENTRIES_APISET,
>   DEFINE_PROCNAME_MAP,
>   DLOENTRY,
>   DLOENTRY_APISET,
>   DLPENTRY,
>   DLPENTRY_APISET,
> 
>   RpcEndExcept,
> 
>   ActivatableClass,
>   ActivatableClassWithFactory,
>   ActivatableClassWithFactoryEx,
>   ActivatableStaticOnlyFactory,
>   ActivatableStaticOnlyFactoryEx,
>   CoCreatableClass,
>   CoCreatableClassWithFactory,
>   CoCreatableClassWithFactoryEx,
>   TEST_CLASS,
>   TEST_METHOD  
> ]
> 
> TypenameMacros: [
>   IFACEMETHOD,
>   STDMETHOD,
>   STDAPI_,
> ]
> ---
> Language: CSharp
> AlignAfterOpenBracket: AlwaysBreak
> AllowShortBlocksOnASingleLine: false
> AllowShortCaseLabelsOnASingleLine: false
> AllowShortFunctionsOnASingleLine: None
> AllowShortIfStatementsOnASingleLine: false
> AllowShortLoopsOnASingleLine: false
> BraceWrapping:
>   AfterCaseLabel: true
>   AfterClass: true
>   AfterControlStatement: true
>   AfterEnum: true
>   AfterFunction: true
>   AfterNamespace: true
>   AfterStruct: true
>   BeforeCatch: true
>   BeforeElse: true
>   SplitEmptyFunction: true
>   SplitEmptyRecord: true
>   SplitEmptyNamespace: true
> BreakBeforeBraces: Custom
> ColumnLimit: 130
> DerivePointerAlignment: false
> IndentWidth: 4
> PenaltyBreakBeforeFirstCallParameter: 19
> PenaltyBreakComment: 300
> PenaltyBreakFirstLessLess: 120
> PenaltyBreakString: 2000
> PenaltyExcessCharacter: 2
> PenaltyReturnTypeOnItsOwnLine: 1000
> PointerAlignment: Left
> TabWidth: 4
> UseTab: Never
> ...
> 
> ```


Fixes #5143.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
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

**Notes (brief reason):** The PR description proposes implementing clang-format configuration and CI checks, but shows zero files changed, indicating no actual implementation despite the detailed proposal.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description includes a comprehensive clang-format configuration and states "Fixes #5143", but the PR contains no code changes, making this a work-in-progress placeholder with no implementation.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree this is phantom changes - the PR description contains a detailed feature proposal for clang-format integration but has zero file or line changes, indicating the work was never implemented despite the comprehensive description.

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

The PR description includes a detailed proposal to implement clang-format with a complete configuration file and states it will "Fixes #5143", but the code statistics show 0 files changed and 0 lines modified, indicating no actual implementation was committed despite the comprehensive feature description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
