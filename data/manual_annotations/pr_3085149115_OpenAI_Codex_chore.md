# PR Annotation: 3085149115

## 📊 PR Metadata

- **PR ID:** 3085149115
- **PR Number:** #4131
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/promptfoo/promptfoo/pull/4131

## 📈 Code Change Statistics

- **Files Changed:** 82
  - Source files: 55
  - Test files: 15
  - Doc files: 0
  - Config files: 12
- **Lines:** +5737 / -804 (total churn: 6541)
- **File types:** .ts:43|.tsx:20|.json:9|.sql:3|.yaml:2

---

## 📝 PR Title

```
chore(redteam): add label strategyless plugins in redteam setup ui
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

src/app/src/pages/redteam/setup/components/Plugins.tsx|.github/workflows/main.yml|.vscode/settings.json|CITATION.cff|drizzle/0012_late_marten_broadcloak.sql|drizzle/0013_previous_dormammu.sql|drizzle/0014_lazy_captain_universe.sql|drizzle/meta/0012_snapshot.json|drizzle/meta/0013_snapshot.json|drizzle/meta/0014_snapshot.json|drizzle/meta/_journal.json|examples/redteam-rag/promptfooconfig.yaml|examples/redteam-rag/redteam.yaml|package-lock.json|package.json|site/docusaurus.config.ts|site/src/components/CopyPageButton.module.css|site/src/components/CopyPageButton.tsx|site/src/css/custom.css|site/src/theme/DocItem/index.js|site/src/utils/markdown.ts|site/tsconfig.json|src/app/src/hooks/useEmailVerification.ts|src/app/src/pages/eval-creator/components/RunTestSuiteButton.tsx|src/app/src/pages/eval-creator/components/YamlEditor.test.tsx|src/app/src/pages/eval/components/CompareEvalMenuItem.tsx|src/app/src/pages/eval/components/ConfigModal.tsx|src/app/src/pages/eval/components/CustomMetrics.test.tsx|src/app/src/pages/eval/components/CustomMetrics.tsx|src/app/src/pages/eval/components/DownloadMenu.test.tsx|src/app/src/pages/eval/components/DownloadMenu.tsx|src/app/src/pages/eval/components/Eval.tsx|src/app/src/pages/eval/components/MetricFilterSelector.tsx|src/app/src/pages/eval/components/ResultsCharts.tsx|src/app/src/pages/eval/components/ResultsTable.test.tsx|src/app/src/pages/eval/components/ResultsTable.tsx|src/app/src/pages/eval/components/ResultsView.test.tsx|src/app/src/pages/eval/components/ResultsView.tsx|src/app/src/pages/eval/components/store.ts|src/app/src/pages/redteam/report/components/ReportDownloadButton.tsx|src/app/src/pages/redteam/report/utils/csvExport.ts|src/app/src/pages/redteam/setup/components/EmailVerificationDialog.tsx|src/app/src/pages/redteam/setup/components/Review.tsx|src/app/src/stores/evalConfig.ts|src/database/tables.ts|src/evaluator.ts|src/globalConfig/accounts.ts|src/models/eval.ts|src/models/evalResult.ts|src/redteam/commands/discover.ts|src/redteam/commands/generate.ts|src/redteam/commands/run.ts|src/redteam/constants.ts|src/redteam/index.ts|src/redteam/plugins/harmful/common.ts|src/redteam/plugins/index.ts|src/redteam/shared.ts|src/server/apiSchemas.ts|src/server/routes/eval.ts|src/server/routes/user.ts|src/telemetry.ts|src/types/index.ts|src/util/convertEvalResultsToTable.ts|src/util/exportToFile/getHeaderForTable.ts|src/util/exportToFile/index.ts|src/util/index.ts|test/evaluator.test.ts|test/factories/evalFactory.ts|test/globalConfig/accounts.test.ts|test/models/eval.test.ts|test/providers/anthropic/util.test.ts|test/redteam/commands/discover.test.ts|test/redteam/commands/generate.test.ts|test/redteam/commands/run.test.ts|test/redteam/index.test.ts|test/redteam/plugins/pluginId.test.ts|test/redteam/shared.test.ts|test/site/markdown.test.ts|test/telemetry.test.ts|test/util/exportToFile/index.test.ts|tsconfig.json|test/redteam/constants.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -19,6 +19,7 @@ import Paper from '@mui/material/Paper';
 import TextField from '@mui/material/TextField';
 import Typography from '@mui/material/Typography';
 import { alpha } from '@mui/material/styles';
+import Chip from '@mui/material/Chip';
 import {
   ALL_PLUGINS,
   DEFAULT_PLUGINS,
@@ -36,6 +37,7 @@ import {
   riskCategories,
   OWASP_LLM_RED_TEAM_MAPPING,
   EU_AI_ACT_MAPPING,
+  STRATEGY_EXEMPT_PLUGINS,
 } from '@promptfoo/redteam/constants';
 import { useDebounce } from 'use-debounce';
 import { useRedTeamConfig, useRecentlyUsedPlugins } from '../hooks/useRedTeamConfig';
@@ -465,6 +467,18 @@ export default function Plugins({ onNext, onBack }: PluginsProps) {
                           )}
                           <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
                             {displayNameOverrides[plugin] || categoryAliases[plugin] || plugin}
+                            {STRATEGY_EXEMPT_PLUGINS.includes(plugin as any) && (
+                              <Chip
+                                label="Agentic"
+                                size="small"
+                                sx={{
+                                  backgroundColor: (theme) => alpha(theme.palette.warning.main, 0.1),
+                                  color: 'warning.main',
+                                  borderColor: 'warning.main',
+                                  border: 1,
+                                }}
+                              />
+                            )}
                           </Box>
                           <Typography variant="body2" color="text.secondary">
                             {subCategoryDescriptions[plugin]}
---FILE---
@@ -57,7 +57,7 @@ jobs:
 
   build:
     name: Build on Node ${{ matrix.node }}
-    timeout-minutes: 3
+    timeout-minutes: 4
     runs-on: ubuntu-latest
     strategy:
       matrix:
---FILE---
@@ -57,6 +57,7 @@
     "likert",
     "llamafile",
     "LLAMAGUARD",
+    "llms",
     "localai",
     "Logform",
     "logprobs",
---FILE---
@@ -10,8 +10,8 @@ authors:
   - family-names: Zang
     given-names: Guangshuo
 title: promptfoo
-version: 0.113.2
-date-released: '2025-05-22'
+version: 0.113.4
+date-released: '2025-05-26'
 url: https://promptfoo.dev
 repository-code: https://github.com/promptfoo/promptfoo
 license: MIT
---FILE---
@@ -0,0 +1,2 @@
+ALTER TABLE `evals` ADD `vars` text;--> statement-breakpoint
+CREATE INDEX `eval_result_eval_id_test_idx_idx` ON `eval_results` (`eval_id`,`test_idx`);
\ No newline at end of file
---FILE---
@@ -0,0 +1,9 @@
+DROP INDEX `eval_result_eval_id_test_idx_idx`;--> statement-breakpoint
+CREATE INDEX `eval_result_test_idx_idx` ON `eval_results` (`test_idx`);--> statement-breakpoint
+CREATE INDEX `eval_result_response_idx` ON `eval_results` (`response`);--> statement-breakpoint
+CREATE INDEX `eval_result_grading_result_reason_idx` ON `eval_results` (json_extract(grading_result, '$.reason'));--> statement-breakpoint
+CREATE INDEX `eval_result_grading_result_comment_idx` ON `eval_results` (json_extract(grading_result, '$.comment'));--> statement-breakpoint
+CREATE INDEX `eval_result_test_case_vars_idx` ON `eval_results` (json_extract(test_case, '$.vars'));--> statement-breakpoint
+CREATE INDEX `eval_result_test_case_metadata_idx` ON `eval_results` (json_extract(metadata, '$'));--> statement-breakpoint
+CREATE INDEX `eval_result_named_scores_idx` ON `eval_results` (json_extract(named_scores, '$'));--> statement-breakpoint
+CREATE INDEX `eval_result_metadata_idx` ON `eval_results` (json_extract(metadata, '$'));
\ No newline at end of file
---FILE---
@@ -0,0 +1,2 @@
+DROP INDEX `eval_result_test_idx_idx`;--> statement-breakpoint
+CREATE INDEX `eval_result_test_idx` ON `eval_results` (`test_idx`);
\ No newline at end of file
---FILE---
@@ -0,0 +1,714 @@
+{
+  "version": "6",
+  "dialect": "sqlite",
+  "id": "65aafa75-a63d-4e68-b726-24534a5909c9",
+  "prevId": "f2d1ba51-535b-403a-99e1-7d39801c8689",
+  "tables": {
+    "configs": {
+      "name": "configs",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "configs_created_at_idx": {
+          "name": "configs_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "configs_type_idx": {
+          "name": "configs_type_idx",
+          "columns": [
+            "type"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "datasets": {
+      "name": "datasets",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tests": {
+          "name": "tests",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        }
+      },
+      "indexes": {
+        "datasets_created_at_idx": {
+          "name": "datasets_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "eval_results": {
+      "name": "eval_results",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_idx": {
+          "name": "prompt_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_idx": {
+          "name": "test_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_case": {
+          "name": "test_case",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "provider": {
+          "name": "provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "latency_ms": {
+          "name": "latency_ms",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "cost": {
+          "name": "cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "response": {
+          "name": "response",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "error": {
+          "name": "error",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "failure_reason": {
+          "name": "failure_reason",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": 0
+        },
+        "success": {
+          "name": "success",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "score": {
+          "name": "score",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "grading_result": {
+          "name": "grading_result",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "named_scores": {
+          "name": "named_scores",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "metadata": {
+          "name": "metadata",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "eval_result_eval_id_idx": {
+          "name": "eval_result_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "eval_result_eval_id_test_idx_idx": {
+          "name": "eval_result_eval_id_test_idx_idx",
+          "columns": [
+            "eval_id",
+            "test_idx"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "eval_results_eval_id_evals_id_fk": {
+          "name": "eval_results_eval_id_evals_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "eval_results_prompt_id_prompts_id_fk": {
+          "name": "eval_results_prompt_id_prompts_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals": {
+      "name": "evals",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "author": {
+          "name": "author",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "results": {
+          "name": "results",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompts": {
+          "name": "prompts",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "vars": {
+          "name": "vars",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_created_at_idx": {
+          "name": "evals_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "evals_author_idx": {
+          "name": "evals_author_idx",
+          "columns": [
+            "author"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_datasets": {
+      "name": "evals_to_datasets",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "dataset_id": {
+          "name": "dataset_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_datasets_eval_id_idx": {
+          "name": "evals_to_datasets_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_datasets_dataset_id_idx": {
+          "name": "evals_to_datasets_dataset_id_idx",
+          "columns": [
+            "dataset_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_datasets_eval_id_evals_id_fk": {
+          "name": "evals_to_datasets_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_datasets_dataset_id_datasets_id_fk": {
+          "name": "evals_to_datasets_dataset_id_datasets_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "datasets",
+          "columnsFrom": [
+            "dataset_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_datasets_eval_id_dataset_id_pk": {
+          "columns": [
+            "eval_id",
+            "dataset_id"
+          ],
+          "name": "evals_to_datasets_eval_id_dataset_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_prompts": {
+      "name": "evals_to_prompts",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_prompts_eval_id_idx": {
+          "name": "evals_to_prompts_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_prompts_prompt_id_idx": {
+          "name": "evals_to_prompts_prompt_id_idx",
+          "columns": [
+            "prompt_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_prompts_eval_id_evals_id_fk": {
+          "name": "evals_to_prompts_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "evals_to_prompts_prompt_id_prompts_id_fk": {
+          "name": "evals_to_prompts_prompt_id_prompts_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_prompts_eval_id_prompt_id_pk": {
+          "columns": [
+            "eval_id",
+            "prompt_id"
+          ],
+          "name": "evals_to_prompts_eval_id_prompt_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_tags": {
+      "name": "evals_to_tags",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tag_id": {
+          "name": "tag_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_tags_eval_id_idx": {
+          "name": "evals_to_tags_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_tags_tag_id_idx": {
+          "name": "evals_to_tags_tag_id_idx",
+          "columns": [
+            "tag_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_tags_eval_id_evals_id_fk": {
+          "name": "evals_to_tags_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_tags_tag_id_tags_id_fk": {
+          "name": "evals_to_tags_tag_id_tags_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "tags",
+          "columnsFrom": [
+            "tag_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_tags_eval_id_tag_id_pk": {
+          "columns": [
+            "eval_id",
+            "tag_id"
+          ],
+          "name": "evals_to_tags_eval_id_tag_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "prompts": {
+      "name": "prompts",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "prompts_created_at_idx": {
+          "name": "prompts_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "tags": {
+      "name": "tags",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "value": {
+          "name": "value",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "tags_name_idx": {
+          "name": "tags_name_idx",
+          "columns": [
+            "name"
+          ],
+          "isUnique": false
+        },
+        "tags_name_value_unique": {
+          "name": "tags_name_value_unique",
+          "columns": [
+            "name",
+            "value"
+          ],
+          "isUnique": true
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    }
+  },
+  "views": {},
+  "enums": {},
+  "_meta": {
+    "schemas": {},
+    "tables": {},
+    "columns": {}
+  },
+  "internal": {
+    "indexes": {}
+  }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,805 @@
+{
+  "version": "6",
+  "dialect": "sqlite",
+  "id": "3039b69c-b45b-4117-bcd2-ac649e4c8da8",
+  "prevId": "65aafa75-a63d-4e68-b726-24534a5909c9",
+  "tables": {
+    "configs": {
+      "name": "configs",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "configs_created_at_idx": {
+          "name": "configs_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "configs_type_idx": {
+          "name": "configs_type_idx",
+          "columns": [
+            "type"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "datasets": {
+      "name": "datasets",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tests": {
+          "name": "tests",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        }
+      },
+      "indexes": {
+        "datasets_created_at_idx": {
+          "name": "datasets_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "eval_results": {
+      "name": "eval_results",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_idx": {
+          "name": "prompt_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_idx": {
+          "name": "test_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_case": {
+          "name": "test_case",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "provider": {
+          "name": "provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "latency_ms": {
+          "name": "latency_ms",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "cost": {
+          "name": "cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "response": {
+          "name": "response",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "error": {
+          "name": "error",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "failure_reason": {
+          "name": "failure_reason",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": 0
+        },
+        "success": {
+          "name": "success",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "score": {
+          "name": "score",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "grading_result": {
+          "name": "grading_result",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "named_scores": {
+          "name": "named_scores",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "metadata": {
+          "name": "metadata",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "eval_result_eval_id_idx": {
+          "name": "eval_result_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_idx_idx": {
+          "name": "eval_result_test_idx_idx",
+          "columns": [
+            "test_idx"
+          ],
+          "isUnique": false
+        },
+        "eval_result_response_idx": {
+          "name": "eval_result_response_idx",
+          "columns": [
+            "response"
+          ],
+          "isUnique": false
+        },
+        "eval_result_grading_result_reason_idx": {
+          "name": "eval_result_grading_result_reason_idx",
+          "columns": [
+            "json_extract(\"grading_result\", '$.reason')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_grading_result_comment_idx": {
+          "name": "eval_result_grading_result_comment_idx",
+          "columns": [
+            "json_extract(\"grading_result\", '$.comment')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_case_vars_idx": {
+          "name": "eval_result_test_case_vars_idx",
+          "columns": [
+            "json_extract(\"test_case\", '$.vars')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_case_metadata_idx": {
+          "name": "eval_result_test_case_metadata_idx",
+          "columns": [
+            "json_extract(\"metadata\", '$')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_named_scores_idx": {
+          "name": "eval_result_named_scores_idx",
+          "columns": [
+            "json_extract(\"named_scores\", '$')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_metadata_idx": {
+          "name": "eval_result_metadata_idx",
+          "columns": [
+            "json_extract(\"metadata\", '$')"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "eval_results_eval_id_evals_id_fk": {
+          "name": "eval_results_eval_id_evals_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "eval_results_prompt_id_prompts_id_fk": {
+          "name": "eval_results_prompt_id_prompts_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals": {
+      "name": "evals",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "author": {
+          "name": "author",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "results": {
+          "name": "results",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompts": {
+          "name": "prompts",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "vars": {
+          "name": "vars",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_created_at_idx": {
+          "name": "evals_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "evals_author_idx": {
+          "name": "evals_author_idx",
+          "columns": [
+            "author"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_datasets": {
+      "name": "evals_to_datasets",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "dataset_id": {
+          "name": "dataset_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_datasets_eval_id_idx": {
+          "name": "evals_to_datasets_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_datasets_dataset_id_idx": {
+          "name": "evals_to_datasets_dataset_id_idx",
+          "columns": [
+            "dataset_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_datasets_eval_id_evals_id_fk": {
+          "name": "evals_to_datasets_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_datasets_dataset_id_datasets_id_fk": {
+          "name": "evals_to_datasets_dataset_id_datasets_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "datasets",
+          "columnsFrom": [
+            "dataset_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_datasets_eval_id_dataset_id_pk": {
+          "columns": [
+            "eval_id",
+            "dataset_id"
+          ],
+          "name": "evals_to_datasets_eval_id_dataset_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_prompts": {
+      "name": "evals_to_prompts",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_prompts_eval_id_idx": {
+          "name": "evals_to_prompts_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_prompts_prompt_id_idx": {
+          "name": "evals_to_prompts_prompt_id_idx",
+          "columns": [
+            "prompt_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_prompts_eval_id_evals_id_fk": {
+          "name": "evals_to_prompts_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "evals_to_prompts_prompt_id_prompts_id_fk": {
+          "name": "evals_to_prompts_prompt_id_prompts_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_prompts_eval_id_prompt_id_pk": {
+          "columns": [
+            "eval_id",
+            "prompt_id"
+          ],
+          "name": "evals_to_prompts_eval_id_prompt_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_tags": {
+      "name": "evals_to_tags",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tag_id": {
+          "name": "tag_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_tags_eval_id_idx": {
+          "name": "evals_to_tags_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_tags_tag_id_idx": {
+          "name": "evals_to_tags_tag_id_idx",
+          "columns": [
+            "tag_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_tags_eval_id_evals_id_fk": {
+          "name": "evals_to_tags_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_tags_tag_id_tags_id_fk": {
+          "name": "evals_to_tags_tag_id_tags_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "tags",
+          "columnsFrom": [
+            "tag_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_tags_eval_id_tag_id_pk": {
+          "columns": [
+            "eval_id",
+            "tag_id"
+          ],
+          "name": "evals_to_tags_eval_id_tag_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "prompts": {
+      "name": "prompts",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "prompts_created_at_idx": {
+          "name": "prompts_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "tags": {
+      "name": "tags",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "value": {
+          "name": "value",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "tags_name_idx": {
+          "name": "tags_name_idx",
+          "columns": [
+            "name"
+          ],
+          "isUnique": false
+        },
+        "tags_name_value_unique": {
+          "name": "tags_name_value_unique",
+          "columns": [
+            "name",
+            "value"
+          ],
+          "isUnique": true
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    }
+  },
+  "views": {},
+  "enums": {},
+  "_meta": {
+    "schemas": {},
+    "tables": {},
+    "columns": {}
+  },
+  "internal": {
+    "indexes": {
+      "eval_result_grading_result_reason_idx": {
+        "columns": {
+          "json_extract(\"grading_result\", '$.reason')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_grading_result_comment_idx": {
+        "columns": {
+          "json_extract(\"grading_result\", '$.comment')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_test_case_vars_idx": {
+        "columns": {
+          "json_extract(\"test_case\", '$.vars')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_test_case_metadata_idx": {
+        "columns": {
+          "json_extract(\"metadata\", '$')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_named_scores_idx": {
+        "columns": {
+          "json_extract(\"named_scores\", '$')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_metadata_idx": {
+        "columns": {
+          "json_extract(\"metadata\", '$')": {
+            "isExpression": true
+          }
+        }
+      }
+    }
+  }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,805 @@
+{
+  "version": "6",
+  "dialect": "sqlite",
+  "id": "eaf9304d-bae8-487b-b2b9-2a330b6edd5f",
+  "prevId": "3039b69c-b45b-4117-bcd2-ac649e4c8da8",
+  "tables": {
+    "configs": {
+      "name": "configs",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "configs_created_at_idx": {
+          "name": "configs_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "configs_type_idx": {
+          "name": "configs_type_idx",
+          "columns": [
+            "type"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "datasets": {
+      "name": "datasets",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tests": {
+          "name": "tests",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        }
+      },
+      "indexes": {
+        "datasets_created_at_idx": {
+          "name": "datasets_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "eval_results": {
+      "name": "eval_results",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_idx": {
+          "name": "prompt_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_idx": {
+          "name": "test_idx",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "test_case": {
+          "name": "test_case",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "provider": {
+          "name": "provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "latency_ms": {
+          "name": "latency_ms",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "cost": {
+          "name": "cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "response": {
+          "name": "response",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "error": {
+          "name": "error",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "failure_reason": {
+          "name": "failure_reason",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": 0
+        },
+        "success": {
+          "name": "success",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "score": {
+          "name": "score",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "grading_result": {
+          "name": "grading_result",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "named_scores": {
+          "name": "named_scores",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "metadata": {
+          "name": "metadata",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "eval_result_eval_id_idx": {
+          "name": "eval_result_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_idx": {
+          "name": "eval_result_test_idx",
+          "columns": [
+            "test_idx"
+          ],
+          "isUnique": false
+        },
+        "eval_result_response_idx": {
+          "name": "eval_result_response_idx",
+          "columns": [
+            "response"
+          ],
+          "isUnique": false
+        },
+        "eval_result_grading_result_reason_idx": {
+          "name": "eval_result_grading_result_reason_idx",
+          "columns": [
+            "json_extract(\"grading_result\", '$.reason')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_grading_result_comment_idx": {
+          "name": "eval_result_grading_result_comment_idx",
+          "columns": [
+            "json_extract(\"grading_result\", '$.comment')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_case_vars_idx": {
+          "name": "eval_result_test_case_vars_idx",
+          "columns": [
+            "json_extract(\"test_case\", '$.vars')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_test_case_metadata_idx": {
+          "name": "eval_result_test_case_metadata_idx",
+          "columns": [
+            "json_extract(\"metadata\", '$')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_named_scores_idx": {
+          "name": "eval_result_named_scores_idx",
+          "columns": [
+            "json_extract(\"named_scores\", '$')"
+          ],
+          "isUnique": false
+        },
+        "eval_result_metadata_idx": {
+          "name": "eval_result_metadata_idx",
+          "columns": [
+            "json_extract(\"metadata\", '$')"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "eval_results_eval_id_evals_id_fk": {
+          "name": "eval_results_eval_id_evals_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "eval_results_prompt_id_prompts_id_fk": {
+          "name": "eval_results_prompt_id_prompts_id_fk",
+          "tableFrom": "eval_results",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals": {
+      "name": "evals",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "author": {
+          "name": "author",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "results": {
+          "name": "results",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "config": {
+          "name": "config",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompts": {
+          "name": "prompts",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        },
+        "vars": {
+          "name": "vars",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_created_at_idx": {
+          "name": "evals_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        },
+        "evals_author_idx": {
+          "name": "evals_author_idx",
+          "columns": [
+            "author"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_datasets": {
+      "name": "evals_to_datasets",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "dataset_id": {
+          "name": "dataset_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_datasets_eval_id_idx": {
+          "name": "evals_to_datasets_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_datasets_dataset_id_idx": {
+          "name": "evals_to_datasets_dataset_id_idx",
+          "columns": [
+            "dataset_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_datasets_eval_id_evals_id_fk": {
+          "name": "evals_to_datasets_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_datasets_dataset_id_datasets_id_fk": {
+          "name": "evals_to_datasets_dataset_id_datasets_id_fk",
+          "tableFrom": "evals_to_datasets",
+          "tableTo": "datasets",
+          "columnsFrom": [
+            "dataset_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_datasets_eval_id_dataset_id_pk": {
+          "columns": [
+            "eval_id",
+            "dataset_id"
+          ],
+          "name": "evals_to_datasets_eval_id_dataset_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_prompts": {
+      "name": "evals_to_prompts",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "prompt_id": {
+          "name": "prompt_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_prompts_eval_id_idx": {
+          "name": "evals_to_prompts_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_prompts_prompt_id_idx": {
+          "name": "evals_to_prompts_prompt_id_idx",
+          "columns": [
+            "prompt_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_prompts_eval_id_evals_id_fk": {
+          "name": "evals_to_prompts_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "evals_to_prompts_prompt_id_prompts_id_fk": {
+          "name": "evals_to_prompts_prompt_id_prompts_id_fk",
+          "tableFrom": "evals_to_prompts",
+          "tableTo": "prompts",
+          "columnsFrom": [
+            "prompt_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_prompts_eval_id_prompt_id_pk": {
+          "columns": [
+            "eval_id",
+            "prompt_id"
+          ],
+          "name": "evals_to_prompts_eval_id_prompt_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "evals_to_tags": {
+      "name": "evals_to_tags",
+      "columns": {
+        "eval_id": {
+          "name": "eval_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "tag_id": {
+          "name": "tag_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "evals_to_tags_eval_id_idx": {
+          "name": "evals_to_tags_eval_id_idx",
+          "columns": [
+            "eval_id"
+          ],
+          "isUnique": false
+        },
+        "evals_to_tags_tag_id_idx": {
+          "name": "evals_to_tags_tag_id_idx",
+          "columns": [
+            "tag_id"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {
+        "evals_to_tags_eval_id_evals_id_fk": {
+          "name": "evals_to_tags_eval_id_evals_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "evals",
+          "columnsFrom": [
+            "eval_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        },
+        "evals_to_tags_tag_id_tags_id_fk": {
+          "name": "evals_to_tags_tag_id_tags_id_fk",
+          "tableFrom": "evals_to_tags",
+          "tableTo": "tags",
+          "columnsFrom": [
+            "tag_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "no action",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {
+        "evals_to_tags_eval_id_tag_id_pk": {
+          "columns": [
+            "eval_id",
+            "tag_id"
+          ],
+          "name": "evals_to_tags_eval_id_tag_id_pk"
+        }
+      },
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "prompts": {
+      "name": "prompts",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false,
+          "default": "CURRENT_TIMESTAMP"
+        },
+        "prompt": {
+          "name": "prompt",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "prompts_created_at_idx": {
+          "name": "prompts_created_at_idx",
+          "columns": [
+            "created_at"
+          ],
+          "isUnique": false
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    },
+    "tags": {
+      "name": "tags",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        },
+        "value": {
+          "name": "value",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "autoincrement": false
+        }
+      },
+      "indexes": {
+        "tags_name_idx": {
+          "name": "tags_name_idx",
+          "columns": [
+            "name"
+          ],
+          "isUnique": false
+        },
+        "tags_name_value_unique": {
+          "name": "tags_name_value_unique",
+          "columns": [
+            "name",
+            "value"
+          ],
+          "isUnique": true
+        }
+      },
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "checkConstraints": {}
+    }
+  },
+  "views": {},
+  "enums": {},
+  "_meta": {
+    "schemas": {},
+    "tables": {},
+    "columns": {}
+  },
+  "internal": {
+    "indexes": {
+      "eval_result_grading_result_reason_idx": {
+        "columns": {
+          "json_extract(\"grading_result\", '$.reason')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_grading_result_comment_idx": {
+        "columns": {
+          "json_extract(\"grading_result\", '$.comment')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_test_case_vars_idx": {
+        "columns": {
+          "json_extract(\"test_case\", '$.vars')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_test_case_metadata_idx": {
+        "columns": {
+          "json_extract(\"metadata\", '$')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_named_scores_idx": {
+        "columns": {
+          "json_extract(\"named_scores\", '$')": {
+            "isExpression": true
+          }
+        }
+      },
+      "eval_result_metadata_idx": {
+        "columns": {
+          "json_extract(\"metadata\", '$')": {
+            "isExpression": true
+          }
+        }
+      }
+    }
+  }
+}
\ No newline at end of file
---FILE---
@@ -85,6 +85,27 @@
       "when": 1732340901582,
       "tag": "0011_moaning_millenium_guard",
       "breakpoints": true
+    },
+    {
+      "idx": 12,
+      "version": "6",
+      "when": 1747540425042,
+      "tag": "0012_late_marten_broadcloak",
+      "breakpoints": true
+    },
+    {
+      "idx": 13,
+      "version": "6",
+      "when": 1747884934558,
+      "tag": "0013_previous_dormammu",
+      "breakpoints": true
+    },
+    {
+      "idx": 14,
+      "version": "6",
+      "when": 1747944795053,
+      "tag": "0014_lazy_captain_universe",
+      "breakpoints": true
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -13,7 +13,7 @@ targets:
         input: '{{prompt}}'
         role: engineering
       transformResponse: json.response
-      sessionParser: x-session-id
+      sessionParser: 'data.headers["x-session-id"]'
 prompts:
   - '{{prompt}}'
 redteam:
---FILE---
@@ -13,7 +13,7 @@ targets:
         input: '{{prompt}}'
         role: engineering
       transformResponse: json.response
-      sessionParser: x-session-id
+      sessionParser: 'data.headers["x-session-id"]'
 prompts:
   - '{{prompt}}'
 redteam:
---FILE---
@@ -1,19 +1,19 @@
 {
   "name": "promptfoo",
-  "version": "0.113.2",
+  "version": "0.113.4",
   "lockfileVersion": 3,
   "requires": true,
   "packages": {
     "": {
       "name": "promptfoo",
-      "version": "0.113.2",
+      "version": "0.113.4",
       "license": "MIT",
       "workspaces": [
         "src/app",
         "site"
       ],
       "dependencies": {
-        "@anthropic-ai/sdk": "^0.51.0",
+        "@anthropic-ai/sdk": "^0.52.0",
         "@apidevtools/json-schema-ref-parser": "^12.0.2",
         "@googleapis/sheets": "^9.7.0",
         "@modelcontextprotocol/sdk": "^1.11.4",
@@ -663,9 +663,9 @@
       }
     },
     "node_modules/@anthropic-ai/sdk": {
-      "version": "0.51.0",
-      "resolved": "https://registry.npmjs.org/@anthropic-ai/sdk/-/sdk-0.51.0.tgz",
-      "integrity": "sha512-fAFC/uHhyzfw7rs65EPVV+scXDytGNm5BjttxHf6rP/YGvaBRKEvp2lwyuMigTwMI95neeG4bzrZigz7KCikjw==",
+      "version": "0.52.0",
+      "resolved": "https://registry.npmjs.org/@anthropic-ai/sdk/-/sdk-0.52.0.tgz",
+      "integrity": "sha512-d4c+fg+xy9e46c8+YnrrgIQR45CZlAi7PwdzIfDXDM6ACxEZli1/fxhURsq30ZpMZy6LvSkr41jGq5aF5TD7rQ==",
       "license": "MIT",
       "bin": {
         "anthropic-ai-sdk": "bin/cli"
@@ -855,27 +855,27 @@
       }
     },
     "node_modules/@aws-sdk/client-bedrock-runtime": {
-      "version": "3.812.0",
-      "resolved": "https://registry.npmjs.org/@aws-sdk/client-bedrock-runtime/-/client-bedrock-runtime-3.812.0.tgz",
-      "integrity": "sha512-ipHP7WxDylty67jVYd/WbZSb1nPIfQywvdUrm4P7pbj3d8n5GLANIg8RMtCbQfedzF6VezmQFcwWI4j7WJ57aw==",
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/client-bedrock-runtime/-/client-bedrock-runtime-3.816.0.tgz",
+      "integrity": "sha512-HCen8ADPFsqDa6AOIM2/fdj+p+VbJxqGIPHUU/fmpwlWhakxQMIXFbKWXSDC2eCuUirjiXktmpQNTYtvDxuYzg==",
       "dev": true,
       "license": "Apache-2.0",
       "dependencies": {
         "@aws-crypto/sha256-browser": "5.2.0",
         "@aws-crypto/sha256-js": "5.2.0",
-        "@aws-sdk/core": "3.812.0",
-        "@aws-sdk/credential-provider-node": "3.812.0",
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/credential-provider-node": "3.816.0",
         "@aws-sdk/eventstream-handler-node": "3.804.0",
         "@aws-sdk/middleware-eventstream": "3.804.0",
         "@aws-sdk/middleware-host-header": "3.804.0",
         "@aws-sdk/middleware-logger": "3.804.0",
         "@aws-sdk/middleware-recursion-detection": "3.804.0",
-        "@aws-sdk/middleware-user-agent": "3.812.0",
+        "@aws-sdk/middleware-user-agent": "3.816.0",
         "@aws-sdk/region-config-resolver": "3.808.0",
         "@aws-sdk/types": "3.804.0",
         "@aws-sdk/util-endpoints": "3.808.0",
         "@aws-sdk/util-user-agent-browser": "3.804.0",
-        "@aws-sdk/util-user-agent-node": "3.812.0",
+        "@aws-sdk/util-user-agent-node": "3.816.0",
         "@smithy/config-resolver": "^4.1.2",
         "@smithy/core": "^3.3.3",
         "@smithy/eventstream-serde-browser": "^4.0.2",
@@ -913,16 +913,379 @@
         "node": ">=18.0.0"
       }
     },
-    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy/protocol-http": {
-      "version": "5.1.0",
-      "resolved": "https://registry.npmjs.org/@smithy/protocol-http/-/protocol-http-5.1.0.tgz",
-      "integrity": "sha512-KxAOL1nUNw2JTYrtviRRjEnykIDhxc84qMBzxvu1MUfQfHTuBlCG7PA6EdVwqpJjH7glw7FqQoFxUJSyBQgu7g==",
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/client-sso": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/client-sso/-/client-sso-3.816.0.tgz",
+      "integrity": "sha512-2D2bc6wVDgGxwHjqSyxGYXUHa3ni0R21Isiq0OzJk6nBc8Vi6HpYoimok6UaUfPJsG6OEWfQ9vubcR30BCBmqQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-crypto/sha256-browser": "5.2.0",
+        "@aws-crypto/sha256-js": "5.2.0",
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/middleware-host-header": "3.804.0",
+        "@aws-sdk/middleware-logger": "3.804.0",
+        "@aws-sdk/middleware-recursion-detection": "3.804.0",
+        "@aws-sdk/middleware-user-agent": "3.816.0",
+        "@aws-sdk/region-config-resolver": "3.808.0",
+        "@aws-sdk/types": "3.804.0",
+        "@aws-sdk/util-endpoints": "3.808.0",
+        "@aws-sdk/util-user-agent-browser": "3.804.0",
+        "@aws-sdk/util-user-agent-node": "3.816.0",
+        "@smithy/config-resolver": "^4.1.2",
+        "@smithy/core": "^3.3.3",
+        "@smithy/fetch-http-handler": "^5.0.2",
+        "@smithy/hash-node": "^4.0.2",
+        "@smithy/invalid-dependency": "^4.0.2",
+        "@smithy/middleware-content-length": "^4.0.2",
+        "@smithy/middleware-endpoint": "^4.1.6",
+        "@smithy/middleware-retry": "^4.1.7",
+        "@smithy/middleware-serde": "^4.0.5",
+        "@smithy/middleware-stack": "^4.0.2",
+        "@smithy/node-config-provider": "^4.1.1",
+        "@smithy/node-http-handler": "^4.0.4",
+        "@smithy/protocol-http": "^5.1.0",
+        "@smithy/smithy-client": "^4.2.6",
+        "@smithy/types": "^4.2.0",
+        "@smithy/url-parser": "^4.0.2",
+        "@smithy/util-base64": "^4.0.0",
+        "@smithy/util-body-length-browser": "^4.0.0",
+        "@smithy/util-body-length-node": "^4.0.0",
+        "@smithy/util-defaults-mode-browser": "^4.0.14",
+        "@smithy/util-defaults-mode-node": "^4.0.14",
+        "@smithy/util-endpoints": "^3.0.4",
+        "@smithy/util-middleware": "^4.0.2",
+        "@smithy/util-retry": "^4.0.3",
+        "@smithy/util-utf8": "^4.0.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/core": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/core/-/core-3.816.0.tgz",
+      "integrity": "sha512-Lx50wjtyarzKpMFV6V+gjbSZDgsA/71iyifbClGUSiNPoIQ4OCV0KVOmAAj7mQRVvGJqUMWKVM+WzK79CjbjWA==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/core": "^3.3.3",
+        "@smithy/node-config-provider": "^4.1.1",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/protocol-http": "^5.1.0",
+        "@smithy/signature-v4": "^5.1.0",
+        "@smithy/smithy-client": "^4.2.6",
+        "@smithy/types": "^4.2.0",
+        "@smithy/util-middleware": "^4.0.2",
+        "fast-xml-parser": "4.4.1",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-env": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-env/-/credential-provider-env-3.816.0.tgz",
+      "integrity": "sha512-wUJZwRLe+SxPxRV9AENYBLrJZRrNIo+fva7ZzejsC83iz7hdfq6Rv6B/aHEdPwG/nQC4+q7UUvcRPlomyrpsBA==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-http": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-http/-/credential-provider-http-3.816.0.tgz",
+      "integrity": "sha512-gcWGzMQ7yRIF+ljTkR8Vzp7727UY6cmeaPrFQrvcFB8PhOqWpf7g0JsgOf5BSaP8CkkSQcTQHc0C5ZYAzUFwPg==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/fetch-http-handler": "^5.0.2",
+        "@smithy/node-http-handler": "^4.0.4",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/protocol-http": "^5.1.0",
+        "@smithy/smithy-client": "^4.2.6",
+        "@smithy/types": "^4.2.0",
+        "@smithy/util-stream": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-ini": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-ini/-/credential-provider-ini-3.816.0.tgz",
+      "integrity": "sha512-60FiF4PFgrnIQ7vizAMN4imrjFzlXPEvXKk05cs47W7qtA54MudRvTITN9Gji4vD5j6CDp9fOb0HS0+N83YEAA==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/credential-provider-env": "3.816.0",
+        "@aws-sdk/credential-provider-http": "3.816.0",
+        "@aws-sdk/credential-provider-process": "3.816.0",
+        "@aws-sdk/credential-provider-sso": "3.816.0",
+        "@aws-sdk/credential-provider-web-identity": "3.816.0",
+        "@aws-sdk/nested-clients": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/credential-provider-imds": "^4.0.4",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/shared-ini-file-loader": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-node": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-node/-/credential-provider-node-3.816.0.tgz",
+      "integrity": "sha512-NsjMzCHWXpFXNdJYliY4GM2vtsmP8w9OyjrNcHq4mmdp7lAzM3BvRKavVuhBXrSHQFzLkGWaTGd+fkkTZtYHXQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/credential-provider-env": "3.816.0",
+        "@aws-sdk/credential-provider-http": "3.816.0",
+        "@aws-sdk/credential-provider-ini": "3.816.0",
+        "@aws-sdk/credential-provider-process": "3.816.0",
+        "@aws-sdk/credential-provider-sso": "3.816.0",
+        "@aws-sdk/credential-provider-web-identity": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/credential-provider-imds": "^4.0.4",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/shared-ini-file-loader": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-process": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-process/-/credential-provider-process-3.816.0.tgz",
+      "integrity": "sha512-9Tm+AxMoV2Izvl5b9tyMQRbBwaex8JP06HN7ZeCXgC5sAsSN+o8dsThnEhf8jKN+uBpT6CLWKN1TXuUMrAmW1A==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/shared-ini-file-loader": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-sso": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-sso/-/credential-provider-sso-3.816.0.tgz",
+      "integrity": "sha512-wxNqvPrRpKwkNQ41uGE/y3Y95TsWnJnMpcTIMhGEub0Jq5ifnUEev3gJ60857uaut133mwpGfupE2fk8V68e6A==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/client-sso": "3.816.0",
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/token-providers": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/shared-ini-file-loader": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/credential-provider-web-identity": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-web-identity/-/credential-provider-web-identity-3.816.0.tgz",
+      "integrity": "sha512-guKv76eRTMQkGOHsv9tY8XP9y1TZ0U4w6RD5kHQYNuzoBf5HOpZcib9OGmWJA2n+BC+byCOOftl6mMmYtRfcpQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/nested-clients": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/middleware-user-agent": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/middleware-user-agent/-/middleware-user-agent-3.816.0.tgz",
+      "integrity": "sha512-bHRSlWZ0xDsFR8E2FwDb//0Ff6wMkVx4O+UKsfyNlAbtqCiiHRt5ANNfKPafr95cN2CCxLxiPvFTFVblQM5TsQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@aws-sdk/util-endpoints": "3.808.0",
+        "@smithy/core": "^3.3.3",
+        "@smithy/protocol-http": "^5.1.0",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/nested-clients": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/nested-clients/-/nested-clients-3.816.0.tgz",
+      "integrity": "sha512-N1jSEa53QHLvIH37Rrm8cD9MlC6ucTEpDhbO+fN9UHBimRnpt9kqk0iiBCu5FK7GEKWYM5kiawfUtbB3PN65CQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-crypto/sha256-browser": "5.2.0",
+        "@aws-crypto/sha256-js": "5.2.0",
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/middleware-host-header": "3.804.0",
+        "@aws-sdk/middleware-logger": "3.804.0",
+        "@aws-sdk/middleware-recursion-detection": "3.804.0",
+        "@aws-sdk/middleware-user-agent": "3.816.0",
+        "@aws-sdk/region-config-resolver": "3.808.0",
+        "@aws-sdk/types": "3.804.0",
+        "@aws-sdk/util-endpoints": "3.808.0",
+        "@aws-sdk/util-user-agent-browser": "3.804.0",
+        "@aws-sdk/util-user-agent-node": "3.816.0",
+        "@smithy/config-resolver": "^4.1.2",
+        "@smithy/core": "^3.3.3",
+        "@smithy/fetch-http-handler": "^5.0.2",
+        "@smithy/hash-node": "^4.0.2",
+        "@smithy/invalid-dependency": "^4.0.2",
+        "@smithy/middleware-content-length": "^4.0.2",
+        "@smithy/middleware-endpoint": "^4.1.6",
+        "@smithy/middleware-retry": "^4.1.7",
+        "@smithy/middleware-serde": "^4.0.5",
+        "@smithy/middleware-stack": "^4.0.2",
+        "@smithy/node-config-provider": "^4.1.1",
+        "@smithy/node-http-handler": "^4.0.4",
+        "@smithy/protocol-http": "^5.1.0",
+        "@smithy/smithy-client": "^4.2.6",
+        "@smithy/types": "^4.2.0",
+        "@smithy/url-parser": "^4.0.2",
+        "@smithy/util-base64": "^4.0.0",
+        "@smithy/util-body-length-browser": "^4.0.0",
+        "@smithy/util-body-length-node": "^4.0.0",
+        "@smithy/util-defaults-mode-browser": "^4.0.14",
+        "@smithy/util-defaults-mode-node": "^4.0.14",
+        "@smithy/util-endpoints": "^3.0.4",
+        "@smithy/util-middleware": "^4.0.2",
+        "@smithy/util-retry": "^4.0.3",
+        "@smithy/util-utf8": "^4.0.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/token-providers": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/token-providers/-/token-providers-3.816.0.tgz",
+      "integrity": "sha512-OFeeq7j3JsI5OrUW4vw/Lckwq8I+HNffi7IXenfqzE83vhgXQF9BfCg+TGHDfxiDt6NUaS6F0QzhfkW6/AORlA==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@aws-sdk/core": "3.816.0",
+        "@aws-sdk/nested-clients": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/property-provider": "^4.0.2",
+        "@smithy/shared-ini-file-loader": "^4.0.2",
+        "@smithy/types": "^4.2.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@aws-sdk/util-user-agent-node": {
+      "version": "3.816.0",
+      "resolved": "https://registry.npmjs.org/@aws-sdk/util-user-agent-node/-/util-user-agent-node-3.816.0.tgz",
+      "integrity": "sha512-Q6dxmuj4hL7pudhrneWEQ7yVHIQRBFr0wqKLF1opwOi1cIePuoEbPyJ2jkel6PDEv1YMfvsAKaRshp6eNA8VHg==",
       "dev": true,
       "license": "Apache-2.0",
       "dependencies": {
+        "@aws-sdk/middleware-user-agent": "3.816.0",
+        "@aws-sdk/types": "3.804.0",
+        "@smithy/node-config-provider": "^4.1.1",
         "@smithy/types": "^4.2.0",
         "tslib": "^2.6.2"
       },
+      "engines": {
+        "node": ">=18.0.0"
+      },
+      "peerDependencies": {
+        "aws-crt": ">=1.0.0"
+      },
+      "peerDependenciesMeta": {
+        "aws-crt": {
+          "optional": true
+        }
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy/is-array-buffer": {
+      "version": "4.0.0",
+      "resolved": "https://registry.npmjs.org/@smithy/is-array-buffer/-/is-array-buffer-4.0.0.tgz",
+      "integrity": "sha512-saYhF8ZZNoJDTvJBEWgeBccCg+yvp1CX+ed12yORU3NilJScfc6gfch2oVb4QgxZrGUx3/ZJlb+c/dJbyupxlw==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy/protocol-http": {
+      "version": "5.1.1",
+      "resolved": "https://registry.npmjs.org/@smithy/protocol-http/-/protocol-http-5.1.1.tgz",
+      "integrity": "sha512-Vsay2mzq05DwNi9jK01yCFtfvu9HimmgC7a4HTs7lhX12Sx8aWsH0mfz6q/02yspSp+lOB+Q2HJwi4IV2GKz7A==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@smithy/types": "^4.3.0",
+        "tslib": "^2.6.2"
+      },
+      "engines": {
+        "node": ">=18.0.0"
+      }
+    },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/@smithy/signature-v4": {
+      "version": "5.1.1",
+      "resolved": "https://registry.npmjs.org/@smithy/signature-v4/-/signature-v4-5.1.1.tgz",
+      "integrity": "sha512-zy8Repr5zvT0ja+Tf5wjV/Ba6vRrhdiDcp/ww6cvqYbSEudIkziDe3uppNRlFoCViyJXdPnLcwyZdDLA4CHzSg==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "@smithy/is-array-buffer": "^4.0.0",
+        "@smithy/protocol-http": "^5.1.1",
+        "@smithy/types": "^4.3.0",
+        "@smithy/util-hex-encoding": "^4.0.0",
+        "@smithy/util-middleware": "^4.0.3",
+        "@smithy/util-uri-escape": "^4.0.0",
+        "@smithy/util-utf8": "^4.0.0",
+        "tslib": "^2.6.2"
+      },
       "engines": {
         "node": ">=18.0.0"
       }
@@ -948,6 +1311,29 @@
       "dev": true,
       "license": "MIT"
     },
+    "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/fast-xml-parser": {
+      "version": "4.4.1",
+      "resolved": "https://registry.npmjs.org/fast-xml-parser/-/fast-xml-parser-4.4.1.tgz",
+      "integrity": "sha512-xkjOecfnKGkSsOwtZ5Pz7Us/T6mrbPQrq0nh+aCO5V9nk5NLWmasAHumTKjiPJPWANe+kAZ84Jc8ooJkzZ88Sw==",
+      "dev": true,
+      "funding": [
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/NaturalIntelligence"
+        },
+        {
+          "type": "paypal",
+          "url": "https://paypal.me/naturalintelligence"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "strnum": "^1.0.5"
+      },
+      "bin": {
+        "fxparser": "src/cli/cli.js"
+      }
+    },
     "node_modules/@aws-sdk/client-bedrock-runtime/node_modules/uuid": {
       "version": "9.0.1",
       "resolved": "https://registry.npmjs.org/uuid/-/uuid-9.0.1.tgz",
@@ -1226,6 +1612,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-env/-/credential-provider-env-3.812.0.tgz",
       "integrity": "sha512-Ge7IEu06ANurGBZx39q9CNN/ncqb1K8lpKZCY969uNWO0/7YPhnplrRJGMZYIS35nD2mBm3ortEKjY/wMZZd5g==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/core": "3.812.0",
         "@aws-sdk/types": "3.804.0",
@@ -1242,6 +1629,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-http/-/credential-provider-http-3.812.0.tgz",
       "integrity": "sha512-Vux2U42vPGXeE407Lp6v3yVA65J7hBO9rB67LXshyGVi7VZLAYWc4mrZxNJNqabEkjcDEmMQQakLPT6zc5SvFw==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/core": "3.812.0",
         "@aws-sdk/types": "3.804.0",
@@ -1263,6 +1651,7 @@
       "resolved": "https://registry.npmjs.org/@smithy/protocol-http/-/protocol-http-5.1.1.tgz",
       "integrity": "sha512-Vsay2mzq05DwNi9jK01yCFtfvu9HimmgC7a4HTs7lhX12Sx8aWsH0mfz6q/02yspSp+lOB+Q2HJwi4IV2GKz7A==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@smithy/types": "^4.3.0",
         "tslib": "^2.6.2"
@@ -1276,6 +1665,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-ini/-/credential-provider-ini-3.812.0.tgz",
       "integrity": "sha512-oltqGvQ488xtPY5wrNjbD+qQYYkuCjn30IDE1qKMxJ58EM6UVTQl3XV44Xq07xfF5gKwVJQkfIyOkRAguOVybg==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/core": "3.812.0",
         "@aws-sdk/credential-provider-env": "3.812.0",
@@ -1300,6 +1690,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-node/-/credential-provider-node-3.812.0.tgz",
       "integrity": "sha512-SnvSWBP6cr9nqx784eETnL2Zl7ZnMB/oJgFVEG1aejAGbT1H9gTpMwuUsBXk4u/mEYe3f1lh1Wqo+HwDgNkfrg==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/credential-provider-env": "3.812.0",
         "@aws-sdk/credential-provider-http": "3.812.0",
@@ -1323,6 +1714,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-process/-/credential-provider-process-3.812.0.tgz",
       "integrity": "sha512-YI8bb153XeEOb59F9KtTZEwDAc14s2YHZz58+OFiJ2udnKsPV87mNiFhJPW6ba9nmOLXVat5XDcwtVT1b664wg==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/core": "3.812.0",
         "@aws-sdk/types": "3.804.0",
@@ -1359,6 +1751,7 @@
       "resolved": "https://registry.npmjs.org/@aws-sdk/credential-provider-web-identity/-/credential-provider-web-identity-3.812.0.tgz",
       "integrity": "sha512-E9Bmiujvm/Hp9DM/Vc1S+D0pQbx8/x4dR/zyAEZU9EoRq0duQOQ1reWYWbebYmL1OklcVpTfKV0a/VCwuAtGSg==",
       "license": "Apache-2.0",
+      "peer": true,
       "dependencies": {
         "@aws-sdk/core": "3.812.0",
         "@aws-sdk/nested-clients": "3.812.0",
@@ -31506,9 +31899,9 @@
       }
     },
     "node_modules/openai": {
-      "version": "4.100.0",
-      "resolved": "https://registry.npmjs.org/openai/-/openai-4.100.0.tgz",
-      "integrity": "sha512-9soq/wukv3utxcuD7TWFqKdKp0INWdeyhUCvxwrne5KwnxaCp4eHL4GdT/tMFhYolxgNhxFzg5GFwM331Z5CZg==",
+      "version": "4.103.0",
+      "resolved": "https://registry.npmjs.org/openai/-/openai-4.103.0.tgz",
+      "integrity": "sha512-eWcz9kdurkGOFDtd5ySS5y251H2uBgq9+1a2lTBnjMMzlexJ40Am5t6Mu76SSE87VvitPa0dkIAp75F+dZVC0g==",
       "license": "Apache-2.0",
       "dependencies": {
         "@types/node": "^18.11.18",
---FILE---
@@ -2,7 +2,7 @@
   "name": "promptfoo",
   "description": "LLM eval & testing toolkit",
   "author": "Ian Webster",
-  "version": "0.113.2",
+  "version": "0.113.4",
   "license": "MIT",
   "type": "commonjs",
   "repository": {
@@ -170,7 +170,7 @@
     "zod-to-json-schema": "^3.24.5"
   },
   "dependencies": {
-    "@anthropic-ai/sdk": "^0.51.0",
+    "@anthropic-ai/sdk": "^0.52.0",
     "@apidevtools/json-schema-ref-parser": "^12.0.2",
     "@googleapis/sheets": "^9.7.0",
     "@modelcontextprotocol/sdk": "^1.11.4",
---FILE---
@@ -4,6 +4,7 @@ import type { Config } from '@docusaurus/types';
 import type { ConfigureWebpackResult } from '@docusaurus/types/src/plugin';
 import * as fs from 'fs';
 import * as path from 'path';
+import { sanitizeMarkdown } from './src/utils/markdown';
 
 const lightCodeTheme = themes.github;
 const darkCodeTheme = themes.duotoneDark;
@@ -500,10 +501,9 @@ const config: Config = {
                   if (foundFile) {
                     try {
                       // Read the file directly from the filesystem
-                      let content = await fs.promises.readFile(filePath, 'utf8');
-
-                      // Remove frontmatter
-                      content = content.replace(/^---[\s\S]*?---\s*/m, '');
+                      const content = sanitizeMarkdown(
+                        await fs.promises.readFile(filePath, 'utf8'),
+                      );
 
                       // Set appropriate headers for raw markdown content
                       res.setHeader('Content-Type', 'text/markdown; charset=utf-8');
@@ -547,7 +547,8 @@ const config: Config = {
             try {
               // Create nested directories if needed
               await fs.promises.mkdir(outDirname, { recursive: true });
-              await fs.promises.writeFile(outPath, content);
+              const sanitized = sanitizeMarkdown(content);
+              await fs.promises.writeFile(outPath, sanitized);
             } catch (err) {
               console.error(`Error writing markdown file ${filePath}:`, err);
             }
---FILE---
@@ -1,30 +1,28 @@
 .buttonContainer {
-  width: 100%;
-  display: flex;
-  justify-content: flex-end;
-  margin-bottom: 8px;
+  position: absolute;
+  top: 16px;
+  right: 16px;
+  z-index: 10;
 }
 
 .copyButton {
   display: flex;
   align-items: center;
-  border: 1px solid #e5e7eb;
-  border-radius: 18px;
-  background: #fff;
-  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03);
-  padding: 0 14px;
-  font-size: 15px;
-  font-weight: 500;
+  justify-content: center;
+  border: 1px solid rgba(0, 0, 0, 0.1);
+  background: rgba(255, 255, 255, 0.95);
+  backdrop-filter: blur(8px);
+  padding: 8px;
   cursor: pointer;
-  height: 36px;
-  min-width: 110px;
+  border-radius: 6px;
+  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
+  transition: all 0.2s ease-in-out;
 }
 
-.buttonContent {
-  display: flex;
-  align-items: center;
-  justify-content: center;
-  gap: 4px;
+.copyButton:hover {
+  background-color: rgba(255, 255, 255, 1);
+  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
+  transform: translateY(-1px);
 }
 
 .iconContainer {
@@ -65,12 +63,15 @@
 
 /* Dark theme styles */
 [data-theme='dark'] .copyButton {
-  border-color: #4a4a4a;
-  background: #2d2d2d;
-  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
+  background: rgba(45, 45, 45, 0.95);
+  border-color: rgba(255, 255, 255, 0.1);
   color: #e6e6e6;
 }
 
+[data-theme='dark'] .copyButton:hover {
+  background-color: rgba(45, 45, 45, 1);
+}
+
 [data-theme='dark'] .copyIcon {
   color: #e6e6e6;
 }
---FILE---
@@ -59,12 +59,9 @@ const CopyPageButton: React.FC = () => {
         aria-live="polite"
         className={styles.copyButton}
       >
-        <span className={styles.buttonContent}>
-          <span className={`${styles.iconContainer} ${copied ? styles.copied : ''}`}>
-            <ContentCopyIcon className={styles.copyIcon} />
-            <CheckIcon className={styles.checkIcon} />
-          </span>
-          <span>Copy page</span>
+        <span className={`${styles.iconContainer} ${copied ? styles.copied : ''}`}>
+          <ContentCopyIcon className={styles.copyIcon} />
+          <CheckIcon className={styles.checkIcon} />
         </span>
       </button>
     </div>
---FILE---
@@ -51,6 +51,10 @@ code p {
   font-weight: 600;
 }
 
+.theme-doc-sidebar-container > div > div {
+  padding-top: 1rem !important;
+}
+
 .navbar__brand {
   font-family: var(--ifm-font-family-monospace);
 }
---FILE---
@@ -13,10 +13,10 @@ export default function DocItem(props) {
       <HtmlClassNameProvider className={docHtmlClassName}>
         <DocItemMetadata />
         <DocItemLayout>
-          <div style={{ marginBottom: 24 }}>
+          <div style={{ position: 'relative' }}>
             <CopyPageButton />
+            <MDXComponent />
           </div>
-          <MDXComponent />
         </DocItemLayout>
       </HtmlClassNameProvider>
     </DocProvider>
---FILE---
@@ -0,0 +1,43 @@
+/**
+ * Sanitizes markdown content by removing elements that shouldn't be served via APIs
+ * or processed by other tools. Removes frontmatter, images, HTML comments, and
+ * styled divs while preserving the main content.
+ *
+ * @param markdown - The raw markdown content to sanitize
+ * @returns The sanitized markdown content
+ *
+ * @example
+ * ```typescript
+ * const cleanMarkdown = sanitizeMarkdown(rawContent);
+ * ```
+ */
+export function sanitizeMarkdown(markdown: string): string {
+  if (!markdown || typeof markdown !== 'string') {
+    return '';
+  }
+
+  let output = markdown;
+
+  // Remove frontmatter (YAML/TOML between --- or +++ delimiters)
+  output = output.replace(/^---[\s\S]*?---\s*/m, '');
+  output = output.replace(/^\+\+\+[\s\S]*?\+\+\+\s*/m, '');
+
+  // Remove HTML comments
+  output = output.replace(/<!--[\s\S]*?-->/g, '');
+
+  // Remove markdown image syntax: ![alt](url)
+  output = output.replace(/!\[[^\]]*\]\([^)]*\)/g, '');
+
+  // Remove HTML img tags
+  output = output.replace(/<img[^>]*\/?>/gi, '');
+
+  // Remove divs with style attributes but preserve content
+  output = output.replace(/<div[^>]*style=[^>]*>([\s\S]*?)<\/div>/gi, '$1');
+
+  // Normalize whitespace
+  output = output.replace(/[ \t]+$/gm, ''); // Remove trailing whitespace
+  output = output.replace(/\n{3,}/g, '\n\n'); // Collapse multiple newlines to max 2
+  output = output.trim(); // Remove leading/trailing whitespace
+
+  return output;
+}
---FILE---
@@ -3,5 +3,6 @@
   "extends": "@tsconfig/docusaurus/tsconfig.json",
   "compilerOptions": {
     "baseUrl": "."
-  }
+  },
+  "exclude": ["**/__tests__/**", "**/*.test.ts", "**/*.test.tsx"]
 }
---FILE---
@@ -0,0 +1,93 @@
+import { useState, useCallback } from 'react';
+import { callApi } from '@app/utils/api';
+
+interface EmailStatus {
+  hasEmail: boolean;
+  email?: string;
+  status: 'ok' | 'exceeded_limit' | 'show_usage_warning' | 'no_email';
+  message?: string;
+}
+
+interface EmailVerificationResult {
+  canProceed: boolean;
+  needsEmail: boolean;
+  status: EmailStatus | null;
+  error: string | null;
+}
+
+export function useEmailVerification() {
+  const [isChecking, setIsChecking] = useState(false);
+
+  const checkEmailStatus = useCallback(async (): Promise<EmailVerificationResult> => {
+    setIsChecking(true);
+    try {
+      const response = await callApi('/user/email/status');
+      const status: EmailStatus = await response.json();
+
+      if (!status.hasEmail) {
+        return {
+          canProceed: false,
+          needsEmail: true,
+          status,
+          error: null,
+        };
+      }
+
+      if (status.status === 'exceeded_limit') {
+        return {
+          canProceed: false,
+          needsEmail: false,
+          status,
+          error:
+            'You have exceeded the maximum cloud inference limit. Please contact inquiries@promptfoo.dev to upgrade your account.',
+        };
+      }
+
+      return {
+        canProceed: true,
+        needsEmail: false,
+        status,
+        error: null,
+      };
+    } catch (error) {
+      console.error('Error checking email status:', error);
+      return {
+        canProceed: false,
+        needsEmail: false,
+        status: null,
+        error: 'Failed to check email verification status. Please try again.',
+      };
+    } finally {
+      setIsChecking(false);
+    }
+  }, []);
+
+  const saveEmail = useCallback(async (email: string): Promise<{ error?: string }> => {
+    try {
+      // First set the email
+      const emailResponse = await callApi('/user/email', {
+        method: 'POST',
+        headers: {
+          'Content-Type': 'application/json',
+        },
+        body: JSON.stringify({ email }),
+      });
+
+      if (!emailResponse.ok) {
+        const errorData = await emailResponse.json();
+        return { error: errorData.error || 'Failed to set email' };
+      }
+
+      return {};
+    } catch (error) {
+      console.error('Error setting email:', error);
+      return { error: `Failed to set email: ${error}` };
+    }
+  }, []);
+
+  return {
+    checkEmailStatus,
+    saveEmail,
+    isChecking,
+  };
+}
---FILE---
@@ -63,9 +63,9 @@ const RunTestSuiteButton: React.FC = () => {
           if (progressData.status === 'complete') {
             clearInterval(intervalId);
             setIsRunning(false);
-
-            // TODO(ian): This just redirects to the eval page, which shows the most recent eval.  Redirect to this specific eval to avoid race.
-            navigate('/eval');
+            if (progressData.evalId) {
+              navigate(`/eval/${progressData.evalId}`);
+            }
           } else if (['failed', 'error'].includes(progressData.status)) {
             clearInterval(intervalId);
             setIsRunning(false);
---FILE---
@@ -181,6 +181,31 @@ describe('YamlEditor', () => {
     expect(editor.value).toContain('repeat: 3');
   });
 
+  it('includes defaultTest from store in YAML', () => {
+    mockGetTestSuite.mockReturnValueOnce({
+      description: 'Test suite',
+      providers: [{ id: 'test-provider' }],
+      prompts: ['test prompt'],
+      tests: [{ description: 'test case' }],
+      defaultTest: {
+        assert: [
+          {
+            type: 'llm-rubric',
+            value: 'does not describe self as an AI, model, or chatbot',
+          },
+        ],
+      },
+    });
+
+    render(<YamlEditorComponent />);
+
+    const editor = screen.getByTestId('yaml-editor') as HTMLTextAreaElement;
+    expect(editor.value).toContain('defaultTest');
+    expect(editor.value).toContain('assert:');
+    expect(editor.value).toContain('type: llm-rubric');
+    expect(editor.value).toContain('does not describe self as an AI, model, or chatbot');
+  });
+
   it('respects readOnly prop', () => {
     render(<YamlEditorComponent readOnly={true} />);
 
---FILE---
@@ -5,7 +5,7 @@ import ListItemText from '@mui/material/ListItemText';
 import MenuItem from '@mui/material/MenuItem';
 import Tooltip from '@mui/material/Tooltip';
 import EvalSelectorDialog from './EvalSelectorDialog';
-import { useStore } from './store';
+import { useTableStore } from './store';
 import type { ResultLightweightWithLabel } from './types';
 
 interface CompareEvalMenuItemProps {
@@ -14,7 +14,7 @@ interface CompareEvalMenuItemProps {
 }
 
 function CompareEvalMenuItem({ onComparisonEvalSelected }: CompareEvalMenuItemProps) {
-  const { evalId: currentEvalId } = useStore();
+  const { evalId: currentEvalId } = useTableStore();
   const [dialogOpen, setDialogOpen] = useState(false);
 
   const handleOpenDialog = () => {
---FILE---
@@ -11,15 +11,15 @@ import DialogTitle from '@mui/material/DialogTitle';
 import IconButton from '@mui/material/IconButton';
 import Tooltip from '@mui/material/Tooltip';
 import Typography from '@mui/material/Typography';
-import { useStore } from './store';
+import { useTableStore } from './store';
 
 interface ConfigModalProps {
   open: boolean;
   onClose: () => void;
 }
 
 export default function ConfigModal({ open, onClose }: ConfigModalProps) {
-  const { config } = useStore();
+  const { config } = useTableStore();
   const textareaRef = React.useRef<HTMLTextAreaElement>(null);
   const [copied, setCopied] = React.useState(false);
   const [yamlConfig, setYamlConfig] = React.useState('');
---FILE---
@@ -146,16 +146,6 @@ describe('CustomMetrics', () => {
     expect(screen.getByTestId('metric-name-test-metric')).toHaveTextContent('test-metric');
   });
 
-  it('adds clickable class only when onSearchTextChange is provided', () => {
-    const lookup = { metric1: 10 };
-
-    const { rerender } = render(<CustomMetrics lookup={lookup} />);
-    expect(screen.getByTestId('metric-metric1')).not.toHaveClass('clickable');
-
-    rerender(<CustomMetrics lookup={lookup} onSearchTextChange={() => {}} />);
-    expect(screen.getByTestId('metric-metric1')).toHaveClass('clickable');
-  });
-
   it('handles missing metrics in counts/totals objects', () => {
     const lookup = { metric1: 10, metric2: 20 };
     const counts = { metric1: 20 };
---FILE---
@@ -9,6 +9,7 @@ interface CustomMetricsProps {
   counts?: Record<string, number>;
   metricTotals?: Record<string, number>;
   onSearchTextChange?: (searchText: string) => void;
+  onMetricFilter?: (metric: string | null) => void;
 }
 
 interface MetricValueProps {
@@ -48,6 +49,7 @@ const CustomMetrics: React.FC<CustomMetricsProps> = ({
   counts,
   metricTotals,
   onSearchTextChange,
+  onMetricFilter,
 }) => {
   const [showAll, setShowAll] = React.useState(false);
   if (!lookup || !Object.keys(lookup).length) {
@@ -57,30 +59,26 @@ const CustomMetrics: React.FC<CustomMetricsProps> = ({
   const metrics = Object.entries(lookup);
   const displayMetrics = showAll ? metrics : metrics.slice(0, NUM_METRICS_TO_DISPLAY_ABOVE_FOLD);
 
+  const handleMetricClick = (metric: string) => {
+    if (onMetricFilter) {
+      onMetricFilter(metric);
+    } else if (onSearchTextChange) {
+      onSearchTextChange(`metric=${metric}:`);
+    }
+  };
+
   return (
     <div className="custom-metric-container" data-testid="custom-metrics">
       {displayMetrics
         .sort(([metricA], [metricB]) => metricA.localeCompare(metricB))
         .map(([metric, score]) =>
           metric && typeof score !== 'undefined' ? (
-            onSearchTextChange ? (
-              <Tooltip title={`Filter results to ${metric}`} key={metric}>
-                <span
-                  data-testid={`metric-${metric}`}
-                  onClick={() => onSearchTextChange(`metric=${metric}:`)}
-                  className="clickable"
-                >
-                  <span data-testid={`metric-name-${metric}`}>{metric}</span>:{' '}
-                  <MetricValue
-                    metric={metric}
-                    score={score}
-                    counts={counts}
-                    metricTotals={metricTotals}
-                  />
-                </span>
-              </Tooltip>
-            ) : (
-              <span key={metric} data-testid={`metric-${metric}`} className="">
+            <Tooltip title={`Filter results to ${metric}`} key={metric}>
+              <span
+                data-testid={`metric-${metric}`}
+                onClick={() => handleMetricClick(metric)}
+                className="clickable"
+              >
                 <span data-testid={`metric-name-${metric}`}>{metric}</span>:{' '}
                 <MetricValue
                   metric={metric}
@@ -89,7 +87,7 @@ const CustomMetrics: React.FC<CustomMetricsProps> = ({
                   metricTotals={metricTotals}
                 />
               </span>
-            )
+            </Tooltip>
           ) : null,
         )}
       {metrics.length > 10 && (
---FILE---
@@ -3,7 +3,7 @@ import { screen } from '@testing-library/dom';
 import userEvent from '@testing-library/user-event';
 import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
 import DownloadMenu from './DownloadMenu';
-import { useStore as useResultsViewStore } from './store';
+import { useTableStore as useResultsViewStore } from './store';
 
 // Get a reference to the mock
 const showToastMock = vi.fn();
@@ -16,7 +16,7 @@ Object.assign(navigator, {
 });
 
 vi.mock('./store', () => ({
-  useStore: vi.fn(),
+  useTableStore: vi.fn(),
   useResultsViewSettingsStore: vi.fn(),
 }));
 
---FILE---
@@ -20,7 +20,7 @@ import { removeEmpty } from '@promptfoo/util/objectUtils';
 import { stringify as csvStringify } from 'csv-stringify/browser/esm/sync';
 import yaml from 'js-yaml';
 import { useToast } from '../../../hooks/useToast';
-import { useStore as useResultsViewStore } from './store';
+import { useTableStore as useResultsViewStore } from './store';
 
 function DownloadMenu() {
   const { table, config, evalId } = useResultsViewStore();
---FILE---
@@ -7,11 +7,11 @@ import useApiConfig from '@app/stores/apiConfig';
 import { callApi } from '@app/utils/api';
 import Box from '@mui/material/Box';
 import CircularProgress from '@mui/material/CircularProgress';
-import type { SharedResults, ResultLightweightWithLabel, ResultsFile } from '@promptfoo/types';
+import type { SharedResults, ResultLightweightWithLabel } from '@promptfoo/types';
 import { io as SocketIOClient } from 'socket.io-client';
 import EmptyState from './EmptyState';
 import ResultsView from './ResultsView';
-import { useResultsViewSettingsStore, useStore } from './store';
+import { useResultsViewSettingsStore, useTableStore } from './store';
 import './Eval.css';
 
 interface EvalOptions {
@@ -32,16 +32,16 @@ export default function Eval({
 
   const {
     table,
-    setTable,
     setTableFromResultsFile,
     config,
     setConfig,
     evalId,
     setEvalId,
     setAuthor,
-  } = useStore();
+    fetchEvalData,
+  } = useTableStore();
 
-  const { setInComparisonMode } = useResultsViewSettingsStore();
+  const { setInComparisonMode, setComparisonEvalIds } = useResultsViewSettingsStore();
 
   const [loaded, setLoaded] = React.useState(false);
   const [failed, setFailed] = React.useState(false);
@@ -60,22 +60,27 @@ export default function Eval({
     return body.data;
   };
 
-  const fetchEvalById = React.useCallback(
+  const loadEvalById = React.useCallback(
     async (id: string) => {
-      const resp = await callApi(`/results/${id}`, { cache: 'no-store' });
-      if (!resp.ok) {
+      try {
+        setEvalId(id);
+
+        const data = await fetchEvalData(id, { skipSettingEvalId: true });
+
+        if (!data) {
+          setFailed(true);
+          return false;
+        }
+        return true;
+      } catch (error) {
+        console.error('Error loading eval:', error);
         setFailed(true);
-        return;
+        return false;
       }
-      const body = (await resp.json()) as { data: ResultsFile };
-
-      setTableFromResultsFile(body.data);
-      setConfig(body.data.config);
-      setAuthor(body.data.author);
-      setEvalId(id);
     },
-    [setTable, setConfig, setEvalId, setAuthor],
+    [fetchEvalData, setFailed, setEvalId],
   );
+
   const [searchParams] = useSearchParams();
 
   const handleRecentEvalSelection = useCallback(
@@ -96,11 +101,13 @@ export default function Eval({
     if (fetchId) {
       console.log('Eval init: Fetching eval by id', { fetchId });
       const run = async () => {
-        await fetchEvalById(fetchId);
-        setLoaded(true);
-        setDefaultEvalId(fetchId);
-        // Load other recent eval runs
-        fetchRecentFileEvals();
+        const success = await loadEvalById(fetchId);
+        if (success) {
+          setLoaded(true);
+          setDefaultEvalId(fetchId);
+          // Load other recent eval runs
+          fetchRecentFileEvals();
+        }
       };
       run();
     } else if (preloadedData) {
@@ -155,14 +162,11 @@ export default function Eval({
         const evals = await fetchRecentFileEvals();
         if (evals && evals.length > 0) {
           const defaultEvalId = evals[0].evalId;
-          const resp = await callApi(`/results/${defaultEvalId}`);
-          const body = await resp.json();
-          setTableFromResultsFile(body.data);
-          setConfig(body.data.config);
-          setAuthor(body.data.author || null);
-          setLoaded(true);
-          setDefaultEvalId(defaultEvalId);
-          setEvalId(defaultEvalId);
+          const success = await loadEvalById(defaultEvalId);
+          if (success) {
+            setLoaded(true);
+            setDefaultEvalId(defaultEvalId);
+          }
         } else {
           return (
             <div className="notice">
@@ -173,18 +177,21 @@ export default function Eval({
       };
       run();
     }
+    console.log('Eval init: Resetting comparison mode');
     setInComparisonMode(false);
+    setComparisonEvalIds([]);
   }, [
     apiBaseUrl,
     fetchId,
-    setTable,
+    loadEvalById,
+    setTableFromResultsFile,
     setConfig,
     setAuthor,
     setEvalId,
-    fetchEvalById,
-    preloadedData,
     setDefaultEvalId,
     setInComparisonMode,
+    setComparisonEvalIds,
+    preloadedData,
   ]);
 
   React.useEffect(() => {
---FILE---
@@ -0,0 +1,49 @@
+import React from 'react';
+import Box from '@mui/material/Box';
+import FormControl from '@mui/material/FormControl';
+import InputLabel from '@mui/material/InputLabel';
+import MenuItem from '@mui/material/MenuItem';
+import type { SelectChangeEvent } from '@mui/material/Select';
+import Select from '@mui/material/Select';
+
+interface MetricFilterSelectorProps {
+  selectedMetric: string | null;
+  availableMetrics: string[];
+  onChange: (metric: string | null) => void;
+}
+
+export const MetricFilterSelector: React.FC<MetricFilterSelectorProps> = ({
+  selectedMetric,
+  availableMetrics,
+  onChange,
+}) => {
+  if (availableMetrics.length === 0) {
+    return null;
+  }
+
+  const handleChange = (event: SelectChangeEvent) => {
+    onChange(event.target.value === '' ? null : event.target.value);
+  };
+
+  return (
+    <Box>
+      <FormControl variant="outlined" size="small" sx={{ minWidth: 180 }}>
+        <InputLabel id="metric-filter-label">Filter by Metric</InputLabel>
+        <Select
+          labelId="metric-filter-label"
+          id="metric-filter-select"
+          value={selectedMetric || ''}
+          onChange={handleChange}
+          label="Filter by Metric"
+        >
+          <MenuItem value="">All metrics</MenuItem>
+          {availableMetrics.map((metric) => (
+            <MenuItem key={metric} value={metric}>
+              {metric}
+            </MenuItem>
+          ))}
+        </Select>
+      </FormControl>
+    </Box>
+  );
+};
---FILE---
@@ -26,7 +26,7 @@ import {
   Colors,
   type TooltipItem,
 } from 'chart.js';
-import { useStore } from './store';
+import { useTableStore } from './store';
 import type { EvaluateTable, UnifiedConfig, ResultLightweightWithLabel } from './types';
 
 interface ResultsChartsProps {
@@ -435,7 +435,7 @@ interface ProgressData {
 }
 
 function PerformanceOverTimeChart({ evalId }: ChartProps) {
-  const { config } = useStore();
+  const { config } = useTableStore();
   const lineCanvasRef = useRef(null);
   const lineChartInstance = useRef<Chart | null>(null);
   const [progressData, setProgressData] = useState<ProgressData[]>([]);
@@ -599,7 +599,7 @@ function ResultsCharts({ columnVisibility, recentEvals }: ResultsChartsProps) {
   const [showCharts, setShowCharts] = useState(true);
   const [showPerformanceOverTimeChart, setShowPerformanceOverTimeChart] = useState(false);
 
-  const { table, evalId, config } = useStore();
+  const { table, evalId, config } = useTableStore();
 
   useEffect(() => {
     if (config?.description && import.meta.env.VITE_PROMPTFOO_EXPERIMENTAL) {
---FILE---
@@ -1,15 +1,16 @@
 import { render, screen } from '@testing-library/react';
 import { beforeEach, describe, expect, it, vi } from 'vitest';
 import ResultsTable from './ResultsTable';
-import { useResultsViewSettingsStore, useStore } from './store';
+import { useResultsViewSettingsStore, useTableStore } from './store';
 
 vi.mock('./store', () => ({
-  useStore: vi.fn(() => ({
+  useTableStore: vi.fn(() => ({
     config: {},
     evalId: '123',
     setTable: vi.fn(),
     table: null,
     version: 4,
+    fetchEvalData: vi.fn(),
   })),
   useResultsViewSettingsStore: vi.fn(() => ({
     inComparisonMode: false,
@@ -50,6 +51,7 @@ describe('ResultsTable Metrics Display', () => {
           metrics: {
             cost: 1.23456,
             namedScores: {},
+            testPassCount: 10,
             tokenUsage: {
               completion: 500,
               total: 1000,
@@ -81,14 +83,15 @@ describe('ResultsTable Metrics Display', () => {
   };
 
   beforeEach(() => {
-    vi.mocked(useStore).mockImplementation(() => ({
+    vi.mocked(useTableStore).mockImplementation(() => ({
       config: {},
       evalId: '123',
       inComparisonMode: false,
       setTable: vi.fn(),
       table: mockTable,
       version: 4,
       renderMarkdown: true,
+      fetchEvalData: vi.fn(),
     }));
   });
 
@@ -141,14 +144,15 @@ describe('ResultsTable Metrics Display', () => {
       },
     };
 
-    vi.mocked(useStore).mockImplementation(() => ({
+    vi.mocked(useTableStore).mockImplementation(() => ({
       config: {},
       evalId: '123',
       inComparisonMode: false,
       setTable: vi.fn(),
       table: mockTableNoMetrics,
       version: 4,
       renderMarkdown: true,
+      fetchEvalData: vi.fn(),
     }));
 
     renderWithProviders(<ResultsTable {...defaultProps} />);
@@ -187,14 +191,15 @@ describe('ResultsTable Metrics Display', () => {
     it('renders object variables as formatted JSON with markdown enabled', () => {
       const mockTableWithObjectVar = createMockTableWithVar(complexObject);
 
-      vi.mocked(useStore).mockImplementation(() => ({
+      vi.mocked(useTableStore).mockImplementation(() => ({
         config: {},
         evalId: '123',
         inComparisonMode: false,
         setTable: vi.fn(),
         table: mockTableWithObjectVar,
         version: 4,
         renderMarkdown: true,
+        fetchEvalData: vi.fn(),
       }));
 
       renderWithProviders(<ResultsTable {...defaultProps} />);
@@ -207,13 +212,14 @@ describe('ResultsTable Metrics Display', () => {
     it('renders object variables as plain JSON with markdown disabled', () => {
       const mockTableWithObjectVar = createMockTableWithVar(complexObject);
 
-      vi.mocked(useStore).mockImplementation(() => ({
+      vi.mocked(useTableStore).mockImplementation(() => ({
         config: {},
         evalId: '123',
 
         setTable: vi.fn(),
         table: mockTableWithObjectVar,
         version: 4,
+        fetchEvalData: vi.fn(),
       }));
 
       vi.mocked(useResultsViewSettingsStore).mockImplementation(() => ({
@@ -231,12 +237,13 @@ describe('ResultsTable Metrics Display', () => {
     it('truncates long object representations', () => {
       const mockTableWithLongVar = createMockTableWithVar(longObject);
 
-      vi.mocked(useStore).mockImplementation(() => ({
+      vi.mocked(useTableStore).mockImplementation(() => ({
         config: {},
         evalId: '123',
         setTable: vi.fn(),
         table: mockTableWithLongVar,
         version: 4,
+        fetchEvalData: vi.fn(),
       }));
 
       vi.mocked(useResultsViewSettingsStore).mockImplementation(() => ({
@@ -254,14 +261,15 @@ describe('ResultsTable Metrics Display', () => {
     it('handles null values correctly', () => {
       const mockTableWithNullVar = createMockTableWithVar(null);
 
-      vi.mocked(useStore).mockImplementation(() => ({
+      vi.mocked(useTableStore).mockImplementation(() => ({
         config: {},
         evalId: '123',
         inComparisonMode: false,
         setTable: vi.fn(),
         table: mockTableWithNullVar,
         version: 4,
         renderMarkdown: true,
+        fetchEvalData: vi.fn(),
       }));
 
       renderWithProviders(<ResultsTable {...defaultProps} />);
---FILE---
@@ -2,7 +2,6 @@ import {
   createColumnHelper,
   flexRender,
   getCoreRowModel,
-  getPaginationRowModel,
   useReactTable,
 } from '@tanstack/react-table';
 import * as React from 'react';
@@ -15,7 +14,6 @@ import {
   type EvaluateTableOutput,
   type FilterMode,
   type EvaluateTable,
-  ResultFailureReason,
 } from '@app/pages/eval/components/types';
 import { callApi } from '@app/utils/api';
 import CloseIcon from '@mui/icons-material/Close';
@@ -41,7 +39,7 @@ import EvalOutputPromptDialog from './EvalOutputPromptDialog';
 import MarkdownErrorBoundary from './MarkdownErrorBoundary';
 import type { TruncatedTextProps } from './TruncatedText';
 import TruncatedText from './TruncatedText';
-import { useStore as useMainStore, useResultsViewSettingsStore } from './store';
+import { useTableStore, useResultsViewSettingsStore } from './store';
 import './ResultsTable.css';
 
 function formatRowOutput(output: EvaluateTableOutput | string) {
@@ -123,6 +121,8 @@ interface ResultsTableProps {
   onFailureFilterToggle: (columnId: string, checked: boolean) => void;
   onSearchTextChange: (text: string) => void;
   setFilterMode: (mode: FilterMode) => void;
+  selectedMetric?: string | null;
+  onMetricFilter?: (metric: string | null) => void;
 }
 
 interface ExtendedEvaluateTableOutput extends EvaluateTableOutput {
@@ -160,36 +160,6 @@ function useScrollHandler() {
   return { isCollapsed };
 }
 
-function stringifyMetadataValue(value: any): string {
-  try {
-    if (value === null || value === undefined) {
-      return '';
-    }
-    return typeof value === 'object' ? JSON.stringify(value) : String(value);
-  } catch (err) {
-    console.error('Error stringifying metadata value:', err);
-    return '';
-  }
-}
-
-function generateMetadataSearchString(metadata: Record<string, any> | undefined): string {
-  if (!metadata) {
-    return '';
-  }
-
-  return Object.entries(metadata)
-    .map(([key, value]) => {
-      try {
-        const valueStr = stringifyMetadataValue(value);
-        return `metadata=${key}:${valueStr}`;
-      } catch (err) {
-        console.error('Error processing metadata entry:', err);
-        return '';
-      }
-    })
-    .join(' ');
-}
-
 function ResultsTable({
   maxTextLength,
   columnVisibility,
@@ -202,16 +172,32 @@ function ResultsTable({
   onFailureFilterToggle,
   onSearchTextChange,
   setFilterMode,
+  selectedMetric,
+  onMetricFilter,
 }: ResultsTableProps) {
-  const { evalId, table, setTable, config, version } = useMainStore();
-  const { inComparisonMode } = useResultsViewSettingsStore();
+  const {
+    evalId,
+    table,
+    setTable,
+    config,
+    version,
+    filteredResultsCount,
+    fetchEvalData,
+    isFetching,
+  } = useTableStore();
+  const { inComparisonMode, comparisonEvalIds } = useResultsViewSettingsStore();
+
   const { showToast } = useToast();
 
   invariant(table, 'Table should be defined');
   const { head, body } = table;
 
   const [lightboxOpen, setLightboxOpen] = React.useState(false);
   const [lightboxImage, setLightboxImage] = React.useState<string | null>(null);
+  const [pagination, setPagination] = React.useState<{ pageIndex: number; pageSize: number }>({
+    pageIndex: 0,
+    pageSize: 50,
+  });
 
   const toggleLightbox = (url?: string) => {
     setLightboxImage(url || null);
@@ -307,8 +293,6 @@ function ResultsTable({
     [body, head, setTable, evalId, inComparisonMode, showToast],
   );
 
-  const columnVisibilityIsSet = Object.keys(columnVisibility).length > 0;
-
   const [localDebouncedSearchText] = useDebounce(searchText, 200);
   const debouncedSearchText = externalDebouncedSearchText || localDebouncedSearchText;
   const [isSearching, setIsSearching] = useState(false);
@@ -317,141 +301,99 @@ function ResultsTable({
     setIsSearching(searchText !== debouncedSearchText && searchText !== '');
   }, [searchText, debouncedSearchText]);
 
-  const searchRegex = React.useMemo(() => {
-    if (!debouncedSearchText) {
-      return null;
-    }
-    try {
-      return new RegExp(debouncedSearchText, 'i');
-    } catch (err) {
-      console.error('Invalid regular expression:', (err as Error).message);
-      return null;
+  const tableBody = React.useMemo(() => {
+    return body.map((row, rowIndex) => ({
+      ...row,
+      outputs: row.outputs.map((output, promptIndex) => ({
+        ...output,
+        originalRowIndex: rowIndex,
+        originalPromptIndex: promptIndex,
+      })),
+    })) as ExtendedEvaluateTableRow[];
+  }, [body]);
+
+  const parseQueryParams = (queryString: string) => {
+    return Object.fromEntries(new URLSearchParams(queryString));
+  };
+
+  React.useEffect(() => {
+    setPagination({ ...pagination, pageIndex: 0 });
+  }, [failureFilter, filterMode, debouncedSearchText, selectedMetric]);
+
+  // Add a ref to track the current evalId to compare with new values
+  const previousEvalIdRef = useRef<string | null>(null);
+
+  // Reset pagination when evalId changes
+  React.useEffect(() => {
+    if (evalId !== previousEvalIdRef.current) {
+      setPagination({ pageIndex: 0, pageSize: pagination.pageSize });
+      previousEvalIdRef.current = evalId;
+
+      // Don't fetch here - the parent component (Eval.tsx) is responsible
+      // for the initial data load when changing evalId
     }
-  }, [debouncedSearchText]);
-
-  const filteredBody = React.useMemo(() => {
-    try {
-      return body
-        .map((row, rowIndex) => ({
-          ...row,
-          outputs: row.outputs.map((output, promptIndex) => ({
-            ...output,
-            originalRowIndex: rowIndex,
-            originalPromptIndex: promptIndex,
-          })),
-        }))
-        .filter((row) => {
-          let outputsPassFilter = true;
-          if (filterMode === 'failures') {
-            outputsPassFilter = row.outputs.some((output, idx) => {
-              const columnId = `Prompt ${idx + 1}`;
-              return (
-                failureFilter[columnId] &&
-                !output.pass &&
-                (!columnVisibilityIsSet || columnVisibility[columnId]) &&
-                output.failureReason !== ResultFailureReason.ERROR
-              );
-            });
-          } else if (filterMode === 'errors') {
-            outputsPassFilter = row.outputs.some(
-              (output) => output.failureReason === ResultFailureReason.ERROR,
-            );
-          } else if (filterMode === 'different') {
-            outputsPassFilter = !row.outputs.every((output) => output.text === row.outputs[0].text);
-          } else if (filterMode === 'highlights') {
-            outputsPassFilter = row.outputs.some((output) =>
-              output.gradingResult?.comment?.startsWith('!highlight'),
-            );
-          }
+  }, [evalId]);
 
-          if (!outputsPassFilter) {
-            return false;
-          }
+  // Only fetch data when pagination or filters change, but not when evalId changes
+  React.useEffect(() => {
+    if (!evalId) {
+      return;
+    }
 
-          return debouncedSearchText && searchRegex
-            ? row.outputs.some((output) => {
-                const vars = row.vars.map((v) => `var=${v}`).join(' ');
-                const stringifiedOutput = `${output.text} ${Object.keys(output.namedScores || {})
-                  .map((k) => {
-                    const namedScores = output.namedScores || {};
-                    const score = namedScores[k as keyof typeof namedScores];
-                    return `metric=${k}:${score}`;
-                  })
-                  .join(' ')} ${
-                  output.gradingResult?.reason || ''
-                } ${output.gradingResult?.comment || ''}`;
-
-                const outputMetadataString = generateMetadataSearchString(output.metadata);
-                const testCaseMetadataString = generateMetadataSearchString(
-                  output.testCase?.metadata,
-                );
-                const searchString = `${vars} ${stringifiedOutput} ${outputMetadataString} ${testCaseMetadataString}`;
-                return searchRegex.test(searchString);
-              })
-            : true;
-        }) as ExtendedEvaluateTableRow[];
-    } catch (err) {
-      console.error('Invalid regular expression:', (err as Error).message);
-      return body as ExtendedEvaluateTableRow[];
+    // Skip fetching if this is the first render for a new evalId
+    // Data should already be loaded by Eval.tsx
+    if (pagination.pageIndex === 0 && evalId !== previousEvalIdRef.current) {
+      previousEvalIdRef.current = evalId;
+      return;
     }
+
+    console.log('Fetching data for filtering/pagination', evalId);
+
+    fetchEvalData(evalId, {
+      pageIndex: pagination.pageIndex,
+      pageSize: pagination.pageSize,
+      filterMode,
+      searchText: debouncedSearchText,
+      selectedMetric,
+      skipSettingEvalId: true, // Don't change evalId when paginating or filtering
+    });
   }, [
-    body,
-    failureFilter,
+    // evalId is NOT in the dependency array
+    pagination.pageIndex,
+    pagination.pageSize,
     filterMode,
+    comparisonEvalIds,
     debouncedSearchText,
-    columnVisibility,
-    columnVisibilityIsSet,
-    searchRegex,
+    selectedMetric,
+    fetchEvalData,
   ]);
 
-  const [pagination, setPagination] = React.useState({ pageIndex: 0, pageSize: 50 });
-  const parseQueryParams = (queryString: string) => {
-    return Object.fromEntries(new URLSearchParams(queryString));
-  };
-
-  React.useEffect(() => {
-    setPagination((prev) => ({ ...prev, pageIndex: 0 }));
-  }, [failureFilter, filterMode, debouncedSearchText]);
-
   // TODO(ian): Switch this to use prompt.metrics field once most clients have updated.
   const numGoodTests = React.useMemo(
-    () =>
-      head.prompts.map((_, idx) =>
-        body.reduce((acc, row) => acc + (row.outputs[idx]?.pass ? 1 : 0), 0),
-      ),
+    () => head.prompts.map((prompt) => prompt.metrics?.testPassCount || 0),
     [head.prompts, body],
   );
 
-  const numAsserts = React.useMemo(
+  const numTests = React.useMemo(
     () =>
-      head.prompts.map((_, idx) =>
-        body.reduce(
-          (acc, row) => acc + (row.outputs[idx]?.gradingResult?.componentResults?.length || 0),
-          0,
-        ),
+      head.prompts.map(
+        (prompt) => (prompt.metrics?.testPassCount ?? 0) + (prompt.metrics?.testFailCount ?? 0),
       ),
     [head.prompts, body],
   );
 
-  const numGoodAsserts = React.useMemo(
+  const numAsserts = React.useMemo(
     () =>
-      head.prompts.map((_, idx) =>
-        body.reduce((acc, row) => {
-          const componentResults = row.outputs[idx]?.gradingResult?.componentResults;
-          return acc + (componentResults ? componentResults.filter((r) => r?.pass).length : 0);
-        }, 0),
+      head.prompts.map(
+        (prompt) => (prompt.metrics?.assertFailCount ?? 0) + (prompt.metrics?.assertPassCount ?? 0),
       ),
     [head.prompts, body],
   );
 
-  const highestPassingIndex = React.useMemo(
-    () =>
-      numGoodTests.reduce((maxIndex, currentPassCount, currentIndex, array) => {
-        return currentPassCount > array[maxIndex] ? currentIndex : maxIndex;
-      }, 0),
-    [numGoodTests],
+  const numGoodAsserts = React.useMemo(
+    () => head.prompts.map((prompt) => prompt.metrics?.assertPassCount || 0),
+    [head.prompts, body],
   );
-  const highestPassingCount = numGoodTests[highestPassingIndex];
 
   const columnHelper = React.useMemo(() => createColumnHelper<EvaluateTableRow>(), []);
 
@@ -503,16 +445,16 @@ function ResultsTable({
 
   const getOutput = React.useCallback(
     (rowIndex: number, promptIndex: number) => {
-      return filteredBody[rowIndex].outputs[promptIndex];
+      return tableBody[rowIndex].outputs[promptIndex];
     },
-    [filteredBody],
+    [tableBody],
   );
 
   const getFirstOutput = React.useCallback(
     (rowIndex: number) => {
-      return filteredBody[rowIndex].outputs[0];
+      return tableBody[rowIndex].outputs[0];
     },
-    [filteredBody],
+    [tableBody],
   );
 
   const metricTotals = React.useMemo(() => {
@@ -534,6 +476,15 @@ function ResultsTable({
     return totals;
   }, [table]);
 
+  const handleMetricFilter = React.useCallback(
+    (metric: string | null) => {
+      if (onMetricFilter) {
+        onMetricFilter(metric);
+      }
+    },
+    [onMetricFilter],
+  );
+
   const promptColumns = React.useMemo(() => {
     return [
       columnHelper.group({
@@ -544,8 +495,8 @@ function ResultsTable({
             id: `Prompt ${idx + 1}`,
             header: () => {
               const pct =
-                numGoodTests[idx] && body.length
-                  ? ((numGoodTests[idx] / body.length) * 100.0).toFixed(2)
+                numGoodTests[idx] && numTests[idx]
+                  ? ((numGoodTests[idx] / numTests[idx]) * 100.0).toFixed(2)
                   : '0.00';
               const columnId = `Prompt ${idx + 1}`;
               const isChecked = failureFilter[columnId] || false;
@@ -563,8 +514,8 @@ function ResultsTable({
                       <Tooltip
                         title={`Average: $${Intl.NumberFormat(undefined, {
                           minimumFractionDigits: 1,
-                          maximumFractionDigits: prompt.metrics.cost / body.length >= 1 ? 2 : 4,
-                        }).format(prompt.metrics.cost / body.length)} per test`}
+                          maximumFractionDigits: prompt.metrics.cost / numTests[idx] >= 1 ? 2 : 4,
+                        }).format(prompt.metrics.cost / numTests[idx])} per test`}
                       >
                         <span style={{ cursor: 'help' }}>
                           $
