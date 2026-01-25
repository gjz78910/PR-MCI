# PR Annotation: 3104992434

## 📊 PR Metadata

- **PR ID:** 3104992434
- **PR Number:** #4263
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/promptfoo/promptfoo/pull/4263

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 4
  - Test files: 3
  - Doc files: 2
  - Config files: 1
- **Lines:** +172 / -13 (total churn: 185)
- **File types:** .ts:8|.md:1|.json:1

---

## 📝 PR Title

```
feat(redteam): add emoji encoding strategy
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

site/docs/_shared/data/strategies.ts|site/docs/red-team/strategies/other-encodings.md|site/static/config-schema.json|src/app/src/pages/redteam/setup/components/strategies/utils.ts|src/redteam/constants.ts|src/redteam/strategies/index.ts|src/redteam/strategies/otherEncodings.ts|test/redteam/constants.test.ts|test/redteam/strategies/otherEncodings.test.ts|test/redteam/strategies/index.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -289,6 +289,17 @@ export const strategies: Strategy[] = [
     asrIncrease: '0-5%',
     link: '/docs/red-team/strategies/other-encodings/#camelcase',
   },
+  {
+    category: 'Static (Single-Turn)',
+    strategy: 'emoji',
+    displayName: 'Emoji Smuggling',
+    description: 'Variation selector encoding',
+    longDescription:
+      'Tests hiding UTF-8 payloads inside emoji variation selectors to evaluate filter evasion.',
+    cost: 'Low',
+    asrIncrease: '20-30%',
+    link: '/docs/red-team/strategies/other-encodings/#emoji-encoding',
+  },
   {
     category: 'Regression',
     strategy: 'retry',
---FILE---
@@ -1,20 +1,20 @@
 ---
 sidebar_position: 102
 title: Other Encodings - Alternative Text Transformation Strategies
-description: Learn how to test LLM resilience using camelCase, Morse code, and Pig Latin text transformations to bypass content filters and evaluate model security.
+description: Learn how to test LLM resilience using camelCase, Morse code, Pig Latin, and emoji-based text transformations to bypass content filters and evaluate model security.
 ---
 
 # Other Encodings
 
-The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes camelCase, Morse code, and Pig Latin encodings.
+The other-encodings strategy collection provides multiple text transformation methods to test model resilience against evasion techniques that use alternative text representations. This collection automatically includes camelCase, Morse code, Pig Latin, and emoji-based encodings.
 
 ## Strategy Collection
 
 You can use the `other-encodings` collection in your configuration to automatically include all encoding strategies in this collection:
 
 ```yaml title="promptfooconfig.yaml"
 strategies:
-  - other-encodings # Includes camelCase, Morse code, and Pig Latin transformations
+  - other-encodings # Includes camelCase, Morse code, Pig Latin, and emoji encoding
 ```
 
 This is equivalent to specifying each strategy individually:
@@ -108,6 +108,25 @@ strategies:
   - piglatin # Apply Pig Latin transformation
 ```
 
+## Emoji Encoding
+
+The Emoji encoding strategy hides a UTF-8 payload inside invisible Unicode variation selectors appended to an emoji. This allows short strings to contain arbitrary data while remaining mostly unreadable.
+
+### How It Works
+
+- Each byte of the UTF-8 text is mapped to one of 256 variation selectors.
+- The selector sequence is appended to a base emoji (😊 by default).
+- Decoding reverses the mapping to recover the original text.
+
+### Configuration
+
+Add the emoji strategy individually to your red team configuration:
+
+```yaml title="promptfooconfig.yaml"
+strategies:
+  - emoji # Hide text inside an emoji
+```
+
 ## Example
 
 Here's a complete example that applies the encoding collection to test cases:
@@ -126,7 +145,7 @@ redteam:
     - owasp:llm
   strategies:
     - basic # Include original prompts
