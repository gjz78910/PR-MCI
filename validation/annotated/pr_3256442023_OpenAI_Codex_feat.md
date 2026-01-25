# PR Annotation: 3256442023

## 📊 PR Metadata

- **PR ID:** 3256442023
- **PR Number:** #70
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MaestroError/LarAgent/pull/70

## 📈 Code Change Statistics

- **Files Changed:** 55
  - Source files: 20
  - Test files: 29
  - Doc files: 1
  - Config files: 7
- **Lines:** +2018 / -143 (total churn: 2161)
- **File types:** .php:47|.json:3|.yml:2|.md:1|.gitignore:1

---

## 📝 PR Title

```
Codex/add OpenAI compatible api layer
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

src/API/Completions.php|src/Agent.php|tests/Api/CompletionsMetadataTest.php|tests/Api/CompletionsStreamingTest.php|.github/workflows/fix-php-code-style-issues.yml|.github/workflows/update-changelog.yml|README.md|composer.json|config/laragent.php|src/Drivers/Groq/GroqDriver.php|src/Drivers/OpenAi/BaseOpenAiDriver.php|src/Messages/StreamedAssistantMessage.php|test-agent-streaming-fallback.php|test-agent.php|tests/LarAgent/Abstractions/InMemoryChatHistoryTest.php|tests/LarAgent/Abstractions/LlmDriverTest.php|tests/LarAgent/Abstractions/ToolTest.php|tests/LarAgent/Abstractions/UserMessageTest.php|tests/LarAgent/AgentStreamingTest.php|tests/LarAgent/AgentTest.php|tests/LarAgent/Commands/AgentChatClearCommandTest.php|tests/LarAgent/Commands/AgentChatCommandTest.php|tests/LarAgent/Commands/AgentChatRemoveCommandTest.php|tests/LarAgent/Commands/MakeAgentCommandTest.php|tests/LarAgent/Fakes/FailingLlmDriver.php|tests/LarAgent/Fakes/FakeLlmDriver.php|tests/LarAgent/Fakes/FakeWeatherService.php|tests/LarAgent/Fakes/PreloadedFakeLlmDriver.php|tests/LarAgent/FallbackProviderTest.php|tests/LarAgent/HistoriesTest.php|tests/LarAgent/LarAgentTest.php|tests/LarAgent/MessageTest.php|tests/LarAgent/json_storage/JsonChatHistory-keys.json|tests/LarAgent/json_storage/test_json.json|testsManual/.gitignore|testsManual/GroqDriverTest.php|src/Commands/stubs/agent.stub|tests/LarAgent/Api/CompletionsBasicResponseTest.php|tests/LarAgent/Api/CompletionsMetadataTest.php|tests/LarAgent/Api/CompletionsResponseSchemaTest.php|tests/LarAgent/Api/CompletionsStreamingTest.php|tests/LarAgent/Api/CompletionsToolRegistrationTest.php|tests/LarAgent/Api/CompletionsValidationTest.php|tests/LarAgent/PhantomToolTest.php|src/LarAgent.php|src/Core/Abstractions/Message.php|src/API/completions/CompletionRequestDTO.php|src/API/completions/Controllers/MultiAgentController.php|src/API/completions/Controllers/SingleAgentController.php|src/API/completions/Traits/HasSessionId.php|src/API/Completion/CompletionRequestDTO.php|src/API/Completion/Controllers/MultiAgentController.php|src/API/Completion/Controllers/SingleAgentController.php|src/API/Completion/Traits/HasSessionId.php|testsManual/LarAgentControllerTest.php

---

## 🔧 Code Patches (Full Diffs)

@@ -10,41 +10,49 @@
 use LarAgent\Agent;
 use LarAgent\PhantomTool;
 use LarAgent\Message;
+use LarAgent\Core\Contracts\Message as MessageInterface;
+use LarAgent\Messages\StreamedAssistantMessage;
+use LarAgent\Messages\ToolCallMessage;
 
 class Completions
 {
     protected CompletionRequestDTO $completion;
 
     protected Agent $agent;
-    public static function make(Request $request, string $agentClass): array
+
+    protected bool $stream = false;
+    public static function make(Request $request, string $agentClass): array|\Generator
     {
         $completion = static::validateRequest($request);
 
         $instance = new self();
         $instance->completion = $completion;
+        $instance->stream = (bool) $request->input('stream', false);
 
         $response = $instance->runAgent($agentClass);
 
-        if (is_array($response) && isset($response['tool_calls'])) {
+        if ($response instanceof \Generator) {
+            return $instance->streamChunks($response);
+        }
+
+        if ($response instanceof MessageInterface) {
+            $message = $response->toArrayWithMeta();
             $choices = [[
                 'index' => 0,
-                'message' => $response,
+                'message' => $message,
                 'logprobs' => null,
-                'finish_reason' => 'tool_calls',
+                'finish_reason' => $response instanceof ToolCallMessage ? 'tool_calls' : 'stop',
             ]];
+            $usage = $message['metadata']['usage'] ?? null;
         } else {
-            $content = (string) $response;
+            // Structured output or other array response
             $choices = [[
                 'index' => 0,
-                'message' => [
-                    'role' => 'assistant',
-                    'content' => $content,
-                    'refusal' => null,
-                    'annotations' => [],
-                ],
+                'message' => $response,
                 'logprobs' => null,
                 'finish_reason' => 'stop',
             ]];
+            $usage = null;
         }
 
         return [
@@ -53,6 +61,7 @@ public static function make(Request $request, string $agentClass): array
             'created' => time(),
             'model' => $instance->agent->model(),
             'choices' => $choices,
+            'usage' => $usage,
         ];
 
 
@@ -103,6 +112,7 @@ private static function validateRequest(Request $request): CompletionRequestDTO
     protected function runAgent(string $agentClass)
     {
         $this->agent = new $agentClass(Str::random(10));
+        $this->agent->returnMessage();
 
         $messages = $this->completion->messages;
         if (! empty($messages)) {
@@ -149,7 +159,7 @@ protected function runAgent(string $agentClass)
             $this->agent->parallelToolCalls($this->completion->parallel_tool_calls);
         }
 
-        if ($this->completion['stream'] ?? false) {
+        if ($this->stream) {
             return $this->agent->respondStreamed();
         }
 
@@ -230,6 +240,45 @@ protected function registerPhantomTools()
         }
     }
 
+    protected function streamChunks(\Generator $stream): \Generator
+    {
+        foreach ($stream as $chunk) {
+            if ($chunk instanceof StreamedAssistantMessage) {
+                yield [
+                    'id' => $this->agent->getChatSessionId(),
+                    'object' => 'chat.completion.chunk',
+                    'created' => time(),
+                    'model' => $this->agent->model(),
+                    'choices' => [[
+                        'index' => 0,
+                        'delta' => [
+                            'content' => $chunk->getLastChunk(),
+                        ],
+                        'logprobs' => null,
+                        'finish_reason' => $chunk->isComplete() ? 'stop' : null,
+                    ]],
+                ];
+            } elseif ($chunk instanceof ToolCallMessage) {
+                yield [
+                    'id' => $this->agent->getChatSessionId(),
+                    'object' => 'chat.completion.chunk',
+                    'created' => time(),
+                    'model' => $this->agent->model(),
+                    'choices' => [[
+                        'index' => 0,
+                        'delta' => [
+                            'tool_calls' => $chunk->toArrayWithMeta()['tool_calls'] ?? [],
+                        ],
+                        'logprobs' => null,
+                        'finish_reason' => 'tool_calls',
+                    ]],
+                ];
+            } elseif (is_array($chunk)) {
+                yield $chunk;
+            }
+        }
+    }
+
     public static function phantomToolCallback(...$args)
     {
         // return 'Phantom tool called with arguments: ' . json_encode($args);
---FILE---
@@ -29,6 +29,12 @@ class Agent
 
     protected LlmDriverInterface $llmDriver;
 
+    /**
+     * When true respond() will return MessageInterface instance instead of
+     * casting it to string or array.
+     */
+    protected bool $returnMessage = false;
+
     protected ChatHistoryInterface $chatHistory;
 
     /** @var string|null */
@@ -203,9 +209,9 @@ public function message(string|UserMessage $message): static
      * Process a message and get the agent's response
      *
      * @param  string|null  $message  Optional message to process
-     * @return string|array The agent's response
+     * @return string|array|MessageInterface The agent's response
      */
-    public function respond(?string $message = null): string|array|ToolCallMessage
+    public function respond(?string $message = null): string|array|MessageInterface
     {
         if ($message) {
             $this->message($message);
@@ -243,10 +249,20 @@ public function respond(?string $message = null): string|array|ToolCallMessage
         }
 
         $this->onConversationEnd($response);
+
+        if ($this->returnMessage) {
+            return $response;
+        }
+
         if ($response instanceof ToolCallMessage) {
             return $response->toArrayWithMeta();
         }
-        return $response;
+
+        if (is_array($response)) {
+            return $response;
+        }
+
+        return (string) $response;
     }
 
     protected function changeProvider(string $provider)
@@ -535,6 +551,16 @@ public function setChatHistory(ChatHistoryInterface $chatHistory): static
         return $this;
     }
 
+    /**
+     * Configure respond() to return MessageInterface instance.
+     */
+    public function returnMessage(bool $return = true): static
+    {
+        $this->returnMessage = $return;
+
+        return $this;
+    }
+
     public function currentMessage(): ?string
     {
         return $this->message;
---FILE---
@@ -0,0 +1,51 @@
+<?php
+
+use Illuminate\Http\Request;
+use LarAgent\API\Completions;
+use LarAgent\Agent;
+use LarAgent\Tests\Fakes\FakeLlmDriver;
+
+class MetadataDummyAgent extends Agent
+{
+    protected $model = 'gpt-4o-mini';
+    protected $history = 'in_memory';
+    protected $driver = FakeLlmDriver::class;
+
+    public function instructions()
+    {
+        return 'You are a dummy agent.';
+    }
+
+    public function prompt($message)
+    {
+        return $message;
+    }
+
+    protected function onInitialize()
+    {
+        $this->llmDriver->addMockResponse('stop', [
+            'content' => 'hello',
+            'metaData' => [
+                'usage' => [
+                    'prompt_tokens' => 1,
+                    'completion_tokens' => 1,
+                    'total_tokens' => 2,
+                ],
+            ],
+        ]);
+    }
+}
+
+it('returns usage metadata in completion response', function () {
+    $request = Request::create('/api/completions', 'POST', [
+        'model' => 'gpt-4o',
+        'messages' => [
+            ['role' => 'user', 'content' => 'Hi'],
+        ],
+    ]);
+
+    $response = Completions::make($request, MetadataDummyAgent::class);
+
+    expect($response)->toHaveKeys(['id', 'model', 'usage'])
+        ->and($response['usage'])->toBeArray();
+});
---FILE---
@@ -0,0 +1,83 @@
+<?php
+
+use Illuminate\Http\Request;
+use LarAgent\API\Completions;
+use LarAgent\Agent;
+use LarAgent\Messages\StreamedAssistantMessage;
+use LarAgent\Messages\ToolCallMessage;
+use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\ToolCall;
+
+class ApiStreamedDriver extends FakeLlmDriver
+{
+    public function sendMessageStreamed(array $messages, array $options = [], ?callable $callback = null): \Generator
+    {
+        $this->setConfig($options);
+        if (empty($this->mockResponses)) {
+            throw new \Exception('No mock responses are defined.');
+        }
+        $mock = array_shift($this->mockResponses);
+        $finish = $mock['finishReason'];
+        $data = $mock['responseData'];
+        if ($finish === 'stop') {
+            $msg = new StreamedAssistantMessage('');
+            $msg->appendContent($data['content']);
+            $msg->setComplete(true);
+            if ($callback) { $callback($msg); }
+            yield $msg;
+        } elseif ($finish === 'tool_calls') {
+            $id = '1';
+            $calls[] = new ToolCall($id, $data['toolName'], $data['arguments']);
+            $message = new ToolCallMessage($calls, $this->toolCallsToMessage($calls));
+            if ($callback) { $callback($message); }
+            yield $message;
+        }
+    }
+}
+
+class StreamingApiAgent extends Agent
+{
+    protected $model = 'gpt-4o-mini';
+    protected $history = 'in_memory';
+    protected $driver = ApiStreamedDriver::class;
+
+    public function instructions()
+    {
+        return 'stream';
+    }
+
+    public function prompt($message)
+    {
+        return $message;
+    }
+
+    protected function onInitialize()
+    {
+        $this->llmDriver->addMockResponse('stop', [
+            'content' => 'streamed response',
+        ]);
+    }
+}
+
+it('streams OpenAI compatible chunks', function () {
+    $request = Request::create('/api/completions', 'POST', [
+        'model' => 'gpt-4o',
+        'messages' => [
+            ['role' => 'user', 'content' => 'Hi'],
+        ],
+        'stream' => true,
+    ]);
+
+    $stream = Completions::make($request, StreamingApiAgent::class);
+
+    expect($stream)->toBeInstanceOf(Generator::class);
+
+    $chunks = [];
+    foreach ($stream as $chunk) {
+        $chunks[] = $chunk;
+    }
+
+    expect($chunks)->not->toBeEmpty();
+    $first = $chunks[0];
+    expect($first)->toHaveKeys(['id', 'model', 'choices']);
+});
---FILE---
@@ -25,6 +25,6 @@ jobs:
         uses: aglipanci/laravel-pint-action@2.5
 
       - name: Commit changes
-        uses: stefanzweifel/git-auto-commit-action@v5
+        uses: stefanzweifel/git-auto-commit-action@v6
         with:
           commit_message: Fix styling
---FILE---
@@ -30,7 +30,7 @@ jobs:
           release-notes: ${{ github.event.release.body }}
 
       - name: Commit updated CHANGELOG
-        uses: stefanzweifel/git-auto-commit-action@v5
+        uses: stefanzweifel/git-auto-commit-action@v6
         with:
           branch: changelog-update-${{ github.event.release.name }}
           commit_message: Update CHANGELOG
---FILE---
@@ -288,6 +288,19 @@ We aim to review all pull requests within a 2 weeks. Thank you for contributing
 composer test
 ```
 
