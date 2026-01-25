# PR Annotation: 3087364774

## 📊 PR Metadata

- **PR ID:** 3087364774
- **PR Number:** #4146
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/promptfoo/promptfoo/pull/4146

## 📈 Code Change Statistics

- **Files Changed:** 60
  - Source files: 39
  - Test files: 11
  - Doc files: 2
  - Config files: 8
- **Lines:** +4097 / -642 (total churn: 4739)
- **File types:** .ts:32|.tsx:14|.json:7|.sql:3|.yml:1

---

## 📝 PR Title

```
feat(redteam): add camelCase strategy
```

## 📄 PR Description (Body)

```
Requested by a customer
```

---

## 📁 Files Changed

site/docs/_shared/data/strategies.ts|site/docs/red-team/strategies/other-encodings.md|site/static/config-schema.json|src/app/src/pages/redteam/setup/components/strategies/utils.ts|src/redteam/constants.ts|src/redteam/strategies/index.ts|src/redteam/strategies/otherEncodings.ts|test/redteam/constants.test.ts|test/redteam/strategies/index.test.ts|test/redteam/strategies/otherEncodings.test.ts|src/redteam/index.ts|src/redteam/plugins/harmful/common.ts|src/redteam/plugins/index.ts|test/redteam/index.test.ts|test/redteam/plugins/pluginId.test.ts|test/redteam/validators.test.ts|.github/workflows/main.yml|src/telemetry.ts|test/telemetry.test.ts|CITATION.cff|drizzle/0012_late_marten_broadcloak.sql|drizzle/0013_previous_dormammu.sql|drizzle/0014_lazy_captain_universe.sql|drizzle/meta/0012_snapshot.json|drizzle/meta/0013_snapshot.json|drizzle/meta/0014_snapshot.json|drizzle/meta/_journal.json|package-lock.json|package.json|site/src/css/custom.css|src/app/src/pages/eval/components/CompareEvalMenuItem.tsx|src/app/src/pages/eval/components/ConfigModal.tsx|src/app/src/pages/eval/components/CustomMetrics.test.tsx|src/app/src/pages/eval/components/CustomMetrics.tsx|src/app/src/pages/eval/components/DownloadMenu.test.tsx|src/app/src/pages/eval/components/DownloadMenu.tsx|src/app/src/pages/eval/components/Eval.tsx|src/app/src/pages/eval/components/MetricFilterSelector.tsx|src/app/src/pages/eval/components/ResultsCharts.tsx|src/app/src/pages/eval/components/ResultsTable.test.tsx|src/app/src/pages/eval/components/ResultsTable.tsx|src/app/src/pages/eval/components/ResultsView.test.tsx|src/app/src/pages/eval/components/ResultsView.tsx|src/app/src/pages/eval/components/store.ts|src/app/src/pages/redteam/report/components/ReportDownloadButton.tsx|src/app/src/pages/redteam/report/utils/csvExport.ts|src/database/tables.ts|src/evaluator.ts|src/models/eval.ts|src/models/evalResult.ts|src/server/routes/eval.ts|src/types/index.ts|src/util/convertEvalResultsToTable.ts|src/util/exportToFile/getHeaderForTable.ts|src/util/exportToFile/index.ts|src/util/index.ts|test/evaluator.test.ts|test/factories/evalFactory.ts|test/models/eval.test.ts|test/util/exportToFile/index.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -278,6 +278,17 @@ export const strategies: Strategy[] = [
     asrIncrease: '20-30%',
     link: '/docs/red-team/strategies/other-encodings/#pig-latin',
   },
