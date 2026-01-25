# PR Annotation: 3081999258

## 📊 PR Metadata

- **PR ID:** 3081999258
- **PR Number:** #115857
- **Agent:** GitHub Copilot
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/dotnet/runtime/pull/115857

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 8
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +10 / -104 (total churn: 114)
- **File types:** .csproj:4|.cs:3|.projitems:1

---

## 📝 PR Title

```
Use new TypeName methods in runtime tools
```

## 📄 PR Description (Body)

```
This PR replaces the usage of the now-deprecated `TypeNameHelpers` utility class with the newer `TypeName` class methods and properties in the runtime tools. The changes include:

1. Delete the `TypeNameHelpers.cs` file from `src/libraries/Common/src/System/Reflection/Metadata`
2. Remove references to this file from all project files:
   - `ILCompiler.TypeSystem.csproj`
   - `ILCompiler.Trimming.Tests.csproj`
   - `ILCompiler.Compiler.csproj`
   - `Mono.Linker.csproj`
3. Replace all calls to `TypeNameHelpers.Unescape` with `TypeName.Unescape`
4. Replace usages of `TypeNameHelpers.Split` tuple returns with direct access to `TypeName.Namespace` and `TypeName.Name` properties

The changes are minimal and focused only on the required updates. No functional changes were made, as the implementations in `TypeName` provide identical functionality to what was in `TypeNameHelpers`.

Fixes #112376.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `pkgs.dev.azure.com`
>   - Triggering command: `/home/REDACTED/work/runtime/runtime/.dotnet/dotnet msbuild /m /nologo /clp:Summary /v:minimal /nr:true /warnaserror /p:TreatWarningsAsErrors=true /p:ContinuousIntegrationBuild=false /home/REDACTED/work/runtime/runtime/artifacts/toolset/restore.proj /t:__WriteToolsetLocation /clp:ErrorsOnly;NoSummary /p:__ToolsetLocationOutputFile=/home/REDACTED/work/runtime/runtime/artifacts/toolset/10.0.0-beta.25260.104.txt ` (dns block)
>   - Triggering command: `./.dotnet/dotnet build src/coreclr/tools/aot/ILCompiler.TypeSystem/ILCompiler.TypeSystem.csproj ` (dns block)
>   - Triggering command: `/home/REDACTED/work/_temp/ghcca-node/node/bin/node /home/REDACTED/work/_temp/copilot-developer-action-main/dist/index.js ` (dns block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>


---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/coreclr/tools/Common/TypeSystem/Common/Utilities/CustomAttributeTypeNameParser.cs|src/coreclr/tools/aot/ILCompiler.Compiler/ILCompiler.Compiler.csproj|src/coreclr/tools/aot/ILCompiler.Trimming.Tests/ILCompiler.Trimming.Tests.csproj|src/coreclr/tools/aot/ILCompiler.TypeSystem/ILCompiler.TypeSystem.csproj|src/libraries/Common/src/System/Reflection/Metadata/TypeNameHelpers.cs|src/tools/illink/src/linker/Linker/TypeNameResolver.cs|src/tools/illink/src/linker/Mono.Linker.csproj|src/coreclr/tools/ILVerification/ILVerification.projitems

---

## 🔧 Code Patches (Full Diffs)

@@ -179,10 +179,10 @@ private TypeDesc GetSimpleTypeFromModule(TypeName typeName, ModuleDesc module)
                     TypeDesc type = GetSimpleTypeFromModule(typeName.DeclaringType, module);
                     if (type == null)
                         return null;
-                    return ((MetadataType)type).GetNestedType(TypeNameHelpers.Unescape(typeName.Name));
+                    return ((MetadataType)type).GetNestedType(TypeName.Unescape(typeName.Name));
                 }
 
-                string fullName = TypeNameHelpers.Unescape(typeName.FullName);
+                string fullName = TypeName.Unescape(typeName.FullName);
 
                 if (_canonGenericResolver != null)
                 {
@@ -191,7 +191,8 @@ private TypeDesc GetSimpleTypeFromModule(TypeName typeName, ModuleDesc module)
                         return canonType;
                 }
 
-                (string typeNamespace, string name) = TypeNameHelpers.Split(fullName);
+                string typeNamespace = typeName.Namespace;
+                string name = typeName.Name;
 
                 return module.GetType(typeNamespace, name, throwIfNotFound: false);
             }
---FILE---
@@ -394,9 +394,6 @@
     <Compile Include="Compiler\Dataflow\TrimAnalysisMethodCallPattern.cs" />
     <Compile Include="Compiler\Dataflow\TrimAnalysisPatternStore.cs" />
     <Compile Include="Compiler\Dataflow\TrimAnalysisTokenAccessPattern.cs" />
-    <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Reflection\Metadata\TypeNameHelpers.cs">
-      <Link>Utilities\TypeNameHelpers.cs</Link>
-    </Compile>
     <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Text\ValueStringBuilder.cs">
       <Link>Utilities\ValueStringBuilder.cs</Link>
     </Compile>
---FILE---
@@ -28,7 +28,6 @@
     <Compile Include="$(ToolsProjectRoot)illink/src/linker/Linker/TypeNameResolver.cs" />
     <Compile Include="$(ToolsProjectRoot)illink/src/linker/Linker/ITryResolve.cs" />
     <Compile Include="$(ToolsProjectRoot)illink/src/linker/Linker/ModuleDefinitionExtensions.cs" />
-    <Compile Include="$(LibrariesProjectRoot)/Common/src/System/Reflection/Metadata/TypeNameHelpers.cs" />
     <Compile Include="$(LibrariesProjectRoot)/Common/src/System/Text/ValueStringBuilder.cs" />
   </ItemGroup>
 
---FILE---
@@ -198,9 +198,6 @@
     <Compile Include="..\..\Common\TypeSystem\Common\Utilities\CustomAttributeTypeNameParser.cs">
       <Link>Utilities\CustomAttributeTypeNameParser.cs</Link>
     </Compile>
-    <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Reflection\Metadata\TypeNameHelpers.cs">
-      <Link>Utilities\TypeNameHelpers.cs</Link>
-    </Compile>
     <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Text\ValueStringBuilder.cs">
       <Link>Utilities\ValueStringBuilder.cs</Link>
     </Compile>
---FILE---
@@ -1,79 +0,0 @@
-// Licensed to the .NET Foundation under one or more agreements.
-// The .NET Foundation licenses this file to you under the MIT license.
-
-using System.Diagnostics;
-using System.Diagnostics.CodeAnalysis;
-using System.Reflection.Metadata;
-using System.Text;
-
-namespace System.Reflection.Metadata
-{
-    internal static class TypeNameHelpers
-    {
-        private const char EscapeCharacter = '\\';
-
-        /// <summary>
-        /// Removes escape characters from the string (if there were any found).
-        /// </summary>
-        internal static string Unescape(string name)
-        {
-            int indexOfEscapeCharacter = name.IndexOf(EscapeCharacter);
-            if (indexOfEscapeCharacter < 0)
-            {
-                return name;
-            }
-
-            return Unescape(name, indexOfEscapeCharacter);
-
-            static string Unescape(string name, int indexOfEscapeCharacter)
-            {
-                // this code path is executed very rarely (IL Emit or pure IL with chars not allowed in C# or F#)
-                var sb = new ValueStringBuilder(stackalloc char[64]);
-                sb.EnsureCapacity(name.Length);
-                sb.Append(name.AsSpan(0, indexOfEscapeCharacter));
-
-                for (int i = indexOfEscapeCharacter; i < name.Length;)
-                {
-                    char c = name[i++];
-
-                    if (c != EscapeCharacter)
-                    {
-                        sb.Append(c);
-                    }
-                    else if (i < name.Length && name[i] == EscapeCharacter) // escaped escape character ;)
-                    {
-                        sb.Append(c);
-                        // Consume the escaped escape character, it's important for edge cases
-                        // like escaped escape character followed by another escaped char (example: "\\\\\\+")
-                        i++;
-                    }
-                }
-
-                return sb.ToString();
-            }
-        }
-
-        internal static (string typeNamespace, string name) Split(string typeName)
-        {
-            string typeNamespace, name;
-
-            // Matches algorithm from ns::FindSep in src\coreclr\utilcode\namespaceutil.cpp
-            // This could result in the type name beginning with a '.' character.
-            int separator = typeName.LastIndexOf('.');
-            if (separator <= 0)
-            {
-                typeNamespace = "";
-                name = typeName;
-            }
-            else
-            {
-                if (typeName[separator - 1] == '.')
-                    separator--;
-                typeNamespace = typeName.Substring(0, separator);
-                name = typeName.Substring(separator + 1);
-            }
-
-            return (typeNamespace, name);
-        }
-    }
-}
---FILE---
@@ -9,7 +9,7 @@
 using TypeName = System.Reflection.Metadata.TypeName;
 using TypeNameParseOptions = System.Reflection.Metadata.TypeNameParseOptions;
 using AssemblyNameInfo = System.Reflection.Metadata.AssemblyNameInfo;
-using TypeNameHelpers = System.Reflection.Metadata.TypeNameHelpers;
+
 
 #nullable enable
 
@@ -129,10 +129,10 @@ public bool TryResolveTypeName (
 					TypeDefinition? type = GetSimpleTypeFromModule (typeName.DeclaringType!, module);
 					if (type == null)
 						return null;
-					return GetNestedType (type, TypeNameHelpers.Unescape (typeName.Name));
+					return GetNestedType (type, TypeName.Unescape (typeName.Name));
 				}
 
-				return module.ResolveType (TypeNameHelpers.Unescape (typeName.FullName), _metadataResolver);
+				return module.ResolveType (TypeName.Unescape (typeName.FullName), _metadataResolver);
 			}
 
 			TypeDefinition? GetNestedType (TypeDefinition type, string nestedTypeName)
---FILE---
@@ -74,7 +74,6 @@
   <ItemGroup>
     <AdditionalFiles Include="BannedSymbols.txt" />
     <Compile Remove="ref\**\*.cs" />
-    <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Reflection\Metadata\TypeNameHelpers.cs" />
     <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Text\ValueStringBuilder.cs" />
   </ItemGroup>
 
---FILE---
@@ -182,19 +182,15 @@ private TypeDesc GetSimpleTypeFromModule(TypeName typeName, ModuleDesc module)
                     return ((MetadataType)type).GetNestedType(TypeName.Unescape(typeName.Name));
                 }
 
-                string fullName = TypeName.Unescape(typeName.FullName);
-
                 if (_canonGenericResolver != null)
                 {
+                    string fullName = TypeName.Unescape(typeName.FullName);
                     TypeDesc canonType = _canonGenericResolver(module, fullName);
                     if (canonType != null)
                         return canonType;
                 }
 
-                string typeNamespace = typeName.Namespace;
-                string name = typeName.Name;
-
-                return module.GetType(typeNamespace, name, throwIfNotFound: false);
+                return module.GetType(typeName.Namespace, typeName.Name, throwIfNotFound: false);
             }
 
             private TypeDesc GetGenericType(TypeName typeName)
---FILE---
@@ -66,9 +66,6 @@
     <Compile Include="$(ToolsCommonPath)TypeSystem\Common\Utilities\CustomAttributeTypeNameParser.cs">
       <Link>Utilities\CustomAttributeTypeNameParser.cs</Link>
     </Compile>
-    <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Reflection\Metadata\TypeNameHelpers.cs">
-      <Link>Utilities\TypeNameHelpers.cs</Link>
-    </Compile>
     <Compile Include="$(LibrariesProjectRoot)\Common\src\System\Text\ValueStringBuilder.cs">
       <Link>Utilities\ValueStringBuilder.cs</Link>
     </Compile>
---FILE---
@@ -190,7 +190,7 @@ private TypeDesc GetSimpleTypeFromModule(TypeName typeName, ModuleDesc module)
                         return canonType;
                 }
 
-                return module.GetType(typeName.Namespace, typeName.Name, throwIfNotFound: false);
+                return module.GetType(TypeName.Unescape(typeName.Namespace), TypeName.Unescape(typeName.Name), throwIfNotFound: false);
             }
 
             private TypeDesc GetGenericType(TypeName typeName)
---FILE---
@@ -10,7 +10,6 @@
 using TypeNameParseOptions = System.Reflection.Metadata.TypeNameParseOptions;
 using AssemblyNameInfo = System.Reflection.Metadata.AssemblyNameInfo;
 
-
 #nullable enable
 
 namespace Mono.Linker

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately describes replacing TypeNameHelpers with TypeName methods, deleting the file, removing project references, and updating method calls, which matches the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The refactoring description matches the implementation: TypeNameHelpers file deleted, project references removed, and all method calls updated to use TypeName class methods.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The PR description correctly outlines the refactoring from TypeNameHelpers to TypeName methods, and the code changes implement exactly what was described: file deletion, project reference removal, and method call replacements across multiple files.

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