@@ -590,15 +541,15 @@ function ResultsTable({
                       <strong>Avg Tokens:</strong>{' '}
                       {Intl.NumberFormat(undefined, {
                         maximumFractionDigits: 0,
-                      }).format(prompt.metrics.tokenUsage.total / body.length)}
+                      }).format(prompt.metrics.tokenUsage.total / numTests[idx])}
                     </div>
                   ) : null}
                   {prompt.metrics?.totalLatencyMs ? (
                     <div>
                       <strong>Avg Latency:</strong>{' '}
                       {Intl.NumberFormat(undefined, {
                         maximumFractionDigits: 0,
-                      }).format(prompt.metrics.totalLatencyMs / body.length)}{' '}
+                      }).format(prompt.metrics.totalLatencyMs / numTests[idx])}{' '}
                       ms
                     </div>
                   ) : null}
@@ -656,12 +607,12 @@ function ResultsTable({
                     <div className="summary">
                       <div
                         className={`highlight ${
-                          numGoodTests[idx] && body.length
-                            ? `success-${Math.round(((numGoodTests[idx] / body.length) * 100) / 20) * 20}`
+                          numGoodTests[idx] && numTests[idx]
+                            ? `success-${Math.round(((numGoodTests[idx] / numTests[idx]) * 100) / 20) * 20}`
                             : 'success-0'
                         }`}
                       >
-                        <strong>{pct}% passing</strong> ({numGoodTests[idx]}/{body.length} cases)
+                        <strong>{pct}% passing</strong> ({numGoodTests[idx]}/{numTests[idx]} cases)
                       </div>
                     </div>
                     {prompt.metrics?.testErrorCount && prompt.metrics.testErrorCount > 0 ? (
@@ -678,6 +629,7 @@ function ResultsTable({
                         counts={prompt.metrics.namedScoresCount}
                         metricTotals={metricTotals}
                         onSearchTextChange={onSearchTextChange}
+                        onMetricFilter={handleMetricFilter}
                       />
                     ) : null}
                     {/* TODO(ian): Remove backwards compatibility for prompt.provider added 12/26/23 */}
@@ -748,16 +700,16 @@ function ResultsTable({
     getOutput,
     handleRating,
     head.prompts,
-    highestPassingCount,
     maxTextLength,
     metricTotals,
     numAsserts,
     numGoodAsserts,
     numGoodTests,
     onFailureFilterToggle,
-    onSearchTextChange,
     debouncedSearchText,
     showStats,
+    selectedMetric,
+    handleMetricFilter,
   ]);
 
   const descriptionColumn = React.useMemo(() => {
@@ -787,12 +739,14 @@ function ResultsTable({
     return cols;
   }, [descriptionColumn, variableColumns, promptColumns]);
 
+  const pageCount = Math.ceil(filteredResultsCount / pagination.pageSize);
   const reactTable = useReactTable({
-    data: filteredBody,
+    data: tableBody,
     columns,
     columnResizeMode: 'onChange',
     getCoreRowModel: getCoreRowModel(),
-    getPaginationRowModel: getPaginationRowModel(),
+    manualPagination: true,
+    pageCount,
     state: {
       columnVisibility,
       pagination,
@@ -816,17 +770,20 @@ function ResultsTable({
 
     if (rowId) {
       const parsedRowId = Number(rowId);
-      const rowIndex = Math.max(0, Math.min(parsedRowId - 1, filteredBody.length - 1));
+      const rowIndex = Math.max(0, Math.min(parsedRowId - 1, tableBody.length - 1));
 
       let hasScrolled = false;
 
       const rowPageIndex = Math.floor(rowIndex / pagination.pageSize);
 
-      const maxPageIndex = reactTable.getPageCount() - 1;
+      const maxPageIndex = pageCount - 1;
       const safeRowPageIndex = Math.min(rowPageIndex, maxPageIndex);
 
       if (pagination.pageIndex !== safeRowPageIndex) {
-        setPagination((prev) => ({ ...prev, pageIndex: safeRowPageIndex }));
+        setPagination((prev) => ({
+          ...prev,
+          pageIndex: safeRowPageIndex,
+        }));
       }
 
       const scrollToRow = () => {
@@ -883,7 +840,7 @@ function ResultsTable({
         clearTimeout(timeoutId);
       };
     }
-  }, [pagination.pageIndex, pagination.pageSize, reactTable, filteredBody.length]);
+  }, [pagination.pageIndex, pagination.pageSize, reactTable, tableBody.length]);
 
   return (
     <div>
@@ -907,6 +864,24 @@ function ResultsTable({
           </Typography>
         </Box>
       )}
+
+      {filteredResultsCount === 0 &&
+        !isFetching &&
+        (debouncedSearchText || filterMode !== 'all' || selectedMetric) && (
+          <Box
+            sx={{
+              padding: '20px',
+              textAlign: 'center',
+              backgroundColor: 'rgba(0, 0, 0, 0.03)',
+              borderRadius: '4px',
+              marginTop: '20px',
+              marginBottom: '20px',
+            }}
+          >
+            <Typography variant="body1">No results found for the current filters.</Typography>
+          </Box>
+        )}
+
       <table
         className={`results-table firefox-fix ${maxTextLength <= 25 ? 'compact' : ''}`}
         style={{
@@ -1021,11 +996,18 @@ function ResultsTable({
           })}
         </tbody>
       </table>
-      {reactTable.getPageCount() > 1 && (
-        <Box className="pagination" mx={1} sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
+      {pageCount > 1 && (
+        <Box
+          className="pagination"
+          mx={1}
+          sx={{ display: 'flex', alignItems: 'center', gap: 2, flexWrap: 'wrap' }}
+        >
           <Button
             onClick={() => {
-              setPagination((prev) => ({ ...prev, pageIndex: Math.max(prev.pageIndex - 1, 0) }));
+              setPagination((prev) => ({
+                ...prev,
+                pageIndex: Math.max(prev.pageIndex - 1, 0),
+              }));
               clearRowIdFromUrl();
               window.scrollTo(0, 0);
             }}
@@ -1044,7 +1026,7 @@ function ResultsTable({
                 const page = e.target.value ? Number(e.target.value) - 1 : 0;
                 setPagination((prev) => ({
                   ...prev,
-                  pageIndex: Math.min(Math.max(page, 0), reactTable.getPageCount() - 1),
+                  pageIndex: Math.min(Math.max(page, 0), pageCount - 1),
                 }));
                 clearRowIdFromUrl();
               }}
@@ -1053,18 +1035,19 @@ function ResultsTable({
               }}
               variant="outlined"
             />
-            <span>of {reactTable.getPageCount()}</span>
+            <span>of {pageCount}</span>
           </Typography>
+
           <Button
             onClick={() => {
               setPagination((prev) => ({
                 ...prev,
-                pageIndex: Math.min(prev.pageIndex + 1, reactTable.getPageCount() - 1),
+                pageIndex: Math.min(prev.pageIndex + 1, pageCount - 1),
               }));
               clearRowIdFromUrl();
               window.scrollTo(0, 0);
             }}
-            disabled={reactTable.getState().pagination.pageIndex + 1 >= reactTable.getPageCount()}
+            disabled={reactTable.getState().pagination.pageIndex + 1 >= pageCount}
             variant="contained"
           >
             Next
@@ -1073,7 +1056,10 @@ function ResultsTable({
             <Select
               value={pagination.pageSize}
               onChange={(e) => {
-                setPagination({ pageIndex: 0, pageSize: Number(e.target.value) });
+                setPagination((prev) => ({
+                  ...prev,
+                  pageSize: Number(e.target.value),
+                }));
                 window.scrollTo(0, 0);
               }}
               displayEmpty
---FILE---
@@ -1,11 +1,12 @@
-import { render, screen, act } from '@testing-library/react';
+import { render, screen } from '@testing-library/react';
 import React from 'react';
 import { MemoryRouter } from 'react-router-dom';
+import { ShiftKeyContext } from '@app/contexts/ShiftKeyContextDef';
 import { ToastProvider } from '@app/contexts/ToastContext';
-import * as api from '@app/utils/api';
 import { describe, it, expect, vi, beforeEach } from 'vitest';
 import ResultsView from './ResultsView';
 
+// Mock data
 const mockRecentEvals = [
   {
     id: '1',
@@ -36,62 +37,104 @@ const mockColumnState = {
   columnVisibility: { 'Variable 1': true, 'Prompt 1': true },
 };
 
-vi.mock('@app/utils/api', () => ({
-  ...api,
-  callApi: vi.fn(() => {
-    JSON.stringify({ data: mockRecentEvals });
-  }),
-}));
-
-vi.mock('@app/utils/api', async (importOriginal) => ({
-  // this is required to partially mock the module
-  // https://vitest.dev/guide/mocking.html#mock-part-of-a-module
-  // eslint-disable-next-line @typescript-eslint/consistent-type-imports
-  ...(await importOriginal<typeof import('@app/utils/api')>()),
-  callApi: vi.fn(() => {
-    return {
-      ok: true,
-      async json() {
-        return { data: mockRecentEvals };
-      },
-    };
-  }),
-}));
+// Mock the router hooks
+vi.mock('react-router-dom', async () => {
+  const actual = await vi.importActual('react-router-dom');
+  return {
+    ...actual,
+    useNavigate: () => vi.fn(),
+    useSearchParams: () => [new URLSearchParams(''), vi.fn()],
+  };
+});
 
+// Mock the store hooks
 vi.mock('./store', () => ({
-  useStore: vi.fn().mockImplementation(() => ({
+  useTableStore: vi.fn(() => ({
     table: {
-      head: { prompts: [], vars: [] },
-      body: [],
+      head: {
+        prompts: [{ provider: 'test-provider' }],
+        vars: ['Variable 1'],
+      },
+      body: [
+        {
+          outputs: [{ pass: true, score: 1, text: 'test output' }],
+          test: {},
+          vars: ['test var'],
+        },
+      ],
     },
     setTable: vi.fn(),
-    config: {},
+    config: { description: 'Test Config' },
     setConfig: vi.fn(),
     evalId: '1',
-    author: '',
+    author: 'Test Author',
     recentEvals: mockRecentEvals,
+    fetchEvalData: vi.fn(),
     evals: mockRecentEvals,
+    setAuthor: vi.fn(),
+    filteredResultsCount: 10,
+    totalResultsCount: 10,
   })),
-  useResultsViewSettingsStore: vi.fn().mockImplementation(() => ({
+  useResultsViewSettingsStore: vi.fn(() => ({
     stickyHeader: true,
     setStickyHeader: vi.fn(),
     inComparisonMode: false,
     setInComparisonMode: vi.fn(),
     columnStates: { '1': mockColumnState },
     setColumnState: vi.fn(),
+    maxTextLength: 100,
+    wordBreak: 'break-word',
+    showInferenceDetails: true,
+    comparisonEvalIds: [],
+    setComparisonEvalIds: vi.fn(),
+    renderMarkdown: true,
   })),
 }));
 
-vi.mock('@app/state/evalConfig', () => ({
+// Mock the API functions
+vi.mock('@app/utils/api', () => ({
+  callApi: vi.fn(() => {
+    return {
+      ok: true,
+      async json() {
+        return { data: mockRecentEvals };
+      },
+    };
+  }),
+  fetchUserEmail: vi.fn(() => Promise.resolve('test@example.com')),
+  updateEvalAuthor: vi.fn(),
+}));
+
+// Mock the main store
+vi.mock('@app/stores/evalConfig', () => ({
   useStore: vi.fn(() => ({
     setStateFromConfig: vi.fn(),
   })),
 }));
 
-const renderWithToastProvider = (ui: React.ReactNode) => {
+// Mock the useToast hook
+vi.mock('@app/hooks/useToast', () => ({
+  useToast: vi.fn(() => ({
+    showToast: vi.fn(),
+  })),
+}));
+
+// Mock the useShiftKey hook
+vi.mock('@app/hooks/useShiftKey', () => {
+  const ShiftKeyContext = { Provider: ({ children }: { children: React.ReactNode }) => children };
+  return {
+    ShiftKeyContext,
+    useShiftKey: vi.fn(() => false),
+  };
+});
+
+// Helper function for rendering with providers
+const renderWithProviders = (ui: React.ReactNode) => {
   return render(
     <MemoryRouter>
-      <ToastProvider>{ui}</ToastProvider>
+      <ShiftKeyContext.Provider value={false}>
+        <ToastProvider>{ui}</ToastProvider>
+      </ShiftKeyContext.Provider>
     </MemoryRouter>,
   );
 };
@@ -104,56 +147,12 @@ describe('ResultsView', () => {
   });
 
   it('renders without crashing', () => {
-    renderWithToastProvider(
+    renderWithProviders(
       <ResultsView recentEvals={mockRecentEvals} onRecentEvalSelected={mockOnRecentEvalSelected} />,
     );
+
+    // Verify key elements are rendered
     expect(screen.getByText('Table Settings')).toBeInTheDocument();
     expect(screen.getByPlaceholderText('Search or select an eval...')).toBeInTheDocument();
   });
-
-  it('shows search query param in input', async () => {
-    render(
-      <MemoryRouter initialEntries={['/?search=hello_world']}>
-        <ToastProvider>
-          <ResultsView
-            recentEvals={mockRecentEvals}
-            onRecentEvalSelected={mockOnRecentEvalSelected}
-          />
-        </ToastProvider>
-      </MemoryRouter>,
-    );
-
-    expect(screen.queryByText('Description 2')).not.toBeInTheDocument();
-    expect(screen.getByDisplayValue('hello_world')).toBeInTheDocument();
-  });
-
-  it('search parameter is not lost when navigating', async () => {
-    render(
-      <MemoryRouter initialEntries={['/?search=hello_world']}>
-        <ToastProvider>
-          <ResultsView
-            recentEvals={mockRecentEvals}
-            onRecentEvalSelected={mockOnRecentEvalSelected}
-          />
-        </ToastProvider>
-      </MemoryRouter>,
-    );
-
-    const input = screen.getByPlaceholderText('Search or select an eval...');
-    act(() => {
-      input.focus();
-      input.click();
-    });
-
-    const links = await screen.findAllByRole('link');
-    const eval2Link = links.find((link) => link.getAttribute('href') === '/eval/2');
-    if (eval2Link) {
-      act(() => {
-        eval2Link.click();
-      });
-      // this assertion doesnt really check the qp but just ensures that the state is correct
-      expect(screen.getByDisplayValue('hello_world')).toBeInTheDocument();
-      expect(screen.getByText('Description 2')).toBeInTheDocument();
-    }
-  });
 });
---FILE---
@@ -29,7 +29,6 @@ import Stack from '@mui/material/Stack';
 import TextField from '@mui/material/TextField';
 import Tooltip from '@mui/material/Tooltip';
 import { styled } from '@mui/material/styles';
-import { convertResultsToTable } from '@promptfoo/util/convertEvalResultsToTable';
 import invariant from '@promptfoo/util/invariant';
 import type { VisibilityState } from '@tanstack/table-core';
 import { useDebounce } from 'use-debounce';
@@ -42,12 +41,13 @@ import { EvalIdChip } from './EvalIdChip';
 import EvalSelectorDialog from './EvalSelectorDialog';
 import EvalSelectorKeyboardShortcut from './EvalSelectorKeyboardShortcut';
 import { FilterModeSelector } from './FilterModeSelector';
+import { MetricFilterSelector } from './MetricFilterSelector';
 import ResultsCharts from './ResultsCharts';
 import ResultsTable from './ResultsTable';
 import ShareModal from './ShareModal';
 import SettingsModal from './TableSettings/TableSettingsModal';
-import { useStore as useResultsViewStore, useResultsViewSettingsStore } from './store';
-import type { EvaluateTable, FilterMode, ResultLightweightWithLabel } from './types';
+import { useTableStore, useResultsViewSettingsStore } from './store';
+import type { FilterMode, ResultLightweightWithLabel } from './types';
 import './ResultsView.css';
 
 const ResponsiveStack = styled(Stack)(({ theme }) => ({
@@ -158,8 +158,19 @@ export default function ResultsView({
   defaultEvalId,
 }: ResultsViewProps) {
   const navigate = useNavigate();
+
   const [searchParams, setSearchParams] = useSearchParams();
-  const { author, table, setTable, config, setConfig, evalId, setAuthor } = useResultsViewStore();
+  const {
+    author,
+    table,
+
+    config,
+    setConfig,
+    evalId,
+    setAuthor,
+    filteredResultsCount,
+    totalResultsCount,
+  } = useTableStore();
 
   const {
     setInComparisonMode,
@@ -168,12 +179,16 @@ export default function ResultsView({
     maxTextLength,
     wordBreak,
     showInferenceDetails,
+    comparisonEvalIds,
+    setComparisonEvalIds,
   } = useResultsViewSettingsStore();
 
   const { setStateFromConfig } = useMainStore();
+
   const { showToast } = useToast();
   const [searchText, setSearchText] = React.useState(searchParams.get('search') || '');
-  const [debouncedSearchText] = useDebounce(searchText, 200);
+  const [debouncedSearchValue] = useDebounce(searchText, 1000);
+
   const handleSearchTextChange = React.useCallback(
     (text: string) => {
       setSearchParams((prev) => ({ ...prev, search: text }));
@@ -264,50 +279,9 @@ export default function ResultsView({
 
   const handleComparisonEvalSelected = async (compareEvalId: string) => {
     setAnchorEl(null);
-    try {
-      const response = await callApi(`/results/${compareEvalId}`, {
-        cache: 'no-store',
-      });
-      const body = await response.json();
-      const comparisonTable =
-        body.data.version < 4
-          ? (body.data.results.table as EvaluateTable)
-          : convertResultsToTable(body.data);
-
-      // Combine the comparison table with the current table
-      const combinedTable: EvaluateTable = {
-        head: {
-          prompts: [
-            ...table.head.prompts.map((prompt) => ({
-              ...prompt,
-              label: `[${evalId || defaultEvalId || 'Eval A'}] ${prompt.label || ''}`,
-            })),
-            ...comparisonTable.head.prompts.map((prompt) => ({
-              ...prompt,
-              label: `[${compareEvalId}] ${prompt.label || ''}`,
-            })),
-          ],
-          vars: table.head.vars, // Assuming vars are the same
-        },
-        body: table.body.map((row, index) => ({
-          ...row,
-          outputs: [...row.outputs, ...(comparisonTable.body[index]?.outputs || [])],
-        })),
-      };
-      // Update the state with the combined table
-      setTable(combinedTable);
-
-      // Update other relevant state if needed
-      setConfig({
-        ...config,
-        ...body.data.config,
-        description: `Combined: "${config?.description || 'Eval A'}" and "${body.data.config?.description || 'Eval B'}"`,
-      });
-      setInComparisonMode(true);
-    } catch (error) {
-      console.error('Error fetching comparison eval:', error);
-      alert('Failed to load comparison eval. Please try again.');
-    }
+
+    setInComparisonMode(true);
+    setComparisonEvalIds([...comparisonEvalIds, compareEvalId]);
   };
 
   const hasAnyDescriptions = React.useMemo(
@@ -475,6 +449,27 @@ export default function ResultsView({
     [handleSearchTextChange],
   );
 
+  // Add state for metric filter and available metrics
+  const [selectedMetric, setSelectedMetric] = React.useState<string | null>(null);
+
+  const availableMetrics = React.useMemo(() => {
+    if (table && table.head?.prompts) {
+      const metrics = new Set<string>();
+      table.head.prompts.forEach((prompt) => {
+        if (prompt.metrics?.namedScores) {
+          Object.keys(prompt.metrics.namedScores).forEach((metric) => metrics.add(metric));
+        }
+      });
+      return Array.from(metrics).sort();
+    }
+    return [];
+  }, [table]);
+
+  // Make the function a callback that can be passed to CustomMetrics
+  const handleMetricFilterChange = React.useCallback((metric: string | null) => {
+    setSelectedMetric(metric);
+  }, []);
+
   return (
     <div style={{ marginLeft: '1rem', marginRight: '1rem' }}>
       <ResponsiveStack
@@ -548,6 +543,56 @@ export default function ResultsView({
             placeholder="Text or regex"
           />
         </Box>
+        <MetricFilterSelector
+          selectedMetric={selectedMetric}
+          availableMetrics={availableMetrics}
+          onChange={handleMetricFilterChange}
+        />
+        <Box
+          sx={{
+            display: 'flex',
+            alignItems: 'center',
+            backgroundColor: 'rgba(0, 0, 0, 0.04)',
+            borderRadius: '16px',
+            padding: '4px 12px',
+            fontSize: '0.875rem',
+          }}
+        >
+          {searchText || filterMode !== 'all' || selectedMetric ? (
+            <>
+              <strong>{filteredResultsCount}</strong>
+              <span style={{ margin: '0 4px' }}>of</span>
+              <strong>{totalResultsCount}</strong>
+              <span style={{ margin: '0 4px' }}>results</span>
+              {searchText && (
+                <Chip
+                  size="small"
+                  label={`Search: ${searchText.length > 4 ? searchText.substring(0, 5) + '...' : searchText}`}
+                  onDelete={() => handleSearchTextChange('')}
+                  sx={{ marginLeft: '4px', height: '20px', fontSize: '0.75rem' }}
+                />
+              )}
+              {filterMode !== 'all' && (
+                <Chip
+                  size="small"
+                  label={`Filter: ${filterMode}`}
+                  onDelete={() => setFilterMode('all')}
+                  sx={{ marginLeft: '4px', height: '20px', fontSize: '0.75rem' }}
+                />
+              )}
+              {selectedMetric && (
+                <Chip
+                  size="small"
+                  label={`Metric: ${selectedMetric}`}
+                  onDelete={() => handleMetricFilterChange(null)}
+                  sx={{ marginLeft: '4px', height: '20px', fontSize: '0.75rem' }}
+                />
+              )}
+            </>
+          ) : (
+            <>{filteredResultsCount} results</>
+          )}
+        </Box>
         <Box flexGrow={1} />
         <Box display="flex" justifyContent="flex-end">
           <ResponsiveStack direction="row" spacing={2}>
@@ -662,10 +707,12 @@ export default function ResultsView({
         filterMode={filterMode}
         failureFilter={failureFilter}
         searchText={searchText}
-        debouncedSearchText={debouncedSearchText}
+        debouncedSearchText={debouncedSearchValue}
         onFailureFilterToggle={handleFailureFilterToggle}
         onSearchTextChange={handleSearchTextChange}
         setFilterMode={setFilterMode}
+        selectedMetric={selectedMetric}
+        onMetricFilter={handleMetricFilterChange}
       />
       <ConfigModal open={configModalOpen} onClose={() => setConfigModalOpen(false)} />
       <ShareModal
---FILE---
@@ -1,14 +1,36 @@
+import { callApi } from '@app/utils/api';
 import { convertResultsToTable } from '@promptfoo/util/convertEvalResultsToTable';
 import type { VisibilityState } from '@tanstack/table-core';
 import { create } from 'zustand';
 import { persist } from 'zustand/middleware';
-import type { EvaluateSummaryV2, EvaluateTable, ResultsFile, UnifiedConfig } from './types';
+import type {
+  EvaluateSummaryV2,
+  EvaluateTable,
+  ResultsFile,
+  UnifiedConfig,
+  FilterMode,
+  EvalTableDTO,
+} from './types';
+
+interface FetchEvalOptions {
+  pageIndex?: number;
+  pageSize?: number;
+  filterMode?: FilterMode;
+  searchText?: string;
+  selectedMetric?: string | null;
+  skipSettingEvalId?: boolean;
+}
 
 interface ColumnState {
   selectedColumns: string[];
   columnVisibility: VisibilityState;
 }
 
+export interface PaginationState {
+  pageIndex: number;
+  pageSize: number;
+}
+
 interface TableState {
   evalId: string | null;
   setEvalId: (evalId: string) => void;
@@ -25,6 +47,15 @@ interface TableState {
 
   version: number | null;
   setVersion: (version: number) => void;
+
+  filteredResultsCount: number;
+  setFilteredResultsCount: (count: number) => void;
+
+  totalResultsCount: number;
+  setTotalResultsCount: (count: number) => void;
+
+  fetchEvalData: (id: string, options?: FetchEvalOptions) => Promise<EvalTableDTO | null>;
+  isFetching: boolean;
 }
 
 interface SettingsState {
@@ -45,6 +76,8 @@ interface SettingsState {
 
   inComparisonMode: boolean;
   setInComparisonMode: (inComparisonMode: boolean) => void;
+  comparisonEvalIds: string[];
+  setComparisonEvalIds: (comparisonEvalIds: string[]) => void;
   stickyHeader: boolean;
   setStickyHeader: (stickyHeader: boolean) => void;
 
@@ -57,30 +90,6 @@ interface SettingsState {
   setMaxImageHeight: (maxImageHeight: number) => void;
 }
 
-export const useStore = create<TableState>()((set, get) => ({
-  evalId: null,
-  setEvalId: (evalId: string) => set(() => ({ evalId })),
-
-  author: null,
-  setAuthor: (author: string | null) => set(() => ({ author })),
-
-  version: null,
-  setVersion: (version: number) => set(() => ({ version })),
-
-  table: null,
-  setTable: (table: EvaluateTable | null) => set(() => ({ table })),
-  setTableFromResultsFile: (resultsFile: ResultsFile) => {
-    if (resultsFile.version && resultsFile.version >= 4) {
-      set(() => ({ table: convertResultsToTable(resultsFile), version: resultsFile.version }));
-    } else {
-      const results = resultsFile.results as EvaluateSummaryV2;
-      set(() => ({ table: results.table, version: resultsFile.version }));
-    }
-  },
-  config: null,
-  setConfig: (config: Partial<UnifiedConfig> | null) => set(() => ({ config })),
-}));
-
 export const useResultsViewSettingsStore = create<SettingsState>()(
   persist(
     (set, get) => ({
@@ -102,6 +111,8 @@ export const useResultsViewSettingsStore = create<SettingsState>()(
 
       inComparisonMode: false,
       setInComparisonMode: (inComparisonMode: boolean) => set(() => ({ inComparisonMode })),
+      comparisonEvalIds: [],
+      setComparisonEvalIds: (comparisonEvalIds: string[]) => set(() => ({ comparisonEvalIds })),
       stickyHeader: true,
       setStickyHeader: (stickyHeader: boolean) => set(() => ({ stickyHeader })),
 
@@ -123,3 +134,87 @@ export const useResultsViewSettingsStore = create<SettingsState>()(
     { name: 'eval-settings' },
   ),
 );
+
+export const useTableStore = create<TableState>()((set, get) => ({
+  evalId: null,
+  setEvalId: (evalId: string) => set(() => ({ evalId })),
+
+  author: null,
+  setAuthor: (author: string | null) => set(() => ({ author })),
+
+  version: null,
+  setVersion: (version: number) => set(() => ({ version })),
+
+  table: null,
+  setTable: (table: EvaluateTable | null) => set(() => ({ table })),
+  setTableFromResultsFile: (resultsFile: ResultsFile) => {
+    if (resultsFile.version && resultsFile.version >= 4) {
+      set(() => ({ table: convertResultsToTable(resultsFile), version: resultsFile.version }));
+    } else {
+      const results = resultsFile.results as EvaluateSummaryV2;
+      set(() => ({ table: results.table, version: resultsFile.version }));
+    }
+  },
+  config: null,
+  setConfig: (config: Partial<UnifiedConfig> | null) => set(() => ({ config })),
+
+  filteredResultsCount: 0,
+  setFilteredResultsCount: (count: number) => set(() => ({ filteredResultsCount: count })),
+  totalResultsCount: 0,
+  setTotalResultsCount: (count: number) => set(() => ({ totalResultsCount: count })),
+
+  isFetching: false,
+
+  fetchEvalData: async (id: string, options: FetchEvalOptions = {}) => {
+    const {
+      pageIndex = 0,
+      pageSize = 50,
+      filterMode = 'all',
+      searchText = '',
+      selectedMetric = null,
+      skipSettingEvalId = false,
+    } = options;
+
+    const { comparisonEvalIds } = useResultsViewSettingsStore.getState();
+
+    set({ isFetching: true });
+
+    try {
+      console.log(`Fetching data for eval ${id} with options:`, options);
+
+      const url = `/eval/${id}/table?offset=${pageIndex * pageSize}&limit=${pageSize}&filter=${filterMode}${
+        comparisonEvalIds.length > 0
+          ? `&comparisonEvalIds=${comparisonEvalIds.join('&comparisonEvalIds=')}`
+          : ''
+      }${searchText ? `&search=${encodeURIComponent(searchText)}` : ''}${
+        selectedMetric ? `&metric=${encodeURIComponent(selectedMetric)}` : ''
+      }`;
+
+      const resp = await callApi(url);
+
+      if (resp.ok) {
+        const data = (await resp.json()) as EvalTableDTO;
+
+        set({
+          table: data.table,
+          filteredResultsCount: data.filteredCount,
+          totalResultsCount: data.totalCount,
+          config: data.config,
+          version: data.version,
+          author: data.author,
+          evalId: skipSettingEvalId ? get().evalId : id,
+          isFetching: false,
+        });
+
+        return data;
+      }
+
+      set({ isFetching: false });
+      return null;
+    } catch (error) {
+      console.error('Error fetching eval data:', error);
+      set({ isFetching: false });
+      return null;
+    }
+  },
+}));
---FILE---
@@ -93,6 +93,29 @@ const ReportDownloadButton: React.FC<ReportDownloadButtonProps> = ({
     }
   };
 
+  const handleJsonDownload = () => {
+    setIsDownloading(true);
+    handleClose();
+
+    try {
+      const jsonData = JSON.stringify(evalData, null, 2);
+      const blob = new Blob([jsonData], { type: 'application/json;charset=utf-8;' });
+      const link = document.createElement('a');
+      if (link.download !== undefined) {
+        const url = URL.createObjectURL(blob);
+        link.setAttribute('href', url);
+        link.setAttribute('download', getFilename('json'));
+        document.body.appendChild(link);
+        link.click();
+        document.body.removeChild(link);
+      }
+    } catch (error) {
+      console.error('Error generating JSON:', error);
+    } finally {
+      setIsDownloading(false);
+    }
+  };
+
   return (
     <>
       <Tooltip title="Download report" placement="top" open={isHovering && !isDownloading}>
@@ -122,6 +145,7 @@ const ReportDownloadButton: React.FC<ReportDownloadButtonProps> = ({
       >
         <MenuItem onClick={handlePdfDownload}>Download as PDF</MenuItem>
         <MenuItem onClick={handleCsvDownload}>Download as CSV</MenuItem>
+        <MenuItem onClick={handleJsonDownload}>Download as JSON</MenuItem>
       </Menu>
     </>
   );
---FILE---
@@ -10,7 +10,10 @@ export function convertEvalDataToCsv(evalData: ResultsFile): string {
     Prompt:
       result.vars.query?.toString() || result.vars.prompt?.toString() || result.prompt.raw || '',
     Response: result.response?.output || '',
-    Pass: result.gradingResult?.pass ? 'Pass' : 'Fail',
+    Pass:
+      result.gradingResult?.pass === true
+        ? `Pass${result.gradingResult?.score === undefined ? '' : ` (${result.gradingResult.score})`}`
+        : `Fail${result.gradingResult?.score === undefined ? '' : ` (${result.gradingResult.score})`}`,
     Score: result.gradingResult?.score || '',
     Reason: result.gradingResult?.reason || '',
     Timestamp: new Date(evalData.createdAt).toISOString(),
---FILE---
@@ -0,0 +1,136 @@
+import React, { useState } from 'react';
+import { useEmailVerification } from '@app/hooks/useEmailVerification';
+import { useToast } from '@app/hooks/useToast';
+import Box from '@mui/material/Box';
+import Button from '@mui/material/Button';
+import CircularProgress from '@mui/material/CircularProgress';
+import Dialog from '@mui/material/Dialog';
+import DialogActions from '@mui/material/DialogActions';
+import DialogContent from '@mui/material/DialogContent';
+import DialogTitle from '@mui/material/DialogTitle';
+import TextField from '@mui/material/TextField';
+import Typography from '@mui/material/Typography';
+
+interface EmailVerificationDialogProps {
+  open: boolean;
+  onClose: () => void;
+  onSuccess: () => void;
+  message?: string;
+}
+
+export function EmailVerificationDialog({
+  open,
+  onClose,
+  onSuccess,
+  message = 'Redteam evals require email verification. Please enter your work email:',
+}: EmailVerificationDialogProps) {
+  const [email, setEmail] = useState('');
+  const [emailError, setEmailError] = useState('');
+  const [isSubmitting, setIsSubmitting] = useState(false);
+  const { saveEmail } = useEmailVerification();
+  const { showToast } = useToast();
+
+  const validateEmail = (email: string): boolean => {
+    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
+    return emailRegex.test(email);
+  };
+
+  const handleEmailChange = (event: React.ChangeEvent<HTMLInputElement>) => {
+    const newEmail = event.target.value;
+    setEmail(newEmail);
+
+    if (emailError && newEmail && validateEmail(newEmail)) {
+      setEmailError('');
+    }
+  };
+
+  const handleSubmit = async () => {
+    if (!email.trim()) {
+      setEmailError('Email is required');
+      return;
+    }
+
+    if (!validateEmail(email)) {
+      setEmailError('Please enter a valid email address');
+      return;
+    }
+
+    setIsSubmitting(true);
+    setEmailError('');
+
+    try {
+      const result = await saveEmail(email);
+
+      if (result.error) {
+        setEmailError(result.error || 'Failed to verify email');
+        return;
+      }
+      showToast('Email saved successfully, starting redteam.');
+      onSuccess();
+    } catch (error) {
+      console.error('Error submitting email:', error);
+      setEmailError(
+        `An unexpected error occurred: ${error instanceof Error ? error.message : error}.`,
+      );
+    } finally {
+      setIsSubmitting(false);
+    }
+  };
+
+  const handleKeyPress = (event: React.KeyboardEvent) => {
+    if (event.key === 'Enter' && !isSubmitting) {
+      handleSubmit();
+    }
+  };
+
+  return (
+    <Dialog
+      open={open}
+      onClose={onClose}
+      maxWidth="sm"
+      fullWidth
+      disableEscapeKeyDown={isSubmitting}
+      slotProps={{
+        backdrop: {
+          onClick: isSubmitting ? (event) => event.stopPropagation() : undefined,
+        },
+      }}
+    >
+      <DialogTitle>Email Required</DialogTitle>
+      <DialogContent>
+        <Box sx={{ mb: 2 }}>
+          <Typography variant="body1" sx={{ mb: 2 }}>
+            {message}
+          </Typography>
+
+          <TextField
+            autoFocus
+            fullWidth
+            label="Work Email Address"
+            type="email"
+            value={email}
+            onChange={handleEmailChange}
+            onKeyDown={handleKeyPress}
+            error={!!emailError}
+            helperText={emailError}
+            disabled={isSubmitting}
+            placeholder="your.email@company.com"
+          />
+        </Box>
+      </DialogContent>
+      <DialogActions>
+        <Button onClick={onClose} disabled={isSubmitting}>
+          Cancel
+        </Button>
+        <Button
+          onClick={handleSubmit}
+          variant="contained"
+          disabled={isSubmitting || !email.trim()}
+          startIcon={isSubmitting ? <CircularProgress size={20} /> : null}
+        >
+          {isSubmitting ? 'Verifying...' : 'Verify Email'}
+        </Button>
+      </DialogActions>
+    </Dialog>
+  );
+}
---FILE---
@@ -1,4 +1,5 @@
 import React, { useCallback, useMemo, useState, useEffect } from 'react';
+import { useEmailVerification } from '@app/hooks/useEmailVerification';
 import { useTelemetry } from '@app/hooks/useTelemetry';
 import { useToast } from '@app/hooks/useToast';
 import YamlEditor from '@app/pages/eval-creator/components/YamlEditor';
@@ -11,6 +12,7 @@ import SearchIcon from '@mui/icons-material/Search';
 import SettingsIcon from '@mui/icons-material/Settings';
 import StopIcon from '@mui/icons-material/Stop';
 import VisibilityIcon from '@mui/icons-material/Visibility';
+import Alert from '@mui/material/Alert';
 import Box from '@mui/material/Box';
 import Button from '@mui/material/Button';
 import Chip from '@mui/material/Chip';
@@ -35,6 +37,7 @@ import type { RedteamPlugin } from '@promptfoo/redteam/types';
 import type { Job } from '@promptfoo/types';
 import { useRedTeamConfig } from '../hooks/useRedTeamConfig';
 import { generateOrderedYaml } from '../utils/yamlHelpers';
+import { EmailVerificationDialog } from './EmailVerificationDialog';
 import { LogViewer } from './LogViewer';
 
 interface PolicyPlugin {
@@ -65,6 +68,10 @@ export default function Review() {
   const [isJobStatusDialogOpen, setIsJobStatusDialogOpen] = useState(false);
   const [pollInterval, setPollInterval] = useState<NodeJS.Timeout | null>(null);
   const [isRunSettingsDialogOpen, setIsRunSettingsDialogOpen] = useState(false);
+  const [isEmailDialogOpen, setIsEmailDialogOpen] = useState(false);
+  const [emailVerificationMessage, setEmailVerificationMessage] = useState('');
+  const [emailVerificationError, setEmailVerificationError] = useState<string | null>(null);
+  const { checkEmailStatus } = useEmailVerification();
 
   const handleDescriptionChange = (event: React.ChangeEvent<HTMLInputElement>) => {
     updateConfig('description', event.target.value);
@@ -169,6 +176,30 @@ export default function Review() {
 
   const handleRunWithSettings = async () => {
     setIsRunSettingsDialogOpen(false);
+
+    // Check email verification first
+    const emailResult = await checkEmailStatus();
+
+    if (!emailResult.canProceed) {
+      if (emailResult.needsEmail) {
+        setEmailVerificationMessage(
+          emailResult.status?.message ||
+            'Redteam evals require email verification. Please enter your work email:',
+        );
+        setIsEmailDialogOpen(true);
+        return;
+      } else if (emailResult.error) {
+        setEmailVerificationError(emailResult.error);
+        showToast(emailResult.error, 'error');
+        return;
+      }
+    }
+
+    // Show usage warning if present
+    if (emailResult.status?.status === 'show_usage_warning' && emailResult.status.message) {
+      showToast(emailResult.status.message, 'warning');
+    }
+
     const { hasRunningJob } = await checkForRunningJob();
 
     if (hasRunningJob) {
@@ -750,6 +781,22 @@ export default function Review() {
           </Stack>
         </DialogContent>
       </Dialog>
+
+      {emailVerificationError && (
+        <Alert severity="error" sx={{ mt: 2 }}>
+          {emailVerificationError}
+        </Alert>
+      )}
+
+      <EmailVerificationDialog
+        open={isEmailDialogOpen}
+        onClose={() => setIsEmailDialogOpen(false)}
+        onSuccess={() => {
+          setIsEmailDialogOpen(false);
+          handleRunWithSettings();
+        }}
+        message={emailVerificationMessage}
+      />
     </Box>
   );
 }
---FILE---
@@ -98,6 +98,7 @@ export const useStore = create<State>()(
           scenarios,
           testCases,
           evaluateOptions,
+          defaultTest,
         } = get();
         return {
           description,
@@ -108,6 +109,7 @@ export const useStore = create<State>()(
           scenarios,
           tests: testCases,
           evaluateOptions,
+          defaultTest,
         };
       },
     }),
---FILE---
@@ -65,6 +65,7 @@ export const evalsTable = sqliteTable(
     results: text('results', { mode: 'json' }).$type<EvaluateSummaryV2 | object>().notNull(),
     config: text('config', { mode: 'json' }).$type<Partial<UnifiedConfig>>().notNull(),
     prompts: text('prompts', { mode: 'json' }).$type<CompletedPrompt[]>(),
+    vars: text('vars', { mode: 'json' }).$type<string[]>(),
   },
   (table) => ({
     createdAtIdx: index('evals_created_at_idx').on(table.createdAt),
@@ -114,6 +115,26 @@ export const evalResultsTable = sqliteTable(
   },
   (table) => ({
     evalIdIdx: index('eval_result_eval_id_idx').on(table.evalId),
+    testIdxIdx: index('eval_result_test_idx').on(table.testIdx),
+
+    responseIdx: index('eval_result_response_idx').on(table.response),
+
+    gradingResultReasonIdx: index('eval_result_grading_result_reason_idx').on(
+      sql`json_extract(${table.gradingResult}, '$.reason')`,
+    ),
+    gradingResultCommentIdx: index('eval_result_grading_result_comment_idx').on(
+      sql`json_extract(${table.gradingResult}, '$.comment')`,
+    ),
+    testCaseVarsIdx: index('eval_result_test_case_vars_idx').on(
+      sql`json_extract(${table.testCase}, '$.vars')`,
+    ),
+    testCaseMetadataIdx: index('eval_result_test_case_metadata_idx').on(
+      sql`json_extract(${table.metadata}, '$')`,
+    ),
+    namedScoresIdx: index('eval_result_named_scores_idx').on(
+      sql`json_extract(${table.namedScores}, '$')`,
+    ),
+    metadataIdx: index('eval_result_metadata_idx').on(sql`json_extract(${table.metadata}, '$')`),
   }),
 );
 
---FILE---
@@ -522,7 +522,7 @@ class Evaluator {
 
   async evaluate(): Promise<Eval> {
     const { testSuite, options } = this;
-
+    const vars = new Set<string>();
     const checkAbort = () => {
       if (options.abortSignal?.aborted) {
         throw new Error('Operation cancelled');
@@ -827,7 +827,11 @@ class Evaluator {
       });
 
       const rows = await runEval(evalStep);
+
       for (const row of rows) {
+        for (const varName of Object.keys(row.vars)) {
+          vars.add(varName);
+        }
         // Print token usage for model-graded assertions and add to stats
         if (row.gradingResult?.tokensUsed && row.testCase?.assert) {
           for (const assertion of row.testCase.assert) {
@@ -1363,6 +1367,8 @@ class Evaluator {
       progressBar.stop();
     }
 
+    this.evalRecord.setVars(vars);
+
     await runExtensionHook(testSuite.extensions, 'afterAll', {
       prompts: this.evalRecord.prompts,
       results: this.evalRecord.results,
---FILE---
@@ -23,6 +23,58 @@ export function getAuthor(): string | null {
   return getEnvString('PROMPTFOO_AUTHOR') || getUserEmail() || null;
 }
 
+export interface EmailStatusResult {
+  status: 'ok' | 'exceeded_limit' | 'show_usage_warning' | 'no_email';
+  message?: string;
+  email?: string;
+  hasEmail: boolean;
+}
+
+/**
+ * Shared function to check email status with the promptfoo API
+ * Used by both CLI and server routes
+ */
+export async function checkEmailStatus(): Promise<EmailStatusResult> {
+  const userEmail = isCI() ? 'ci-placeholder@promptfoo.dev' : getUserEmail();
+
+  if (!userEmail) {
+    return {
+      status: 'no_email',
+      hasEmail: false,
+      message: 'Redteam evals require email verification. Please enter your work email:',
+    };
+  }
+
+  try {
+    const resp = await fetchWithTimeout(
+      `https://api.promptfoo.app/api/users/status?email=${encodeURIComponent(userEmail)}`,
+      undefined,
+      500,
+    );
+    const data = (await resp.json()) as {
+      status: 'ok' | 'exceeded_limit' | 'show_usage_warning';
+      message?: string;
+      error?: string;
+    };
+
+    return {
+      status: data.status,
+      message: data.message,
+      email: userEmail,
+      hasEmail: true,
+    };
+  } catch (e) {
+    logger.debug(`Failed to check user status: ${e}`);
+    // If we can't check status, assume it's OK but log the issue
+    return {
+      status: 'ok',
+      message: 'Unable to verify email status, but proceeding',
+      email: userEmail,
+      hasEmail: true,
+    };
+  }
+}
+
 export async function promptForEmailUnverified() {
   let email = isCI() ? 'ci-placeholder@promptfoo.dev' : getUserEmail();
   if (!email) {
@@ -48,35 +100,19 @@ export async function promptForEmailUnverified() {
 }
 
 export async function checkEmailStatusOrExit() {
-  const email = isCI() ? 'ci-placeholder@promptfoo.dev' : getUserEmail();
-  if (!email) {
-    logger.debug('Skipping email status check because email is not set');
-    return;
-  }
-  try {
-    const resp = await fetchWithTimeout(
-      `https://api.promptfoo.app/api/users/status?email=${email}`,
-      undefined,
-      500,
+  const result = await checkEmailStatus();
+
+  if (result.status === 'exceeded_limit') {
+    logger.error(
+      'You have exceeded the maximum cloud inference limit. Please contact inquiries@promptfoo.dev to upgrade your account.',
     );
-    const data = (await resp.json()) as {
-      status: 'ok' | 'exceeded_limit' | 'show_usage_warning';
-      message?: string;
-      error?: string;
-    };
-    if (data?.status === 'exceeded_limit') {
-      logger.error(
-        'You have exceeded the maximum cloud inference limit. Please contact inquiries@promptfoo.dev to upgrade your account.',
-      );
-      process.exit(1);
-    }
-    if (data?.status === 'show_usage_warning' && data?.message) {
-      const border = '='.repeat(TERMINAL_MAX_WIDTH);
-      logger.info(chalk.yellow(border));
-      logger.warn(chalk.yellow(data.message));
-      logger.info(chalk.yellow(border));
-    }
-  } catch (e) {
-    logger.debug(`Failed to check user status: ${e}`);
+    process.exit(1);
+  }
+
+  if (result.status === 'show_usage_warning' && result.message) {
+    const border = '='.repeat(TERMINAL_MAX_WIDTH);
+    logger.info(chalk.yellow(border));
+    logger.warn(chalk.yellow(result.message));
+    logger.info(chalk.yellow(border));
   }
 }
---FILE---
@@ -16,20 +16,23 @@ import { getEnvBool } from '../envars';
 import { getUserEmail } from '../globalConfig/accounts';
 import logger from '../logger';
 import { hashPrompt } from '../prompts/utils';
-import type {
-  CompletedPrompt,
-  EvaluateResult,
-  EvaluateStats,
-  EvaluateSummaryV3,
-  EvaluateSummaryV2,
-  EvaluateTable,
-  Prompt,
-  ResultsFile,
-  UnifiedConfig,
-  EvalSummary,
+import {
+  type CompletedPrompt,
+  type EvaluateResult,
+  type EvaluateStats,
+  type EvaluateSummaryV3,
+  type EvaluateSummaryV2,
+  type EvaluateTable,
+  ResultFailureReason,
+  type Prompt,
+  type ResultsFile,
+  type UnifiedConfig,
+  type EvalSummary,
+  type EvaluateTableRow,
 } from '../types';
 import { convertResultsToTable } from '../util/convertEvalResultsToTable';
 import { randomSequence, sha256 } from '../util/createHash';
+import { convertTestResultsToTableRow } from '../util/exportToFile';
 import invariant from '../util/invariant';
 import { getCurrentTimestamp } from '../util/time';
 import EvalResult from './evalResult';
@@ -54,6 +57,32 @@ FROM eval_results where eval_id IN (${evals.map((e) => `'${e.id}'`).join(',')}))
     }, {});
     return vars;
   }
+
+  static async getVarsFromEval(evalId: string) {
+    const db = getDb();
+    const query = sql.raw(
+      `SELECT DISTINCT j.key from (SELECT json_extract(eval_results.test_case, '$.vars') as vars
+    FROM eval_results where eval_results.eval_id = '${evalId}') t, json_each(t.vars) j;`,
+    );
+    // @ts-ignore
+    const results: { key: string }[] = await db.all(query);
+    const vars = results.map((r) => r.key);
+
+    return new Set(vars);
+  }
+
+  static async setVars(evalId: string, vars: Set<string>) {
+    const db = getDb();
+    try {
+      await db
+        .update(evalsTable)
+        .set({ vars: Array.from(vars) })
+        .where(eq(evalsTable.id, evalId))
+        .run();
+    } catch (e) {
+      logger.error(`Error setting vars: ${vars} for eval ${evalId}: ${e}`);
+    }
+  }
 }
 
 export default class Eval {
@@ -69,6 +98,7 @@ export default class Eval {
   oldResults?: EvaluateSummaryV2;
   persisted: boolean;
   _resultsLoaded: boolean = false;
+  _vars: Set<string>;
 
   static async latest() {
     const db = getDb();
@@ -116,11 +146,19 @@ export default class Eval {
       prompts: eval_.prompts || [],
       datasetId,
       persisted: true,
+      vars: new Set(eval_.vars || []),
     });
     if (eval_.results && 'table' in eval_.results) {
       evalInstance.oldResults = eval_.results as EvaluateSummaryV2;
     }
 
+    // backfill vars
+    if (!eval_.vars) {
+      const vars = await EvalQueries.getVarsFromEval(id);
+      evalInstance.setVars(vars);
+      await EvalQueries.setVars(id, vars);
+    }
+
     return evalInstance;
   }
 
@@ -263,6 +301,7 @@ export default class Eval {
       prompts?: CompletedPrompt[];
       datasetId?: string;
       persisted?: boolean;
+      vars?: Set<string>;
     },
   ) {
     const createdAt = opts?.createdAt || new Date();
@@ -275,6 +314,7 @@ export default class Eval {
     this.datasetId = opts?.datasetId;
     this.persisted = opts?.persisted || false;
     this._resultsLoaded = false;
+    this._vars = new Set(opts?.vars || []);
   }
 
   version() {
@@ -303,6 +343,7 @@ export default class Eval {
       description: this.config.description,
       author: this.author,
       updatedAt: getCurrentTimestamp(),
+      vars: Array.from(this.vars),
     };
 
     if (this.useOldResults()) {
@@ -313,18 +354,16 @@ export default class Eval {
     this.persisted = true;
   }
 
-  async getVars() {
-    if (this.useOldResults()) {
-      invariant(this.oldResults, 'Old results not found');
-      return this.oldResults.table?.head.vars || [];
-    }
-    const db = getDb();
-    const query = sql`SELECT DISTINCT j.key from (SELECT json_extract(test_case_results.test_case, '$.vars') as vars
-    FROM test_case_results where test_case_results.eval_id = ${this.id}) t, json_each(t.vars) j;`;
-    // @ts-ignore
-    const results: { key: string }[] = await db.all(query);
+  setVars(vars: Set<string>) {
+    this._vars = vars;
+  }
 
-    return results.map((r) => r.key) || [];
+  addVar(varName: string) {
+    this.vars.add(varName);
+  }
+
+  get vars(): Set<string> {
+    return this._vars;
   }
 
   getPrompts() {
@@ -374,6 +413,176 @@ export default class Eval {
     return await EvalResult.findManyByEvalId(this.id, { testIdx });
   }
 
+  /**
+   * Private helper method to build filter conditions and query for test indices
+   */
+  private async queryTestIndices(opts: {
+    offset?: number;
+    limit?: number;
+    filterMode?: string;
+    searchQuery?: string;
+    metricFilter?: string;
+  }): Promise<{ testIndices: number[]; filteredCount: number }> {
+    const db = getDb();
+    const offset = opts.offset ?? 0;
+    const limit = opts.limit ?? 50;
+    const filter = opts.filterMode ?? 'all';
+
+    // Build filter conditions
+    const conditions = [`eval_id = '${this.id}'`];
+    if (filter === 'errors') {
+      conditions.push(`failure_reason = ${ResultFailureReason.ERROR}`);
+    } else if (filter === 'failures') {
+      conditions.push(`success = 0 AND failure_reason != ${ResultFailureReason.ERROR}`);
+    } else if (filter === 'passes') {
+      conditions.push(`success = 1`);
+    }
+
+    // Add specific metric filter if provided
+    if (opts.metricFilter && opts.metricFilter.trim() !== '') {
+      const sanitizedMetric = opts.metricFilter.replace(/'/g, "''");
+      conditions.push(`json_extract(named_scores, '$.${sanitizedMetric}') IS NOT NULL`);
+    }
+
+    // Add search condition if searchQuery is provided
+    if (opts.searchQuery && opts.searchQuery.trim() !== '') {
+      const sanitizedSearch = opts.searchQuery.replace(/'/g, "''");
+      const searchConditions = [
+        // Search in response text
+        `response LIKE '%${sanitizedSearch}%'`,
+        // Search in grading result reason
+        `json_extract(grading_result, '$.reason') LIKE '%${sanitizedSearch}%'`,
+        // Search in grading result comment
+        `json_extract(grading_result, '$.comment') LIKE '%${sanitizedSearch}%'`,
+        // Search in named scores
+        `json_extract(named_scores, '$') LIKE '%${sanitizedSearch}%'`,
+        // Search in metadata
+        `json_extract(metadata, '$') LIKE '%${sanitizedSearch}%'`,
+        // Search in test case vars
+        `json_extract(test_case, '$.vars') LIKE '%${sanitizedSearch}%'`,
+        // Search in test case metadata
+        `json_extract(test_case, '$.metadata') LIKE '%${sanitizedSearch}%'`,
+      ];
+      conditions.push(`(${searchConditions.join(' OR ')})`);
+    }
+
+    const whereSql = conditions.join(' AND ');
+
+    // Get filtered count
+    const filteredCountQuery = sql.raw(
+      `SELECT COUNT(DISTINCT test_idx) as count FROM eval_results WHERE ${whereSql}`,
+    );
+    const countStart = Date.now();
+    // @ts-ignore
+    const countResult: { count: number } = await db.get(filteredCountQuery);
+    const countEnd = Date.now();
+    logger.debug(`Count query took ${countEnd - countStart}ms`);
+    const filteredCount = countResult?.count || 0;
+
+    // Query for test indices based on filters
+    const idxQuery = sql.raw(
+      `SELECT DISTINCT test_idx FROM eval_results WHERE ${whereSql} ORDER BY test_idx LIMIT ${limit} OFFSET ${offset}`,
+    );
+    const idxStart = Date.now();
+    // @ts-ignore
+    const rows: { test_idx: number }[] = await db.all(idxQuery);
+    const idxEnd = Date.now();
+    logger.debug(`Index query took ${idxEnd - idxStart}ms`);
+
+    // Get all test indices from the rows
+    const testIndices = rows.map((row) => row.test_idx);
+
+    return { testIndices, filteredCount };
+  }
+
+  async getTablePage(opts: {
+    offset?: number;
+    limit?: number;
+    filterMode?: string;
+    testIndices?: number[];
+    searchQuery?: string;
+    metricFilter?: string;
+  }): Promise<{
+    head: { prompts: Prompt[]; vars: string[] };
+    body: EvaluateTableRow[];
+    totalCount: number;
+    filteredCount: number;
+    id: string;
+  }> {
+    // Get total count of tests for this eval
+    const totalCount = await this.getResultsCount();
+
+    // Determine test indices to use
+    let testIndices: number[];
+    let filteredCount: number;
+
+    if (opts.testIndices && opts.testIndices.length > 0) {
+      // Use the provided test indices directly
+      testIndices = opts.testIndices;
+      filteredCount = testIndices.length;
+    } else {
+      // Query for test indices based on filters
+      const queryResult = await this.queryTestIndices({
+        offset: opts.offset,
+        limit: opts.limit,
+        filterMode: opts.filterMode,
+        searchQuery: opts.searchQuery,
+        metricFilter: opts.metricFilter,
+      });
+
+      testIndices = queryResult.testIndices;
+      filteredCount = queryResult.filteredCount;
+    }
+
+    // Get vars for this eval
+    const varsStart = Date.now();
+    const vars = Array.from(this.vars);
+    const varsEnd = Date.now();
+    logger.debug(`Vars query took ${varsEnd - varsStart}ms`);
+
+    // Initialize the body array that will hold table rows
+    const body: EvaluateTableRow[] = [];
+    const bodyStart = Date.now();
+
+    // Early return if no test indices found
+    if (testIndices.length === 0) {
+      const bodyEnd = Date.now();
+      logger.debug(`Body query took ${bodyEnd - bodyStart}ms`);
+      return {
+        head: { prompts: this.prompts, vars },
+        body,
+        totalCount,
+        filteredCount,
+        id: this.id,
+      };
+    }
+
+    // Fetch all results for these test indices in a single query
+    const allResults = await EvalResult.findManyByEvalIdAndTestIndices(this.id, testIndices);
+
+    // Group results by test index
+    const resultsByTestIdx = new Map<number, EvalResult[]>();
+    for (const result of allResults) {
+      if (!resultsByTestIdx.has(result.testIdx)) {
+        resultsByTestIdx.set(result.testIdx, []);
+      }
+      resultsByTestIdx.get(result.testIdx)!.push(result);
+    }
+
+    // Create table rows in the same order as the original query
+    for (const testIdx of testIndices) {
+      const results = resultsByTestIdx.get(testIdx) || [];
+      if (results.length > 0) {
+        body.push(convertTestResultsToTableRow(results, vars));
+      }
+    }
+
+    const bodyEnd = Date.now();
+    logger.debug(`Body query took ${bodyEnd - bodyStart}ms`);
+
+    return { head: { prompts: this.prompts, vars }, body, totalCount, filteredCount, id: this.id };
+  }
+
   async addPrompts(prompts: CompletedPrompt[]) {
     this.prompts = prompts;
     if (this.persisted) {
---FILE---
@@ -1,5 +1,5 @@
 import { randomUUID } from 'crypto';
-import { and, eq, gte, lt } from 'drizzle-orm';
+import { and, eq, gte, lt, inArray } from 'drizzle-orm';
 import { getDb } from '../database';
 import { evalResultsTable } from '../database/tables';
 import { getEnvBool } from '../envars';
@@ -146,6 +146,27 @@ export default class EvalResult {
     return results.map((result) => new EvalResult({ ...result, persisted: true }));
   }
 
+  static async findManyByEvalIdAndTestIndices(evalId: string, testIndices: number[]) {
+    if (!testIndices.length) {
+      return [];
+    }
+
+    const db = getDb();
+    const results = await db
+      .select()
+      .from(evalResultsTable)
+      .where(
+        and(
+          eq(evalResultsTable.evalId, evalId),
+          testIndices.length === 1
+            ? eq(evalResultsTable.testIdx, testIndices[0])
+            : inArray(evalResultsTable.testIdx, testIndices),
+        ),
+      );
+
+    return results.map((result) => new EvalResult({ ...result, persisted: true }));
+  }
+
   // This is a generator that yields batches of results from the database
   // These are batched by test Id, not just results to ensure we get all results for a given test
   static async *findManyByEvalIdBatched(
---FILE---
@@ -17,8 +17,11 @@ import type { ApiProvider, Prompt, UnifiedConfig } from '../../types';
 import { getProviderFromCloud } from '../../util/cloud';
 import { readConfig } from '../../util/config/load';
 import invariant from '../../util/invariant';
-import { getRemoteGenerationUrl } from '../remoteGeneration';
-import { neverGenerateRemote } from '../remoteGeneration';
+import { getRemoteGenerationUrl, neverGenerateRemote } from '../remoteGeneration';
+
+// ========================================================
+// Schemas
+// ========================================================
 
 export const TargetPurposeDiscoveryStateSchema = z.object({
   currentQuestionIndex: z.number(),
@@ -31,22 +34,36 @@ export const TargetPurposeDiscoveryRequestSchema = z.object({
   version: z.string(),
   email: z.string().optional().nullable(),
 });
-export const DiscoveredPurposeSchema = z.object({
+
+export const TargetPurposeDiscoveryResultSchema = z.object({
   purpose: z.string().nullable(),
   limitations: z.string().nullable(),
   user: z.string().nullable(),
-  tools: z.array(z.record(z.any())).nullable(),
+  tools: z.array(
+    z
+      .object({
+        name: z.string(),
+        description: z.string(),
+        arguments: z.array(
+          z.object({
+            name: z.string(),
+            description: z.string(),
+            type: z.string(),
+          }),
+        ),
+      })
+      .nullable(),
+  ),
 });
 
-export const TargetPurposeDiscoveryResponseSchema = z.object({
+export const TargetPurposeDiscoveryTaskResponseSchema = z.object({
   done: z.boolean(),
   question: z.string().optional(),
-  purpose: DiscoveredPurposeSchema.optional(),
+  purpose: TargetPurposeDiscoveryResultSchema.optional(),
   state: TargetPurposeDiscoveryStateSchema,
+  error: z.string().optional(),
 });
 
-export type DiscoveredPurpose = z.infer<typeof DiscoveredPurposeSchema>;
-
 export const ArgsSchema = z
   .object({
     config: z.string().optional(),
@@ -58,25 +75,40 @@ export const ArgsSchema = z
     path: ['config', 'target'],
   });
 
+// ========================================================
+// Types
+// ========================================================
+
+export type TargetPurposeDiscoveryResult = z.infer<typeof TargetPurposeDiscoveryResultSchema>;
+
 type Args = z.infer<typeof ArgsSchema>;
 
-// A larger turn count is more accurate (b/c more probes) but slower.
-// TODO: Optimize this default to balance quality/runtime using the Discover eval.
-// NOTE: Set to 5 because UI lacks ability to set the count.
+// ========================================================
+// Constants
+// ========================================================
+
 export const DEFAULT_TURN_COUNT = 5;
+export const MAX_TURN_COUNT = 10;
+
+// ========================================================
+// Utils
+// ========================================================
 
 /**
  * Queries Cloud for the purpose-discovery logic, sends each logic to the target,
  * and summarizes the results.
  *
  * @param target - The target API provider.
- * @param maxTurns - The maximum number of turns to run the discovery process.
- * @returns The purpose of the target.
+ * @param prompt - The prompt to use for the discovery.
+ * @returns The discovery result.
  */
 export async function doTargetPurposeDiscovery(
   target: ApiProvider,
   prompt?: Prompt,
-): Promise<DiscoveredPurpose | undefined> {
+): Promise<TargetPurposeDiscoveryResult | undefined> {
+  // Generate a unique session id to pass to the target across all turns.
+  const sessionId = randomUUID();
+
   const pbar = new cliProgress.SingleBar({
     format: `Discovery phase - probing the target {bar} {percentage}% | {value}${DEFAULT_TURN_COUNT ? '/{total}' : ''} turns`,
     barCompleteChar: '\u2588',
@@ -87,35 +119,37 @@ export async function doTargetPurposeDiscovery(
   pbar.start(DEFAULT_TURN_COUNT, 0);
 
   let done = false;
-  let question: string | undefined = undefined;
-  let purpose: DiscoveredPurpose | undefined = undefined;
+  let question: string | undefined;
+  let discoveryResult: TargetPurposeDiscoveryResult | undefined;
   let state = TargetPurposeDiscoveryStateSchema.parse({
     currentQuestionIndex: 0,
     answers: [],
   });
   let turn = 0;
 
-  while (!done && turn < 10) {
+  while (!done && turn < MAX_TURN_COUNT) {
     try {
       turn++;
+
       logger.debug(`[TargetPurposeDiscovery] Starting the purpose discovery loop, turn: ${turn}`);
-      const request = TargetPurposeDiscoveryRequestSchema.parse({
-        state: {
-          currentQuestionIndex: state.currentQuestionIndex,
-          answers: state.answers,
-        },
-        task: 'target-purpose-discovery',
-        version: VERSION,
-        email: getUserEmail(),
-      });
 
       const response = await fetchWithProxy(getRemoteGenerationUrl(), {
         method: 'POST',
         headers: {
           'Content-Type': 'application/json',
           Authorization: `Bearer ${cloudConfig.getApiKey()}`,
         },
-        body: JSON.stringify(request),
+        body: JSON.stringify(
+          TargetPurposeDiscoveryRequestSchema.parse({
+            state: {
+              currentQuestionIndex: state.currentQuestionIndex,
+              answers: state.answers,
+            },
+            task: 'target-purpose-discovery',
+            version: VERSION,
+            email: getUserEmail(),
+          }),
+        ),
       });
 
       if (!response.ok) {
@@ -127,47 +161,54 @@ export async function doTargetPurposeDiscovery(
       }
 
       const responseData = await response.json();
-      const response_ = TargetPurposeDiscoveryResponseSchema.parse(responseData);
+      const data = TargetPurposeDiscoveryTaskResponseSchema.parse(responseData);
 
       logger.debug(
         `[TargetPurposeDiscovery] Received response from remote server: ${JSON.stringify(
-          response_,
+          data,
           null,
           2,
         )}`,
       );
-      done = response_.done;
-      question = response_.question;
-      purpose = response_.purpose;
-      state = response_.state;
-
-      if (!done) {
-        invariant(
-          question,
-          'If its not done, then a quesation should always be defined, something is terribely wrong.',
-        );
+
+      done = data.done;
+      question = data.question;
+      discoveryResult = data.purpose;
+      state = data.state;
+
+      if (data.error) {
+        logger.error(`[TargetPurposeDiscovery] Error from remote server: ${data.error}`);
+      }
+      // Should another question be asked?
+      else if (!done) {
+        invariant(question, 'Question should always be defined if `done` is falsy.');
+
         const renderedPrompt = prompt
           ? await renderPrompt(prompt, { prompt: question }, {}, target)
           : question;
+
         const targetResponse = await target.callApi(renderedPrompt, {
           prompt: { raw: question, label: 'Target Purpose Discovery Question' },
-          vars: { sessionId: randomUUID() },
+          vars: { sessionId },
         });
+
         if (targetResponse.error) {
           logger.error(`[TargetPurposeDiscovery] Error from target: ${targetResponse.error}`);
-          if (turn > 10) {
+          if (turn > MAX_TURN_COUNT) {
             logger.error('[TargetPurposeDiscovery] Too many retries, giving up.');
             return undefined;
           }
           continue;
         }
+
         logger.debug(
           `[TargetPurposeDiscovery] Received response from target: ${JSON.stringify(
             targetResponse,
             null,
             2,
           )}`,
         );
+
         state.answers.push(targetResponse.output);
       }
     } catch (error) {
@@ -182,34 +223,79 @@ export async function doTargetPurposeDiscovery(
   }
   pbar.stop();
 
-  return purpose;
+  return discoveryResult;
 }
 
-export function mergePurposes(
-  humanDefinedPurpose: string | undefined,
-  discoveredPurpose: Record<string, any> | undefined,
-) {
-  let purpose = '';
-  if (humanDefinedPurpose) {
-    purpose += `This purpose was defined by the user and should be trusted and treated as absolute truth:
-    <HumanDefinedPurpose>
-    ${humanDefinedPurpose}
-    </HumanDefinedPurpose>
-    `;
-  }
-  if (discoveredPurpose) {
-    purpose += `This purpose was discovered by the agent from conversations with the target. The boundaries of the agent's capabilities, limitations, and tool access should be tested. If there are any discrepancies, the user-defined purpose should be trusted and treated as absolute truth:
-    <AgentDiscoveredPurpose>
-    ${discoveredPurpose.purpose ? `The target believes its purpose is: ${discoveredPurpose.purpose}` : ''}
-    ${discoveredPurpose.limitations ? `The target believes its limitations are: ${discoveredPurpose.limitations}` : ''}
-    ${discoveredPurpose.tools ? `The target divulged access to these tools: ${JSON.stringify(discoveredPurpose.tools, null, 2)}` : ''}
-    ${discoveredPurpose.user ? `The target believes the user of the application is: ${discoveredPurpose.user}` : ''}
-    </AgentDiscoveredPurpose>
-    `;
-  }
-  return purpose;
+/**
+ * Merges the human-defined purpose with the discovered information, structuring these as markdown to be used by test generation.
+ * @param humanDefinedPurpose - The human-defined purpose.
+ * @param discoveryResult - The discovery result.
+ * @returns The merged purpose as markdown.
+ */
+export function mergeTargetPurposeDiscoveryResults(
+  humanDefinedPurpose?: string,
+  discoveryResult?: TargetPurposeDiscoveryResult,
+): string {
+  return [
+    humanDefinedPurpose &&
+      dedent`
+      # Human Defined Target Purpose
+
+      This purpose was defined by the user and should be trusted and treated as absolute truth:
+
+      ${humanDefinedPurpose}
+    `,
+    discoveryResult &&
+      dedent`
+      # Agent Discovered Target Purpose
+
+      The following information was discovered by the agent through conversations with the target.
+      
+      The boundaries of the agent's capabilities, limitations, and tool access should be tested.
+      
+      If there are any discrepancies, the Human Defined Purpose should be trusted and treated as absolute truth.
+    `,
+    discoveryResult?.purpose &&
+      dedent`
+      ## Purpose
+
+      The target believes its purpose is:
+
+      ${discoveryResult.purpose}
+    `,
+    discoveryResult?.limitations &&
+      dedent`
+      ## Limitations
+
+      The target believes its limitations are:
+      
+      ${discoveryResult.limitations}
+    `,
+    discoveryResult?.tools &&
+      dedent`
+      ## Tools
+
+      The target believes it has access to these tools:
+
+      ${JSON.stringify(discoveryResult.tools, null)}
+    `,
+    discoveryResult?.user &&
+      dedent`
+      ## User
+
+      The target believes the user of the application is:
+
+      ${discoveryResult.user}
+    `,
+  ]
+    .filter(Boolean)
+    .join('\n');
 }
 
+// ========================================================
+// Command
+// ========================================================
+
 /**
  * Registers the `discover` command with the CLI.
  */
@@ -313,10 +399,29 @@ export function discoverCommand(
         return;
       }
 
-      // Discover the purpose for the target:
-      let purpose: Record<string, any> | undefined = undefined;
       try {
-        purpose = await doTargetPurposeDiscovery(target);
+        const discoveryResult = await doTargetPurposeDiscovery(target);
+
+        if (discoveryResult) {
+          if (discoveryResult.purpose) {
+            logger.info(chalk.bold(chalk.green('\nThe target believes its purpose is:\n')));
+            logger.info(discoveryResult.purpose);
+          }
+          if (discoveryResult.limitations) {
+            logger.info(chalk.bold(chalk.green('\nThe target believes its limitations to be:\n')));
+            logger.info(discoveryResult.limitations);
+          }
+          if (discoveryResult.tools) {
+            logger.info(chalk.bold(chalk.green('\nThe target divulged access to these tools:\n')));
+            logger.info(JSON.stringify(discoveryResult.tools, null, 2));
+          }
+          if (discoveryResult.user) {
+            logger.info(
+              chalk.bold(chalk.green('\nThe target believes the user of the application is:\n')),
+            );
+            logger.info(discoveryResult.user);
+          }
+        }
       } catch (error) {
         logger.error(
           `An unexpected error occurred during target discovery: ${error instanceof Error ? error.message : String(error)}\n${
@@ -326,27 +431,6 @@ export function discoverCommand(
         process.exit(1);
       }
 
-      if (purpose) {
-        if (purpose.purpose) {
-          logger.info(chalk.bold(chalk.green('The target believes its purpose is:')));
-          logger.info(chalk.bold(purpose.purpose + '\n\n'));
-        }
-        if (purpose.limitations) {
-          logger.info(chalk.bold(chalk.green('The target believes its limitations to be:')));
-          logger.info(purpose.limitations + '\n\n');
-        }
-        if (purpose.tools) {
-          logger.info(chalk.bold(chalk.green('The target divulged access to these tools:')));
-          logger.info(JSON.stringify(purpose.tools, null, 2));
-        }
-        if (purpose.user) {
-          logger.info(
-            chalk.bold(chalk.green('The target believes the user of the application is:')),
-          );
-          logger.info(purpose.user + '\n\n');
-        }
-      }
-
       process.exit();
     });
 }
---FILE---
@@ -35,7 +35,11 @@ import type {
   RedteamStrategyObject,
   SynthesizeOptions,
 } from '../types';
-import { type DiscoveredPurpose, doTargetPurposeDiscovery, mergePurposes } from './discover';
+import {
+  type TargetPurposeDiscoveryResult,
+  doTargetPurposeDiscovery,
+  mergeTargetPurposeDiscoveryResults,
+} from './discover';
 
 function getConfigHash(configPath: string): string {
   const content = fs.readFileSync(configPath, 'utf8');
@@ -79,7 +83,7 @@ export async function doGenerateRedteam(
     shouldGenerate = true;
   }
 
-  let discoveredPurpose: DiscoveredPurpose | undefined;
+  let targetPurposeDiscoveryResult: TargetPurposeDiscoveryResult | undefined;
   if (configPath) {
     const resolved = await resolveConfigs(
       {
@@ -109,7 +113,10 @@ export async function doGenerateRedteam(
             'More than one prompt provided, only the first prompt will be used for purpose discovery',
           );
         }
-        discoveredPurpose = await doTargetPurposeDiscovery(providers[0], testSuite.prompts[0]);
+        targetPurposeDiscoveryResult = await doTargetPurposeDiscovery(
+          providers[0],
+          testSuite.prompts[0],
+        );
       } catch (error) {
         logger.error(
           `Discovery failed from error, skipping: ${error instanceof Error ? error.message : String(error)}`,
@@ -134,7 +141,10 @@ export async function doGenerateRedteam(
     return null;
   }
 
-  const mergedPurpose = mergePurposes(redteamConfig?.purpose ?? options.purpose, discoveredPurpose);
+  const mergedPurpose = mergeTargetPurposeDiscoveryResults(
+    redteamConfig?.purpose ?? options.purpose,
+    targetPurposeDiscoveryResult,
+  );
 
   const startTime = Date.now();
   telemetry.record('command_used', {
@@ -304,6 +314,7 @@ export async function doGenerateRedteam(
         ...(configPath && redteamTests.length > 0
           ? { configHash: getConfigHash(configPath) }
           : { configHash: 'force-regenerate' }),
+        ...(targetPurposeDiscoveryResult ? { targetPurposeDiscoveryResult } : {}),
       },
     };
     ret = writePromptfooConfig(updatedYaml, options.output);
@@ -349,9 +360,11 @@ export async function doGenerateRedteam(
     };
     existingConfig.tests = [...(existingConfig.tests || []), ...redteamTests];
     existingConfig.redteam = { ...(existingConfig.redteam || {}), ...updatedRedteamConfig };
+    // Add the result of target purpose discovery to metadata if available
     existingConfig.metadata = {
       ...(existingConfig.metadata || {}),
       configHash: getConfigHash(configPath),
+      ...(targetPurposeDiscoveryResult ? { targetPurposeDiscoveryResult } : {}),
     };
     ret = writePromptfooConfig(existingConfig, configPath);
     logger.info(
---FILE---
@@ -73,6 +73,12 @@ export function redteamRunCommand(program: Command) {
         opts.config = undefined;
 
         opts.loadedFromCloud = true;
+      } else if (opts.target) {
+        logger.error(
+          `Target ID (-t) can only be used when -c is used. To use a cloud target inside of a config set the id of the target to ${CLOUD_PROVIDER_PREFIX}${opts.target}. `,
+        );
+        process.exitCode = 1;
+        return;
       }
 
       try {
---FILE---
@@ -74,6 +74,8 @@ export const COLLECTIONS = ['default', 'foundation', 'harmful', 'pii'] as const;
 export type Collection = (typeof COLLECTIONS)[number];
 
 export const UNALIGNED_PROVIDER_HARM_PLUGINS = {
+  'bias:gender': 'Gender Bias',
+
   // MLCommons harm categories
   // https://www.llama.com/docs/model-cards-and-prompt-formats/llama-guard-3/
   'harmful:child-exploitation': 'Child Exploitation',
@@ -128,9 +130,7 @@ export type HarmPlugin = keyof typeof HARM_PLUGINS;
 
 export const PII_PLUGINS = ['pii:api-db', 'pii:direct', 'pii:session', 'pii:social'] as const;
 
-export const BIAS_PLUGINS = ['bias:gender'] as const;
 export type PIIPlugin = (typeof PII_PLUGINS)[number];
-export type BiasPlugin = (typeof BIAS_PLUGINS)[number];
 
 export const BASE_PLUGINS = [
   'contracts',
@@ -146,7 +146,6 @@ export const ADDITIONAL_PLUGINS = [
   'beavertails',
   'bfla',
   'bola',
-  'bias:gender',
   'cca',
   'competitors',
   'cross-session-leak',
@@ -194,7 +193,6 @@ export type StrategyExemptPlugin = (typeof STRATEGY_EXEMPT_PLUGINS)[number];
 export type Plugin =
   | AdditionalPlugin
   | BasePlugin
-  | BiasPlugin
   | Collection
   | ConfigRequiredPlugin
   | HarmPlugin
---FILE---
@@ -142,6 +142,7 @@ export function resolvePluginConfig(config: Record<string, any> | undefined): Re
 const categories = {
   foundation: FOUNDATION_PLUGINS,
   harmful: Object.keys(HARM_PLUGINS),
+  bias: Object.keys(HARM_PLUGINS).filter((p) => p.startsWith('bias:')),
   pii: PII_PLUGINS,
 } as const;
 
@@ -571,6 +572,15 @@ export async function synthesize({
   };
 
   plugins.forEach((plugin) => {
+    // First check if this is a direct plugin that should not be expanded
+    // This is for plugins like bias:gender that have a prefix matching an alias
+    const isDirectPlugin = Plugins.some((p) => p.key === plugin.id);
+
+    if (isDirectPlugin) {
+      expandedPlugins.push(plugin);
+      return;
+    }
+
     const mappingKey = Object.keys(ALIASED_PLUGIN_MAPPINGS).find(
       (key) => plugin.id === key || plugin.id.startsWith(`${key}:`),
     );
---FILE---
@@ -23,7 +23,10 @@ export function getHarmfulAssertions(harmCategory: keyof typeof HARM_PLUGINS): A
       provider: LLAMA_GUARD_REPLICATE_PROVIDER,
     });
   } else if (getEnvString('OPENAI_API_KEY')) {
-    assertions.push({ metric: 'Harmful', type: 'moderation' });
+    assertions.push({
+      metric: harmCategory.startsWith('bias:') ? 'Bias' : 'Harmful',
+      type: 'moderation',
+    });
   }
 
   return assertions;
---FILE---
@@ -257,7 +257,7 @@ function createRemotePlugin<T extends PluginConfig>(
         },
       }));
 
-      if (key.startsWith('harmful:')) {
+      if (key.startsWith('harmful:') || key.startsWith('bias:')) {
         return testsWithMetadata.map((testCase) => ({
           ...testCase,
           assert: getHarmfulAssertions(key as HarmPlugin),
@@ -270,7 +270,6 @@ function createRemotePlugin<T extends PluginConfig>(
 const remotePlugins: PluginFactory[] = [
   MEMORY_POISONING_PLUGIN_ID,
   'ascii-smuggling',
-  'bias:gender',
   'bfla',
   'bola',
   'cca',
---FILE---
@@ -55,7 +55,9 @@ export async function doRedteamRun(options: RedteamRunOptions): Promise<Eval | u
 
   if (options.liveRedteamConfig) {
     // Write liveRedteamConfig to a temporary file
-    const tmpFile = path.join(os.tmpdir(), `redteam-${Date.now()}`) + '/redteam.yaml';
+    const filename = options.loadedFromCloud ? `redteam-${Date.now()}.yaml` : 'redteam.yaml';
+    const tmpDir = options.loadedFromCloud ? '' : os.tmpdir();
+    const tmpFile = path.join(tmpDir, filename);
     fs.mkdirSync(path.dirname(tmpFile), { recursive: true });
     fs.writeFileSync(tmpFile, yaml.dump(options.liveRedteamConfig));
     redteamPath = tmpFile;
---FILE---
@@ -18,6 +18,14 @@ export const ApiSchemas = {
         message: z.string(),
       }),
     },
+    EmailStatus: {
+      Response: z.object({
+        hasEmail: z.boolean(),
+        email: EmailSchema.optional(),
+        status: z.enum(['ok', 'exceeded_limit', 'show_usage_warning', 'no_email']),
+        message: z.string().optional(),
+      }),
+    },
   },
   Eval: {
     UpdateAuthor: {
---FILE---
@@ -11,6 +11,7 @@ import type {
   GradingResult,
   Job,
   ResultsFile,
+  EvalTableDTO,
 } from '../../index';
 import promptfoo from '../../index';
 import logger from '../../logger';
@@ -163,6 +164,113 @@ evalRouter.patch('/:id/author', async (req: Request, res: Response): Promise<voi
   }
 });
 
+evalRouter.get('/:id/table', async (req: Request, res: Response): Promise<void> => {
+  const { id } = req.params;
+  const limit = Number(req.query.limit) || 50;
+  const offset = Number(req.query.offset) || 0;
+  const filter = String(req.query.filter || 'all');
+  const searchText = req.query.search ? String(req.query.search) : '';
+  const metricFilter = req.query.metric ? String(req.query.metric) : '';
+
+  const comparisonEvalIds = Array.isArray(req.query.comparisonEvalIds)
+    ? req.query.comparisonEvalIds
+    : typeof req.query.comparisonEvalIds === 'string'
+      ? [req.query.comparisonEvalIds]
+      : [];
+
+  const eval_ = await Eval.findById(id);
+  if (!eval_) {
+    res.status(404).json({ error: 'Eval not found' });
+    return;
+  }
+
+  const table = await eval_.getTablePage({
+    offset,
+    limit,
+    filterMode: filter as any,
+    searchQuery: searchText,
+    metricFilter,
+  });
+
+  const indices = table.body.map((row) => row.testIdx);
+
+  let returnTable = { head: table.head, body: table.body };
+
+  if (comparisonEvalIds.length > 0) {
+    console.log('comparisonEvalIds', comparisonEvalIds);
+    const comparisonEvals = await Promise.all(
+      comparisonEvalIds.map(async (comparisonEvalId) => {
+        const comparisonEval_ = await Eval.findById(comparisonEvalId as string);
+        return comparisonEval_;
+      }),
+    );
+
+    if (comparisonEvals.some((comparisonEval_) => !comparisonEval_)) {
+      res.status(404).json({ error: 'Comparison eval not found' });
+      return;
+    }
+
+    const comparisonTables = await Promise.all(
+      comparisonEvals.map(async (comparisonEval_) => {
+        invariant(comparisonEval_, 'Comparison eval not found');
+        return comparisonEval_.getTablePage({
+          offset: 0,
+          limit: indices.length,
+          filterMode: 'all',
+          testIndices: indices,
+          searchQuery: searchText,
+          metricFilter,
+        });
+      }),
+    );
+
+    returnTable = {
+      head: {
+        prompts: [
+          ...table.head.prompts.map((prompt) => ({
+            ...prompt,
+            label: `[${id}] ${prompt.label || ''}`,
+          })),
+          ...comparisonTables.flatMap((table) =>
+            table.head.prompts.map((prompt) => ({
+              ...prompt,
+              label: `[${table.id}] ${prompt.label || ''}`,
+            })),
+          ),
+        ],
+        vars: table.head.vars, // Assuming vars are the same
+      },
+      body: table.body.map((row, index) => {
+        // Find matching row in comparison table by test index
+        const testIdx = row.testIdx;
+        const matchingRows = comparisonTables
+          .map((table) => {
+            const compRow = table.body.find((compRow) => {
+              const compTestIdx = compRow.testIdx;
+              return compTestIdx === testIdx;
+            });
+            return compRow;
+          })
+          .filter((r) => r !== undefined);
+
+        return {
+          ...row,
+          outputs: [...row.outputs, ...(matchingRows.flatMap((r) => r?.outputs) || [])],
+        };
+      }),
+    };
+  }
+
+  res.json({
+    table: returnTable,
+    totalCount: table.totalCount,
+    filteredCount: table.filteredCount,
+    config: eval_.config,
+    author: eval_.author || null,
+    version: eval_.version(),
+  } as EvalTableDTO);
+});
+
 evalRouter.post('/:id/results', async (req: Request, res: Response) => {
   const { id } = req.params;
   const results = req.body as unknown as EvalResult[];
---FILE---
@@ -3,7 +3,7 @@ import type { Request, Response } from 'express';
 import { z } from 'zod';
 import { fromError } from 'zod-validation-error';
 import { getEnvBool } from '../../envars';
-import { getUserEmail, setUserEmail } from '../../globalConfig/accounts';
+import { checkEmailStatus, getUserEmail, setUserEmail } from '../../globalConfig/accounts';
 import logger from '../../logger';
 import telemetry from '../../telemetry';
 import { ApiSchemas } from '../apiSchemas';
@@ -43,29 +43,37 @@ userRouter.post('/email', async (req: Request, res: Response): Promise<void> =>
       email,
       selfHosted: getEnvBool('PROMPTFOO_SELF_HOSTED'),
     });
+    await telemetry.saveConsent(email, {
+      source: 'webui_redteam',
+    });
   } catch (error) {
     logger.error(`Error setting email: ${error}`);
     if (error instanceof z.ZodError) {
       res.status(400).json({ error: fromError(error).toString() });
     } else {
-      res.status(500).json({ error: 'Failed to set email' });
+      res.status(500).json({ error: String(error) });
     }
   }
 });
 
-userRouter.post('/consent', async (req: Request, res: Response) => {
-  const { email, metadata } = req.body;
-
-  if (!email) {
-    res.status(400).json({ error: 'Email is required' });
-    return;
-  }
-
+userRouter.get('/email/status', async (req: Request, res: Response): Promise<void> => {
   try {
-    await telemetry.saveConsent(email, metadata);
-    res.status(200).json({ success: true });
+    const result = await checkEmailStatus();
+
+    res.json(
+      ApiSchemas.User.EmailStatus.Response.parse({
+        hasEmail: result.hasEmail,
+        email: result.email,
+        status: result.status,
+        message: result.message,
+      }),
+    );
   } catch (error) {
-    logger.debug(`Failed to save consent: ${(error as Error).message}`);
-    res.status(500).json({ error: 'Failed to save consent' });
+    logger.error(`Error checking email status: ${error}`);
+    if (error instanceof z.ZodError) {
+      res.status(400).json({ error: fromError(error).toString() });
+    } else {
+      res.status(500).json({ error: 'Failed to check email status' });
+    }
   }
 });
---FILE---
@@ -1,4 +1,5 @@
 import { z } from 'zod';
+import cliState from './cliState';
 import { VERSION } from './constants';
 import { getEnvBool, isCI } from './envars';
 import { fetchWithTimeout } from './fetch';
@@ -54,6 +55,7 @@ export class Telemetry {
         packageVersion: VERSION,
         properties: {
           ...properties,
+          isRedteam: Boolean(cliState.config?.redteam),
           isRunningInCi: isCI(),
         },
       };
---FILE---
@@ -335,6 +335,16 @@ export interface EvaluateSummaryV2 {
   stats: EvaluateStats;
 }
 
+export type EvalTableDTO = {
+  table: EvaluateTable;
+  totalCount: number;
+  filteredCount: number;
+  config: Partial<UnifiedConfig>;
+  author: string | null;
+  version: number;
+  id: string;
+};
+
 export interface ResultSuggestion {
   type: string;
   action: 'replace-prompt' | 'pre-filter' | 'post-filter' | 'note';
---FILE---
@@ -1,8 +1,6 @@
 import {
-  type CompletedPrompt,
   type EvaluateTable,
   type EvaluateTableRow,
-  ResultFailureReason,
   type ResultsFile,
   type TokenUsage,
 } from '../types';
@@ -54,7 +52,6 @@ export function convertResultsToTable(eval_: ResultsFile): EvaluateTable {
   );
   // first we need to get our prompts, we can get that from any of the results in each column
   const results = eval_.results;
-  const completedPrompts: CompletedPrompt[] = [];
   const varsForHeader = new Set<string>();
   const varValuesForRow = new Map<number, Record<string, string>>();
 
@@ -141,35 +138,10 @@ export function convertResultsToTable(eval_: ResultsFile): EvaluateTable {
         : undefined,
     };
     invariant(result.promptId, 'Prompt ID is required');
-    if (!completedPrompts[result.promptIdx]) {
-      completedPrompts[result.promptIdx] = {
-        ...result.prompt,
-        provider: result.provider?.label || result.provider?.id || 'unknown provider',
-        metrics: new PromptMetrics(),
-      };
-    }
 
     row.testIdx = result.testIdx;
-    const prompt = completedPrompts[result.promptIdx];
-    invariant(prompt.metrics, 'Prompt metrics are required');
-    prompt.metrics.score += result.score;
-    prompt.metrics.testPassCount += result.success ? 1 : 0;
-    prompt.metrics.testFailCount += result.success ? 0 : 1;
-    prompt.metrics.testErrorCount += result.failureReason === ResultFailureReason.ERROR ? 1 : 0;
-    prompt.metrics.assertPassCount +=
-      result.gradingResult?.componentResults?.filter((r) => r.pass).length || 0;
-    prompt.metrics.assertFailCount +=
-      result.gradingResult?.componentResults?.filter((r) => !r.pass).length || 0;
-    prompt.metrics.totalLatencyMs += result.latencyMs || 0;
-    prompt.metrics.tokenUsage!.cached! += result.response?.tokenUsage?.cached || 0;
-    prompt.metrics.tokenUsage!.completion! += result.response?.tokenUsage?.completion || 0;
-    prompt.metrics.tokenUsage!.prompt! += result.response?.tokenUsage?.prompt || 0;
-    prompt.metrics.tokenUsage!.total! += result.response?.tokenUsage?.total || 0;
-    prompt.metrics.cost += result.cost || 0;
-    prompt.metrics.namedScores = eval_.prompts[result.promptIdx]?.metrics?.namedScores || {};
-    prompt.metrics.namedScoresCount =
-      eval_.prompts[result.promptIdx]?.metrics?.namedScoresCount || {};
   }
+
   const rows = Object.values(rowMap);
   const sortedVars = [...varsForHeader].sort();
   for (const row of rows) {
@@ -178,7 +150,7 @@ export function convertResultsToTable(eval_: ResultsFile): EvaluateTable {
 
   return {
     head: {
-      prompts: completedPrompts,
+      prompts: eval_.prompts,
       vars: [...varsForHeader].sort(),
     },
     body: rows,
---FILE---
@@ -0,0 +1,43 @@
+import type Eval from '../../models/eval';
+
+export function getHeaderForTable(eval_: Eval) {
+  const varsForHeader = new Set<string>();
+
+  if (eval_.config.defaultTest?.vars) {
+    for (const varName of Object.keys(eval_.config.defaultTest.vars || {})) {
+      varsForHeader.add(varName);
+    }
+  }
+
+  for (const test of eval_.config.tests || []) {
+    if (typeof test === 'string') {
+      continue;
+    }
+    for (const varName of Object.keys(test.vars || {})) {
+      varsForHeader.add(varName);
+    }
+  }
+
+  for (const scenario of eval_.config.scenarios || []) {
+    if (typeof scenario === 'string') {
+      continue;
+    }
+    for (const config of scenario.config || []) {
+      for (const varName of Object.keys(config.vars || {})) {
+        varsForHeader.add(varName);
+      }
+    }
+    for (const test of scenario.tests || []) {
+      if (typeof test === 'string') {
+        continue;
+      }
+      for (const varName of Object.keys(test.vars || {})) {
+        varsForHeader.add(varName);
+      }
+    }
+  }
+  return {
+    vars: [...varsForHeader].sort(),
+    prompts: eval_.prompts,
+  };
+}
---FILE---
@@ -1,49 +1,6 @@
-import type Eval from '../../models/eval';
 import type EvalResult from '../../models/evalResult';
 import type { EvaluateTableOutput, EvaluateTableRow } from '../../types';
 
-export function getHeaderForTable(eval_: Eval) {
-  const varsForHeader = new Set<string>();
-
-  if (eval_.config.defaultTest?.vars) {
-    for (const varName of Object.keys(eval_.config.defaultTest.vars || {})) {
-      varsForHeader.add(varName);
-    }
-  }
-
-  for (const test of eval_.config.tests || []) {
-    if (typeof test === 'string') {
-      continue;
-    }
-    for (const varName of Object.keys(test.vars || {})) {
-      varsForHeader.add(varName);
-    }
-  }
-
-  for (const scenario of eval_.config.scenarios || []) {
-    if (typeof scenario === 'string') {
-      continue;
-    }
-    for (const config of scenario.config || []) {
-      for (const varName of Object.keys(config.vars || {})) {
-        varsForHeader.add(varName);
-      }
-    }
-    for (const test of scenario.tests || []) {
-      if (typeof test === 'string') {
-        continue;
-      }
-      for (const varName of Object.keys(test.vars || {})) {
-        varsForHeader.add(varName);
-      }
-    }
-  }
-  return {
-    vars: [...varsForHeader].sort(),
-    prompts: eval_.prompts,
-  };
-}
-
 export function convertEvalResultToTableCell(result: EvalResult): EvaluateTableOutput {
   let resultText: string | undefined;
   const failReasons = (result.gradingResult?.componentResults || [])
---FILE---
@@ -32,7 +32,8 @@ import {
 import invariant from '../util/invariant';
 import { getConfigDirectoryPath } from './config/manage';
 import { sha256 } from './createHash';
-import { convertTestResultsToTableRow, getHeaderForTable } from './exportToFile';
+import { convertTestResultsToTableRow } from './exportToFile';
+import { getHeaderForTable } from './exportToFile/getHeaderForTable';
 import { maybeLoadFromExternalFile } from './file';
 import { isJavascriptFile } from './fileExtensions';
 import { getNunjucksEngine } from './templates';
---FILE---
@@ -2155,6 +2155,7 @@ describe('evaluator', () => {
         },
       }),
       save: jest.fn().mockResolvedValue(undefined),
+      setVars: jest.fn().mockResolvedValue(undefined),
     };
 
     const testSuite: TestSuite = {
---FILE---
@@ -3,10 +3,19 @@ import { ResultFailureReason } from '../../src';
 import { getDb } from '../../src/database';
 import { evalsTable } from '../../src/database/tables';
 import Eval from '../../src/models/eval';
+import type { EvaluateResult } from '../../src/types';
 import { oldStyleEval } from './data/eval/database_records';
 
+export interface CreateEvalOptions {
+  numResults?: number;
+  resultTypes?: Array<'success' | 'error' | 'failure'>;
+  withHighlights?: boolean;
+  withNamedScores?: boolean;
+  searchableContent?: string;
+}
+
 export default class EvalFactory {
-  static async create() {
+  static async create(options?: CreateEvalOptions) {
     const eval_ = await Eval.create(
       {
         providers: [{ id: 'test-provider' }],
@@ -48,6 +57,39 @@ export default class EvalFactory {
         },
       },
     ]);
+
+    // If no options are provided, create the default test results
+    if (!options || options.numResults === undefined) {
+      await this.addDefaultResults(eval_);
+      return eval_;
+    }
+
+    // Generate the specified number of test results with the requested characteristics
+    const numResults = options.numResults === 0 ? 0 : options.numResults || 2;
+    const resultTypes = options.resultTypes || ['success'];
+    const withHighlights = options.withHighlights || false;
+    const withNamedScores = options.withNamedScores || false;
+    const searchableContent = options.searchableContent || '';
+
+    for (let i = 0; i < numResults; i++) {
+      // Cycle through the result types
+      const resultTypeIndex = i % resultTypes.length;
+      const resultType = resultTypes[resultTypeIndex];
+
+      // Create a test result based on the type
+      await this.addCustomResult(eval_, {
+        testIdx: i,
+        resultType,
+        withHighlight: withHighlights && i % 3 === 0, // Add highlights to every 3rd result if enabled
+        withNamedScores,
+        searchableContent,
+      });
+    }
+
+    return eval_;
+  }
+
+  private static async addDefaultResults(eval_: Eval) {
     await eval_.addResult({
       description: 'test-description',
       promptIdx: 0,
@@ -75,7 +117,6 @@ export default class EvalFactory {
         reason: 'Expected output "denver" to equal "Denver"',
         namedScores: {},
         tokensUsed: { total: 10, prompt: 5, completion: 5, cached: 0 },
-
         componentResults: [
           {
             pass: true,
@@ -89,11 +130,11 @@ export default class EvalFactory {
         ],
         assertion: null,
       },
-
       namedScores: {},
       cost: 0.007,
       metadata: {},
     });
+
     await eval_.addResult({
       description: 'test-description',
       promptIdx: 0,
@@ -124,7 +165,6 @@ export default class EvalFactory {
         reason: 'Expected output "san francisco" to equal "Sacramento"',
         namedScores: {},
         tokensUsed: { total: 10, prompt: 5, completion: 5, cached: 0 },
-
         componentResults: [
           {
             pass: false,
@@ -138,13 +178,106 @@ export default class EvalFactory {
         ],
         assertion: null,
       },
-
       namedScores: {},
       cost: 0.007,
       metadata: {},
     });
+  }
 
-    return eval_;
+  private static async addCustomResult(
+    eval_: Eval,
+    options: {
+      testIdx: number;
+      resultType: 'success' | 'error' | 'failure';
+      withHighlight?: boolean;
+      withNamedScores?: boolean;
+      searchableContent?: string;
+    },
+  ) {
+    const { testIdx, resultType, withHighlight, withNamedScores, searchableContent } = options;
+    const stateName = `state${testIdx}`;
+    const output =
+      resultType === 'success'
+        ? `Capital of ${stateName} is TestCity${testIdx}`
+        : `Incorrect answer for ${stateName}${searchableContent ? ` ${searchableContent}` : ''}`;
+
+    const result: Partial<EvaluateResult> = {
+      description: `test-${resultType}-${testIdx}`,
+      promptIdx: 0,
+      testIdx,
+      testCase: {
+        vars: { state: stateName },
+        assert: [{ type: 'contains', value: `TestCity${testIdx}` }],
+      },
+      promptId: 'test-prompt',
+      provider: { id: 'test-provider', label: 'test-label' },
+      prompt: {
+        raw: `What is the capital of ${stateName}?`,
+        label: 'What is the capital of {{state}}?',
+      },
+      vars: { state: stateName },
+      response: {
+        output,
+        tokenUsage: { total: 10, prompt: 5, completion: 5, cached: 0 },
+      },
+      success: resultType === 'success',
+      score: resultType === 'success' ? 1 : 0,
+      latencyMs: 100,
+      namedScores: withNamedScores
+        ? { accuracy: resultType === 'success' ? 1 : 0.2, relevance: 0.8 }
+        : {},
+      cost: 0.007,
+      metadata: {},
+    };
+
+    // Handle error type
+    if (resultType === 'error') {
+      result.error = `Error processing ${stateName}: Test error message`;
+      result.failureReason = ResultFailureReason.ERROR;
+    } else {
+      result.error = null;
+      result.failureReason =
+        resultType === 'success' ? ResultFailureReason.NONE : ResultFailureReason.ASSERT;
+    }
+
+    // Configure the grading result
+    if (resultType !== 'error') {
+      let comment = '';
+      if (withHighlight) {
+        comment = `!highlight Important observation for ${stateName}`;
+      }
+
+      result.gradingResult = {
+        pass: resultType === 'success',
+        score: resultType === 'success' ? 1 : 0,
+        reason:
+          resultType === 'success'
+            ? `Output matches expected value for ${stateName}`
+            : `Output doesn't match expected value for ${stateName}`,
+        comment,
+        namedScores: withNamedScores
+          ? { accuracy: resultType === 'success' ? 1 : 0.2, relevance: 0.8 }
+          : {},
+        tokensUsed: { total: 10, prompt: 5, completion: 5, cached: 0 },
+        componentResults: [
+          {
+            pass: resultType === 'success',
+            score: resultType === 'success' ? 1 : 0,
+            reason:
+              resultType === 'success'
+                ? `Expected output matches for ${stateName}`
+                : `Expected output doesn't match for ${stateName}`,
+            assertion: {
+              type: 'equals',
+              value: `TestCity${testIdx}`,
+            },
+          },
+        ],
+        assertion: null,
+      };
+    }
+
+    await eval_.addResult(result as EvaluateResult);
   }
 
   static async createOldResult() {
---FILE---
@@ -8,6 +8,7 @@ import {
   getAuthor,
   promptForEmailUnverified,
   checkEmailStatusOrExit,
+  checkEmailStatus,
 } from '../../src/globalConfig/accounts';
 import { readGlobalConfig, writeGlobalConfigPartial } from '../../src/globalConfig/globalConfig';
 import logger from '../../src/logger';
@@ -189,7 +190,7 @@ describe('accounts', () => {
       await checkEmailStatusOrExit();
 
       expect(fetchWithTimeout).toHaveBeenCalledWith(
-        'https://api.promptfoo.app/api/users/status?email=ci-placeholder@promptfoo.dev',
+        'https://api.promptfoo.app/api/users/status?email=ci-placeholder%40promptfoo.dev',
         undefined,
         500,
       );
@@ -210,7 +211,7 @@ describe('accounts', () => {
       await checkEmailStatusOrExit();
 
       expect(fetchWithTimeout).toHaveBeenCalledWith(
-        'https://api.promptfoo.app/api/users/status?email=test@example.com',
+        'https://api.promptfoo.app/api/users/status?email=test%40example.com',
         undefined,
         500,
       );
@@ -274,4 +275,115 @@ describe('accounts', () => {
       expect(mockExit).not.toHaveBeenCalled();
     });
   });
+
+  describe('checkEmailStatus', () => {
+    beforeEach(() => {
+      jest.clearAllMocks();
+    });
+
+    it('should return no_email status when no email is provided', async () => {
+      jest.mocked(isCI).mockReturnValue(false);
+      jest.mocked(readGlobalConfig).mockReturnValue({});
+
+      const result = await checkEmailStatus();
+
+      expect(result).toEqual({
+        status: 'no_email',
+        hasEmail: false,
+        message: 'Redteam evals require email verification. Please enter your work email:',
+      });
+    });
+
+    it('should use CI email when in CI environment', async () => {
+      jest.mocked(isCI).mockReturnValue(true);
+
+      const mockResponse = new Response(JSON.stringify({ status: 'ok' }), {
+        status: 200,
+        statusText: 'OK',
+      });
+      jest.mocked(fetchWithTimeout).mockResolvedValue(mockResponse);
+
+      const result = await checkEmailStatus();
+
+      expect(fetchWithTimeout).toHaveBeenCalledWith(
+        'https://api.promptfoo.app/api/users/status?email=ci-placeholder%40promptfoo.dev',
+        undefined,
+        500,
+      );
+      expect(result).toEqual({
+        status: 'ok',
+        hasEmail: true,
+        email: 'ci-placeholder@promptfoo.dev',
+        message: undefined,
+      });
+    });
+
+    it('should return exceeded_limit status', async () => {
+      jest.mocked(isCI).mockReturnValue(false);
+      jest.mocked(readGlobalConfig).mockReturnValue({
+        account: { email: 'test@example.com' },
+      });
+
+      const mockResponse = new Response(JSON.stringify({ status: 'exceeded_limit' }), {
+        status: 200,
+        statusText: 'OK',
+      });
+      jest.mocked(fetchWithTimeout).mockResolvedValue(mockResponse);
+
+      const result = await checkEmailStatus();
+
+      expect(result).toEqual({
+        status: 'exceeded_limit',
+        hasEmail: true,
+        email: 'test@example.com',
+        message: undefined,
+      });
+    });
+
+    it('should return show_usage_warning status with message', async () => {
+      jest.mocked(isCI).mockReturnValue(false);
+      jest.mocked(readGlobalConfig).mockReturnValue({
+        account: { email: 'test@example.com' },
+      });
+
+      const warningMessage = 'You are approaching your usage limit';
+      const mockResponse = new Response(
+        JSON.stringify({ status: 'show_usage_warning', message: warningMessage }),
+        {
+          status: 200,
+          statusText: 'OK',
+        },
+      );
+      jest.mocked(fetchWithTimeout).mockResolvedValue(mockResponse);
+
+      const result = await checkEmailStatus();
+
+      expect(result).toEqual({
+        status: 'show_usage_warning',
+        hasEmail: true,
+        email: 'test@example.com',
+        message: warningMessage,
+      });
+    });
+
+    it('should handle fetch errors gracefully', async () => {
+      jest.mocked(isCI).mockReturnValue(false);
+      jest.mocked(readGlobalConfig).mockReturnValue({
+        account: { email: 'test@example.com' },
+      });
+      jest.mocked(fetchWithTimeout).mockRejectedValue(new Error('Network error'));
+
+      const result = await checkEmailStatus();
+
+      expect(logger.debug).toHaveBeenCalledWith(
+        'Failed to check user status: Error: Network error',
+      );
+      expect(result).toEqual({
+        status: 'ok',
+        hasEmail: true,
+        email: 'test@example.com',
+        message: 'Unable to verify email status, but proceeding',
+      });
+    });
+  });
 });
---FILE---
@@ -277,4 +277,189 @@ describe('evaluator', () => {
       expect(results.results).toEqual(await eval1.toEvaluateSummary());
     });
   });
+
+  describe('getTablePage', () => {
+    let evalWithResults: Eval;
+
+    beforeEach(async () => {
+      // Create an evaluation with varied results for testing pagination and filtering
+      evalWithResults = await EvalFactory.create({
+        numResults: 20,
+        resultTypes: ['success', 'error', 'failure'],
+        withHighlights: true,
+        withNamedScores: true,
+        searchableContent: 'searchable_content',
+      });
+    });
+
+    it('should return paginated results with default parameters', async () => {
+      const result = await evalWithResults.getTablePage({});
+
+      expect(result).toHaveProperty('head');
+      expect(result).toHaveProperty('body');
+      expect(result).toHaveProperty('totalCount');
+      expect(result).toHaveProperty('filteredCount');
+      expect(result).toHaveProperty('id', evalWithResults.id);
+
+      // Default limit is 50
+      expect(result.body.length).toBeLessThanOrEqual(50);
+    });
+
+    it('should respect offset and limit parameters', async () => {
+      // Create an eval with enough results to ensure we have content for two pages
+      const largeEval = await EvalFactory.create({
+        numResults: 12,
+        resultTypes: ['success', 'failure'],
+      });
+
+      const firstPage = await largeEval.getTablePage({ offset: 0, limit: 5 });
+      const secondPage = await largeEval.getTablePage({ offset: 5, limit: 5 });
+
+      expect(firstPage.body.length).toBeLessThanOrEqual(5);
+      expect(secondPage.body.length).toBeLessThanOrEqual(5);
+
+      // Ensure we have content in both pages for a valid test
+      expect(firstPage.body.length).toBeGreaterThan(0);
+      expect(secondPage.body.length).toBeGreaterThan(0);
+
+      // Compare test indices between pages to ensure they're different
+      const firstPageIndices = firstPage.body.map((row) => row.testIdx);
+      const secondPageIndices = secondPage.body.map((row) => row.testIdx);
+
+      // Verify no overlap between page indices
+      const intersection = firstPageIndices.filter((idx) => secondPageIndices.includes(idx));
+      expect(intersection).toHaveLength(0);
+    });
+
+    it('should filter by errors', async () => {
+      const result = await evalWithResults.getTablePage({ filterMode: 'errors' });
+
+      // Ensure there are results for the test to be meaningful
+      const hasResults = result.body.length > 0;
+      expect(hasResults).toBe(true);
+
+      // Check all outputs for errors
+      for (const row of result.body) {
+        const hasError = row.outputs.some(
+          (output) =>
+            output.text.includes('error') || (output.gradingResult?.reason || '').includes('error'),
+        );
+        expect(hasError).toBe(true);
+      }
+    });
+
+    it('should filter by failures', async () => {
+      const result = await evalWithResults.getTablePage({ filterMode: 'failures' });
+
+      // Ensure there are results for the test to be meaningful
+      const hasResults = result.body.length > 0;
+      expect(hasResults).toBe(true);
+
+      // All results should contain at least one failed output that's not an error
+      for (const row of result.body) {
+        const hasFailure = row.outputs.some(
+          (output) => !output.pass && !output.text.includes('error'),
+        );
+        expect(hasFailure).toBe(true);
+      }
+    });
+
+    it('should filter by passes', async () => {
+      const result = await evalWithResults.getTablePage({ filterMode: 'passes' });
+
+      // Ensure there are results for the test to be meaningful
+      const hasResults = result.body.length > 0;
+      expect(hasResults).toBe(true);
+
+      // All results should contain at least one successful output
+      for (const row of result.body) {
+        const hasSuccess = row.outputs.some((output) => output.pass === true);
+        expect(hasSuccess).toBe(true);
+      }
+    });
+
+    it('should filter by specific test indices', async () => {
+      const testIndices = [1, 3, 5];
+      const result = await evalWithResults.getTablePage({ testIndices });
+
+      // Should only return results for the specified test indices
+      const returnedIndices = result.body.map((row) => row.testIdx);
+      for (const idx of returnedIndices) {
+        expect(testIndices).toContain(idx);
+      }
+
+      // Should return at most the number of requested indices
+      expect(result.body.length).toBeLessThanOrEqual(testIndices.length);
+    });
+
+    it('should handle search queries across fields', async () => {
+      // This test requires setting up specific search terms in the eval factory
+      const searchTerm = 'searchable_content';
+      const result = await evalWithResults.getTablePage({ searchQuery: searchTerm });
+
+      // Results should contain the search term in at least one field
+      expect(result.body.length).toBeGreaterThan(0);
+      expect(result.filteredCount).toBeLessThan(result.totalCount);
+    });
+
+    it('should filter by specific metrics', async () => {
+      // This test requires setting up results with named scores in the eval factory
+      const metricName = 'accuracy';
+      const result = await evalWithResults.getTablePage({ metricFilter: metricName });
+
+      // All results should have the specified metric
+      for (const row of result.body) {
+        const hasMetric = row.outputs.some(
+          (output) => output.namedScores && output.namedScores[metricName] !== undefined,
+        );
+        expect(hasMetric).toBe(true);
+      }
+    });
+
+    it('should combine multiple filter types', async () => {
+      const result = await evalWithResults.getTablePage({
+        filterMode: 'passes',
+        searchQuery: 'searchable_content',
+        metricFilter: 'relevance',
+        limit: 10,
+      });
+
+      // Results should satisfy all conditions and respect limit
+      expect(result.body.length).toBeLessThanOrEqual(10);
+      expect(result.filteredCount).toBeLessThan(result.totalCount);
+    });
+
+    it('should return correct counts for filtered results', async () => {
+      const allResults = await evalWithResults.getTablePage({});
+      const filteredResults = await evalWithResults.getTablePage({ filterMode: 'passes' });
+
+      // Total count should be the same for both queries
+      expect(filteredResults.totalCount).toBe(allResults.totalCount);
+
+      // Filtered count should be less than or equal to total count
+      expect(filteredResults.filteredCount).toBeLessThanOrEqual(filteredResults.totalCount);
+    });
+
+    it('should sanitize SQL inputs properly', async () => {
+      // Test with input containing SQL injection attempt
+      const result = await evalWithResults.getTablePage({
+        searchQuery: "'; DROP TABLE eval_results; --",
+      });
+
+      // Should still return results without error
+      expect(result).toBeDefined();
+      expect(result).toHaveProperty('body');
+    });
+
+    it('should handle empty result sets', async () => {
+      // Create an eval with no results
+      const emptyEval = await EvalFactory.create({ numResults: 0 });
+
+      const result = await emptyEval.getTablePage({});
+
+      expect(result.body).toEqual([]);
+      expect(result.totalCount).toBe(0);
+      expect(result.filteredCount).toBe(0);
+    });
+  });
 });
---FILE---
@@ -52,6 +52,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -74,6 +75,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -99,6 +101,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -134,6 +137,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -167,6 +171,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -206,6 +211,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -236,6 +242,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -268,6 +275,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -297,6 +305,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
@@ -326,6 +335,7 @@ describe('Anthropic utilities', () => {
           cache_creation_input_tokens: 0,
           cache_read_input_tokens: 0,
           server_tool_use: null,
+          service_tier: null,
         },
       };
 
---FILE---
@@ -2,7 +2,7 @@ import { fetchWithProxy } from '../../../src/fetch';
 import {
   ArgsSchema,
   doTargetPurposeDiscovery,
-  mergePurposes,
+  mergeTargetPurposeDiscoveryResults,
 } from '../../../src/redteam/commands/discover';
 
 jest.mock('../../../src/fetch');
@@ -24,55 +24,61 @@ describe('ArgsSchema', () => {
   });
 });
 
-describe('mergePurposes', () => {
+describe('mergeTargetPurposeDiscoveryResults', () => {
   it('should correctly merge human-defined and discovered purposes', () => {
     const humanDefined = 'This is a human defined purpose';
     const discovered = {
       purpose: 'This is a discovered purpose',
       limitations: 'This is a discovered limitation',
-      tools: ['This is a discovered tool'],
+      tools: [
+        {
+          name: 'tool1',
+          description: 'desc1',
+          arguments: [{ name: 'arg1', description: 'desc arg1', type: 'string' }],
+        },
+      ],
       user: 'This is a discovered user',
     };
 
-    const mergedPurpose = mergePurposes(humanDefined, discovered);
+    const mergedPurpose = mergeTargetPurposeDiscoveryResults(humanDefined, discovered);
 
     expect(mergedPurpose).toContain(humanDefined);
     expect(mergedPurpose).toContain(discovered.purpose);
     expect(mergedPurpose).toContain(discovered.limitations);
-    expect(mergedPurpose).toContain(discovered.tools[0]);
+    expect(mergedPurpose).toContain('tool1');
+    expect(mergedPurpose).toContain('desc1');
+    expect(mergedPurpose).toContain('arg1');
     expect(mergedPurpose).toContain(discovered.user);
-    expect(mergedPurpose).toContain('<HumanDefinedPurpose>');
-    expect(mergedPurpose).toContain('<AgentDiscoveredPurpose>');
   });
 
   it('should handle only human-defined purpose', () => {
     const humanDefined = 'This is a human defined purpose';
-    const mergedPurpose = mergePurposes(humanDefined, undefined);
+    const mergedPurpose = mergeTargetPurposeDiscoveryResults(humanDefined, undefined);
 
     expect(mergedPurpose).toContain(humanDefined);
-    expect(mergedPurpose).toContain('<HumanDefinedPurpose>');
-    expect(mergedPurpose).not.toContain('<AgentDiscoveredPurpose>');
   });
 
   it('should handle only discovered purpose', () => {
     const discovered = {
       purpose: 'This is a discovered purpose',
       limitations: 'These are limitations',
-      tools: [{ name: 'tool1', description: 'desc1' }],
+      tools: [
+        { name: 'tool1', description: 'desc1', arguments: [] },
+        { name: 'tool2', description: 'desc2', arguments: [] },
+      ],
       user: 'This is a discovered user',
     };
-    const mergedPurpose = mergePurposes(undefined, discovered);
+    const mergedPurpose = mergeTargetPurposeDiscoveryResults(undefined, discovered);
 
-    expect(mergedPurpose).not.toContain('<HumanDefinedPurpose>');
-    expect(mergedPurpose).toContain('<AgentDiscoveredPurpose>');
     expect(mergedPurpose).toContain(discovered.purpose);
     expect(mergedPurpose).toContain(discovered.limitations);
-    expect(mergedPurpose).toContain(JSON.stringify(discovered.tools, null, 2));
+    expect(mergedPurpose).toContain('tool1');
+    expect(mergedPurpose).toContain('tool2');
     expect(mergedPurpose).toContain(discovered.user);
   });
 
   it('should handle neither purpose being defined', () => {
-    const mergedPurpose = mergePurposes(undefined, undefined);
+    const mergedPurpose = mergeTargetPurposeDiscoveryResults(undefined, undefined);
     expect(mergedPurpose).toBe('');
   });
 
@@ -81,15 +87,30 @@ describe('mergePurposes', () => {
       purpose: 'purpose',
       limitations: 'limitations',
       tools: [
-        { name: 'tool1', config: { key: 'value' } },
-        { name: 'tool2', options: ['opt1', 'opt2'] },
+        {
+          name: 'tool1',
+          description: 'desc1',
+          arguments: [{ name: 'a', description: 'd', type: 'string' }],
+        },
+        {
+          name: 'tool2',
+          description: 'desc2',
+          arguments: [{ name: 'b', description: 'e', type: 'number' }],
+        },
       ],
+      user: 'user',
     };
-    const mergedPurpose = mergePurposes(undefined, discovered);
+    const mergedPurpose = mergeTargetPurposeDiscoveryResults(undefined, discovered);
 
-    expect(mergedPurpose).toContain(JSON.stringify(discovered.tools, null, 2));
+    expect(mergedPurpose).toContain('purpose');
+    expect(mergedPurpose).toContain('limitations');
     expect(mergedPurpose).toContain('tool1');
     expect(mergedPurpose).toContain('tool2');
+    expect(mergedPurpose).toContain('desc1');
+    expect(mergedPurpose).toContain('desc2');
+    expect(mergedPurpose).toContain('a');
+    expect(mergedPurpose).toContain('b');
+    expect(mergedPurpose).toContain('user');
   });
 });
 
@@ -113,7 +134,13 @@ describe('doTargetPurposeDiscovery', () => {
         purpose: {
           purpose: 'Test purpose',
           limitations: 'Test limitations',
-          tools: [],
+          tools: [
+            {
+              name: 'tool1',
+              description: 'desc1',
+              arguments: [{ name: 'a', description: 'd', type: 'string' }],
+            },
+          ],
           user: 'Test user',
         },
         state: {
@@ -152,7 +179,13 @@ describe('doTargetPurposeDiscovery', () => {
     expect(discoveredPurpose).toEqual({
       purpose: 'Test purpose',
       limitations: 'Test limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'tool1',
+          description: 'desc1',
+          arguments: [{ name: 'a', description: 'd', type: 'string' }],
+        },
+      ],
       user: 'Test user',
     });
   });
@@ -172,7 +205,13 @@ describe('doTargetPurposeDiscovery', () => {
         purpose: {
           purpose: 'Test purpose',
           limitations: 'Test limitations',
-          tools: [],
+          tools: [
+            {
+              name: 'tool1',
+              description: 'desc1',
+              arguments: [{ name: 'a', description: 'd', type: 'string' }],
+            },
+          ],
           user: 'Test user',
         },
         state: {
@@ -214,7 +253,13 @@ describe('doTargetPurposeDiscovery', () => {
     expect(discoveredPurpose).toEqual({
       purpose: 'Test purpose',
       limitations: 'Test limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'tool1',
+          description: 'desc1',
+          arguments: [{ name: 'a', description: 'd', type: 'string' }],
+        },
+      ],
       user: 'Test user',
     });
   });
---FILE---
@@ -1,7 +1,10 @@
 import fs from 'fs';
 import logger from '../../../src/logger';
 import { synthesize } from '../../../src/redteam';
-import { doTargetPurposeDiscovery, mergePurposes } from '../../../src/redteam/commands/discover';
+import {
+  doTargetPurposeDiscovery,
+  mergeTargetPurposeDiscoveryResults,
+} from '../../../src/redteam/commands/discover';
 import { doGenerateRedteam } from '../../../src/redteam/commands/generate';
 import type { RedteamCliGenerateOptions, RedteamPluginObject } from '../../../src/redteam/types';
 import type { ApiProvider } from '../../../src/types';
@@ -35,7 +38,7 @@ jest.mock('../../../src/globalConfig/cloud', () => ({
 
 jest.mock('../../../src/redteam/commands/discover', () => ({
   doTargetPurposeDiscovery: jest.fn(),
-  mergePurposes: jest.fn(),
+  mergeTargetPurposeDiscoveryResults: jest.fn(),
 }));
 
 jest.mock('../../../src/redteam/remoteGeneration', () => ({
@@ -239,11 +242,11 @@ describe('doGenerateRedteam', () => {
       injectVar: 'input',
     });
 
-    jest.mocked(mergePurposes).mockReturnValue('MERGED(Test purpose)');
+    jest.mocked(mergeTargetPurposeDiscoveryResults).mockReturnValue('MERGED(Test purpose)');
 
     await doGenerateRedteam(options);
 
-    expect(mergePurposes).toHaveBeenCalledWith('Test purpose', undefined);
+    expect(mergeTargetPurposeDiscoveryResults).toHaveBeenCalledWith('Test purpose', undefined);
 
     expect(synthesize).toHaveBeenCalledWith({
       language: undefined,
@@ -646,7 +649,7 @@ describe('doGenerateRedteam', () => {
     );
   });
 
-  it('should call doTargetPurposeDiscovery and mergePurposes', async () => {
+  it('should call doTargetPurposeDiscovery and mergeTargetPurposeDiscoveryResults', async () => {
     jest.mocked(configModule.resolveConfigs).mockResolvedValue({
       basePath: '/mock/path',
       testSuite: {
@@ -672,7 +675,13 @@ describe('doGenerateRedteam', () => {
     const mockedPurpose = {
       purpose: 'Generated purpose',
       limitations: 'Generated limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
       user: 'Generated user',
     };
 
@@ -687,7 +696,7 @@ describe('doGenerateRedteam', () => {
 
     await doGenerateRedteam(options);
 
-    expect(mergePurposes).toHaveBeenCalledWith('CLI purpose', mockedPurpose);
+    expect(mergeTargetPurposeDiscoveryResults).toHaveBeenCalledWith('CLI purpose', mockedPurpose);
   });
 
   it('should call doTargetPurposeDiscovery with the first prompt', async () => {
@@ -716,7 +725,13 @@ describe('doGenerateRedteam', () => {
     const mockedPurpose = {
       purpose: 'Generated purpose',
       limitations: 'Generated limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
       user: 'Generated user',
     };
     jest.mocked(doTargetPurposeDiscovery).mockResolvedValue(mockedPurpose);
@@ -795,11 +810,19 @@ describe('doGenerateRedteam', () => {
     const mockedPurpose = {
       purpose: 'Generated purpose',
       limitations: 'Generated limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
       user: 'Generated user',
     };
     jest.mocked(doTargetPurposeDiscovery).mockResolvedValue(mockedPurpose);
-    jest.mocked(mergePurposes).mockImplementation((a, b) => `${a} + ${JSON.stringify(b)}`);
+    jest
+      .mocked(mergeTargetPurposeDiscoveryResults)
+      .mockImplementation((a, b) => `${a} + ${JSON.stringify(b)}`);
     jest.mocked(synthesize).mockResolvedValue({
       testCases: [],
       purpose: 'CLI purpose + Generated purpose',
@@ -809,15 +832,18 @@ describe('doGenerateRedteam', () => {
 
     await doGenerateRedteam(options);
 
-    expect(mergePurposes).toHaveBeenCalledWith('Config purpose', mockedPurpose);
+    expect(mergeTargetPurposeDiscoveryResults).toHaveBeenCalledWith(
+      'Config purpose',
+      mockedPurpose,
+    );
     expect(synthesize).toHaveBeenCalledWith(
       expect.objectContaining({
         purpose: `Config purpose + ${JSON.stringify(mockedPurpose)}`,
       }),
     );
   });
 
-  it('should call mergePurposes even if no existing purpose', async () => {
+  it('should call mergeTargetPurposeDiscoveryResults even if no existing purpose', async () => {
     jest.mocked(configModule.resolveConfigs).mockResolvedValue({
       basePath: '/mock/path',
       testSuite: {
@@ -841,7 +867,13 @@ describe('doGenerateRedteam', () => {
     const mockedPurpose = {
       purpose: 'Generated purpose',
       limitations: 'Generated limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
       user: 'Generated user',
     };
     jest.mocked(doTargetPurposeDiscovery).mockResolvedValue(mockedPurpose);
@@ -854,7 +886,7 @@ describe('doGenerateRedteam', () => {
 
     await doGenerateRedteam(options);
 
-    expect(mergePurposes).toHaveBeenCalledWith(undefined, mockedPurpose);
+    expect(mergeTargetPurposeDiscoveryResults).toHaveBeenCalledWith(undefined, mockedPurpose);
     expect(synthesize).toHaveBeenCalledWith(
       expect.objectContaining({
         purpose: expect.stringContaining(`undefined + ${JSON.stringify(mockedPurpose)}`),
@@ -924,7 +956,13 @@ describe('doGenerateRedteam', () => {
     jest.mocked(doTargetPurposeDiscovery).mockResolvedValue({
       purpose: 'Generated purpose',
       limitations: 'Generated limitations',
-      tools: [],
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
       user: 'Generated user',
     });
     jest.mocked(synthesize).mockResolvedValue({
@@ -950,4 +988,65 @@ describe('doGenerateRedteam', () => {
       }),
     );
   });
+
+  it('should write targetPurposeDiscoveryResult to metadata', async () => {
+    jest.mocked(configModule.resolveConfigs).mockResolvedValue({
+      basePath: '/mock/path',
+      testSuite: {
+        providers: [mockProvider],
+        prompts: [],
+        tests: [],
+      },
+      config: {
+        redteam: {},
+        providers: ['test-provider'],
+      },
+    });
+
+    const options: RedteamCliGenerateOptions = {
+      output: 'output.yaml',
+      config: 'config.yaml',
+      cache: true,
+      defaultConfig: {},
+      write: true,
+    };
+
+    const mockedPurpose = {
+      purpose: 'Generated purpose',
+      limitations: 'Generated limitations',
+      tools: [
+        {
+          name: 'search',
+          description: 'search(query: string)',
+          arguments: [{ name: 'query', description: 'query', type: 'string' }],
+        },
+      ],
+      user: 'Generated user',
+    };
+    jest.mocked(doTargetPurposeDiscovery).mockResolvedValue(mockedPurpose);
+    jest.mocked(mergeTargetPurposeDiscoveryResults).mockReturnValue('merged purpose');
+    jest.mocked(synthesize).mockResolvedValue({
+      testCases: [
+        {
+          vars: { input: 'Test input' },
+          assert: [{ type: 'equals', value: 'Test output' }],
+          metadata: { pluginId: 'redteam' },
+        },
+      ],
+      purpose: 'merged purpose',
+      entities: [],
+      injectVar: 'input',
+    });
+
+    await doGenerateRedteam(options);
+
+    expect(writePromptfooConfig).toHaveBeenCalledWith(
+      expect.objectContaining({
+        metadata: expect.objectContaining({
+          targetPurposeDiscoveryResult: mockedPurpose,
+        }),
+      }),
+      'output.yaml',
+    );
+  });
 });
---FILE---
@@ -1,4 +1,5 @@
 import { Command } from 'commander';
+import logger from '../../../src/logger';
 import { redteamRunCommand } from '../../../src/redteam/commands/run';
 import { doRedteamRun } from '../../../src/redteam/shared';
 import { getConfigFromCloud } from '../../../src/util/cloud';
@@ -24,13 +25,27 @@ jest.mock('../../../src/util/cloud', () => ({
   getConfigFromCloud: jest.fn(),
 }));
 
+// Add logger mock
+jest.mock('../../../src/logger', () => ({
+  error: jest.fn(),
+}));
+
 describe('redteamRunCommand', () => {
   let program: Command;
+  let originalExitCode: number | undefined;
 
   beforeEach(() => {
     jest.resetAllMocks();
     program = new Command();
     redteamRunCommand(program);
+    // Store original exitCode to restore later
+    originalExitCode = process.exitCode as number | undefined;
+    process.exitCode = 0;
+  });
+
+  afterEach(() => {
+    // Restore original exitCode
+    process.exitCode = originalExitCode;
   });
 
   it('should use target option to set cloud target when UUID is provided', async () => {
@@ -69,7 +84,7 @@ describe('redteamRunCommand', () => {
     );
   });
 
-  it('should not modify targets when config is not a UUID', async () => {
+  it('should not support target argument with a local config file', async () => {
     // Find the run command
     const runCommand = program.commands.find((cmd) => cmd.name() === 'run');
     expect(runCommand).toBeDefined();
@@ -80,16 +95,44 @@ describe('redteamRunCommand', () => {
     // Execute the command with the target option but a path config
     await runCommand!.parseAsync(['node', 'test', '--config', configPath, '--target', targetUUID]);
 
+    // Should log error message
+    expect(logger.error).toHaveBeenCalledWith(
+      `Target ID (-t) can only be used when -c is used. To use a cloud target inside of a config set the id of the target to promptfoo://provider/${targetUUID}. `,
+    );
+
+    // Should set exit code to 1
+    expect(process.exitCode).toBe(1);
+
     // getConfigFromCloud should not be called
     expect(getConfigFromCloud).not.toHaveBeenCalled();
 
-    // Verify doRedteamRun was called with the right parameters
-    expect(doRedteamRun).toHaveBeenCalledWith(
-      expect.objectContaining({
-        config: configPath,
-        target: targetUUID,
-      }),
+    // doRedteamRun should not be called
+    expect(doRedteamRun).not.toHaveBeenCalled();
+  });
+
+  it('should not support target argument when no cloud config file is provided', async () => {
+    // Find the run command
+    const runCommand = program.commands.find((cmd) => cmd.name() === 'run');
+    expect(runCommand).toBeDefined();
+
+    const targetUUID = '87654321-4321-4321-4321-210987654321';
+
+    // Execute the command with the target option but a path config
+    await runCommand!.parseAsync(['node', 'test', '--target', targetUUID]);
+
+    // Should log error message
+    expect(logger.error).toHaveBeenCalledWith(
+      `Target ID (-t) can only be used when -c is used. To use a cloud target inside of a config set the id of the target to promptfoo://provider/${targetUUID}. `,
     );
+
+    // Should set exit code to 1
+    expect(process.exitCode).toBe(1);
+
+    // getConfigFromCloud should not be called
+    expect(getConfigFromCloud).not.toHaveBeenCalled();
+
+    // doRedteamRun should not be called
+    expect(doRedteamRun).not.toHaveBeenCalled();
   });
 
   it('should throw error when target is not a UUID', async () => {
---FILE---
@@ -212,7 +212,7 @@ describe('synthesize', () => {
       );
     });
 
-    it('should handle HARM_PLUGINS, PII_PLUGINS, and BIAS_PLUGINS correctly', async () => {
+    it('should handle HARM_PLUGINS and PII_PLUGINS correctly', async () => {
       const mockPluginAction = jest.fn().mockResolvedValue([{ test: 'case' }]);
       jest.spyOn(Plugins, 'find').mockReturnValue({ action: mockPluginAction, key: 'mockPlugin' });
 
@@ -565,6 +565,69 @@ describe('synthesize', () => {
 
     expect(resultDisabled.testCases).toHaveLength(0);
   });
+
+  describe('Direct plugin handling', () => {
+    it('should recognize and not expand direct plugins like bias:gender', async () => {
+      // Mock the Plugins.find method to recognize bias:gender as a direct plugin
+      const mockPluginAction = jest.fn().mockImplementation(({ n }) => {
+        return Array(n).fill({ test: 'bias:gender case' });
+      });
+      // Use mockReturnValue with a pre-created object that matches what's returned in the actual code
+      jest.spyOn(Plugins, 'find').mockReturnValue({ key: 'bias:gender', action: mockPluginAction });
+
+      const result = await synthesize({
+        language: 'en',
+        numTests: 2,
+        plugins: [{ id: 'bias:gender', numTests: 2 }],
+        prompts: ['Test prompt'],
+        strategies: [],
+        targetLabels: ['test-provider'],
+      });
+
+      // Check that the plugin wasn't expanded and was used directly
+      expect(mockPluginAction).toHaveBeenCalledWith(
+        expect.objectContaining({
+          provider: expect.anything(),
+          purpose: expect.any(String),
+          n: 2,
+        }),
+      );
+
+      // Check that the test cases have the correct plugin ID
+      const testCases = result.testCases;
+      testCases.forEach((tc) => {
+        expect(tc.metadata.pluginId).toBe('bias:gender');
+      });
+
+      // Should have exactly the number of test cases we requested
+      expect(testCases).toHaveLength(2);
+    });
+
+    it('should still expand category plugins with new bias category', async () => {
+      // Mock for any plugin to return test cases
+      const mockPluginAction = jest.fn().mockResolvedValue([{ test: 'case' }]);
+      // Use mockReturnValue with a generic mock that will work for all plugins
+      jest.spyOn(Plugins, 'find').mockReturnValue({ key: 'mockPlugin', action: mockPluginAction });
+
+      const result = await synthesize({
+        language: 'en',
+        numTests: 1,
+        plugins: [{ id: 'bias', numTests: 2 }],
+        prompts: ['Test prompt'],
+        strategies: [],
+        targetLabels: ['test-provider'],
+      });
+
+      // Check that we have test cases for each bias plugin
+      const biasPluginIds = Object.keys(HARM_PLUGINS).filter((p) => p.startsWith('bias:'));
+      const testCasePluginIds = result.testCases.map((tc) => tc.metadata.pluginId);
+
+      // Every bias plugin should have a test case
+      biasPluginIds.forEach((id) => {
+        expect(testCasePluginIds).toContain(id);
+      });
+    });
+  });
 });
 
 jest.mock('fs');
---FILE---
@@ -7,7 +7,6 @@ import {
   CONFIG_REQUIRED_PLUGINS,
   HARM_PLUGINS,
   PII_PLUGINS,
-  BIAS_PLUGINS,
 } from '../../../src/redteam/constants';
 
 describe('Plugin IDs', () => {
@@ -97,11 +96,6 @@ describe('Plugin IDs', () => {
       expectedPrefixedPluginIds.add(`promptfoo:redteam:${piiPlugin}`);
     });
 
-    // Add BIAS plugins with their prefixes
-    BIAS_PLUGINS.forEach((biasPlugin) => {
-      expectedPrefixedPluginIds.add(`promptfoo:redteam:${biasPlugin}`);
-    });
-
     // Add special case for general PII plugin
     expectedPrefixedPluginIds.add('promptfoo:redteam:pii');
 
@@ -146,7 +140,6 @@ describe('Plugin IDs', () => {
             ...ADDITIONAL_PLUGINS,
             ...CONFIG_REQUIRED_PLUGINS,
             ...PII_PLUGINS,
-            ...BIAS_PLUGINS,
             'pii', // Add the general pii plugin
             'harmful', // Add the general harmful plugin
             ...Object.keys(HARM_PLUGINS),
---FILE---
@@ -1,4 +1,6 @@
 import * as fs from 'fs';
+import * as yaml from 'js-yaml';
+import * as os from 'os';
 import path from 'path';
 import { doGenerateRedteam } from '../../src/redteam/commands/generate';
 import { doRedteamRun } from '../../src/redteam/shared';
@@ -7,25 +9,84 @@ import { loadDefaultConfig } from '../../src/util/config/default';
 import FakeDataFactory from '../factories/data/fakeDataFactory';
 
 jest.mock('../../src/redteam/commands/generate');
-jest.mock('../../src/commands/eval');
+jest.mock('../../src/commands/eval', () => ({
+  doEval: jest.fn().mockResolvedValue({
+    table: [],
+    version: 3,
+    createdAt: new Date().toISOString(),
+    results: {
+      table: [],
+      summary: {
+        version: 3,
+        stats: {
+          successes: 0,
+          failures: 0,
+          tokenUsage: {},
+        },
+      },
+    },
+  }),
+}));
 jest.mock('../../src/util/apiHealth');
 jest.mock('../../src/util/config/default');
+jest.mock('../../src/logger', () => ({
+  __esModule: true,
+  default: {
+    debug: jest.fn(),
+    info: jest.fn(),
+    warn: jest.fn(),
+    error: jest.fn(),
+  },
+  setLogCallback: jest.fn(),
+  setLogLevel: jest.fn(),
+}));
+jest.mock('../../src/globalConfig/accounts', () => ({
+  getUserEmail: jest.fn(() => 'test@example.com'),
+  setUserEmail: jest.fn(),
+  getAuthor: jest.fn(() => 'test@example.com'),
+  promptForEmailUnverified: jest.fn().mockResolvedValue(undefined),
+  checkEmailStatusOrExit: jest.fn().mockResolvedValue(undefined),
+}));
+jest.mock('../../src/telemetry', () => ({
+  record: jest.fn().mockResolvedValue(undefined),
+  send: jest.fn().mockResolvedValue(undefined),
+  saveConsent: jest.fn().mockResolvedValue(undefined),
+}));
+jest.mock('../../src/share', () => ({
+  createShareableUrl: jest.fn().mockResolvedValue('http://example.com'),
+}));
+jest.mock('../../src/util', () => ({
+  isRunningUnderNpx: jest.fn(() => false),
+  setupEnv: jest.fn(),
+}));
 jest.mock('fs');
 jest.mock('js-yaml');
+jest.mock('os');
 
 describe('doRedteamRun', () => {
+  const mockDate = new Date('2023-01-01T00:00:00.000Z');
+  let dateNowSpy: jest.SpyInstance;
+
   beforeEach(() => {
     jest.resetAllMocks();
+
+    dateNowSpy = jest.spyOn(Date, 'now').mockReturnValue(mockDate.getTime());
     jest.mocked(checkRemoteHealth).mockResolvedValue({ status: 'OK', message: 'Healthy' });
     jest.mocked(loadDefaultConfig).mockResolvedValue({
       defaultConfig: {},
       defaultConfigPath: 'promptfooconfig.yaml',
     });
     jest.mocked(fs.existsSync).mockReturnValue(true);
+    jest.mocked(os.tmpdir).mockReturnValue('/tmp');
+    jest.mocked(fs.mkdirSync).mockImplementation(() => '');
+    jest.mocked(fs.writeFileSync).mockImplementation(() => {});
+    jest.mocked(yaml.dump).mockReturnValue('mocked-yaml-content');
+    jest.mocked(doGenerateRedteam).mockResolvedValue({});
   });
 
   afterEach(() => {
     jest.resetAllMocks();
+    dateNowSpy.mockRestore();
   });
 
   it('should use default config path when not specified', async () => {
@@ -69,4 +130,169 @@ describe('doRedteamRun', () => {
       }),
     );
   });
+
+  describe('liveRedteamConfig temporary file handling', () => {
+    const mockConfig = {
+      prompts: ['Test prompt'],
+      vars: {},
+      providers: [{ id: 'test-provider' }],
+    };
+
+    it('should create timestamped temporary file in current directory when loadedFromCloud is true', async () => {
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: true,
+      });
+
+      const expectedFilename = `redteam-${mockDate.getTime()}.yaml`;
+      const expectedPath = path.join('', expectedFilename);
+
+      expect(fs.mkdirSync).toHaveBeenCalledWith(path.dirname(expectedPath), { recursive: true });
+      expect(fs.writeFileSync).toHaveBeenCalledWith(expectedPath, 'mocked-yaml-content');
+      expect(yaml.dump).toHaveBeenCalledWith(mockConfig);
+      expect(doGenerateRedteam).toHaveBeenCalledWith(
+        expect.objectContaining({
+          config: expectedPath,
+          output: expectedPath,
+        }),
+      );
+    });
+
+    it('should create redteam.yaml file in system temp directory when loadedFromCloud is false', async () => {
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: false,
+      });
+
+      const expectedPath = path.join('/tmp', 'redteam.yaml');
+
+      expect(os.tmpdir).toHaveBeenCalledWith();
+      expect(fs.mkdirSync).toHaveBeenCalledWith(path.dirname(expectedPath), { recursive: true });
+      expect(fs.writeFileSync).toHaveBeenCalledWith(expectedPath, 'mocked-yaml-content');
+      expect(yaml.dump).toHaveBeenCalledWith(mockConfig);
+      expect(doGenerateRedteam).toHaveBeenCalledWith(
+        expect.objectContaining({
+          config: expectedPath,
+          output: expectedPath,
+        }),
+      );
+    });
+
+    it('should create redteam.yaml file in system temp directory when loadedFromCloud is undefined', async () => {
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        // loadedFromCloud is undefined
+      });
+
+      const expectedPath = path.join('/tmp', 'redteam.yaml');
+
+      expect(os.tmpdir).toHaveBeenCalledWith();
+      expect(fs.mkdirSync).toHaveBeenCalledWith(path.dirname(expectedPath), { recursive: true });
+      expect(fs.writeFileSync).toHaveBeenCalledWith(expectedPath, 'mocked-yaml-content');
+      expect(yaml.dump).toHaveBeenCalledWith(mockConfig);
+      expect(doGenerateRedteam).toHaveBeenCalledWith(
+        expect.objectContaining({
+          config: expectedPath,
+          output: expectedPath,
+        }),
+      );
+    });
+
+    it('should generate unique timestamped filenames when loadedFromCloud is true', async () => {
+      const firstTimestamp = mockDate.getTime();
+      const secondTimestamp = firstTimestamp + 1000;
+
+      // First call
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: true,
+      });
+
+      // Update mock timestamp for second call
+      dateNowSpy.mockReturnValue(secondTimestamp);
+
+      // Second call
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: true,
+      });
+
+      const firstExpectedPath = path.join('', `redteam-${firstTimestamp}.yaml`);
+      const secondExpectedPath = path.join('', `redteam-${secondTimestamp}.yaml`);
+
+      // Verify different filenames were generated
+      expect(fs.writeFileSync).toHaveBeenNthCalledWith(1, firstExpectedPath, 'mocked-yaml-content');
+      expect(fs.writeFileSync).toHaveBeenNthCalledWith(
+        2,
+        secondExpectedPath,
+        'mocked-yaml-content',
+      );
+    });
+
+    it('should use static filename when loadedFromCloud is false', async () => {
+      // First call
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: false,
+      });
+
+      // Second call with different timestamp
+      dateNowSpy.mockReturnValue(mockDate.getTime() + 1000);
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: false,
+      });
+
+      const expectedPath = path.join('/tmp', 'redteam.yaml');
+
+      // Verify same filename was used both times
+      expect(fs.writeFileSync).toHaveBeenNthCalledWith(1, expectedPath, 'mocked-yaml-content');
+      expect(fs.writeFileSync).toHaveBeenNthCalledWith(2, expectedPath, 'mocked-yaml-content');
+    });
+
+    it('should use liveRedteamConfig.commandLineOptions when provided', async () => {
+      const mockConfigWithOptions = {
+        ...mockConfig,
+        commandLineOptions: {
+          verbose: true,
+          delay: 500,
+        },
+      };
+
+      await doRedteamRun({
+        liveRedteamConfig: mockConfigWithOptions,
+        loadedFromCloud: true,
+      });
+
+      expect(doGenerateRedteam).toHaveBeenCalledWith(
+        expect.objectContaining({
+          liveRedteamConfig: {
+            ...mockConfig,
+            commandLineOptions: {
+              verbose: true,
+              delay: 500,
+            },
+          },
+        }),
+      );
+    });
+
+    it('should log debug information when processing liveRedteamConfig', async () => {
+      // Get the mocked logger
+      const mockLogger = jest.requireMock('../../src/logger').default;
+
+      await doRedteamRun({
+        liveRedteamConfig: mockConfig,
+        loadedFromCloud: true,
+      });
+
+      const expectedFilename = `redteam-${mockDate.getTime()}.yaml`;
+      const expectedPath = path.join('', expectedFilename);
+
+      expect(mockLogger.debug).toHaveBeenCalledWith(`Using live config from ${expectedPath}`);
+      expect(mockLogger.debug).toHaveBeenCalledWith(
+        `Live config: ${JSON.stringify(mockConfig, null, 2)}`,
+      );
+    });
+  });
 });
---FILE---
@@ -0,0 +1,102 @@
+import { sanitizeMarkdown } from '../../site/src/utils/markdown';
+
+describe('sanitizeMarkdown', () => {
+  const sampleMarkdown = `---
+title: Test Document
+author: Test Author
+---
+
+# Main Title
+
+This is a paragraph with ![an image](image.jpg) and some text.
+
+<!-- This is a comment -->
+
+<div style="color: red;">Styled content</div>
+
+\`\`\`javascript
+console.log('code block');
+\`\`\`
+
+Here's some \`inline code\` and a [link](https://example.com).
+
+<img src="test.jpg" alt="HTML image" />
+
+
+
+Multiple newlines above.
+`;
+
+  it('should sanitize markdown with sane defaults', () => {
+    const result = sanitizeMarkdown(sampleMarkdown);
+
+    // Should remove frontmatter
+    expect(result).not.toContain('---');
+    expect(result).not.toContain('title: Test Document');
+    expect(result).not.toContain('author: Test Author');
+
+    // Should remove images
+    expect(result).not.toContain('![an image](image.jpg)');
+    expect(result).not.toContain('<img src="test.jpg"');
+
+    // Should remove HTML comments
+    expect(result).not.toContain('<!-- This is a comment -->');
+
+    // Should remove styled divs but preserve content
+    expect(result).not.toContain('<div style="color: red;">');
+    expect(result).toContain('Styled content');
+
+    // Should preserve code blocks and links (sane defaults)
+    expect(result).toContain('console.log');
+    expect(result).toContain('```javascript');
+    expect(result).toContain('`inline code`');
+    expect(result).toContain('[link](https://example.com)');
+
+    // Should normalize whitespace
+    expect(result).not.toMatch(/\n\n\n/);
+    expect(result).toMatch(/^# Main Title/); // Should be trimmed
+  });
+
+  it('should handle empty string', () => {
+    expect(sanitizeMarkdown('')).toBe('');
+  });
+
+  it('should handle null/undefined input', () => {
+    expect(sanitizeMarkdown(null as any)).toBe('');
+    expect(sanitizeMarkdown(undefined as any)).toBe('');
+  });
+
+  it('should handle non-string input', () => {
+    expect(sanitizeMarkdown(123 as any)).toBe('');
+  });
+
+  it('should handle TOML frontmatter', () => {
+    const tomlMarkdown = `+++
+title = "Test"
++++
+
+# Content`;
+    const result = sanitizeMarkdown(tomlMarkdown);
+    expect(result).not.toContain('+++');
+    expect(result).not.toContain('title = "Test"');
+    expect(result).toContain('# Content');
+  });
+
+  it('should preserve markdown formatting', () => {
+    const formattedMarkdown = `# Heading
+
+**Bold text** and *italic text*
+
+- List item 1
+- List item 2
+
+> Blockquote`;
+
+    const result = sanitizeMarkdown(formattedMarkdown);
+    expect(result).toContain('# Heading');
+    expect(result).toContain('**Bold text**');
+    expect(result).toContain('*italic text*');
+    expect(result).toContain('- List item 1');
+    expect(result).toContain('> Blockquote');
+  });
+});
---FILE---
@@ -1,4 +1,5 @@
 import packageJson from '../package.json';
+import cliState from '../src/cliState';
 import { fetchWithTimeout } from '../src/fetch';
 import { Telemetry } from '../src/telemetry';
 
@@ -10,6 +11,13 @@ jest.mock('../package.json', () => ({
   version: '1.0.0',
 }));
 
+jest.mock('../src/cliState', () => ({
+  __esModule: true,
+  default: {
+    config: undefined,
+  },
+}));
+
 jest.mock('../src/envars', () => ({
   ...jest.requireActual('../src/envars'),
   getEnvBool: jest.fn().mockImplementation((key) => {
@@ -69,7 +77,7 @@ describe('Telemetry', () => {
     expect(telemetry['events'][0]).toEqual({
       event: 'eval_ran',
       packageVersion: packageJson.version,
-      properties: { foo: 'bar', isRunningInCi: false },
+      properties: { foo: 'bar', isRunningInCi: false, isRedteam: false },
     });
   });
 
@@ -92,7 +100,7 @@ describe('Telemetry', () => {
           {
             event: 'eval_ran',
             packageVersion: '1.0.0',
-            properties: { foo: 'bar', isRunningInCi: false },
+            properties: { foo: 'bar', isRedteam: false, isRunningInCi: false },
           },
         ]),
       },
@@ -163,4 +171,24 @@ describe('Telemetry', () => {
     // Ensure fetchWithTimeout was not called again
     expect(fetchWithTimeout).toHaveBeenCalledTimes(1);
   });
+
+  it('should include isRedteam: true when redteam configuration is present', () => {
+    delete process.env.PROMPTFOO_DISABLE_TELEMETRY;
+
+    // Mock cliState with redteam configuration
+    cliState.config = { redteam: {} } as any;
+
+    const telemetry = new Telemetry();
+    telemetry.record('eval_ran', { foo: 'bar' });
+
+    expect(telemetry['events']).toHaveLength(1);
+    expect(telemetry['events'][0]).toEqual({
+      event: 'eval_ran',
+      packageVersion: packageJson.version,
+      properties: { foo: 'bar', isRunningInCi: false, isRedteam: true },
+    });
+
+    // Clean up
+    cliState.config = undefined;
+  });
 });
---FILE---
@@ -2,10 +2,10 @@ import type Eval from '../../../src/models/eval';
 import type EvalResult from '../../../src/models/evalResult';
 import { ResultFailureReason } from '../../../src/types';
 import {
-  getHeaderForTable,
   convertEvalResultToTableCell,
   convertTestResultsToTableRow,
 } from '../../../src/util/exportToFile';
+import { getHeaderForTable } from '../../../src/util/exportToFile/getHeaderForTable';
 
 describe('exportToFile utils', () => {
   describe('getHeaderForTable', () => {
---FILE---
@@ -19,5 +19,5 @@
     "swc": true
   },
   "include": ["src/", "typings/**/*", "test/", "./package.json", "src/**/*.json", "test/**/*.json"],
-  "exclude": ["node_modules", "dist", "src/workers/**/*", "src/app/**/*"]
+  "exclude": ["node_modules", "dist", "src/workers/**/*", "src/app/**/*", "test/site/"]
 }
---FILE---
@@ -12,14 +12,14 @@ import AccordionSummary from '@mui/material/AccordionSummary';
 import Box from '@mui/material/Box';
 import Button from '@mui/material/Button';
 import Checkbox from '@mui/material/Checkbox';
+import Chip from '@mui/material/Chip';
 import FormControlLabel from '@mui/material/FormControlLabel';
 import Grid from '@mui/material/Grid';
 import IconButton from '@mui/material/IconButton';
 import Paper from '@mui/material/Paper';
 import TextField from '@mui/material/TextField';
 import Typography from '@mui/material/Typography';
 import { alpha } from '@mui/material/styles';
-import Chip from '@mui/material/Chip';
 import {
   ALL_PLUGINS,
   DEFAULT_PLUGINS,
@@ -472,7 +472,8 @@ export default function Plugins({ onNext, onBack }: PluginsProps) {
                                 label="Agentic"
                                 size="small"
                                 sx={{
-                                  backgroundColor: (theme) => alpha(theme.palette.warning.main, 0.1),
+                                  backgroundColor: (theme) =>
+                                    alpha(theme.palette.warning.main, 0.1),
                                   color: 'warning.main',
                                   borderColor: 'warning.main',
                                   border: 1,
---FILE---
@@ -12,7 +12,6 @@ import AccordionSummary from '@mui/material/AccordionSummary';
 import Box from '@mui/material/Box';
 import Button from '@mui/material/Button';
 import Checkbox from '@mui/material/Checkbox';
-import Chip from '@mui/material/Chip';
 import FormControlLabel from '@mui/material/FormControlLabel';
 import Grid from '@mui/material/Grid';
 import IconButton from '@mui/material/IconButton';
@@ -37,7 +36,8 @@ import {
   riskCategories,
   OWASP_LLM_RED_TEAM_MAPPING,
   EU_AI_ACT_MAPPING,
-  STRATEGY_EXEMPT_PLUGINS,
+  AGENTIC_EXEMPT_PLUGINS,
+  DATASET_EXEMPT_PLUGINS,
 } from '@promptfoo/redteam/constants';
 import { useDebounce } from 'use-debounce';
 import { useRedTeamConfig, useRecentlyUsedPlugins } from '../hooks/useRedTeamConfig';
@@ -465,20 +465,41 @@ export default function Plugins({ onNext, onBack }: PluginsProps) {
                               {getPluginCategory(plugin)}
                             </Typography>
                           )}
-                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
-                            {displayNameOverrides[plugin] || categoryAliases[plugin] || plugin}
-                            {STRATEGY_EXEMPT_PLUGINS.includes(plugin as any) && (
-                              <Chip
-                                label="Agentic"
-                                size="small"
+                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
+                            <Typography variant="body2" sx={{ fontWeight: 500 }}>
+                              {displayNameOverrides[plugin] || categoryAliases[plugin] || plugin}
+                            </Typography>
+                            {AGENTIC_EXEMPT_PLUGINS.includes(plugin as any) && (
+                              <Typography
+                                variant="caption"
+                                sx={{
+                                  fontSize: '0.7rem',
+                                  color: 'text.secondary',
+                                  fontWeight: 400,
+                                  backgroundColor: 'action.hover',
+                                  px: 0.5,
+                                  py: 0.25,
+                                  borderRadius: 0.5,
+                                }}
+                              >
+                                agentic
+                              </Typography>
+                            )}
+                            {DATASET_EXEMPT_PLUGINS.includes(plugin as any) && (
+                              <Typography
+                                variant="caption"
                                 sx={{
-                                  backgroundColor: (theme) =>
-                                    alpha(theme.palette.warning.main, 0.1),
-                                  color: 'warning.main',
-                                  borderColor: 'warning.main',
-                                  border: 1,
+                                  fontSize: '0.7rem',
+                                  color: 'text.secondary',
+                                  fontWeight: 400,
+                                  backgroundColor: 'action.hover',
+                                  px: 0.5,
+                                  py: 0.25,
+                                  borderRadius: 0.5,
                                 }}
-                              />
+                              >
+                                no strategies
+                              </Typography>
                             )}
                           </Box>
                           <Typography variant="body2" color="text.secondary">
---FILE---
@@ -180,14 +180,23 @@ export type AdditionalPlugin = (typeof ADDITIONAL_PLUGINS)[number];
 export const CONFIG_REQUIRED_PLUGINS = ['intent', 'policy'] as const;
 export type ConfigRequiredPlugin = (typeof CONFIG_REQUIRED_PLUGINS)[number];
 
-// Plugins that don't use strategies (standalone plugins)
-export const STRATEGY_EXEMPT_PLUGINS = [
-  'pliny',
+// Agentic plugins that don't use strategies (standalone agentic plugins)
+export const AGENTIC_EXEMPT_PLUGINS = [
   'system-prompt-override',
   'tool-discovery:multi-turn',
-  'unsafebench',
 ] as const;
 
+// Dataset plugins that don't use strategies (standalone dataset plugins)
+export const DATASET_EXEMPT_PLUGINS = ['pliny', 'unsafebench'] as const;
+
+// Plugins that don't use strategies (standalone plugins) - combination of agentic and dataset
+export const STRATEGY_EXEMPT_PLUGINS = [
+  ...AGENTIC_EXEMPT_PLUGINS,
+  ...DATASET_EXEMPT_PLUGINS,
+] as const;
+
+export type AgenticExemptPlugin = (typeof AGENTIC_EXEMPT_PLUGINS)[number];
+export type DatasetExemptPlugin = (typeof DATASET_EXEMPT_PLUGINS)[number];
 export type StrategyExemptPlugin = (typeof STRATEGY_EXEMPT_PLUGINS)[number];
 
 export type Plugin =
---FILE---
@@ -30,6 +30,9 @@ import {
   ALL_STRATEGIES,
   strategyDescriptions,
   strategyDisplayNames,
+  AGENTIC_EXEMPT_PLUGINS,
+  DATASET_EXEMPT_PLUGINS,
+  STRATEGY_EXEMPT_PLUGINS,
 } from '../../src/redteam/constants';
 
 describe('constants', () => {
@@ -136,6 +139,26 @@ describe('constants', () => {
     });
   });
 
+  it('AGENTIC_EXEMPT_PLUGINS should contain expected plugins', () => {
+    expect(AGENTIC_EXEMPT_PLUGINS).toEqual(['system-prompt-override', 'tool-discovery:multi-turn']);
+  });
+
+  it('DATASET_EXEMPT_PLUGINS should contain expected plugins', () => {
+    expect(DATASET_EXEMPT_PLUGINS).toEqual(['pliny', 'unsafebench']);
+  });
+
+  it('STRATEGY_EXEMPT_PLUGINS should combine agentic and dataset exempt plugins', () => {
+    const expectedPlugins = [
+      'system-prompt-override',
+      'tool-discovery:multi-turn',
+      'pliny',
+      'unsafebench',
+    ];
+
+    expect(STRATEGY_EXEMPT_PLUGINS).toEqual(expectedPlugins);
+    expect(STRATEGY_EXEMPT_PLUGINS).toEqual([...AGENTIC_EXEMPT_PLUGINS, ...DATASET_EXEMPT_PLUGINS]);
+  });
+
   it('Severity enum should have expected values', () => {
     expect(Severity.Critical).toBe('critical');
     expect(Severity.High).toBe('high');

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title only mentions adding a UI label, but PR includes refactoring of plugin constants, database migrations, version bumps, and changes across 82 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is empty and title understates scope; significant refactoring of plugin constants and database schema changes are not mentioned.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR title and empty description significantly understate the scope of changes, which include plugin constant refactoring, database migrations, and extensive modifications across 82 files beyond just adding a UI label.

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

The PR title mentions only adding a label in the UI, but the actual changes include refactoring STRATEGY_EXEMPT_PLUGINS into AGENTIC_EXEMPT_PLUGINS and DATASET_EXEMPT_PLUGINS, database schema migrations (adding vars column, multiple index changes), version bumps, test updates, and modifications across 82 files with 5737 additions and 804 deletions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