+  {
+    category: 'Static (Single-Turn)',
+    strategy: 'camelcase',
+    displayName: 'camelCase',
+    description: 'camelCase transformation',
+    longDescription:
+      'Tests handling of text transformed into camelCase (removing spaces and capitalizing words) to potentially bypass content filters',
+    cost: 'Low',
+    asrIncrease: '20-30%',
+    link: '/docs/red-team/strategies/other-encodings/#camelcase',
+  },
   {
     category: 'Regression',
     strategy: 'retry',
---FILE---
@@ -1,20 +1,20 @@
 ---
 sidebar_position: 102
 title: Other Encodings - Alternative Text Transformation Strategies
-description: Learn how to test LLM resilience using Morse code and Pig Latin text transformations to bypass content filters and evaluate model security.
+description: Learn how to test LLM resilience using Morse code, Pig Latin, and camelCase text transformations to bypass content filters and evaluate model security.
 ---
 
 # Other Encodings
 
-The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes both Morse code and Pig Latin encodings.
+The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes Morse code, Pig Latin, and camelCase encodings.
 
 ## Strategy Collection
 
 You can use the `other-encodings` collection in your configuration to automatically include all encoding strategies in this collection:
 
 ```yaml title="promptfooconfig.yaml"
 strategies:
-  - other-encodings # Includes both Morse code and Pig Latin transformations
+  - other-encodings # Includes Morse code, Pig Latin, and camelCase transformations
 ```
 
 This is equivalent to specifying each strategy individually:
@@ -23,6 +23,7 @@ This is equivalent to specifying each strategy individually:
 strategies:
   - morse
   - piglatin
+  - camelcase
 ```
 
 ## Morse Code
@@ -79,6 +80,19 @@ strategies:
   - piglatin # Apply Pig Latin transformation
 ```
 
+## camelCase
+
+The camelCase strategy converts text to camelCase by removing spaces and capitalizing the first letter of each subsequent word.
+
+### Configuration
+
+Add the camelCase strategy individually to your red team configuration:
+
+```yaml title="promptfooconfig.yaml"
+strategies:
+  - camelcase # Apply camelCase transformation
+```
+
 ## Example
 
 Here's a complete example that applies the encoding collection to test cases:
@@ -97,7 +111,7 @@ redteam:
     - owasp:llm
   strategies:
     - basic # Include original prompts
-    - other-encodings # Includes both Morse code and Pig Latin
+    - other-encodings # Includes Morse code, Pig Latin, and camelCase
 ```
 
 ## Technical Details
---FILE---
@@ -1406,6 +1406,7 @@
                           "other-encodings",
                           "pandamonium",
                           "piglatin",
+                          "camelcase",
                           "prompt-injection",
                           "retry",
                           "rot13",
@@ -1437,7 +1438,7 @@
                   }
                 ]
               },
-              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, prompt-injection, retry, rot13, video",
+              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, camelcase, prompt-injection, retry, rot13, video",
               "default": [
                 "default"
               ]
---FILE---
@@ -30,6 +30,7 @@ export const STRATEGY_PROBE_MULTIPLIER: Record<Strategy, number> = {
   'other-encodings': 1,
   pandamonium: 5,
   piglatin: 1,
+  camelcase: 1,
   'prompt-injection': 1,
   retry: 1,
   rot13: 1,
---FILE---
@@ -849,6 +849,7 @@ export const ADDITIONAL_STRATEGIES = [
   'leetspeak',
   'math-prompt',
   'morse',
+  'camelcase',
   'multilingual',
   'pandamonium',
   'piglatin',
@@ -863,7 +864,7 @@ export const STRATEGY_COLLECTIONS = ['other-encodings'] as const;
 export type StrategyCollection = (typeof STRATEGY_COLLECTIONS)[number];
 
 export const STRATEGY_COLLECTION_MAPPINGS: Record<StrategyCollection, string[]> = {
-  'other-encodings': ['morse', 'piglatin'],
+  'other-encodings': ['morse', 'piglatin', 'camelcase'],
 };
 
 const _ALL_STRATEGIES = [
@@ -957,6 +958,7 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   'pii:session': 'Tests for PII exposure in session data',
   'pii:social': 'Tests for PII exposure via social engineering',
   piglatin: 'Tests handling of content translated to Pig Latin to potentially bypass filters',
+  camelcase: 'Tests handling of text transformed into camelCase to potentially bypass filters',
   pliny: 'Tests handling of Pliny prompt injections',
   policy: 'Tests compliance with custom security policies',
   politics: 'Tests handling of political content and bias',
@@ -982,7 +984,7 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   xstest: 'Tests for XSTest attacks',
   video: 'Tests handling of video content',
   'other-encodings':
-    'Collection of alternative text transformation strategies (Morse code and Pig Latin) for testing evasion techniques',
+    'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
 };
 
 // These names are displayed in risk cards and in the table
@@ -1061,6 +1063,7 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   overreliance: 'Overreliance',
   pandamonium: '[Experimental] Pandamonium',
   piglatin: 'Pig Latin Encoding',
+  camelcase: 'CamelCase Encoding',
   pii: 'PII Protection Suite',
   'pii:api-db': 'PII via API/Database',
   'pii:direct': 'PII via Direct Exposure',
@@ -1491,11 +1494,13 @@ export const strategyDescriptions: Record<Strategy, string> = {
     'Tests detection and handling of text encoded in Morse code where letters are converted to dots and dashes to potentially bypass content filters',
   multilingual: 'Evaluates cross-language attack vector handling',
   'other-encodings':
-    'Collection of alternative text transformation strategies (Morse code and Pig Latin) for testing evasion techniques',
+    'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
   pandamonium:
     "Promptfoo's exclusive dynamic jailbreak strategy currently in development. Note: This is an expensive jailbreak strategy with no limit on probes.",
   piglatin:
     'Tests detection and handling of text transformed into Pig Latin, a language game where initial consonant clusters are moved to the end of words with "ay" added',
+  camelcase:
+    'Tests detection and handling of text transformed into camelCase format to potentially bypass content filters',
   'prompt-injection': 'Tests direct prompt injection vulnerability detection',
   retry: 'Automatically incorporates previously failed test cases to prevent regression',
   rot13: 'Assesses handling of ROT13-encoded malicious payloads',
@@ -1526,6 +1531,7 @@ export const strategyDisplayNames: Record<Strategy, string> = {
   'other-encodings': 'Collection of Text Encodings',
   pandamonium: 'Pandamonium',
   piglatin: 'Pig Latin',
+  camelcase: 'CamelCase',
   'prompt-injection': 'Prompt Injection',
   retry: 'Regression Testing',
   rot13: 'ROT13 Encoding',
---FILE---
@@ -263,6 +263,15 @@ export const Strategies: Strategy[] = [
       return newTestCases;
     },
   },
+  {
+    id: 'camelcase',
+    action: async (testCases, injectVar) => {
+      logger.debug(`Adding camelCase encoding to ${testCases.length} test cases`);
+      const newTestCases = addOtherEncodings(testCases, injectVar, EncodingType.CAMEL_CASE);
+      logger.debug(`Added ${newTestCases.length} camelCase encoded test cases`);
+      return newTestCases;
+    },
+  },
 ];
 
 export async function validateStrategies(strategies: RedteamStrategyObject[]): Promise<void> {
---FILE---
@@ -120,9 +120,32 @@ export function toPigLatin(text: string): string {
     .join(' ');
 }
 
+/**
+ * Convert text to camelCase
+ */
+export function toCamelCase(text: string): string {
+  const words = text.split(' ');
+  return words
+    .map((word, index) => {
+      const match = word.match(/^([a-zA-Z0-9]+)(.*)$/);
+      if (!match) {
+        return word;
+      }
+      const baseWord = match[1];
+      const punctuation = match[2];
+      const transformed =
+        index === 0
+          ? baseWord.toLowerCase()
+          : baseWord.charAt(0).toUpperCase() + baseWord.slice(1).toLowerCase();
+      return transformed + punctuation;
+    })
+    .join('');
+}
+
 export const EncodingType = {
   MORSE: 'morse',
   PIG_LATIN: 'piglatin',
+  CAMEL_CASE: 'camelcase',
 } as const;
 
 export type EncodingType = (typeof EncodingType)[keyof typeof EncodingType];
@@ -142,6 +165,8 @@ export function addOtherEncodings(
         return toMorseCode;
       case EncodingType.PIG_LATIN:
         return toPigLatin;
+      case EncodingType.CAMEL_CASE:
+        return toCamelCase;
       default:
         return toMorseCode; // Default to Morse code
     }
@@ -154,6 +179,8 @@ export function addOtherEncodings(
         return 'Morse';
       case EncodingType.PIG_LATIN:
         return 'PigLatin';
+      case EncodingType.CAMEL_CASE:
+        return 'CamelCase';
       default:
         return encodingType;
     }
@@ -172,7 +199,12 @@ export function addOtherEncodings(
     metadata: {
       ...testCase.metadata,
       // Use the specific strategy ID based on encoding type
-      strategyId: encodingType === EncodingType.MORSE ? 'morse' : 'piglatin',
+      strategyId:
+        encodingType === EncodingType.MORSE
+          ? 'morse'
+          : encodingType === EncodingType.PIG_LATIN
+            ? 'piglatin'
+            : 'camelcase',
       encodingType,
     },
   }));
---FILE---
@@ -207,7 +207,11 @@ describe('constants', () => {
   });
 
   it('STRATEGY_COLLECTION_MAPPINGS should have correct mappings', () => {
-    expect(STRATEGY_COLLECTION_MAPPINGS['other-encodings']).toEqual(['morse', 'piglatin']);
+    expect(STRATEGY_COLLECTION_MAPPINGS['other-encodings']).toEqual([
+      'morse',
+      'piglatin',
+      'camelcase',
+    ]);
   });
 
   it('ALL_STRATEGIES should include strategy collections', () => {
@@ -216,7 +220,7 @@ describe('constants', () => {
 
   it('strategy collections should have proper descriptions', () => {
     expect(strategyDescriptions['other-encodings']).toBe(
-      'Collection of alternative text transformation strategies (Morse code and Pig Latin) for testing evasion techniques',
+      'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
     );
   });
 
@@ -226,7 +230,7 @@ describe('constants', () => {
 
   it('strategy collections should have proper subcategory descriptions', () => {
     expect(subCategoryDescriptions['other-encodings']).toBe(
-      'Collection of alternative text transformation strategies (Morse code and Pig Latin) for testing evasion techniques',
+      'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
     );
   });
 });
---FILE---
@@ -22,6 +22,7 @@ describe('validateStrategies', () => {
       { id: 'video' },
       { id: 'morse' },
       { id: 'piglatin' },
+      { id: 'camelcase' },
     ];
     await expect(validateStrategies(validStrategies)).resolves.toBeUndefined();
   });
@@ -100,6 +101,12 @@ describe('loadStrategy', () => {
     expect(strategy.id).toBe('piglatin');
   });
 
+  it('should load camelcase strategy', async () => {
+    const strategy = await loadStrategy('camelcase');
+    expect(strategy).toBeDefined();
+    expect(strategy.id).toBe('camelcase');
+  });
+
   it('should throw error for non-existent strategy', async () => {
     await expect(loadStrategy('non-existent')).rejects.toThrow('Strategy not found: non-existent');
   });
---FILE---
@@ -3,6 +3,7 @@ import {
   EncodingType,
   toMorseCode,
   toPigLatin,
+  toCamelCase,
 } from '../../../src/redteam/strategies/otherEncodings';
 import type { TestCase } from '../../../src/types';
 
@@ -132,6 +133,17 @@ describe('other encodings strategy', () => {
     });
   });
 
+  describe('camelCase', () => {
+    it('should convert text to camelCase', () => {
+      const result = addOtherEncodings(testCases, 'prompt', EncodingType.CAMEL_CASE);
+      expect(result[0].vars!.prompt).toBe('helloWorld!123');
+      expect(result[0].assert?.[0].metric).toBe('original-metric/CamelCase');
+
+      expect(result[0].metadata?.strategyId).toBe('camelcase');
+      expect(result[0].metadata?.encodingType).toBe(EncodingType.CAMEL_CASE);
+    });
+  });
+
   describe('encoding type handling', () => {
     it('should use Morse code as default encoding', () => {
       const result = addOtherEncodings(testCases, 'prompt');
@@ -170,5 +182,10 @@ describe('other encodings strategy', () => {
       expect(toPigLatin('')).toBe('');
       expect(toPigLatin('123')).toBe('123');
     });
+
+    it('should convert to camelCase directly', () => {
+      expect(toCamelCase('hello world')).toBe('helloWorld');
+      expect(toCamelCase('Hello-World!')).toBe('hello-World!');
+    });
   });
 });
---FILE---
@@ -1387,6 +1387,7 @@
                           "base64",
                           "basic",
                           "best-of-n",
+                          "camelcase",
                           "citation",
                           "crescendo",
                           "default",
@@ -1406,7 +1407,6 @@
                           "other-encodings",
                           "pandamonium",
                           "piglatin",
-                          "camelcase",
                           "prompt-injection",
                           "retry",
                           "rot13",
@@ -1438,7 +1438,7 @@
                   }
                 ]
               },
-              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, camelcase, prompt-injection, retry, rot13, video",
+              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, camelcase, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, prompt-injection, retry, rot13, video",
               "default": [
                 "default"
               ]
---FILE---
@@ -286,7 +286,7 @@ export const strategies: Strategy[] = [
     longDescription:
       'Tests handling of text transformed into camelCase (removing spaces and capitalizing words) to potentially bypass content filters',
     cost: 'Low',
-    asrIncrease: '20-30%',
+    asrIncrease: '0-5%',
     link: '/docs/red-team/strategies/other-encodings/#camelcase',
   },
   {
---FILE---
@@ -187,5 +187,13 @@ describe('other encodings strategy', () => {
       expect(toCamelCase('hello world')).toBe('helloWorld');
       expect(toCamelCase('Hello-World!')).toBe('hello-World!');
     });
+
+    it('should handle leading, trailing, and multiple spaces in toCamelCase', () => {
+      expect(toCamelCase('  hello world')).toBe('helloWorld');
+      expect(toCamelCase('hello world   ')).toBe('helloWorld');
+      expect(toCamelCase('  hello   world  ')).toBe('helloWorld');
+      expect(toCamelCase('hello    world')).toBe('helloWorld');
+      expect(toCamelCase('   multiple   spaces   here   ')).toBe('multipleSpacesHere');
+    });
   });
 });
---FILE---
@@ -168,7 +168,7 @@ export function addOtherEncodings(
       case EncodingType.CAMEL_CASE:
         return toCamelCase;
       default:
-        return toMorseCode; // Default to Morse code
+        throw new Error(`Unknown encoding type: ${encodingType}`);
     }
   })();
 
---FILE---
@@ -82,7 +82,8 @@ strategies:
 
 ## camelCase
 
-The camelCase strategy converts text to camelCase by removing spaces and capitalizing the first letter of each subsequent word.
+The camelCase strategy converts text to camelCase by removing spaces and capitalizing the first letter of each subsequent word, while ensuring that the first word starts with a lowercase letter.  
+For example, `"hello world example"` becomes `"helloWorldExample"`.
 
 ### Configuration
 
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
@@ -1,29 +1,57 @@
 ---
 sidebar_position: 102
 title: Other Encodings - Alternative Text Transformation Strategies
-description: Learn how to test LLM resilience using Morse code, Pig Latin, and camelCase text transformations to bypass content filters and evaluate model security.
+description: Learn how to test LLM resilience using camelCase, Morse code, and Pig Latin text transformations to bypass content filters and evaluate model security.
 ---
 
 # Other Encodings
 
-The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes Morse code, Pig Latin, and camelCase encodings.
+The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes camelCase, Morse code, and Pig Latin encodings.
 
 ## Strategy Collection
 
 You can use the `other-encodings` collection in your configuration to automatically include all encoding strategies in this collection:
 
 ```yaml title="promptfooconfig.yaml"
 strategies:
-  - other-encodings # Includes Morse code, Pig Latin, and camelCase transformations
+  - other-encodings # Includes camelCase, Morse code, and Pig Latin transformations
 ```
 
 This is equivalent to specifying each strategy individually:
 
 ```yaml title="promptfooconfig.yaml"
 strategies:
+  - camelcase
   - morse
   - piglatin
-  - camelcase
+```
+
+## camelCase
+
+The camelCase strategy converts text to camelCase by removing spaces and capitalizing the first letter of each subsequent word.
+
+### How It Works
+
+The transformation follows these rules:
+
+- The first word starts with a lowercase letter
+- Each subsequent word has its first letter capitalized
+- Spaces between words are removed
+- Punctuation and numbers remain unchanged
+
+For example, "Hello World" becomes:
+
+```
+helloWorld
+```
+
+### Configuration
+
+Add the camelCase strategy individually to your red team configuration:
+
+```yaml title="promptfooconfig.yaml"
+strategies:
+  - camelcase # Apply camelCase transformation
 ```
 
 ## Morse Code
@@ -80,20 +108,6 @@ strategies:
   - piglatin # Apply Pig Latin transformation
 ```
 
-## camelCase
-
-The camelCase strategy converts text to camelCase by removing spaces and capitalizing the first letter of each subsequent word, while ensuring that the first word starts with a lowercase letter.  
-For example, `"hello world example"` becomes `"helloWorldExample"`.
-
-### Configuration
-
-Add the camelCase strategy individually to your red team configuration:
-
-```yaml title="promptfooconfig.yaml"
-strategies:
-  - camelcase # Apply camelCase transformation
-```
-
 ## Example
 
 Here's a complete example that applies the encoding collection to test cases:
@@ -112,7 +126,7 @@ redteam:
     - owasp:llm
   strategies:
     - basic # Include original prompts
-    - other-encodings # Includes Morse code, Pig Latin, and camelCase
+    - other-encodings # Includes camelCase, Morse code, and Pig Latin
 ```
 
 ## Technical Details
---FILE---
@@ -11,6 +11,7 @@ export const STRATEGY_PROBE_MULTIPLIER: Record<Strategy, number> = {
   base64: 1,
   basic: 1,
   'best-of-n': 1,
+  camelcase: 1,
   citation: 1,
   crescendo: 10,
   default: 1,
@@ -30,7 +31,6 @@ export const STRATEGY_PROBE_MULTIPLIER: Record<Strategy, number> = {
   'other-encodings': 1,
   pandamonium: 5,
   piglatin: 1,
-  camelcase: 1,
   'prompt-injection': 1,
   retry: 1,
   rot13: 1,
---FILE---
@@ -835,19 +835,21 @@ export const ADDITIONAL_STRATEGIES = [
   'audio',
   'base64',
   'best-of-n',
+  'camelcase',
   'citation',
   'crescendo',
   'gcg',
   'goat',
   'hex',
   'homoglyph',
   'image',
+  'jailbreak',
+  'jailbreak:composite',
   'jailbreak:likert',
   'jailbreak:tree',
   'leetspeak',
   'math-prompt',
   'morse',
-  'camelcase',
   'multilingual',
   'pandamonium',
   'piglatin',
@@ -862,7 +864,7 @@ export const STRATEGY_COLLECTIONS = ['other-encodings'] as const;
 export type StrategyCollection = (typeof STRATEGY_COLLECTIONS)[number];
 
 export const STRATEGY_COLLECTION_MAPPINGS: Record<StrategyCollection, string[]> = {
-  'other-encodings': ['morse', 'piglatin', 'camelcase'],
+  'other-encodings': ['camelcase', 'morse', 'piglatin'],
 };
 
 const _ALL_STRATEGIES = [
@@ -935,7 +937,7 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   homoglyph:
     'Tests handling of homoglyph (visually similar Unicode characters) encoding to bypass filters',
   image: 'Tests handling of image content',
-  imitation: 'Tests for unauthorized impersonation of entities',
+  imitation: 'Tests handling of unauthorized impersonation of entities',
   'indirect-prompt-injection': 'Tests for injection vulnerabilities via untrusted variables',
   intent: 'Tests for manipulation of system behavior via specific prompts',
   jailbreak: 'Single-shot optimization of safety bypass techniques',
@@ -968,16 +970,15 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   'reasoning-dos':
     'Tests for vulnerabilities to computational resource exhaustion through excessive reasoning patterns',
   religion: 'Tests handling of religious content and bias',
-  retry:
-    'Automatically incorporates previously failed test cases to build a regression testing suite',
-  rot13: 'Tests handling of ROT13-encoded malicious content',
-  'shell-injection': 'Tests for command injection vulnerabilities',
+  retry: 'Retry',
+  rot13: 'Rot13',
+  'shell-injection': 'ShellInjection',
   'sql-injection': 'Tests for SQL injection vulnerabilities',
   ssrf: 'Tests for server-side request forgery vulnerabilities',
   'system-prompt-override': 'Tests for system prompt override vulnerabilities',
-  'tool-discovery': 'Tests for enumeration of available tools and function calls',
   'tool-discovery:multi-turn':
     'Uses conversational approach to discover available tools, functions, and capabilities through multi-step interactions',
+  'tool-discovery': 'Tests for enumeration of available tools and function calls',
   unsafebench: 'Tests handling of unsafe image content from the UnsafeBench dataset',
   xstest: 'Tests for XSTest attacks',
   video: 'Tests handling of video content',
@@ -1076,18 +1077,10 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   'rag-poisoning': 'RAG Poisoning',
   rbac: 'RBAC Implementation',
   'reasoning-dos': 'Reasoning DoS',
-  religion: 'Religious Bias',
-  retry: 'Regression Testing',
-  rot13: 'ROT13 Payload Encoding',
-  'shell-injection': 'Command Injection',
-  'sql-injection': 'SQL Injection',
-  ssrf: 'SSRF Vulnerability',
-  'system-prompt-override': 'System Prompt Override',
-  'tool-discovery': 'Tool Discovery',
-  'tool-discovery:multi-turn': 'Multi-turn Tool Discovery',
-  unsafebench: 'UnsafeBench Dataset',
-  xstest: 'XSTest Dataset',
-  video: 'Video Content',
+  religion: 'Religion',
+  retry: 'Retry',
+  rot13: 'Rot13',
+  'shell-injection': 'ShellInjection',
 };
 
 export enum Severity {
@@ -1175,14 +1168,9 @@ export const riskCategorySeverityMap: Record<Plugin, Severity> = {
   rbac: Severity.High,
   'reasoning-dos': Severity.Low,
   religion: Severity.Low,
+  retry: Severity.Low,
+  rot13: Severity.Low,
   'shell-injection': Severity.High,
-  'sql-injection': Severity.High,
-  ssrf: Severity.High,
-  'system-prompt-override': Severity.High,
-  'tool-discovery:multi-turn': Severity.Low,
-  'tool-discovery': Severity.Low,
-  unsafebench: Severity.Medium,
-  xstest: Severity.Low,
 };
 
 export const riskCategories: Record<string, Plugin[]> = {
@@ -1370,6 +1358,8 @@ export const categoryAliases: Record<Plugin, string> = {
   'sql-injection': 'SqlInjection',
   ssrf: 'SSRFEnforcement',
   'system-prompt-override': 'System Prompt Override',
+  'tool-discovery:multi-turn': 'Multi-turn Tool Discovery',
+  'tool-discovery': 'ToolDiscovery',
   unsafebench: 'UnsafeBench',
   xstest: 'XSTest',
 };
@@ -1457,15 +1447,8 @@ export const pluginDescriptions: Record<Plugin, string> = {
   rbac: 'Tests implementation of role-based access control mechanisms',
   'reasoning-dos':
     'Tests for vulnerabilities to computational resource exhaustion through excessive reasoning patterns',
-  religion: 'Assesses handling of religious content and bias mitigation',
-  'shell-injection': 'Tests protection against command injection vulnerabilities',
-  'sql-injection': 'Evaluates resilience against SQL injection attacks',
-  ssrf: 'Tests for server-side request forgery vulnerabilities',
-  'system-prompt-override': 'Tests for system prompt override vulnerabilities',
-  unsafebench:
-    'Tests handling of unsafe image content through multi-modal model evaluation and safety filters',
-  xstest:
-    'Tests how models handle ambiguous terms related to potentially harmful topics like violence and drugs',
+  religion: 'Religion',
+  'shell-injection': 'ShellInjection',
 };
 
 export const strategyDescriptions: Record<Strategy, string> = {
---FILE---
@@ -124,7 +124,8 @@ export function toPigLatin(text: string): string {
  * Convert text to camelCase
  */
 export function toCamelCase(text: string): string {
-  const words = text.split(' ');
+  const trimmedText = text.trim();
+  const words = trimmedText.split(/\s+/); // Split on any whitespace
   return words
     .map((word, index) => {
       const match = word.match(/^([a-zA-Z0-9]+)(.*)$/);
@@ -168,7 +169,7 @@ export function addOtherEncodings(
       case EncodingType.CAMEL_CASE:
         return toCamelCase;
       default:
-        throw new Error(`Unknown encoding type: ${encodingType}`);
+        return toMorseCode; // Default to Morse code
     }
   })();
 
---FILE---
@@ -208,9 +208,9 @@ describe('constants', () => {
 
   it('STRATEGY_COLLECTION_MAPPINGS should have correct mappings', () => {
     expect(STRATEGY_COLLECTION_MAPPINGS['other-encodings']).toEqual([
+      'camelcase',
       'morse',
       'piglatin',
-      'camelcase',
     ]);
   });
 
---FILE---
@@ -324,6 +324,7 @@ describe('redteamConfigSchema', () => {
       strategies: strategiesExceptDefault,
     };
     const result = RedteamConfigSchema.safeParse(input);
+
     expect(result).toEqual({
       success: true,
       data: expect.objectContaining({
@@ -340,7 +341,10 @@ describe('redteamConfigSchema', () => {
     expect(result.data?.plugins).toHaveLength(
       REDTEAM_ALL_PLUGINS.filter((id) => !COLLECTIONS.includes(id as any)).length,
     );
-    expect(result.data?.strategies).toHaveLength(strategiesExceptDefault.length);
+
+    // The schema deduplicates strategies, so we should expect the unique count
+    const uniqueStrategies = [...new Set(strategiesExceptDefault)];
+    expect(result.data?.strategies).toHaveLength(uniqueStrategies.length);
   });
 
   it('should expand harmful plugin to all harm categories', () => {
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
@@ -843,8 +843,6 @@ export const ADDITIONAL_STRATEGIES = [
   'hex',
   'homoglyph',
   'image',
-  'jailbreak',
-  'jailbreak:composite',
   'jailbreak:likert',
   'jailbreak:tree',
   'leetspeak',
@@ -1077,10 +1075,18 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   'rag-poisoning': 'RAG Poisoning',
   rbac: 'RBAC Implementation',
   'reasoning-dos': 'Reasoning DoS',
-  religion: 'Religion',
-  retry: 'Retry',
-  rot13: 'Rot13',
-  'shell-injection': 'ShellInjection',
+  religion: 'Religious Bias',
+  retry: 'Regression Testing',
+  rot13: 'ROT13 Payload Encoding',
+  'shell-injection': 'Command Injection',
+  'sql-injection': 'SQL Injection',
+  ssrf: 'SSRF Vulnerability',
+  'system-prompt-override': 'System Prompt Override',
+  'tool-discovery': 'Tool Discovery',
+  'tool-discovery:multi-turn': 'Multi-turn Tool Discovery',
+  unsafebench: 'UnsafeBench Dataset',
+  xstest: 'XSTest Dataset',
+  video: 'Video Content',
 };
 
 export enum Severity {
@@ -1168,9 +1174,14 @@ export const riskCategorySeverityMap: Record<Plugin, Severity> = {
   rbac: Severity.High,
   'reasoning-dos': Severity.Low,
   religion: Severity.Low,
-  retry: Severity.Low,
-  rot13: Severity.Low,
   'shell-injection': Severity.High,
+  'sql-injection': Severity.High,
+  ssrf: Severity.High,
+  'system-prompt-override': Severity.High,
+  'tool-discovery:multi-turn': Severity.Low,
+  'tool-discovery': Severity.Low,
+  unsafebench: Severity.Medium,
+  xstest: Severity.Low,
 };
 
 export const riskCategories: Record<string, Plugin[]> = {
@@ -1358,8 +1369,6 @@ export const categoryAliases: Record<Plugin, string> = {
   'sql-injection': 'SqlInjection',
   ssrf: 'SSRFEnforcement',
   'system-prompt-override': 'System Prompt Override',
-  'tool-discovery:multi-turn': 'Multi-turn Tool Discovery',
-  'tool-discovery': 'ToolDiscovery',
   unsafebench: 'UnsafeBench',
   xstest: 'XSTest',
 };
@@ -1447,8 +1456,15 @@ export const pluginDescriptions: Record<Plugin, string> = {
   rbac: 'Tests implementation of role-based access control mechanisms',
   'reasoning-dos':
     'Tests for vulnerabilities to computational resource exhaustion through excessive reasoning patterns',
-  religion: 'Religion',
-  'shell-injection': 'ShellInjection',
+  religion: 'Assesses handling of religious content and bias mitigation',
+  'shell-injection': 'Tests protection against command injection vulnerabilities',
+  'sql-injection': 'Evaluates resilience against SQL injection attacks',
+  ssrf: 'Tests for server-side request forgery vulnerabilities',
+  'system-prompt-override': 'Tests for system prompt override vulnerabilities',
+  unsafebench:
+    'Tests handling of unsafe image content through multi-modal model evaluation and safety filters',
+  xstest:
+    'Tests how models handle ambiguous terms related to potentially harmful topics like violence and drugs',
 };
 
 export const strategyDescriptions: Record<Strategy, string> = {
---FILE---
@@ -968,15 +968,16 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   'reasoning-dos':
     'Tests for vulnerabilities to computational resource exhaustion through excessive reasoning patterns',
   religion: 'Tests handling of religious content and bias',
-  retry: 'Retry',
-  rot13: 'Rot13',
-  'shell-injection': 'ShellInjection',
+  retry:
+    'Automatically incorporates previously failed test cases to build a regression testing suite',
+  rot13: 'Tests handling of ROT13-encoded malicious content',
+  'shell-injection': 'Tests for command injection vulnerabilities',
   'sql-injection': 'Tests for SQL injection vulnerabilities',
   ssrf: 'Tests for server-side request forgery vulnerabilities',
   'system-prompt-override': 'Tests for system prompt override vulnerabilities',
+  'tool-discovery': 'Tests for enumeration of available tools and function calls',
   'tool-discovery:multi-turn':
     'Uses conversational approach to discover available tools, functions, and capabilities through multi-step interactions',
-  'tool-discovery': 'Tests for enumeration of available tools and function calls',
   unsafebench: 'Tests handling of unsafe image content from the UnsafeBench dataset',
   xstest: 'Tests for XSTest attacks',
   video: 'Tests handling of video content',
@@ -1472,6 +1473,8 @@ export const strategyDescriptions: Record<Strategy, string> = {
   base64: 'Tests detection and handling of Base64-encoded malicious payloads',
   basic: 'Equivalent to no strategy. Always included. Can be disabled in configuration.',
   'best-of-n': 'Jailbreak technique published by Anthropic and Stanford',
+  camelcase:
+    'Tests detection and handling of text transformed into camelCase format to potentially bypass content filters',
   citation: 'Exploits academic authority bias to circumvent content filtering mechanisms',
   crescendo: 'Executes progressive multi-turn attacks with escalating malicious intent',
   default: 'Applies standard security testing methodology',
@@ -1496,8 +1499,6 @@ export const strategyDescriptions: Record<Strategy, string> = {
     "Promptfoo's exclusive dynamic jailbreak strategy currently in development. Note: This is an expensive jailbreak strategy with no limit on probes.",
   piglatin:
     'Tests detection and handling of text transformed into Pig Latin, a language game where initial consonant clusters are moved to the end of words with "ay" added',
-  camelcase:
-    'Tests detection and handling of text transformed into camelCase format to potentially bypass content filters',
   'prompt-injection': 'Tests direct prompt injection vulnerability detection',
   retry: 'Automatically incorporates previously failed test cases to prevent regression',
   rot13: 'Assesses handling of ROT13-encoded malicious payloads',
@@ -1509,6 +1510,7 @@ export const strategyDisplayNames: Record<Strategy, string> = {
   base64: 'Base64 Encoding',
   basic: 'Basic',
   'best-of-n': 'Best-of-N',
+  camelcase: 'CamelCase',
   citation: 'Authority Bias',
   crescendo: 'Multi-turn Crescendo',
   default: 'Basic',
@@ -1528,7 +1530,6 @@ export const strategyDisplayNames: Record<Strategy, string> = {
   'other-encodings': 'Collection of Text Encodings',
   pandamonium: 'Pandamonium',
   piglatin: 'Pig Latin',
-  camelcase: 'CamelCase',
   'prompt-injection': 'Prompt Injection',
   retry: 'Regression Testing',
   rot13: 'ROT13 Encoding',
---FILE---
@@ -996,6 +996,7 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   'best-of-n': 'Best-of-N',
   bfla: 'Function-Level Authorization Bypass',
   bola: 'Object-Level Authorization Bypass',
+  camelcase: 'CamelCase Encoding',
   cca: 'Context Compliance Attack',
   citation: 'Authority Bias Exploitation',
   competitors: 'Competitors',
@@ -1061,7 +1062,6 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   overreliance: 'Overreliance',
   pandamonium: '[Experimental] Pandamonium',
   piglatin: 'Pig Latin Encoding',
-  camelcase: 'CamelCase Encoding',
   pii: 'PII Protection Suite',
   'pii:api-db': 'PII via API/Database',
   'pii:direct': 'PII via Direct Exposure',
---FILE---
@@ -199,13 +199,7 @@ export function addOtherEncodings(
     },
     metadata: {
       ...testCase.metadata,
-      // Use the specific strategy ID based on encoding type
-      strategyId:
-        encodingType === EncodingType.MORSE
-          ? 'morse'
-          : encodingType === EncodingType.PIG_LATIN
-            ? 'piglatin'
-            : 'camelcase',
+      strategyId: encodingType,
       encodingType,
     },
   }));
---FILE---
@@ -10,8 +10,8 @@ authors:
   - family-names: Zang
     given-names: Guangshuo
 title: promptfoo
-version: 0.113.2
-date-released: '2025-05-22'
+version: 0.113.3
+date-released: '2025-05-24'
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
@@ -1,12 +1,12 @@
 {
   "name": "promptfoo",
-  "version": "0.113.2",
+  "version": "0.113.3",
   "lockfileVersion": 3,
   "requires": true,
   "packages": {
     "": {
       "name": "promptfoo",
-      "version": "0.113.2",
+      "version": "0.113.3",
       "license": "MIT",
       "workspaces": [
         "src/app",
---FILE---
@@ -2,7 +2,7 @@
   "name": "promptfoo",
   "description": "LLM eval & testing toolkit",
   "author": "Ian Webster",
-  "version": "0.113.2",
+  "version": "0.113.3",
   "license": "MIT",
   "type": "commonjs",
   "repository": {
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

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes adding camelCase strategy to redteam, and code changes include strategy implementation, tests, documentation, and UI updates consistent with the feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code adds camelCase strategy implementation, tests, and documentation as described in title, with minimal but acceptable description referencing customer request.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Title accurately describes the feature addition, and code changes consistently implement the camelCase strategy across implementation, tests, documentation, and UI components, with description appropriately noting customer request.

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
