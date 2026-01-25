# PR Annotation: 3122404357

## 📊 PR Metadata

- **PR ID:** 3122404357
- **PR Number:** #716
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/davidmigloz/langchain_dart/pull/716

## 📈 Code Change Statistics

- **Files Changed:** 24
  - Source files: 16
  - Test files: 4
  - Doc files: 1
  - Config files: 3
- **Lines:** +3034 / -213 (total churn: 3247)
- **File types:** .dart:20|.yaml:3|.md:1

---

## 📝 PR Title

```
feat: Add support for web search, gpt-image-1 and list chat completions
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.github/workflows/test.yaml|packages/openai_dart/README.md|packages/openai_dart/lib/src/generated/client.dart|packages/openai_dart/lib/src/generated/schema/annotation.dart|packages/openai_dart/lib/src/generated/schema/chat_completion_list.dart|packages/openai_dart/lib/src/generated/schema/chat_completion_message.dart|packages/openai_dart/lib/src/generated/schema/chat_completion_metadata.dart|packages/openai_dart/lib/src/generated/schema/create_chat_completion_request.dart|packages/openai_dart/lib/src/generated/schema/create_completion_request.dart|packages/openai_dart/lib/src/generated/schema/create_image_request.dart|packages/openai_dart/lib/src/generated/schema/create_run_request.dart|packages/openai_dart/lib/src/generated/schema/schema.dart|packages/openai_dart/lib/src/generated/schema/schema.freezed.dart|packages/openai_dart/lib/src/generated/schema/schema.g.dart|packages/openai_dart/lib/src/generated/schema/service_tier.dart|packages/openai_dart/lib/src/generated/schema/web_search_context_size.dart|packages/openai_dart/lib/src/generated/schema/web_search_location.dart|packages/openai_dart/lib/src/generated/schema/web_search_options.dart|packages/openai_dart/oas/openapi_curated.yaml|packages/openai_dart/pubspec.yaml|packages/openai_dart/test/openai_client_chat_test.dart|packages/openai_dart/test/openai_client_completions_test.dart|packages/openai_dart/test/openai_client_embeddings_test.dart|packages/openai_dart/test/openai_client_images_test.dart

---

## 🔧 Code Patches (Full Diffs)

@@ -37,12 +37,10 @@ jobs:
           flutter config --no-analytics
           dart --disable-analytics
 
-      - name: Clear pub cache
-        run: flutter pub cache clean
-
       - name: Install Melos
         uses: bluefireteam/melos-action@b7f0b37c25d61616d8eda5d1b0fcf4b17e4e3b09
         with:
+          melos-version: '7.0.0-dev.9'
           run-bootstrap: false
 
       - name: Bootstrap
---FILE---
@@ -175,7 +175,7 @@ You can either provide the image URL:
 final res = await client.createChatCompletion(
   request: CreateChatCompletionRequest(
     model: ChatCompletionModel.model(
-      ChatCompletionModels.gpt4VisionPreview,
+      ChatCompletionModels.gpt4o,
     ),
     messages: [
       ChatCompletionMessage.system(
@@ -553,6 +553,12 @@ final stream = client.createChatCompletionStream(
 );
 ```
 
+**List stored completions:**
+
+```dart
+final res = await client.listChatCompletions();
+```
+
 **Function calling:** (deprecated in favor of tools)
 
 ```dart
@@ -823,15 +829,11 @@ Related guide: [Image generation](https://platform.openai.com/docs/guides/images
 ```dart
 final res = await client.createImage(
   request: CreateImageRequest(
-    model: CreateImageRequestModel.model(ImageModels.dallE3),
+    model: CreateImageRequestModel.model(ImageModels.gptImage1),
     prompt: 'A cute baby sea otter',
-    quality: ImageQuality.hd,
-    size: ImageSize.v1024x1792,
-    style: ImageStyle.natural,
   ),
 );
-print(res.data.first.url);
-// https://oaidalleapiprodscus.blob.core.windows.net/private/...
+print(res.data.first.b64Json);
 ```
 
 ### Models
---FILE---
@@ -365,6 +365,51 @@ class OpenAIClient {
     );
   }
 
+  // ------------------------------------------
+  // METHOD: listChatCompletions
+  // ------------------------------------------
+
+  /// List chat completions
+  ///
+  /// List stored Chat Completions. Only Chat Completions that have been stored
+  /// with the `store` parameter set to `true` will be returned.
+  ///
+  /// `model`: The model used to generate the Chat Completions.
+  ///
+  /// `metadata`: A list of metadata keys to filter the Chat Completions by. Example: `metadata[key1]=value1&metadata[key2]=value2`
+  ///
+  /// `after`: Identifier for the last chat completion from the previous pagination request.
+  ///
+  /// `limit`: Number of Chat Completions to retrieve.
+  ///
+  /// `order`: Sort order for Chat Completions by timestamp. Use `asc` for ascending order or `desc` for descending order. Defaults to `asc`.
+  ///
+  /// `GET` `https://api.openai.com/v1/chat/completions`
+  Future<ChatCompletionList> listChatCompletions({
+    String? model,
+    ChatCompletionMetadata? metadata,
+    String? after,
+    int limit = 20,
+    String order = 'asc',
+  }) async {
+    final r = await makeRequest(
+      baseUrl: 'https://api.openai.com/v1',
+      path: '/chat/completions',
+      method: HttpMethod.get,
+      isMultipart: false,
+      requestType: '',
+      responseType: 'application/json',
+      queryParams: {
+        if (model != null) 'model': model,
+        if (metadata != null) 'metadata': metadata,
+        if (after != null) 'after': after,
+        'limit': limit,
+        'order': order,
+      },
+    );
+    return ChatCompletionList.fromJson(_jsonDecode(r));
+  }
+
   // ------------------------------------------
   // METHOD: createChatCompletion
   // ------------------------------------------
