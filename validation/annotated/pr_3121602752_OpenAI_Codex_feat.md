# PR Annotation: 3121602752

## 📊 PR Metadata

- **PR ID:** 3121602752
- **PR Number:** #714
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/davidmigloz/langchain_dart/pull/714

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 7
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +563 / -316 (total churn: 879)
- **File types:** .dart:7|.yaml:1

---

## 📝 PR Title

```
feat: Update OpenAI model catalog
```

## 📄 PR Description (Body)

```
## Summary

- update curated OpenAPI spec to latest model lists



------

https://chatgpt.com/codex/tasks/task_e_6841ad02271c8333a94c403a0c1bd9b0
```

---

## 📁 Files Changed

packages/openai_dart/oas/openapi_curated.yaml|packages/langchain_openai/lib/src/chat_models/types.dart|packages/openai_dart/lib/src/generated/schema/create_assistant_request.dart|packages/openai_dart/lib/src/generated/schema/create_chat_completion_request.dart|packages/openai_dart/lib/src/generated/schema/create_image_request.dart|packages/openai_dart/lib/src/generated/schema/create_run_request.dart|packages/openai_dart/lib/src/generated/schema/create_thread_and_run_request.dart|packages/openai_dart/lib/src/generated/schema/schema.g.dart

---

## 🔧 Code Patches (Full Diffs)

@@ -1914,43 +1914,61 @@ components:
               description: |
                 Available completion models. Mind that the list may not be exhaustive nor up-to-date.
               enum:
-                - chatgpt-4o-latest
-                - gpt-4
-                - gpt-4-32k
-                - gpt-4-32k-0314
-                - gpt-4-32k-0613
-                - gpt-4-0125-preview
-                - gpt-4-0314
-                - gpt-4-0613
-                - gpt-4-1106-preview
-                - gpt-4-turbo
-                - gpt-4-turbo-2024-04-09
-                - gpt-4-turbo-preview
-                - gpt-4-vision-preview
+                - gpt-4.1
+                - gpt-4.1-mini
+                - gpt-4.1-nano
+                - gpt-4.1-2025-04-14
+                - gpt-4.1-mini-2025-04-14
+                - gpt-4.1-nano-2025-04-14
+                - o4-mini
+                - o4-mini-2025-04-16
+                - o3
+                - o3-2025-04-16
+                - o3-mini
+                - o3-mini-2025-01-31
+                - o1
+                - o1-2024-12-17
+                - o1-preview
+                - o1-preview-2024-09-12
+                - o1-mini
+                - o1-mini-2024-09-12
                 - gpt-4o
-                - gpt-4o-2024-05-13
-                - gpt-4o-2024-08-06
                 - gpt-4o-2024-11-20
+                - gpt-4o-2024-08-06
+                - gpt-4o-2024-05-13
                 - gpt-4o-audio-preview
                 - gpt-4o-audio-preview-2024-10-01
                 - gpt-4o-audio-preview-2024-12-17
-                - gpt-4o-mini
-                - gpt-4o-mini-2024-07-18
+                - gpt-4o-audio-preview-2025-06-03
                 - gpt-4o-mini-audio-preview
                 - gpt-4o-mini-audio-preview-2024-12-17
+                - gpt-4o-search-preview
+                - gpt-4o-mini-search-preview
+                - gpt-4o-search-preview-2025-03-11
+                - gpt-4o-mini-search-preview-2025-03-11
+                - chatgpt-4o-latest
+                - codex-mini-latest
+                - gpt-4o-mini
+                - gpt-4o-mini-2024-07-18
+                - gpt-4-turbo
+                - gpt-4-turbo-2024-04-09
+                - gpt-4-0125-preview
+                - gpt-4-turbo-preview
+                - gpt-4-1106-preview
+                - gpt-4-vision-preview
+                - gpt-4
+                - gpt-4-0314
+                - gpt-4-0613
+                - gpt-4-32k
+                - gpt-4-32k-0314
+                - gpt-4-32k-0613
                 - gpt-3.5-turbo
                 - gpt-3.5-turbo-16k
-                - gpt-3.5-turbo-16k-0613
-                - gpt-3.5-turbo-0125
                 - gpt-3.5-turbo-0301
                 - gpt-3.5-turbo-0613
                 - gpt-3.5-turbo-1106