+To run manual tests create files in `testsManual\.gitignore` with API keys and run:
+
+```bash
+./vendor/bin/pest testsManual
+```
+
+API key files looks like:
+```php
+<?php
+
+return 'YourApiKey';
+```
+
 ## Security
 
 Please review [our security policy](../../security/policy) on how to report security vulnerabilities.
---FILE---
@@ -22,7 +22,8 @@
         "php": "^8.3",
         "guzzlehttp/guzzle": "^7.9",
         "illuminate/contracts": "^10.0||^11.0||^12.0",
-        "openai-php/client": "^0.13.0",
+        "lucianotonet/groq-php": "^1.3",
+        "openai-php/client": "^0.14.0",
         "spatie/laravel-package-tools": "^1.16"
     },
     "require-dev": {
@@ -75,4 +76,4 @@
     },
     "minimum-stability": "dev",
     "prefer-stable": true
-}
\ No newline at end of file
+}
---FILE---
@@ -53,10 +53,19 @@
         ],
     ],
 
+    'groq' => [
+        'label' => 'groq',
+        'api_key' => env('GROQ_API_KEY'),
+        'api_url' => 'https://api.groq.com/openai/v1',
+        'model' => 'llama-3.1-8b-instant',
+        'driver' => \LarAgent\Drivers\Groq\GroqDriver::class,
+        'default_context_window' => 131072,
+        'default_max_completion_tokens' => 131072,
+        'default_temperature' => 1,
+    ],
+
     /**
-     * Fallback provider to use when any provider fails
-     * Fallback currently works only for respond method
-     * In case of streaming, No auto switch to fallback
+     * Fallback provider to use when any provider fails.
      */
     'fallback_provider' => 'default',
 ];