---FILE---
@@ -0,0 +1,106 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// CLASS: Annotation
+// ==========================================
+
+/// A URL citation when using web search.
+@freezed
+class Annotation with _$Annotation {
+  const Annotation._();
+
+  /// Factory constructor for Annotation
+  const factory Annotation({
+    /// The type of the URL citation. Always `url_citation`.
+    required AnnotationType type,
+
+    /// A URL citation when using web search.
+    @JsonKey(name: 'url_citation') required AnnotationUrlCitation urlCitation,
+  }) = _Annotation;
+
+  /// Object construction from a JSON representation
+  factory Annotation.fromJson(Map<String, dynamic> json) =>
+      _$AnnotationFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = ['type', 'url_citation'];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'type': type,
+      'url_citation': urlCitation,
+    };
+  }
+}
+
+// ==========================================
+// ENUM: AnnotationType
+// ==========================================
+
+/// The type of the URL citation. Always `url_citation`.
+enum AnnotationType {
+  @JsonValue('url_citation')
+  urlCitation,
+}
+
+// ==========================================
+// CLASS: AnnotationUrlCitation
+// ==========================================
+
+/// A URL citation when using web search.
+@freezed
+class AnnotationUrlCitation with _$AnnotationUrlCitation {
+  const AnnotationUrlCitation._();
+
+  /// Factory constructor for AnnotationUrlCitation
+  const factory AnnotationUrlCitation({
+    /// The index of the last character of the URL citation in the message.
+    @JsonKey(name: 'end_index', includeIfNull: false) int? endIndex,
+
+    /// The index of the first character of the URL citation in the message.
+    @JsonKey(name: 'start_index', includeIfNull: false) int? startIndex,
+
+    /// The URL of the web resource.
+    @JsonKey(includeIfNull: false) String? url,
+
+    /// The title of the web resource.
+    @JsonKey(includeIfNull: false) String? title,
+  }) = _AnnotationUrlCitation;
+
+  /// Object construction from a JSON representation
+  factory AnnotationUrlCitation.fromJson(Map<String, dynamic> json) =>
+      _$AnnotationUrlCitationFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = [
+    'end_index',
+    'start_index',
+    'url',
+    'title'
+  ];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'end_index': endIndex,
+      'start_index': startIndex,
+      'url': url,
+      'title': title,
+    };
+  }
+}
---FILE---
@@ -0,0 +1,72 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// CLASS: ChatCompletionList
+// ==========================================
+
+/// An object representing a list of chat completions.
+@freezed
+class ChatCompletionList with _$ChatCompletionList {
+  const ChatCompletionList._();
+
+  /// Factory constructor for ChatCompletionList
+  const factory ChatCompletionList({
+    /// The object type, which is always `list`.
+    required ChatCompletionListObject object,
+
+    /// The list of chat completions.
+    required List<CreateChatCompletionResponse> data,
+
+    /// The identifier of the first chat completion in the list.
+    @JsonKey(name: 'first_id', includeIfNull: false) String? firstId,
+
+    /// The identifier of the last chat completion in the list.
+    @JsonKey(name: 'last_id', includeIfNull: false) String? lastId,
+
+    /// Whether there are more chat completions available.
+    @JsonKey(name: 'has_more') required bool hasMore,
+  }) = _ChatCompletionList;
+
+  /// Object construction from a JSON representation
+  factory ChatCompletionList.fromJson(Map<String, dynamic> json) =>
+      _$ChatCompletionListFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = [
+    'object',
+    'data',
+    'first_id',
+    'last_id',
+    'has_more'
+  ];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'object': object,
+      'data': data,
+      'first_id': firstId,
+      'last_id': lastId,
+      'has_more': hasMore,
+    };
+  }
+}
+
+// ==========================================
+// ENUM: ChatCompletionListObject
+// ==========================================
+
+/// The object type, which is always `list`.
+enum ChatCompletionListObject {
+  @JsonValue('list')
+  list,
+}
---FILE---
@@ -100,6 +100,10 @@ sealed class ChatCompletionMessage with _$ChatCompletionMessage {
     @JsonKey(name: 'tool_calls', includeIfNull: false)
     ChatCompletionMessageToolCalls? toolCalls,
 
+    /// Annotations for the message, when applicable, as when using the
+    /// [web search tool](https://platform.openai.com/docs/guides/tools-web-search?api-mode=chat).
+    @JsonKey(includeIfNull: false) List<Annotation>? annotations,
+
     /// Deprecated and replaced by `tool_calls`. The name and arguments of a function that should be called, as generated by the model.
     @JsonKey(name: 'function_call', includeIfNull: false)
     ChatCompletionMessageFunctionCall? functionCall,
---FILE---
@@ -0,0 +1,13 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// TYPE: ChatCompletionMetadata
+// ==========================================
+
+/// Developer-defined tags and values used for filtering completions
+/// in the [dashboard](https://platform.openai.com/chat-completions).
+typedef ChatCompletionMetadata = Map<String, String>;
---FILE---
@@ -53,7 +53,6 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
     /// their existing frequency in the text so far, decreasing the model's
     /// likelihood to repeat the same line verbatim.
     @JsonKey(name: 'frequency_penalty', includeIfNull: false)
-    @Default(0.0)
     double? frequencyPenalty,
 
     /// Accepts a JSON object that maps tokens (specified by their token ID in the
@@ -90,7 +89,7 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
 
     /// How many chat completion choices to generate for each input message. Note that you will be charged based on
     /// the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.
-    @JsonKey(includeIfNull: false) @Default(1) int? n,
+    @JsonKey(includeIfNull: false) int? n,
 
     /// A list of modalities that the model may use to generate the completion.
     @JsonKey(includeIfNull: false) List<ChatCompletionModality>? modalities,
@@ -109,9 +108,12 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
     /// whether they appear in the text so far, increasing the model's likelihood
     /// to talk about new topics.
     @JsonKey(name: 'presence_penalty', includeIfNull: false)
-    @Default(0.0)
     double? presencePenalty,
 
+    /// This tool searches the web for relevant results to use in a response.
+    @JsonKey(name: 'web_search_options', includeIfNull: false)
+    WebSearchOptions? webSearchOptions,
+
     /// An object specifying the format that the model must output.
     ///
     /// Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
@@ -140,10 +142,10 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
     @JsonKey(includeIfNull: false) int? seed,
 
     /// Specifies the latency tier to use for processing the request. This parameter is relevant for customers
-    /// subscribed to the scale tier service:
-    ///   - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits
+    /// subscribed to the Flex Processing service:
+    ///   - If set to 'auto', and the Project is Flex Processing enabled, the system will utilize flex credits
     ///     until they are exhausted.
-    ///   - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the
+    ///   - If set to 'auto', and the Project is not Flex Processing enabled, the request will be processed using the
     ///     default service tier with a lower uptime SLA and no latency guarantee.
     ///   - If set to 'default', the request will be processed using the default service tier with a lower uptime
     ///     SLA and no latency guarantee.
@@ -172,15 +174,15 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
     /// What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
     ///
     /// We generally recommend altering this or `top_p` but not both.
-    @JsonKey(includeIfNull: false) @Default(1.0) double? temperature,
+    @JsonKey(includeIfNull: false) double? temperature,
 
     /// An alternative to sampling with temperature, called nucleus sampling,
     /// where the model considers the results of the tokens with top_p probability
     /// mass. So 0.1 means only the tokens comprising the top 10% probability mass
     /// are considered.
     ///
     /// We generally recommend altering this or `temperature` but not both.
-    @JsonKey(name: 'top_p', includeIfNull: false) @Default(1.0) double? topP,
+    @JsonKey(name: 'top_p', includeIfNull: false) double? topP,
 
     /// A list of tools the model may call. Currently, only functions are supported as a tool.
     /// Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are
@@ -254,6 +256,7 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
     'prediction',
     'audio',
     'presence_penalty',
+    'web_search_options',
     'response_format',
     'seed',
     'service_tier',
@@ -271,21 +274,16 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
   ];
 
   /// Validation constants
-  static const frequencyPenaltyDefaultValue = 0.0;
   static const frequencyPenaltyMinValue = -2.0;
   static const frequencyPenaltyMaxValue = 2.0;
   static const topLogprobsMinValue = 0;
   static const topLogprobsMaxValue = 20;
-  static const nDefaultValue = 1;
   static const nMinValue = 1;
   static const nMaxValue = 128;
-  static const presencePenaltyDefaultValue = 0.0;
   static const presencePenaltyMinValue = -2.0;
   static const presencePenaltyMaxValue = 2.0;
-  static const temperatureDefaultValue = 1.0;
   static const temperatureMinValue = 0.0;
   static const temperatureMaxValue = 2.0;
-  static const topPDefaultValue = 1.0;
   static const topPMinValue = 0.0;
   static const topPMaxValue = 1.0;
 
