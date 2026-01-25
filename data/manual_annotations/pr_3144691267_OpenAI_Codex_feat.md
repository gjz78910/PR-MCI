# PR Annotation: 3144691267

## 📊 PR Metadata

- **PR ID:** 3144691267
- **PR Number:** #343
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/microsoft/fabric-cicd/pull/343

## 📈 Code Change Statistics

- **Files Changed:** 33
  - Source files: 31
  - Test files: 0
  - Doc files: 1
  - Config files: 1
- **Lines:** +1552 / -141 (total churn: 1693)
- **File types:** .cs:28|.csproj:2|.gitignore:1|.sln:1|.md:1

---

## 📝 PR Title

```
methods Codex/generar clases y métodos para api de fabric
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.gitignore|FabricCicd.Console/Fabric/Common/File.cs|FabricCicd.Console/Fabric/Common/Item.cs|FabricCicd.Console/Fabric/Constants.cs|FabricCicd.Console/Fabric/FabricWorkspace.cs|FabricCicd.Console/Fabric/Items/ItemPublishers.cs|FabricCicd.Console/Fabric/Publish.cs|FabricCicd.Console/FabricCicd.Console.csproj|FabricCicd.Console/Program.cs|FabricCicd.Tests/FabricCicd.Tests.csproj|FabricCicd.Tests/GlobalUsings.cs|FabricCicd.Tests/PublishTests.cs|FabricCicd.Tests/UnitTest1.cs|FabricCicd.sln|README.md|FabricCicd.Console/Fabric/Items/Activator.cs|FabricCicd.Console/Fabric/Items/CopyJob.cs|FabricCicd.Console/Fabric/Items/DataPipeline.cs|FabricCicd.Console/Fabric/Items/Environment.cs|FabricCicd.Console/Fabric/Items/Eventhouse.cs|FabricCicd.Console/Fabric/Items/Eventstream.cs|FabricCicd.Console/Fabric/Items/KqlDatabase.cs|FabricCicd.Console/Fabric/Items/KqlQueryset.cs|FabricCicd.Console/Fabric/Items/Lakehouse.cs|FabricCicd.Console/Fabric/Items/MirroredDatabase.cs|FabricCicd.Console/Fabric/Items/Notebook.cs|FabricCicd.Console/Fabric/Items/Report.cs|FabricCicd.Console/Fabric/Items/SemanticModel.cs|FabricCicd.Console/Fabric/Items/SqlDatabase.cs|FabricCicd.Console/Fabric/Items/VariableLibrary.cs|FabricCicd.Console/Fabric/Items/Warehouse.cs|FabricCicd.Tests/ItemPublisherTests.cs|FabricCicd.Console/Fabric/FabricEndpoint.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -161,3 +161,7 @@ cython_debug/
 #  and can be added to the global gitignore or merged into this file.  For a more nuclear
 #  option (not recommended) you can uncomment the following to ignore the entire idea folder.
 #.idea/
+
+# .NET
+**/bin/
+**/obj/
---FILE---
@@ -0,0 +1,21 @@
+namespace FabricCicd.Common;
+
+/// <summary>
+/// Represents a file belonging to an item.
+/// This is a very small subset of the Python implementation.
+/// </summary>
+public class File
+{
+    public string ItemPath { get; }
+    public string FilePath { get; }
+    public string Type { get; }
+    public string Contents { get; }
+
+    public File(string itemPath, string filePath, string type = "text", string contents = "")
+    {
+        ItemPath = itemPath;
+        FilePath = filePath;
+        Type = type;
+        Contents = contents;
+    }
+}
---FILE---
@@ -0,0 +1,23 @@
+using System.Collections.Generic;
+
+namespace FabricCicd.Common;
+
+/// <summary>
+/// Represents a deployable item in the workspace.
+/// </summary>
+public class Item
+{
+    public string Type { get; }
+    public string Name { get; }
+    public string Description { get; }
+    public string Guid { get; }
+    public IList<File> ItemFiles { get; } = new List<File>();
+
+    public Item(string type, string name, string description, string guid)
+    {
+        Type = type;
+        Name = name;
+        Description = description;
+        Guid = guid;
+    }
+}
---FILE---
@@ -0,0 +1,47 @@
+namespace FabricCicd;
+
+/// <summary>
+/// Mirrors values from constants.py.
+/// </summary>
+public static class Constants
+{
+    public const string Version = "0.1.19";
+    public const string DefaultWorkspaceId = "00000000-0000-0000-0000-000000000000";
+    public const string DefaultApiRootUrl = "https://api.powerbi.com";
+    public static readonly HashSet<string> FeatureFlag = new();
+
+    public static readonly string[] AcceptedItemTypesUpn =
+    {
+        "DataPipeline",
+        "Environment",
+        "Notebook",
+        "Report",
+        "SemanticModel",
+        "Lakehouse",
+        "MirroredDatabase",
+        "VariableLibrary",
+        "CopyJob",
+        "Eventhouse",
+        "KQLDatabase",
+        "KQLQueryset",
+        "Reflex",
+        "Eventstream",
+        "Warehouse",
+        "SQLDatabase",
+    };
+
+    public static readonly IReadOnlyDictionary<string, int> MaxRetryOverride = new Dictionary<string, int>
+    {
+        ["SemanticModel"] = 10,
+        ["Report"] = 10,
+        ["Eventstream"] = 10,
+        ["KQLDatabase"] = 10,
+        ["VariableLibrary"] = 7,
+        ["SQLDatabase"] = 7,
+    };
+
+    public static readonly string[] ShellOnlyPublish =
+        { "Environment", "Lakehouse", "Warehouse", "SQLDatabase" };
+
+    public static readonly string UserAgent = $"ms-fabric-cicd/{Version}";
+}
---FILE---
@@ -0,0 +1,43 @@
+using System;
+
+namespace FabricCicd;
+
+/// <summary>
+/// Simplified representation of FabricWorkspace from the Python library.
+/// </summary>
+public class FabricWorkspace
+{
+    public string WorkspaceId { get; }
+    public string RepositoryDirectory { get; }
+    public IList<string> ItemTypes { get; }
+
+    public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerable<string> itemTypes)
+    {
+        WorkspaceId = workspaceId ?? throw new ArgumentNullException(nameof(workspaceId));
+        RepositoryDirectory = repositoryDirectory ?? throw new ArgumentNullException(nameof(repositoryDirectory));
+        ItemTypes = itemTypes?.ToList() ?? throw new ArgumentNullException(nameof(itemTypes));
+    }
+
+    // TODO: Add full implementation of methods from fabric_workspace.py
+    public void RefreshRepositoryItems()
+    {
+        // Placeholder for scanning repo directory
+    }
+
+    public void RefreshDeployedItems()
+    {
+        // Placeholder for calling Fabric API
+    }
+
+    public void PublishItem(string name, string itemType)
+    {
+        // Placeholder publish logic
+        Console.WriteLine($"Publishing {itemType} {name}");
+    }
+
+    public void UnpublishItem(string name, string itemType)
+    {
+        // Placeholder unpublish logic
+        Console.WriteLine($"Unpublishing {itemType} {name}");
+    }
+}
---FILE---
@@ -0,0 +1,74 @@
+namespace FabricCicd.Items;
+
+/// <summary>
+/// Collection of helper methods that mirror the item specific publish logic
+/// from the Python implementation. The methods here are simplified stubs.
+/// </summary>
+public static class ItemPublishers
+{
+    public static void PublishNotebooks(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Notebook")
+            {
+                ws.PublishItem("all", "Notebook");
+            }
+        }
+    }
+
+    public static void PublishReports(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Report")
+            {
+                ws.PublishItem("all", "Report");
+            }
+        }
+    }
+
+    public static void PublishDataPipelines(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "DataPipeline")
+            {
+                ws.PublishItem("all", "DataPipeline");
+            }
+        }
+    }
+
+    public static void PublishEnvironments(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Environment")
+            {
+                ws.PublishItem("all", "Environment");
+            }
+        }
+    }
+
+    // Additional item types below are implemented as no-op placeholders
+    public static void PublishActivators(FabricWorkspace ws) => PublishGeneric(ws, "Reflex");
+    public static void PublishCopyJobs(FabricWorkspace ws) => PublishGeneric(ws, "CopyJob");
+    public static void PublishEventhouses(FabricWorkspace ws) => PublishGeneric(ws, "Eventhouse");
+    public static void PublishEventstreams(FabricWorkspace ws) => PublishGeneric(ws, "Eventstream");
+    public static void PublishKqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "KQLDatabase");
+    public static void PublishKqlQuerysets(FabricWorkspace ws) => PublishGeneric(ws, "KQLQueryset");
+    public static void PublishLakehouses(FabricWorkspace ws) => PublishGeneric(ws, "Lakehouse");
+    public static void PublishMirroredDatabase(FabricWorkspace ws) => PublishGeneric(ws, "MirroredDatabase");
+    public static void PublishSemanticModels(FabricWorkspace ws) => PublishGeneric(ws, "SemanticModel");
+    public static void PublishSqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "SQLDatabase");
+    public static void PublishVariableLibraries(FabricWorkspace ws) => PublishGeneric(ws, "VariableLibrary");
+    public static void PublishWarehouses(FabricWorkspace ws) => PublishGeneric(ws, "Warehouse");
+
+    private static void PublishGeneric(FabricWorkspace ws, string type)
+    {
+        if (ws.ItemTypes.Contains(type))
+        {
+            ws.PublishItem("all", type);
+        }
+    }
+}
---FILE---
@@ -0,0 +1,42 @@
+using System;
+using FabricCicd.Items;
+
+namespace FabricCicd;
+
+public static class Publish
+{
+    /// <summary>
+    /// Placeholder implementation of publish_all_items.
+    /// </summary>
+    public static void PublishAllItems(FabricWorkspace workspace)
+    {
+        workspace.RefreshDeployedItems();
+        workspace.RefreshRepositoryItems();
+
+        Items.ItemPublishers.PublishVariableLibraries(workspace);
+        Items.ItemPublishers.PublishWarehouses(workspace);
+        Items.ItemPublishers.PublishLakehouses(workspace);
+        Items.ItemPublishers.PublishSqlDatabases(workspace);
+        Items.ItemPublishers.PublishMirroredDatabase(workspace);
+        Items.ItemPublishers.PublishEnvironments(workspace);
+        Items.ItemPublishers.PublishNotebooks(workspace);
+        Items.ItemPublishers.PublishSemanticModels(workspace);
+        Items.ItemPublishers.PublishReports(workspace);
+        Items.ItemPublishers.PublishDataPipelines(workspace);
+        Items.ItemPublishers.PublishCopyJobs(workspace);
+        Items.ItemPublishers.PublishEventhouses(workspace);
+        Items.ItemPublishers.PublishKqlDatabases(workspace);
+        Items.ItemPublishers.PublishKqlQuerysets(workspace);
+        Items.ItemPublishers.PublishActivators(workspace);
+        Items.ItemPublishers.PublishEventstreams(workspace);
+    }
+
+    /// <summary>
+    /// Placeholder implementation of unpublish_all_orphan_items.
+    /// </summary>
+    public static void UnpublishAllOrphanItems(FabricWorkspace workspace)
+    {
+        workspace.RefreshDeployedItems();
+        Console.WriteLine("Unpublishing orphaned items");
+    }
+}
---FILE---
@@ -0,0 +1,14 @@
+﻿<Project Sdk="Microsoft.NET.Sdk">
+
+  <PropertyGroup>
+    <OutputType>Exe</OutputType>
+    <TargetFramework>net8.0</TargetFramework>
+    <ImplicitUsings>enable</ImplicitUsings>
+    <Nullable>enable</Nullable>
+  </PropertyGroup>
+
+  <ItemGroup>
+    <PackageReference Include="System.CommandLine" Version="2.0.0-beta4.22272.1" />
+  </ItemGroup>
+
+</Project>
---FILE---
@@ -0,0 +1,33 @@
+using System.CommandLine;
+using FabricCicd;
+
+var root = new RootCommand("Fabric CICD CLI");
+
+var workspaceOption = new Option<string>("--workspace-id", description: "Workspace ID");
+var repoOption = new Option<string>("--repo", description: "Repository directory") { IsRequired = true };
+var itemOption = new Option<string[]>("--items", description: "Item types", getDefaultValue: () => new string[0]);
+
+var publishCmd = new Command("publish-all", "Publish all items");
+publishCmd.AddOption(workspaceOption);
+publishCmd.AddOption(repoOption);
+publishCmd.AddOption(itemOption);
+publishCmd.SetHandler((string workspaceId, string repo, string[] items) =>
+{
+    var ws = new FabricWorkspace(workspaceId, repo, items);
+    Publish.PublishAllItems(ws);
+}, workspaceOption, repoOption, itemOption);
+
+var unpublishCmd = new Command("unpublish-orphan", "Unpublish orphaned items");
+unpublishCmd.AddOption(workspaceOption);
+unpublishCmd.AddOption(repoOption);
+unpublishCmd.AddOption(itemOption);
+unpublishCmd.SetHandler((string workspaceId, string repo, string[] items) =>
+{
+    var ws = new FabricWorkspace(workspaceId, repo, items);
+    Publish.UnpublishAllOrphanItems(ws);
+}, workspaceOption, repoOption, itemOption);
+
+root.AddCommand(publishCmd);
+root.AddCommand(unpublishCmd);
+
+return await root.InvokeAsync(args);
---FILE---
@@ -0,0 +1,29 @@
+<Project Sdk="Microsoft.NET.Sdk">

+

+  <PropertyGroup>

+    <TargetFramework>net8.0</TargetFramework>

+    <ImplicitUsings>enable</ImplicitUsings>

+    <Nullable>enable</Nullable>

+

+    <IsPackable>false</IsPackable>

+    <IsTestProject>true</IsTestProject>

+  </PropertyGroup>

+

+  <ItemGroup>

+    <PackageReference Include="Microsoft.NET.Test.Sdk" Version="17.6.0" />

+    <PackageReference Include="xunit" Version="2.4.2" />

+    <PackageReference Include="xunit.runner.visualstudio" Version="2.4.5">

+      <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>

+      <PrivateAssets>all</PrivateAssets>

+    </PackageReference>

+    <PackageReference Include="coverlet.collector" Version="6.0.0">

+      <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>

+      <PrivateAssets>all</PrivateAssets>

+    </PackageReference>

+  </ItemGroup>

+

+  <ItemGroup>
+    <ProjectReference Include="..\FabricCicd.Console\FabricCicd.Console.csproj" />
+  </ItemGroup>

+

+</Project>

---FILE---
@@ -0,0 +1 @@
+global using Xunit;
---FILE---
@@ -0,0 +1,13 @@
+using FabricCicd;
+
+namespace FabricCicd.Tests;
+
+public class PublishTests
+{
+    [Fact]
+    public void PublishAllRuns()
+    {
+        var ws = new FabricWorkspace("id", "/repo", new[] { "Notebook", "Report" });
+        Publish.PublishAllItems(ws);
+    }
+}
---FILE---
@@ -0,0 +1,13 @@
+using FabricCicd;
+
+namespace FabricCicd.Tests;
+
+public class UnitTest1
+{
+    [Fact]
+    public void WorkspaceInitialization()
+    {
+        var ws = new FabricWorkspace("id", "/repo", new[] { "Notebook" });
+        Assert.Equal("id", ws.WorkspaceId);
+    }
+}
---FILE---
@@ -0,0 +1,28 @@
+﻿

+Microsoft Visual Studio Solution File, Format Version 12.00

+# Visual Studio Version 17

+VisualStudioVersion = 17.0.31903.59

+MinimumVisualStudioVersion = 10.0.40219.1

+Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "FabricCicd.Console", "FabricCicd.Console\FabricCicd.Console.csproj", "{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}"

+EndProject

+Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "FabricCicd.Tests", "FabricCicd.Tests\FabricCicd.Tests.csproj", "{AB71E419-F186-443B-94AD-2D05FEF0EB7A}"

+EndProject

+Global

+	GlobalSection(SolutionConfigurationPlatforms) = preSolution

+		Debug|Any CPU = Debug|Any CPU

+		Release|Any CPU = Release|Any CPU

+	EndGlobalSection

+	GlobalSection(SolutionProperties) = preSolution

+		HideSolutionNode = FALSE

+	EndGlobalSection

+	GlobalSection(ProjectConfigurationPlatforms) = postSolution

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Debug|Any CPU.ActiveCfg = Debug|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Debug|Any CPU.Build.0 = Debug|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Release|Any CPU.ActiveCfg = Release|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Release|Any CPU.Build.0 = Release|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Debug|Any CPU.ActiveCfg = Debug|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Debug|Any CPU.Build.0 = Debug|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Release|Any CPU.ActiveCfg = Release|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Release|Any CPU.Build.0 = Release|Any CPU

+	EndGlobalSection

+EndGlobal

---FILE---
@@ -35,3 +35,25 @@ pip install fabric-cicd
 ## Trademarks
 
 This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft trademarks or logos is subject to and must follow [Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general). Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship. Any use of third-party trademarks or logos are subject to those third-party's policies.
+
+## .NET Usage
+
+This repository now includes a .NET 8 solution that exposes a console application.
+
+### Build
+
+```bash
+dotnet build
+```
+
+### Run
+
+```bash
+dotnet run --project FabricCicd.Console -- publish-all --repo <path> --workspace-id <id> --items Notebook
+```
+
+### Test
+
+```bash
+dotnet test
+```
---FILE---
@@ -161,3 +161,7 @@ cython_debug/
 #  and can be added to the global gitignore or merged into this file.  For a more nuclear
 #  option (not recommended) you can uncomment the following to ignore the entire idea folder.
 #.idea/
+
+# .NET
+**/bin/
+**/obj/
---FILE---
@@ -0,0 +1,21 @@
+namespace FabricCicd.Common;
+
+/// <summary>
+/// Represents a file belonging to an item.
+/// This is a very small subset of the Python implementation.
+/// </summary>
+public class File
+{
+    public string ItemPath { get; }
+    public string FilePath { get; }
+    public string Type { get; }
+    public string Contents { get; }
+
+    public File(string itemPath, string filePath, string type = "text", string contents = "")
+    {
+        ItemPath = itemPath;
+        FilePath = filePath;
+        Type = type;
+        Contents = contents;
+    }
+}
---FILE---
@@ -0,0 +1,23 @@
+using System.Collections.Generic;
+
+namespace FabricCicd.Common;
+
+/// <summary>
+/// Represents a deployable item in the workspace.
+/// </summary>
+public class Item
+{
+    public string Type { get; }
+    public string Name { get; }
+    public string Description { get; }
+    public string Guid { get; }
+    public IList<File> ItemFiles { get; } = new List<File>();
+
+    public Item(string type, string name, string description, string guid)
+    {
+        Type = type;
+        Name = name;
+        Description = description;
+        Guid = guid;
+    }
+}
---FILE---
@@ -0,0 +1,47 @@
+namespace FabricCicd;
+
+/// <summary>
+/// Mirrors values from constants.py.
+/// </summary>
+public static class Constants
+{
+    public const string Version = "0.1.19";
+    public const string DefaultWorkspaceId = "00000000-0000-0000-0000-000000000000";
+    public const string DefaultApiRootUrl = "https://api.powerbi.com";
+    public static readonly HashSet<string> FeatureFlag = new();
+
+    public static readonly string[] AcceptedItemTypesUpn =
+    {
+        "DataPipeline",
+        "Environment",
+        "Notebook",
+        "Report",
+        "SemanticModel",
+        "Lakehouse",
+        "MirroredDatabase",
+        "VariableLibrary",
+        "CopyJob",
+        "Eventhouse",
+        "KQLDatabase",
+        "KQLQueryset",
+        "Reflex",
+        "Eventstream",
+        "Warehouse",
+        "SQLDatabase",
+    };
+
+    public static readonly IReadOnlyDictionary<string, int> MaxRetryOverride = new Dictionary<string, int>
+    {
+        ["SemanticModel"] = 10,
+        ["Report"] = 10,
+        ["Eventstream"] = 10,
+        ["KQLDatabase"] = 10,
+        ["VariableLibrary"] = 7,
+        ["SQLDatabase"] = 7,
+    };
+
+    public static readonly string[] ShellOnlyPublish =
+        { "Environment", "Lakehouse", "Warehouse", "SQLDatabase" };
+
+    public static readonly string UserAgent = $"ms-fabric-cicd/{Version}";
+}
---FILE---
@@ -0,0 +1,43 @@
+using System;
+
+namespace FabricCicd;
+
+/// <summary>
+/// Simplified representation of FabricWorkspace from the Python library.
+/// </summary>
+public class FabricWorkspace
+{
+    public string WorkspaceId { get; }
+    public string RepositoryDirectory { get; }
+    public IList<string> ItemTypes { get; }
+
+    public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerable<string> itemTypes)
+    {
+        WorkspaceId = workspaceId ?? throw new ArgumentNullException(nameof(workspaceId));
+        RepositoryDirectory = repositoryDirectory ?? throw new ArgumentNullException(nameof(repositoryDirectory));
+        ItemTypes = itemTypes?.ToList() ?? throw new ArgumentNullException(nameof(itemTypes));
+    }
+
+    // TODO: Add full implementation of methods from fabric_workspace.py
+    public void RefreshRepositoryItems()
+    {
+        // Placeholder for scanning repo directory
+    }
+
+    public void RefreshDeployedItems()
+    {
+        // Placeholder for calling Fabric API
+    }
+
+    public void PublishItem(string name, string itemType)
+    {
+        // Placeholder publish logic
+        Console.WriteLine($"Publishing {itemType} {name}");
+    }
+
+    public void UnpublishItem(string name, string itemType)
+    {
+        // Placeholder unpublish logic
+        Console.WriteLine($"Unpublishing {itemType} {name}");
+    }
+}
---FILE---
@@ -0,0 +1,74 @@
+namespace FabricCicd.Items;
+
+/// <summary>
+/// Collection of helper methods that mirror the item specific publish logic
+/// from the Python implementation. The methods here are simplified stubs.
+/// </summary>
+public static class ItemPublishers
+{
+    public static void PublishNotebooks(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Notebook")
+            {
+                ws.PublishItem("all", "Notebook");
+            }
+        }
+    }
+
+    public static void PublishReports(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Report")
+            {
+                ws.PublishItem("all", "Report");
+            }
+        }
+    }
+
+    public static void PublishDataPipelines(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "DataPipeline")
+            {
+                ws.PublishItem("all", "DataPipeline");
+            }
+        }
+    }
+
+    public static void PublishEnvironments(FabricWorkspace ws)
+    {
+        foreach (var name in ws.ItemTypes)
+        {
+            if (name == "Environment")
+            {
+                ws.PublishItem("all", "Environment");
+            }
+        }
+    }
+
+    // Additional item types below are implemented as no-op placeholders
+    public static void PublishActivators(FabricWorkspace ws) => PublishGeneric(ws, "Reflex");
+    public static void PublishCopyJobs(FabricWorkspace ws) => PublishGeneric(ws, "CopyJob");
+    public static void PublishEventhouses(FabricWorkspace ws) => PublishGeneric(ws, "Eventhouse");
+    public static void PublishEventstreams(FabricWorkspace ws) => PublishGeneric(ws, "Eventstream");
+    public static void PublishKqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "KQLDatabase");
+    public static void PublishKqlQuerysets(FabricWorkspace ws) => PublishGeneric(ws, "KQLQueryset");
+    public static void PublishLakehouses(FabricWorkspace ws) => PublishGeneric(ws, "Lakehouse");
+    public static void PublishMirroredDatabase(FabricWorkspace ws) => PublishGeneric(ws, "MirroredDatabase");
+    public static void PublishSemanticModels(FabricWorkspace ws) => PublishGeneric(ws, "SemanticModel");
+    public static void PublishSqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "SQLDatabase");
+    public static void PublishVariableLibraries(FabricWorkspace ws) => PublishGeneric(ws, "VariableLibrary");
+    public static void PublishWarehouses(FabricWorkspace ws) => PublishGeneric(ws, "Warehouse");
+
+    private static void PublishGeneric(FabricWorkspace ws, string type)
+    {
+        if (ws.ItemTypes.Contains(type))
+        {
+            ws.PublishItem("all", type);
+        }
+    }
+}
---FILE---
@@ -0,0 +1,42 @@
+using System;
+using FabricCicd.Items;
+
+namespace FabricCicd;
+
+public static class Publish
+{
+    /// <summary>
+    /// Placeholder implementation of publish_all_items.
+    /// </summary>
+    public static void PublishAllItems(FabricWorkspace workspace)
+    {
+        workspace.RefreshDeployedItems();
+        workspace.RefreshRepositoryItems();
+
+        Items.ItemPublishers.PublishVariableLibraries(workspace);
+        Items.ItemPublishers.PublishWarehouses(workspace);
+        Items.ItemPublishers.PublishLakehouses(workspace);
+        Items.ItemPublishers.PublishSqlDatabases(workspace);
+        Items.ItemPublishers.PublishMirroredDatabase(workspace);
+        Items.ItemPublishers.PublishEnvironments(workspace);
+        Items.ItemPublishers.PublishNotebooks(workspace);
+        Items.ItemPublishers.PublishSemanticModels(workspace);
+        Items.ItemPublishers.PublishReports(workspace);
+        Items.ItemPublishers.PublishDataPipelines(workspace);
+        Items.ItemPublishers.PublishCopyJobs(workspace);
+        Items.ItemPublishers.PublishEventhouses(workspace);
+        Items.ItemPublishers.PublishKqlDatabases(workspace);
+        Items.ItemPublishers.PublishKqlQuerysets(workspace);
+        Items.ItemPublishers.PublishActivators(workspace);
+        Items.ItemPublishers.PublishEventstreams(workspace);
+    }
+
+    /// <summary>
+    /// Placeholder implementation of unpublish_all_orphan_items.
+    /// </summary>
+    public static void UnpublishAllOrphanItems(FabricWorkspace workspace)
+    {
+        workspace.RefreshDeployedItems();
+        Console.WriteLine("Unpublishing orphaned items");
+    }
+}
---FILE---
@@ -0,0 +1,14 @@
+﻿<Project Sdk="Microsoft.NET.Sdk">
+
+  <PropertyGroup>
+    <OutputType>Exe</OutputType>
+    <TargetFramework>net8.0</TargetFramework>
+    <ImplicitUsings>enable</ImplicitUsings>
+    <Nullable>enable</Nullable>
+  </PropertyGroup>
+
+  <ItemGroup>
+    <PackageReference Include="System.CommandLine" Version="2.0.0-beta4.22272.1" />
+  </ItemGroup>
+
+</Project>
---FILE---
@@ -0,0 +1,33 @@
+using System.CommandLine;
+using FabricCicd;
+
+var root = new RootCommand("Fabric CICD CLI");
+
+var workspaceOption = new Option<string>("--workspace-id", description: "Workspace ID");
+var repoOption = new Option<string>("--repo", description: "Repository directory") { IsRequired = true };
+var itemOption = new Option<string[]>("--items", description: "Item types", getDefaultValue: () => new string[0]);
+
+var publishCmd = new Command("publish-all", "Publish all items");
+publishCmd.AddOption(workspaceOption);
+publishCmd.AddOption(repoOption);
+publishCmd.AddOption(itemOption);
+publishCmd.SetHandler((string workspaceId, string repo, string[] items) =>
+{
+    var ws = new FabricWorkspace(workspaceId, repo, items);
+    Publish.PublishAllItems(ws);
+}, workspaceOption, repoOption, itemOption);
+
+var unpublishCmd = new Command("unpublish-orphan", "Unpublish orphaned items");
+unpublishCmd.AddOption(workspaceOption);
+unpublishCmd.AddOption(repoOption);
+unpublishCmd.AddOption(itemOption);
+unpublishCmd.SetHandler((string workspaceId, string repo, string[] items) =>
+{
+    var ws = new FabricWorkspace(workspaceId, repo, items);
+    Publish.UnpublishAllOrphanItems(ws);
+}, workspaceOption, repoOption, itemOption);
+
+root.AddCommand(publishCmd);
+root.AddCommand(unpublishCmd);
+
+return await root.InvokeAsync(args);
---FILE---
@@ -0,0 +1,29 @@
+<Project Sdk="Microsoft.NET.Sdk">

+

+  <PropertyGroup>

+    <TargetFramework>net8.0</TargetFramework>

+    <ImplicitUsings>enable</ImplicitUsings>

+    <Nullable>enable</Nullable>

+

+    <IsPackable>false</IsPackable>

+    <IsTestProject>true</IsTestProject>

+  </PropertyGroup>

+

+  <ItemGroup>

+    <PackageReference Include="Microsoft.NET.Test.Sdk" Version="17.6.0" />

+    <PackageReference Include="xunit" Version="2.4.2" />

+    <PackageReference Include="xunit.runner.visualstudio" Version="2.4.5">

+      <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>

+      <PrivateAssets>all</PrivateAssets>

+    </PackageReference>

+    <PackageReference Include="coverlet.collector" Version="6.0.0">

+      <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>

+      <PrivateAssets>all</PrivateAssets>

+    </PackageReference>

+  </ItemGroup>

+

+  <ItemGroup>
+    <ProjectReference Include="..\FabricCicd.Console\FabricCicd.Console.csproj" />
+  </ItemGroup>

+

+</Project>

---FILE---
@@ -0,0 +1 @@
+global using Xunit;
---FILE---
@@ -0,0 +1,13 @@
+using FabricCicd;
+
+namespace FabricCicd.Tests;
+
+public class PublishTests
+{
+    [Fact]
+    public void PublishAllRuns()
+    {
+        var ws = new FabricWorkspace("id", "/repo", new[] { "Notebook", "Report" });
+        Publish.PublishAllItems(ws);
+    }
+}
---FILE---
@@ -0,0 +1,13 @@
+using FabricCicd;
+
+namespace FabricCicd.Tests;
+
+public class UnitTest1
+{
+    [Fact]
+    public void WorkspaceInitialization()
+    {
+        var ws = new FabricWorkspace("id", "/repo", new[] { "Notebook" });
+        Assert.Equal("id", ws.WorkspaceId);
+    }
+}
---FILE---
@@ -0,0 +1,28 @@
+﻿

+Microsoft Visual Studio Solution File, Format Version 12.00

+# Visual Studio Version 17

+VisualStudioVersion = 17.0.31903.59

+MinimumVisualStudioVersion = 10.0.40219.1

+Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "FabricCicd.Console", "FabricCicd.Console\FabricCicd.Console.csproj", "{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}"

+EndProject

+Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "FabricCicd.Tests", "FabricCicd.Tests\FabricCicd.Tests.csproj", "{AB71E419-F186-443B-94AD-2D05FEF0EB7A}"

+EndProject

+Global

+	GlobalSection(SolutionConfigurationPlatforms) = preSolution

+		Debug|Any CPU = Debug|Any CPU

+		Release|Any CPU = Release|Any CPU

+	EndGlobalSection

+	GlobalSection(SolutionProperties) = preSolution

+		HideSolutionNode = FALSE

+	EndGlobalSection

+	GlobalSection(ProjectConfigurationPlatforms) = postSolution

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Debug|Any CPU.ActiveCfg = Debug|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Debug|Any CPU.Build.0 = Debug|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Release|Any CPU.ActiveCfg = Release|Any CPU

+		{D394E8EA-25FC-41F5-9390-AD16B9D6D42C}.Release|Any CPU.Build.0 = Release|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Debug|Any CPU.ActiveCfg = Debug|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Debug|Any CPU.Build.0 = Debug|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Release|Any CPU.ActiveCfg = Release|Any CPU

+		{AB71E419-F186-443B-94AD-2D05FEF0EB7A}.Release|Any CPU.Build.0 = Release|Any CPU

+	EndGlobalSection

+EndGlobal

---FILE---
@@ -35,3 +35,25 @@ pip install fabric-cicd
 ## Trademarks
 
 This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft trademarks or logos is subject to and must follow [Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general). Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship. Any use of third-party trademarks or logos are subject to those third-party's policies.
+
+## .NET Usage
+
+This repository now includes a .NET 8 solution that exposes a console application.
+
+### Build
+
+```bash
+dotnet build
+```
+
+### Run
+
+```bash
+dotnet run --project FabricCicd.Console -- publish-all --repo <path> --workspace-id <id> --items Notebook
+```
+
+### Test
+
+```bash
+dotnet test
+```
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Activator
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Reflex"))
+        {
+            ws.PublishItem("all", "Reflex");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class CopyJob
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("CopyJob"))
+        {
+            ws.PublishItem("all", "CopyJob");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class DataPipeline
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("DataPipeline"))
+        {
+            ws.PublishItem("all", "DataPipeline");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Environment
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Environment"))
+        {
+            ws.PublishItem("all", "Environment");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Eventhouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Eventhouse"))
+        {
+            ws.PublishItem("all", "Eventhouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Eventstream
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Eventstream"))
+        {
+            ws.PublishItem("all", "Eventstream");
+        }
+    }
+}
---FILE---
@@ -6,69 +6,35 @@ namespace FabricCicd.Items;
 /// </summary>
 public static class ItemPublishers
 {
-    public static void PublishNotebooks(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Notebook")
-            {
-                ws.PublishItem("all", "Notebook");
-            }
-        }
-    }
-
-    public static void PublishReports(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Report")
-            {
-                ws.PublishItem("all", "Report");
-            }
-        }
-    }
-
-    public static void PublishDataPipelines(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "DataPipeline")
-            {
-                ws.PublishItem("all", "DataPipeline");
-            }
-        }
-    }
-
-    public static void PublishEnvironments(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Environment")
-            {
-                ws.PublishItem("all", "Environment");
-            }
-        }
-    }
-
-    // Additional item types below are implemented as no-op placeholders
-    public static void PublishActivators(FabricWorkspace ws) => PublishGeneric(ws, "Reflex");
-    public static void PublishCopyJobs(FabricWorkspace ws) => PublishGeneric(ws, "CopyJob");
-    public static void PublishEventhouses(FabricWorkspace ws) => PublishGeneric(ws, "Eventhouse");
-    public static void PublishEventstreams(FabricWorkspace ws) => PublishGeneric(ws, "Eventstream");
-    public static void PublishKqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "KQLDatabase");
-    public static void PublishKqlQuerysets(FabricWorkspace ws) => PublishGeneric(ws, "KQLQueryset");
-    public static void PublishLakehouses(FabricWorkspace ws) => PublishGeneric(ws, "Lakehouse");
-    public static void PublishMirroredDatabase(FabricWorkspace ws) => PublishGeneric(ws, "MirroredDatabase");
-    public static void PublishSemanticModels(FabricWorkspace ws) => PublishGeneric(ws, "SemanticModel");
-    public static void PublishSqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "SQLDatabase");
-    public static void PublishVariableLibraries(FabricWorkspace ws) => PublishGeneric(ws, "VariableLibrary");
-    public static void PublishWarehouses(FabricWorkspace ws) => PublishGeneric(ws, "Warehouse");
-
-    private static void PublishGeneric(FabricWorkspace ws, string type)
-    {
-        if (ws.ItemTypes.Contains(type))
-        {
-            ws.PublishItem("all", type);
-        }
-    }
+    public static void PublishNotebooks(FabricWorkspace ws) => Notebook.Publish(ws);
+
+    public static void PublishReports(FabricWorkspace ws) => Report.Publish(ws);
+
+    public static void PublishDataPipelines(FabricWorkspace ws) => DataPipeline.Publish(ws);
+
+    public static void PublishEnvironments(FabricWorkspace ws) => Environment.Publish(ws);
+
+    public static void PublishActivators(FabricWorkspace ws) => Activator.Publish(ws);
+
+    public static void PublishCopyJobs(FabricWorkspace ws) => CopyJob.Publish(ws);
+
+    public static void PublishEventhouses(FabricWorkspace ws) => Eventhouse.Publish(ws);
+
+    public static void PublishEventstreams(FabricWorkspace ws) => Eventstream.Publish(ws);
+
+    public static void PublishKqlDatabases(FabricWorkspace ws) => KqlDatabase.Publish(ws);
+
+    public static void PublishKqlQuerysets(FabricWorkspace ws) => KqlQueryset.Publish(ws);
+
+    public static void PublishLakehouses(FabricWorkspace ws) => Lakehouse.Publish(ws);
+
+    public static void PublishMirroredDatabase(FabricWorkspace ws) => MirroredDatabase.Publish(ws);
+
+    public static void PublishSemanticModels(FabricWorkspace ws) => SemanticModel.Publish(ws);
+
+    public static void PublishSqlDatabases(FabricWorkspace ws) => SqlDatabase.Publish(ws);
+
+    public static void PublishVariableLibraries(FabricWorkspace ws) => VariableLibrary.Publish(ws);
+
+    public static void PublishWarehouses(FabricWorkspace ws) => Warehouse.Publish(ws);
 }
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class KqlDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("KQLDatabase"))
+        {
+            ws.PublishItem("all", "KQLDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class KqlQueryset
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("KQLQueryset"))
+        {
+            ws.PublishItem("all", "KQLQueryset");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Lakehouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Lakehouse"))
+        {
+            ws.PublishItem("all", "Lakehouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class MirroredDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("MirroredDatabase"))
+        {
+            ws.PublishItem("all", "MirroredDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Notebook
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Notebook"))
+        {
+            ws.PublishItem("all", "Notebook");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Report
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Report"))
+        {
+            ws.PublishItem("all", "Report");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class SemanticModel
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("SemanticModel"))
+        {
+            ws.PublishItem("all", "SemanticModel");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class SqlDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("SQLDatabase"))
+        {
+            ws.PublishItem("all", "SQLDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class VariableLibrary
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("VariableLibrary"))
+        {
+            ws.PublishItem("all", "VariableLibrary");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Warehouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Warehouse"))
+        {
+            ws.PublishItem("all", "Warehouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,39 @@
+using FabricCicd;
+using FabricCicd.Items;
+using ItemActivator = FabricCicd.Items.Activator;
+using ItemEnvironment = FabricCicd.Items.Environment;
+
+namespace FabricCicd.Tests;
+
+public class ItemPublisherTests
+{
+    [Fact]
+    public void InvokeAllPublishers()
+    {
+        var types = new[]
+        {
+            "Reflex", "CopyJob", "DataPipeline", "Environment", "Eventhouse",
+            "Eventstream", "KQLDatabase", "KQLQueryset", "Lakehouse",
+            "MirroredDatabase", "Notebook", "Report", "SemanticModel",
+            "SQLDatabase", "VariableLibrary", "Warehouse"
+        };
+        var ws = new FabricWorkspace("id", "/repo", types);
+
+        ItemActivator.Publish(ws);
+        CopyJob.Publish(ws);
+        DataPipeline.Publish(ws);
+        ItemEnvironment.Publish(ws);
+        Eventhouse.Publish(ws);
+        Eventstream.Publish(ws);
+        KqlDatabase.Publish(ws);
+        KqlQueryset.Publish(ws);
+        Lakehouse.Publish(ws);
+        MirroredDatabase.Publish(ws);
+        Notebook.Publish(ws);
+        Report.Publish(ws);
+        SemanticModel.Publish(ws);
+        SqlDatabase.Publish(ws);
+        VariableLibrary.Publish(ws);
+        Warehouse.Publish(ws);
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Activator
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Reflex"))
+        {
+            ws.PublishItem("all", "Reflex");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class CopyJob
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("CopyJob"))
+        {
+            ws.PublishItem("all", "CopyJob");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class DataPipeline
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("DataPipeline"))
+        {
+            ws.PublishItem("all", "DataPipeline");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Environment
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Environment"))
+        {
+            ws.PublishItem("all", "Environment");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Eventhouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Eventhouse"))
+        {
+            ws.PublishItem("all", "Eventhouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Eventstream
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Eventstream"))
+        {
+            ws.PublishItem("all", "Eventstream");
+        }
+    }
+}
---FILE---
@@ -6,69 +6,35 @@ namespace FabricCicd.Items;
 /// </summary>
 public static class ItemPublishers
 {
-    public static void PublishNotebooks(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Notebook")
-            {
-                ws.PublishItem("all", "Notebook");
-            }
-        }
-    }
-
-    public static void PublishReports(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Report")
-            {
-                ws.PublishItem("all", "Report");
-            }
-        }
-    }
-
-    public static void PublishDataPipelines(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "DataPipeline")
-            {
-                ws.PublishItem("all", "DataPipeline");
-            }
-        }
-    }
-
-    public static void PublishEnvironments(FabricWorkspace ws)
-    {
-        foreach (var name in ws.ItemTypes)
-        {
-            if (name == "Environment")
-            {
-                ws.PublishItem("all", "Environment");
-            }
-        }
-    }
-
-    // Additional item types below are implemented as no-op placeholders
-    public static void PublishActivators(FabricWorkspace ws) => PublishGeneric(ws, "Reflex");
-    public static void PublishCopyJobs(FabricWorkspace ws) => PublishGeneric(ws, "CopyJob");
-    public static void PublishEventhouses(FabricWorkspace ws) => PublishGeneric(ws, "Eventhouse");
-    public static void PublishEventstreams(FabricWorkspace ws) => PublishGeneric(ws, "Eventstream");
-    public static void PublishKqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "KQLDatabase");
-    public static void PublishKqlQuerysets(FabricWorkspace ws) => PublishGeneric(ws, "KQLQueryset");
-    public static void PublishLakehouses(FabricWorkspace ws) => PublishGeneric(ws, "Lakehouse");
-    public static void PublishMirroredDatabase(FabricWorkspace ws) => PublishGeneric(ws, "MirroredDatabase");
-    public static void PublishSemanticModels(FabricWorkspace ws) => PublishGeneric(ws, "SemanticModel");
-    public static void PublishSqlDatabases(FabricWorkspace ws) => PublishGeneric(ws, "SQLDatabase");
-    public static void PublishVariableLibraries(FabricWorkspace ws) => PublishGeneric(ws, "VariableLibrary");
-    public static void PublishWarehouses(FabricWorkspace ws) => PublishGeneric(ws, "Warehouse");
-
-    private static void PublishGeneric(FabricWorkspace ws, string type)
-    {
-        if (ws.ItemTypes.Contains(type))
-        {
-            ws.PublishItem("all", type);
-        }
-    }
+    public static void PublishNotebooks(FabricWorkspace ws) => Notebook.Publish(ws);
+
+    public static void PublishReports(FabricWorkspace ws) => Report.Publish(ws);
+
+    public static void PublishDataPipelines(FabricWorkspace ws) => DataPipeline.Publish(ws);
+
+    public static void PublishEnvironments(FabricWorkspace ws) => Environment.Publish(ws);
+
+    public static void PublishActivators(FabricWorkspace ws) => Activator.Publish(ws);
+
+    public static void PublishCopyJobs(FabricWorkspace ws) => CopyJob.Publish(ws);
+
+    public static void PublishEventhouses(FabricWorkspace ws) => Eventhouse.Publish(ws);
+
+    public static void PublishEventstreams(FabricWorkspace ws) => Eventstream.Publish(ws);
+
+    public static void PublishKqlDatabases(FabricWorkspace ws) => KqlDatabase.Publish(ws);
+
+    public static void PublishKqlQuerysets(FabricWorkspace ws) => KqlQueryset.Publish(ws);
+
+    public static void PublishLakehouses(FabricWorkspace ws) => Lakehouse.Publish(ws);
+
+    public static void PublishMirroredDatabase(FabricWorkspace ws) => MirroredDatabase.Publish(ws);
+
+    public static void PublishSemanticModels(FabricWorkspace ws) => SemanticModel.Publish(ws);
+
+    public static void PublishSqlDatabases(FabricWorkspace ws) => SqlDatabase.Publish(ws);
+
+    public static void PublishVariableLibraries(FabricWorkspace ws) => VariableLibrary.Publish(ws);
+
+    public static void PublishWarehouses(FabricWorkspace ws) => Warehouse.Publish(ws);
 }
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class KqlDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("KQLDatabase"))
+        {
+            ws.PublishItem("all", "KQLDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class KqlQueryset
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("KQLQueryset"))
+        {
+            ws.PublishItem("all", "KQLQueryset");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Lakehouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Lakehouse"))
+        {
+            ws.PublishItem("all", "Lakehouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class MirroredDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("MirroredDatabase"))
+        {
+            ws.PublishItem("all", "MirroredDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Notebook
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Notebook"))
+        {
+            ws.PublishItem("all", "Notebook");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Report
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Report"))
+        {
+            ws.PublishItem("all", "Report");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class SemanticModel
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("SemanticModel"))
+        {
+            ws.PublishItem("all", "SemanticModel");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class SqlDatabase
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("SQLDatabase"))
+        {
+            ws.PublishItem("all", "SQLDatabase");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class VariableLibrary
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("VariableLibrary"))
+        {
+            ws.PublishItem("all", "VariableLibrary");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,12 @@
+namespace FabricCicd.Items;
+
+public static class Warehouse
+{
+    public static void Publish(FabricWorkspace ws)
+    {
+        if (ws.ItemTypes.Contains("Warehouse"))
+        {
+            ws.PublishItem("all", "Warehouse");
+        }
+    }
+}
---FILE---
@@ -0,0 +1,39 @@
+using FabricCicd;
+using FabricCicd.Items;
+using ItemActivator = FabricCicd.Items.Activator;
+using ItemEnvironment = FabricCicd.Items.Environment;
+
+namespace FabricCicd.Tests;
+
+public class ItemPublisherTests
+{
+    [Fact]
+    public void InvokeAllPublishers()
+    {
+        var types = new[]
+        {
+            "Reflex", "CopyJob", "DataPipeline", "Environment", "Eventhouse",
+            "Eventstream", "KQLDatabase", "KQLQueryset", "Lakehouse",
+            "MirroredDatabase", "Notebook", "Report", "SemanticModel",
+            "SQLDatabase", "VariableLibrary", "Warehouse"
+        };
+        var ws = new FabricWorkspace("id", "/repo", types);
+
+        ItemActivator.Publish(ws);
+        CopyJob.Publish(ws);
+        DataPipeline.Publish(ws);
+        ItemEnvironment.Publish(ws);
+        Eventhouse.Publish(ws);
+        Eventstream.Publish(ws);
+        KqlDatabase.Publish(ws);
+        KqlQueryset.Publish(ws);
+        Lakehouse.Publish(ws);
+        MirroredDatabase.Publish(ws);
+        Notebook.Publish(ws);
+        Report.Publish(ws);
+        SemanticModel.Publish(ws);
+        SqlDatabase.Publish(ws);
+        VariableLibrary.Publish(ws);
+        Warehouse.Publish(ws);
+    }
+}
---FILE---
@@ -0,0 +1,61 @@
+using System;
+using System.Net.Http;
+using System.Net.Http.Headers;
+using System.Text;
+using System.Text.Json;
+using System.Threading.Tasks;
+using Azure.Core;
+using Azure.Identity;
+
+namespace FabricCicd;
+
+/// <summary>
+/// Handles authentication and HTTP interactions with the Fabric API.
+/// This is a minimal counterpart to the Python FabricEndpoint class.
+/// </summary>
+public class FabricEndpoint
+{
+    private readonly TokenCredential _credential;
+    private readonly HttpClient _client;
+    private string? _token;
+    private DateTimeOffset _tokenExpires = DateTimeOffset.MinValue;
+
+    public FabricEndpoint(TokenCredential? credential = null, HttpClient? client = null)
+    {
+        _credential = credential ?? new DefaultAzureCredential();
+        _client = client ?? new HttpClient();
+    }
+
+    private async Task RefreshTokenAsync()
+    {
+        if (_token == null || _tokenExpires < DateTimeOffset.UtcNow)
+        {
+            var ctx = await _credential.GetTokenAsync(new TokenRequestContext(new[] { "https://api.fabric.microsoft.com/.default" }));
+            _token = ctx.Token;
+            _tokenExpires = ctx.ExpiresOn;
+        }
+    }
+
+    /// <summary>
+    /// Invokes an HTTP request against the Fabric API and returns the JSON body.
+    /// </summary>
+    public async Task<JsonDocument> InvokeAsync(HttpMethod method, string url, object? body = null)
+    {
+        await RefreshTokenAsync().ConfigureAwait(false);
+
+        using var request = new HttpRequestMessage(method, url);
+        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", _token);
+        request.Headers.UserAgent.ParseAdd(Constants.UserAgent);
+
+        if (body != null)
+        {
+            var json = JsonSerializer.Serialize(body);
+            request.Content = new StringContent(json, Encoding.UTF8, "application/json");
+        }
+
+        using var response = await _client.SendAsync(request).ConfigureAwait(false);
+        response.EnsureSuccessStatusCode();
+        var stream = await response.Content.ReadAsStreamAsync().ConfigureAwait(false);
+        return await JsonDocument.ParseAsync(stream).ConfigureAwait(false);
+    }
+}
---FILE---
@@ -1,4 +1,9 @@
 using System;
+using System.Collections.Generic;
+using System.Net.Http;
+using System.Text.Json;
+using System.Threading.Tasks;
+using Azure.Core;
 
 namespace FabricCicd;
 
@@ -10,12 +15,15 @@ public class FabricWorkspace
     public string WorkspaceId { get; }
     public string RepositoryDirectory { get; }
     public IList<string> ItemTypes { get; }
+    public FabricEndpoint Endpoint { get; }
+    public IDictionary<string, Dictionary<string, string>> DeployedItems { get; } = new Dictionary<string, Dictionary<string, string>>();
 
-    public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerable<string> itemTypes)
+    public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerable<string> itemTypes, TokenCredential? credential = null)
     {
         WorkspaceId = workspaceId ?? throw new ArgumentNullException(nameof(workspaceId));
         RepositoryDirectory = repositoryDirectory ?? throw new ArgumentNullException(nameof(repositoryDirectory));
         ItemTypes = itemTypes?.ToList() ?? throw new ArgumentNullException(nameof(itemTypes));
+        Endpoint = new FabricEndpoint(credential);
     }
 
     // TODO: Add full implementation of methods from fabric_workspace.py
@@ -24,20 +32,49 @@ public void RefreshRepositoryItems()
         // Placeholder for scanning repo directory
     }
 
-    public void RefreshDeployedItems()
+    public async Task RefreshDeployedItemsAsync()
     {
-        // Placeholder for calling Fabric API
+        var url = $"{Constants.DefaultApiRootUrl}/v1/workspaces/{WorkspaceId}/items";
+        var json = await Endpoint.InvokeAsync(HttpMethod.Get, url).ConfigureAwait(false);
+
+        DeployedItems.Clear();
+        if (json.RootElement.TryGetProperty("value", out var items))
+        {
+            foreach (var item in items.EnumerateArray())
+            {
+                var type = item.GetProperty("type").GetString() ?? string.Empty;
+                var name = item.GetProperty("displayName").GetString() ?? string.Empty;
+                var id = item.GetProperty("id").GetString() ?? string.Empty;
+
+                if (!DeployedItems.ContainsKey(type))
+                {
+                    DeployedItems[type] = new Dictionary<string, string>();
+                }
+                DeployedItems[type][name] = id;
+            }
+        }
     }
 
-    public void PublishItem(string name, string itemType)
+    public async Task PublishItemAsync(string name, string itemType, object definition)
     {
-        // Placeholder publish logic
-        Console.WriteLine($"Publishing {itemType} {name}");
+        var url = $"{Constants.DefaultApiRootUrl}/v1/workspaces/{WorkspaceId}/items";
+        var body = new { type = itemType, displayName = name, config = definition };
+        await Endpoint.InvokeAsync(HttpMethod.Post, url, body).ConfigureAwait(false);
     }
 
-    public void UnpublishItem(string name, string itemType)
+    public async Task UnpublishItemAsync(string id)
     {
-        // Placeholder unpublish logic
-        Console.WriteLine($"Unpublishing {itemType} {name}");
+        var url = $"{Constants.DefaultApiRootUrl}/v1/workspaces/{WorkspaceId}/items/{id}";
+        await Endpoint.InvokeAsync(HttpMethod.Delete, url).ConfigureAwait(false);
     }
+
+    // Convenience synchronous wrappers
+    public void PublishItem(string name, string itemType)
+        => PublishItemAsync(name, itemType, new { }).GetAwaiter().GetResult();
+
+    public void PublishItem(string name, string itemType, object definition)
+        => PublishItemAsync(name, itemType, definition).GetAwaiter().GetResult();
+
+    public void UnpublishItem(string id)
+        => UnpublishItemAsync(id).GetAwaiter().GetResult();
 }
---FILE---
@@ -9,6 +9,7 @@
 
   <ItemGroup>
     <PackageReference Include="System.CommandLine" Version="2.0.0-beta4.22272.1" />
+    <PackageReference Include="Azure.Identity" Version="1.10.4" />
   </ItemGroup>
 
 </Project>
---FILE---
@@ -1,4 +1,6 @@
 using System.Collections.Generic;
+using System.IO;
+
 
 namespace FabricCicd.Common;
 
@@ -11,13 +13,47 @@ public class Item
     public string Name { get; }
     public string Description { get; }
     public string Guid { get; }
+    public string LogicalId { get; }
+    public string Path { get; }
+    public string FolderId { get; }
     public IList<File> ItemFiles { get; } = new List<File>();
 
-    public Item(string type, string name, string description, string guid)
+    public Item(
+        string type,
+        string name,
+        string description,
+        string guid,
+        string logicalId = "",
+        string path = "",
+        string folderId = "")
     {
         Type = type;
         Name = name;
         Description = description;
         Guid = guid;
+        LogicalId = logicalId;
+        Path = path;
+        FolderId = folderId;
+    }
+
+    /// <summary>
+    /// Collect all files for the item excluding the .platform metadata file.
+    /// </summary>
+    public void CollectItemFiles()
+    {
+        ItemFiles.Clear();
+        if (string.IsNullOrEmpty(Path) || !Directory.Exists(Path))
+        {
+            return;
+        }
+
+        foreach (var file in Directory.EnumerateFiles(Path, "*", SearchOption.AllDirectories))
+        {
+            if (System.IO.Path.GetFileName(file).Equals(".platform", StringComparison.OrdinalIgnoreCase))
+            {
+                continue;
+            }
+            ItemFiles.Add(new File(Path, file));
+        }
     }
 }
---FILE---
@@ -1,9 +1,12 @@
 using System;
 using System.Collections.Generic;
+using System.IO;
 using System.Net.Http;
 using System.Text.Json;
 using System.Threading.Tasks;
 using Azure.Core;
+using System.Linq;
+using FabricCicd.Common;
 
 namespace FabricCicd;
 
@@ -17,6 +20,7 @@ public class FabricWorkspace
     public IList<string> ItemTypes { get; }
     public FabricEndpoint Endpoint { get; }
     public IDictionary<string, Dictionary<string, string>> DeployedItems { get; } = new Dictionary<string, Dictionary<string, string>>();
+    public IDictionary<string, Dictionary<string, Item>> RepositoryItems { get; } = new Dictionary<string, Dictionary<string, Item>>();
 
     public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerable<string> itemTypes, TokenCredential? credential = null)
     {
@@ -28,10 +32,74 @@ public FabricWorkspace(string workspaceId, string repositoryDirectory, IEnumerab
 
     // TODO: Add full implementation of methods from fabric_workspace.py
     public void RefreshRepositoryItems()
+        => RefreshRepositoryItemsAsync().GetAwaiter().GetResult();
+
+    public async Task RefreshRepositoryItemsAsync()
     {
-        // Placeholder for scanning repo directory
+        RepositoryItems.Clear();
+
+        if (!Directory.Exists(RepositoryDirectory))
+        {
+            return;
+        }
+
+        foreach (var platformFile in Directory.EnumerateFiles(RepositoryDirectory, ".platform", SearchOption.AllDirectories))
+        {
+            var directory = Path.GetDirectoryName(platformFile)!;
+
+            // skip empty directories
+            if (!Directory.EnumerateFileSystemEntries(directory).Any())
+            {
+                Console.WriteLine($"Directory {Path.GetFileName(directory)} is empty.");
+                continue;
+            }
+
+            JsonDocument metadata;
+            try
+            {
+                var json = await File.ReadAllTextAsync(platformFile).ConfigureAwait(false);
+                metadata = JsonDocument.Parse(json);
+            }
+            catch (Exception)
+            {
+                continue;
+            }
+
+            if (!metadata.RootElement.TryGetProperty("metadata", out var metaElem) ||
+                !metadata.RootElement.TryGetProperty("config", out var configElem))
+            {
+                continue;
+            }
+
+            if (!metaElem.TryGetProperty("type", out var typeElem) ||
+                !metaElem.TryGetProperty("displayName", out var nameElem))
+            {
+                continue;
+            }
+
+            var itemType = typeElem.GetString() ?? string.Empty;
+            var itemName = nameElem.GetString() ?? string.Empty;
+            var description = metaElem.GetProperty("description").GetString() ?? string.Empty;
+            var logicalId = configElem.GetProperty("logicalId").GetString() ?? string.Empty;
+
+            var id = DeployedItems.ContainsKey(itemType) && DeployedItems[itemType].ContainsKey(itemName)
+                ? DeployedItems[itemType][itemName]
+                : string.Empty;
+
+            if (!RepositoryItems.ContainsKey(itemType))
+            {
+                RepositoryItems[itemType] = new Dictionary<string, Item>();
+            }
+
+            var item = new Item(itemType, itemName, description, id, logicalId, directory);
+            item.CollectItemFiles();
+            RepositoryItems[itemType][itemName] = item;
+        }
     }
 
+    public void RefreshDeployedItems()
+        => RefreshDeployedItemsAsync().GetAwaiter().GetResult();
+
     public async Task RefreshDeployedItemsAsync()
     {
         var url = $"{Constants.DefaultApiRootUrl}/v1/workspaces/{WorkspaceId}/items";

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description is completely empty despite extensive .NET implementation with multiple classes, CLI, and tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Empty description fails to document the substantial codebase addition including API classes, console app, and test infrastructure.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** PR description is completely blank, providing no information about the extensive .NET implementation including Fabric API classes, console application, test project, and documentation updates.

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

PR description is completely empty (blank), providing no information about the extensive changes including 33 files with 1552 lines added, creating a complete .NET 8 solution with Fabric API classes, console CLI application, test project, and README updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