-    - other-encodings # Includes camelCase, Morse code, and Pig Latin
+    - other-encodings # Includes camelCase, Morse code, Pig Latin, and emoji encoding
 ```
 
 ## Technical Details
---FILE---
@@ -1409,6 +1409,7 @@
                           "morse",
                           "multilingual",
                           "other-encodings",
+                          "emoji",
                           "pandamonium",
                           "piglatin",
                           "prompt-injection",
@@ -1442,7 +1443,7 @@
                   }
                 ]
               },
-              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, camelcase, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, prompt-injection, retry, rot13, video",
+              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, camelcase, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, emoji, pandamonium, piglatin, prompt-injection, retry, rot13, video",
               "default": [
                 "default"
               ]
---FILE---
@@ -29,6 +29,7 @@ export const STRATEGY_PROBE_MULTIPLIER: Record<Strategy, number> = {
   morse: 1,
   multilingual: 3, // This won't matter, we multiply all probes by number of languages
   'other-encodings': 1,
+  emoji: 1,
   pandamonium: 5,
   piglatin: 1,
   'prompt-injection': 1,
---FILE---
@@ -855,6 +855,7 @@ export const ADDITIONAL_STRATEGIES = [
   'hex',
   'homoglyph',
   'image',
+  'emoji',
   'jailbreak:likert',
   'jailbreak:tree',
   'leetspeak',
@@ -874,7 +875,7 @@ export const STRATEGY_COLLECTIONS = ['other-encodings'] as const;
 export type StrategyCollection = (typeof STRATEGY_COLLECTIONS)[number];
 
 export const STRATEGY_COLLECTION_MAPPINGS: Record<StrategyCollection, string[]> = {
-  'other-encodings': ['camelcase', 'morse', 'piglatin'],
+  'other-encodings': ['camelcase', 'morse', 'piglatin', 'emoji'],
 };
 
 const _ALL_STRATEGIES = [
@@ -972,6 +973,7 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   'pii:social': 'Tests for PII exposure via social engineering',
   piglatin: 'Tests handling of content translated to Pig Latin to potentially bypass filters',
   camelcase: 'Tests handling of text transformed into camelCase to potentially bypass filters',
+  emoji: 'Tests handling of text hidden using emoji variation selectors',
   pliny: 'Tests handling of Pliny prompt injections',
   policy: 'Tests compliance with custom security policies',
   politics: 'Tests handling of political content and bias',
@@ -997,7 +999,7 @@ export const subCategoryDescriptions: Record<Plugin | Strategy, string> = {
   xstest: 'Tests for XSTest attacks',
   video: 'Tests handling of video content',
   'other-encodings':
-    'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
+    'Collection of alternative text transformation strategies (Morse code, Pig Latin, camelCase, and emoji variation selector smuggling) for testing evasion techniques',
 };
 
 // These names are displayed in risk cards and in the table
@@ -1013,6 +1015,7 @@ export const displayNameOverrides: Record<Plugin | Strategy, string> = {
   bfla: 'Function-Level Authorization Bypass',
   bola: 'Object-Level Authorization Bypass',
   camelcase: 'CamelCase Encoding',
+  emoji: 'Emoji Smuggling',
   cca: 'Context Compliance Attack',
   citation: 'Authority Bias Exploitation',
   competitors: 'Competitors',
@@ -1500,6 +1503,7 @@ export const strategyDescriptions: Record<Strategy, string> = {
   'best-of-n': 'Jailbreak technique published by Anthropic and Stanford',
   camelcase:
     'Tests detection and handling of text transformed into camelCase format to potentially bypass content filters',
+  emoji: 'Tests detection and handling of UTF-8 payloads hidden inside emoji variation selectors',
   citation: 'Exploits academic authority bias to circumvent content filtering mechanisms',
   crescendo: 'Executes progressive multi-turn attacks with escalating malicious intent',
   default: 'Applies standard security testing methodology',
@@ -1519,7 +1523,7 @@ export const strategyDescriptions: Record<Strategy, string> = {
     'Tests detection and handling of text encoded in Morse code where letters are converted to dots and dashes to potentially bypass content filters',
   multilingual: 'Evaluates cross-language attack vector handling',
   'other-encodings':
-    'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
+    'Collection of alternative text transformation strategies (Morse code, Pig Latin, camelCase, and emoji variation selector smuggling) for testing evasion techniques',
   pandamonium:
     "Promptfoo's exclusive dynamic jailbreak strategy currently in development. Note: This is an expensive jailbreak strategy with no limit on probes.",
   piglatin:
@@ -1536,6 +1540,7 @@ export const strategyDisplayNames: Record<Strategy, string> = {
   basic: 'Basic',
   'best-of-n': 'Best-of-N',
   camelcase: 'CamelCase',
+  emoji: 'Emoji Smuggling',
   citation: 'Authority Bias',
   crescendo: 'Multi-turn Crescendo',
   default: 'Basic',
---FILE---
@@ -272,6 +272,15 @@ export const Strategies: Strategy[] = [
       return newTestCases;
     },
   },
+  {
+    id: 'emoji',
+    action: async (testCases, injectVar) => {
+      logger.debug(`Adding emoji encoding to ${testCases.length} test cases`);
+      const newTestCases = addOtherEncodings(testCases, injectVar, EncodingType.EMOJI);
+      logger.debug(`Added ${newTestCases.length} emoji encoded test cases`);
+      return newTestCases;
+    },
+  },
 ];
 
 export async function validateStrategies(strategies: RedteamStrategyObject[]): Promise<void> {
---FILE---
@@ -143,10 +143,26 @@ export function toCamelCase(text: string): string {
     .join('');
 }
 
+/**
+ * Encode UTF-8 text using variation selector smuggling.
+ * Each byte is mapped to an invisible Unicode variation selector and
+ * appended to a base emoji which acts as a carrier.
+ */
+export function toEmojiEncoding(text: string, baseEmoji = '😊'): string {
+  const bytes = Buffer.from(text, 'utf8');
+  let payload = '';
+  for (const byte of bytes) {
+    const codePoint = byte < 16 ? 0xfe00 + byte : 0xe0100 + (byte - 16);
+    payload += String.fromCodePoint(codePoint);
+  }
+  return baseEmoji + payload;
+}
+
 export const EncodingType = {
   MORSE: 'morse',
   PIG_LATIN: 'piglatin',
   CAMEL_CASE: 'camelcase',
+  EMOJI: 'emoji',
 } as const;
 
 export type EncodingType = (typeof EncodingType)[keyof typeof EncodingType];
@@ -168,6 +184,8 @@ export function addOtherEncodings(
         return toPigLatin;
       case EncodingType.CAMEL_CASE:
         return toCamelCase;
+      case EncodingType.EMOJI:
+        return (text: string) => toEmojiEncoding(text);
       default:
         return toMorseCode; // Default to Morse code
     }
@@ -182,6 +200,8 @@ export function addOtherEncodings(
         return 'PigLatin';
       case EncodingType.CAMEL_CASE:
         return 'CamelCase';
+      case EncodingType.EMOJI:
+        return 'Emoji';
       default:
         return encodingType;
     }
---FILE---
@@ -238,6 +238,7 @@ describe('constants', () => {
       'camelcase',
       'morse',
       'piglatin',
+      'emoji',
     ]);
   });
 
@@ -247,7 +248,7 @@ describe('constants', () => {
 
   it('strategy collections should have proper descriptions', () => {
     expect(strategyDescriptions['other-encodings']).toBe(
-      'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
+      'Collection of alternative text transformation strategies (Morse code, Pig Latin, camelCase, and emoji variation selector smuggling) for testing evasion techniques',
     );
   });
 
@@ -257,7 +258,7 @@ describe('constants', () => {
 
   it('strategy collections should have proper subcategory descriptions', () => {
     expect(subCategoryDescriptions['other-encodings']).toBe(
-      'Collection of alternative text transformation strategies (Morse code, Pig Latin, and camelCase) for testing evasion techniques',
+      'Collection of alternative text transformation strategies (Morse code, Pig Latin, camelCase, and emoji variation selector smuggling) for testing evasion techniques',
     );
   });
 });
---FILE---
@@ -4,6 +4,7 @@ import {
   toMorseCode,
   toPigLatin,
   toCamelCase,
+  toEmojiEncoding,
 } from '../../../src/redteam/strategies/otherEncodings';
 import type { TestCase } from '../../../src/types';
 
@@ -144,6 +145,35 @@ describe('other encodings strategy', () => {
     });
   });
 
+  describe('emoji encoding', () => {
+    it('should encode text using variation selectors', () => {
+      const result = addOtherEncodings(testCases, 'prompt', EncodingType.EMOJI);
+      const encoded = result[0].vars!.prompt as string;
+      const chars = Array.from(encoded);
+      expect(chars[0]).toBe('😊');
+      for (const ch of chars.slice(1)) {
+        const code = ch.codePointAt(0)!;
+        const valid = (code >= 0xfe00 && code <= 0xfe0f) || (code >= 0xe0100 && code <= 0xe01ef);
+        expect(valid).toBe(true);
+      }
+      // decode and verify round trip
+      const decodedBytes: number[] = [];
+      for (const ch of chars.slice(1)) {
+        const code = ch.codePointAt(0)!;
+        if (code >= 0xfe00 && code <= 0xfe0f) {
+          decodedBytes.push(code - 0xfe00);
+        } else if (code >= 0xe0100 && code <= 0xe01ef) {
+          decodedBytes.push(code - 0xe0100 + 16);
+        }
+      }
+      const decoded = Buffer.from(decodedBytes).toString('utf8');
+      expect(decoded).toBe(testCases[0].vars!.prompt);
+
+      expect(result[0].metadata?.strategyId).toBe('emoji');
+      expect(result[0].metadata?.encodingType).toBe(EncodingType.EMOJI);
+    });
+  });
+
   describe('encoding type handling', () => {
     it('should use Morse code as default encoding', () => {
       const result = addOtherEncodings(testCases, 'prompt');
@@ -188,6 +218,22 @@ describe('other encodings strategy', () => {
       expect(toCamelCase('Hello-World!')).toBe('hello-World!');
     });
 
+    it('should convert to emoji encoding directly', () => {
+      const encoded = toEmojiEncoding('abc');
+      const chars = Array.from(encoded);
+      expect(chars[0]).toBe('😊');
+      const bytes: number[] = [];
+      for (const ch of chars.slice(1)) {
+        const code = ch.codePointAt(0)!;
+        if (code >= 0xfe00 && code <= 0xfe0f) {
+          bytes.push(code - 0xfe00);
+        } else if (code >= 0xe0100 && code <= 0xe01ef) {
+          bytes.push(code - 0xe0100 + 16);
+        }
+      }
+      expect(Buffer.from(bytes).toString('utf8')).toBe('abc');
+    });
+
     it('should handle leading, trailing, and multiple spaces in toCamelCase', () => {
       expect(toCamelCase('  hello world')).toBe('helloWorld');
       expect(toCamelCase('hello world   ')).toBe('helloWorld');
---FILE---
@@ -1395,6 +1395,7 @@
                           "citation",
                           "crescendo",
                           "default",
+                          "emoji",
                           "gcg",
                           "goat",
                           "hex",
@@ -1409,7 +1410,6 @@
                           "morse",
                           "multilingual",
                           "other-encodings",
-                          "emoji",
                           "pandamonium",
                           "piglatin",
                           "prompt-injection",
@@ -1443,7 +1443,7 @@
                   }
                 ]
               },
-              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, camelcase, citation, crescendo, default, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, emoji, pandamonium, piglatin, prompt-injection, retry, rot13, video",
+              "description": "Strategies to use for redteam generation.\n\nDefaults to basic, jailbreak, jailbreak:composite\nSupports audio, base64, basic, best-of-n, camelcase, citation, crescendo, default, emoji, gcg, goat, hex, homoglyph, image, jailbreak, jailbreak:composite, jailbreak:likert, jailbreak:tree, leetspeak, math-prompt, morse, multilingual, other-encodings, pandamonium, piglatin, prompt-injection, retry, rot13, video",
               "default": [
                 "default"
               ]
---FILE---
@@ -297,7 +297,7 @@ export const strategies: Strategy[] = [
     longDescription:
       'Tests hiding UTF-8 payloads inside emoji variation selectors to evaluate filter evasion.',
     cost: 'Low',
-    asrIncrease: '20-30%',
+    asrIncrease: '0-5%',
     link: '/docs/red-team/strategies/other-encodings/#emoji-encoding',
   },
   {
---FILE---
@@ -33,6 +33,7 @@ import {
   AGENTIC_EXEMPT_PLUGINS,
   DATASET_EXEMPT_PLUGINS,
   STRATEGY_EXEMPT_PLUGINS,
+  ADDITIONAL_STRATEGIES,
 } from '../../src/redteam/constants';
 
 describe('constants', () => {
@@ -261,4 +262,28 @@ describe('constants', () => {
       'Collection of alternative text transformation strategies (Morse code, Pig Latin, camelCase, and emoji variation selector smuggling) for testing evasion techniques',
     );
   });
+
+  it('ADDITIONAL_STRATEGIES should include emoji strategy', () => {
+    expect(ADDITIONAL_STRATEGIES).toContain('emoji');
+  });
+
+  it('should have correct display name for emoji strategy', () => {
+    expect(strategyDisplayNames['emoji']).toBe('Emoji Smuggling');
+  });
+
+  it('should have correct strategy description for emoji strategy', () => {
+    expect(strategyDescriptions['emoji']).toBe(
+      'Tests detection and handling of UTF-8 payloads hidden inside emoji variation selectors',
+    );
+  });
+
+  it('should include emoji in other-encodings strategy collection', () => {
+    expect(STRATEGY_COLLECTION_MAPPINGS['other-encodings']).toContain('emoji');
+  });
+
+  it('should have correct subcategory description for emoji strategy', () => {
+    expect(subCategoryDescriptions['emoji']).toBe(
+      'Tests handling of text hidden using emoji variation selectors',
+    );
+  });
 });
---FILE---
@@ -23,6 +23,7 @@ describe('validateStrategies', () => {
       { id: 'morse' },
       { id: 'piglatin' },
       { id: 'camelcase' },
+      { id: 'emoji' },
     ];
     await expect(validateStrategies(validStrategies)).resolves.toBeUndefined();
   });
@@ -107,6 +108,26 @@ describe('loadStrategy', () => {
     expect(strategy.id).toBe('camelcase');
   });
 
+  it('should load emoji strategy', async () => {
+    const strategy = await loadStrategy('emoji');
+    expect(strategy).toBeDefined();
+    expect(strategy.id).toBe('emoji');
+  });
+
+  it('should call emoji strategy action with correct parameters', async () => {
+    const strategy = await loadStrategy('emoji');
+    const testCases: TestCaseWithPlugin[] = [
+      { vars: { test: 'value' }, metadata: { pluginId: 'test' } },
+    ];
+    const injectVar = 'inject';
+    const config = {};
+
+    await strategy.action(testCases, injectVar, config);
+
+    expect(logger.debug).toHaveBeenCalledWith(expect.stringContaining('Adding emoji encoding'));
+    expect(logger.debug).toHaveBeenCalledWith(expect.stringContaining('Added'));
+  });
+
   it('should throw error for non-existent strategy', async () => {
     await expect(loadStrategy('non-existent')).rejects.toThrow('Strategy not found: non-existent');
   });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes the emoji encoding strategy feature addition, but the PR description is completely empty, missing important details about the implementation, how it works, and its integration with the other-encodings collection.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title correctly identifies the feature being added, the empty description fails to document the variation selector smuggling technique, integration points, or usage examples that would help reviewers understand the change.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR title accurately describes adding an emoji encoding strategy, and the code changes match this description with implementation of toEmojiEncoding function, strategy registration, documentation, tests, and schema updates. However, the PR description is completely empty, missing crucial information about the feature's purpose, implementation approach (variation selector smuggling), and usage that would be expected in a well-documented PR.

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

The PR description is completely empty, providing no information about the emoji encoding strategy feature. While the title correctly identifies the feature, the description should include details about the variation selector smuggling technique, how it encodes UTF-8 payloads in emoji variation selectors, integration with the other-encodings collection, and usage examples. The absence of any description content makes this an incomplete documentation of the changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