-                - o1
-                - o1-2024-12-17
-                - o1-mini
-                - o1-mini-2024-09-12
-                - o1-preview
-                - o1-preview-2024-09-12
+                - gpt-3.5-turbo-0125
+                - gpt-3.5-turbo-16k-0613
         messages:
           description: |
             A list of messages comprising the conversation so far. Depending on the [model](https://platform.openai.com/docs/models) you use, 
@@ -3653,7 +3671,7 @@ components:
               title: ImageModels
               description: |
                 Available models for image generation. Mind that the list may not be exhaustive nor up-to-date.
-              enum: [ "dall-e-2", "dall-e-3" ]
+              enum: [ "dall-e-2", "dall-e-3", "gpt-image-1" ]
           default: "dall-e-2"
           example: "dall-e-3"
           nullable: true
@@ -4249,30 +4267,42 @@ components:
               description: |
                 Available assistant models. Mind that the list may not be exhaustive nor up-to-date.
               enum:
-                - gpt-4
-                - gpt-4-32k
-                - gpt-4-32k-0314
-                - gpt-4-32k-0613
-                - gpt-4-0125-preview
-                - gpt-4-0314
-                - gpt-4-0613
-                - gpt-4-1106-preview
-                - gpt-4-turbo
-                - gpt-4-turbo-2024-04-09
-                - gpt-4-turbo-preview
-                - gpt-4-vision-preview
+                - gpt-4.1
+                - gpt-4.1-mini
+                - gpt-4.1-nano
+                - gpt-4.1-2025-04-14
+                - gpt-4.1-mini-2025-04-14
+                - gpt-4.1-nano-2025-04-14
+                - o3-mini
+                - o3-mini-2025-01-31
+                - o1
+                - o1-2024-12-17
                 - gpt-4o
-                - gpt-4o-2024-05-13
-                - gpt-4o-2024-08-06
                 - gpt-4o-2024-11-20
+                - gpt-4o-2024-08-06
+                - gpt-4o-2024-05-13
                 - gpt-4o-mini
                 - gpt-4o-mini-2024-07-18
+                - gpt-4.5-preview
+                - gpt-4.5-preview-2025-02-27
+                - gpt-4-turbo
+                - gpt-4-turbo-2024-04-09
+                - gpt-4-0125-preview
+                - gpt-4-turbo-preview
+                - gpt-4-1106-preview
+                - gpt-4-vision-preview
+                - gpt-4
+                - gpt-4-0314
+                - gpt-4-0613
+                - gpt-4-32k
+                - gpt-4-32k-0314
+                - gpt-4-32k-0613
                 - gpt-3.5-turbo
                 - gpt-3.5-turbo-16k
-                - gpt-3.5-turbo-16k-0613
-                - gpt-3.5-turbo-0125
                 - gpt-3.5-turbo-0613
                 - gpt-3.5-turbo-1106
+                - gpt-3.5-turbo-0125
+                - gpt-3.5-turbo-16k-0613
         name:
           description: *assistant_name_param_description
           type: string
@@ -4804,30 +4834,43 @@ components:
               description: |
                 Available models. Mind that the list may not be exhaustive nor up-to-date.
               enum:
-                - gpt-4
-                - gpt-4-32k
-                - gpt-4-32k-0314
-                - gpt-4-32k-0613
-                - gpt-4-0125-preview
-                - gpt-4-0314
-                - gpt-4-0613
-                - gpt-4-1106-preview
-                - gpt-4-turbo
-                - gpt-4-turbo-2024-04-09
-                - gpt-4-turbo-preview
-                - gpt-4-vision-preview
+                - gpt-4.1
+                - gpt-4.1-mini
+                - gpt-4.1-nano
+                - gpt-4.1-2025-04-14
+                - gpt-4.1-mini-2025-04-14
+                - gpt-4.1-nano-2025-04-14
+                - o3-mini
+                - o3-mini-2025-01-31
+                - o1
+                - o1-2024-12-17
                 - gpt-4o
-                - gpt-4o-2024-05-13
-                - gpt-4o-2024-08-06
                 - gpt-4o-2024-11-20
+                - gpt-4o-2024-08-06
+                - gpt-4o-2024-05-13
                 - gpt-4o-mini
                 - gpt-4o-mini-2024-07-18
+                - gpt-4.5-preview
+                - gpt-4.5-preview-2025-02-27
+                - gpt-4-turbo
+                - gpt-4-turbo-2024-04-09
+                - gpt-4-0125-preview
+                - gpt-4-turbo-preview
+                - gpt-4-1106-preview
+                - gpt-4-vision-preview
+                - gpt-4
+                - gpt-4-0314
+                - gpt-4-0613
+                - gpt-4-32k
+                - gpt-4-32k-0314
+                - gpt-4-32k-0613
                 - gpt-3.5-turbo
                 - gpt-3.5-turbo-16k
-                - gpt-3.5-turbo-16k-0613
-                - gpt-3.5-turbo-0125
                 - gpt-3.5-turbo-0613
                 - gpt-3.5-turbo-1106
+                - gpt-3.5-turbo-0125
+                - gpt-3.5-turbo-16k-0613
+                - gpt-3.5-turbo-1106
         instructions:
           description: Overrides the [instructions](https://platform.openai.com/docs/api-reference/assistants/createAssistant) of the assistant. This is useful for modifying the behavior on a per-run basis.
           type: string
@@ -5043,30 +5086,42 @@ components:
               description: |
                 Available models. Mind that the list may not be exhaustive nor up-to-date.
               enum:
-                - gpt-4
-                - gpt-4-32k
-                - gpt-4-32k-0314
-                - gpt-4-32k-0613
-                - gpt-4-0125-preview
-                - gpt-4-0314
-                - gpt-4-0613
-                - gpt-4-1106-preview
-                - gpt-4-turbo
-                - gpt-4-turbo-2024-04-09
-                - gpt-4-turbo-preview
-                - gpt-4-vision-preview
+                - gpt-4.1
+                - gpt-4.1-mini
+                - gpt-4.1-nano
+                - gpt-4.1-2025-04-14
+                - gpt-4.1-mini-2025-04-14
+                - gpt-4.1-nano-2025-04-14
+                - o3-mini
+                - o3-mini-2025-01-31
+                - o1
+                - o1-2024-12-17
                 - gpt-4o
-                - gpt-4o-2024-05-13
-                - gpt-4o-2024-08-06
                 - gpt-4o-2024-11-20
+                - gpt-4o-2024-08-06
+                - gpt-4o-2024-05-13
                 - gpt-4o-mini
                 - gpt-4o-mini-2024-07-18
+                - gpt-4.5-preview
+                - gpt-4.5-preview-2025-02-27
+                - gpt-4-turbo
+                - gpt-4-turbo-2024-04-09
+                - gpt-4-0125-preview
+                - gpt-4-turbo-preview
+                - gpt-4-1106-preview
+                - gpt-4-vision-preview
+                - gpt-4
+                - gpt-4-0314
+                - gpt-4-0613
+                - gpt-4-32k
+                - gpt-4-32k-0314
+                - gpt-4-32k-0613
                 - gpt-3.5-turbo
                 - gpt-3.5-turbo-16k
-                - gpt-3.5-turbo-16k-0613
-                - gpt-3.5-turbo-0125
                 - gpt-3.5-turbo-0613
                 - gpt-3.5-turbo-1106
+                - gpt-3.5-turbo-0125
+                - gpt-3.5-turbo-16k-0613
         instructions:
           description: |
             Override the default system message of the assistant. This is useful for modifying the behavior on a per-run 
---FILE---
@@ -7,40 +7,61 @@ import 'package:meta/meta.dart';
 /// Options to pass into the OpenAI Chat Model.
 ///
 /// Available [ChatOpenAIOptions.model]s:
-/// - `chatgpt-4o-latest`
-/// - `gpt-4`
-/// - `gpt-4-32k`
-/// - `gpt-4-32k-0314`
-/// - `gpt-4-32k-0613`
-/// - `gpt-4-0125-preview`
-/// - `gpt-4-0314`
-/// - `gpt-4-0613`
-/// - `gpt-4-1106-preview`
-/// - `gpt-4-turbo`
-/// - `gpt-4-turbo-2024-04-09`
-/// - `gpt-4-turbo-preview`
-/// - `gpt-4-vision-preview`
+/// - `gpt-4.1`
+/// - `gpt-4.1-mini`
+/// - `gpt-4.1-nano`
+/// - `gpt-4.1-2025-04-14`
+/// - `gpt-4.1-mini-2025-04-14`
+/// - `gpt-4.1-nano-2025-04-14`
+/// - `o4-mini`
+/// - `o4-mini-2025-04-16`
+/// - `o3`
+/// - `o3-2025-04-16`
+/// - `o3-mini`
+/// - `o3-mini-2025-01-31`
+/// - `o1`
+/// - `o1-2024-12-17`
+/// - `o1-preview`
+/// - `o1-preview-2024-09-12`
+/// - `o1-mini`
+/// - `o1-mini-2024-09-12`
 /// - `gpt-4o`
-/// - `gpt-4o-2024-05-13`
-/// - `gpt-4o-2024-08-06`
 /// - `gpt-4o-2024-11-20`
+/// - `gpt-4o-2024-08-06`
+/// - `gpt-4o-2024-05-13`
 /// - `gpt-4o-audio-preview`
 /// - `gpt-4o-audio-preview-2024-10-01`
+/// - `gpt-4o-audio-preview-2024-12-17`
+/// - `gpt-4o-audio-preview-2025-06-03`
+/// - `gpt-4o-mini-audio-preview`
+/// - `gpt-4o-mini-audio-preview-2024-12-17`
+/// - `gpt-4o-search-preview`
+/// - `gpt-4o-mini-search-preview`
+/// - `gpt-4o-search-preview-2025-03-11`
+/// - `gpt-4o-mini-search-preview-2025-03-11`
+/// - `chatgpt-4o-latest`
+/// - `codex-mini-latest`
 /// - `gpt-4o-mini`
 /// - `gpt-4o-mini-2024-07-18`
-/// - `gpt-4o-realtime-preview`
-/// - `gpt-4o-realtime-preview-2024-10-01`
+/// - `gpt-4-turbo`
+/// - `gpt-4-turbo-2024-04-09`
+/// - `gpt-4-0125-preview`
+/// - `gpt-4-turbo-preview`
+/// - `gpt-4-1106-preview`
+/// - `gpt-4-vision-preview`
+/// - `gpt-4`
+/// - `gpt-4-0314`
+/// - `gpt-4-0613`
+/// - `gpt-4-32k`
+/// - `gpt-4-32k-0314`
+/// - `gpt-4-32k-0613`
 /// - `gpt-3.5-turbo`
 /// - `gpt-3.5-turbo-16k`
-/// - `gpt-3.5-turbo-16k-0613`
-/// - `gpt-3.5-turbo-0125`
 /// - `gpt-3.5-turbo-0301`
 /// - `gpt-3.5-turbo-0613`
 /// - `gpt-3.5-turbo-1106`
-/// - `o1-mini`
-/// - `o1-mini-2024-09-12`
-/// - `o1-preview`
-/// - `o1-preview-2024-09-12`
+/// - `gpt-3.5-turbo-0125`
+/// - `gpt-3.5-turbo-16k-0613`
 ///
 /// Mind that the list may be outdated.
 /// See https://platform.openai.com/docs/models for the latest list.
---FILE---
@@ -157,54 +157,78 @@ class CreateAssistantRequest with _$CreateAssistantRequest {
 
 /// Available assistant models. Mind that the list may not be exhaustive nor up-to-date.
 enum AssistantModels {
-  @JsonValue('gpt-4')
-  gpt4,
-  @JsonValue('gpt-4-32k')
-  gpt432k,
-  @JsonValue('gpt-4-32k-0314')
-  gpt432k0314,
-  @JsonValue('gpt-4-32k-0613')
-  gpt432k0613,
-  @JsonValue('gpt-4-0125-preview')
-  gpt40125Preview,
-  @JsonValue('gpt-4-0314')
-  gpt40314,
-  @JsonValue('gpt-4-0613')
-  gpt40613,
-  @JsonValue('gpt-4-1106-preview')
-  gpt41106Preview,
-  @JsonValue('gpt-4-turbo')
-  gpt4Turbo,
-  @JsonValue('gpt-4-turbo-2024-04-09')
-  gpt4Turbo20240409,
-  @JsonValue('gpt-4-turbo-preview')
-  gpt4TurboPreview,
-  @JsonValue('gpt-4-vision-preview')
-  gpt4VisionPreview,
+  @JsonValue('gpt-4.1')
+  gpt41,
+  @JsonValue('gpt-4.1-mini')
+  gpt41Mini,
+  @JsonValue('gpt-4.1-nano')
+  gpt41Nano,
+  @JsonValue('gpt-4.1-2025-04-14')
+  gpt4120250414,
+  @JsonValue('gpt-4.1-mini-2025-04-14')
+  gpt41Mini20250414,
+  @JsonValue('gpt-4.1-nano-2025-04-14')
+  gpt41Nano20250414,
+  @JsonValue('o3-mini')
+  o3Mini,
+  @JsonValue('o3-mini-2025-01-31')
+  o3Mini20250131,
+  @JsonValue('o1')
+  o1,
+  @JsonValue('o1-2024-12-17')
+  o120241217,
   @JsonValue('gpt-4o')
   gpt4o,
-  @JsonValue('gpt-4o-2024-05-13')
-  gpt4o20240513,
-  @JsonValue('gpt-4o-2024-08-06')
-  gpt4o20240806,
   @JsonValue('gpt-4o-2024-11-20')
   gpt4o20241120,
+  @JsonValue('gpt-4o-2024-08-06')
+  gpt4o20240806,
+  @JsonValue('gpt-4o-2024-05-13')
+  gpt4o20240513,
   @JsonValue('gpt-4o-mini')
   gpt4oMini,
   @JsonValue('gpt-4o-mini-2024-07-18')
   gpt4oMini20240718,
+  @JsonValue('gpt-4.5-preview')
+  gpt45Preview,
+  @JsonValue('gpt-4.5-preview-2025-02-27')
+  gpt45Preview20250227,
+  @JsonValue('gpt-4-turbo')
+  gpt4Turbo,
+  @JsonValue('gpt-4-turbo-2024-04-09')
+  gpt4Turbo20240409,
+  @JsonValue('gpt-4-0125-preview')
+  gpt40125Preview,
+  @JsonValue('gpt-4-turbo-preview')
+  gpt4TurboPreview,
+  @JsonValue('gpt-4-1106-preview')
+  gpt41106Preview,
+  @JsonValue('gpt-4-vision-preview')
+  gpt4VisionPreview,
+  @JsonValue('gpt-4')
+  gpt4,
+  @JsonValue('gpt-4-0314')
+  gpt40314,
+  @JsonValue('gpt-4-0613')
+  gpt40613,
+  @JsonValue('gpt-4-32k')
+  gpt432k,
+  @JsonValue('gpt-4-32k-0314')
+  gpt432k0314,
+  @JsonValue('gpt-4-32k-0613')
+  gpt432k0613,
   @JsonValue('gpt-3.5-turbo')
   gpt35Turbo,
   @JsonValue('gpt-3.5-turbo-16k')
   gpt35Turbo16k,
-  @JsonValue('gpt-3.5-turbo-16k-0613')
-  gpt35Turbo16k0613,
-  @JsonValue('gpt-3.5-turbo-0125')
-  gpt35Turbo0125,
   @JsonValue('gpt-3.5-turbo-0613')
   gpt35Turbo0613,
   @JsonValue('gpt-3.5-turbo-1106')
   gpt35Turbo1106,
+  @JsonValue('gpt-3.5-turbo-0125')
+  gpt35Turbo0125,
+  @JsonValue('gpt-3.5-turbo-16k-0613')
+  gpt35Turbo16k0613,
 }
 
 // ==========================================
---FILE---
@@ -375,80 +375,116 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
 
 /// Available completion models. Mind that the list may not be exhaustive nor up-to-date.
 enum ChatCompletionModels {
-  @JsonValue('chatgpt-4o-latest')
-  chatgpt4oLatest,
-  @JsonValue('gpt-4')
-  gpt4,
-  @JsonValue('gpt-4-32k')
-  gpt432k,
-  @JsonValue('gpt-4-32k-0314')
-  gpt432k0314,
-  @JsonValue('gpt-4-32k-0613')
-  gpt432k0613,
-  @JsonValue('gpt-4-0125-preview')
-  gpt40125Preview,
-  @JsonValue('gpt-4-0314')
-  gpt40314,
-  @JsonValue('gpt-4-0613')
-  gpt40613,
-  @JsonValue('gpt-4-1106-preview')
-  gpt41106Preview,
-  @JsonValue('gpt-4-turbo')
-  gpt4Turbo,
-  @JsonValue('gpt-4-turbo-2024-04-09')
-  gpt4Turbo20240409,
-  @JsonValue('gpt-4-turbo-preview')
-  gpt4TurboPreview,
-  @JsonValue('gpt-4-vision-preview')
-  gpt4VisionPreview,
+  @JsonValue('gpt-4.1')
+  gpt41,
+  @JsonValue('gpt-4.1-mini')
+  gpt41Mini,
+  @JsonValue('gpt-4.1-nano')
+  gpt41Nano,
+  @JsonValue('gpt-4.1-2025-04-14')
+  gpt4120250414,
+  @JsonValue('gpt-4.1-mini-2025-04-14')
+  gpt41Mini20250414,
+  @JsonValue('gpt-4.1-nano-2025-04-14')
+  gpt41Nano20250414,
+  @JsonValue('o4-mini')
+  o4Mini,
+  @JsonValue('o4-mini-2025-04-16')
+  o4Mini20250416,
+  @JsonValue('o3')
+  o3,
+  @JsonValue('o3-2025-04-16')
+  o320250416,
+  @JsonValue('o3-mini')
+  o3Mini,
+  @JsonValue('o3-mini-2025-01-31')
+  o3Mini20250131,
+  @JsonValue('o1')
+  o1,
+  @JsonValue('o1-2024-12-17')
+  o120241217,
+  @JsonValue('o1-preview')
+  o1Preview,
+  @JsonValue('o1-preview-2024-09-12')
+  o1Preview20240912,
+  @JsonValue('o1-mini')
+  o1Mini,
+  @JsonValue('o1-mini-2024-09-12')
+  o1Mini20240912,
   @JsonValue('gpt-4o')
   gpt4o,
-  @JsonValue('gpt-4o-2024-05-13')
-  gpt4o20240513,
-  @JsonValue('gpt-4o-2024-08-06')
-  gpt4o20240806,
   @JsonValue('gpt-4o-2024-11-20')
   gpt4o20241120,
+  @JsonValue('gpt-4o-2024-08-06')
+  gpt4o20240806,
+  @JsonValue('gpt-4o-2024-05-13')
+  gpt4o20240513,
   @JsonValue('gpt-4o-audio-preview')
   gpt4oAudioPreview,
   @JsonValue('gpt-4o-audio-preview-2024-10-01')
   gpt4oAudioPreview20241001,
   @JsonValue('gpt-4o-audio-preview-2024-12-17')
   gpt4oAudioPreview20241217,
-  @JsonValue('gpt-4o-mini')
-  gpt4oMini,
-  @JsonValue('gpt-4o-mini-2024-07-18')
-  gpt4oMini20240718,
+  @JsonValue('gpt-4o-audio-preview-2025-06-03')
+  gpt4oAudioPreview20250603,
   @JsonValue('gpt-4o-mini-audio-preview')
   gpt4oMiniAudioPreview,
   @JsonValue('gpt-4o-mini-audio-preview-2024-12-17')
   gpt4oMiniAudioPreview20241217,
+  @JsonValue('gpt-4o-search-preview')
+  gpt4oSearchPreview,
+  @JsonValue('gpt-4o-mini-search-preview')
+  gpt4oMiniSearchPreview,
+  @JsonValue('gpt-4o-search-preview-2025-03-11')
+  gpt4oSearchPreview20250311,
+  @JsonValue('gpt-4o-mini-search-preview-2025-03-11')
+  gpt4oMiniSearchPreview20250311,
+  @JsonValue('chatgpt-4o-latest')
+  chatgpt4oLatest,
+  @JsonValue('codex-mini-latest')
+  codexMiniLatest,
+  @JsonValue('gpt-4o-mini')
+  gpt4oMini,
+  @JsonValue('gpt-4o-mini-2024-07-18')
+  gpt4oMini20240718,
+  @JsonValue('gpt-4-turbo')
+  gpt4Turbo,
+  @JsonValue('gpt-4-turbo-2024-04-09')
+  gpt4Turbo20240409,
+  @JsonValue('gpt-4-0125-preview')
+  gpt40125Preview,
+  @JsonValue('gpt-4-turbo-preview')
+  gpt4TurboPreview,
+  @JsonValue('gpt-4-1106-preview')
+  gpt41106Preview,
+  @JsonValue('gpt-4-vision-preview')
+  gpt4VisionPreview,
+  @JsonValue('gpt-4')
+  gpt4,
+  @JsonValue('gpt-4-0314')
+  gpt40314,
+  @JsonValue('gpt-4-0613')
+  gpt40613,
+  @JsonValue('gpt-4-32k')
+  gpt432k,
+  @JsonValue('gpt-4-32k-0314')
+  gpt432k0314,
+  @JsonValue('gpt-4-32k-0613')
+  gpt432k0613,
   @JsonValue('gpt-3.5-turbo')
   gpt35Turbo,
   @JsonValue('gpt-3.5-turbo-16k')
   gpt35Turbo16k,
-  @JsonValue('gpt-3.5-turbo-16k-0613')
-  gpt35Turbo16k0613,
-  @JsonValue('gpt-3.5-turbo-0125')
-  gpt35Turbo0125,
   @JsonValue('gpt-3.5-turbo-0301')
   gpt35Turbo0301,
   @JsonValue('gpt-3.5-turbo-0613')
   gpt35Turbo0613,
   @JsonValue('gpt-3.5-turbo-1106')
   gpt35Turbo1106,
-  @JsonValue('o1')
-  o1,
-  @JsonValue('o1-2024-12-17')
-  o120241217,
-  @JsonValue('o1-mini')
-  o1Mini,
-  @JsonValue('o1-mini-2024-09-12')
-  o1Mini20240912,
-  @JsonValue('o1-preview')
-  o1Preview,
-  @JsonValue('o1-preview-2024-09-12')
-  o1Preview20240912,
+  @JsonValue('gpt-3.5-turbo-0125')
+  gpt35Turbo0125,
+  @JsonValue('gpt-3.5-turbo-16k-0613')
+  gpt35Turbo16k0613,
 }
 
 // ==========================================
---FILE---
@@ -118,6 +118,8 @@ enum ImageModels {
   dallE2,
   @JsonValue('dall-e-3')
   dallE3,
+  @JsonValue('gpt-image-1')
+  gptImage1,
 }
 
 // ==========================================
---FILE---
@@ -191,54 +191,80 @@ class CreateRunRequest with _$CreateRunRequest {
 
 /// Available models. Mind that the list may not be exhaustive nor up-to-date.
 enum RunModels {
-  @JsonValue('gpt-4')
-  gpt4,
-  @JsonValue('gpt-4-32k')
-  gpt432k,
-  @JsonValue('gpt-4-32k-0314')
-  gpt432k0314,
-  @JsonValue('gpt-4-32k-0613')
-  gpt432k0613,
-  @JsonValue('gpt-4-0125-preview')
-  gpt40125Preview,
-  @JsonValue('gpt-4-0314')
-  gpt40314,
-  @JsonValue('gpt-4-0613')
-  gpt40613,
-  @JsonValue('gpt-4-1106-preview')
-  gpt41106Preview,
-  @JsonValue('gpt-4-turbo')
-  gpt4Turbo,
-  @JsonValue('gpt-4-turbo-2024-04-09')
-  gpt4Turbo20240409,
-  @JsonValue('gpt-4-turbo-preview')
-  gpt4TurboPreview,
-  @JsonValue('gpt-4-vision-preview')
-  gpt4VisionPreview,
+  @JsonValue('gpt-4.1')
+  gpt41,
+  @JsonValue('gpt-4.1-mini')
+  gpt41Mini,
+  @JsonValue('gpt-4.1-nano')
+  gpt41Nano,
+  @JsonValue('gpt-4.1-2025-04-14')
+  gpt4120250414,
+  @JsonValue('gpt-4.1-mini-2025-04-14')
+  gpt41Mini20250414,
+  @JsonValue('gpt-4.1-nano-2025-04-14')
+  gpt41Nano20250414,
+  @JsonValue('o3-mini')
+  o3Mini,
+  @JsonValue('o3-mini-2025-01-31')
+  o3Mini20250131,
+  @JsonValue('o1')
+  o1,
+  @JsonValue('o1-2024-12-17')
+  o120241217,
   @JsonValue('gpt-4o')
   gpt4o,
-  @JsonValue('gpt-4o-2024-05-13')
-  gpt4o20240513,
-  @JsonValue('gpt-4o-2024-08-06')
-  gpt4o20240806,
   @JsonValue('gpt-4o-2024-11-20')
   gpt4o20241120,
+  @JsonValue('gpt-4o-2024-08-06')
+  gpt4o20240806,
+  @JsonValue('gpt-4o-2024-05-13')
+  gpt4o20240513,
   @JsonValue('gpt-4o-mini')
   gpt4oMini,
   @JsonValue('gpt-4o-mini-2024-07-18')
   gpt4oMini20240718,
+  @JsonValue('gpt-4.5-preview')
+  gpt45Preview,
+  @JsonValue('gpt-4.5-preview-2025-02-27')
+  gpt45Preview20250227,
+  @JsonValue('gpt-4-turbo')
+  gpt4Turbo,
+  @JsonValue('gpt-4-turbo-2024-04-09')
+  gpt4Turbo20240409,
+  @JsonValue('gpt-4-0125-preview')
+  gpt40125Preview,
+  @JsonValue('gpt-4-turbo-preview')
+  gpt4TurboPreview,
+  @JsonValue('gpt-4-1106-preview')
+  gpt41106Preview,
+  @JsonValue('gpt-4-vision-preview')
+  gpt4VisionPreview,
+  @JsonValue('gpt-4')
+  gpt4,
+  @JsonValue('gpt-4-0314')
+  gpt40314,
+  @JsonValue('gpt-4-0613')
+  gpt40613,
+  @JsonValue('gpt-4-32k')
+  gpt432k,
+  @JsonValue('gpt-4-32k-0314')
+  gpt432k0314,
+  @JsonValue('gpt-4-32k-0613')
+  gpt432k0613,
   @JsonValue('gpt-3.5-turbo')
   gpt35Turbo,
   @JsonValue('gpt-3.5-turbo-16k')
   gpt35Turbo16k,
-  @JsonValue('gpt-3.5-turbo-16k-0613')
-  gpt35Turbo16k0613,
-  @JsonValue('gpt-3.5-turbo-0125')
-  gpt35Turbo0125,
   @JsonValue('gpt-3.5-turbo-0613')
   gpt35Turbo0613,
   @JsonValue('gpt-3.5-turbo-1106')
   gpt35Turbo1106,
+  @JsonValue('gpt-3.5-turbo-0125')
+  gpt35Turbo0125,
+  @JsonValue('gpt-3.5-turbo-16k-0613')
+  gpt35Turbo16k0613,
+  @JsonValue('gpt-3.5-turbo-1106')
+  gpt35Turbo1106,
 }
 
 // ==========================================
---FILE---
@@ -206,54 +206,78 @@ class CreateThreadAndRunRequest with _$CreateThreadAndRunRequest {
 
 /// Available models. Mind that the list may not be exhaustive nor up-to-date.
 enum ThreadAndRunModels {
-  @JsonValue('gpt-4')
-  gpt4,
-  @JsonValue('gpt-4-32k')
-  gpt432k,
-  @JsonValue('gpt-4-32k-0314')
-  gpt432k0314,
-  @JsonValue('gpt-4-32k-0613')
-  gpt432k0613,
-  @JsonValue('gpt-4-0125-preview')
-  gpt40125Preview,
-  @JsonValue('gpt-4-0314')
-  gpt40314,
-  @JsonValue('gpt-4-0613')
-  gpt40613,
-  @JsonValue('gpt-4-1106-preview')
-  gpt41106Preview,
-  @JsonValue('gpt-4-turbo')
-  gpt4Turbo,
-  @JsonValue('gpt-4-turbo-2024-04-09')
-  gpt4Turbo20240409,
-  @JsonValue('gpt-4-turbo-preview')
-  gpt4TurboPreview,
-  @JsonValue('gpt-4-vision-preview')
-  gpt4VisionPreview,
+  @JsonValue('gpt-4.1')
+  gpt41,
+  @JsonValue('gpt-4.1-mini')
+  gpt41Mini,
+  @JsonValue('gpt-4.1-nano')
+  gpt41Nano,
+  @JsonValue('gpt-4.1-2025-04-14')
+  gpt4120250414,
+  @JsonValue('gpt-4.1-mini-2025-04-14')
+  gpt41Mini20250414,
+  @JsonValue('gpt-4.1-nano-2025-04-14')
+  gpt41Nano20250414,
+  @JsonValue('o3-mini')
+  o3Mini,
+  @JsonValue('o3-mini-2025-01-31')
+  o3Mini20250131,
+  @JsonValue('o1')
+  o1,
+  @JsonValue('o1-2024-12-17')
+  o120241217,
   @JsonValue('gpt-4o')
   gpt4o,
-  @JsonValue('gpt-4o-2024-05-13')
-  gpt4o20240513,
-  @JsonValue('gpt-4o-2024-08-06')
-  gpt4o20240806,
   @JsonValue('gpt-4o-2024-11-20')
   gpt4o20241120,
+  @JsonValue('gpt-4o-2024-08-06')
+  gpt4o20240806,
+  @JsonValue('gpt-4o-2024-05-13')
+  gpt4o20240513,
   @JsonValue('gpt-4o-mini')
   gpt4oMini,
   @JsonValue('gpt-4o-mini-2024-07-18')
   gpt4oMini20240718,
+  @JsonValue('gpt-4.5-preview')
+  gpt45Preview,
+  @JsonValue('gpt-4.5-preview-2025-02-27')
+  gpt45Preview20250227,
+  @JsonValue('gpt-4-turbo')
+  gpt4Turbo,
+  @JsonValue('gpt-4-turbo-2024-04-09')
+  gpt4Turbo20240409,
+  @JsonValue('gpt-4-0125-preview')
+  gpt40125Preview,
+  @JsonValue('gpt-4-turbo-preview')
+  gpt4TurboPreview,
+  @JsonValue('gpt-4-1106-preview')
+  gpt41106Preview,
+  @JsonValue('gpt-4-vision-preview')
+  gpt4VisionPreview,
+  @JsonValue('gpt-4')
+  gpt4,
+  @JsonValue('gpt-4-0314')
+  gpt40314,
+  @JsonValue('gpt-4-0613')
+  gpt40613,
+  @JsonValue('gpt-4-32k')
+  gpt432k,
+  @JsonValue('gpt-4-32k-0314')
+  gpt432k0314,
+  @JsonValue('gpt-4-32k-0613')
+  gpt432k0613,
   @JsonValue('gpt-3.5-turbo')
   gpt35Turbo,
   @JsonValue('gpt-3.5-turbo-16k')
   gpt35Turbo16k,
-  @JsonValue('gpt-3.5-turbo-16k-0613')
-  gpt35Turbo16k0613,
-  @JsonValue('gpt-3.5-turbo-0125')
-  gpt35Turbo0125,
   @JsonValue('gpt-3.5-turbo-0613')
   gpt35Turbo0613,
   @JsonValue('gpt-3.5-turbo-1106')
   gpt35Turbo1106,
+  @JsonValue('gpt-3.5-turbo-0125')
+  gpt35Turbo0125,
+  @JsonValue('gpt-3.5-turbo-16k-0613')
+  gpt35Turbo16k0613,
 }
 
 // ==========================================
---FILE---
@@ -434,46 +434,67 @@ Map<String, dynamic> _$$ChatCompletionModelEnumerationImplToJson(
     };
 
 const _$ChatCompletionModelsEnumMap = {
-  ChatCompletionModels.chatgpt4oLatest: 'chatgpt-4o-latest',
-  ChatCompletionModels.gpt4: 'gpt-4',
-  ChatCompletionModels.gpt432k: 'gpt-4-32k',
-  ChatCompletionModels.gpt432k0314: 'gpt-4-32k-0314',
-  ChatCompletionModels.gpt432k0613: 'gpt-4-32k-0613',
-  ChatCompletionModels.gpt40125Preview: 'gpt-4-0125-preview',
-  ChatCompletionModels.gpt40314: 'gpt-4-0314',
-  ChatCompletionModels.gpt40613: 'gpt-4-0613',
-  ChatCompletionModels.gpt41106Preview: 'gpt-4-1106-preview',
-  ChatCompletionModels.gpt4Turbo: 'gpt-4-turbo',
-  ChatCompletionModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
-  ChatCompletionModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
-  ChatCompletionModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  ChatCompletionModels.gpt41: 'gpt-4.1',
+  ChatCompletionModels.gpt41Mini: 'gpt-4.1-mini',
+  ChatCompletionModels.gpt41Nano: 'gpt-4.1-nano',
+  ChatCompletionModels.gpt4120250414: 'gpt-4.1-2025-04-14',
+  ChatCompletionModels.gpt41Mini20250414: 'gpt-4.1-mini-2025-04-14',
+  ChatCompletionModels.gpt41Nano20250414: 'gpt-4.1-nano-2025-04-14',
+  ChatCompletionModels.o4Mini: 'o4-mini',
+  ChatCompletionModels.o4Mini20250416: 'o4-mini-2025-04-16',
+  ChatCompletionModels.o3: 'o3',
+  ChatCompletionModels.o320250416: 'o3-2025-04-16',
+  ChatCompletionModels.o3Mini: 'o3-mini',
+  ChatCompletionModels.o3Mini20250131: 'o3-mini-2025-01-31',
+  ChatCompletionModels.o1: 'o1',
+  ChatCompletionModels.o120241217: 'o1-2024-12-17',
+  ChatCompletionModels.o1Preview: 'o1-preview',
+  ChatCompletionModels.o1Preview20240912: 'o1-preview-2024-09-12',
+  ChatCompletionModels.o1Mini: 'o1-mini',
+  ChatCompletionModels.o1Mini20240912: 'o1-mini-2024-09-12',
   ChatCompletionModels.gpt4o: 'gpt-4o',
-  ChatCompletionModels.gpt4o20240513: 'gpt-4o-2024-05-13',
-  ChatCompletionModels.gpt4o20240806: 'gpt-4o-2024-08-06',
   ChatCompletionModels.gpt4o20241120: 'gpt-4o-2024-11-20',
+  ChatCompletionModels.gpt4o20240806: 'gpt-4o-2024-08-06',
+  ChatCompletionModels.gpt4o20240513: 'gpt-4o-2024-05-13',
   ChatCompletionModels.gpt4oAudioPreview: 'gpt-4o-audio-preview',
   ChatCompletionModels.gpt4oAudioPreview20241001:
       'gpt-4o-audio-preview-2024-10-01',
   ChatCompletionModels.gpt4oAudioPreview20241217:
       'gpt-4o-audio-preview-2024-12-17',
-  ChatCompletionModels.gpt4oMini: 'gpt-4o-mini',
-  ChatCompletionModels.gpt4oMini20240718: 'gpt-4o-mini-2024-07-18',
+  ChatCompletionModels.gpt4oAudioPreview20250603:
+      'gpt-4o-audio-preview-2025-06-03',
   ChatCompletionModels.gpt4oMiniAudioPreview: 'gpt-4o-mini-audio-preview',
   ChatCompletionModels.gpt4oMiniAudioPreview20241217:
       'gpt-4o-mini-audio-preview-2024-12-17',
+  ChatCompletionModels.gpt4oSearchPreview: 'gpt-4o-search-preview',
+  ChatCompletionModels.gpt4oMiniSearchPreview: 'gpt-4o-mini-search-preview',
+  ChatCompletionModels.gpt4oSearchPreview20250311:
+      'gpt-4o-search-preview-2025-03-11',
+  ChatCompletionModels.gpt4oMiniSearchPreview20250311:
+      'gpt-4o-mini-search-preview-2025-03-11',
+  ChatCompletionModels.chatgpt4oLatest: 'chatgpt-4o-latest',
+  ChatCompletionModels.codexMiniLatest: 'codex-mini-latest',
+  ChatCompletionModels.gpt4oMini: 'gpt-4o-mini',
+  ChatCompletionModels.gpt4oMini20240718: 'gpt-4o-mini-2024-07-18',
+  ChatCompletionModels.gpt4Turbo: 'gpt-4-turbo',
+  ChatCompletionModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
+  ChatCompletionModels.gpt40125Preview: 'gpt-4-0125-preview',
+  ChatCompletionModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
+  ChatCompletionModels.gpt41106Preview: 'gpt-4-1106-preview',
+  ChatCompletionModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  ChatCompletionModels.gpt4: 'gpt-4',
+  ChatCompletionModels.gpt40314: 'gpt-4-0314',
+  ChatCompletionModels.gpt40613: 'gpt-4-0613',
+  ChatCompletionModels.gpt432k: 'gpt-4-32k',
+  ChatCompletionModels.gpt432k0314: 'gpt-4-32k-0314',
+  ChatCompletionModels.gpt432k0613: 'gpt-4-32k-0613',
   ChatCompletionModels.gpt35Turbo: 'gpt-3.5-turbo',
   ChatCompletionModels.gpt35Turbo16k: 'gpt-3.5-turbo-16k',
-  ChatCompletionModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
-  ChatCompletionModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
   ChatCompletionModels.gpt35Turbo0301: 'gpt-3.5-turbo-0301',
   ChatCompletionModels.gpt35Turbo0613: 'gpt-3.5-turbo-0613',
   ChatCompletionModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
-  ChatCompletionModels.o1: 'o1',
-  ChatCompletionModels.o120241217: 'o1-2024-12-17',
-  ChatCompletionModels.o1Mini: 'o1-mini',
-  ChatCompletionModels.o1Mini20240912: 'o1-mini-2024-09-12',
-  ChatCompletionModels.o1Preview: 'o1-preview',
-  ChatCompletionModels.o1Preview20240912: 'o1-preview-2024-09-12',
+  ChatCompletionModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
+  ChatCompletionModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
 };
 
 _$ChatCompletionModelStringImpl _$$ChatCompletionModelStringImplFromJson(
@@ -1881,6 +1902,7 @@ Map<String, dynamic> _$$CreateImageRequestModelEnumerationImplToJson(
 const _$ImageModelsEnumMap = {
   ImageModels.dallE2: 'dall-e-2',
   ImageModels.dallE3: 'dall-e-3',
+  ImageModels.gptImage1: 'gpt-image-1',
 };
 
 _$CreateImageRequestModelStringImpl
@@ -2393,30 +2415,42 @@ Map<String, dynamic> _$$AssistantModelEnumerationImplToJson(
     };
 
 const _$AssistantModelsEnumMap = {
-  AssistantModels.gpt4: 'gpt-4',
-  AssistantModels.gpt432k: 'gpt-4-32k',
-  AssistantModels.gpt432k0314: 'gpt-4-32k-0314',
-  AssistantModels.gpt432k0613: 'gpt-4-32k-0613',
-  AssistantModels.gpt40125Preview: 'gpt-4-0125-preview',
-  AssistantModels.gpt40314: 'gpt-4-0314',
-  AssistantModels.gpt40613: 'gpt-4-0613',
-  AssistantModels.gpt41106Preview: 'gpt-4-1106-preview',
-  AssistantModels.gpt4Turbo: 'gpt-4-turbo',
-  AssistantModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
-  AssistantModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
-  AssistantModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  AssistantModels.gpt41: 'gpt-4.1',
+  AssistantModels.gpt41Mini: 'gpt-4.1-mini',
+  AssistantModels.gpt41Nano: 'gpt-4.1-nano',
+  AssistantModels.gpt4120250414: 'gpt-4.1-2025-04-14',
+  AssistantModels.gpt41Mini20250414: 'gpt-4.1-mini-2025-04-14',
+  AssistantModels.gpt41Nano20250414: 'gpt-4.1-nano-2025-04-14',
+  AssistantModels.o3Mini: 'o3-mini',
+  AssistantModels.o3Mini20250131: 'o3-mini-2025-01-31',
+  AssistantModels.o1: 'o1',
+  AssistantModels.o120241217: 'o1-2024-12-17',
   AssistantModels.gpt4o: 'gpt-4o',
-  AssistantModels.gpt4o20240513: 'gpt-4o-2024-05-13',
-  AssistantModels.gpt4o20240806: 'gpt-4o-2024-08-06',
   AssistantModels.gpt4o20241120: 'gpt-4o-2024-11-20',
+  AssistantModels.gpt4o20240806: 'gpt-4o-2024-08-06',
+  AssistantModels.gpt4o20240513: 'gpt-4o-2024-05-13',
   AssistantModels.gpt4oMini: 'gpt-4o-mini',
   AssistantModels.gpt4oMini20240718: 'gpt-4o-mini-2024-07-18',
+  AssistantModels.gpt45Preview: 'gpt-4.5-preview',
+  AssistantModels.gpt45Preview20250227: 'gpt-4.5-preview-2025-02-27',
+  AssistantModels.gpt4Turbo: 'gpt-4-turbo',
+  AssistantModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
+  AssistantModels.gpt40125Preview: 'gpt-4-0125-preview',
+  AssistantModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
+  AssistantModels.gpt41106Preview: 'gpt-4-1106-preview',
+  AssistantModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  AssistantModels.gpt4: 'gpt-4',
+  AssistantModels.gpt40314: 'gpt-4-0314',
+  AssistantModels.gpt40613: 'gpt-4-0613',
+  AssistantModels.gpt432k: 'gpt-4-32k',
+  AssistantModels.gpt432k0314: 'gpt-4-32k-0314',
+  AssistantModels.gpt432k0613: 'gpt-4-32k-0613',
   AssistantModels.gpt35Turbo: 'gpt-3.5-turbo',
   AssistantModels.gpt35Turbo16k: 'gpt-3.5-turbo-16k',
-  AssistantModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
-  AssistantModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
   AssistantModels.gpt35Turbo0613: 'gpt-3.5-turbo-0613',
   AssistantModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
+  AssistantModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
+  AssistantModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
 };
 
 _$AssistantModelStringImpl _$$AssistantModelStringImplFromJson(
@@ -3009,30 +3043,43 @@ Map<String, dynamic> _$$CreateRunRequestModelEnumerationImplToJson(
     };
 
 const _$RunModelsEnumMap = {
-  RunModels.gpt4: 'gpt-4',
-  RunModels.gpt432k: 'gpt-4-32k',
-  RunModels.gpt432k0314: 'gpt-4-32k-0314',
-  RunModels.gpt432k0613: 'gpt-4-32k-0613',
-  RunModels.gpt40125Preview: 'gpt-4-0125-preview',
-  RunModels.gpt40314: 'gpt-4-0314',
-  RunModels.gpt40613: 'gpt-4-0613',
-  RunModels.gpt41106Preview: 'gpt-4-1106-preview',
-  RunModels.gpt4Turbo: 'gpt-4-turbo',
-  RunModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
-  RunModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
-  RunModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  RunModels.gpt41: 'gpt-4.1',
+  RunModels.gpt41Mini: 'gpt-4.1-mini',
+  RunModels.gpt41Nano: 'gpt-4.1-nano',
+  RunModels.gpt4120250414: 'gpt-4.1-2025-04-14',
+  RunModels.gpt41Mini20250414: 'gpt-4.1-mini-2025-04-14',
+  RunModels.gpt41Nano20250414: 'gpt-4.1-nano-2025-04-14',
+  RunModels.o3Mini: 'o3-mini',
+  RunModels.o3Mini20250131: 'o3-mini-2025-01-31',
+  RunModels.o1: 'o1',
+  RunModels.o120241217: 'o1-2024-12-17',
   RunModels.gpt4o: 'gpt-4o',
-  RunModels.gpt4o20240513: 'gpt-4o-2024-05-13',
-  RunModels.gpt4o20240806: 'gpt-4o-2024-08-06',
   RunModels.gpt4o20241120: 'gpt-4o-2024-11-20',
+  RunModels.gpt4o20240806: 'gpt-4o-2024-08-06',
+  RunModels.gpt4o20240513: 'gpt-4o-2024-05-13',
   RunModels.gpt4oMini: 'gpt-4o-mini',
   RunModels.gpt4oMini20240718: 'gpt-4o-mini-2024-07-18',
+  RunModels.gpt45Preview: 'gpt-4.5-preview',
+  RunModels.gpt45Preview20250227: 'gpt-4.5-preview-2025-02-27',
+  RunModels.gpt4Turbo: 'gpt-4-turbo',
+  RunModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
+  RunModels.gpt40125Preview: 'gpt-4-0125-preview',
+  RunModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
+  RunModels.gpt41106Preview: 'gpt-4-1106-preview',
+  RunModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  RunModels.gpt4: 'gpt-4',
+  RunModels.gpt40314: 'gpt-4-0314',
+  RunModels.gpt40613: 'gpt-4-0613',
+  RunModels.gpt432k: 'gpt-4-32k',
+  RunModels.gpt432k0314: 'gpt-4-32k-0314',
+  RunModels.gpt432k0613: 'gpt-4-32k-0613',
   RunModels.gpt35Turbo: 'gpt-3.5-turbo',
   RunModels.gpt35Turbo16k: 'gpt-3.5-turbo-16k',
-  RunModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
-  RunModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
   RunModels.gpt35Turbo0613: 'gpt-3.5-turbo-0613',
   RunModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
+  RunModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
+  RunModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
+  RunModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
 };
 
 _$CreateRunRequestModelStringImpl _$$CreateRunRequestModelStringImplFromJson(
@@ -3305,30 +3352,42 @@ Map<String, dynamic> _$$ThreadAndRunModelEnumerationImplToJson(
     };
 
 const _$ThreadAndRunModelsEnumMap = {
-  ThreadAndRunModels.gpt4: 'gpt-4',
-  ThreadAndRunModels.gpt432k: 'gpt-4-32k',
-  ThreadAndRunModels.gpt432k0314: 'gpt-4-32k-0314',
-  ThreadAndRunModels.gpt432k0613: 'gpt-4-32k-0613',
-  ThreadAndRunModels.gpt40125Preview: 'gpt-4-0125-preview',
-  ThreadAndRunModels.gpt40314: 'gpt-4-0314',
-  ThreadAndRunModels.gpt40613: 'gpt-4-0613',
-  ThreadAndRunModels.gpt41106Preview: 'gpt-4-1106-preview',
-  ThreadAndRunModels.gpt4Turbo: 'gpt-4-turbo',
-  ThreadAndRunModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
-  ThreadAndRunModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
-  ThreadAndRunModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  ThreadAndRunModels.gpt41: 'gpt-4.1',
+  ThreadAndRunModels.gpt41Mini: 'gpt-4.1-mini',
+  ThreadAndRunModels.gpt41Nano: 'gpt-4.1-nano',
+  ThreadAndRunModels.gpt4120250414: 'gpt-4.1-2025-04-14',
+  ThreadAndRunModels.gpt41Mini20250414: 'gpt-4.1-mini-2025-04-14',
+  ThreadAndRunModels.gpt41Nano20250414: 'gpt-4.1-nano-2025-04-14',
+  ThreadAndRunModels.o3Mini: 'o3-mini',
+  ThreadAndRunModels.o3Mini20250131: 'o3-mini-2025-01-31',
+  ThreadAndRunModels.o1: 'o1',
+  ThreadAndRunModels.o120241217: 'o1-2024-12-17',
   ThreadAndRunModels.gpt4o: 'gpt-4o',
-  ThreadAndRunModels.gpt4o20240513: 'gpt-4o-2024-05-13',
-  ThreadAndRunModels.gpt4o20240806: 'gpt-4o-2024-08-06',
   ThreadAndRunModels.gpt4o20241120: 'gpt-4o-2024-11-20',
+  ThreadAndRunModels.gpt4o20240806: 'gpt-4o-2024-08-06',
+  ThreadAndRunModels.gpt4o20240513: 'gpt-4o-2024-05-13',
   ThreadAndRunModels.gpt4oMini: 'gpt-4o-mini',
   ThreadAndRunModels.gpt4oMini20240718: 'gpt-4o-mini-2024-07-18',
+  ThreadAndRunModels.gpt45Preview: 'gpt-4.5-preview',
+  ThreadAndRunModels.gpt45Preview20250227: 'gpt-4.5-preview-2025-02-27',
+  ThreadAndRunModels.gpt4Turbo: 'gpt-4-turbo',
+  ThreadAndRunModels.gpt4Turbo20240409: 'gpt-4-turbo-2024-04-09',
+  ThreadAndRunModels.gpt40125Preview: 'gpt-4-0125-preview',
+  ThreadAndRunModels.gpt4TurboPreview: 'gpt-4-turbo-preview',
+  ThreadAndRunModels.gpt41106Preview: 'gpt-4-1106-preview',
+  ThreadAndRunModels.gpt4VisionPreview: 'gpt-4-vision-preview',
+  ThreadAndRunModels.gpt4: 'gpt-4',
+  ThreadAndRunModels.gpt40314: 'gpt-4-0314',
+  ThreadAndRunModels.gpt40613: 'gpt-4-0613',
+  ThreadAndRunModels.gpt432k: 'gpt-4-32k',
+  ThreadAndRunModels.gpt432k0314: 'gpt-4-32k-0314',
+  ThreadAndRunModels.gpt432k0613: 'gpt-4-32k-0613',
   ThreadAndRunModels.gpt35Turbo: 'gpt-3.5-turbo',
   ThreadAndRunModels.gpt35Turbo16k: 'gpt-3.5-turbo-16k',
-  ThreadAndRunModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
-  ThreadAndRunModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
   ThreadAndRunModels.gpt35Turbo0613: 'gpt-3.5-turbo-0613',
   ThreadAndRunModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
+  ThreadAndRunModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
+  ThreadAndRunModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
 };
 
 _$ThreadAndRunModelStringImpl _$$ThreadAndRunModelStringImplFromJson(

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately states the PR updates the OpenAPI spec with latest model lists, which matches the code changes that add new model variants (gpt-4.1, o3, o1 series) and reorder existing models across multiple enum definitions.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description correctly describes updating the model catalog, and the code changes consistently update model enums in the OpenAPI spec, Dart type definitions, and generated mapping code across all relevant files.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description accurately reflects the code changes - updating the curated OpenAPI specification with the latest OpenAI model lists, including new model variants and maintaining consistency across all generated code files.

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