@@ -351,6 +349,7 @@ class CreateChatCompletionRequest with _$CreateChatCompletionRequest {
       'prediction': prediction,
       'audio': audio,
       'presence_penalty': presencePenalty,
+      'web_search_options': webSearchOptions,
       'response_format': responseFormat,
       'seed': seed,
       'service_tier': serviceTier,
@@ -549,10 +548,10 @@ class _ChatCompletionModelConverter
 // ==========================================
 
 /// Specifies the latency tier to use for processing the request. This parameter is relevant for customers
-/// subscribed to the scale tier service:
-///   - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits
+/// subscribed to the Flex Processing service:
+///   - If set to 'auto', and the Project is Flex Processing enabled, the system will utilize flex credits
 ///     until they are exhausted.
-///   - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the
+///   - If set to 'auto', and the Project is not Flex Processing enabled, the request will be processed using the
 ///     default service tier with a lower uptime SLA and no latency guarantee.
 ///   - If set to 'default', the request will be processed using the default service tier with a lower uptime
 ///     SLA and no latency guarantee.
@@ -564,6 +563,8 @@ enum CreateChatCompletionRequestServiceTier {
   auto,
   @JsonValue('default')
   vDefault,
+  @JsonValue('flex')
+  flex,
 }
 
 // ==========================================
---FILE---
@@ -39,7 +39,6 @@ class CreateCompletionRequest with _$CreateCompletionRequest {
     /// their existing frequency in the text so far, decreasing the model's
     /// likelihood to repeat the same line verbatim.
     @JsonKey(name: 'frequency_penalty', includeIfNull: false)
-    @Default(0.0)
     double? frequencyPenalty,
 
     /// Modify the likelihood of specified tokens appearing in the completion.
@@ -65,13 +64,12 @@ class CreateCompletionRequest with _$CreateCompletionRequest {
     /// How many completions to generate for each prompt.
     ///
     /// **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
-    @JsonKey(includeIfNull: false) @Default(1) int? n,
+    @JsonKey(includeIfNull: false) int? n,
 
     /// Number between -2.0 and 2.0. Positive values penalize new tokens based on
     /// whether they appear in the text so far, increasing the model's likelihood
     /// to talk about new topics.
     @JsonKey(name: 'presence_penalty', includeIfNull: false)
-    @Default(0.0)
     double? presencePenalty,
 
     /// If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
@@ -99,15 +97,15 @@ class CreateCompletionRequest with _$CreateCompletionRequest {
     /// What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
     ///
     /// We generally recommend altering this or `top_p` but not both.
-    @JsonKey(includeIfNull: false) @Default(1.0) double? temperature,
+    @JsonKey(includeIfNull: false) double? temperature,
 
     /// An alternative to sampling with temperature, called nucleus sampling,
     /// where the model considers the results of the tokens with top_p probability
     /// mass. So 0.1 means only the tokens comprising the top 10% probability mass
     /// are considered.
     ///
     /// We generally recommend altering this or `temperature` but not both.
-    @JsonKey(name: 'top_p', includeIfNull: false) @Default(1.0) double? topP,
+    @JsonKey(name: 'top_p', includeIfNull: false) double? topP,
 
     /// A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](https://platform.openai.com/docs/guides/safety-best-practices#end-user-ids).
     @JsonKey(includeIfNull: false) String? user,
@@ -142,23 +140,18 @@ class CreateCompletionRequest with _$CreateCompletionRequest {
   /// Validation constants
   static const bestOfMinValue = 0;
   static const bestOfMaxValue = 20;
-  static const frequencyPenaltyDefaultValue = 0.0;
   static const frequencyPenaltyMinValue = -2.0;
   static const frequencyPenaltyMaxValue = 2.0;
   static const logprobsMinValue = 0;
   static const logprobsMaxValue = 5;
   static const maxTokensDefaultValue = 16;
   static const maxTokensMinValue = 0;
-  static const nDefaultValue = 1;
   static const nMinValue = 1;
   static const nMaxValue = 128;
-  static const presencePenaltyDefaultValue = 0.0;
   static const presencePenaltyMinValue = -2.0;
   static const presencePenaltyMaxValue = 2.0;
-  static const temperatureDefaultValue = 1.0;
   static const temperatureMinValue = 0.0;
   static const temperatureMaxValue = 2.0;
-  static const topPDefaultValue = 1.0;
   static const topPMinValue = 0.0;
   static const topPMaxValue = 1.0;
 
---FILE---
@@ -18,43 +18,78 @@ class CreateImageRequest with _$CreateImageRequest {
     /// A text description of the desired image(s). The maximum length is 1000 characters for `dall-e-2` and 4000 characters for `dall-e-3`.
     required String prompt,
 
-    /// The model to use for image generation.
+    /// The model to use for image generation. One of `dall-e-2`, `dall-e-3`, or `gpt-image-1`. Defaults to `dall-e-2` unless a parameter specific to `gpt-image-1` is used.
     @_CreateImageRequestModelConverter()
     @JsonKey(includeIfNull: false)
-    @Default(
-      CreateImageRequestModelString('dall-e-2'),
-    )
     CreateImageRequestModel? model,
 
     /// The number of images to generate. Must be between 1 and 10. For `dall-e-3`, only `n=1` is supported.
-    @JsonKey(includeIfNull: false) @Default(1) int? n,
-
-    /// The quality of the image that will be generated. `hd` creates images with finer details and greater consistency across the image. This param is only supported for `dall-e-3`.
-    @Default(ImageQuality.standard) ImageQuality quality,
+    @JsonKey(includeIfNull: false) int? n,
+
+    /// The quality of the image that will be generated.
+    ///
+    /// - `auto` (default value) will automatically select the best quality for the given model.
+    /// - `high`, `medium` and `low` are supported for `gpt-image-1`.
+    /// - `hd` and `standard` are supported for `dall-e-3`.
+    /// - `standard` is the only option for `dall-e-2`.
+    @JsonKey(
+      includeIfNull: false,
+      unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
+    )
+    ImageQuality? quality,
 
-    /// The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
+    /// The format in which generated images with `dall-e-2` and `dall-e-3` are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated. This parameter isn't supported for `gpt-image-1` which will always return base64-encoded images.
     @JsonKey(
       name: 'response_format',
       includeIfNull: false,
       unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
     )
-    @Default(ImageResponseFormat.url)
     ImageResponseFormat? responseFormat,
 
-    /// The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`. Must be one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3` models.
+    /// The format in which the generated images are returned. This parameter is only supported for `gpt-image-1`. Must be one of `png`, `jpeg`, or `webp`.
+    @JsonKey(
+      name: 'output_format',
+      includeIfNull: false,
+      unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
+    )
+    ImageOutputFormat? outputFormat,
+
+    /// The compression level (0-100%) for the generated images. This parameter is only supported for `gpt-image-1` with the `webp` or `jpeg` output formats, and defaults to 100.
+    @JsonKey(name: 'output_compression', includeIfNull: false)
+    int? outputCompression,
+
+    /// The size of the generated images. Must be one of `1024x1024`, `1536x1024` (landscape), `1024x1536` (portrait), or `auto` (default value) for `gpt-image-1`, one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`, and one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3`.
     @JsonKey(
       includeIfNull: false,
       unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
     )
-    @Default(ImageSize.v1024x1024)
     ImageSize? size,
 
-    /// The style of the generated images. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images. This param is only supported for `dall-e-3`.
+    /// Control the content-moderation level for images generated by `gpt-image-1`. Must be either `low` for less restrictive filtering or `auto` (default value).
+    @JsonKey(
+      includeIfNull: false,
+      unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
+    )
+    ImageModeration? moderation,
+
+    /// Allows to set transparency for the background of the generated image(s).
+    /// This parameter is only supported for `gpt-image-1`. Must be one of
+    /// `transparent`, `opaque` or `auto` (default value). When `auto` is used, the
+    /// model will automatically determine the best background for the image.
+    ///
+    /// If `transparent`, the output format needs to support transparency, so it
+    /// should be set to either `png` (default value) or `webp`.
+    @JsonKey(
+      includeIfNull: false,
+      unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
+    )
+    ImageBackground? background,
+
+    /// The style of the generated images. This parameter is only supported for `dall-e-3`. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images.
     @JsonKey(
       includeIfNull: false,
       unknownEnumValue: JsonKey.nullForUndefinedEnumValue,
     )
-    @Default(ImageStyle.vivid)
     ImageStyle? style,
 
     /// A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](https://platform.openai.com/docs/guides/safety-best-practices#end-user-ids).
@@ -72,13 +107,16 @@ class CreateImageRequest with _$CreateImageRequest {
     'n',
     'quality',
     'response_format',
+    'output_format',
+    'output_compression',
     'size',
+    'moderation',
+    'background',
     'style',
     'user'
   ];
 
   /// Validation constants
-  static const nDefaultValue = 1;
   static const nMinValue = 1;
   static const nMaxValue = 10;
 
@@ -101,7 +139,11 @@ class CreateImageRequest with _$CreateImageRequest {
       'n': n,
       'quality': quality,
       'response_format': responseFormat,
+      'output_format': outputFormat,
+      'output_compression': outputCompression,
       'size': size,
+      'moderation': moderation,
+      'background': background,
       'style': style,
       'user': user,
     };
@@ -126,7 +168,7 @@ enum ImageModels {
 // CLASS: CreateImageRequestModel
 // ==========================================
 
-/// The model to use for image generation.
+/// The model to use for image generation. One of `dall-e-2`, `dall-e-3`, or `gpt-image-1`. Defaults to `dall-e-2` unless a parameter specific to `gpt-image-1` is used.
 @freezed
 sealed class CreateImageRequestModel with _$CreateImageRequestModel {
   const CreateImageRequestModel._();
@@ -166,7 +208,9 @@ class _CreateImageRequestModelConverter
     if (data is String) {
       return CreateImageRequestModelString(data);
     }
-    return CreateImageRequestModelString('dall-e-2');
+    throw Exception(
+      'Unexpected value for CreateImageRequestModel: $data',
+    );
   }
 
   @override
@@ -184,49 +228,114 @@ class _CreateImageRequestModelConverter
 // ENUM: ImageQuality
 // ==========================================
 
-/// The quality of the image that will be generated. `hd` creates images with finer details and greater consistency across the image. This param is only supported for `dall-e-3`.
+/// The quality of the image that will be generated.
+///
+/// - `auto` (default value) will automatically select the best quality for the given model.
+/// - `high`, `medium` and `low` are supported for `gpt-image-1`.
+/// - `hd` and `standard` are supported for `dall-e-3`.
+/// - `standard` is the only option for `dall-e-2`.
 enum ImageQuality {
   @JsonValue('standard')
   standard,
   @JsonValue('hd')
   hd,
+  @JsonValue('low')
+  low,
+  @JsonValue('medium')
+  medium,
+  @JsonValue('high')
+  high,
+  @JsonValue('auto')
+  auto,
 }
 
 // ==========================================
 // ENUM: ImageResponseFormat
 // ==========================================
 
-/// The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
+/// The format in which generated images with `dall-e-2` and `dall-e-3` are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated. This parameter isn't supported for `gpt-image-1` which will always return base64-encoded images.
 enum ImageResponseFormat {
   @JsonValue('url')
   url,
   @JsonValue('b64_json')
   b64Json,
 }
 
+// ==========================================
+// ENUM: ImageOutputFormat
+// ==========================================
+
+/// The format in which the generated images are returned. This parameter is only supported for `gpt-image-1`. Must be one of `png`, `jpeg`, or `webp`.
+enum ImageOutputFormat {
+  @JsonValue('png')
+  png,
+  @JsonValue('jpeg')
+  jpeg,
+  @JsonValue('webp')
+  webp,
+}
+
 // ==========================================
 // ENUM: ImageSize
 // ==========================================
 
-/// The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`. Must be one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3` models.
+/// The size of the generated images. Must be one of `1024x1024`, `1536x1024` (landscape), `1024x1536` (portrait), or `auto` (default value) for `gpt-image-1`, one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`, and one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3`.
 enum ImageSize {
+  @JsonValue('auto')
+  auto,
+  @JsonValue('1024x1024')
+  v1024x1024,
+  @JsonValue('1536x1024')
+  v1536x1024,
+  @JsonValue('1024x1536')
+  v1024x1536,
   @JsonValue('256x256')
   v256x256,
   @JsonValue('512x512')
   v512x512,
-  @JsonValue('1024x1024')
-  v1024x1024,
   @JsonValue('1792x1024')
   v1792x1024,
   @JsonValue('1024x1792')
   v1024x1792,
 }
 
+// ==========================================
+// ENUM: ImageModeration
+// ==========================================
+
+/// Control the content-moderation level for images generated by `gpt-image-1`. Must be either `low` for less restrictive filtering or `auto` (default value).
+enum ImageModeration {
+  @JsonValue('low')
+  low,
+  @JsonValue('auto')
+  auto,
+}
+
+// ==========================================
+// ENUM: ImageBackground
+// ==========================================
+
+/// Allows to set transparency for the background of the generated image(s).
+/// This parameter is only supported for `gpt-image-1`. Must be one of
+/// `transparent`, `opaque` or `auto` (default value). When `auto` is used, the
+/// model will automatically determine the best background for the image.
+///
+/// If `transparent`, the output format needs to support transparency, so it
+/// should be set to either `png` (default value) or `webp`.
+enum ImageBackground {
+  @JsonValue('transparent')
+  transparent,
+  @JsonValue('opaque')
+  opaque,
+  @JsonValue('auto')
+  auto,
+}
+
 // ==========================================
 // ENUM: ImageStyle
 // ==========================================
 
-/// The style of the generated images. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images. This param is only supported for `dall-e-3`.
+/// The style of the generated images. This parameter is only supported for `dall-e-3`. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images.
 enum ImageStyle {
   @JsonValue('vivid')
   vivid,
---FILE---
@@ -263,8 +263,6 @@ enum RunModels {
   gpt35Turbo0125,
   @JsonValue('gpt-3.5-turbo-16k-0613')
   gpt35Turbo16k0613,
-  @JsonValue('gpt-3.5-turbo-1106')
-  gpt35Turbo1106,
 }
 
 // ==========================================
---FILE---
@@ -31,6 +31,7 @@ part 'chat_completion_named_tool_choice.dart';
 part 'chat_completion_message_tool_calls.dart';
 part 'chat_completion_message_tool_call.dart';
 part 'chat_completion_modality.dart';
+part 'annotation.dart';
 part 'prediction_content.dart';
 part 'chat_completion_audio_options.dart';
 part 'chat_completion_audio_voice.dart';
@@ -48,6 +49,7 @@ part 'chat_completion_stream_response_choice.dart';
 part 'chat_completion_stream_response_delta.dart';
 part 'chat_completion_stream_message_function_call.dart';
 part 'chat_completion_stream_message_tool_call_chunk.dart';
+part 'chat_completion_list.dart';
 part 'completion_usage.dart';
 part 'completion_tokens_details.dart';
 part 'create_embedding_request.dart';
@@ -156,6 +158,10 @@ part 'batch_endpoint.dart';
 part 'batch_completion_window.dart';
 part 'batch.dart';
 part 'list_batches_response.dart';
+part 'chat_completion_metadata.dart';
+part 'web_search_options.dart';
+part 'web_search_context_size.dart';
+part 'web_search_location.dart';
 part 'chat_completion_message.dart';
 part 'chat_completion_message_content_part.dart';
 part 'response_format.dart';
---FILE---
@@ -15,14 +15,14 @@ _$CreateCompletionRequestImpl _$$CreateCompletionRequestImplFromJson(
       prompt: const _CompletionPromptConverter().fromJson(json['prompt']),
       bestOf: (json['best_of'] as num?)?.toInt(),
       echo: json['echo'] as bool? ?? false,
-      frequencyPenalty: (json['frequency_penalty'] as num?)?.toDouble() ?? 0.0,
+      frequencyPenalty: (json['frequency_penalty'] as num?)?.toDouble(),
       logitBias: (json['logit_bias'] as Map<String, dynamic>?)?.map(
         (k, e) => MapEntry(k, (e as num).toInt()),
       ),
       logprobs: (json['logprobs'] as num?)?.toInt(),
       maxTokens: (json['max_tokens'] as num?)?.toInt() ?? 16,
-      n: (json['n'] as num?)?.toInt() ?? 1,
-      presencePenalty: (json['presence_penalty'] as num?)?.toDouble() ?? 0.0,
+      n: (json['n'] as num?)?.toInt(),
+      presencePenalty: (json['presence_penalty'] as num?)?.toDouble(),
       seed: (json['seed'] as num?)?.toInt(),
       stop: const _CompletionStopConverter().fromJson(json['stop']),
       stream: json['stream'] as bool? ?? false,
@@ -31,8 +31,8 @@ _$CreateCompletionRequestImpl _$$CreateCompletionRequestImplFromJson(
           : ChatCompletionStreamOptions.fromJson(
               json['stream_options'] as Map<String, dynamic>),
       suffix: json['suffix'] as String?,
-      temperature: (json['temperature'] as num?)?.toDouble() ?? 1.0,
-      topP: (json['top_p'] as num?)?.toDouble() ?? 1.0,
+      temperature: (json['temperature'] as num?)?.toDouble(),
+      topP: (json['top_p'] as num?)?.toDouble(),
       user: json['user'] as String?,
     );
 
@@ -295,15 +295,15 @@ _$CreateChatCompletionRequestImpl _$$CreateChatCompletionRequestImplFromJson(
       metadata: (json['metadata'] as Map<String, dynamic>?)?.map(
         (k, e) => MapEntry(k, e as String),
       ),
-      frequencyPenalty: (json['frequency_penalty'] as num?)?.toDouble() ?? 0.0,
+      frequencyPenalty: (json['frequency_penalty'] as num?)?.toDouble(),
       logitBias: (json['logit_bias'] as Map<String, dynamic>?)?.map(
         (k, e) => MapEntry(k, (e as num).toInt()),
       ),
       logprobs: json['logprobs'] as bool?,
       topLogprobs: (json['top_logprobs'] as num?)?.toInt(),
       maxTokens: (json['max_tokens'] as num?)?.toInt(),
       maxCompletionTokens: (json['max_completion_tokens'] as num?)?.toInt(),
-      n: (json['n'] as num?)?.toInt() ?? 1,
+      n: (json['n'] as num?)?.toInt(),
       modalities: (json['modalities'] as List<dynamic>?)
           ?.map((e) => $enumDecode(_$ChatCompletionModalityEnumMap, e))
           .toList(),
@@ -315,7 +315,11 @@ _$CreateChatCompletionRequestImpl _$$CreateChatCompletionRequestImplFromJson(
           ? null
           : ChatCompletionAudioOptions.fromJson(
               json['audio'] as Map<String, dynamic>),
-      presencePenalty: (json['presence_penalty'] as num?)?.toDouble() ?? 0.0,
+      presencePenalty: (json['presence_penalty'] as num?)?.toDouble(),
+      webSearchOptions: json['web_search_options'] == null
+          ? null
+          : WebSearchOptions.fromJson(
+              json['web_search_options'] as Map<String, dynamic>),
       responseFormat: json['response_format'] == null
           ? null
           : ResponseFormat.fromJson(
@@ -330,8 +334,8 @@ _$CreateChatCompletionRequestImpl _$$CreateChatCompletionRequestImplFromJson(
           ? null
           : ChatCompletionStreamOptions.fromJson(
               json['stream_options'] as Map<String, dynamic>),
-      temperature: (json['temperature'] as num?)?.toDouble() ?? 1.0,
-      topP: (json['top_p'] as num?)?.toDouble() ?? 1.0,
+      temperature: (json['temperature'] as num?)?.toDouble(),
+      topP: (json['top_p'] as num?)?.toDouble(),
       tools: (json['tools'] as List<dynamic>?)
           ?.map((e) => ChatCompletionTool.fromJson(e as Map<String, dynamic>))
           .toList(),
@@ -372,6 +376,8 @@ Map<String, dynamic> _$$CreateChatCompletionRequestImplToJson(
       if (instance.prediction?.toJson() case final value?) 'prediction': value,
       if (instance.audio?.toJson() case final value?) 'audio': value,
       if (instance.presencePenalty case final value?) 'presence_penalty': value,
+      if (instance.webSearchOptions?.toJson() case final value?)
+        'web_search_options': value,
       if (instance.responseFormat?.toJson() case final value?)
         'response_format': value,
       if (instance.seed case final value?) 'seed': value,
@@ -417,6 +423,7 @@ const _$ChatCompletionModalityEnumMap = {
 const _$CreateChatCompletionRequestServiceTierEnumMap = {
   CreateChatCompletionRequestServiceTier.auto: 'auto',
   CreateChatCompletionRequestServiceTier.vDefault: 'default',
+  CreateChatCompletionRequestServiceTier.flex: 'flex',
 };
 
 _$ChatCompletionModelEnumerationImpl
@@ -740,6 +747,41 @@ const _$ChatCompletionMessageToolCallTypeEnumMap = {
   ChatCompletionMessageToolCallType.function: 'function',
 };
 
+_$AnnotationImpl _$$AnnotationImplFromJson(Map<String, dynamic> json) =>
+    _$AnnotationImpl(
+      type: $enumDecode(_$AnnotationTypeEnumMap, json['type']),
+      urlCitation: AnnotationUrlCitation.fromJson(
+          json['url_citation'] as Map<String, dynamic>),
+    );
+
+Map<String, dynamic> _$$AnnotationImplToJson(_$AnnotationImpl instance) =>
+    <String, dynamic>{
+      'type': _$AnnotationTypeEnumMap[instance.type]!,
+      'url_citation': instance.urlCitation.toJson(),
+    };
+
+const _$AnnotationTypeEnumMap = {
+  AnnotationType.urlCitation: 'url_citation',
+};
+
+_$AnnotationUrlCitationImpl _$$AnnotationUrlCitationImplFromJson(
+        Map<String, dynamic> json) =>
+    _$AnnotationUrlCitationImpl(
+      endIndex: (json['end_index'] as num?)?.toInt(),
+      startIndex: (json['start_index'] as num?)?.toInt(),
+      url: json['url'] as String?,
+      title: json['title'] as String?,
+    );
+
+Map<String, dynamic> _$$AnnotationUrlCitationImplToJson(
+        _$AnnotationUrlCitationImpl instance) =>
+    <String, dynamic>{
+      if (instance.endIndex case final value?) 'end_index': value,
+      if (instance.startIndex case final value?) 'start_index': value,
+      if (instance.url case final value?) 'url': value,
+      if (instance.title case final value?) 'title': value,
+    };
+
 _$PredictionContentImpl _$$PredictionContentImplFromJson(
         Map<String, dynamic> json) =>
     _$PredictionContentImpl(
@@ -871,8 +913,9 @@ Map<String, dynamic> _$$CreateChatCompletionResponseImplToJson(
     };
 
 const _$ServiceTierEnumMap = {
-  ServiceTier.scale: 'scale',
+  ServiceTier.auto: 'auto',
   ServiceTier.vDefault: 'default',
+  ServiceTier.flex: 'flex',
 };
 
 _$ChatCompletionResponseChoiceImpl _$$ChatCompletionResponseChoiceImplFromJson(
@@ -1170,6 +1213,33 @@ const _$ChatCompletionStreamMessageToolCallChunkTypeEnumMap = {
   ChatCompletionStreamMessageToolCallChunkType.function: 'function',
 };
 
+_$ChatCompletionListImpl _$$ChatCompletionListImplFromJson(
+        Map<String, dynamic> json) =>
+    _$ChatCompletionListImpl(
+      object: $enumDecode(_$ChatCompletionListObjectEnumMap, json['object']),
+      data: (json['data'] as List<dynamic>)
+          .map((e) =>
+              CreateChatCompletionResponse.fromJson(e as Map<String, dynamic>))
+          .toList(),
+      firstId: json['first_id'] as String?,
+      lastId: json['last_id'] as String?,
+      hasMore: json['has_more'] as bool,
+    );
+
+Map<String, dynamic> _$$ChatCompletionListImplToJson(
+        _$ChatCompletionListImpl instance) =>
+    <String, dynamic>{
+      'object': _$ChatCompletionListObjectEnumMap[instance.object]!,
+      'data': instance.data.map((e) => e.toJson()).toList(),
+      if (instance.firstId case final value?) 'first_id': value,
+      if (instance.lastId case final value?) 'last_id': value,
+      'has_more': instance.hasMore,
+    };
+
+const _$ChatCompletionListObjectEnumMap = {
+  ChatCompletionListObject.list: 'list',
+};
+
 _$CompletionUsageImpl _$$CompletionUsageImplFromJson(
         Map<String, dynamic> json) =>
     _$CompletionUsageImpl(
@@ -1825,22 +1895,27 @@ _$CreateImageRequestImpl _$$CreateImageRequestImplFromJson(
         Map<String, dynamic> json) =>
     _$CreateImageRequestImpl(
       prompt: json['prompt'] as String,
-      model: json['model'] == null
-          ? const CreateImageRequestModelString('dall-e-2')
-          : const _CreateImageRequestModelConverter().fromJson(json['model']),
-      n: (json['n'] as num?)?.toInt() ?? 1,
-      quality: $enumDecodeNullable(_$ImageQualityEnumMap, json['quality']) ??
-          ImageQuality.standard,
+      model: const _CreateImageRequestModelConverter().fromJson(json['model']),
+      n: (json['n'] as num?)?.toInt(),
+      quality: $enumDecodeNullable(_$ImageQualityEnumMap, json['quality'],
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
       responseFormat: $enumDecodeNullable(
-              _$ImageResponseFormatEnumMap, json['response_format'],
-              unknownValue: JsonKey.nullForUndefinedEnumValue) ??
-          ImageResponseFormat.url,
+          _$ImageResponseFormatEnumMap, json['response_format'],
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
+      outputFormat: $enumDecodeNullable(
+          _$ImageOutputFormatEnumMap, json['output_format'],
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
+      outputCompression: (json['output_compression'] as num?)?.toInt(),
       size: $enumDecodeNullable(_$ImageSizeEnumMap, json['size'],
-              unknownValue: JsonKey.nullForUndefinedEnumValue) ??
-          ImageSize.v1024x1024,
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
+      moderation: $enumDecodeNullable(
+          _$ImageModerationEnumMap, json['moderation'],
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
+      background: $enumDecodeNullable(
+          _$ImageBackgroundEnumMap, json['background'],
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
       style: $enumDecodeNullable(_$ImageStyleEnumMap, json['style'],
-              unknownValue: JsonKey.nullForUndefinedEnumValue) ??
-          ImageStyle.vivid,
+          unknownValue: JsonKey.nullForUndefinedEnumValue),
       user: json['user'] as String?,
     );
 
@@ -1852,33 +1927,66 @@ Map<String, dynamic> _$$CreateImageRequestImplToJson(
           case final value?)
         'model': value,
       if (instance.n case final value?) 'n': value,
-      'quality': _$ImageQualityEnumMap[instance.quality]!,
+      if (_$ImageQualityEnumMap[instance.quality] case final value?)
+        'quality': value,
       if (_$ImageResponseFormatEnumMap[instance.responseFormat]
           case final value?)
         'response_format': value,
+      if (_$ImageOutputFormatEnumMap[instance.outputFormat] case final value?)
+        'output_format': value,
+      if (instance.outputCompression case final value?)
+        'output_compression': value,
       if (_$ImageSizeEnumMap[instance.size] case final value?) 'size': value,
+      if (_$ImageModerationEnumMap[instance.moderation] case final value?)
+        'moderation': value,
+      if (_$ImageBackgroundEnumMap[instance.background] case final value?)
+        'background': value,
       if (_$ImageStyleEnumMap[instance.style] case final value?) 'style': value,
       if (instance.user case final value?) 'user': value,
     };
 
 const _$ImageQualityEnumMap = {
   ImageQuality.standard: 'standard',
   ImageQuality.hd: 'hd',
+  ImageQuality.low: 'low',
+  ImageQuality.medium: 'medium',
+  ImageQuality.high: 'high',
+  ImageQuality.auto: 'auto',
 };
 
 const _$ImageResponseFormatEnumMap = {
   ImageResponseFormat.url: 'url',
   ImageResponseFormat.b64Json: 'b64_json',
 };
 
+const _$ImageOutputFormatEnumMap = {
+  ImageOutputFormat.png: 'png',
+  ImageOutputFormat.jpeg: 'jpeg',
+  ImageOutputFormat.webp: 'webp',
+};
+
 const _$ImageSizeEnumMap = {
+  ImageSize.auto: 'auto',
+  ImageSize.v1024x1024: '1024x1024',
+  ImageSize.v1536x1024: '1536x1024',
+  ImageSize.v1024x1536: '1024x1536',
   ImageSize.v256x256: '256x256',
   ImageSize.v512x512: '512x512',
-  ImageSize.v1024x1024: '1024x1024',
   ImageSize.v1792x1024: '1792x1024',
   ImageSize.v1024x1792: '1024x1792',
 };
 
+const _$ImageModerationEnumMap = {
+  ImageModeration.low: 'low',
+  ImageModeration.auto: 'auto',
+};
+
+const _$ImageBackgroundEnumMap = {
+  ImageBackground.transparent: 'transparent',
+  ImageBackground.opaque: 'opaque',
+  ImageBackground.auto: 'auto',
+};
+
 const _$ImageStyleEnumMap = {
   ImageStyle.vivid: 'vivid',
   ImageStyle.natural: 'natural',
@@ -3079,7 +3187,6 @@ const _$RunModelsEnumMap = {
   RunModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
   RunModels.gpt35Turbo0125: 'gpt-3.5-turbo-0125',
   RunModels.gpt35Turbo16k0613: 'gpt-3.5-turbo-16k-0613',
-  RunModels.gpt35Turbo1106: 'gpt-3.5-turbo-1106',
 };
 
 _$CreateRunRequestModelStringImpl _$$CreateRunRequestModelStringImplFromJson(
@@ -4926,6 +5033,71 @@ const _$ListBatchesResponseObjectEnumMap = {
   ListBatchesResponseObject.list: 'list',
 };
 
+_$WebSearchOptionsImpl _$$WebSearchOptionsImplFromJson(
+        Map<String, dynamic> json) =>
+    _$WebSearchOptionsImpl(
+      userLocation: json['user_location'] == null
+          ? null
+          : WebSearchOptionsUserLocation.fromJson(
+              json['user_location'] as Map<String, dynamic>),
+      searchContextSize: $enumDecodeNullable(
+              _$WebSearchContextSizeEnumMap, json['search_context_size']) ??
+          WebSearchContextSize.medium,
+    );
+
+Map<String, dynamic> _$$WebSearchOptionsImplToJson(
+        _$WebSearchOptionsImpl instance) =>
+    <String, dynamic>{
+      if (instance.userLocation?.toJson() case final value?)
+        'user_location': value,
+      'search_context_size':
+          _$WebSearchContextSizeEnumMap[instance.searchContextSize]!,
+    };
+
+const _$WebSearchContextSizeEnumMap = {
+  WebSearchContextSize.low: 'low',
+  WebSearchContextSize.medium: 'medium',
+  WebSearchContextSize.high: 'high',
+};
+
+_$WebSearchOptionsUserLocationImpl _$$WebSearchOptionsUserLocationImplFromJson(
+        Map<String, dynamic> json) =>
+    _$WebSearchOptionsUserLocationImpl(
+      type:
+          $enumDecode(_$WebSearchOptionsUserLocationTypeEnumMap, json['type']),
+      approximate: WebSearchLocation.fromJson(
+          json['approximate'] as Map<String, dynamic>),
+    );
+
+Map<String, dynamic> _$$WebSearchOptionsUserLocationImplToJson(
+        _$WebSearchOptionsUserLocationImpl instance) =>
+    <String, dynamic>{
+      'type': _$WebSearchOptionsUserLocationTypeEnumMap[instance.type]!,
+      'approximate': instance.approximate.toJson(),
+    };
+
+const _$WebSearchOptionsUserLocationTypeEnumMap = {
+  WebSearchOptionsUserLocationType.approximate: 'approximate',
+};
+
+_$WebSearchLocationImpl _$$WebSearchLocationImplFromJson(
+        Map<String, dynamic> json) =>
+    _$WebSearchLocationImpl(
+      country: json['country'] as String?,
+      region: json['region'] as String?,
+      city: json['city'] as String?,
+      timezone: json['timezone'] as String?,
+    );
+
+Map<String, dynamic> _$$WebSearchLocationImplToJson(
+        _$WebSearchLocationImpl instance) =>
+    <String, dynamic>{
+      if (instance.country case final value?) 'country': value,
+      if (instance.region case final value?) 'region': value,
+      if (instance.city case final value?) 'city': value,
+      if (instance.timezone case final value?) 'timezone': value,
+    };
+
 _$ChatCompletionDeveloperMessageImpl
     _$$ChatCompletionDeveloperMessageImplFromJson(Map<String, dynamic> json) =>
         _$ChatCompletionDeveloperMessageImpl(
@@ -4997,6 +5169,9 @@ _$ChatCompletionAssistantMessageImpl
               ?.map((e) => ChatCompletionMessageToolCall.fromJson(
                   e as Map<String, dynamic>))
               .toList(),
+          annotations: (json['annotations'] as List<dynamic>?)
+              ?.map((e) => Annotation.fromJson(e as Map<String, dynamic>))
+              .toList(),
           functionCall: json['function_call'] == null
               ? null
               : ChatCompletionMessageFunctionCall.fromJson(
@@ -5016,6 +5191,9 @@ Map<String, dynamic> _$$ChatCompletionAssistantMessageImplToJson(
       if (instance.name case final value?) 'name': value,
       if (instance.toolCalls?.map((e) => e.toJson()).toList() case final value?)
         'tool_calls': value,
+      if (instance.annotations?.map((e) => e.toJson()).toList()
+          case final value?)
+        'annotations': value,
       if (instance.functionCall?.toJson() case final value?)
         'function_call': value,
       if (instance.audio?.toJson() case final value?) 'audio': value,
---FILE---
@@ -11,8 +11,10 @@ part of open_a_i_schema;
 /// The service tier used for processing the request. This field is only included if the `service_tier` parameter
 /// is specified in the request.
 enum ServiceTier {
-  @JsonValue('scale')
-  scale,
+  @JsonValue('auto')
+  auto,
   @JsonValue('default')
   vDefault,
+  @JsonValue('flex')
+  flex,
 }
---FILE---
@@ -0,0 +1,20 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// ENUM: WebSearchContextSize
+// ==========================================
+
+/// High level guidance for the amount of context window space to use for the
+/// search. One of `low`, `medium`, or `high`. `medium` is the default.
+enum WebSearchContextSize {
+  @JsonValue('low')
+  low,
+  @JsonValue('medium')
+  medium,
+  @JsonValue('high')
+  high,
+}
---FILE---
@@ -0,0 +1,57 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// CLASS: WebSearchLocation
+// ==========================================
+
+/// Approximate location parameters for the search.
+@freezed
+class WebSearchLocation with _$WebSearchLocation {
+  const WebSearchLocation._();
+
+  /// Factory constructor for WebSearchLocation
+  const factory WebSearchLocation({
+    /// The two-letter [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1) of the user, e.g. `US`.
+    @JsonKey(includeIfNull: false) String? country,
+
+    /// Free text input for the region of the user, e.g. `California`.
+    @JsonKey(includeIfNull: false) String? region,
+
+    /// Free text input for the city of the user, e.g. `San Francisco`.
+    @JsonKey(includeIfNull: false) String? city,
+
+    /// The [IANA timezone](https://timeapi.io/documentation/iana-timezones) of the user, e.g. `America/Los_Angeles`.
+    @JsonKey(includeIfNull: false) String? timezone,
+  }) = _WebSearchLocation;
+
+  /// Object construction from a JSON representation
+  factory WebSearchLocation.fromJson(Map<String, dynamic> json) =>
+      _$WebSearchLocationFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = [
+    'country',
+    'region',
+    'city',
+    'timezone'
+  ];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'country': country,
+      'region': region,
+      'city': city,
+      'timezone': timezone,
+    };
+  }
+}
---FILE---
@@ -0,0 +1,100 @@
+// coverage:ignore-file
+// GENERATED CODE - DO NOT MODIFY BY HAND
+// ignore_for_file: type=lint
+// ignore_for_file: invalid_annotation_target
+part of open_a_i_schema;
+
+// ==========================================
+// CLASS: WebSearchOptions
+// ==========================================
+
+/// This tool searches the web for relevant results to use in a response.
+@freezed
+class WebSearchOptions with _$WebSearchOptions {
+  const WebSearchOptions._();
+
+  /// Factory constructor for WebSearchOptions
+  const factory WebSearchOptions({
+    /// Approximate location parameters for the search.
+    @JsonKey(name: 'user_location', includeIfNull: false)
+    WebSearchOptionsUserLocation? userLocation,
+
+    /// High level guidance for the amount of context window space to use for the
+    /// search. One of `low`, `medium`, or `high`. `medium` is the default.
+    @JsonKey(name: 'search_context_size')
+    @Default(WebSearchContextSize.medium)
+    WebSearchContextSize searchContextSize,
+  }) = _WebSearchOptions;
+
+  /// Object construction from a JSON representation
+  factory WebSearchOptions.fromJson(Map<String, dynamic> json) =>
+      _$WebSearchOptionsFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = [
+    'user_location',
+    'search_context_size'
+  ];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'user_location': userLocation,
+      'search_context_size': searchContextSize,
+    };
+  }
+}
+
+// ==========================================
+// CLASS: WebSearchOptionsUserLocation
+// ==========================================
+
+/// Approximate location parameters for the search.
+@freezed
+class WebSearchOptionsUserLocation with _$WebSearchOptionsUserLocation {
+  const WebSearchOptionsUserLocation._();
+
+  /// Factory constructor for WebSearchOptionsUserLocation
+  const factory WebSearchOptionsUserLocation({
+    /// The type of location approximation. Always `approximate`.
+    required WebSearchOptionsUserLocationType type,
+
+    /// Approximate location parameters for the search.
+    required WebSearchLocation approximate,
+  }) = _WebSearchOptionsUserLocation;
+
+  /// Object construction from a JSON representation
+  factory WebSearchOptionsUserLocation.fromJson(Map<String, dynamic> json) =>
+      _$WebSearchOptionsUserLocationFromJson(json);
+
+  /// List of all property names of schema
+  static const List<String> propertyNames = ['type', 'approximate'];
+
+  /// Perform validations on the schema property values
+  String? validateSchema() {
+    return null;
+  }
+
+  /// Map representation of object (not serialized)
+  Map<String, dynamic> toMap() {
+    return {
+      'type': type,
+      'approximate': approximate,
+    };
+  }
+}
+
+// ==========================================
+// ENUM: WebSearchOptionsUserLocationType
+// ==========================================
+
+/// The type of location approximation. Always `approximate`.
+enum WebSearchOptionsUserLocationType {
+  @JsonValue('approximate')
+  approximate,
+}
---FILE---
@@ -38,6 +38,59 @@ tags:
 
 paths:
   /chat/completions:
+    get:
+      operationId: listChatCompletions
+      tags:
+        - Chat
+      summary: List chat completions
+      description: |
+        List stored Chat Completions. Only Chat Completions that have been stored
+        with the `store` parameter set to `true` will be returned.
+      parameters:
+        - name: model
+          in: query
+          description: The model used to generate the Chat Completions.
+          required: false
+          schema:
+            type: string
+        - name: metadata
+          in: query
+          description: |
+            A list of metadata keys to filter the Chat Completions by. Example:
+            `metadata[key1]=value1&metadata[key2]=value2`
+          required: false
+          schema:
+            $ref: "#/components/schemas/ChatCompletionMetadata"
+        - name: after
+          in: query
+          description: Identifier for the last chat completion from the previous pagination request.
+          required: false
+          schema:
+            type: string
+        - name: limit
+          in: query
+          description: Number of Chat Completions to retrieve.
+          required: false
+          schema:
+            type: integer
+            default: 20
+        - name: order
+          in: query
+          description: >-
+            Sort order for Chat Completions by timestamp. Use `asc` for ascending order or `desc` for
+            descending order. Defaults to `asc`.
+          required: false
+          schema:
+            type: string
+            enum: [ asc, desc ]
+            default: asc
+      responses:
+        "200":
+          description: A list of Chat Completions
+          content:
+            application/json:
+              schema:
+                $ref: "#/components/schemas/ChatCompletionList"
     post:
       operationId: createChatCompletion
       tags:
@@ -1662,7 +1715,8 @@ components:
             Echo back the prompt in addition to the completion
         frequency_penalty:
           type: number
-          default: 0
+          # default: 0 # Some models don't support this
+          default: null
           minimum: -2
           maximum: 2
           nullable: true
@@ -1706,7 +1760,8 @@ components:
           type: integer
           minimum: 1
           maximum: 128
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: &completions_completions_description |
@@ -1715,7 +1770,8 @@ components:
             **Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
         presence_penalty:
           type: number
-          default: 0
+          # default: 0 # Some models don't support this
+          default: null
           minimum: -2
           maximum: 2
           nullable: true
@@ -1773,7 +1829,8 @@ components:
           type: number
           minimum: 0
           maximum: 2
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: &completions_temperature_description |
@@ -1784,7 +1841,8 @@ components:
           type: number
           minimum: 0
           maximum: 1
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: &completions_top_p_description |
@@ -1999,7 +2057,8 @@ components:
             type: string
         frequency_penalty:
           type: number
-          default: 0
+          # default: 0 # Some models don't support this
+          default: null
           minimum: -2
           maximum: 2
           nullable: true
@@ -2053,7 +2112,8 @@ components:
           type: integer
           minimum: 1
           maximum: 128
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: |
@@ -2072,11 +2132,14 @@ components:
           $ref: "#/components/schemas/ChatCompletionAudioOptions"
         presence_penalty:
           type: number
-          default: 0
+          # default: 0 # Some models don't support this
+          default: null
           minimum: -2
           maximum: 2
           nullable: true
           description: *completions_presence_penalty_description
+        web_search_options:
+          $ref: "#/components/schemas/WebSearchOptions"
         response_format:
           $ref: "#/components/schemas/ResponseFormat"
         seed:
@@ -2093,18 +2156,18 @@ components:
         service_tier:
           description: |
             Specifies the latency tier to use for processing the request. This parameter is relevant for customers 
-            subscribed to the scale tier service:
-              - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits 
-                until they are exhausted. 
-              - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the 
+            subscribed to the Flex Processing service:
+              - If set to 'auto', and the Project is Flex Processing enabled, the system will utilize flex credits
+                until they are exhausted.
+              - If set to 'auto', and the Project is not Flex Processing enabled, the request will be processed using the
                 default service tier with a lower uptime SLA and no latency guarantee.
-              - If set to 'default', the request will be processed using the default service tier with a lower uptime 
+              - If set to 'default', the request will be processed using the default service tier with a lower uptime
                 SLA and no latency guarantee.
               - When not set, the default behavior is 'auto'.
             
               When this parameter is set, the response body will include the `service_tier` utilized.
           type: string
-          enum: [ "auto", "default" ]
+          enum: [ "auto", "default", "flex" ]
           nullable: true
           default: null
         stop:
@@ -2137,15 +2200,17 @@ components:
           type: number
           minimum: 0
           maximum: 2
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: *completions_temperature_description
         top_p:
           type: number
           minimum: 0
           maximum: 1
-          default: 1
+          # default: 1 # Some models don't support this
+          default: null
           example: 1
           nullable: true
           description: *completions_top_p_description
@@ -2338,6 +2403,13 @@ components:
         tool_calls:
           $ref: "#/components/schemas/ChatCompletionMessageToolCalls"
           description: The tools that should be called, as generated by the model.
+        annotations:
+          type: array
+          description: |
+            Annotations for the message, when applicable, as when using the
+            [web search tool](https://platform.openai.com/docs/guides/tools-web-search?api-mode=chat).
+          items:
+            $ref: "#/components/schemas/Annotation"
         function_call:
           $ref: "#/components/schemas/ChatCompletionMessageFunctionCall"
           deprecated: true
@@ -2730,6 +2802,35 @@ components:
         To request that this model generate both text and audio responses, you can use:
         `["text", "audio"]`
       enum: [ "text", "audio" ]
+    Annotation:
+      type: object
+      description: |
+        A URL citation when using web search.
+      required:
+        - type
+        - url_citation
+      properties:
+        type:
+          type: string
+          description: The type of the URL citation. Always `url_citation`.
+          enum:
+            - url_citation
+        url_citation:
+          type: object
+          description: A URL citation when using web search.
+          properties:
+            end_index:
+              type: integer
+              description: The index of the last character of the URL citation in the message.
+            start_index:
+              type: integer
+              description: The index of the first character of the URL citation in the message.
+            url:
+              type: string
+              description: The URL of the web resource.
+            title:
+              type: string
+              description: The title of the web resource.
     PredictionContent:
       type: object
       description: |
@@ -2884,11 +2985,11 @@ components:
         ]
     ServiceTier:
       description: |
-        The service tier used for processing the request. This field is only included if the `service_tier` parameter 
+        The service tier used for processing the request. This field is only included if the `service_tier` parameter
         is specified in the request.
       type: string
-      enum: [ "scale", "default" ]
-      example: "scale"
+      enum: [ "auto", "default", "flex" ]
+      example: "auto"
       nullable: true
     ChatCompletionLogprobs: &chat_completion_response_logprobs
       description: Log probability information for the choice.
@@ -3064,6 +3165,32 @@ components:
           $ref: "#/components/schemas/ChatCompletionStreamMessageFunctionCall"
       required:
         - index
+    ChatCompletionList:
+      type: object
+      description: An object representing a list of chat completions.
+      properties:
+        object:
+          type: string
+          enum: [ list ]
+          description: The object type, which is always `list`.
+        data:
+          type: array
+          description: The list of chat completions.
+          items:
+            $ref: "#/components/schemas/CreateChatCompletionResponse"
+        first_id:
+          type: string
+          description: The identifier of the first chat completion in the list.
+        last_id:
+          type: string
+          description: The identifier of the last chat completion in the list.
+        has_more:
+          type: boolean
+          description: Whether there are more chat completions available.
+      required:
+        - object
+        - data
+        - has_more
     CompletionUsage:
       type: object
       description: Usage statistics for the completion request.
@@ -3671,50 +3798,141 @@ components:
               title: ImageModels
               description: |
                 Available models for image generation. Mind that the list may not be exhaustive nor up-to-date.
-              enum: [ "dall-e-2", "dall-e-3", "gpt-image-1" ]
-          default: "dall-e-2"
+              enum:
+                - dall-e-2
+                - dall-e-3
+                - gpt-image-1
+          default: null
           example: "dall-e-3"
           nullable: true
-          description: The model to use for image generation.
+          description: >-
+            The model to use for image generation. One of `dall-e-2`, `dall-e-3`, or `gpt-image-1`. Defaults
+            to `dall-e-2` unless a parameter specific to `gpt-image-1` is used.
         n: &images_n
           type: integer
           minimum: 1
           maximum: 10
-          default: 1
+          default: null
           example: 1
           nullable: true
           description: The number of images to generate. Must be between 1 and 10. For `dall-e-3`, only `n=1` is supported.
         quality:
           title: ImageQuality
           type: string
-          enum: [ "standard", "hd" ]
-          default: "standard"
+          enum:
+            - standard
+            - hd
+            - low
+            - medium
+            - high
+            - auto
+          default: null
           example: "standard"
-          description: The quality of the image that will be generated. `hd` creates images with finer details and greater consistency across the image. This param is only supported for `dall-e-3`.
+          nullable: true
+          description: |
+            The quality of the image that will be generated. 
+            
+            - `auto` (default value) will automatically select the best quality for the given model.
+            - `high`, `medium` and `low` are supported for `gpt-image-1`.
+            - `hd` and `standard` are supported for `dall-e-3`.
+            - `standard` is the only option for `dall-e-2`.
         response_format: &images_response_format
           title: ImageResponseFormat
           type: string
-          enum: [ "url", "b64_json" ]
-          default: "url"
+          enum:
+            - url
+            - b64_json
+          default: null
           example: "url"
           nullable: true
-          description: The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
+          description: >-
+            The format in which generated images with `dall-e-2` and `dall-e-3` are returned. Must be one of
+            `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated. This
+            parameter isn't supported for `gpt-image-1` which will always return base64-encoded images.
+        output_format:
+          title: ImageOutputFormat
+          type: string
+          enum:
+            - png
+            - jpeg
+            - webp
+          default: null
+          example: png
+          nullable: true
+          description: >-
+            The format in which the generated images are returned. This parameter is only supported for
+            `gpt-image-1`. Must be one of `png`, `jpeg`, or `webp`.
+        output_compression:
+          title: ImageOutputCompression
+          type: integer
+          default: null
+          example: 100
+          nullable: true
+          description: >-
+            The compression level (0-100%) for the generated images. This parameter is only supported for
+            `gpt-image-1` with the `webp` or `jpeg` output formats, and defaults to 100.
         size: &images_size
           title: ImageSize
           type: string
-          enum: [ "256x256", "512x512", "1024x1024", "1792x1024", "1024x1792" ]
-          default: "1024x1024"
+          enum:
+            - auto
+            - 1024x1024
+            - 1536x1024
+            - 1024x1536
+            - 256x256
+            - 512x512
+            - 1792x1024
+            - 1024x1792
+          default: null
           example: "1024x1024"
           nullable: true
-          description: The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`. Must be one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3` models.
+          description: >-
+            The size of the generated images. Must be one of `1024x1024`, `1536x1024` (landscape), `1024x1536`
+            (portrait), or `auto` (default value) for `gpt-image-1`, one of `256x256`, `512x512`, or
+            `1024x1024` for `dall-e-2`, and one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3`.
+        moderation:
+          title: ImageModeration
+          type: string
+          enum:
+            - low
+            - auto
+          default: null
+          example: low
+          nullable: true
+          description: >-
+            Control the content-moderation level for images generated by `gpt-image-1`. Must be either `low`
+            for less restrictive filtering or `auto` (default value).
+        background:
+          title: ImageBackground
+          type: string
+          enum:
+            - transparent
+            - opaque
+            - auto
+          default: null
+          example: transparent
+          nullable: true
+          description: |
+            Allows to set transparency for the background of the generated image(s). 
+            This parameter is only supported for `gpt-image-1`. Must be one of 
+            `transparent`, `opaque` or `auto` (default value). When `auto` is used, the 
+            model will automatically determine the best background for the image.
+            
+            If `transparent`, the output format needs to support transparency, so it 
+            should be set to either `png` (default value) or `webp`.
         style:
           title: ImageStyle
           type: string
-          enum: [ "vivid", "natural" ]
-          default: "vivid"
+          enum:
+            - vivid
+            - natural
+          default: null
           example: "vivid"
           nullable: true
-          description: The style of the generated images. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images. This param is only supported for `dall-e-3`.
+          description: >-
+            The style of the generated images. This parameter is only supported for `dall-e-3`. Must be one of
+            `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic
+            images. Natural causes the model to produce more natural, less hyper-real looking images.
         user: *end_user_param_configuration
       required:
         - prompt
@@ -4870,7 +5088,6 @@ components:
                 - gpt-3.5-turbo-1106
                 - gpt-3.5-turbo-0125
                 - gpt-3.5-turbo-16k-0613
-                - gpt-3.5-turbo-1106
         instructions:
           description: Overrides the [instructions](https://platform.openai.com/docs/api-reference/assistants/createAssistant) of the assistant. This is useful for modifying the behavior on a per-run basis.
           type: string
@@ -7386,6 +7603,64 @@ components:
         - object
         - data
         - has_more
+    ChatCompletionMetadata:
+      type: object
+      description: |
+        Developer-defined tags and values used for filtering completions
+        in the [dashboard](https://platform.openai.com/chat-completions).
+      additionalProperties:
+        type: string
+    WebSearchOptions:
+      type: object
+      description: |
+        This tool searches the web for relevant results to use in a response.
+      properties:
+        user_location:
+          type: object
+          nullable: true
+          required:
+            - type
+            - approximate
+          description: |
+            Approximate location parameters for the search.
+          properties:
+            type:
+              type: string
+              enum: [ approximate ]
+              description: |
+                The type of location approximation. Always `approximate`.
+            approximate:
+              $ref: "#/components/schemas/WebSearchLocation"
+        search_context_size:
+          $ref: "#/components/schemas/WebSearchContextSize"
+    WebSearchContextSize:
+      type: string
+      description: |
+        High level guidance for the amount of context window space to use for the
+        search. One of `low`, `medium`, or `high`. `medium` is the default.
+      enum: [ low, medium, high ]
+      default: medium
+    WebSearchLocation:
+      type: object
+      title: Web search location
+      description: Approximate location parameters for the search.
+      properties:
+        country:
+          type: string
+          description: |
+            The two-letter [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1) of the user, e.g. `US`.
+        region:
+          type: string
+          description: |
+            Free text input for the region of the user, e.g. `California`.
+        city:
+          type: string
+          description: |
+            Free text input for the city of the user, e.g. `San Francisco`.
+        timezone:
+          type: string
+          description: |
+            The [IANA timezone](https://timeapi.io/documentation/iana-timezones) of the user, e.g. `America/Los_Angeles`.
 
 security:
   - ApiKeyAuth: [ ]
---FILE---
@@ -1,5 +1,5 @@
 name: openai_dart
-description: Dart client for the OpenAI API. Supports chat (GPT-4o, o1, etc.), completions, embeddings, images (DALL·E 3), assistants (threads, vector stores, etc.), batch, fine-tuning, etc.
+description: Dart client for the OpenAI API. Supports chat (GPT-4.1, o4-mini, o3, etc.), completions, embeddings, images (gpt-image-1), assistants (threads, vector stores, etc.), batch, fine-tuning, etc.
 version: 0.4.5
 repository: https://github.com/davidmigloz/langchain_dart/tree/main/packages/openai_dart
 issue_tracker: https://github.com/davidmigloz/langchain_dart/issues?q=label:p:openai_dart
---FILE---
@@ -23,8 +23,8 @@ void main() {
 
     test('Test call chat completion API', () async {
       final models = [
-        ChatCompletionModels.gpt4oMini,
-        ChatCompletionModels.gpt4,
+        ChatCompletionModels.gpt41Nano,
+        ChatCompletionModels.gpt41Nano,
       ];
 
       for (final model in models) {
@@ -75,7 +75,7 @@ void main() {
     test('Test call chat completion API with stop sequence', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -108,7 +108,7 @@ void main() {
     test('Test call chat completions API with max tokens', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -137,7 +137,7 @@ void main() {
     test('Test call chat completions API with other parameters', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -165,7 +165,7 @@ void main() {
     test('Test call chat completions streaming API', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -191,7 +191,7 @@ void main() {
       await for (final res in stream) {
         expect(res.id, isNotEmpty);
         expect(res.created, greaterThan(0));
-        expect(res.model, startsWith('gpt-4o-mini'));
+        expect(res.model, startsWith('gpt-4.1-nano'));
         expect(res.object, isNotEmpty);
         if (res.choices.isNotEmpty) {
           expect(res.choices, hasLength(1));
@@ -236,7 +236,7 @@ void main() {
 
       final request1 = CreateChatCompletionRequest(
         model: const ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           const ChatCompletionMessage.developer(
@@ -286,7 +286,7 @@ void main() {
 
       final request2 = CreateChatCompletionRequest(
         model: const ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           const ChatCompletionMessage.developer(
@@ -346,7 +346,7 @@ void main() {
 
       final request1 = CreateChatCompletionRequest(
         model: const ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: const [
           ChatCompletionMessage.developer(
@@ -378,7 +378,7 @@ void main() {
           res.object,
           isNotEmpty,
         );
-        expect(res.model, startsWith('gpt-4o-mini'));
+        expect(res.model, startsWith('gpt-4.1-nano'));
         expect(res.choices, hasLength(1));
         final choice = res.choices.first;
         expect(choice.index, 0);
@@ -407,7 +407,7 @@ void main() {
     test('Test jsonObject response format', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -443,7 +443,7 @@ void main() {
     test('Test jsonSchema response format', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4oMini,
+          ChatCompletionModels.gpt41Nano,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -524,10 +524,10 @@ void main() {
       expect(choice1.message.content, choice2.message.content);
     });
 
-    test('Test multi-modal GPT-4 Vision', () async {
+    test('Test multi-modal vision', () async {
       const request = CreateChatCompletionRequest(
         model: ChatCompletionModel.model(
-          ChatCompletionModels.gpt4VisionPreview,
+          ChatCompletionModels.gpt4o,
         ),
         messages: [
           ChatCompletionMessage.developer(
@@ -711,5 +711,61 @@ export default User;''';
         greaterThan(0),
       );
     });
+
+    test('Test web search', () async {
+      const request = CreateChatCompletionRequest(
+        model: ChatCompletionModel.model(
+          ChatCompletionModels.gpt4oMiniSearchPreview,
+        ),
+        webSearchOptions: WebSearchOptions(
+          userLocation: WebSearchOptionsUserLocation(
+            type: WebSearchOptionsUserLocationType.approximate,
+            approximate: WebSearchLocation(
+              country: 'GB',
+              city: 'London',
+              region: 'London',
+            ),
+          ),
+        ),
+        messages: [
+          ChatCompletionMessage.user(
+            content: ChatCompletionUserMessageContent.string(
+              'What was a positive news story from today?',
+            ),
+          ),
+        ],
+      );
+      final res1 = await client.createChatCompletion(request: request);
+      expect(res1.choices, hasLength(1));
+      final choice1 = res1.choices.first;
+      expect(choice1.message.content, isNotEmpty);
+      expect(choice1.message.annotations, isNotEmpty);
+    });
+
+    test('Test store', () async {
+      const request = CreateChatCompletionRequest(
+        model: ChatCompletionModel.model(
+          ChatCompletionModels.gpt41Nano,
+        ),
+        store: true,
+        messages: [
+          ChatCompletionMessage.user(
+            content: ChatCompletionUserMessageContent.string(
+              'Say just "hello"',
+            ),
+          ),
+        ],
+      );
+      final res1 = await client.createChatCompletion(request: request);
+      expect(res1.choices, hasLength(1));
+      final choice1 = res1.choices.first;
+      expect(choice1.message.content, isNotEmpty);
+
+      final res2 = await client.listChatCompletions();
+      expect(
+        res2.data.any((chatCompletion) => res1.id == res1.id),
+        isTrue,
+      );
+    });
   });
 }
---FILE---
@@ -43,8 +43,8 @@ void main() {
         );
         expect(res.id, isNotEmpty);
         expect(
-          res.model.replaceAll(RegExp('[-.]'), '').toLowerCase(),
-          model.name.toLowerCase(),
+          res.model.replaceAll(RegExp('[-.:]'), '').toLowerCase(),
+          startsWith(model.name.toLowerCase()),
         );
         expect(res.object, CreateCompletionResponseObject.textCompletion);
         expect(res.usage?.promptTokens, greaterThan(0));
---FILE---
@@ -39,7 +39,10 @@ void main() {
         expect(res.data.first.index, 0);
         expect(res.data.first.embeddingVector, hasLength(modelDim));
         expect(res.data.first.object, EmbeddingObject.embedding);
-        expect(res.model.replaceAll('-', ''), model.name.toLowerCase());
+        expect(
+          res.model.replaceAll('-', ''),
+          startsWith(model.name.toLowerCase()),
+        );
         expect(res.object, CreateEmbeddingResponseObject.list);
         expect(res.usage?.promptTokens, greaterThan(0));
         expect(res.usage?.totalTokens, greaterThan(0));
---FILE---
@@ -25,9 +25,7 @@ void main() {
       const request = CreateImageRequest(
         model: CreateImageRequestModel.model(ImageModels.dallE2),
         prompt: 'A cute baby sea otter',
-        quality: ImageQuality.standard,
         size: ImageSize.v1024x1024,
-        style: ImageStyle.natural,
       );
       final res = await client.createImage(request: request);
       expect(res.created, greaterThan(0));

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR title accurately lists three main features, but the description is completely empty, providing no details about the implementation or additional changes like service tier updates and default value removals.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title correctly identifies the three main features added, the empty description fails to document the extensive changes including web search options, gpt-image-1 parameters, and other significant modifications across 24 files.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the title accurately describes the main features, but the completely empty description represents a placeholder/incomplete description that fails to document the substantial implementation details and additional changes beyond the three features mentioned in the title.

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

The PR description is completely empty, providing no information about the changes despite the title listing three features. While the title accurately identifies web search, gpt-image-1, and list chat completions support, the empty description fails to document these implementations or the many additional changes such as service tier terminology updates, default value removals, and new image generation parameters.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
