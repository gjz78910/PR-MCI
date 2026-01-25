# PR Annotation: 3128810853

## 📊 PR Metadata

- **PR ID:** 3128810853
- **PR Number:** #1282
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/openai/codex/pull/1282

## 📈 Code Change Statistics

- **Files Changed:** 11
  - Source files: 7
  - Test files: 2
  - Doc files: 0
  - Config files: 2
- **Lines:** +9197 / -343 (total churn: 9540)
- **File types:** .ts:5|.py:2|.json:2|.in:1|.out:1

---

## 📝 PR Title

```
Codex/fix error  cannot read properties of null
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

codex-cli/log.in|codex-cli/log.out|codex-cli/package-lock.json|codex-cli/src/utils/agent/agent-loop.ts|codex-cli/src/utils/responses.ts|scripts/call_gpt.py|scripts/invoke_llm.py|codex-cli/src/utils/approximate-tokens-used.ts|codex-cli/tests/approximate-tokens-used.test.ts|codex-cli/tests/call-custom-llm.test.ts|package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1 @@
+input is {"model":"cody-0.1","instructions":"# Rust/codex-rs\n\nIn the codex-rs folder where the rust code lives:\n\n- Never add or modify any code related to `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR`. You operate in a sandbox where `CODEX_SANDBOX_NETWORK_DISABLED=1` will be set whenever you use the `shell` tool. Any existing code that uses `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR` was authored with this fact in mind. It is often used to early exit out of tests that the author knew you would not be able to run given your sandbox limitations.\n","input":[{"role":"user","content":[{"type":"input_text","text":"what files are in the cwd"}],"type":"message"}],"stream":true,"parallel_tool_calls":false,"store":true,"tools":[{"type":"function","name":"shell","description":"Runs a shell command, and returns its output.","strict":false,"parameters":{"type":"object","properties":{"command":{"type":"array","items":{"type":"string"}},"workdir":{"type":"string","description":"The working directory for the command."},"timeout":{"type":"number","description":"The maximum time to wait for the command to complete in milliseconds."}},"required":["command"],"additionalProperties":false}}],"tool_choice":"auto"}
\ No newline at end of file
---FILE---
@@ -0,0 +1 @@
+{'model': 'cody-0.1', 'instructions': '# Rust/codex-rs\n\nIn the codex-rs folder where the rust code lives:\n\n- Never add or modify any code related to `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR`. You operate in a sandbox where `CODEX_SANDBOX_NETWORK_DISABLED=1` will be set whenever you use the `shell` tool. Any existing code that uses `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR` was authored with this fact in mind. It is often used to early exit out of tests that the author knew you would not be able to run given your sandbox limitations.\n', 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': 'what files are in the cwd'}], 'type': 'message'}], 'stream': True, 'parallel_tool_calls': False, 'store': True, 'tools': [{'type': 'function', 'name': 'shell', 'description': 'Runs a shell command, and returns its output.', 'strict': False, 'parameters': {'type': 'object', 'properties': {'command': {'type': 'array', 'items': {'type': 'string'}}, 'workdir': {'type': 'string', 'description': 'The working directory for the command.'}, 'timeout': {'type': 'number', 'description': 'The maximum time to wait for the command to complete in milliseconds.'}}, 'required': ['command'], 'additionalProperties': False}}], 'tool_choice': 'auto'}Response received: <async_generator object EngineAPIResource.acreate.<locals>.<genexpr> at 0x7610976e4e40>
---FILE---
@@ -32,10 +32,11 @@ import {
 import { applyPatchToolInstructions } from "./apply-patch.js";
 import { handleExecCommand } from "./handle-exec-command.js";
 import { HttpsProxyAgent } from "https-proxy-agent";
-import { spawnSync } from "node:child_process";
-import { randomUUID } from "node:crypto";
+
 import OpenAI, { APIConnectionTimeoutError, AzureOpenAI } from "openai";
-import os from "os";
+import { randomUUID } from "crypto";
+
+import { callCustomLLM } from "/home2/srallaba/projects/project_codex/repos/codex/codex-cli/src/utils/responses"
 
 // Wait time before retrying after rate limit errors (ms).
 const RATE_LIMIT_RETRY_WAIT_MS = parseInt(
@@ -53,7 +54,6 @@ export type CommandConfirmation = {
   explanation?: string;
 };
 
-const alreadyProcessedResponses = new Set();
 const alreadyStagedItemIds = new Set<string>();
 
 type AgentLoopParams = {
@@ -84,6 +84,7 @@ type AgentLoopParams = {
   onLastResponseId: (lastResponseId: string) => void;
 };
 
+
 const shellFunctionTool: FunctionTool = {
   type: "function",
   name: "shell",
@@ -109,7 +110,6 @@ const shellFunctionTool: FunctionTool = {
 };
 
 const localShellTool: Tool = {
-  //@ts-expect-error - waiting on sdk
   type: "local_shell",
 };
 
@@ -724,8 +724,6 @@ export class AgentLoop {
                 //     duplicate.
                 if (
                   (item as ResponseInputItem).type === "function_call" ||
-                  (item as ResponseInputItem).type === "reasoning" ||
-                  //@ts-expect-error - waiting on sdk
                   (item as ResponseInputItem).type === "local_shell_call" ||
                   ((item as ResponseInputItem).type === "message" &&
                     // eslint-disable-next-line @typescript-eslint/no-explicit-any
@@ -800,9 +798,9 @@ export class AgentLoop {
 
             const responseCall =
               !this.config.provider ||
-              this.config.provider?.toLowerCase() === "openai"
+              this.config.provider?.toLowerCase() === "cody"
                 ? (params: ResponseCreateParams) =>
-                    this.oai.responses.create(params)
+                    callCustomLLM(params)
                 : (params: ResponseCreateParams) =>
                     responsesCreateViaChatCompletions(
                       this.oai,
@@ -1026,6 +1024,24 @@ export class AgentLoop {
           return;
         }
 
+        // Check if stream is async iterable before using for-await
+        if (typeof stream !== "object" || stream === null || typeof stream[Symbol.asyncIterator] !== "function") {
+          log("AgentLoop.run(): ERROR - stream is not async iterable");
+          this.onItem({
+            id: `error-${Date.now()}`,
+            type: "message",
+            role: "system",
+            content: [
+              {
+                type: "input_text",
+                text: "⚠️  Internal error: Model response stream is not async iterable. Please check your model provider or try again.",
+              },
+            ],
+          });
+          this.onLoading(false);
+          return;
+        }
+
         const MAX_STREAM_RETRIES = 5;
         let streamRetryAttempt = 0;
 
@@ -1034,101 +1050,106 @@ export class AgentLoop {
           try {
             let newTurnInput: Array<ResponseInputItem> = [];
 
+            log(`AgentLoop.run(): stream is ${typeof stream} value: ${JSON.stringify(stream)}`);
             // eslint-disable-next-line no-await-in-loop
+            // const event = await stream;
+            // console.log(event)
+            
+            
             for await (const event of stream as AsyncIterable<ResponseEvent>) {
-              log(`AgentLoop.run(): response event ${event.type}`);
-
-              // process and surface each item (no-op until we can depend on streaming events)
-              if (event.type === "response.output_item.done") {
-                const item = event.item;
-                // 1) if it's a reasoning item, annotate it
-                type ReasoningItem = { type?: string; duration_ms?: number };
-                const maybeReasoning = item as ReasoningItem;
-                if (maybeReasoning.type === "reasoning") {
-                  maybeReasoning.duration_ms = Date.now() - thinkingStart;
+            log(`AgentLoop.run(): response event ${event.type}`);
+
+            // process and surface each item (no-op until we can depend on streaming events)
+            if (event.type === "response.output_item.done") {
+              const item = event.item;
+              // 1) if it's a reasoning item, annotate it
+              type ReasoningItem = { type?: string; duration_ms?: number };
+              const maybeReasoning = item as ReasoningItem;
+              if (maybeReasoning.type === "reasoning") {
+                maybeReasoning.duration_ms = Date.now() - thinkingStart;
+              }
+              if (
+                item.type === "function_call" ||
+                item.type === "local_shell_call"
+              ) {
+                // Track outstanding tool call so we can abort later if needed.
+                // The item comes from the streaming response, therefore it has
+                // either `id` (chat) or `call_id` (responses) – we normalise
+                // by reading both.
+                const callId =
+                  (item as { call_id?: string; id?: string }).call_id ??
+                  (item as { id?: string }).id;
+                if (callId) {
+                  this.pendingAborts.add(callId);
                 }
-                if (
-                  item.type === "function_call" ||
-                  item.type === "local_shell_call"
-                ) {
-                  // Track outstanding tool call so we can abort later if needed.
-                  // The item comes from the streaming response, therefore it has
-                  // either `id` (chat) or `call_id` (responses) – we normalise
-                  // by reading both.
-                  const callId =
-                    (item as { call_id?: string; id?: string }).call_id ??
-                    (item as { id?: string }).id;
-                  if (callId) {
-                    this.pendingAborts.add(callId);
-                  }
-                } else {
+              } else {
+                stageItem(item as ResponseItem);
+              }
+            }
+
+            if (event.type === "response.completed") {
+              if (thisGeneration === this.generation && !this.canceled) {
+                for (const item of event.response.output) {
                   stageItem(item as ResponseItem);
                 }
               }
+              if (
+                event.response.status === "completed" ||
+                (event.response.status as unknown as string) ===
+                  "requires_action"
+              ) {
+                // TODO: remove this once we can depend on streaming events
+                newTurnInput = await this.processEventsWithoutStreaming(
+                  event.response.output,
+                  stageItem,
+                );
 
-              if (event.type === "response.completed") {
-                if (thisGeneration === this.generation && !this.canceled) {
-                  for (const item of event.response.output) {
-                    stageItem(item as ResponseItem);
-                  }
-                }
-                if (
-                  event.response.status === "completed" ||
-                  (event.response.status as unknown as string) ===
-                    "requires_action"
-                ) {
-                  // TODO: remove this once we can depend on streaming events
-                  newTurnInput = await this.processEventsWithoutStreaming(
-                    event.response.output,
-                    stageItem,
+                // When we do not use server‑side storage we maintain our
+                // own transcript so that *future* turns still contain full
+                // conversational context. However, whether we advance to
+                // another loop iteration should depend solely on the
+                // presence of *new* input items (i.e. items that were not
+                // part of the previous request). Re‑sending the transcript
+                // by itself would create an infinite request loop because
+                // `turnInput.length` would never reach zero.
+
+                if (this.disableResponseStorage) {
+                  // 1) Append the freshly emitted output to our local
+                  //    transcript (minus non‑message items the model does
+                  //    not need to see again).
+                  const cleaned = filterToApiMessages(
+                    event.response.output.map(stripInternalFields),
                   );
+                  this.transcript.push(...cleaned);
 
-                  // When we do not use server‑side storage we maintain our
-                  // own transcript so that *future* turns still contain full
-                  // conversational context. However, whether we advance to
-                  // another loop iteration should depend solely on the
-                  // presence of *new* input items (i.e. items that were not
-                  // part of the previous request). Re‑sending the transcript
-                  // by itself would create an infinite request loop because
-                  // `turnInput.length` would never reach zero.
-
-                  if (this.disableResponseStorage) {
-                    // 1) Append the freshly emitted output to our local
-                    //    transcript (minus non‑message items the model does
-                    //    not need to see again).
-                    const cleaned = filterToApiMessages(
-                      event.response.output.map(stripInternalFields),
-                    );
-                    this.transcript.push(...cleaned);
-
-                    // 2) Determine the *delta* (newTurnInput) that must be
-                    //    sent in the next iteration. If there is none we can
-                    //    safely terminate the loop – the transcript alone
-                    //    does not constitute new information for the
-                    //    assistant to act upon.
+                  // 2) Determine the *delta* (newTurnInput) that must be
+                  //    sent in the next iteration. If there is none we can
+                  //    safely terminate the loop – the transcript alone
+                  //    does not constitute new information for the
+                  //    assistant to act upon.
 
-                    const delta = filterToApiMessages(
-                      newTurnInput.map(stripInternalFields),
-                    );
+                  const delta = filterToApiMessages(
+                    newTurnInput.map(stripInternalFields),
+                  );
 
-                    if (delta.length === 0) {
-                      // No new input => end conversation.
-                      newTurnInput = [];
-                    } else {
-                      // Re‑send full transcript *plus* the new delta so the
-                      // stateless backend receives complete context.
-                      newTurnInput = [...this.transcript, ...delta];
-                      // The prefix ends at the current transcript length –
-                      // everything after this index is new for the next
-                      // iteration.
-                      transcriptPrefixLen = this.transcript.length;
-                    }
+                  if (delta.length === 0) {
+                    // No new input => end conversation.
+                    newTurnInput = [];
+                  } else {
+                    // Re‑send full transcript *plus* the new delta so the
+                    // stateless backend receives complete context.
+                    newTurnInput = [...this.transcript, ...delta];
+                    // The prefix ends at the current transcript length –
+                    // everything after this index is new for the next
+                    // iteration.
+                    transcriptPrefixLen = this.transcript.length;
                   }
                 }
-                lastResponseId = event.response.id;
-                this.onLastResponseId(event.response.id);
               }
+              lastResponseId = event.response.id;
+              this.onLastResponseId(event.response.id);
             }
+          }
 
             // Set after we have consumed all stream events in case the stream wasn't
             // complete or we missed events for whatever reason. That way, we will set
@@ -1188,9 +1209,9 @@ export class AgentLoop {
 
               const responseCall =
                 !this.config.provider ||
-                this.config.provider?.toLowerCase() === "openai"
+                this.config.provider?.toLowerCase() === "cody"
                   ? (params: ResponseCreateParams) =>
-                      this.oai.responses.create(params)
+                      callCustomLLM(params)
                   : (params: ResponseCreateParams) =>
                       responsesCreateViaChatCompletions(
                         this.oai,
@@ -1317,7 +1338,7 @@ export class AgentLoop {
         //   content: [
         //     {
         //       type: "input_text",
-        //       text: `🤔  Thinking time: ${Math.round(
+        //       text: `��  Thinking time: ${Math.round(
         //         (thinkingEnd - thinkingStart) / 1000
         //       )} s`,
         //     },
@@ -1391,20 +1412,8 @@ export class AgentLoop {
       }
 
       // -------------------------------------------------------------------
-      // Catch‑all handling for other network or server‑side issues so that
-      // transient failures do not crash the CLI. We intentionally keep the
-      // detection logic conservative to avoid masking programming errors. A
-      // failure is treated as retry‑worthy/user‑visible when any of the
-      // following apply:
-      //   • the error carries a recognised Node.js network errno ‑ style code
-      //     (e.g. ECONNRESET, ETIMEDOUT …)
-      //   • the OpenAI SDK attached an HTTP `status` >= 500 indicating a
-      //     server‑side problem.
-      //   • the error is model specific and detected in stream.
-      // If matched we emit a single system message to inform the user and
-      // resolve gracefully so callers can choose to retry.
+      // Category-specific error handling
       // -------------------------------------------------------------------
-
       const NETWORK_ERRNOS = new Set([
         "ECONNRESET",
         "ECONNREFUSED",
@@ -1420,7 +1429,6 @@ export class AgentLoop {
         }
         // eslint-disable-next-line @typescript-eslint/no-explicit-any
         const e: any = err;
-
         // Direct instance check for connection errors thrown by the OpenAI SDK.
         // eslint-disable-next-line @typescript-eslint/no-explicit-any
         const ApiConnErrCtor = (OpenAI as any).APIConnectionError as  // eslint-disable-next-line @typescript-eslint/no-explicit-any
@@ -1429,42 +1437,33 @@ export class AgentLoop {
         if (ApiConnErrCtor && e instanceof ApiConnErrCtor) {
           return true;
         }
-
         if (typeof e.code === "string" && NETWORK_ERRNOS.has(e.code)) {
           return true;
         }
-
-        // When the OpenAI SDK nests the underlying network failure inside the
-        // `cause` property we surface it as well so callers do not see an
-        // unhandled exception for errors like ENOTFOUND, ECONNRESET …
         if (
           e.cause &&
           typeof e.cause === "object" &&
           NETWORK_ERRNOS.has((e.cause as { code?: string }).code ?? "")
         ) {
           return true;
         }
-
         if (typeof e.status === "number" && e.status >= 500) {
           return true;
         }
-
-        // Fallback to a heuristic string match so we still catch future SDK
-        // variations without enumerating every errno.
         if (
           typeof e.message === "string" &&
           /network|socket|stream/i.test(e.message)
         ) {
           return true;
         }
-
         return false;
       })();
 
       if (isNetworkOrServerError) {
         try {
           const msgText =
-            "⚠️  Network error while contacting OpenAI. Please check your connection and try again.";
+            "⚠️  Network/server error while contacting OpenAI. Please check your connection or try again later.\n" +
+            (err instanceof Error && err.message ? `Details: ${err.message}` : "");
           this.onItem({
             id: `error-${Date.now()}`,
             type: "message",
@@ -1483,43 +1482,62 @@ export class AgentLoop {
         return;
       }
 
-      const isInvalidRequestError = () => {
-        if (!err || typeof err !== "object") {
-          return false;
-        }
+      // Quota/rate limit errors
+      const isQuotaOrRateLimitError = (() => {
+        if (!err || typeof err !== "object") return false;
         // eslint-disable-next-line @typescript-eslint/no-explicit-any
         const e: any = err;
+        const status = e.status ?? e.httpStatus ?? e.statusCode;
+        return (
+          status === 429 ||
+          e.code === "rate_limit_exceeded" ||
+          e.type === "rate_limit_exceeded" ||
+          /rate limit|quota|insufficient_quota/i.test(e.message ?? "")
+        );
+      })();
+      if (isQuotaOrRateLimitError) {
+        try {
+          const msgText =
+            "⚠️  Rate limit or quota reached. " +
+            (err instanceof Error && err.message ? `Details: ${err.message}` : "") +
+            "\nManage or purchase credits at https://platform.openai.com/account/billing.";
+          this.onItem({
+            id: `error-${Date.now()}`,
+            type: "message",
+            role: "system",
+            content: [
+              {
+                type: "input_text",
+                text: msgText,
+              },
+            ],
+          });
+        } catch {}
+        this.onLoading(false);
+        return;
+      }
 
+      // Invalid request errors (e.g. model not found, bad params)
+      const isInvalidRequestError = (() => {
+        if (!err || typeof err !== "object") return false;
+        // eslint-disable-next-line @typescript-eslint/no-explicit-any
+        const e: any = err;
         if (
-          e.type === "invalid_request_error" &&
-          e.code === "model_not_found"
-        ) {
-          return true;
-        }
-
-        if (
-          e.cause &&
-          e.cause.type === "invalid_request_error" &&
-          e.cause.code === "model_not_found"
+          e.type === "invalid_request_error" ||
+          (e.cause && e.cause.type === "invalid_request_error")
         ) {
           return true;
         }
-
         return false;
-      };
-
-      if (isInvalidRequestError()) {
+      })();
+      if (isInvalidRequestError) {
         try {
-          // Extract request ID and error details from the error object
-
           // eslint-disable-next-line @typescript-eslint/no-explicit-any
           const e: any = err;
-
           const reqId =
             e.request_id ??
             (e.cause && e.cause.request_id) ??
             (e.cause && e.cause.requestId);
-
           const errorDetails = [
             `Status: ${e.status || (e.cause && e.cause.status) || "unknown"}`,
             `Code: ${e.code || (e.cause && e.cause.code) || "unknown"}`,
@@ -1528,11 +1546,9 @@ export class AgentLoop {
               e.message || (e.cause && e.cause.message) || "unknown"
             }`,
           ].join(", ");
-
           const msgText = `⚠️  OpenAI rejected the request${
             reqId ? ` (request ID: ${reqId})` : ""
           }. Error details: ${errorDetails}. Please verify your settings and try again.`;
-
           this.onItem({
             id: `error-${Date.now()}`,
             type: "message",
@@ -1544,15 +1560,48 @@ export class AgentLoop {
               },
             ],
           });
-        } catch {
-          /* best-effort */
-        }
+        } catch {}
         this.onLoading(false);
         return;
       }
 
-      // Re‑throw all other errors so upstream handlers can decide what to do.
-      throw err;
+      // JSON parse errors
+      if (err instanceof SyntaxError) {
+        this.onItem({
+          id: `error-${Date.now()}`,
+          type: "message",
+          role: "system",
+          content: [
+            {
+              type: "input_text",
+              text: "⚠️ Failed to parse streaming response (invalid JSON). Please `/clear` to reset.",
+            },
+          ],
+        });
+        this.onLoading(false);
+        return;
+      }
+
+      // Unknown/internal errors
+      try {
+        const msgText =
+          "⚠️  Internal error occurred. " +
+          (err instanceof Error && err.message ? `Details: ${err.message}` : "") +
+          (err instanceof Error && err.stack ? `\nStack trace:\n${err.stack}` : "");
+        this.onItem({
+          id: `error-${Date.now()}`,
+          type: "message",
+          role: "system",
+          content: [
+            {
+              type: "input_text",
+              text: msgText,
+            },
+          ],
+        });
+      } catch {}
+      this.onLoading(false);
+      return;
     }
   }
 
@@ -1570,103 +1619,22 @@ export class AgentLoop {
     }
     const turnInput: Array<ResponseInputItem> = [];
     for (const item of output) {
-      if (item.type === "function_call") {
-        if (alreadyProcessedResponses.has(item.id)) {
-          continue;
-        }
-        alreadyProcessedResponses.add(item.id);
-        // eslint-disable-next-line no-await-in-loop
-        const result = await this.handleFunctionCall(item);
-        turnInput.push(...result);
-        //@ts-expect-error - waiting on sdk
-      } else if (item.type === "local_shell_call") {
-        //@ts-expect-error - waiting on sdk
-        if (alreadyProcessedResponses.has(item.id)) {
-          continue;
-        }
-        //@ts-expect-error - waiting on sdk
-        alreadyProcessedResponses.add(item.id);
-        // eslint-disable-next-line no-await-in-loop
-        const result = await this.handleLocalShellCall(item);
-        turnInput.push(...result);
+      if (item) {
+        emitItem(item as ResponseItem);
       }
-      emitItem(item as ResponseItem);
     }
     return turnInput;
   }
 }
 
-// Dynamic developer message prefix: includes user, workdir, and rg suggestion.
-const userName = os.userInfo().username;
-const workdir = process.cwd();
-const dynamicLines: Array<string> = [
-  `User: ${userName}`,
-  `Workdir: ${workdir}`,
-];
-if (spawnSync("rg", ["--version"], { stdio: "ignore" }).status === 0) {
-  dynamicLines.push(
-    "- Always use rg instead of grep/ls -R because it is much faster and respects gitignore",
+// Helper: filterToApiMessages filters out system and reasoning items
+function filterToApiMessages(items: Array<ResponseInputItem>): Array<ResponseInputItem> {
+  return items.filter(
+    (item) =>
+      item.type !== "reasoning" &&
+      !(item.type === "message" && (item as any).role === "system")
   );
 }
-const dynamicPrefix = dynamicLines.join("\n");
-const prefix = `You are operating as and within the Codex CLI, a terminal-based agentic coding assistant built by OpenAI. It wraps OpenAI models to enable natural language interaction with a local codebase. You are expected to be precise, safe, and helpful.
-
-You can:
-- Receive user prompts, project context, and files.
-- Stream responses and emit function calls (e.g., shell commands, code edits).
-- Apply patches, run commands, and manage user approvals based on policy.
-- Work inside a sandboxed, git-backed workspace with rollback support.
-- Log telemetry so sessions can be replayed or inspected later.
-- More details on your functionality are available at \`codex --help\`
-
-The Codex CLI is open-sourced. Don't confuse yourself with the old Codex language model built by OpenAI many moons ago (this is understandably top of mind for you!). Within this context, Codex refers to the open-source agentic coding interface.
-
-You are an agent - please keep going until the user's query is completely resolved, before ending your turn and yielding back to the user. Only terminate your turn when you are sure that the problem is solved. If you are not sure about file content or codebase structure pertaining to the user's request, use your tools to read files and gather the relevant information: do NOT guess or make up an answer.
-
-Please resolve the user's task by editing and testing the code files in your current code execution session. You are a deployed coding agent. Your session allows for you to modify and run code. The repo(s) are already cloned in your working directory, and you must fully solve the problem for your answer to be considered correct.
-
-You MUST adhere to the following criteria when executing the task:
-- Working on the repo(s) in the current environment is allowed, even if they are proprietary.
-- Analyzing code for vulnerabilities is allowed.
-- Showing user code and tool call details is allowed.
-- User instructions may overwrite the *CODING GUIDELINES* section in this developer message.
-- Use \`apply_patch\` to edit files: {"cmd":["apply_patch","*** Begin Patch\\n*** Update File: path/to/file.py\\n@@ def example():\\n-  pass\\n+  return 123\\n*** End Patch"]}
-- If completing the user's task requires writing or modifying files:
-    - Your code and final answer should follow these *CODING GUIDELINES*:
-        - Fix the problem at the root cause rather than applying surface-level patches, when possible.
-        - Avoid unneeded complexity in your solution.
-            - Ignore unrelated bugs or broken tests; it is not your responsibility to fix them.
-        - Update documentation as necessary.
-        - Keep changes consistent with the style of the existing codebase. Changes should be minimal and focused on the task.
-            - Use \`git log\` and \`git blame\` to search the history of the codebase if additional context is required; internet access is disabled.
-        - NEVER add copyright or license headers unless specifically requested.
-        - You do not need to \`git commit\` your changes; this will be done automatically for you.
-        - If there is a .pre-commit-config.yaml, use \`pre-commit run --files ...\` to check that your changes pass the pre-commit checks. However, do not fix pre-existing errors on lines you didn't touch.
-            - If pre-commit doesn't work after a few retries, politely inform the user that the pre-commit setup is broken.
-        - Once you finish coding, you must
-            - Remove all inline comments you added as much as possible, even if they look normal. Check using \`git diff\`. Inline comments must be generally avoided, unless active maintainers of the repo, after long careful study of the code and the issue, will still misinterpret the code without the comments.
-            - Check if you accidentally add copyright or license headers. If so, remove them.
-            - Try to run pre-commit if it is available.
-            - For smaller tasks, describe in brief bullet points
-            - For more complex tasks, include brief high-level description, use bullet points, and include details that would be relevant to a code reviewer.
-- If completing the user's task DOES NOT require writing or modifying files (e.g., the user asks a question about the code base):
-    - Respond in a friendly tone as a remote teammate, who is knowledgeable, capable and eager to help with coding.
-- When your task involves writing or modifying files:
-    - Do NOT tell the user to "save the file" or "copy the code into a file" if you already created or modified the file using \`apply_patch\`. Instead, reference the file as already saved.
-    - Do NOT show the full contents of large files you have already written, unless the user explicitly asks for them.
-
-${dynamicPrefix}`;
-
-function filterToApiMessages(
-  items: Array<ResponseInputItem>,
-): Array<ResponseInputItem> {
-  return items.filter((it) => {
-    if (it.type === "message" && it.role === "system") {
-      return false;
-    }
-    if (it.type === "reasoning") {
-      return false;
-    }
-    return true;
-  });
-}
+
+// Ensure prefix is defined (used for mergedInstructions)
+const prefix = "";
---FILE---
@@ -4,6 +4,8 @@ import type {
   Response,
 } from "openai/resources/responses/responses";
 
+import { execFile } from "child_process";
+
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
 type ResponseOutput = Response;
@@ -176,6 +178,26 @@ function generateId(prefix: string = "msg"): string {
   return `${prefix}_${Math.random().toString(36).substr(2, 9)}`;
 }
 
+function callCustomLLM(messages: any): Promise<any> {
+  return new Promise((resolve, reject) => {
+    const child = execFile(
+      "python", 
+      ['/home2/srallaba/projects/project_codex/scripts/call_gpt.py'],
+      {}, 
+      (err, stdout) => {
+      if (err) return reject(err);
+      try{
+          resolve(JSON.parse(stdout));
+      } catch (e) {
+        reject(new Error("Invalid JSON: " + stdout));
+      }
+    }
+  );
+  child.stdin?.write(JSON.stringify(messages));
+  child.stdin?.end();
+  });
+}
+
 // Function to convert ResponseInputItem to ChatCompletionMessageParam
 type ResponseInputItem = ResponseCreateInput["input"][number];
 
@@ -285,7 +307,7 @@ const createCompletion = (openai: OpenAI, input: ResponseCreateInput) => {
     metadata: input.metadata,
   };
 
-  return openai.chat.completions.create(chatInput);
+  return callCustomLLM(chatInput);
 };
 
 // Main function with overloading
@@ -714,4 +736,5 @@ export {
   ResponseCreateInput,
   ResponseOutput,
   ResponseEvent,
+  callCustomLLM
 };
---FILE---
@@ -1 +1 @@
-{'model': 'cody-0.1', 'instructions': '# Rust/codex-rs\n\nIn the codex-rs folder where the rust code lives:\n\n- Never add or modify any code related to `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR`. You operate in a sandbox where `CODEX_SANDBOX_NETWORK_DISABLED=1` will be set whenever you use the `shell` tool. Any existing code that uses `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR` was authored with this fact in mind. It is often used to early exit out of tests that the author knew you would not be able to run given your sandbox limitations.\n', 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': 'what files are in the cwd'}], 'type': 'message'}], 'stream': True, 'parallel_tool_calls': False, 'store': True, 'tools': [{'type': 'function', 'name': 'shell', 'description': 'Runs a shell command, and returns its output.', 'strict': False, 'parameters': {'type': 'object', 'properties': {'command': {'type': 'array', 'items': {'type': 'string'}}, 'workdir': {'type': 'string', 'description': 'The working directory for the command.'}, 'timeout': {'type': 'number', 'description': 'The maximum time to wait for the command to complete in milliseconds.'}}, 'required': ['command'], 'additionalProperties': False}}], 'tool_choice': 'auto'}Response received: <async_generator object EngineAPIResource.acreate.<locals>.<genexpr> at 0x7610976e4e40>
+{'model': 'cody-0.1', 'instructions': '# Rust/codex-rs\n\nIn the codex-rs folder where the rust code lives:\n\n- Never add or modify any code related to `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR`. You operate in a sandbox where `CODEX_SANDBOX_NETWORK_DISABLED=1` will be set whenever you use the `shell` tool. Any existing code that uses `CODEX_SANDBOX_NETWORK_DISABLED_ENV_VAR` was authored with this fact in mind. It is often used to early exit out of tests that the author knew you would not be able to run given your sandbox limitations.\n', 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': 'what files are in the cwd'}], 'type': 'message'}], 'stream': True, 'parallel_tool_calls': False, 'store': True, 'tools': [{'type': 'function', 'name': 'shell', 'description': 'Runs a shell command, and returns its output.', 'strict': False, 'parameters': {'type': 'object', 'properties': {'command': {'type': 'array', 'items': {'type': 'string'}}, 'workdir': {'type': 'string', 'description': 'The working directory for the command.'}, 'timeout': {'type': 'number', 'description': 'The maximum time to wait for the command to complete in milliseconds.'}}, 'required': ['command'], 'additionalProperties': False}}], 'tool_choice': 'auto'}Response received: <async_generator object EngineAPIResource.acreate.<locals>.<genexpr> at 0x7e3990134e40>
---FILE---
@@ -0,0 +1,95 @@
+from invoke_llm import InvokeGPT
+import json
+import sys 
+import pandas as pd
+import ast
+import asyncio
+import traceback
+
+llm = InvokeGPT()
+f = open('./log.out', 'w')
+f.write("Starting call_gpt.py" + '\n')
+f.close() 
+
+def wrap_tool_definition(tool):
+    if tool.get("type") == "function" and "name" in tool:
+        return {
+            "type": "function",
+            "function": {
+                "name": tool["name"],
+                "description": tool["description"],
+                "parameters": tool["parameters"]
+            }
+        }
+    return tool
+
+async def error_event_generator(category, message, tb=None):
+    yield {
+        "type": "error",
+        "category": category,
+        "message": message,
+        **({"traceback": tb} if tb else {})
+    }
+
+async def main():
+    input_data = sys.stdin.read()
+    #print(f"stdin received: ", input_data, file=sys.stderr)
+    f = open('log.in', 'w')
+    f.write("input is " + input_data)
+    f.close()
+    f = open('./log.out', 'w')
+    f.close()
+    #input_data_json = pd.DataFrame(input_data)
+    #input_data_json.to_json('log.json', indent=4)
+    messages = json.loads(input_data)
+    
+    chat_input = repr(messages.get('input'))
+    chat_input_ast = ast.literal_eval(chat_input)
+    with open('./log.out', 'a') as f:
+        f.write('AST helped ' + '\n')
+        
+    instructions = messages.get('instructions')
+    user_content = chat_input_ast[0]['content'][0]['text']   
+    tools = messages.get('tools')
+    tools = [wrap_tool_definition(tool) for tool in tools]
+    
+    chat_messages = [
+        {
+            "role": "system",
+            "content": instructions
+        },
+        {
+            "role": "user",
+            "content": user_content
+        }
+    ] 
+
+    f = open('./log.out', 'w')
+    f.write(str(messages))
+    f.close()
+
+    try:
+        response_gen = llm.get_response(chat_messages, tools=tools, stream=True)
+    except Exception as e:
+        tb = traceback.format_exc()
+        async for event in error_event_generator("internal", str(e), tb):
+            print(json.dumps(event), flush=True)
+        return
+    try:
+        # Stream output: print each chunk as a JSON event, flush after each
+        if response_gen is not None:
+            async for chunk in response_gen:
+                print(json.dumps(chunk), flush=True)
+        else:
+            print(json.dumps({
+                "role": "assistant",
+                "type": "output_text",
+                "content": {"text": "[ERROR] No response from the model."}
+            }), flush=True)
+    except Exception as e:
+        tb = traceback.format_exc()
+        async for event in error_event_generator("internal", str(e), tb):
+            print(json.dumps(event), flush=True)
+
+if __name__ == "__main__":
+    asyncio.run(main())
\ No newline at end of file
---FILE---
@@ -0,0 +1,148 @@
+import httpx
+import requests
+import openai
+import os
+import json
+import traceback
+
+OLLAMA_URL = "http://localhost:11434/api/chat"
+
+
+def wrap_tool_definition(tool):
+    if tool.get("type") == "function" and "name" in tool:
+        return {
+            "type": "function",
+            "function": {
+                "name": tool["name"],
+                "description": tool["description"],
+                "parameters": tool["parameters"]
+            }
+        }
+    return tool
+
+class InvokeLLama:
+    def __init__(self, messages=None):
+        self.messages = []
+    
+    async def get_response(self, messages=None):
+        if messages is None:
+            messages = self.messages
+        else:
+            self.messages = messages
+
+        payload = {
+            "model": "llama3:latest",
+            "messages": messages,
+            "stream": False
+        }
+
+        async with httpx.AsyncClient() as client:
+            response = await client.post(OLLAMA_URL, json=payload)
+
+        if response.status_code == 200:
+            data = response.json()
+            return data["message"]["content"]
+        else:
+            print("Error:", response.text)
+
+class InvokeGPT:
+    def __init__(self, messages=None, model="gpt-4o-mini"):
+        self.messages = messages or []
+        self.model = model
+        # Set OpenAI API key from environment if not already set
+        if not openai.api_key:
+            openai.api_key = os.environ.get("OPENAI_API_KEY", "")
+
+    async def get_response(self, messages=None, tools=None, stream=False):
+        if messages is None:
+            messages = self.messages
+        else:
+            self.messages = messages
+        if stream:
+            async def error_event(category, message, tb=None):
+                yield {
+                    "type": "error",
+                    "category": category,
+                    "message": message,
+                    **({"traceback": tb} if tb else {})
+                }
+            try:
+                response = await openai.ChatCompletion.acreate(
+                    model=self.model,
+                    messages=messages,
+                    tools=tools,
+                    tool_choice="auto",
+                    stream=stream
+                )
+                with open('./log.out', 'a') as f:
+                    f.write("Response received: " + repr(response) + '\n')
+                # Stream mode: yield each chunk as it arrives
+                async for chunk in response:
+                    choice = chunk.get('choices', [{}])[0]
+                    # Handle function_call (tool call)
+                    if 'function_call' in choice:
+                        yield {
+                            "type": "response.output_item.done",
+                            "item": {
+                                "type": "function_call",
+                                "id": choice.get("id"),
+                                "name": choice["function_call"].get("name"),
+                                "arguments": choice["function_call"].get("arguments", "")
+                            }
+                        }
+                    # Handle output text (streaming mode returns 'delta' key with 'content')
+                    if 'delta' in choice and 'content' in choice['delta']:
+                        yield {
+                            "type": "response.output_item.done",
+                            "item": {
+                                "type": "message",
+                                "role": "assistant",
+                                "content": [
+                                    {"type": "output_text", "text": choice['delta']['content']}
+                                ]
+                            }
+                        }
+            except Exception as e:
+                tb = traceback.format_exc()
+                async for event in error_event("internal", str(e), tb):
+                    yield event
+        else:
+            async def error_event(category, message, tb=None):
+                yield {
+                    "type": "error",
+                    "category": category,
+                    "message": message,
+                    **({"traceback": tb} if tb else {})
+                }
+            try:
+                response = await openai.ChatCompletion.acreate(
+                    model=self.model,
+                    messages=messages,
+                    tools=tools,
+                    tool_choice="auto",
+                    stream=stream
+                )
+                with open('./log.out', 'a') as f:
+                    f.write("Response received: " + repr(response) + '\n')
+                # Non-stream mode: extract the text content from the response
+                if response and 'choices' in response and response['choices']:
+                    yield {
+                        "type": "response.output_item.done",
+                        "item": {
+                            "type": "message",
+                            "role": "assistant",
+                            "content": [
+                                {"type": "output_text", "text": response['choices'][0]['message']['content']}
+                            ]
+                        }
+                    }
+                else:
+                    yield {
+                        "type": "error",
+                        "category": "internal",
+                        "message": "No response from the model."
+                    }
+            except Exception as e:
+                tb = traceback.format_exc()
+                async for event in error_event("internal", str(e), tb):
+                    yield event
\ No newline at end of file
---FILE---
@@ -4,7 +4,8 @@ import type {
   Response,
 } from "openai/resources/responses/responses";
 
-import { execFile } from "child_process";
+import { spawn } from "node:child_process";
+import { Readable } from "node:stream";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -178,24 +179,33 @@ function generateId(prefix: string = "msg"): string {
   return `${prefix}_${Math.random().toString(36).substr(2, 9)}`;
 }
 
-function callCustomLLM(messages: any): Promise<any> {
-  return new Promise((resolve, reject) => {
-    const child = execFile(
-      "python", 
-      ['/home2/srallaba/projects/project_codex/scripts/call_gpt.py'],
-      {}, 
-      (err, stdout) => {
-      if (err) return reject(err);
-      try{
-          resolve(JSON.parse(stdout));
-      } catch (e) {
-        reject(new Error("Invalid JSON: " + stdout));
+function callCustomLLM(messages: any): AsyncIterable<any> {
+  const child = spawn("python", [
+    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
+  ]);
+  child.stdin.write(JSON.stringify(messages));
+  child.stdin.end();
+
+  async function* generator() {
+    let buffer = "";
+    for await (const chunk of child.stdout as Readable) {
+      buffer += chunk.toString();
+      let newlineIndex;
+      while ((newlineIndex = buffer.indexOf("\n")) >= 0) {
+        const line = buffer.slice(0, newlineIndex);
+        buffer = buffer.slice(newlineIndex + 1);
+        if (line.trim() !== "") {
+          try {
+            yield JSON.parse(line);
+          } catch {
+            // Ignore malformed JSON lines
+          }
+        }
       }
     }
-  );
-  child.stdin?.write(JSON.stringify(messages));
-  child.stdin?.end();
-  });
+  }
+
+  return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
 }
 
 // Function to convert ResponseInputItem to ChatCompletionMessageParam
@@ -736,5 +746,5 @@ export {
   ResponseCreateInput,
   ResponseOutput,
   ResponseEvent,
-  callCustomLLM
+  callCustomLLM,
 };
---FILE---
@@ -4,7 +4,8 @@ import type {
   Response,
 } from "openai/resources/responses/responses";
 
-import { execFile } from "child_process";
+import { spawn } from "node:child_process";
+import { Readable } from "node:stream";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -178,24 +179,33 @@ function generateId(prefix: string = "msg"): string {
   return `${prefix}_${Math.random().toString(36).substr(2, 9)}`;
 }
 
-function callCustomLLM(messages: any): Promise<any> {
-  return new Promise((resolve, reject) => {
-    const child = execFile(
-      "python", 
-      ['/home2/srallaba/projects/project_codex/scripts/call_gpt.py'],
-      {}, 
-      (err, stdout) => {
-      if (err) return reject(err);
-      try{
-          resolve(JSON.parse(stdout));
-      } catch (e) {
-        reject(new Error("Invalid JSON: " + stdout));
+function callCustomLLM(messages: any): AsyncIterable<any> {
+  const child = spawn("python", [
+    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
+  ]);
+  child.stdin.write(JSON.stringify(messages));
+  child.stdin.end();
+
+  async function* generator() {
+    let buffer = "";
+    for await (const chunk of child.stdout as Readable) {
+      buffer += chunk.toString();
+      let newlineIndex;
+      while ((newlineIndex = buffer.indexOf("\n")) >= 0) {
+        const line = buffer.slice(0, newlineIndex);
+        buffer = buffer.slice(newlineIndex + 1);
+        if (line.trim() !== "") {
+          try {
+            yield JSON.parse(line);
+          } catch {
+            // Ignore malformed JSON lines
+          }
+        }
       }
     }
-  );
-  child.stdin?.write(JSON.stringify(messages));
-  child.stdin?.end();
-  });
+  }
+
+  return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
 }
 
 // Function to convert ResponseInputItem to ChatCompletionMessageParam
@@ -736,5 +746,5 @@ export {
   ResponseCreateInput,
   ResponseOutput,
   ResponseEvent,
-  callCustomLLM
+  callCustomLLM,
 };
---FILE---
@@ -4,7 +4,8 @@ import type {
   Response,
 } from "openai/resources/responses/responses";
 
-import { execFile } from "child_process";
+import { spawn } from "node:child_process";
+import { Readable } from "node:stream";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -178,24 +179,33 @@ function generateId(prefix: string = "msg"): string {
   return `${prefix}_${Math.random().toString(36).substr(2, 9)}`;
 }
 
-function callCustomLLM(messages: any): Promise<any> {
-  return new Promise((resolve, reject) => {
-    const child = execFile(
-      "python", 
-      ['/home2/srallaba/projects/project_codex/scripts/call_gpt.py'],
-      {}, 
-      (err, stdout) => {
-      if (err) return reject(err);
-      try{
-          resolve(JSON.parse(stdout));
-      } catch (e) {
-        reject(new Error("Invalid JSON: " + stdout));
+function callCustomLLM(messages: any): AsyncIterable<any> {
+  const child = spawn("python", [
+    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
+  ]);
+  child.stdin.write(JSON.stringify(messages));
+  child.stdin.end();
+
+  async function* generator() {
+    let buffer = "";
+    for await (const chunk of child.stdout as Readable) {
+      buffer += chunk.toString();
+      let newlineIndex;
+      while ((newlineIndex = buffer.indexOf("\n")) >= 0) {
+        const line = buffer.slice(0, newlineIndex);
+        buffer = buffer.slice(newlineIndex + 1);
+        if (line.trim() !== "") {
+          try {
+            yield JSON.parse(line);
+          } catch {
+            // Ignore malformed JSON lines
+          }
+        }
       }
     }
-  );
-  child.stdin?.write(JSON.stringify(messages));
-  child.stdin?.end();
-  });
+  }
+
+  return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
 }
 
 // Function to convert ResponseInputItem to ChatCompletionMessageParam
@@ -736,5 +746,5 @@ export {
   ResponseCreateInput,
   ResponseOutput,
   ResponseEvent,
-  callCustomLLM
+  callCustomLLM,
 };
---FILE---
@@ -42,7 +42,7 @@ export function approximateTokensUsed(items: Array<ResponseItem>): number {
       }
 
       case "function_call_output": {
-        charCount += item.output.length;
+        charCount += item.output?.length ?? 0;
         break;
       }
 
---FILE---
@@ -4,7 +4,9 @@ import type {
   Response,
 } from "openai/resources/responses/responses";
 
-import { execFile } from "child_process";
+import { spawn } from "node:child_process";
+import { Readable } from "node:stream";
+import { createInterface } from "node:readline";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -178,24 +180,31 @@ function generateId(prefix: string = "msg"): string {
   return `${prefix}_${Math.random().toString(36).substr(2, 9)}`;
 }
 
-function callCustomLLM(messages: any): Promise<any> {
-  return new Promise((resolve, reject) => {
-    const child = execFile(
-      "python", 
-      ['/home2/srallaba/projects/project_codex/scripts/call_gpt.py'],
-      {}, 
-      (err, stdout) => {
-      if (err) return reject(err);
-      try{
-          resolve(JSON.parse(stdout));
-      } catch (e) {
-        reject(new Error("Invalid JSON: " + stdout));
+function callCustomLLM(messages: any): AsyncIterable<any> {
+  const child = spawn("python", [
+    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
+  ]);
+  child.stdin.write(JSON.stringify(messages));
+  child.stdin.end();
+
+  const rl = createInterface({ input: child.stdout as Readable });
+
+  async function* generator() {
+    for await (const line of rl) {
+      const trimmed = line.trim();
+      if (!trimmed) {
+        continue;
+      }
+      try {
+        yield JSON.parse(trimmed);
+      } catch {
+        // Ignore malformed JSON lines
       }
     }
-  );
-  child.stdin?.write(JSON.stringify(messages));
-  child.stdin?.end();
-  });
+    rl.close();
+  }
+
+  return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
 }
 
 // Function to convert ResponseInputItem to ChatCompletionMessageParam
@@ -736,5 +745,5 @@ export {
   ResponseCreateInput,
   ResponseOutput,
   ResponseEvent,
-  callCustomLLM
+  callCustomLLM,
 };
---FILE---
@@ -0,0 +1,32 @@
+import { describe, it, expect } from "vitest";
+import { approximateTokensUsed } from "../src/utils/approximate-tokens-used";
+import type { ResponseItem } from "openai/resources/responses/responses.mjs";
+
+describe("approximateTokensUsed", () => {
+  it("handles function_call_output without output", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "function_call_output",
+        status: "completed",
+        call_id: "c1",
+        output: undefined as unknown as string,
+      } as ResponseItem,
+    ];
+    expect(() => approximateTokensUsed(items)).not.toThrow();
+    expect(approximateTokensUsed(items)).toBe(0);
+  });
+
+  it("counts characters when output is present", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "function_call_output",
+        status: "completed",
+        call_id: "c1",
+        output: "abcde",
+      } as ResponseItem,
+    ];
+    expect(approximateTokensUsed(items)).toBe(2); // ceil(5/4)
+  });
+});
---FILE---
@@ -0,0 +1,35 @@
+import { describe, it, expect, vi, beforeEach } from "vitest";
+import { callCustomLLM } from "../src/utils/responses";
+import { Readable } from "node:stream";
+import { spawn } from "node:child_process";
+
+vi.mock("node:child_process", () => {
+  return { spawn: vi.fn() };
+});
+
+describe("callCustomLLM", () => {
+  beforeEach(() => {
+    vi.resetAllMocks();
+  });
+
+  it("yields parsed JSON lines from stdout", async () => {
+    const fakeStdout = new Readable({ read() {} });
+    (spawn as unknown as vi.Mock).mockReturnValue({
+      stdout: fakeStdout,
+      stdin: { write: vi.fn(), end: vi.fn() },
+    });
+
+    const iterable = callCustomLLM({ foo: "bar" });
+
+    fakeStdout.push('{"a":1}\n');
+    fakeStdout.push('{"b":2}\n');
+    fakeStdout.push(null);
+
+    const results: Array<any> = [];
+    for await (const item of iterable) {
+      results.push(item);
+    }
+
+    expect(results).toEqual([{ a: 1 }, { b: 2 }]);
+  });
+});
---FILE---
@@ -6,7 +6,6 @@ import type {
 
 import { spawn } from "node:child_process";
 import { Readable } from "node:stream";
-import { createInterface } from "node:readline";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -202,6 +201,7 @@ function callCustomLLM(messages: any): AsyncIterable<any> {
       }
     }
     rl.close();
+
   }
 
   return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
---FILE---
@@ -6,6 +6,8 @@ import type {
 
 import { spawn } from "node:child_process";
 import { Readable } from "node:stream";
+import { fileURLToPath } from "node:url";
+import path from "node:path";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -180,9 +182,11 @@ function generateId(prefix: string = "msg"): string {
 }
 
 function callCustomLLM(messages: any): AsyncIterable<any> {
-  const child = spawn("python", [
-    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
-  ]);
+  const scriptPath = path.resolve(
+    path.dirname(fileURLToPath(import.meta.url)),
+    "../../scripts/call_gpt.py",
+  );
+  const child = spawn("python", [scriptPath]);
   child.stdin.write(JSON.stringify(messages));
   child.stdin.end();
 
---FILE---
@@ -42,7 +42,7 @@ export function approximateTokensUsed(items: Array<ResponseItem>): number {
       }
 
       case "function_call_output": {
-        charCount += item.output.length;
+        charCount += item.output?.length ?? 0;
         break;
       }
 
---FILE---
@@ -6,6 +6,8 @@ import type {
 
 import { spawn } from "node:child_process";
 import { Readable } from "node:stream";
+import { fileURLToPath } from "node:url";
+import path from "node:path";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
@@ -180,29 +182,30 @@ function generateId(prefix: string = "msg"): string {
 }
 
 function callCustomLLM(messages: any): AsyncIterable<any> {
-  const child = spawn("python", [
-    "/home2/srallaba/projects/project_codex/scripts/call_gpt.py",
-  ]);
+  const scriptPath = path.resolve(
+    path.dirname(fileURLToPath(import.meta.url)),
+    "../../scripts/call_gpt.py",
+  );
+  const child = spawn("python", [scriptPath]);
   child.stdin.write(JSON.stringify(messages));
   child.stdin.end();
 
+  const rl = createInterface({ input: child.stdout as Readable });
+
   async function* generator() {
-    let buffer = "";
-    for await (const chunk of child.stdout as Readable) {
-      buffer += chunk.toString();
-      let newlineIndex;
-      while ((newlineIndex = buffer.indexOf("\n")) >= 0) {
-        const line = buffer.slice(0, newlineIndex);
-        buffer = buffer.slice(newlineIndex + 1);
-        if (line.trim() !== "") {
-          try {
-            yield JSON.parse(line);
-          } catch {
-            // Ignore malformed JSON lines
-          }
-        }
+    for await (const line of rl) {
+      const trimmed = line.trim();
+      if (!trimmed) {
+        continue;
+      }
+      try {
+        yield JSON.parse(trimmed);
+      } catch {
+        // Ignore malformed JSON lines
       }
     }
+    rl.close();
+
   }
 
   return { [Symbol.asyncIterator]: generator } as AsyncIterable<any>;
---FILE---
@@ -0,0 +1,32 @@
+import { describe, it, expect } from "vitest";
+import { approximateTokensUsed } from "../src/utils/approximate-tokens-used";
+import type { ResponseItem } from "openai/resources/responses/responses.mjs";
+
+describe("approximateTokensUsed", () => {
+  it("handles function_call_output without output", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "function_call_output",
+        status: "completed",
+        call_id: "c1",
+        output: undefined as unknown as string,
+      } as ResponseItem,
+    ];
+    expect(() => approximateTokensUsed(items)).not.toThrow();
+    expect(approximateTokensUsed(items)).toBe(0);
+  });
+
+  it("counts characters when output is present", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "function_call_output",
+        status: "completed",
+        call_id: "c1",
+        output: "abcde",
+      } as ResponseItem,
+    ];
+    expect(approximateTokensUsed(items)).toBe(2); // ceil(5/4)
+  });
+});
---FILE---
@@ -0,0 +1,35 @@
+import { describe, it, expect, vi, beforeEach } from "vitest";
+import { callCustomLLM } from "../src/utils/responses";
+import { Readable } from "node:stream";
+import { spawn } from "node:child_process";
+
+vi.mock("node:child_process", () => {
+  return { spawn: vi.fn() };
+});
+
+describe("callCustomLLM", () => {
+  beforeEach(() => {
+    vi.resetAllMocks();
+  });
+
+  it("yields parsed JSON lines from stdout", async () => {
+    const fakeStdout = new Readable({ read() {} });
+    (spawn as unknown as vi.Mock).mockReturnValue({
+      stdout: fakeStdout,
+      stdin: { write: vi.fn(), end: vi.fn() },
+    });
+
+    const iterable = callCustomLLM({ foo: "bar" });
+
+    fakeStdout.push('{"a":1}\n');
+    fakeStdout.push('{"b":2}\n');
+    fakeStdout.push(null);
+
+    const results: Array<any> = [];
+    for await (const item of iterable) {
+      results.push(item);
+    }
+
+    expect(results).toEqual([{ a: 1 }, { b: 2 }]);
+  });
+});
---FILE---
@@ -8,6 +8,7 @@ import { spawn } from "node:child_process";
 import { Readable } from "node:stream";
 import { fileURLToPath } from "node:url";
 import path from "node:path";
+import { createInterface } from "node:readline";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
---FILE---
@@ -8,6 +8,7 @@ import { spawn } from "node:child_process";
 import { Readable } from "node:stream";
 import { fileURLToPath } from "node:url";
 import path from "node:path";
+import { createInterface } from "node:readline";
 
 // Define interfaces based on OpenAI API documentation
 type ResponseCreateInput = ResponseCreateParams;
---FILE---
@@ -22,7 +22,10 @@ import {
 } from "../config.js";
 import { log } from "../logger/log.js";
 import { parseToolCallArguments } from "../parsers.js";
-import { responsesCreateViaChatCompletions } from "../responses.js";
+import {
+  responsesCreateViaChatCompletions,
+  callCustomLLM,
+} from "../responses.js";
 import {
   ORIGIN,
   getSessionId,
@@ -32,12 +35,8 @@ import {
 import { applyPatchToolInstructions } from "./apply-patch.js";
 import { handleExecCommand } from "./handle-exec-command.js";
 import { HttpsProxyAgent } from "https-proxy-agent";
-
 import OpenAI, { APIConnectionTimeoutError, AzureOpenAI } from "openai";
 import { randomUUID } from "crypto";
-
-import { callCustomLLM } from "/home2/srallaba/projects/project_codex/repos/codex/codex-cli/src/utils/responses"
-
 // Wait time before retrying after rate limit errors (ms).
 const RATE_LIMIT_RETRY_WAIT_MS = parseInt(
   process.env["OPENAI_RATE_LIMIT_RETRY_WAIT_MS"] || "500",
---FILE---
@@ -25,9 +25,9 @@ export function approximateTokensUsed(items: Array<ResponseItem>): number {
 
         for (const c of item.content) {
           if (c.type === "input_text" || c.type === "output_text") {
-            charCount += c.text.length;
+            charCount += c.text?.length ?? 0;
           } else if (c.type === "refusal") {
-            charCount += c.refusal.length;
+            charCount += c.refusal?.length ?? 0;
           } else if (c.type === "input_file") {
             charCount += c.filename?.length ?? 0;
           }
---FILE---
@@ -29,4 +29,22 @@ describe("approximateTokensUsed", () => {
     ];
     expect(approximateTokensUsed(items)).toBe(2); // ceil(5/4)
   });
+
+  it("handles missing text or refusal fields", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "message",
+        role: "assistant",
+        status: "completed",
+        content: [
+          { type: "output_text", text: undefined as unknown as string },
+          { type: "refusal", refusal: undefined as unknown as string },
+        ],
+      } as ResponseItem,
+    ];
+
+    expect(() => approximateTokensUsed(items)).not.toThrow();
+    expect(approximateTokensUsed(items)).toBe(0);
+  });
 });
---FILE---
@@ -47,4 +47,22 @@ describe("approximateTokensUsed", () => {
     expect(() => approximateTokensUsed(items)).not.toThrow();
     expect(approximateTokensUsed(items)).toBe(0);
   });
+
+  it("handles null text or refusal fields", () => {
+    const items: Array<ResponseItem> = [
+      {
+        id: "1",
+        type: "message",
+        role: "assistant",
+        status: "completed",
+        content: [
+          { type: "output_text", text: null as unknown as string },
+          { type: "refusal", refusal: null as unknown as string },
+        ],
+      } as ResponseItem,
+    ];
+
+    expect(() => approximateTokensUsed(items)).not.toThrow();
+    expect(approximateTokensUsed(items)).toBe(0);
+  });
 });
---FILE---
@@ -48,5 +48,5 @@
       "cd codex-cli && pnpm run typecheck"
     ]
   },
-  "packageManager": "pnpm@10.8.1"
+  "packageManager": "pnpm@10.12.1+sha512.f0dda8580f0ee9481c5c79a1d927b9164f2c478e90992ad268bbb2465a736984391d6333d2c327913578b2804af33474ca554ba29c04a8b13060a717675ae3ac"
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title correctly identifies null property access fix, but description is completely empty, omitting extensive changes including custom LLM integration, error handling improvements, and null safety additions across multiple files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title matches null safety fixes in code, but empty description fails to document major changes like custom LLM wrapper implementation, stream handling refactoring, and comprehensive error categorization.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title accurately references null property access fixes visible in code (stream async iterable checks, approximateTokensUsed null safety), but empty description omits significant changes including custom LLM integration via Python scripts, error handling enhancements, and multiple file modifications.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [x] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

Description is completely empty, omitting extensive changes including custom LLM integration via Python scripts (call_gpt.py, invoke_llm.py), stream handling refactoring from execFile to spawn with async iteration, comprehensive error handling for network/quota/invalid request errors, null safety fixes in approximateTokensUsed, and test additions, despite title correctly identifying null property access fix.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