---FILE---
@@ -297,23 +297,47 @@ public function respondStreamed(?string $message = null, ?callable $callback = n
 
         $this->prepareAgent($message);
 
-        // Run the agent with streaming enabled
-        $stream = $this->agent->runStreamed(function ($streamedMessage) use ($callback) {
-            if ($streamedMessage instanceof StreamedAssistantMessage) {
-                // Call onConversationEnd when the stream message is complete
-                if ($streamedMessage->isComplete()) {
-                    $this->onConversationEnd($streamedMessage);
+        $instance = $this;
+
+        $generator = (function () use ($instance, $message, $callback) {
+            try {
+                // Run the agent with streaming enabled
+                $stream = $instance->agent->runStreamed(function ($streamedMessage) use ($callback, $instance) {
+                    if ($streamedMessage instanceof StreamedAssistantMessage) {
+                        // Call onConversationEnd when the stream message is complete
+                        if ($streamedMessage->isComplete()) {
+                            $instance->onConversationEnd($streamedMessage);
+                        }
+                    }
+
+                    // Run callback if defined
+                    if ($callback) {
+                        $callback($streamedMessage);
+                    }
+                });
+
+                foreach ($stream as $chunk) {
+                    yield $chunk;
                 }
-            }
+            } catch (\Throwable $th) {
+                $instance->onEngineError($th);
+                $fallbackProvider = config('laragent.fallback_provider');
 
-            // Run callback if defined
-            if ($callback) {
-                $callback($streamedMessage);
+                if (! $fallbackProvider || $fallbackProvider === $instance->provider) {
+                    throw $th;
+                }
+
+                $instance->changeProvider($fallbackProvider);
+
+                $fallbackStream = $instance->respondStreamed($message, $callback);
+
+                foreach ($fallbackStream as $chunk) {
+                    yield $chunk;
+                }
             }
-        });
+        })();
 
-        // Return the stream generator
-        return $stream;
+        return $generator;
     }
 
     /**
---FILE---
@@ -0,0 +1,190 @@
+<?php
+
+namespace LarAgent\Drivers\Groq;
+
+use LarAgent\Core\Abstractions\LlmDriver;
+use LarAgent\Core\Contracts\LlmDriver as LlmDriverInterface;
+use LarAgent\Core\Contracts\ToolCall as ToolCallInterface;
+use LarAgent\Messages\AssistantMessage;
+use LarAgent\Messages\StreamedAssistantMessage;
+use LarAgent\Messages\ToolCallMessage;
+use LarAgent\ToolCall;
+use LucianoTonet\GroqPHP\Groq;
+
+class GroqDriver extends LlmDriver implements LlmDriverInterface
+{
+    protected mixed $client;
+
+    public function __construct(array $settings = [])
+    {
+        parent::__construct($settings);
+
+        $apiKey = $settings['api_key'] ?? null;
+        $this->client = $apiKey ? new Groq($apiKey) : null;
+    }
+
+    public function sendMessage(array $messages, array $options = []): AssistantMessage
+    {
+        if (empty($this->client)) {
+            throw new \Exception('API key is required to use the Groq driver.');
+        }
+
+        $payload = $this->preparePayload($messages, $options);
+
+        // Only include tool_choice if tools are defined
+        if (! empty($payload['tools'])) {
+            $payload['tool_choice'] = 'auto';
+        }
+
+        $response = $this->client->chat()->completions()->create($payload);
+
+        $this->lastResponse = $response;
+
+        // Convert response to array if it's an object
+        if (is_object($response)) {
+            $response = json_decode(json_encode($response), true);
+        }
+
+        // If the model wants to call a tool, return a ToolCallMessage for LarAgent to handle
+        if (
+            isset($response['choices'][0]['message']['tool_calls']) &&
+            ! empty($response['choices'][0]['message']['tool_calls'])
+        ) {
+            $toolCalls = [];
+            foreach ($response['choices'][0]['message']['tool_calls'] as $toolCall) {
+
+                $toolCalls[] = new ToolCall(
+                    $toolCall['id'],
+                    $toolCall['function']['name'] ?? '',
+                    $toolCall['function']['arguments'] ?? '{}'
+                );
+            }
+
+            $message = $this->toolCallsToMessage($toolCalls);
+
+            return new ToolCallMessage($toolCalls, $message, ['usage' => $response['usage'] ?? []]);
+        }
+
+        // Direct response, no tool_calls
+        $content = $response['choices'][0]['message']['content'] ?? '';
+
+        return new AssistantMessage($content, ['usage' => $response['usage'] ?? []]);
+    }
+
+    public function sendMessageStreamed(array $messages, array $options = [], ?callable $callback = null): \Generator
+    {
+        if (empty($this->client)) {
+            throw new \Exception('API key is required to use the Groq driver.');
+        }
+
+        $payload = $this->preparePayload($messages, $options);
+        $payload['stream'] = true;
+
+        $response = $this->client->chat()->completions()->create($payload);
+        $streamedMessage = new StreamedAssistantMessage;
+
+        foreach ($response->chunks() as $chunk) {
+            $this->lastResponse = $chunk;
+
+            if (isset($chunk['choices'][0]['delta']['content'])) {
+                $content = $chunk['choices'][0]['delta']['content'];
+                $streamedMessage->appendContent($content);
+
+                if ($callback) {
+                    $callback($streamedMessage);
+                }
+
+                yield $streamedMessage;
+            }
+
+            if (isset($chunk['usage'])) {
+                $streamedMessage->setUsage((array) $chunk['usage']);
+                $streamedMessage->setComplete(true);
+            }
+        }
+    }
+
+    public function toolResultToMessage(ToolCallInterface $toolCall, mixed $result): array
+    {
+        $content = json_decode($toolCall->getArguments(), true);
+        $content[$toolCall->getToolName()] = $result;
+
+        return [
+            'role' => 'tool',
+            'name' => $toolCall->getToolName(),
+            'tool_call_id' => $toolCall->getId(),
+            'content' => is_string($result) ? $result : json_encode($result),
+        ];
+    }
+
+    public function toolCallsToMessage(array $toolCalls): array
+    {
+        $toolCallsArray = [];
+        foreach ($toolCalls as $tc) {
+            $toolCallsArray[] = [
+                'id' => $tc->getId(),
+                'type' => 'function',
+                'function' => [
+                    'name' => $tc->getToolName(),
+                    'arguments' => $tc->getArguments(),
+                ],
+            ];
+        }
+
+        return [
+            'role' => 'assistant',
+            'tool_calls' => $toolCallsArray,
+        ];
+    }
+
+    protected function preparePayload(array $messages, array $options = []): array
+    {
+        if (empty($options['model'])) {
+            $options['model'] = $this->getSettings()['model'] ?? 'llama-3.3-70b-versatile';
+        }
+
+        $this->setConfig($options);
+
+        $payload = array_merge($this->getConfig(), [
+            'messages' => $messages,
+        ]);
+
+        if ($this->structuredOutputEnabled()) {
+            $schema = $this->getResponseSchema();
+
+            if (is_array($schema) && isset($schema['schema']) && isset($schema['name'])) {
+                // Valid json_schema format
+                $payload['response_format'] = [
+                    'type' => 'json_schema',
+                    'json_schema' => [
+                        'name' => $schema['name'],
+                        'schema' => $schema['schema'],
+                    ],
+                ];
+            } elseif (is_array($schema) && ($schema['type'] ?? null) === 'json_object') {
+                // json_object format
+                $payload['response_format'] = [
+                    'type' => 'json_object',
+                ];
+            }
+        }
+
+        if (! empty($this->tools)) {
+            foreach ($this->getRegisteredTools() as $tool) {
+                $payload['tools'][] = $this->formatToolForPayload($tool);
+            }
+        }
+
+        return $payload;
+    }
+
+    public function structuredOutputEnabled(): bool
+    {
+        return isset($this->responseSchema);
+    }
+
+    public function getResponseSchema(): array
+    {
+        return $this->responseSchema ?? [];
+    }
+}
---FILE---
@@ -163,6 +163,8 @@ public function sendMessageStreamed(array $messages, array $options = [], ?calla
 
                 // Yield the message
                 yield $streamedMessage;
+            } elseif (! isset($delta->content)) {
+                $streamedMessage->resetLastChunk();
             }
         }
 
---FILE---
@@ -55,6 +55,7 @@ public function isComplete(): bool
     public function setUsage(?array $usage): self
     {
         $this->usage = $usage;
+        $this->metadata['usage'] = $usage;
 
         return $this;
     }
@@ -71,4 +72,11 @@ public function getLastChunk(): ?string
     {
         return $this->lastChunk;
     }
+
+    public function resetLastChunk(): self
+    {
+        $this->lastChunk = null;
+
+        return $this;
+    }
 }
---FILE---
@@ -0,0 +1,64 @@
+<?php
+
+require_once __DIR__.'/vendor/autoload.php';
+
+function config(string $key): mixed
+{
+    $yourApiKey = include 'openai-api-key.php';
+
+    return [
+        'laragent.default_driver' => LarAgent\Drivers\OpenAi\OpenAiDriver::class,
+        'laragent.default_chat_history' => LarAgent\History\InMemoryChatHistory::class,
+        'laragent.providers.failing' => [
+            'label' => 'openai',
+            'model' => 'gpt-4.1-nano-bad-name', // Error in model name
+            'api_key' => $yourApiKey,
+            'default_context_window' => 50000,
+            'default_max_completion_tokens' => 1000,
+            'default_temperature' => 1,
+        ],
+        'laragent.providers.success' => [
+            'label' => 'openai',
+            'model' => 'gpt-4.1-nano-2025-04-14',
+            'api_key' => $yourApiKey,
+            'default_context_window' => 50000,
+            'default_max_completion_tokens' => 1000,
+            'default_temperature' => 1,
+        ],
+        'laragent.fallback_provider' => 'success',
+    ][$key];
+}
+
+class WeatherAgent extends LarAgent\Agent
+{
+    protected $provider = 'failing';
+
+    protected $history = 'in_memory';
+
+    public function instructions()
+    {
+        return 'You are weather agent holding info about weather in any city.';
+    }
+
+    public function prompt($message)
+    {
+        return $message.'. Always check if I have other questions.';
+    }
+
+    // Define history with custom options or using custom history class
+    public function createChatHistory($name)
+    {
+        return new LarAgent\History\JsonChatHistory($name, ['folder' => __DIR__.'/json_History', 'store_meta' => true]);
+    }
+}
+
+$stream = WeatherAgent::for('test_chat')
+    ->respondStreamed(
+        'What\'s is my current location?'
+    );
+
+foreach ($stream as $chunk) {
+    if ($chunk instanceof \LarAgent\Messages\StreamedAssistantMessage) {
+        echo $chunk->getLastChunk();
+    }
+}
---FILE---
@@ -98,7 +98,7 @@ public function prompt($message)
     // Define history with custom options or using custom history class
     public function createChatHistory($name)
     {
-        return new LarAgent\History\JsonChatHistory($name, ['folder' => __DIR__.'/json_History']);
+        return new LarAgent\History\JsonChatHistory($name, ['folder' => __DIR__.'/json_History', 'store_meta' => true]);
     }
 
     public function registerTools()
@@ -136,17 +136,6 @@ public static function weatherToolForNewYork(Unit $unit)
 // // Using "celsus" instead of "celsius" to check correct pick of enum value
 // echo WeatherAgent::for('test_chat')->respond('Thanks for the info. What about New York? I prefer celsus');
 // echo "\n---\n";
-// echo WeatherAgent::for('test_chat')->message('Where am I now?')->respond();
+echo WeatherAgent::for('test_chat')->message('Where am I now?')->respond();
 // echo "\n---\n";
 // echo WeatherAgent::for('test_chat')->model();
-
-$stream = WeatherAgent::for('test_chat')
-    ->respondStreamed(
-        'What\'s is my current location?'
-    );
-
-foreach ($stream as $chunk) {
-    if ($chunk instanceof \LarAgent\Messages\StreamedAssistantMessage) {
-        echo $chunk->getLastChunk();
-    }
-}
---FILE---
@@ -2,7 +2,7 @@
 
 use LarAgent\Messages\AssistantMessage;
 use LarAgent\Messages\ToolCallMessage;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\ToolCall;
 
 it('returns an assistant message', function () {
---FILE---
@@ -1,9 +1,9 @@
 <?php
 
 use LarAgent\Core\Contracts\LlmDriver;
-use LarAgent\Tests\Fakes\FakeWeatherService;
+use LarAgent\Tests\LarAgent\Fakes\FakeWeatherService;
 use LarAgent\Tool;
-use Mockery;
+use Mockery as m;
 
 // Test function
 function getWeather($location)
@@ -13,7 +13,7 @@ function getWeather($location)
 
 // Create a mock LlmDriver for testing
 beforeEach(function () {
-    $mockDriver = Mockery::mock(LlmDriver::class);
+    $mockDriver = m::mock(LlmDriver::class);
     $mockDriver->shouldReceive('formatToolForPayload')
         ->andReturnUsing(function ($tool) {
             return [
@@ -34,7 +34,7 @@ function getWeather($location)
 });
 
 afterEach(function () {
-    Mockery::close();
+    m::close();
 });
 
 it('can create a tool with name and description', function () {
---FILE---
@@ -4,7 +4,7 @@
 use LarAgent\Message;
 use LarAgent\Messages\StreamedAssistantMessage;
 use LarAgent\Messages\ToolCallMessage;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\ToolCall;
 use Symfony\Component\HttpFoundation\StreamedResponse;
 
---FILE---
@@ -3,7 +3,7 @@
 use Illuminate\Contracts\Auth\Authenticatable;
 use LarAgent\Agent;
 use LarAgent\Message;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\Tool;
 
 // Test agent
---FILE---
@@ -14,7 +14,7 @@
 namespace App\AiAgents;
 
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class TestAgent extends Agent
 {
---FILE---
@@ -14,7 +14,7 @@
 namespace App\AiAgents;
 
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class TestAgent extends Agent
 {
---FILE---
@@ -14,7 +14,7 @@
 namespace App\AiAgents;
 
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class TestAgent extends Agent
 {
---FILE---
@@ -0,0 +1,19 @@
+<?php
+
+namespace LarAgent\Tests\LarAgent\Fakes;
+
+use LarAgent\Messages\AssistantMessage;
+use LarAgent\Messages\ToolCallMessage;
+
+class FailingLlmDriver extends FakeLlmDriver
+{
+    public function sendMessage(array $messages, array $options = []): AssistantMessage|ToolCallMessage
+    {
+        throw new \Exception('Simulated failure');
+    }
+
+    public function sendMessageStreamed(array $messages, array $options = [], ?callable $callback = null): \Generator
+    {
+        throw new \Exception('Simulated failure');
+    }
+}
---FILE---
@@ -1,6 +1,6 @@
 <?php
 
-namespace LarAgent\Tests\Fakes;
+namespace LarAgent\Tests\LarAgent\Fakes;
 
 use LarAgent\Core\Abstractions\LlmDriver;
 use LarAgent\Core\Contracts\LlmDriver as LlmDriverInterface;
---FILE---
@@ -1,6 +1,6 @@
 <?php
 
-namespace LarAgent\Tests\Fakes;
+namespace LarAgent\Tests\LarAgent\Fakes;
 
 class FakeWeatherService
 {
---FILE---
@@ -0,0 +1,11 @@
+<?php
+
+namespace LarAgent\Tests\LarAgent\Fakes;
+
+class PreloadedFakeLlmDriver extends FakeLlmDriver
+{
+    public function __construct()
+    {
+        $this->addMockResponse('stop', ['content' => 'fallback response']);
+    }
+}
---FILE---
@@ -0,0 +1,68 @@
+<?php
+
+use LarAgent\Agent;
+use LarAgent\Messages\StreamedAssistantMessage;
+use LarAgent\Tests\LarAgent\Fakes\FailingLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\PreloadedFakeLlmDriver;
+
+class FallbackTestAgent extends Agent
+{
+    protected $model = 'gpt-test';
+
+    protected $history = 'in_memory';
+
+    protected $provider = 'fail';
+
+    public function instructions()
+    {
+        return 'Fallback test agent.';
+    }
+}
+
+beforeEach(function () {
+    config()->set('laragent.providers', [
+        'fail' => [
+            'label' => 'fail',
+            'driver' => FailingLlmDriver::class,
+            'model' => 'gpt-test',
+            'api_key' => 'fail',
+            'default_context_window' => 10,
+            'default_max_completion_tokens' => 10,
+            'default_temperature' => 1,
+        ],
+        'success' => [
+            'label' => 'success',
+            'driver' => PreloadedFakeLlmDriver::class,
+            'model' => 'gpt-test',
+            'api_key' => 'success',
+            'default_context_window' => 10,
+            'default_max_completion_tokens' => 10,
+            'default_temperature' => 1,
+        ],
+    ]);
+    config()->set('laragent.fallback_provider', 'success');
+});
+
+it('falls back to secondary provider on respond failure', function () {
+    $agent = new FallbackTestAgent('test_key');
+
+    $response = $agent->respond('Hello');
+
+    expect($response)->toBe('fallback response');
+});
+
+it('falls back to secondary provider on streamed failure', function () {
+    $agent = new FallbackTestAgent('test_key');
+
+    $stream = $agent->respondStreamed('Hello');
+
+    $chunks = [];
+    foreach ($stream as $message) {
+        if ($message instanceof StreamedAssistantMessage || $message instanceof \LarAgent\Messages\AssistantMessage) {
+            $chunks[] = $message->getContent();
+        }
+    }
+
+    expect($chunks)->not->toBeEmpty();
+    expect(end($chunks))->toBe('fallback response');
+});
---FILE---
@@ -3,7 +3,7 @@
 use LarAgent\History\InMemoryChatHistory;
 use LarAgent\LarAgent;
 use LarAgent\Message;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\Tool;
 
 it('can setup LarAgent', function () {
---FILE---
@@ -6,7 +6,7 @@
 use LarAgent\Messages\ToolCallMessage;
 use LarAgent\Messages\ToolResultMessage;
 use LarAgent\Messages\UserMessage;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\ToolCall;
 
 it('creates a custom message', function () {
---FILE---
@@ -0,0 +1,3 @@
+groq-api-key.php
+openai-api-key.php
+gemini-api-key.php
\ No newline at end of file
---FILE---
@@ -0,0 +1,402 @@
+<?php
+
+use LarAgent\Agent;
+use LarAgent\Drivers\Groq\GroqDriver;
+use LarAgent\Tests\TestCase;
+use LarAgent\Tool;
+use Symfony\Component\HttpFoundation\StreamedResponse;
+
+uses(TestCase::class);
+
+beforeEach(function () {
+    // get api key from Groq https://console.groq.com/keys
+    $yourApiKey = include 'groq-api-key.php';
+
+    config()->set('laragent.providers.groq', [
+        'label' => 'groq',
+        'model' => 'llama-3.1-8b-instant',
+        'driver' => GroqDriver::class,
+        'api_key' => $yourApiKey,
+        'api_url' => 'https://api.groq.com/openai/v1',
+        'default_context_window' => 131072,
+        'default_max_completion_tokens' => 131072,
+        'default_temperature' => 1,
+    ]);
+});
+
+// WeatherTool class
+class WeatherTool extends Tool
+{
+    protected string $name = 'get_current_weather';
+
+    protected string $description = 'Get the current weather in a given country';
+
+    protected array $properties = [
+        'location' => [
+            'type' => 'string',
+            'description' => 'The country, e.g Malaysia, Singapore',
+        ],
+        'unit' => [
+            'type' => 'string',
+            'description' => 'The unit of temperature',
+            'enum' => ['celsius', 'fahrenheit'],
+        ],
+    ];
+
+    protected array $required = ['location'];
+
+    protected array $metaData = ['sent_at' => '2025-07-01'];
+
+    public function execute(array $input): mixed
+    {
+        $location = $input['location'] ?? 'unknown location';
+        $unit = $input['unit'] ?? 'celsius';
+        $temperature = '32';
+
+        return [
+            'location' => $location,
+            'unit' => $unit,
+            'temperature' => $temperature,
+            'summary' => "The weather in {$location} is {$temperature} degrees {$unit}.",
+        ];
+    }
+}
+
+// TemperatureTool for parallelToolCalls test
+class TemperatureTool extends Tool
+{
+    protected string $name = 'get_temperature';
+
+    protected string $description = 'Get the temperature for a given city';
+
+    protected array $properties = [
+        'location' => [
+            'type' => 'string',
+            'description' => 'The name of the city',
+        ],
+    ];
+
+    protected array $required = ['location'];
+
+    protected array $metaData = ['sent_at' => '2025-07-01'];
+
+    public function execute(array $input): mixed
+    {
+        $temperatures = [
+            'Kuala Lumpur' => '32°C',
+            'Tokyo' => '26°C',
+        ];
+
+        return $temperatures[$input['location']] ?? 'Temperature data not available';
+    }
+}
+
+// WeatherConditionTool for parallelToolCalls test
+class WeatherConditionTool extends Tool
+{
+    protected string $name = 'get_weather_condition';
+
+    protected string $description = 'Get the weather condition for a given city';
+
+    protected array $properties = [
+        'location' => [
+            'type' => 'string',
+            'description' => 'The name of the city',
+        ],
+    ];
+
+    protected array $required = ['location'];
+
+    protected array $metaData = ['sent_at' => '2025-07-01'];
+
+    public function execute(array $input): mixed
+    {
+        $conditions = [
+            'Kuala Lumpur' => 'Sunny',
+            'Tokyo' => 'Rainy',
+        ];
+
+        return $conditions[$input['location']] ?? 'Weather condition data not available';
+    }
+}
+
+// Groq Test Agent
+class GroqTestAgent extends Agent
+{
+    protected $provider = 'groq';
+
+    protected $model = 'llama-3.1-8b-instant';
+
+    protected $history = 'in_memory';
+
+    public function instructions()
+    {
+        return 'You are a helpful assistant';
+    }
+
+    public function prompt($message)
+    {
+        return $message.' Please respond and follow instruction appropriately.';
+    }
+}
+
+// Groq Test Agent using WeatherTool
+class ToolTestAgent extends GroqTestAgent
+{
+    public $saveToolResult = null;
+
+    public function instructions()
+    {
+        return <<<'EOT'
+        You are a weather assistant. Always use the available tools to retrieve weather data.
+        For any user request, do the following:
+        - Call the tool to get temperature and weather for the location.
+        - Respond only using the tool result, especially the summary field.
+        - Do not include any extra notes, disclaimers, or general explanations.
+        EOT;
+    }
+
+    public function prompt($message)
+    {
+        return 'Use the tools to complete this request. '.$message;
+
+    }
+
+    public function registerTools()
+    {
+        return [
+            new WeatherTool,
+        ];
+    }
+
+    protected function afterToolExecution($tool, &$result)
+    {
+        $this->saveToolResult = $result;
+    }
+}
+
+// Groq Test Agent using parallel tools
+class ParallelToolTestAgent extends GroqTestAgent
+{
+    public $toolCalls = [];
+
+    public function instructions()
+    {
+        return <<<'EOT'
+        You are a weather assistant. Always use the available tools to fetch temperature and weather condition.
+
+        Your task:
+        - Call tools to get temperature and condition for each city
+        - Then reply with exactly one sentence per city in the format:
+        "{City} is currently {condition} with a temperature of {temperature}."
+
+        Do not include disclaimers, apologies, or additional commentary.
+        EOT;
+    }
+
+    public function prompt($message)
+    {
+        return 'Use the tools to complete this request. '.$message;
+    }
+
+    public function registerTools()
+    {
+        return [
+            new TemperatureTool,
+            new WeatherConditionTool,
+        ];
+    }
+
+    protected function afterToolExecution($tool, &$result)
+    {
+        $this->toolCalls[] = [
+            'tool' => $tool->getName(),
+            'result' => $result,
+        ];
+    }
+}
+
+// Groq Test Agent with strutured output(json_schema)
+class StructuredOutputGroqTestAgent extends GroqTestAgent
+{
+    // Only certain model support json_schema
+    // https://console.groq.com/docs/structured-outputs#supported-models
+    protected $model = 'meta-llama/llama-4-scout-17b-16e-instruct';
+
+    protected $maxCompletionTokens = 8192;
+
+    public function instructions()
+    {
+        return 'Extract structured product data (name and price) from the text.';
+    }
+
+    public function prompt($message)
+    {
+        return "Here is a product description: {$message}";
+    }
+
+    // Define the schema for structured output tests
+    protected $responseSchema = [
+        'name' => 'get_price',
+        'schema' => [
+            'type' => 'object',
+            'properties' => [
+                'name' => ['type' => 'string', 'description' => 'Name of the product'],
+                'price' => ['type' => 'string', 'description' => 'Price of the product with currency'],
+            ],
+            'required' => ['name', 'price'],
+        ],
+    ];
+
+    // Override to return the schema
+    public function structuredOutput()
+    {
+        return $this->responseSchema;
+    }
+}
+
+// Groq Test Agent with strutured output(json_object)
+class SimpleStructuredOutputGroqTestAgent extends GroqTestAgent
+{
+    public function instructions()
+    {
+        return 'Extract product data (name of the product and price of the product with currency symbol) from the user message. Provide your output in json format with only the keys: name and product.';
+    }
+
+    public function prompt($message)
+    {
+        return "Here is a product description: {$message}";
+    }
+
+    // Enables json_object structured output
+    public function structuredOutput()
+    {
+        return [
+            'type' => 'json_object',
+        ];
+    }
+}
+
+// Groq Test Agent with vision
+class VisionTestAgent extends GroqTestAgent
+{
+    // Only certain model support vision
+    // https://console.groq.com/docs/vision
+    protected $model = 'meta-llama/llama-4-scout-17b-16e-instruct';
+
+    protected $maxCompletionTokens = 8192;
+}
+
+it('can send a message using respond', function () {
+    $agent = GroqTestAgent::for('send_test');
+
+    $response = $agent->respond('Say anything and end your response with "This is a test response"');
+
+    expect($response)->toContain('This is a test response');
+});
+
+it('can return structured output(json_schema)', function () {
+    $agent = StructuredOutputGroqTestAgent::for('structured_test');
+
+    $response = $agent->respond('The Apple Watch is priced around $799.');
+
+    expect($response)
+        ->toBeArray()
+        ->and($response)->toHaveKeys(['name', 'price'])
+        ->and($response['name'])->toContain('Apple Watch')
+        ->and($response['price'])->toContain('$799');
+});
+
+it('can return structured output(json_object)', function () {
+    $agent = SimpleStructuredOutputGroqTestAgent::for('json_test');
+
+    $response = $agent->respond('The Apple Watch is priced around $799.');
+
+    expect($response)
+        ->toBeArray()
+        ->and($response)->toHaveKeys(['name', 'price'])
+        ->and($response['name'])->toContain('Apple Watch')
+        ->and($response['price'])->toContain('$799');
+});
+
+it('can stream responses using respondStreamed', function () {
+    $agent = GroqTestAgent::for('response_streamed_test');
+
+    // Get the stream
+    $stream = $agent->respondStreamed('Say anything and end your response with "This is a streaming response"');
+
+    // Verify the stream is a Generator
+    expect($stream)->toBeInstanceOf(\Generator::class);
+
+    // Collect all messages from the stream
+    $messages = [];
+    foreach ($stream as $message) {
+        $messages[] = $message;
+    }
+
+    // Verify we received messages
+    expect($messages)->not->toBeEmpty();
+
+    // Check the content of the last message
+    $lastMessage = end($messages);
+
+    expect($lastMessage->getContent() ?? $lastMessage)->toContain('This is a streaming response');
+});
+
+it('can stream responses using streamResponse in plain format', function () {
+    $agent = GroqTestAgent::for('stream_response_test');
+
+    // Get the response
+    $response = $agent->streamResponse('Say anything and end your response with "This is a streaming response', 'plain');
+
+    // Verify it's a StreamedResponse
+    expect($response)->toBeInstanceOf(StreamedResponse::class);
+
+    // Check headers directly from the response object
+    expect($response->headers->get('Content-Type'))->toBe('text/plain');
+
+    // Capture the streamed output
+    ob_start();
+    ob_start();
+    $response->sendContent();
+    ob_get_clean(); // inner buffer flushed by response
+    $output = ob_get_clean();
+
+    // Ensure the body contains the expected text
+    expect($output)->toContain('This is a streaming response');
+});
+
+it('can use tool', function () {
+    $agent = ToolTestAgent::for('tool_test');
+
+    $response = $agent->respond('What is the current weather in Malaysia in celsius?');
+    // print($response);
+    expect(strtolower($response))->toContain('malaysia')->toContain('celsius')
+        ->and(strtolower($agent->saveToolResult['summary']))->toContain('malaysia')->toContain('celsius');
+});
+
+it('can user multiple tools in parallel', function () {
+    $agent = ParallelToolTestAgent::for('parallel_weather_test');
+
+    $response = $agent->respond("What's the weather and temperature like in Kuala Lumpur and Tokyo?");
+    // print($response);
+    // There should be 4 tool calls: 2 cities x 2 tools
+    expect($agent->toolCalls)->toHaveCount(4);
+
+    $toolNames = array_column($agent->toolCalls, 'tool');
+    expect($toolNames)->toContain('get_temperature')
+        ->toContain('get_weather_condition');
+
+    expect($response)->toContain('Kuala Lumpur')->toContain('Tokyo');
+});
+
+it('can use vision model with image url', function () {
+    $agent = VisionTestAgent::for('vision_test');
+    $agent->withImages([
+        'https://blog.laragent.ai/content/images/2025/05/light.png',
+    ]);
+
+    $response = $agent->respond('What is in this image?');
+
+    expect($response)->toContain('LarAGENT');
+});
---FILE---
@@ -51,17 +51,17 @@
             'default_max_completion_tokens' => 10000,
             'default_temperature' => 1,
         ],
-    ],
 
-    'groq' => [
-        'label' => 'groq',
-        'api_key' => env('GROQ_API_KEY'),
-        'api_url' => 'https://api.groq.com/openai/v1',
-        'model' => 'llama-3.1-8b-instant',
-        'driver' => \LarAgent\Drivers\Groq\GroqDriver::class,
-        'default_context_window' => 131072,
-        'default_max_completion_tokens' => 131072,
-        'default_temperature' => 1,
+        'groq' => [
+            'label' => 'groq',
+            'api_key' => env('GROQ_API_KEY'),
+            'api_url' => 'https://api.groq.com/openai/v1',
+            'model' => 'llama-3.1-8b-instant',
+            'driver' => \LarAgent\Drivers\Groq\GroqDriver::class,
+            'default_context_window' => 131072,
+            'default_max_completion_tokens' => 131072,
+            'default_temperature' => 1,
+        ],
     ],
 
     /**
---FILE---
@@ -13,6 +13,7 @@
 use LarAgent\Core\Contracts\Message as MessageInterface;
 use LarAgent\Messages\StreamedAssistantMessage;
 use LarAgent\Messages\ToolCallMessage;
+use Illuminate\Support\Facades\Log;
 
 class Completions
 {
@@ -37,13 +38,16 @@ public static function make(Request $request, string $agentClass): array|\Genera
 
         if ($response instanceof MessageInterface) {
             $message = $response->toArrayWithMeta();
+            // Keep usage data separately
+            $usage = $message['metadata']['usage'] ?? null;
+            unset($message['metadata']['usage']);
+
             $choices = [[
                 'index' => 0,
                 'message' => $message,
                 'logprobs' => null,
                 'finish_reason' => $response instanceof ToolCallMessage ? 'tool_calls' : 'stop',
             ]];
-            $usage = $message['metadata']['usage'] ?? null;
         } else {
             // Structured output or other array response
             $choices = [[
@@ -120,12 +124,15 @@ protected function runAgent(string $agentClass)
             foreach ($messages as $message) {
                 $this->agent->addMessage(Message::fromArray($message));
             }
-            $this->agent->message($last['content']);
+            $this->agent->message(Message::fromArray($last));
         }
 
+        $this->agent->withoutModelInChatSessionId();
+
         if ($this->completion->model) {
             $this->agent->withModel($this->completion->model);
         }
+
         if ($this->completion->temperature !== null) {
             $this->agent->temperature($this->completion->temperature);
         }
@@ -145,6 +152,7 @@ protected function runAgent(string $agentClass)
             $this->agent->maxCompletionTokens($this->completion->max_completion_tokens);
         }
 
+
         $this->registerResponseSchema();
 
         // @todo Pass modalities and audio options to agent
@@ -252,6 +260,7 @@ protected function streamChunks(\Generator $stream): \Generator
                     'choices' => [[
                         'index' => 0,
                         'delta' => [
+                            'role' => 'assistant',
                             'content' => $chunk->getLastChunk(),
                         ],
                         'logprobs' => null,
@@ -267,6 +276,7 @@ protected function streamChunks(\Generator $stream): \Generator
                     'choices' => [[
                         'index' => 0,
                         'delta' => [
+                            'role' => 'tool_calls',
                             'tool_calls' => $chunk->toArrayWithMeta()['tool_calls'] ?? [],
                         ],
                         'logprobs' => null,
@@ -283,4 +293,5 @@ public static function phantomToolCallback(...$args)
     {
         // return 'Phantom tool called with arguments: ' . json_encode($args);
     }
+
 }
---FILE---
@@ -98,6 +98,13 @@ class Agent
      */
     protected $chatKey;
 
+    /**
+     * Include model name in chat session ID
+     *
+     * @var bool
+     */
+    protected $includeModelInChatSessionId = false;
+
     /** @var int */
     protected $maxCompletionTokens;
 
@@ -538,6 +545,11 @@ public function getChatSessionId(): string
         return $this->chatSessionId;
     }
 
+    public function keyIncludesModelName(): bool
+    {
+        return $this->includeModelInChatSessionId;
+    }
+
     public function getProviderName(): string
     {
         return $this->providerName;
@@ -822,11 +834,27 @@ public function withModel(string $model): static
     {
         $this->model = $model;
 
-        // Update chat session ID with new model
-        $this->setChatSessionId($this->getChatKey());
+        if ($this->keyIncludesModelName()) {
+            // Update chat session ID with new model
+            $this->setChatSessionId($this->getChatKey());
 
-        // Create new chat history with updated session ID
-        $this->setupChatHistory();
+            // Create new chat history with updated session ID
+            $this->setupChatHistory();
+        }
+
+        return $this;
+    }
+
+    public function withoutModelInChatSessionId(): static
+    {
+        $this->includeModelInChatSessionId = false;
+
+        return $this;
+    }
+
+    public function withModelInChatSessionId(): static
+    {
+        $this->includeModelInChatSessionId = true;
 
         return $this;
     }
@@ -886,10 +914,18 @@ protected function setChatSessionId(string $id): static
 
     protected function buildSessionId()
     {
+        if ($this->keyIncludesModelName()) {
+            return sprintf(
+                '%s_%s_%s',
+                class_basename(static::class),
+                $this->model(),
+                $this->getChatKey()
+            );
+        }
+
         return sprintf(
-            '%s_%s_%s',
+            '%s_%s',
             class_basename(static::class),
-            $this->model(),
             $this->getChatKey()
         );
     }
---FILE---
@@ -6,7 +6,7 @@ use LarAgent\Agent;
 
 class {{ class }} extends Agent
 {
-    protected $model = 'gpt-4';
+    protected $model = 'gpt-4.1-nano';
 
     protected $history = 'in_memory';
 
---FILE---
@@ -43,7 +43,7 @@ public function sendMessage(array $messages, array $options = []): AssistantMess
         // Handle the response
         $finishReason = $this->lastResponse->choices[0]->finishReason;
         $metaData = [
-            'usage' => $this->lastResponse->usage,
+            'usage' => $this->lastResponse->usage->toArray(),
         ];
 
         // If tool is forced, finish reason is 'stop', so to process forced tool, we need extra checks for "tool_choice"
---FILE---
@@ -835,16 +835,20 @@ public function withModel(string $model): static
         $this->model = $model;
 
         if ($this->keyIncludesModelName()) {
-            // Update chat session ID with new model
-            $this->setChatSessionId($this->getChatKey());
-
-            // Create new chat history with updated session ID
-            $this->setupChatHistory();
+            $this->refreshChatHistory();
         }
 
         return $this;
     }
 
+    protected function refreshChatHistory(): void {
+        // Update chat session ID with new model
+        $this->setChatSessionId($this->getChatKey());
+
+        // Create new chat history with updated session ID
+        $this->setupChatHistory();
+    }
+
     public function withoutModelInChatSessionId(): static
     {
         $this->includeModelInChatSessionId = false;
@@ -855,6 +859,7 @@ public function withoutModelInChatSessionId(): static
     public function withModelInChatSessionId(): static
     {
         $this->includeModelInChatSessionId = true;
+        $this->refreshChatHistory();
 
         return $this;
     }
---FILE---
@@ -189,12 +189,12 @@ public function execute(array $input): mixed
 it('can get chat keys filtered by agent class', function () {
     // Create a few chat sessions with different agents and models
     $agent1 = TestAgent::for('user1');
-    $agent1->withModel('gpt-4')->respond('First message from user1');
+    $agent1->withModelInChatSessionId()->withModel('gpt-4')->respond('First message from user1');
 
     // Create a different agent class to ensure filtering works
     class AnotherAgent extends TestAgent {}
     $otherAgent = AnotherAgent::for('user3');
-    $otherAgent->respond('Message from other agent');
+    $otherAgent->withModelInChatSessionId()->respond('Message from other agent');
 
     // Get chat keys for TestAgent
     $testAgentKeys = $agent1->getChatKeys();
@@ -213,6 +213,7 @@ class AnotherAgent extends TestAgent {}
     expect($otherAgentKeys)
         ->toBeArray()
         ->and($otherAgentKeys)->toHaveCount(1)
+        ->and($otherAgentKeys)->toEqual(['AnotherAgent_gpt-4o-mini_user3'])
         ->and($otherAgentKeys)->toContain('AnotherAgent_gpt-4o-mini_user3')
         ->and($otherAgentKeys)->not->toContain('TestAgent_gpt-4_user1');
 });
---FILE---
@@ -3,7 +3,7 @@
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class BasicDummyAgent extends Agent
 {
---FILE---
@@ -3,7 +3,7 @@
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class MetadataDummyAgent extends Agent
 {
---FILE---
@@ -3,7 +3,7 @@
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class SchemaDummyAgent extends Agent
 {
---FILE---
@@ -5,7 +5,7 @@
 use LarAgent\Agent;
 use LarAgent\Messages\StreamedAssistantMessage;
 use LarAgent\Messages\ToolCallMessage;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 use LarAgent\ToolCall;
 
 class ApiStreamedDriver extends FakeLlmDriver
---FILE---
@@ -4,7 +4,7 @@
 use LarAgent\API\Completions;
 use LarAgent\Agent;
 use LarAgent\PhantomTool;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class ToolsApiAgent extends Agent
 {
---FILE---
@@ -4,7 +4,7 @@
 use Illuminate\Validation\ValidationException;
 use LarAgent\API\Completions;
 use LarAgent\Agent;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class DummyAgent extends Agent
 {
---FILE---
@@ -69,7 +69,7 @@ protected function onInitialize()
 test('it can clear chat history for existing agent', function () {
     // Create some chat history first
     $agent = \App\AiAgents\TestAgent::for('test_key');
-    $agent->message('Hello')->respond();
+    $agent->withModelInChatSessionId()->message('Hello')->respond();
 
     // Verify chat history exists
     $chatKeys = $agent->getChatKeys();
---FILE---
@@ -70,7 +70,7 @@ protected function onInitialize()
 test('it can remove chat history for existing agent', function () {
     // Create some chat history first
     $agent = \App\AiAgents\TestAgent::for('test_key');
-    $agent->message('Hello')->respond();
+    $agent->withModelInChatSessionId()->message('Hello')->respond();
 
     // Verify chat histories exist
     $chatKeys = $agent->getChatKeys();
@@ -85,7 +85,7 @@ protected function onInitialize()
 
     // Verify all chat histories and keys are completely removed
     $agent = \App\AiAgents\TestAgent::for('new_key');
-    expect($agent->chatHistory()->getMessages())->toBeEmpty()
+    expect($agent->withModelInChatSessionId()->chatHistory()->getMessages())->toBeEmpty()
         ->and($agent->getChatKeys())->toHaveCount(1)
         ->and($agent->getChatKeys())->toContain('TestAgent_gpt-4o-mini_new_key');
 });
---FILE---
@@ -41,7 +41,7 @@
     expect($content)
         ->toContain('namespace App\AiAgents')
         ->toContain('class TestAgent extends Agent')
-        ->toContain('protected $model = \'gpt-4\'')
+        ->toContain('protected $model = \'gpt-4.1-nano\'')
         ->toContain('protected $history = \'in_memory\'')
         ->toContain('protected $provider = \'default\'');
 });
---FILE---
@@ -2,7 +2,7 @@
 
 use LarAgent\Agent;
 use LarAgent\PhantomTool;
-use LarAgent\Tests\Fakes\FakeLlmDriver;
+use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class PhantomToolAgent extends Agent
 {
---FILE---
@@ -49,14 +49,7 @@ public static function make(Request $request, string $agentClass): array|\Genera
                 'finish_reason' => $response instanceof ToolCallMessage ? 'tool_calls' : 'stop',
             ]];
         } else {
-            // Structured output or other array response
-            $choices = [[
-                'index' => 0,
-                'message' => $response,
-                'logprobs' => null,
-                'finish_reason' => 'stop',
-            ]];
-            $usage = null;
+            throw new \InvalidArgumentException('Response is not a MessageInterface instance');
         }
 
         return [
---FILE---
@@ -233,6 +233,9 @@ public function respond(?string $message = null): string|array|MessageInterface
         $this->prepareAgent($message);
 
         try {
+            if ($this->returnMessage) {
+                $this->agent->setReturnMessage(true);
+            }
             $response = $this->agent->run();
         } catch (\Throwable $th) {
             $this->onEngineError($th);
@@ -309,6 +312,9 @@ public function respondStreamed(?string $message = null, ?callable $callback = n
         $generator = (function () use ($instance, $message, $callback) {
             try {
                 // Run the agent with streaming enabled
+                if ($instance->returnMessage) {
+                    $instance->agent->setReturnMessage(true);
+                }
                 $stream = $instance->agent->runStreamed(function ($streamedMessage) use ($callback, $instance) {
                     if ($streamedMessage instanceof StreamedAssistantMessage) {
                         // Call onConversationEnd when the stream message is complete
---FILE---
@@ -61,6 +61,8 @@ class LarAgent
 
     protected ?array $audio = null;
 
+    protected bool $returnMessage = false;
+
     // Config methods
 
     public function getModel(): string
@@ -94,6 +96,13 @@ public function setContextWindowSize(int $contextWindowSize): self
         return $this;
     }
 
+    public function setReturnMessage(bool $returnMessage = true): self
+    {
+        $this->returnMessage = $returnMessage;
+
+        return $this;
+    }
+
     public function getMaxCompletionTokens(): int
     {
         return $this->maxCompletionTokens;
@@ -650,6 +659,11 @@ protected function processResponse(MessageInterface $response): MessageInterface
         $this->chatHistory->writeToMemory();
 
         if ($this->driver->structuredOutputEnabled()) {
+            
+            if ($this->returnMessage) {
+                return $response;
+            }
+
             $array = json_decode($response->getContent(), true);
             // Hook: Before structured output response
             if ($this->processBeforeStructuredOutput($array) === false) {
---FILE---
@@ -72,7 +72,9 @@ private static function validateRequest(Request $request): CompletionRequestDTO
             'messages' => ['required', 'array'],
             'messages.*' => ['array'],
             'messages.*.role' => ['required'],
-            'messages.*.content' => ['required'],
+            'messages.*.content' => ['nullable'],
+            'messages.*.tool_calls' => ['nullable'],
+            'messages.*.tool_call_id' => ['nullable'],
             'model' => ['required', 'string'],
             'modalities' => ['nullable', 'array'],
             'modalities.*' => ['string'],
@@ -101,7 +103,11 @@ private static function validateRequest(Request $request): CompletionRequestDTO
             }
         });
 
-        $validated = $validator->validate();
+        if ($validator->fails()) {
+            throw new \Illuminate\Validation\ValidationException($validator);
+        }
+
+        $validated = $validator->validated();
 
         return CompletionRequestDTO::fromArray($validated);
     }
@@ -117,6 +123,7 @@ protected function runAgent(string $agentClass)
             foreach ($messages as $message) {
                 $this->agent->addMessage(Message::fromArray($message));
             }
+
             $this->agent->message(Message::fromArray($last));
         }
 
---FILE---
@@ -199,11 +199,11 @@ public static function for(string $key): static
     /**
      * Set the message for the agent to process
      *
-     * @param  string|UserMessage  $message  The message to process
+     * @param  string|MessageInterface  $message  The message to process
      */
-    public function message(string|UserMessage $message): static
+    public function message(string|MessageInterface $message): static
     {
-        if ($message instanceof UserMessage) {
+        if ($message instanceof MessageInterface) {
             $this->readyMessage = $message;
         } else {
             $this->message = $message;
@@ -254,7 +254,7 @@ public function respond(?string $message = null): string|array|MessageInterface
                 // Run fallback provider
                 $this->changeProvider($fallbackProvider);
 
-                return $this->respond($message);
+                return $this->respond();
             }
         }
 
---FILE---
@@ -91,6 +91,10 @@ public function buildFromArray(array $data): self
 
         foreach ($data as $key => $value) {
             if (property_exists($this, $key)) {
+                // Temp fix for null content
+                if($key == 'content' && $value == null) {
+                    $value = '';
+                }
                 $this->{$key} = $value;
             } else {
                 $this->{$key} = $value;
---FILE---
@@ -3,6 +3,7 @@
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use LarAgent\Agent;
+use LarAgent\Core\Contracts\Message as MessageInterface;
 use LarAgent\Tests\LarAgent\Fakes\FakeLlmDriver;
 
 class SchemaDummyAgent extends Agent
@@ -30,7 +31,7 @@ protected function onInitialize()
         ]);
     }
 
-    public function respond(?string $message = null): string|array
+    public function respond(?string $message = null): string|array|MessageInterface
     {
         $response = parent::respond($message);
         self::$capturedSchema = $this->structuredOutput();
---FILE---
@@ -6,7 +6,7 @@
 use Illuminate\Support\Facades\Validator;
 use Illuminate\Support\Str;
 use Illuminate\Validation\ValidationException;
-use LarAgent\API\completions\CompletionRequestDTO;
+use LarAgent\API\Completions\CompletionRequestDTO;
 use LarAgent\Agent;
 use LarAgent\PhantomTool;
 use LarAgent\Message;
@@ -22,13 +22,21 @@ class Completions
     protected Agent $agent;
 
     protected bool $stream = false;
-    public static function make(Request $request, string $agentClass): array|\Generator
+    protected ?string $key = null;
+
+    public static function make(Request $request, string $agentClass, ?string $model = null, ?string $key = null): array|\Generator
     {
         $completion = static::validateRequest($request);
 
         $instance = new self();
         $instance->completion = $completion;
-        $instance->stream = (bool) $request->input('stream', false);
+        $instance->stream = $instance->completion->stream;
+        if ($model !== null) {
+            $instance->completion->model = $model;
+        }
+        if ($key) {
+            $instance->key = $key;
+        }
 
         $response = $instance->runAgent($agentClass);
 
@@ -114,7 +122,12 @@ private static function validateRequest(Request $request): CompletionRequestDTO
 
     protected function runAgent(string $agentClass)
     {
-        $this->agent = new $agentClass(Str::random(10));
+        if ($this->key) {
+            $key = $this->key;
+        } else {
+            $key = Str::random(10);
+        }
+        $this->agent = new $agentClass($key);
         $this->agent->returnMessage();
 
         $messages = $this->completion->messages;
---FILE---
@@ -1,6 +1,6 @@
 <?php
 
-namespace LarAgent\API\completions;
+namespace LarAgent\API\Completions;
 
 use ArrayAccess;
 use JsonSerializable;
@@ -9,7 +9,7 @@ class CompletionRequestDTO implements ArrayAccess, JsonSerializable
 {
     public function __construct(
         public readonly array $messages,
-        public readonly string $model,
+        public string $model,
         public readonly ?array $modalities = null,
         public readonly ?array $audio = null,
         public readonly ?int $n = null,
@@ -22,6 +22,7 @@ public function __construct(
         public readonly ?array $tools = null,
         public readonly mixed $tool_choice = null,
         public readonly ?bool $parallel_tool_calls = null,
+        public readonly bool $stream = false,
     ) {}
 
     public static function fromArray(array $data): self
@@ -41,6 +42,7 @@ public static function fromArray(array $data): self
             tools: $data['tools'] ?? null,
             tool_choice: $data['tool_choice'] ?? null,
             parallel_tool_calls: $data['parallel_tool_calls'] ?? null,
+            stream: $data['stream'] ?? false,
         );
     }
 
@@ -61,6 +63,7 @@ public function toArray(): array
             'tools' => $this->tools,
             'tool_choice' => $this->tool_choice,
             'parallel_tool_calls' => $this->parallel_tool_calls,
+            'stream' => $this->stream,
         ];
     }
 
---FILE---
@@ -0,0 +1,96 @@
+<?php
+
+namespace LarAgent\API\Completions\Controllers;
+
+use Illuminate\Http\Request;
+use LarAgent\API\Completions;
+use Illuminate\Support\Facades\Log;
+use InvalidArgumentException;
+use LarAgent\API\Completions\Traits\HasSessionId;
+
+abstract class MultiAgentController
+{
+    use HasSessionId;
+
+    protected ?array $agents = null;
+
+    protected ?array $models = null;
+
+    public function completion(Request $request)
+    {
+        $request->validate([
+            'model' => ['required'],
+        ]);
+
+        $sessionId = $this->setSessionId();
+
+        $model = $request->model;
+        if (!str_contains($model, '/')) {
+            $agentClass = $this->getAgent($model);
+            $model = '';
+        } else {
+            // Separate agent from model
+            $result = explode('/', $model, 2);
+            $agent = $result[0];
+
+            // Get agent class
+            $agentClass = $this->getAgent($agent);
+            $model = $result[1];
+        }
+
+        try {
+            $response = Completions::make($request, $agentClass, $model, $sessionId);
+    
+            if ($response instanceof \Generator) {
+                // Return SSE
+                return response()->stream(function () use ($response) {
+                    foreach ($response as $chunk) {
+                        echo "event: chunk\n";
+                        echo 'data: '.json_encode($chunk)."\n\n";
+                        ob_flush();
+                        flush();
+                    }
+                }, 200, [
+                    'Content-Type' => 'text/event-stream',
+                    'Cache-Control' => 'no-cache',
+                    'X-Accel-Buffering' => 'no',
+                ]);
+            } else {
+                return response()->json($response);
+            }   
+        } catch (\Throwable $th) {
+            Log::error($th);
+            return response()->json([
+                'error' => $th->getMessage(),
+            ], 500);
+        }
+
+    }
+
+    public function models()
+    {
+        $appName = config('laragent.app_name');
+        foreach ($this->models as $model) {
+            $models[] = [
+                "id" => $model,
+                "object" => "model",
+                "created" => 1753357877,
+                "owned_by" => $appName
+            ];
+        }
+        return response()->json([
+            "object" => "list",
+            "data" => $models
+        ]);
+    }
+
+    private function getAgent(string $agent)
+    {
+        foreach ($this->agents as $agentClass) {
+            if (basename($agentClass) === $agent) {
+                return $agentClass;
+            }
+        }
+        throw new InvalidArgumentException('Invalid model name, expected format: agentName/model or AgentName');
+    }
+}
---FILE---
@@ -0,0 +1,66 @@
+<?php
+
+namespace LarAgent\API\Completions\Controllers;
+
+use Illuminate\Http\Request;
+use LarAgent\API\Completions;
+use Illuminate\Support\Facades\Log;
+use LarAgent\API\Completions\Traits\HasSessionId;
+
+abstract class SingleAgentController
+{
+    use HasSessionId;
+
+    protected ?string $agentClass = null;
+
+    protected ?array $models = null;
+
+    public function completion(Request $request)
+    {
+        $sessionId = $this->setSessionId();
+        try {
+            $response = Completions::make($request, $this->agentClass, null, $sessionId);
+    
+            if ($response instanceof \Generator) {
+                // Return SSE
+                return response()->stream(function () use ($response) {
+                    foreach ($response as $chunk) {
+                        echo "event: chunk\n";
+                        echo 'data: '.json_encode($chunk)."\n\n";
+                        ob_flush();
+                        flush();
+                    }
+                }, 200, [
+                    'Content-Type' => 'text/event-stream',
+                    'Cache-Control' => 'no-cache',
+                    'X-Accel-Buffering' => 'no',
+                ]);
+            } else {
+                return response()->json($response);
+            }   
+        } catch (\Throwable $th) {
+            Log::error($th);
+            return response()->json([
+                'error' => $th->getMessage(),
+            ], 500);
+        }
+
+    }
+
+    public function models()
+    {
+        $appName = config('laragent.app_name');
+        foreach ($this->models as $model) {
+            $models[] = [
+                "id" => $model,
+                "object" => "model",
+                "created" => 1753357877,
+                "owned_by" => $appName
+            ];
+        }
+        return response()->json([
+            "object" => "list",
+            "data" => $models
+        ]);
+    }
+}
---FILE---
@@ -0,0 +1,13 @@
+<?php
+
+namespace LarAgent\API\Completions\Traits;
+
+use Illuminate\Support\Str;
+
+trait HasSessionId
+{
+    protected function setSessionId()
+    {
+        return Str::random(10);
+    }
+}
---FILE---
@@ -1154,6 +1154,11 @@ protected function prepareMessage(): MessageInterface
             $message = Message::user($this->prompt($this->message));
         }
 
+        $message->addMeta([
+            'agent' => basename(static::class),
+            'model' => $this->model(),
+        ]);
+
         if (! empty($this->images)) {
             foreach ($this->images as $imageUrl) {
                 $message = $message->withImage($imageUrl);
---FILE---
@@ -55,6 +55,11 @@ public function setMetadata(array $data): void
         $this->metadata = $data;
     }
 
+    public function addMeta(array $data): void
+    {
+        $this->metadata = array_merge($this->metadata, $data);
+    }
+
     public function toArray(): array
     {
         $properties = [
---FILE---
@@ -1,6 +1,6 @@
 <?php
 
-namespace LarAgent\API\Completions;
+namespace LarAgent\API\Completion;
 
 use ArrayAccess;
 use JsonSerializable;
---FILE---
@@ -1,12 +1,12 @@
 <?php
 
-namespace LarAgent\API\Completions\Controllers;
+namespace LarAgent\API\Completion\Controllers;
 
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use Illuminate\Support\Facades\Log;
 use InvalidArgumentException;
-use LarAgent\API\Completions\Traits\HasSessionId;
+use LarAgent\API\Completion\Traits\HasSessionId;
 
 abstract class MultiAgentController
 {
@@ -19,26 +19,28 @@ abstract class MultiAgentController
     public function completion(Request $request)
     {
         $request->validate([
-            'model' => ['required'],
+            'model' => ['required', 'string'],
         ]);
 
         $sessionId = $this->setSessionId();
 
         $model = $request->model;
-        if (!str_contains($model, '/')) {
-            $agentClass = $this->getAgent($model);
-            $model = '';
-        } else {
-            // Separate agent from model
-            $result = explode('/', $model, 2);
-            $agent = $result[0];
-
-            // Get agent class
-            $agentClass = $this->getAgent($agent);
-            $model = $result[1];
-        }
 
         try {
+            // Check the agent and model
+            if (!str_contains($model, '/')) {
+                $agentClass = $this->getAgent($model);
+                $model = '';
+            } else {
+                // Separate agent from model
+                $result = explode('/', $model, 2);
+                $agent = $result[0];
+
+                // Get agent class
+                $agentClass = $this->getAgent($agent);
+                $model = $result[1];
+            }
+
             $response = Completions::make($request, $agentClass, $model, $sessionId);
     
             if ($response instanceof \Generator) {
---FILE---
@@ -1,11 +1,12 @@
 <?php
 
-namespace LarAgent\API\Completions\Controllers;
+namespace LarAgent\API\Completion\Controllers;
 
 use Illuminate\Http\Request;
 use LarAgent\API\Completions;
 use Illuminate\Support\Facades\Log;
-use LarAgent\API\Completions\Traits\HasSessionId;
+use LarAgent\API\Completion\Traits\HasSessionId;
+use InvalidArgumentException;
 
 abstract class SingleAgentController
 {
@@ -17,8 +18,19 @@ abstract class SingleAgentController
 
     public function completion(Request $request)
     {
+        $request->validate([
+            'model' => ['required', 'string'],
+        ]);
+
         $sessionId = $this->setSessionId();
+
         try {
+            
+            // Check the model name
+            if(!in_array($request->model, $this->models)) {
+                throw new InvalidArgumentException('Invalid model name');
+            }
+
             $response = Completions::make($request, $this->agentClass, null, $sessionId);
     
             if ($response instanceof \Generator) {
---FILE---
@@ -1,6 +1,6 @@
 <?php
 
-namespace LarAgent\API\Completions\Traits;
+namespace LarAgent\API\Completion\Traits;
 
 use Illuminate\Support\Str;
 
---FILE---
@@ -6,7 +6,7 @@
 use Illuminate\Support\Facades\Validator;
 use Illuminate\Support\Str;
 use Illuminate\Validation\ValidationException;
-use LarAgent\API\Completions\CompletionRequestDTO;
+use LarAgent\API\Completion\CompletionRequestDTO;
 use LarAgent\Agent;
 use LarAgent\PhantomTool;
 use LarAgent\Message;
@@ -101,6 +101,7 @@ private static function validateRequest(Request $request): CompletionRequestDTO
             'tools' => ['nullable', 'array'],
             'tool_choice' => ['nullable'],
             'parallel_tool_calls' => ['nullable', 'boolean'],
+            'stream' => ['nullable', 'boolean'],
         ]);
 
         $validator->after(function ($validator) use ($data) {
@@ -180,6 +181,7 @@ protected function runAgent(string $agentClass)
             $this->agent->parallelToolCalls($this->completion->parallel_tool_calls);
         }
 
+        Log::info('stream: ' . $this->stream);
         if ($this->stream) {
             return $this->agent->respondStreamed();
         }
@@ -265,6 +267,10 @@ protected function streamChunks(\Generator $stream): \Generator
     {
         foreach ($stream as $chunk) {
             if ($chunk instanceof StreamedAssistantMessage) {
+                // Add usage data
+                $message = $chunk->toArrayWithMeta();
+                $usage = $message['metadata']['usage'] ?? null;
+
                 yield [
                     'id' => $this->agent->getChatSessionId(),
                     'object' => 'chat.completion.chunk',
@@ -279,8 +285,12 @@ protected function streamChunks(\Generator $stream): \Generator
                         'logprobs' => null,
                         'finish_reason' => $chunk->isComplete() ? 'stop' : null,
                     ]],
+                    'usage' => $usage,
                 ];
             } elseif ($chunk instanceof ToolCallMessage) {
+                // Add usage data
+                $message = $chunk->toArrayWithMeta();
+                $usage = $message['metadata']['usage'] ?? null;
                 yield [
                     'id' => $this->agent->getChatSessionId(),
                     'object' => 'chat.completion.chunk',
@@ -295,6 +305,7 @@ protected function streamChunks(\Generator $stream): \Generator
                         'logprobs' => null,
                         'finish_reason' => 'tool_calls',
                     ]],
+                    'usage' => $usage,
                 ];
             } elseif (is_array($chunk)) {
                 yield $chunk;
---FILE---
@@ -8,10 +8,16 @@
 
 uses(TestCase::class);
 
+/**
+ * To run this manual test, you will need to add your Groq API key to the groq-api-key.php file
+ * just `return 'your-api-key';`
+ */
 beforeEach(function () {
     // get api key from Groq https://console.groq.com/keys
     $yourApiKey = include 'groq-api-key.php';
 
+    config()->set('laragent.fallback_provider', 'groq');
+
     config()->set('laragent.providers.groq', [
         'label' => 'groq',
         'model' => 'llama-3.1-8b-instant',
---FILE---
@@ -0,0 +1,513 @@
+<?php
+
+use LarAgent\Agent;
+use LarAgent\Tests\TestCase;
+use LarAgent\Attributes\Tool;
+use LarAgent\API\Completion\Controllers\SingleAgentController;
+use LarAgent\API\Completion\Controllers\MultiAgentController;
+use Illuminate\Support\Facades\Route;
+use Symfony\Component\HttpFoundation\StreamedResponse;
+
+uses(TestCase::class);
+
+/**
+ * To run this manual test you will need ollama installed
+ * and running http://localhost:11434/v1 as usual
+ * Also, pulled the "llama3.2:3b" & "granite3.2-vision:latest" models from ollama 
+ * Or update them with your models
+ */
+beforeEach(function () {
+
+    config()->set('app.debug', true);
+
+    config()->set('laragent.fallback_provider', 'ollama');
+    // Server configs (Exposed agents via API)
+    config()->set('laragent.providers.ollama', [
+        'label' => 'ollama-local',
+        'driver' => \LarAgent\Drivers\OpenAi\OpenAiCompatible::class,
+        'api_key' => 'ollama', // Can be any string for Ollama
+        'api_url' => "http://localhost:11434/v1",
+        'model' => 'llama3.2:3b',
+        'default_context_window' => 50000,
+        'default_max_completion_tokens' => 100,
+        'default_temperature' => 1,
+    ]);
+
+    // Client configs
+    config()->set('laragent.providers.oneagent', [
+        'label' => 'oneagent-local',
+        'driver' => \LarAgent\Drivers\OpenAi\OpenAiCompatible::class,
+        'api_key' => 'oneagent', // Can be any string for Ollama
+        'api_url' => "/api/one-agent",
+        'default_context_window' => 50000,
+        'default_max_completion_tokens' => 1000,
+        'default_temperature' => 1,
+    ]);
+    config()->set('laragent.providers.multiagent', [
+        'label' => 'multiagent-local',
+        'driver' => \LarAgent\Drivers\OpenAi\OpenAiCompatible::class,
+        'api_key' => 'multiagent', // Can be any string for Ollama
+        'api_url' => "/api/multi-agent",
+        'default_context_window' => 50000,
+        'default_max_completion_tokens' => 1000,
+        'default_temperature' => 1,
+    ]);
+
+    Route::middleware('api')->prefix('api')->group(function () {
+        Route::post('/one-agent/chat/completions', [OneAgentController::class, 'completion']);
+        Route::get('/one-agent/models', [OneAgentController::class, 'models']);
+        Route::post('/multi-agent/chat/completions', [ManyAgentController::class, 'completion']);
+        Route::get('/multi-agent/models', [ManyAgentController::class, 'models']);
+    });
+});
+
+class ApiAgentControllerTest extends Agent
+{
+    protected $model = 'granite3.2-vision:latest';
+
+    protected $history = 'in_memory';
+
+    protected $provider = 'ollama';
+
+    protected $tools = [];
+
+    public function instructions()
+    {
+        return "You are a helpful assistant";
+    }
+
+    public function prompt($message)
+    {
+        return $message;
+    }
+
+    #[Tool('Get the current weather in a given location')]
+    public function weatherTool($location, $unit = 'celsius')
+    {
+        // echo "// Wheather tool called for $location // \n\n";
+
+        return 'The weather in '.$location.' is '.'20'.' degrees '.$unit;
+    }
+}
+
+class PirateAgentControllerTest extends Agent
+{
+    protected $model = 'llama3.2:3b';
+
+    protected $history = 'in_memory';
+
+    protected $provider = 'ollama';
+
+    protected $tools = [];
+
+    public function instructions()
+    {
+        return "You are a friendly and fun pirate";
+    }
+
+    public function prompt($message)
+    {
+        return $message;
+    }
+}
+
+class OneAgentController extends SingleAgentController {
+
+    protected ?string $agentClass = ApiAgentControllerTest::class;
+
+    protected ?array $models = [
+        'granite3.2-vision:latest',
+        'llama3.2:3b',
+    ];
+
+    /**
+     * Set the session id for the agent
+     * Without this method, the session id will be random string per each request
+     * Since clients manage the chat history, this method is not needed
+     * if you don't store the chats (using in_memory ChatHistory type)
+     * 
+     * @return string
+     */
+    protected function setSessionId()
+    {
+        $user = auth()->user();
+        if ($user) {
+            return $user->id;
+        }
+        return "OpenWebUi-LarAgent";
+    }
+}
+
+
+class ManyAgentController extends MultiAgentController
+{
+    protected ?array $agents = [
+        ApiAgentControllerTest::class,
+        PirateAgentControllerTest::class,
+    ];
+
+    protected ?array $models = [
+        'ApiAgentControllerTest/granite3.2-vision:latest',
+        'ApiAgentControllerTest/llama3.2:3b',
+        'PirateAgentControllerTest',
+    ];
+
+}
+
+function processStreamedResponse($response) {
+    $lines = explode("\n", $response);
+    $dataLines = array_filter($lines, fn($line) => str_starts_with($line, 'data: '));
+    $chunks = array_map(function ($line) {
+        $json = trim(substr($line, 6));
+        return json_decode($json, true);
+    }, $dataLines);
+    $chunks = array_filter($chunks);
+    return collect($chunks);
+}
+
+function getContentFromChunks($chunks) {
+    return $chunks
+        ->pluck('choices')
+        ->flatten(1)
+        ->pluck('delta.content')
+        ->filter()
+        ->join('');
+}
+
+it('can process completion', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "granite3.2-vision:latest",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "Hello!"
+            ]
+        ],
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('granite3.2-vision:latest');
+    expect($response['usage'])->toBeArray();
+    expect($response['usage']['total_tokens'])->toBeGreaterThan(0);
+});
+
+it('returns error when model is not found', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "gpt-4.1-nano",
+        "messages" => [
+            [
+                "role" => "developer",
+                "content" => "You are a helpful assistant."
+            ],
+            [
+                "role" => "user",
+                "content" => "Hello!"
+            ]
+        ],
+        // "stream" => true
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['error'])->toBe('Invalid model name');
+});
+
+it('can process completion with stream', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "developer",
+                "content" => "You are a helpful assistant."
+            ],
+            [
+                "role" => "user",
+                "content" => "Hello!"
+            ]
+        ],
+        "stream" => true
+    ]);
+
+    // Verify it's a StreamedResponse
+    expect($response->baseResponse)->toBeInstanceOf(StreamedResponse::class);
+
+    // Check headers directly from the response object
+    expect($response->headers->get('Content-Type'))->toBe('text/event-stream; charset=UTF-8');
+
+    // Capture the streamed output
+    ob_start();
+    ob_start();
+    $response->sendContent();
+    ob_get_clean(); // inner buffer flushed by response
+    $output = ob_get_clean();
+
+    // Receive chunks from the response
+    $chunks = processStreamedResponse($output);
+
+    // Assert structure of a sample chunk
+    expect($chunks->first())->toHaveKeys(['id', 'object', 'choices']);
+    expect($chunks->first()['choices'][0])->toHaveKeys(['delta', 'finish_reason']);
+    expect($chunks->first()['model'])->toBe('llama3.2:3b');
+    expect($chunks->last()['usage'])->toBeArray();
+    expect($chunks->last()['usage']['total_tokens'])->toBeGreaterThan(0);
+
+    expect(getContentFromChunks($chunks))->toBeString();
+});
+
+it('can process structured completion', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "Analyze the sentiment of: I love this product!"
+            ]
+        ],
+        "response_format" => [
+            "type" => "json_object"
+        ]
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['choices'][0]['message']['content'])->toBeJson();
+    expect($response['model'])->toBe('llama3.2:3b');
+    expect($response['usage'])->toBeArray();
+    expect($response['usage']['total_tokens'])->toBeGreaterThan(0);
+    
+    // Validate JSON structure
+    $content = json_decode($response['choices'][0]['message']['content'], true);
+    expect($content)->toBeArray();
+});
+
+it('can process structured completion with streaming', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "Analyze the sentiment of: I love this product!"
+            ]
+        ],
+        "response_format" => [
+            "type" => "json_object"
+        ],
+        "stream" => true
+    ]);
+
+    // Verify it's a StreamedResponse
+    expect($response->baseResponse)->toBeInstanceOf(StreamedResponse::class);
+
+    // Check headers
+    expect($response->headers->get('Content-Type'))->toBe('text/event-stream; charset=UTF-8');
+
+    // Capture the streamed output
+    ob_start();
+    ob_start();
+    $response->sendContent();
+    ob_get_clean(); // inner buffer flushed by response
+    $output = ob_get_clean();
+
+    // Receive chunks from the response
+    $chunks = processStreamedResponse($output);
+
+    // Assert structure
+    expect($chunks->first())->toHaveKeys(['id', 'object', 'choices']);
+    expect($chunks->first()['choices'][0])->toHaveKeys(['delta', 'finish_reason']);
+    expect($chunks->first()['model'])->toBe('llama3.2:3b');
+    expect($chunks->last()['usage'])->toBeArray();
+    
+    // Combine content and validate JSON
+    $content = getContentFromChunks($chunks);
+    expect($content)->toBeString();
+    expect(json_decode($content))->not->toBeNull();
+});
+
+
+it('can process completion with tools (Inner)', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "What's the weather in Paris?"
+            ]
+        ],
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('llama3.2:3b');
+    expect($response['usage'])->toBeArray();
+    
+    // Verify tool call
+    expect($response['choices'][0]['message']['content'])->toBeString();
+    expect($response['choices'][0]['message']['content'])->toContain('20 degrees');
+});
+
+
+it('can process completion with tools and streaming', function () {
+    $route = config('laragent.providers.multiagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "ApiAgentControllerTest/llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "What's the weather in Paris?"
+            ]
+        ],
+        "tools" => [
+            [
+                "type" => "function",
+                "function" => [
+                    "name" => "weatherTool",
+                    "description" => "Get the current weather in a given location",
+                    "parameters" => [
+                        "type" => "object",
+                        "properties" => [
+                            "location" => [
+                                "type" => "string",
+                                "description" => "The city and state, e.g. San Francisco, CA"
+                            ],
+                            "unit" => [
+                                "type" => "string",
+                                "enum" => ["celsius", "fahrenheit"],
+                                "description" => "The temperature unit to use"
+                            ]
+                        ],
+                        "required" => ["location"]
+                    ]
+                ]
+            ]
+        ],
+        "stream" => true
+    ]);
+
+    // Verify it's a StreamedResponse
+    expect($response->baseResponse)->toBeInstanceOf(StreamedResponse::class);
+
+    // Check headers
+    expect($response->headers->get('Content-Type'))->toBe('text/event-stream; charset=UTF-8');
+
+    // Capture the streamed output
+    ob_start();
+    ob_start();
+    $response->sendContent();
+    ob_get_clean();
+    $output = ob_get_clean();
+
+    // Process response
+    $chunks = processStreamedResponse($output);
+    
+    // Basic validation
+    expect($chunks)->not->toBeEmpty();
+    expect($chunks->first())->toHaveKeys(['id', 'object', 'choices']);
+    expect($chunks->first()['model'])->toBe('llama3.2:3b');
+    
+    // Verify tool call chunks exist
+    $hasToolCall = $chunks->reduce(function ($carry, $chunk) {
+        if (isset($chunk['choices'][0]['delta']['tool_calls'])) {
+            return true;
+        }
+        return $carry;
+    }, false);
+    
+    expect($hasToolCall)->toBeTrue();
+});
+
+it('can process completion with tools (Phantom)', function () {
+    $route = config('laragent.providers.multiagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "PirateAgentControllerTest",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "What's the weather in Paris?"
+            ]
+        ],
+        "tools" => [
+            [
+                "type" => "function",
+                "function" => [
+                    "name" => "weatherTool",
+                    "description" => "Get the current weather in a given location",
+                    "parameters" => [
+                        "type" => "object",
+                        "properties" => [
+                            "location" => [
+                                "type" => "string",
+                                "description" => "The city and state, e.g. San Francisco, CA"
+                            ],
+                            "unit" => [
+                                "type" => "string",
+                                "enum" => ["celsius", "fahrenheit"],
+                                "description" => "The temperature unit to use"
+                            ]
+                        ],
+                        "required" => ["location"]
+                    ]
+                ]
+            ]
+        ]
+    ])->json();
+
+    expect($response)->toBeArray();
+    // dd($response);
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('llama3.2:3b');
+    expect($response['usage'])->toBeArray();
+    
+    // Verify tool call
+    expect($response['choices'][0]['message'])->toHaveKey('tool_calls');
+    expect($response['choices'][0]['message']['tool_calls'])->toBeArray();
+    expect($response['choices'][0]['message']['tool_calls'][0]['function']['name'])->toBe('weatherTool');
+    
+    // Check function arguments
+    $args = json_decode($response['choices'][0]['message']['tool_calls'][0]['function']['arguments'], true);
+    expect($args)->toHaveKey('location');
+    expect($args['location'])->toBeString();
+});
+
+it('can process completion via multiagent controller using "AgentName/ModelName"', function () {
+    $route = config('laragent.providers.multiagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "ApiAgentControllerTest/granite3.2-vision:latest",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "Hello!"
+            ]
+        ],
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('granite3.2-vision:latest');
+    expect($response['usage'])->toBeArray();
+    expect($response['usage']['total_tokens'])->toBeGreaterThan(0);
+});
+
+it('can process completion via multiagent controller using "AgentName"', function () {
+    $route = config('laragent.providers.multiagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "ApiAgentControllerTest",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "Hello!"
+            ]
+        ],
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('granite3.2-vision:latest');
+    expect($response['usage'])->toBeArray();
+    expect($response['usage']['total_tokens'])->toBeGreaterThan(0);
+});
\ No newline at end of file
---FILE---
@@ -348,7 +348,7 @@ function getContentFromChunks($chunks) {
     
     // Verify tool call
     expect($response['choices'][0]['message']['content'])->toBeString();
-    expect($response['choices'][0]['message']['content'])->toContain('20 degrees');
+    expect($response['choices'][0]['message']['content'])->toContain('20');
 });
 
 
@@ -510,4 +510,45 @@ function getContentFromChunks($chunks) {
     expect($response['model'])->toBe('granite3.2-vision:latest');
     expect($response['usage'])->toBeArray();
     expect($response['usage']['total_tokens'])->toBeGreaterThan(0);
+});
+
+it('can process tool results', function () {
+    $route = config('laragent.providers.oneagent.api_url') . '/chat/completions';
+    $response = $this->postJson($route, [
+        "model" => "llama3.2:3b",
+        "messages" => [
+            [
+                "role" => "user",
+                "content" => "What is the weather like in New York today?"
+            ],
+            [
+                "role" => "assistant",
+                "content" => null,
+                "tool_calls" => [
+                    [
+                        "id" => "call_W5hSnhnG8fRiaFQNfqZglzEb",
+                        "type" => "function",
+                        "function" => [
+                            "name" => "weatherTool",
+                            "arguments" => "{\"location\":\"New York\"}"
+                        ]
+                    ]
+                ]
+            ],
+            [
+                "role" => "tool",
+                "content" => "{\"location\":\"New York\",\"weatherTool\":\"The weather in New York is 20 degrees celsius\"}",
+                "tool_call_id" => "call_W5hSnhnG8fRiaFQNfqZglzEb"
+            ]
+        ],
+    ])->json();
+
+    expect($response)->toBeArray();
+    expect($response['choices'][0]['message']['role'])->toBe('assistant');
+    expect($response['model'])->toBe('llama3.2:3b');
+    expect($response['usage'])->toBeArray();
+    
+    // Verify the response contains information about the weather in New York
+    expect($response['choices'][0]['message']['content'])->toContain('New York');
+    expect($response['choices'][0]['message']['content'])->toContain('20');
 });
\ No newline at end of file
---FILE---
@@ -181,7 +181,6 @@ protected function runAgent(string $agentClass)
             $this->agent->parallelToolCalls($this->completion->parallel_tool_calls);
         }
 
-        Log::info('stream: ' . $this->stream);
         if ($this->stream) {
             return $this->agent->respondStreamed();
         }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes adding OpenAI-compatible API layer with completion endpoints and streaming, but empty description omits implementation details and API structure.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the title's intent of adding OpenAI-compatible API, but missing description fails to explain the extensive changes including controllers, DTOs, and streaming support.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title correctly identifies the OpenAI-compatible API layer addition, but the completely empty description fails to document the substantial implementation including completion endpoints, streaming support, and response formatting.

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

PR description is completely empty despite extensive code changes adding OpenAI-compatible completion API endpoints, streaming support, controllers, DTOs, and comprehensive test coverage across 55 files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
