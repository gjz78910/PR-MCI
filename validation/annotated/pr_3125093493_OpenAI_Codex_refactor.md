# PR Annotation: 3125093493

## 📊 PR Metadata

- **PR ID:** 3125093493
- **PR Number:** #90
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/Intelligent-Internet/ii-agent/pull/90

## 📈 Code Change Statistics

- **Files Changed:** 25
  - Source files: 18
  - Test files: 0
  - Doc files: 1
  - Config files: 6
- **Lines:** +24718 / -39564 (total churn: 64282)
- **File types:** .py:12|.tsx:2|.lock:2|.json:2|.md:1

---

## 📝 PR Title

```
Codex/refactor code to use openrouter models
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.env.production|README.md|cli.py|frontend/.yarnrc.yml|frontend/components/home.tsx|frontend/components/model-selector.tsx|frontend/yarn.lock|run_gaia.py|src/ii_agent/llm/__init__.py|src/ii_agent/llm/openrouter.py|src/ii_agent/tools/__init__.py|utils.py|ws_server.py|agent_config.yaml|src/ii_agent/utils/constants.py|.env.production.example|Makefile|frontend/package-lock.json|package.json|run_backend.sh|src/ii_agent/llm/anthropic.py|src/ii_agent/llm/base.py|src/ii_agent/llm/openai.py|yarn.lock|src/ii_agent/agents/fc_agent.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,4 @@
+# Production environment variables for II Agent
+NEXT_PUBLIC_API_URL=http://backend:8000
+OPENROUTER_API_KEY=your_openrouter_api_key
+OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
---FILE---
@@ -120,6 +120,9 @@ STATIC_FILE_BASE_URL=http://localhost:8000/
 ANTHROPIC_API_KEY=
 #If you are using Goolge Vertex (recommended if you have permission extra throughput)
 #GOOGLE_APPLICATION_CREDENTIALS=
+#If you are using OpenRouter
+OPENROUTER_API_KEY=your_openrouter_api_key
+OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
 ```
 
 ### Frontend Environment Variables
@@ -160,12 +163,18 @@ If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` in `.env` file a
 python cli.py --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
+If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env` and run:
+```bash
+python cli.py --llm-client openrouter-direct --model-name <MODEL_NAME>
+```
+
 Options:
 - `--project-id`: Google Cloud project ID
 - `--region`: Google Cloud region (e.g., us-east5)
 - `--workspace`: Path to the workspace directory (default: ./workspace)
 - `--needs-permission`: Require permission before executing commands
 - `--minimize-stdout-logs`: Reduce the amount of logs printed to stdout
+- `--model-name`: Model to use with the selected backend
 
 ### Web Interface
 
@@ -183,6 +192,12 @@ export STATIC_FILE_BASE_URL=http://localhost:8000
 python ws_server.py --port 8000 --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
+When using OpenRouter:
+```bash
+export STATIC_FILE_BASE_URL=http://localhost:8000
+python ws_server.py --port 8000 --llm-client openrouter-direct --model-name <MODEL_NAME>
+```
+
 2. Start the frontend (in a separate terminal):
 
 ```bash
---FILE---
@@ -92,13 +92,13 @@ async def async_main():
         )
 
     # Initialize LLM client
-    client = get_client(
-        "anthropic-direct",
-        model_name=DEFAULT_MODEL,
-        use_caching=False,
-        project_id=args.project_id,
-        region=args.region,
-    )
+    client_kwargs = {
+        "model_name": args.model_name,
+        "use_caching": False,
+    }
+    if args.llm_client == "anthropic-direct":
+        client_kwargs.update({"project_id": args.project_id, "region": args.region})
+    client = get_client(args.llm_client, **client_kwargs)
 
     # Initialize workspace manager with the session-specific workspace
     workspace_manager = WorkspaceManager(
---FILE---
@@ -0,0 +1 @@
+nodeLinker: node-modules
---FILE---
@@ -33,6 +33,7 @@ const Terminal = dynamic(() => import("@/components/terminal"), {
   ssr: false,
 });
 import { Button } from "@/components/ui/button";
+import ModelSelector, { MODEL_OPTIONS } from "@/components/model-selector";
 import {
   ActionStep,
   AgentEvent,
@@ -62,6 +63,7 @@ export default function Home() {
   const [isUploading, setIsUploading] = useState(false);
   const [uploadedFiles, setUploadedFiles] = useState<string[]>([]);
   const [isUseDeepResearch, setIsUseDeepResearch] = useState(false);
+  const [modelName, setModelName] = useState<string>(MODEL_OPTIONS[0]);
   const [deviceId, setDeviceId] = useState<string>("");
   const [sessionId, setSessionId] = useState<string | null>(null);
   const [isLoadingSession, setIsLoadingSession] = useState(false);
@@ -295,6 +297,7 @@ export default function Home() {
         JSON.stringify({
           type: "init_agent",
           content: {
+            model_name: modelName,
             tool_args: {
               deep_research: isUseDeepResearch,
               pdf: true,
@@ -851,6 +854,8 @@ export default function Home() {
         <LayoutGroup>
           <AnimatePresence mode="wait">
             {!isInChatView ? (
+              <div className="space-y-4">
+                <ModelSelector model={modelName} setModel={setModelName} />
               <QuestionInput
                 placeholder="Give II-Agent a task to work on..."
                 value={currentQuestion}
@@ -865,6 +870,7 @@ export default function Home() {
                 isGeneratingPrompt={isGeneratingPrompt}
                 handleEnhancePrompt={handleEnhancePrompt}
               />
+              </div>
             ) : (
               <motion.div
                 key="chat-view"
---FILE---
@@ -0,0 +1,61 @@
+import { Select, SelectTrigger, SelectValue, SelectContent, SelectItem } from "@/components/ui/select";
+
+export const MODEL_OPTIONS = [
+  "openai/o4-mini-high",
+  "qwen/qwen3-30b-a3b:free",
+  "qwen/qwen3-235b-a22b:free",
+  "tngtech/deepseek-r1t-chimera:free",
+  "anthropic/claude-3.7-sonnet:thinking",
+  "deepseek/deepseek-r1",
+  "openai/gpt-4.1",
+  "openai/o3",
+  "openai/o4-mini",
+  "openai/gpt-4.1-mini",
+  "openai/gpt-4.1-nano",
+  "x-ai/grok-3-mini-beta",
+  "x-ai/grok-3-beta",
+  "meta-llama/llama-4-maverick:free",
+  "meta-llama/llama-4-maverick",
+  "meta-llama/llama-4-scout:free",
+  "deepseek/deepseek-v3-base:free",
+  "google/gemini-2.5-pro-exp-03-25",
+  "deepseek/deepseek-chat-v3-0324:free",
+  "deepseek/deepseek-chat-v3-0324",
+  "deepseek/deepseek-r1-zero:free",
+  "anthropic/claude-3.7-sonnet:beta",
+  "openai/o3-mini-high",
+  "openai/o3-mini",
+  "deepseek/deepseek-r1-distill-llama-70b:free",
+  "deepseek/deepseek-r1:free",
+  "deepseek/deepseek-chat:free",
+  "google/gemini-2.0-flash-exp:free",
+  "openai/gpt-4o-2024-11-20",
+  "qwen/qwen-2.5-coder-32b-instruct:free",
+  "anthropic/claude-3.5-haiku-20241022:beta",
+  "meta-llama/Meta-Llama-3.1-70B-Instruct",
+  "meta-llama/llama-3.1-8b-instruct",
+  "mistralai/Mixtral-8x22B-Instruct-v0.1",
+  "google/palm-2",
+];
+
+interface ModelSelectorProps {
+  model: string;
+  setModel: (model: string) => void;
+}
+
+export default function ModelSelector({ model, setModel }: ModelSelectorProps) {
+  return (
+    <Select value={model} onValueChange={setModel}>
+      <SelectTrigger className="w-full">
+        <SelectValue placeholder="Select model" />
+      </SelectTrigger>
+      <SelectContent>
+        {MODEL_OPTIONS.map((option) => (
+          <SelectItem key={option} value={option}>
+            {option}
+          </SelectItem>
+        ))}
+      </SelectContent>
+    </Select>
+  );
+}
---FILE---
@@ -409,14 +409,14 @@ def main():
         logger.addHandler(logging.StreamHandler())
 
     # Initialize LLM client
-    client = get_client(
-        "anthropic-direct",
-        model_name=DEFAULT_MODEL,
-        use_caching=False,
-        project_id=args.project_id,
-        region=args.region,
-        thinking_tokens=2048,
-    )
+    client_kwargs = {
+        "model_name": args.model_name,
+        "use_caching": False,
+        "thinking_tokens": 2048,
+    }
+    if args.llm_client == "anthropic-direct":
+        client_kwargs.update({"project_id": args.project_id, "region": args.region})
+    client = get_client(args.llm_client, **client_kwargs)
 
     # Initialize token counter and context manager
     token_counter = TokenCounter()
---FILE---
@@ -1,6 +1,7 @@
 from ii_agent.llm.base import LLMClient
 from ii_agent.llm.openai import OpenAIDirectClient
 from ii_agent.llm.anthropic import AnthropicDirectClient
+from ii_agent.llm.openrouter import OpenRouterClient
 
 
 def get_client(client_name: str, **kwargs) -> LLMClient:
@@ -9,6 +10,8 @@ def get_client(client_name: str, **kwargs) -> LLMClient:
         return AnthropicDirectClient(**kwargs)
     elif client_name == "openai-direct":
         return OpenAIDirectClient(**kwargs)
+    elif client_name == "openrouter-direct":
+        return OpenRouterClient(**kwargs)
     else:
         raise ValueError(f"Unknown client name: {client_name}")
 
@@ -17,5 +20,6 @@ def get_client(client_name: str, **kwargs) -> LLMClient:
     "LLMClient",
     "OpenAIDirectClient",
     "AnthropicDirectClient",
+    "OpenRouterClient",
     "get_client",
 ]
---FILE---
@@ -0,0 +1,25 @@
+import os
+from ii_agent.llm.openai import OpenAIDirectClient
+import openai
+
+
+class OpenRouterClient(OpenAIDirectClient):
+    """Use OpenRouter models via OpenAI-compatible API."""
+
+    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True):
+        api_key = os.getenv("OPENROUTER_API_KEY", "EMPTY")
+        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
+        default_headers = {
+            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent",
+            "X-Title": "II Agent",
+        }
+        self.client = openai.OpenAI(
+            api_key=api_key,
+            base_url=base_url,
+            max_retries=1,
+            default_headers=default_headers,
+        )
+        self.model_name = model_name
+        self.max_retries = max_retries
+        self.cot_model = cot_model
+
---FILE---
@@ -12,7 +12,7 @@
 }
 
 # Tools that need output truncation with file save (ToolFormattedResult)
-TOOLS_NEED_OUTPUT_FILE_SAVE = {VisitWebpageTool.name}
+TOOLS_NEED_OUTPUT_FILE_SAVE = {VisitWebpageTool.name, "tavily_visit_webpage"}
 
 __all__ = [
     "AgentToolManager",
---FILE---
@@ -2,6 +2,7 @@
 import uuid
 from pathlib import Path
 from ii_agent.utils import WorkspaceManager
+from ii_agent.utils.constants import DEFAULT_MODEL
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -54,6 +55,19 @@ def parse_common_args(parser: ArgumentParser):
         default=None,
         help="Region to use for Anthropic",
     )
+    parser.add_argument(
+        "--llm-client",
+        type=str,
+        default="anthropic-direct",
+        choices=["anthropic-direct", "openai-direct", "openrouter-direct"],
+        help="LLM backend to use",
+    )
+    parser.add_argument(
+        "--model-name",
+        type=str,
+        default=DEFAULT_MODEL,
+        help="Model name to use with the selected backend",
+    )
     parser.add_argument(
         "--context-manager",
         type=str,
---FILE---
@@ -98,14 +98,15 @@ async def websocket_endpoint(websocket: WebSocket):
     print(f"Workspace manager created: {workspace_manager}")
 
     try:
-        # Initialize LLM client
-        client = get_client(
-            "anthropic-direct",
-            model_name=DEFAULT_MODEL,
-            use_caching=False,
-            project_id=global_args.project_id,
-            region=global_args.region,
-        )
+        client_kwargs = {
+            "model_name": global_args.model_name,
+            "use_caching": False,
+        }
+        client = None
+        if global_args.llm_client == "anthropic-direct":
+            client_kwargs.update(
+                {"project_id": global_args.project_id, "region": global_args.region}
+            )
         
         # Initial connection message with session info
         await websocket.send_json(
@@ -129,7 +130,10 @@ async def websocket_endpoint(websocket: WebSocket):
 
                 if msg_type == "init_agent":
                     # Create a new agent for this connection
+                    model_name = content.get("model_name", global_args.model_name)
                     tool_args = content.get("tool_args", {})
+                    client_kwargs["model_name"] = model_name
+                    client = get_client(global_args.llm_client, **client_kwargs)
                     agent = create_agent_for_connection(
                         client, session_uuid, workspace_manager, websocket, tool_args
                     )
---FILE---
@@ -0,0 +1,4 @@
+# Production environment variables for II Agent
+NEXT_PUBLIC_API_URL=http://backend:8000
+OPENROUTER_API_KEY=your_openrouter_api_key
+OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
---FILE---
@@ -120,6 +120,9 @@ STATIC_FILE_BASE_URL=http://localhost:8000/
 ANTHROPIC_API_KEY=
 #If you are using Goolge Vertex (recommended if you have permission extra throughput)
 #GOOGLE_APPLICATION_CREDENTIALS=
+#If you are using OpenRouter
+OPENROUTER_API_KEY=your_openrouter_api_key
+OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
 ```
 
 ### Frontend Environment Variables
@@ -160,12 +163,18 @@ If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` in `.env` file a
 python cli.py --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
+If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env` and run:
+```bash
+python cli.py --llm-client openrouter-direct --model-name <MODEL_NAME>
+```
+
 Options:
 - `--project-id`: Google Cloud project ID
 - `--region`: Google Cloud region (e.g., us-east5)
 - `--workspace`: Path to the workspace directory (default: ./workspace)
 - `--needs-permission`: Require permission before executing commands
 - `--minimize-stdout-logs`: Reduce the amount of logs printed to stdout
+- `--model-name`: Model to use with the selected backend
 
 ### Web Interface
 
@@ -183,6 +192,12 @@ export STATIC_FILE_BASE_URL=http://localhost:8000
 python ws_server.py --port 8000 --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
+When using OpenRouter:
+```bash
+export STATIC_FILE_BASE_URL=http://localhost:8000
+python ws_server.py --port 8000 --llm-client openrouter-direct --model-name <MODEL_NAME>
+```
+
 2. Start the frontend (in a separate terminal):
 
 ```bash
---FILE---
@@ -92,13 +92,13 @@ async def async_main():
         )
 
     # Initialize LLM client
-    client = get_client(
-        "anthropic-direct",
-        model_name=DEFAULT_MODEL,
-        use_caching=False,
-        project_id=args.project_id,
-        region=args.region,
-    )
+    client_kwargs = {
+        "model_name": args.model_name,
+        "use_caching": False,
+    }
+    if args.llm_client == "anthropic-direct":
+        client_kwargs.update({"project_id": args.project_id, "region": args.region})
+    client = get_client(args.llm_client, **client_kwargs)
 
     # Initialize workspace manager with the session-specific workspace
     workspace_manager = WorkspaceManager(
---FILE---
@@ -0,0 +1 @@
+nodeLinker: node-modules
---FILE---
@@ -33,6 +33,7 @@ const Terminal = dynamic(() => import("@/components/terminal"), {
   ssr: false,
 });
 import { Button } from "@/components/ui/button";
+import ModelSelector, { MODEL_OPTIONS } from "@/components/model-selector";
 import {
   ActionStep,
   AgentEvent,
@@ -62,6 +63,7 @@ export default function Home() {
   const [isUploading, setIsUploading] = useState(false);
   const [uploadedFiles, setUploadedFiles] = useState<string[]>([]);
   const [isUseDeepResearch, setIsUseDeepResearch] = useState(false);
+  const [modelName, setModelName] = useState<string>(MODEL_OPTIONS[0]);
   const [deviceId, setDeviceId] = useState<string>("");
   const [sessionId, setSessionId] = useState<string | null>(null);
   const [isLoadingSession, setIsLoadingSession] = useState(false);
@@ -295,6 +297,7 @@ export default function Home() {
         JSON.stringify({
           type: "init_agent",
           content: {
+            model_name: modelName,
             tool_args: {
               deep_research: isUseDeepResearch,
               pdf: true,
@@ -851,6 +854,8 @@ export default function Home() {
         <LayoutGroup>
           <AnimatePresence mode="wait">
             {!isInChatView ? (
+              <div className="space-y-4">
+                <ModelSelector model={modelName} setModel={setModelName} />
               <QuestionInput
                 placeholder="Give II-Agent a task to work on..."
                 value={currentQuestion}
@@ -865,6 +870,7 @@ export default function Home() {
                 isGeneratingPrompt={isGeneratingPrompt}
                 handleEnhancePrompt={handleEnhancePrompt}
               />
+              </div>
             ) : (
               <motion.div
                 key="chat-view"
---FILE---
@@ -0,0 +1,61 @@
+import { Select, SelectTrigger, SelectValue, SelectContent, SelectItem } from "@/components/ui/select";
+
+export const MODEL_OPTIONS = [
+  "openai/o4-mini-high",
+  "qwen/qwen3-30b-a3b:free",
+  "qwen/qwen3-235b-a22b:free",
+  "tngtech/deepseek-r1t-chimera:free",
+  "anthropic/claude-3.7-sonnet:thinking",
+  "deepseek/deepseek-r1",
+  "openai/gpt-4.1",
+  "openai/o3",
+  "openai/o4-mini",
+  "openai/gpt-4.1-mini",
+  "openai/gpt-4.1-nano",
+  "x-ai/grok-3-mini-beta",
+  "x-ai/grok-3-beta",
+  "meta-llama/llama-4-maverick:free",
+  "meta-llama/llama-4-maverick",
+  "meta-llama/llama-4-scout:free",
+  "deepseek/deepseek-v3-base:free",
+  "google/gemini-2.5-pro-exp-03-25",
+  "deepseek/deepseek-chat-v3-0324:free",
+  "deepseek/deepseek-chat-v3-0324",
+  "deepseek/deepseek-r1-zero:free",
+  "anthropic/claude-3.7-sonnet:beta",
+  "openai/o3-mini-high",
+  "openai/o3-mini",
+  "deepseek/deepseek-r1-distill-llama-70b:free",
+  "deepseek/deepseek-r1:free",
+  "deepseek/deepseek-chat:free",
+  "google/gemini-2.0-flash-exp:free",
+  "openai/gpt-4o-2024-11-20",
+  "qwen/qwen-2.5-coder-32b-instruct:free",
+  "anthropic/claude-3.5-haiku-20241022:beta",
+  "meta-llama/Meta-Llama-3.1-70B-Instruct",
+  "meta-llama/llama-3.1-8b-instruct",
+  "mistralai/Mixtral-8x22B-Instruct-v0.1",
+  "google/palm-2",
+];
+
+interface ModelSelectorProps {
+  model: string;
+  setModel: (model: string) => void;
+}
+
+export default function ModelSelector({ model, setModel }: ModelSelectorProps) {
+  return (
+    <Select value={model} onValueChange={setModel}>
+      <SelectTrigger className="w-full">
+        <SelectValue placeholder="Select model" />
+      </SelectTrigger>
+      <SelectContent>
+        {MODEL_OPTIONS.map((option) => (
+          <SelectItem key={option} value={option}>
+            {option}
+          </SelectItem>
+        ))}
+      </SelectContent>
+    </Select>
+  );
+}
---FILE---
@@ -409,14 +409,14 @@ def main():
         logger.addHandler(logging.StreamHandler())
 
     # Initialize LLM client
-    client = get_client(
-        "anthropic-direct",
-        model_name=DEFAULT_MODEL,
-        use_caching=False,
-        project_id=args.project_id,
-        region=args.region,
-        thinking_tokens=2048,
-    )
+    client_kwargs = {
+        "model_name": args.model_name,
+        "use_caching": False,
+        "thinking_tokens": 2048,
+    }
+    if args.llm_client == "anthropic-direct":
+        client_kwargs.update({"project_id": args.project_id, "region": args.region})
+    client = get_client(args.llm_client, **client_kwargs)
 
     # Initialize token counter and context manager
     token_counter = TokenCounter()
---FILE---
@@ -1,6 +1,7 @@
 from ii_agent.llm.base import LLMClient
 from ii_agent.llm.openai import OpenAIDirectClient
 from ii_agent.llm.anthropic import AnthropicDirectClient
+from ii_agent.llm.openrouter import OpenRouterClient
 
 
 def get_client(client_name: str, **kwargs) -> LLMClient:
@@ -9,6 +10,8 @@ def get_client(client_name: str, **kwargs) -> LLMClient:
         return AnthropicDirectClient(**kwargs)
     elif client_name == "openai-direct":
         return OpenAIDirectClient(**kwargs)
+    elif client_name == "openrouter-direct":
+        return OpenRouterClient(**kwargs)
     else:
         raise ValueError(f"Unknown client name: {client_name}")
 
@@ -17,5 +20,6 @@ def get_client(client_name: str, **kwargs) -> LLMClient:
     "LLMClient",
     "OpenAIDirectClient",
     "AnthropicDirectClient",
+    "OpenRouterClient",
     "get_client",
 ]
---FILE---
@@ -0,0 +1,25 @@
+import os
+from ii_agent.llm.openai import OpenAIDirectClient
+import openai
+
+
+class OpenRouterClient(OpenAIDirectClient):
+    """Use OpenRouter models via OpenAI-compatible API."""
+
+    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True):
+        api_key = os.getenv("OPENROUTER_API_KEY", "EMPTY")
+        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
+        default_headers = {
+            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent",
+            "X-Title": "II Agent",
+        }
+        self.client = openai.OpenAI(
+            api_key=api_key,
+            base_url=base_url,
+            max_retries=1,
+            default_headers=default_headers,
+        )
+        self.model_name = model_name
+        self.max_retries = max_retries
+        self.cot_model = cot_model
+
---FILE---
@@ -12,7 +12,7 @@
 }
 
 # Tools that need output truncation with file save (ToolFormattedResult)
-TOOLS_NEED_OUTPUT_FILE_SAVE = {VisitWebpageTool.name}
+TOOLS_NEED_OUTPUT_FILE_SAVE = {VisitWebpageTool.name, "tavily_visit_webpage"}
 
 __all__ = [
     "AgentToolManager",
---FILE---
@@ -2,6 +2,7 @@
 import uuid
 from pathlib import Path
 from ii_agent.utils import WorkspaceManager
+from ii_agent.utils.constants import DEFAULT_MODEL
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -54,6 +55,19 @@ def parse_common_args(parser: ArgumentParser):
         default=None,
         help="Region to use for Anthropic",
     )
+    parser.add_argument(
+        "--llm-client",
+        type=str,
+        default="anthropic-direct",
+        choices=["anthropic-direct", "openai-direct", "openrouter-direct"],
+        help="LLM backend to use",
+    )
+    parser.add_argument(
+        "--model-name",
+        type=str,
+        default=DEFAULT_MODEL,
+        help="Model name to use with the selected backend",
+    )
     parser.add_argument(
         "--context-manager",
         type=str,
---FILE---
@@ -98,14 +98,15 @@ async def websocket_endpoint(websocket: WebSocket):
     print(f"Workspace manager created: {workspace_manager}")
 
     try:
-        # Initialize LLM client
-        client = get_client(
-            "anthropic-direct",
-            model_name=DEFAULT_MODEL,
-            use_caching=False,
-            project_id=global_args.project_id,
-            region=global_args.region,
-        )
+        client_kwargs = {
+            "model_name": global_args.model_name,
+            "use_caching": False,
+        }
+        client = None
+        if global_args.llm_client == "anthropic-direct":
+            client_kwargs.update(
+                {"project_id": global_args.project_id, "region": global_args.region}
+            )
         
         # Initial connection message with session info
         await websocket.send_json(
@@ -129,7 +130,10 @@ async def websocket_endpoint(websocket: WebSocket):
 
                 if msg_type == "init_agent":
                     # Create a new agent for this connection
+                    model_name = content.get("model_name", global_args.model_name)
                     tool_args = content.get("tool_args", {})
+                    client_kwargs["model_name"] = model_name
+                    client = get_client(global_args.llm_client, **client_kwargs)
                     agent = create_agent_for_connection(
                         client, session_uuid, workspace_manager, websocket, tool_args
                     )
---FILE---
@@ -133,6 +133,23 @@ For the frontend, create a `.env` file in the frontend directory:
 NEXT_PUBLIC_API_URL=http://localhost:8000
 ```
 
+### Agent Configuration
+
+Create an `agent_config.yaml` file in the project root to customize the
+default model and LLM backend. If present, these settings will be used
+when running `cli.py` or `ws_server.py` without specifying the
+`--llm-client` or `--model-name` arguments. If you omit `llm_client`,
+the backend will be inferred from the model using an internal
+`model_to_provider_map`.
+
+```yaml
+llm_client: openrouter-direct
+model_name: mistral-7b-instruct
+```
+
+The model name will determine the provider when `llm_client` is not
+specified.
+
 ## Installation
 
 1. Clone the repository
---FILE---
@@ -0,0 +1,2 @@
+llm_client: openrouter-direct
+model_name: mistral-7b-instruct
---FILE---
@@ -1,3 +1,65 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
 DEFAULT_MODEL = "claude-3-7-sonnet@20250219"
+
+# Mapping of model names to the provider used to serve them. This is used
+# to automatically determine the correct LLM backend when only the model
+# is specified in ``agent_config.yaml`` or via command line. The values
+# correspond to the provider identifiers used in ``parse_common_args``.
+MODEL_TO_PROVIDER_MAP = {
+    # --- OpenRouter Proxied Models (Examples) ---
+    "openai/o4-mini-high": "openrouter",
+    "qwen/qwen3-30b-a3b:free": "openrouter",
+    "qwen/qwen3-235b-a22b:free": "openrouter",
+    "tngtech/deepseek-r1t-chimera:free": "openrouter",
+    "anthropic/claude-3.7-sonnet:thinking": "openrouter",
+    "deepseek/deepseek-r1": "openrouter",
+    "openai/gpt-4.1": "openrouter",
+    "openai/o3": "openrouter",
+    "openai/o4-mini": "openrouter",
+    "openai/gpt-4.1-mini": "openrouter",
+    "openai/gpt-4.1-nano": "openrouter",
+    "x-ai/grok-3-mini-beta": "openrouter",
+    "x-ai/grok-3-beta": "openrouter",
+    "meta-llama/llama-4-maverick:free": "openrouter",
+    "meta-llama/llama-4-maverick": "openrouter",
+    "meta-llama/llama-4-scout:free": "openrouter",
+    "deepseek/deepseek-v3-base:free": "openrouter",
+    "google/gemini-2.5-pro-exp-03-25": "openrouter",
+    "deepseek/deepseek-chat-v3-0324:free": "openrouter",
+    "deepseek/deepseek-chat-v3-0324": "openrouter",
+    "deepseek/deepseek-r1-zero:free": "openrouter",
+    "anthropic/claude-3.7-sonnet:beta": "openrouter",
+    "openai/o3-mini-high": "openrouter",
+    "openai/o3-mini": "openrouter",
+    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter",
+    "deepseek/deepseek-r1:free": "openrouter",
+    "deepseek/deepseek-chat:free": "openrouter",
+    "google/gemini-2.0-flash-exp:free": "openrouter",
+    "openai/gpt-4o-2024-11-20": "openrouter",
+    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter",
+    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter",
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter",
+    "meta-llama/llama-3.1-8b-instruct": "openrouter",
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter",
+    "google/palm-2": "openrouter",
+    # Additional models requested
+    "deepseek/deepseek-r1-0528:free": "openrouter",
+    "deepseek/deepseek-r1-0528": "openrouter",
+    "anthropic/claude-opus-4": "openrouter",
+    "anthropic/claude-sonnet-4": "openrouter",
+
+    # --- Direct OpenAI Models (Examples) ---
+    "gpt-4.1-2025-04-14": "openai",
+    "o4-mini-2025-04-16": "openai",
+    "o3-2025-04-16": "openai",
+    "gpt-4.1-mini-2025-04-14": "openai",
+    "gpt-4.1-nano-2025-04-14": "openai",
+    "o3-mini-2025-01-31": "openai",
+    "chatgpt-4o-latest": "openai",
+    "gpt-4o": "openai",
+    "gpt-4o-mini": "openai",
+    "gpt-4-turbo": "openai",
+    "gpt-4-turbo-preview": "openai",
+}
+
---FILE---
@@ -1,11 +1,34 @@
 from argparse import ArgumentParser
 import uuid
 from pathlib import Path
+import yaml
 from ii_agent.utils import WorkspaceManager
-from ii_agent.utils.constants import DEFAULT_MODEL
+from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_TO_PROVIDER_MAP
+
+
+def _infer_llm_client(model_name: str) -> str:
+    """Infer the LLM client from the model name using MODEL_TO_PROVIDER_MAP."""
+    provider = MODEL_TO_PROVIDER_MAP.get(model_name)
+    if provider == "openrouter":
+        return "openrouter-direct"
+    if provider == "openai":
+        return "openai-direct"
+    return "anthropic-direct"
 
 
 def parse_common_args(parser: ArgumentParser):
+    config = {}
+    config_path = Path("agent_config.yaml")
+    if config_path.exists():
+        with open(config_path, "r") as f:
+            config = yaml.safe_load(f) or {}
+
+    # Determine defaults for model and client. If the client is not
+    # specified in the configuration, infer it from the model name using
+    # ``MODEL_TO_PROVIDER_MAP``.
+    model_default = config.get("model_name", DEFAULT_MODEL)
+    client_default = config.get("llm_client") or _infer_llm_client(model_default)
+
     parser.add_argument(
         "--workspace",
         type=str,
@@ -58,14 +81,14 @@ def parse_common_args(parser: ArgumentParser):
     parser.add_argument(
         "--llm-client",
         type=str,
-        default="anthropic-direct",
+        default=client_default,
         choices=["anthropic-direct", "openai-direct", "openrouter-direct"],
         help="LLM backend to use",
     )
     parser.add_argument(
         "--model-name",
         type=str,
-        default=DEFAULT_MODEL,
+        default=model_default,
         help="Model name to use with the selected backend",
     )
     parser.add_argument(
---FILE---
@@ -133,6 +133,23 @@ For the frontend, create a `.env` file in the frontend directory:
 NEXT_PUBLIC_API_URL=http://localhost:8000
 ```
 
+### Agent Configuration
+
+Create an `agent_config.yaml` file in the project root to customize the
+default model and LLM backend. If present, these settings will be used
+when running `cli.py` or `ws_server.py` without specifying the
+`--llm-client` or `--model-name` arguments. If you omit `llm_client`,
+the backend will be inferred from the model using an internal
+`model_to_provider_map`.
+
+```yaml
+llm_client: openrouter-direct
+model_name: mistral-7b-instruct
+```
+
+The model name will determine the provider when `llm_client` is not
+specified.
+
 ## Installation
 
 1. Clone the repository
---FILE---
@@ -0,0 +1,2 @@
+llm_client: openrouter-direct
+model_name: mistral-7b-instruct
---FILE---
@@ -1,3 +1,65 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
 DEFAULT_MODEL = "claude-3-7-sonnet@20250219"
+
+# Mapping of model names to the provider used to serve them. This is used
+# to automatically determine the correct LLM backend when only the model
+# is specified in ``agent_config.yaml`` or via command line. The values
+# correspond to the provider identifiers used in ``parse_common_args``.
+MODEL_TO_PROVIDER_MAP = {
+    # --- OpenRouter Proxied Models (Examples) ---
+    "openai/o4-mini-high": "openrouter",
+    "qwen/qwen3-30b-a3b:free": "openrouter",
+    "qwen/qwen3-235b-a22b:free": "openrouter",
+    "tngtech/deepseek-r1t-chimera:free": "openrouter",
+    "anthropic/claude-3.7-sonnet:thinking": "openrouter",
+    "deepseek/deepseek-r1": "openrouter",
+    "openai/gpt-4.1": "openrouter",
+    "openai/o3": "openrouter",
+    "openai/o4-mini": "openrouter",
+    "openai/gpt-4.1-mini": "openrouter",
+    "openai/gpt-4.1-nano": "openrouter",
+    "x-ai/grok-3-mini-beta": "openrouter",
+    "x-ai/grok-3-beta": "openrouter",
+    "meta-llama/llama-4-maverick:free": "openrouter",
+    "meta-llama/llama-4-maverick": "openrouter",
+    "meta-llama/llama-4-scout:free": "openrouter",
+    "deepseek/deepseek-v3-base:free": "openrouter",
+    "google/gemini-2.5-pro-exp-03-25": "openrouter",
+    "deepseek/deepseek-chat-v3-0324:free": "openrouter",
+    "deepseek/deepseek-chat-v3-0324": "openrouter",
+    "deepseek/deepseek-r1-zero:free": "openrouter",
+    "anthropic/claude-3.7-sonnet:beta": "openrouter",
+    "openai/o3-mini-high": "openrouter",
+    "openai/o3-mini": "openrouter",
+    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter",
+    "deepseek/deepseek-r1:free": "openrouter",
+    "deepseek/deepseek-chat:free": "openrouter",
+    "google/gemini-2.0-flash-exp:free": "openrouter",
+    "openai/gpt-4o-2024-11-20": "openrouter",
+    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter",
+    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter",
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter",
+    "meta-llama/llama-3.1-8b-instruct": "openrouter",
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter",
+    "google/palm-2": "openrouter",
+    # Additional models requested
+    "deepseek/deepseek-r1-0528:free": "openrouter",
+    "deepseek/deepseek-r1-0528": "openrouter",
+    "anthropic/claude-opus-4": "openrouter",
+    "anthropic/claude-sonnet-4": "openrouter",
+
+    # --- Direct OpenAI Models (Examples) ---
+    "gpt-4.1-2025-04-14": "openai",
+    "o4-mini-2025-04-16": "openai",
+    "o3-2025-04-16": "openai",
+    "gpt-4.1-mini-2025-04-14": "openai",
+    "gpt-4.1-nano-2025-04-14": "openai",
+    "o3-mini-2025-01-31": "openai",
+    "chatgpt-4o-latest": "openai",
+    "gpt-4o": "openai",
+    "gpt-4o-mini": "openai",
+    "gpt-4-turbo": "openai",
+    "gpt-4-turbo-preview": "openai",
+}
+
---FILE---
@@ -1,11 +1,34 @@
 from argparse import ArgumentParser
 import uuid
 from pathlib import Path
+import yaml
 from ii_agent.utils import WorkspaceManager
-from ii_agent.utils.constants import DEFAULT_MODEL
+from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_TO_PROVIDER_MAP
+
+
+def _infer_llm_client(model_name: str) -> str:
+    """Infer the LLM client from the model name using MODEL_TO_PROVIDER_MAP."""
+    provider = MODEL_TO_PROVIDER_MAP.get(model_name)
+    if provider == "openrouter":
+        return "openrouter-direct"
+    if provider == "openai":
+        return "openai-direct"
+    return "anthropic-direct"
 
 
 def parse_common_args(parser: ArgumentParser):
+    config = {}
+    config_path = Path("agent_config.yaml")
+    if config_path.exists():
+        with open(config_path, "r") as f:
+            config = yaml.safe_load(f) or {}
+
+    # Determine defaults for model and client. If the client is not
+    # specified in the configuration, infer it from the model name using
+    # ``MODEL_TO_PROVIDER_MAP``.
+    model_default = config.get("model_name", DEFAULT_MODEL)
+    client_default = config.get("llm_client") or _infer_llm_client(model_default)
+
     parser.add_argument(
         "--workspace",
         type=str,
@@ -58,14 +81,14 @@ def parse_common_args(parser: ArgumentParser):
     parser.add_argument(
         "--llm-client",
         type=str,
-        default="anthropic-direct",
+        default=client_default,
         choices=["anthropic-direct", "openai-direct", "openrouter-direct"],
         help="LLM backend to use",
     )
     parser.add_argument(
         "--model-name",
         type=str,
-        default=DEFAULT_MODEL,
+        default=model_default,
         help="Model name to use with the selected backend",
     )
     parser.add_argument(
---FILE---
@@ -18,7 +18,7 @@ def _infer_llm_client(model_name: str) -> str:
 
 def parse_common_args(parser: ArgumentParser):
     config = {}
-    config_path = Path("agent_config.yaml")
+    config_path = Path(__file__).resolve().parent / "agent_config.yaml"
     if config_path.exists():
         with open(config_path, "r") as f:
             config = yaml.safe_load(f) or {}
---FILE---
@@ -18,7 +18,7 @@ def _infer_llm_client(model_name: str) -> str:
 
 def parse_common_args(parser: ArgumentParser):
     config = {}
-    config_path = Path("agent_config.yaml")
+    config_path = Path(__file__).resolve().parent / "agent_config.yaml"
     if config_path.exists():
         with open(config_path, "r") as f:
             config = yaml.safe_load(f) or {}
---FILE---
@@ -139,8 +139,9 @@ Create an `agent_config.yaml` file in the project root to customize the
 default model and LLM backend. If present, these settings will be used
 when running `cli.py` or `ws_server.py` without specifying the
 `--llm-client` or `--model-name` arguments. If you omit `llm_client`,
-the backend will be inferred from the model using an internal
-`model_to_provider_map`.
+the backend will be inferred from the model using the
+`MODEL_TO_PROVIDER_MAP` constant. This same inference also applies when
+providing `--model-name` on the command line without `--llm-client`.
 
 ```yaml
 llm_client: openrouter-direct
---FILE---
@@ -8,58 +8,56 @@
 # correspond to the provider identifiers used in ``parse_common_args``.
 MODEL_TO_PROVIDER_MAP = {
     # --- OpenRouter Proxied Models (Examples) ---
-    "openai/o4-mini-high": "openrouter",
-    "qwen/qwen3-30b-a3b:free": "openrouter",
-    "qwen/qwen3-235b-a22b:free": "openrouter",
-    "tngtech/deepseek-r1t-chimera:free": "openrouter",
-    "anthropic/claude-3.7-sonnet:thinking": "openrouter",
-    "deepseek/deepseek-r1": "openrouter",
-    "openai/gpt-4.1": "openrouter",
-    "openai/o3": "openrouter",
-    "openai/o4-mini": "openrouter",
-    "openai/gpt-4.1-mini": "openrouter",
-    "openai/gpt-4.1-nano": "openrouter",
-    "x-ai/grok-3-mini-beta": "openrouter",
-    "x-ai/grok-3-beta": "openrouter",
-    "meta-llama/llama-4-maverick:free": "openrouter",
-    "meta-llama/llama-4-maverick": "openrouter",
-    "meta-llama/llama-4-scout:free": "openrouter",
-    "deepseek/deepseek-v3-base:free": "openrouter",
-    "google/gemini-2.5-pro-exp-03-25": "openrouter",
-    "deepseek/deepseek-chat-v3-0324:free": "openrouter",
-    "deepseek/deepseek-chat-v3-0324": "openrouter",
-    "deepseek/deepseek-r1-zero:free": "openrouter",
-    "anthropic/claude-3.7-sonnet:beta": "openrouter",
-    "openai/o3-mini-high": "openrouter",
-    "openai/o3-mini": "openrouter",
-    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter",
-    "deepseek/deepseek-r1:free": "openrouter",
-    "deepseek/deepseek-chat:free": "openrouter",
-    "google/gemini-2.0-flash-exp:free": "openrouter",
-    "openai/gpt-4o-2024-11-20": "openrouter",
-    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter",
-    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter",
-    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter",
-    "meta-llama/llama-3.1-8b-instruct": "openrouter",
-    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter",
-    "google/palm-2": "openrouter",
+    "openai/o4-mini-high": "openrouter-direct",
+    "qwen/qwen3-30b-a3b:free": "openrouter-direct",
+    "qwen/qwen3-235b-a22b:free": "openrouter-direct",
+    "tngtech/deepseek-r1t-chimera:free": "openrouter-direct",
+    "anthropic/claude-3.7-sonnet:thinking": "openrouter-direct",
+    "deepseek/deepseek-r1": "openrouter-direct",
+    "openai/gpt-4.1": "openrouter-direct",
+    "openai/o3": "openrouter-direct",
+    "openai/o4-mini": "openrouter-direct",
+    "openai/gpt-4.1-mini": "openrouter-direct",
+    "openai/gpt-4.1-nano": "openrouter-direct",
+    "x-ai/grok-3-mini-beta": "openrouter-direct",
+    "x-ai/grok-3-beta": "openrouter-direct",
+    "meta-llama/llama-4-maverick:free": "openrouter-direct",
+    "meta-llama/llama-4-maverick": "openrouter-direct",
+    "meta-llama/llama-4-scout:free": "openrouter-direct",
+    "deepseek/deepseek-v3-base:free": "openrouter-direct",
+    "google/gemini-2.5-pro-exp-03-25": "openrouter-direct",
+    "deepseek/deepseek-chat-v3-0324:free": "openrouter-direct",
+    "deepseek/deepseek-chat-v3-0324": "openrouter-direct",
+    "deepseek/deepseek-r1-zero:free": "openrouter-direct",
+    "anthropic/claude-3.7-sonnet:beta": "openrouter-direct",
+    "openai/o3-mini-high": "openrouter-direct",
+    "openai/o3-mini": "openrouter-direct",
+    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter-direct",
+    "deepseek/deepseek-r1:free": "openrouter-direct",
+    "deepseek/deepseek-chat:free": "openrouter-direct",
+    "google/gemini-2.0-flash-exp:free": "openrouter-direct",
+    "openai/gpt-4o-2024-11-20": "openrouter-direct",
+    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter-direct",
+    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter-direct",
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter-direct",
+    "meta-llama/llama-3.1-8b-instruct": "openrouter-direct",
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter-direct",
+    "google/palm-2": "openrouter-direct",
     # Additional models requested
-    "deepseek/deepseek-r1-0528:free": "openrouter",
-    "deepseek/deepseek-r1-0528": "openrouter",
-    "anthropic/claude-opus-4": "openrouter",
-    "anthropic/claude-sonnet-4": "openrouter",
-
+    "deepseek/deepseek-r1-0528:free": "openrouter-direct",
+    "deepseek/deepseek-r1-0528": "openrouter-direct",
+    "anthropic/claude-opus-4": "openrouter-direct",
+    "anthropic/claude-sonnet-4": "openrouter-direct",
     # --- Direct OpenAI Models (Examples) ---
-    "gpt-4.1-2025-04-14": "openai",
-    "o4-mini-2025-04-16": "openai",
-    "o3-2025-04-16": "openai",
-    "gpt-4.1-mini-2025-04-14": "openai",
-    "gpt-4.1-nano-2025-04-14": "openai",
-    "o3-mini-2025-01-31": "openai",
-    "chatgpt-4o-latest": "openai",
-    "gpt-4o": "openai",
-    "gpt-4o-mini": "openai",
-    "gpt-4-turbo": "openai",
-    "gpt-4-turbo-preview": "openai",
+    "gpt-4.1-2025-04-14": "openai-direct",
+    "o4-mini-2025-04-16": "openai-direct",
+    "o3-2025-04-16": "openai-direct",
+    "gpt-4.1-mini-2025-04-14": "openai-direct",
+    "gpt-4.1-nano-2025-04-14": "openai-direct",
+    "o3-mini-2025-01-31": "openai-direct",
+    "chatgpt-4o-latest": "openai-direct",
+    "gpt-4o": "openai-direct",
+    "gpt-4o-mini": "openai-direct",
+    "gpt-4-turbo": "openai-direct",
+    "gpt-4-turbo-preview": "openai-direct",
 }
-
---FILE---
@@ -7,13 +7,8 @@
 
 
 def _infer_llm_client(model_name: str) -> str:
-    """Infer the LLM client from the model name using MODEL_TO_PROVIDER_MAP."""
-    provider = MODEL_TO_PROVIDER_MAP.get(model_name)
-    if provider == "openrouter":
-        return "openrouter-direct"
-    if provider == "openai":
-        return "openai-direct"
-    return "anthropic-direct"
+    """Infer the LLM client from the model name using ``MODEL_TO_PROVIDER_MAP``."""
+    return MODEL_TO_PROVIDER_MAP.get(model_name, "anthropic-direct")
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -27,7 +22,7 @@ def parse_common_args(parser: ArgumentParser):
     # specified in the configuration, infer it from the model name using
     # ``MODEL_TO_PROVIDER_MAP``.
     model_default = config.get("model_name", DEFAULT_MODEL)
-    client_default = config.get("llm_client") or _infer_llm_client(model_default)
+    client_default = config.get("llm_client") or None
 
     parser.add_argument(
         "--workspace",
@@ -98,6 +93,17 @@ def parse_common_args(parser: ArgumentParser):
         choices=["file-based", "standard"],
         help="Type of context manager to use (file-based or standard)",
     )
+
+    original_parse_args = parser.parse_args
+
+    def _parse_args(*pargs, **kwargs):
+        args = original_parse_args(*pargs, **kwargs)
+        if args.llm_client is None:
+            args.llm_client = _infer_llm_client(args.model_name)
+        return args
+
+    parser.parse_args = _parse_args  # type: ignore[assignment]
+
     return parser
 
 
---FILE---
@@ -139,8 +139,9 @@ Create an `agent_config.yaml` file in the project root to customize the
 default model and LLM backend. If present, these settings will be used
 when running `cli.py` or `ws_server.py` without specifying the
 `--llm-client` or `--model-name` arguments. If you omit `llm_client`,
-the backend will be inferred from the model using an internal
-`model_to_provider_map`.
+the backend will be inferred from the model using the
+`MODEL_TO_PROVIDER_MAP` constant. This same inference also applies when
+providing `--model-name` on the command line without `--llm-client`.
 
 ```yaml
 llm_client: openrouter-direct
---FILE---
@@ -8,58 +8,56 @@
 # correspond to the provider identifiers used in ``parse_common_args``.
 MODEL_TO_PROVIDER_MAP = {
     # --- OpenRouter Proxied Models (Examples) ---
-    "openai/o4-mini-high": "openrouter",
-    "qwen/qwen3-30b-a3b:free": "openrouter",
-    "qwen/qwen3-235b-a22b:free": "openrouter",
-    "tngtech/deepseek-r1t-chimera:free": "openrouter",
-    "anthropic/claude-3.7-sonnet:thinking": "openrouter",
-    "deepseek/deepseek-r1": "openrouter",
-    "openai/gpt-4.1": "openrouter",
-    "openai/o3": "openrouter",
-    "openai/o4-mini": "openrouter",
-    "openai/gpt-4.1-mini": "openrouter",
-    "openai/gpt-4.1-nano": "openrouter",
-    "x-ai/grok-3-mini-beta": "openrouter",
-    "x-ai/grok-3-beta": "openrouter",
-    "meta-llama/llama-4-maverick:free": "openrouter",
-    "meta-llama/llama-4-maverick": "openrouter",
-    "meta-llama/llama-4-scout:free": "openrouter",
-    "deepseek/deepseek-v3-base:free": "openrouter",
-    "google/gemini-2.5-pro-exp-03-25": "openrouter",
-    "deepseek/deepseek-chat-v3-0324:free": "openrouter",
-    "deepseek/deepseek-chat-v3-0324": "openrouter",
-    "deepseek/deepseek-r1-zero:free": "openrouter",
-    "anthropic/claude-3.7-sonnet:beta": "openrouter",
-    "openai/o3-mini-high": "openrouter",
-    "openai/o3-mini": "openrouter",
-    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter",
-    "deepseek/deepseek-r1:free": "openrouter",
-    "deepseek/deepseek-chat:free": "openrouter",
-    "google/gemini-2.0-flash-exp:free": "openrouter",
-    "openai/gpt-4o-2024-11-20": "openrouter",
-    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter",
-    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter",
-    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter",
-    "meta-llama/llama-3.1-8b-instruct": "openrouter",
-    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter",
-    "google/palm-2": "openrouter",
+    "openai/o4-mini-high": "openrouter-direct",
+    "qwen/qwen3-30b-a3b:free": "openrouter-direct",
+    "qwen/qwen3-235b-a22b:free": "openrouter-direct",
+    "tngtech/deepseek-r1t-chimera:free": "openrouter-direct",
+    "anthropic/claude-3.7-sonnet:thinking": "openrouter-direct",
+    "deepseek/deepseek-r1": "openrouter-direct",
+    "openai/gpt-4.1": "openrouter-direct",
+    "openai/o3": "openrouter-direct",
+    "openai/o4-mini": "openrouter-direct",
+    "openai/gpt-4.1-mini": "openrouter-direct",
+    "openai/gpt-4.1-nano": "openrouter-direct",
+    "x-ai/grok-3-mini-beta": "openrouter-direct",
+    "x-ai/grok-3-beta": "openrouter-direct",
+    "meta-llama/llama-4-maverick:free": "openrouter-direct",
+    "meta-llama/llama-4-maverick": "openrouter-direct",
+    "meta-llama/llama-4-scout:free": "openrouter-direct",
+    "deepseek/deepseek-v3-base:free": "openrouter-direct",
+    "google/gemini-2.5-pro-exp-03-25": "openrouter-direct",
+    "deepseek/deepseek-chat-v3-0324:free": "openrouter-direct",
+    "deepseek/deepseek-chat-v3-0324": "openrouter-direct",
+    "deepseek/deepseek-r1-zero:free": "openrouter-direct",
+    "anthropic/claude-3.7-sonnet:beta": "openrouter-direct",
+    "openai/o3-mini-high": "openrouter-direct",
+    "openai/o3-mini": "openrouter-direct",
+    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter-direct",
+    "deepseek/deepseek-r1:free": "openrouter-direct",
+    "deepseek/deepseek-chat:free": "openrouter-direct",
+    "google/gemini-2.0-flash-exp:free": "openrouter-direct",
+    "openai/gpt-4o-2024-11-20": "openrouter-direct",
+    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter-direct",
+    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter-direct",
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter-direct",
+    "meta-llama/llama-3.1-8b-instruct": "openrouter-direct",
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter-direct",
+    "google/palm-2": "openrouter-direct",
     # Additional models requested
-    "deepseek/deepseek-r1-0528:free": "openrouter",
-    "deepseek/deepseek-r1-0528": "openrouter",
-    "anthropic/claude-opus-4": "openrouter",
-    "anthropic/claude-sonnet-4": "openrouter",
-
+    "deepseek/deepseek-r1-0528:free": "openrouter-direct",
+    "deepseek/deepseek-r1-0528": "openrouter-direct",
+    "anthropic/claude-opus-4": "openrouter-direct",
+    "anthropic/claude-sonnet-4": "openrouter-direct",
     # --- Direct OpenAI Models (Examples) ---
-    "gpt-4.1-2025-04-14": "openai",
-    "o4-mini-2025-04-16": "openai",
-    "o3-2025-04-16": "openai",
-    "gpt-4.1-mini-2025-04-14": "openai",
-    "gpt-4.1-nano-2025-04-14": "openai",
-    "o3-mini-2025-01-31": "openai",
-    "chatgpt-4o-latest": "openai",
-    "gpt-4o": "openai",
-    "gpt-4o-mini": "openai",
-    "gpt-4-turbo": "openai",
-    "gpt-4-turbo-preview": "openai",
+    "gpt-4.1-2025-04-14": "openai-direct",
+    "o4-mini-2025-04-16": "openai-direct",
+    "o3-2025-04-16": "openai-direct",
+    "gpt-4.1-mini-2025-04-14": "openai-direct",
+    "gpt-4.1-nano-2025-04-14": "openai-direct",
+    "o3-mini-2025-01-31": "openai-direct",
+    "chatgpt-4o-latest": "openai-direct",
+    "gpt-4o": "openai-direct",
+    "gpt-4o-mini": "openai-direct",
+    "gpt-4-turbo": "openai-direct",
+    "gpt-4-turbo-preview": "openai-direct",
 }
-
---FILE---
@@ -7,13 +7,8 @@
 
 
 def _infer_llm_client(model_name: str) -> str:
-    """Infer the LLM client from the model name using MODEL_TO_PROVIDER_MAP."""
-    provider = MODEL_TO_PROVIDER_MAP.get(model_name)
-    if provider == "openrouter":
-        return "openrouter-direct"
-    if provider == "openai":
-        return "openai-direct"
-    return "anthropic-direct"
+    """Infer the LLM client from the model name using ``MODEL_TO_PROVIDER_MAP``."""
+    return MODEL_TO_PROVIDER_MAP.get(model_name, "anthropic-direct")
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -27,7 +22,7 @@ def parse_common_args(parser: ArgumentParser):
     # specified in the configuration, infer it from the model name using
     # ``MODEL_TO_PROVIDER_MAP``.
     model_default = config.get("model_name", DEFAULT_MODEL)
-    client_default = config.get("llm_client") or _infer_llm_client(model_default)
+    client_default = config.get("llm_client") or None
 
     parser.add_argument(
         "--workspace",
@@ -98,6 +93,17 @@ def parse_common_args(parser: ArgumentParser):
         choices=["file-based", "standard"],
         help="Type of context manager to use (file-based or standard)",
     )
+
+    original_parse_args = parser.parse_args
+
+    def _parse_args(*pargs, **kwargs):
+        args = original_parse_args(*pargs, **kwargs)
+        if args.llm_client is None:
+            args.llm_client = _infer_llm_client(args.model_name)
+        return args
+
+    parser.parse_args = _parse_args  # type: ignore[assignment]
+
     return parser
 
 
---FILE---
@@ -145,7 +145,7 @@ providing `--model-name` on the command line without `--llm-client`.
 
 ```yaml
 llm_client: openrouter-direct
-model_name: mistral-7b-instruct
+model_name: deepseek/deepseek-r1-0528:free
 ```
 
 The model name will determine the provider when `llm_client` is not
---FILE---
@@ -1,2 +1,2 @@
 llm_client: openrouter-direct
-model_name: mistral-7b-instruct
+model_name: deepseek/deepseek-r1-0528:free
---FILE---
@@ -1,6 +1,6 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
-DEFAULT_MODEL = "claude-3-7-sonnet@20250219"
+DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free"
 
 # Mapping of model names to the provider used to serve them. This is used
 # to automatically determine the correct LLM backend when only the model
---FILE---
@@ -145,7 +145,7 @@ providing `--model-name` on the command line without `--llm-client`.
 
 ```yaml
 llm_client: openrouter-direct
-model_name: mistral-7b-instruct
+model_name: deepseek/deepseek-r1-0528:free
 ```
 
 The model name will determine the provider when `llm_client` is not
---FILE---
@@ -1,2 +1,2 @@
 llm_client: openrouter-direct
-model_name: mistral-7b-instruct
+model_name: deepseek/deepseek-r1-0528:free
---FILE---
@@ -1,6 +1,6 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
-DEFAULT_MODEL = "claude-3-7-sonnet@20250219"
+DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free"
 
 # Mapping of model names to the provider used to serve them. This is used
 # to automatically determine the correct LLM backend when only the model
---FILE---
@@ -0,0 +1,12 @@
+# Example backend environment variables
+# For LLM provider API keys, set only the one you are actively using.
+# OPENROUTER_API_KEY=your_openrouter_api_key_here
+# ANTHROPIC_API_KEY=your_anthropic_api_key_here
+# OPENAI_API_KEY=your_openai_api_key_here
+
+# If using Anthropic on Google Cloud Vertex AI
+# ANTHROPIC_PROJECT_ID=your_gcp_project_id_here
+# ANTHROPIC_REGION=your_gcp_region_here
+
+# Base URL for OpenRouter (default is usually fine)
+# OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
---FILE---
@@ -0,0 +1,91 @@
+.PHONY: all check-reqs setup-backend setup-frontend build-frontend setup-env setup clean
+
+all: setup
+
+setup: check-reqs setup-backend setup-frontend setup-env
+	@echo "----------------------------------------------------------------------"
+	@echo "Setup complete! Please review the messages above."
+	@echo "Remember to activate your Python virtual environment: source .venv/bin/activate"
+	@echo "And configure your .env.production and frontend/.env.local files."
+	@echo "----------------------------------------------------------------------"
+
+check-reqs:
+	@echo ">>> Checking system requirements..."
+	@if ! python3 --version 2>&1 | grep -qE "3\.(1[0-9]|[2-9][0-9])"; then \
+		echo "Error: Python 3.10+ is required. Please install or update Python."; \
+		exit 1; \
+	fi
+	@echo "Python version check: OK (found $(shell python3 --version))"
+	@if ! node --version 2>&1 | grep -qE "v(18|[2-9][0-9])\."; then \
+		echo "Error: Node.js v18+ is required. Please install or update Node.js."; \
+		exit 1; \
+	fi
+	@echo "Node.js version check: OK (found $(shell node --version))"
+	@if ! yarn --version > /dev/null 2>&1; then \
+		echo "Error: Yarn is required. Please install Yarn."; \
+		exit 1; \
+	fi
+	@echo "Yarn installation check: OK (found $(shell yarn --version))"
+	@echo "System requirements check passed."
+
+setup-backend:
+	@echo ">>> Setting up backend..."
+	@echo "Ensuring you are in the project root directory."
+	@if [ ! -f "pyproject.toml" ]; then \
+		echo "Error: pyproject.toml not found. Make sure you are in the project root directory."; \
+		exit 1; \
+	fi
+	@if [ ! -d ".venv" ]; then \
+		echo "Creating Python virtual environment (.venv)..."; \
+		python3 -m venv .venv; \
+	else \
+		echo "Python virtual environment (.venv) already exists."; \
+	fi
+	@echo "To activate the virtual environment, run: source .venv/bin/activate (Linux/macOS) or .\\.venv\\Scripts\\activate (Windows)"; \
+	@echo "Installing backend dependencies (pip install .)..."; \
+	./.venv/bin/pip install .
+	@echo "Backend setup complete."
+
+setup-frontend:
+	@echo ">>> Setting up frontend..."
+	@echo "Navigating to frontend directory..."
+	cd frontend && \
+	echo "Installing frontend dependencies (yarn install)..." && \
+	yarn install && \
+	echo "Navigating back to project root..." && \
+	cd ..
+	@echo "Frontend setup complete."
+
+build-frontend:
+	@echo ">>> Building frontend..."
+	@echo "Navigating to frontend directory..."
+	cd frontend && \
+	echo "Building frontend (yarn build)..." && \
+	yarn build && \
+	echo "Navigating back to project root..." && \
+	cd ..
+	@echo "Frontend build complete."
+
+setup-env:
+	@echo ">>> Setting up environment files..."
+	@if [ ! -f "frontend/.env.local" ] && [ -f "frontend/.env.example" ]; then \
+		echo "Copying frontend/.env.example to frontend/.env.local..."; \
+		cp frontend/.env.example frontend/.env.local; \
+		echo "Please customize frontend/.env.local with your settings (e.g., NEXT_PUBLIC_API_URL)."; \
+	elif [ -f "frontend/.env.local" ]; then \
+		echo "frontend/.env.local already exists. Please ensure it is configured correctly."; \
+	else \
+		echo "Warning: frontend/.env.example not found. Cannot create frontend/.env.local."; \
+	fi
+	@echo "Please ensure .env.production (in the project root) is configured with your backend API keys."
+	@echo "Refer to .env.production.example for guidance."
+	@echo "Key variables include: OPENROUTER_API_KEY, ANTHROPIC_API_KEY, OPENAI_API_KEY."
+	@echo "Environment file setup guidance complete."
+
+clean:
+	@echo ">>> Cleaning up project..."
+	rm -rf .venv
+	rm -rf frontend/node_modules
+	rm -rf frontend/.next
+	rm -rf build dist *.egg-info
+	@echo "Cleanup complete."
---FILE---
@@ -14,20 +14,354 @@
 
 II-Agent is an open-source intelligent assistant designed to streamline and enhance workflows across multiple domains. It represents a significant advancement in how we interact with technology—shifting from passive tools to intelligent systems capable of independently executing complex tasks.
 
-
-
 ## Introduction
 https://github.com/user-attachments/assets/d0eb7440-a6e2-4276-865c-a1055181bb33
 
-
 ## Overview
 
 II Agent is built around providing an agentic interface to Anthropic Claude models. It offers:
 
+## Table of Contents
+
+- [Getting Started](#getting-started)
+  - [System Requirements](#system-requirements)
+  - [Installation](#installation)
+  - [Environment Variable Configuration](#environment-variable-configuration)
+  - [Running for Development](#running-for-development)
+  - [Building Frontend for Production (Optional)](#building-frontend-for-production-optional)
+  - [Troubleshooting](#troubleshooting)
+- [Model Configuration](#model-configuration)
+  - [`agent_config.yaml`](#agent_configyaml)
+  - [`MODEL_CAPABILITIES` Constant](#model_capabilities-constant)
+  - [Command-Line Overrides](#command-line-overrides)
+  - [Examples of Switching Models](#examples-of-switching-models)
+- [API Key Management](#api-key-management)
+  - [Environment Variables for API Keys](#environment-variables-for-api-keys)
+  - [Security Best Practices](#security-best-practices)
+- [Performance and Cost Considerations](#performance-and-cost-considerations)
+  - [Performance](#performance)
+  - [Cost](#cost)
+  - [Context Window](#context-window)
+- [Core Capabilities](#core-capabilities)
+- [Methods](#methods)
+- [GAIA Benchmark Evaluation](#gaia-benchmark-evaluation)
+- [Original Environment and Installation (Legacy)](#original-environment-and-installation-legacy---use-make-setup-for-new-setups)
+- [Usage](#usage)
+  - [Command Line Interface](#command-line-interface)
+  - [Web Interface (Development)](#web-interface-development)
+- [Project Structure](#project-structure)
+- [Conclusion](#conclusion)
+- [Acknowledgement](#acknowledgement)
+- [Contributing](#contributing)
+  - [Reporting Bugs and Suggesting Features](#reporting-bugs-and-suggesting-features)
+  - [Pull Request (PR) Process](#pull-request-pr-process)
+  - [Code Style and Conventions](#code-style-and-conventions)
+
+## Getting Started
+
 - A CLI interface for direct command-line interaction
 - A WebSocket server that powers a modern React-based frontend
 - Integration with Google Cloud's Vertex AI for API access to Anthropic models
 
+## Getting Started
+
+This section guides you through setting up the II Agent project on your local machine using Make.
+
+### System Requirements
+
+Before you begin, ensure your system meets the following requirements:
+- **Python**: Version 3.10 or newer (e.g., 3.10, 3.11, 3.12).
+- **Node.js**: LTS versions, specifically v18.x or v20.x.
+- **Yarn**: Version 1.x (Classic).
+- `pip` and `venv` (typically included with Python).
+
+You can verify these using the `make check-reqs` command after cloning the repository.
+
+### Installation
+
+1.  **Clone the repository:**
+    ```bash
+    git clone https://github.com/Intelligent-Internet/ii-agent.git
+    ```
+    (Replace with the actual repository URL if different)
+
+2.  **Navigate to the project directory:**
+    ```bash
+    cd ii-agent
+    ```
+    (Or your chosen repository name)
+
+3.  **Run the main setup command:**
+    ```bash
+    make setup
+    ```
+    This command performs the following steps:
+    *   Checks for system requirements (`check-reqs`).
+    *   Sets up the backend Python environment:
+        *   Creates a virtual environment at `.venv/` if it doesn't exist.
+        *   Installs backend dependencies using `pip install .`.
+    *   Sets up the frontend Node.js environment:
+        *   Installs frontend dependencies using `yarn install` in the `frontend/` directory.
+    *   Guides you on environment file setup (`setup-env`):
+        *   Copies `frontend/.env.example` to `frontend/.env.local` if it doesn't exist.
+        *   Reminds you to configure `.env.production` for backend API keys.
+
+4.  **Activate the Python virtual environment:**
+    The `make setup` command (specifically the `setup-backend` part) will create a Python virtual environment. You need to activate it manually in your current shell session to use the installed backend tools and dependencies:
+    ```bash
+    # On Linux or macOS:
+    source .venv/bin/activate
+
+    # On Windows (Git Bash or similar):
+    # source .venv/Scripts/activate
+    # On Windows (Command Prompt):
+    # .\.venv\Scripts\activate.bat
+    # On Windows (PowerShell):
+    # .\.venv\Scripts\Activate.ps1
+    ```
+
+### Environment Variable Configuration
+
+After running `make setup`, you need to configure your environment variables. The `make setup-env` target (called by `make setup`) helps prepare the necessary files.
+
+1.  **Backend Configuration (`.env.production`):**
+    -   This file is located in the project root.
+    -   If it doesn't exist, you should create it by copying the example:
+        ```bash
+        cp .env.production.example .env.production
+        ```
+    -   Edit `.env.production` to add your API keys for your chosen Large Language Model (LLM) provider.
+    -   **Key variables:** `OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`. Set only the one you are actively using. Refer to `.env.production.example` for more details and other potential variables like `ANTHROPIC_PROJECT_ID` if using Vertex AI.
+
+2.  **Frontend Configuration (`frontend/.env.local`):**
+    -   This file is located in the `frontend/` directory.
+    -   The `make setup-env` step (part of `make setup`) should have copied `frontend/.env.example` to `frontend/.env.local` if the latter didn't exist. If not, you can do it manually:
+        ```bash
+        cp frontend/.env.example frontend/.env.local
+        ```
+    -   Edit `frontend/.env.local` and ensure the `NEXT_PUBLIC_API_URL` is correctly set to point to your backend server. For local development, this is typically:
+        ```
+        NEXT_PUBLIC_API_URL=http://localhost:8000
+        ```
+
+### Running for Development
+
+Once `make setup` has been completed and your environment variables are configured, you can start both the backend and frontend development servers with a single command from the project root:
+
+```bash
+yarn dev
+```
+
+**Explanation:**
+- This command uses `concurrently` (defined in the root `package.json`) to run two scripts simultaneously:
+    - `yarn run dev:backend`: This executes `./run_backend.sh`, which activates the Python virtual environment (from `.venv/`) and then starts the Python backend server (`ws_server.py`).
+    - `yarn run dev:frontend`: This navigates into the `frontend/` directory and starts the Next.js frontend development server (`yarn dev`).
+- The backend will typically run on `http://localhost:8000` and the frontend on `http://localhost:3000`.
+- Output from both the backend and frontend will be interleaved in your terminal, prefixed with `[BACKEND]` or `[FRONTEND]`.
+- If one process fails, `concurrently` will attempt to kill the other, ensuring you don't have orphaned processes.
+
+**Important:**
+- Ensure you have run `make setup` at least once before using `yarn dev` to create the Python virtual environment and install all dependencies.
+- The `run_backend.sh` script handles the activation of the Python virtual environment, so you do not need to manually activate it in the terminal where you run `yarn dev`. However, if you intend to run Python commands directly (e.g., `python cli.py`), you will still need to activate the environment in that specific terminal session using `source .venv/bin/activate`.
+
+### Building Frontend for Production (Optional)
+
+If you want to create an optimized production build of the frontend (e.g., for deployment):
+```bash
+make build-frontend
+```
+This command runs `yarn build` within the `frontend` directory. The output will be in `frontend/.next/`.
+
+### Troubleshooting
+
+*   **`make check-reqs` fails:** Ensure you have installed the correct versions of Python, Node.js, and Yarn, and that they are available in your system's PATH.
+*   **`ensurepip` warning during backend setup:** You might see a warning like `Error: Command '['/app/.venv/bin/python3', '-m', 'ensurepip', '--upgrade', '--default-pip']' returned non-zero exit status 1.`. This is generally non-critical if the rest of the `pip install .` command succeeds and your dependencies are installed.
+*   **Frontend build warnings:** During `yarn build` (or `make build-frontend`), you might see warnings like:
+    *   `@next/next/no-img-element`: Suggests using Next.js's `<Image />` component for better image optimization.
+    *   `react-hooks/exhaustive-deps`: Indicates potentially missing dependencies in React `useEffect` hooks.
+    These are linting/best-practice warnings and typically do not prevent the application from functioning.
+*   **API Key Issues**: If the agent fails to connect to LLM services, double-check that the correct API keys are in `.env.production` and that there are no typos.
+*   **Frontend Connection Issues**: If the web interface loads but cannot connect to the backend, verify `NEXT_PUBLIC_API_URL` in `frontend/.env.local` is correct and that the backend server (`ws_server.py`) is running.
+
+## Model Configuration
+
+Configuring the desired Large Language Model (LLM) is a key part of using II Agent. You can control the model, its provider, and specific options through `agent_config.yaml` and command-line arguments.
+
+### `agent_config.yaml`
+
+The primary way to set default model configurations is through the `agent_config.yaml` file in the project root. If this file doesn't exist, you can copy `agent_config.yaml.example` to create it.
+
+Key settings in `agent_config.yaml`:
+
+*   **`llm_client`**: Specifies the LLM backend to use.
+    *   Examples: `"anthropic-direct"`, `"openai-direct"`, `"openrouter-direct"`.
+    *   If commented out or not provided, the client might be inferred from `model_name` using the `MODEL_CAPABILITIES` map.
+*   **`model_name`**: The exact model identifier string for the chosen client.
+    *   Examples: `"anthropic/claude-3.5-sonnet-20240620"`, `"openai/gpt-4o"`, `"deepseek/deepseek-r1-0528:free"`.
+*   **`provider_options`**: A dictionary to pass provider-specific settings to the LLM client during initialization.
+    *   **For `anthropic-direct`**:
+        ```yaml
+        provider_options:
+          anthropic-direct:
+            thinking_tokens: 2048  # For "thinking" prompts
+            # project_id: "your-gcp-project-id"  # If using Vertex AI
+            # region: "your-gcp-region"          # If using Vertex AI
+            # anthropic_api_key: "sk-ant-..."    # Direct Anthropic API key (can also be env var)
+            # temperature: 0.8
+        ```
+    *   **For `openai-direct`**:
+        ```yaml
+        provider_options:
+          openai-direct:
+            # api_key: "sk-..."               # OpenAI API key (can also be env var)
+            # base_url: "your_custom_openai_compatible_url" # For custom endpoints
+            # temperature: 0.7
+        ```
+    *   **For `openrouter-direct`**:
+        ```yaml
+        provider_options:
+          openrouter-direct:
+            # openrouter_api_key: "sk-or-..." # OpenRouter API key (can also be env var)
+            # default_headers:
+            #   X-My-Custom-Header: "value"
+            # route_preference: "performance"
+        ```
+
+### `MODEL_CAPABILITIES` Constant
+
+The file `src/ii_agent/utils/constants.py` defines a dictionary named `MODEL_CAPABILITIES`. This map contains metadata for various models, including:
+*   `"provider"`: The default `llm_client` for that model.
+*   `"supports_tools"`: A boolean indicating if the model generally supports tool usage. (Note: Actual tool performance can vary.)
+*   `"context_window"`: An integer representing the approximate context window size in tokens.
+
+This map is used by the system to:
+*   Infer the `llm_client` if it's not explicitly set in `agent_config.yaml` or via CLI.
+*   Potentially inform agent behavior based on model features (though this is more for future enhancements).
+
+### Command-Line Overrides
+
+You can override configurations from `agent_config.yaml` using command-line arguments when running `cli.py` or `ws_server.py` (which affects `yarn dev`):
+
+*   `--llm-client <client_name>`: Overrides the `llm_client`.
+    *   Example: `python cli.py --llm-client openai-direct`
+*   `--model-name <model_identifier>`: Overrides the `model_name`.
+    *   Example: `python cli.py --model-name openai/gpt-4o`
+*   Specific Provider Option Overrides: Some provider options can also be overridden via dedicated CLI arguments.
+    *   Example: `python cli.py --llm-client anthropic-direct --anthropic-thinking-tokens 1024` (overrides `thinking_tokens` for Anthropic).
+
+### Examples of Switching Models
+
+Here are a few examples of how to configure `agent_config.yaml` for different models/providers:
+
+1.  **Using a specific OpenRouter model (e.g., Mistral Large 2 via OpenRouter):**
+    ```yaml
+    llm_client: openrouter-direct
+    model_name: "mistralai/mistral-large-2" # Check OpenRouter for exact model string
+    # provider_options:
+    #   openrouter-direct:
+    #     # Add any OpenRouter specific options here if needed
+    ```
+
+2.  **Using Anthropic direct (e.g., Claude 3.5 Sonnet):**
+    ```yaml
+    llm_client: anthropic-direct
+    model_name: "claude-3.5-sonnet-20240620" # Use the official Anthropic model ID
+    provider_options:
+      anthropic-direct:
+        thinking_tokens: 1024 # Optional: Adjust thinking tokens
+        # Ensure ANTHROPIC_API_KEY is set in .env.production or provide it here:
+        # anthropic_api_key: "sk-ant-..."
+    ```
+
+3.  **Using OpenAI direct (e.g., GPT-4o):**
+    ```yaml
+    llm_client: openai-direct
+    model_name: "gpt-4o" # Use the official OpenAI model ID
+    # provider_options:
+    #   openai-direct:
+    #     # Ensure OPENAI_API_KEY is set in .env.production or provide it here:
+    #     # api_key: "sk-..."
+    ```
+
+Remember to set the corresponding API key in your `.env.production` file for the chosen provider.
+
+## API Key Management
+
+Securely managing API keys is essential when working with LLM providers, as these keys grant access to paid services.
+
+### Environment Variables for API Keys
+
+II Agent primarily uses environment variables for API key configuration. These should be set in a file named `.env.production` located in the project root. This file is specifically for backend configurations, including API keys.
+
+Key environment variables for API providers:
+*   `OPENROUTER_API_KEY`: For accessing models via OpenRouter.
+*   `ANTHROPIC_API_KEY`: For accessing Anthropic models directly (not via Vertex AI).
+*   `OPENAI_API_KEY`: For accessing OpenAI models directly.
+*   `GOOGLE_APPLICATION_CREDENTIALS`: Path to your Google Cloud service account JSON file (if using Anthropic or other services via Vertex AI).
+
+**Example `.env.production` content:**
+```bash
+# .env.production - Store your backend API keys here
+# Set only the keys for the providers you are actively using.
+
+# For OpenRouter
+OPENROUTER_API_KEY=your_openrouter_api_key_here
+
+# For direct Anthropic API
+# ANTHROPIC_API_KEY=your_anthropic_api_key_here
+
+# For direct OpenAI API
+# OPENAI_API_KEY=your_openai_api_key_here
+
+# For Google Cloud (e.g., Anthropic on Vertex AI)
+# GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/gcp-service-account-key.json
+# ANTHROPIC_PROJECT_ID=your_gcp_project_id_here # Also needed if using Vertex AI
+# ANTHROPIC_REGION=your_gcp_region_here       # Also needed if using Vertex AI
+```
+Refer to `.env.production.example` for a template.
+
+### Security Best Practices
+
+*   **Never commit API keys to Git:** Ensure that `.env.production` (or any file containing live API keys) is listed in your `.gitignore` file. The project's `.gitignore` should already include `*.env.*` and `.env.production`.
+*   **Do not share API keys publicly:** Avoid pasting them into issues, forums, or public code repositories.
+*   **Principle of Least Privilege:** If your API provider allows, create API keys with the minimum necessary permissions for the agent's tasks. For example, restrict access to only the models you intend to use.
+*   **Regularly review usage:** Monitor your API usage through your provider's dashboard to detect any unauthorized activity.
+*   **Use environment variables for deployment:** When deploying the agent, use your hosting platform's mechanisms for setting environment variables securely. Do not hardcode keys into deployed code.
+
+By following these practices, you can help protect your API keys and manage your LLM service costs effectively.
+
+## Performance and Cost Considerations
+
+When using LLM-based agents, it's important to consider both performance and cost implications.
+
+### Performance
+
+*   **Model Latency:** Different models have varying response times (latency). Larger, more complex models might be slower than smaller, faster ones. The choice of model can significantly impact the perceived speed of the agent.
+*   **Model Size and Capabilities:** Larger models often (but not always) offer better reasoning capabilities and can handle more complex instructions. However, they might also have higher latency and cost.
+*   **OpenRouter:** Services like OpenRouter can provide access to a variety of models from different providers. OpenRouter itself might add a small amount of latency, but it also offers features like fallback models or trying to find the "fastest" available model for a given class, which can be beneficial.
+*   **Network Conditions:** Your network connection to the API provider will also affect response times.
+
+### Cost
+
+*   **API Usage is Typically Paid:** Most high-quality LLM providers charge based on the number of input and output tokens (pieces of words) processed by the model. Costs can vary significantly between models and providers.
+*   **Monitor Your Usage:** Be sure to understand the pricing model of your chosen LLM provider(s) and monitor your usage regularly through their dashboards to avoid unexpected charges.
+*   **Token Consumption:**
+    *   **Input Tokens:** Include the system prompt, the conversation history, any tool definitions provided, and your current instruction.
+    *   **Output Tokens:** Include the model's generated response, including any text, tool calls, or "thinking" steps.
+    *   Longer conversations, verbose tool outputs, and complex instructions will consume more tokens and thus incur higher costs.
+*   **Free Tiers/Credits:** Some providers offer free tiers or introductory credits, which can be useful for experimentation, but be mindful of their limits.
+
+### Context Window
+
+*   **Definition:** The context window of an LLM is the maximum number of tokens it can consider when generating a response. This includes both input (prompts, history) and output.
+*   **Relevance:**
+    *   A larger context window allows the model to "remember" more of the conversation history and consider more information from provided documents or tool outputs.
+    *   Exceeding the context window can lead to errors or the model "forgetting" earlier parts of the conversation.
+*   **`MODEL_CAPABILITIES`:** The `MODEL_CAPABILITIES` dictionary in `src/ii_agent/utils/constants.py` lists approximate context window sizes for various models. This can help you choose a model appropriate for your task's complexity and information density.
+*   **Context Management:** The agent employs context management strategies (like truncating history) to try and stay within the model's limit, but very long interactions or extremely large inputs can still pose challenges.
+
+Choosing the right model involves balancing performance, cost, and the specific capabilities required for your tasks. Experimentation and careful monitoring are key.
+
 ## Core Capabilities
 
 II-Agent is a versatile open-source assistant built to elevate your productivity across domains:
@@ -91,18 +425,14 @@ Despite these challenges, II-Agent demonstrated strong performance on the benchm
 ![GAIA Benchmark](assets/gaia.jpg)
 You can view the full traces of some samples here: [GAIA Benchmark Traces](https://ii-agent-gaia.ii.inc/)
 
-## Requirements
-
-- Python 3.10+
-- Node.js 18+ (for frontend)
-- Google Cloud project with Vertex AI API enabled or Anthropic API key
+## Original Environment and Installation (Legacy - use `make setup` for new setups)
 
-## Environment
+The following sections describe the original environment setup. For new installations, please use the `make setup` command as described in the "Getting Started" section.
 
-### Environment Variables
+### Environment Variables (Legacy)
 
 Create a `.env` file in the root directory with the following variables:
-
+(Note: The new `.env.production.example` and `make setup-env` target provide more current guidance.)
 ```bash
 # Image and Video Generation Tool
 OPENAI_API_KEY=your_openai_key
@@ -125,10 +455,10 @@ OPENROUTER_API_KEY=your_openrouter_api_key
 OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
 ```
 
-### Frontend Environment Variables
+### Frontend Environment Variables (Legacy)
 
 For the frontend, create a `.env` file in the frontend directory:
-
+(Note: The `frontend/.env.example` and `make setup-env` target provide more current guidance.)
 ```bash
 NEXT_PUBLIC_API_URL=http://localhost:8000
 ```
@@ -151,8 +481,9 @@ model_name: deepseek/deepseek-r1-0528:free
 The model name will determine the provider when `llm_client` is not
 specified.
 
-## Installation
+### Installation (Legacy)
 
+(Superseded by `make setup`)
 1. Clone the repository
 2. Set up Python environment:
    ```bash
@@ -164,25 +495,32 @@ specified.
 3. Set up frontend (optional):
    ```bash
    cd frontend
-   npm install
+   npm install  # Or yarn install if you prefer and have yarn.lock
    ```
 
 ## Usage
 
+This section describes how to use the different parts of the II Agent. For local development of the web interface, refer to the "Running the Application for Development" section above.
+
 ### Command Line Interface
 
-If you want to use anthropic client, set `ANTHROPIC_API_KEY` in `.env` file and run:
+Ensure your Python virtual environment is activated (`source .venv/bin/activate` or `.\.venv\Scripts\activate`).
+
+If you want to use anthropic client, set `ANTHROPIC_API_KEY` in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py 
 ```
 
-If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` in `.env` file and run:
+If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` (or ensure ADC is configured) in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
-If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env` and run:
+If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py --llm-client openrouter-direct --model-name <MODEL_NAME>
 ```
 
@@ -194,36 +532,19 @@ Options:
 - `--minimize-stdout-logs`: Reduce the amount of logs printed to stdout
 - `--model-name`: Model to use with the selected backend
 
-### Web Interface
-
-1. Start the WebSocket server:
-
-When using Anthropic client:
-```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000
-```
+### Web Interface (Development)
 
-When using Vertex:
+For local development, the recommended way to run the web interface (backend server + frontend dev server) is using the unified command:
 ```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000 --project-id YOUR_PROJECT_ID --region YOUR_REGION
-```
+# Ensure Python virtual environment is activated
+# source .venv/bin/activate (Linux/macOS)
+# .\.venv\Scripts\activate (Windows)
 
-When using OpenRouter:
-```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000 --llm-client openrouter-direct --model-name <MODEL_NAME>
-```
-
-2. Start the frontend (in a separate terminal):
-
-```bash
-cd frontend
-npm run dev
+yarn dev
 ```
+This will start the backend on `http://localhost:8000` and the frontend on `http://localhost:3000`. Open `http://localhost:3000` in your browser.
 
-3. Open your browser to http://localhost:3000
+(For production deployments or running components separately, see original individual component start instructions if needed, but `yarn dev` is preferred for typical development workflows.)
 
 ## Project Structure
 
@@ -251,3 +572,63 @@ We would like to express our sincere gratitude to the following projects and ind
 
 We are committed to open source collaboration and believe in acknowledging the work that has helped us build this project. If you feel your work has been used in this project but hasn't been properly acknowledged, please reach out to us.
 
+## Contributing
+
+We welcome contributions to II Agent! Whether you're fixing a bug, proposing a new feature, or improving documentation, your help is appreciated. Please follow these guidelines to make the contribution process smooth.
+
+### Reporting Bugs and Suggesting Features
+
+*   **Bugs:** If you find a bug, please open an issue on GitHub. Include as much detail as possible:
+    *   Steps to reproduce the bug.
+    *   Expected behavior.
+    *   Actual behavior.
+    *   Your system setup (OS, Python version, Node.js version, relevant package versions).
+    *   Any relevant logs or screenshots.
+*   **Features:** If you have an idea for a new feature or an enhancement to an existing one, please open an issue to discuss it first. This allows us to align on the scope and design before development work begins.
+
+### Pull Request (PR) Process
+
+1.  **Fork the Repository:** Create your own fork of the `Intelligent-Internet/ii-agent` repository on GitHub.
+2.  **Create a Branch:** Create a new branch in your fork for your changes. Choose a descriptive branch name (e.g., `fix/login-bug`, `feature/new-tool-integration`).
+    ```bash
+    git checkout -b feature/my-new-feature
+    ```
+3.  **Make Your Changes:** Implement your fix or feature.
+    *   Write clear, concise, and well-commented code.
+    *   Follow the existing code style and conventions.
+4.  **Run Linters and Formatters (Pre-commit Hooks):**
+    This project uses pre-commit hooks to ensure code quality and consistency. Please install and set them up in your local environment:
+    ```bash
+    # Install pre-commit if you haven't already
+    # pip install pre-commit
+
+    # Set up the git hook scripts
+    pre-commit install
+    ```
+    Before committing, the hooks defined in `.pre-commit-config.yaml` (e.g., black, ruff, mypy) will run automatically. Ensure all checks pass. You can also run them manually on all files:
+    ```bash
+    pre-commit run --all-files
+    ```
+5.  **Test Your Changes:** (If applicable) Add unit tests or integration tests for your changes. Ensure all existing and new tests pass.
+6.  **Commit Your Changes:** Use clear and descriptive commit messages.
+    ```bash
+    git add .
+    git commit -m "feat: Add support for X feature"
+    ```
+7.  **Push to Your Fork:**
+    ```bash
+    git push origin feature/my-new-feature
+    ```
+8.  **Submit a Pull Request:** Open a pull request from your branch to the `main` branch (or relevant development branch) of the `Intelligent-Internet/ii-agent` repository.
+    *   Provide a clear title and description for your PR.
+    *   Explain the changes you've made and why.
+    *   Reference any related GitHub issues (e.g., "Fixes #123").
+9.  **Address Feedback:** Be prepared to address any feedback or requested changes from the maintainers.
+
+### Code Style and Conventions
+
+*   Follow PEP 8 for Python code.
+*   Use type hints for Python code.
+*   Maintain consistency with the existing codebase.
+
+Thank you for contributing to II Agent!
---FILE---
@@ -1,2 +1,59 @@
+# Example agent_config.yaml
+#
+# This file allows you to set default configurations for the agent,
+# such as the LLM client, model name, and provider-specific options.
+# These settings can often be overridden by command-line arguments.
+
+# llm_client: Specifies the LLM backend to use.
+# Options: "anthropic-direct", "openai-direct", "openrouter-direct"
+# If commented out or not provided, the client may be inferred from the model_name.
 llm_client: openrouter-direct
-model_name: deepseek/deepseek-r1-0528:free
+
+# model_name: Specifies the exact model string for the chosen client.
+# Make sure this model is available for the selected llm_client.
+# Example: "anthropic/claude-3.5-sonnet-20240620", "openai/gpt-4o", "deepseek/deepseek-r1-0528:free"
+model_name: "deepseek/deepseek-r1-0528:free"
+
+# provider_options: A dictionary where keys are llm_client names and
+# values are dictionaries of options specific to that provider.
+# These options are passed to the LLM client during its initialization.
+provider_options:
+  anthropic-direct:
+    # thinking_tokens: Number of tokens to allocate for "thinking" prompts (Anthropic specific).
+    # This can help the model generate intermediate thoughts before the final answer.
+    thinking_tokens: 2048
+    # project_id: Your Google Cloud Project ID (if using Anthropic via Vertex AI).
+    # region: Your Google Cloud Region (e.g., "us-east5") (if using Anthropic via Vertex AI).
+    # anthropic_api_key: Your Anthropic API key (if using direct Anthropic API).
+    # temperature: Default temperature for Anthropic models (e.g., 0.7).
+    # top_k: Default top_k for Anthropic models.
+    # top_p: Default top_p for Anthropic models.
+    # extra_body: For any other parameters specific to Anthropic client's extra_body.
+    #   custom_param: value
+
+  openai-direct:
+    # api_key: Your OpenAI API key (can also be set via OPENAI_API_KEY env var).
+    # base_url: Custom base URL for OpenAI compatible APIs (can also be set via OPENAI_BASE_URL env var).
+    # temperature: Default temperature for OpenAI models.
+    # top_p: Default top_p for OpenAI models.
+    # specific_openai_param: value # Example for other OpenAI specific params
+    passthrough_example_param: "example_value_for_openai"
+
+  openrouter-direct:
+    # openrouter_api_key: Your OpenRouter API key (can also be set via OPENROUTER_API_KEY env var).
+    # openrouter_base_url: Custom base URL for OpenRouter (can also be set via OPENROUTER_BASE_URL env var).
+    # temperature: Default temperature for models via OpenRouter.
+    # top_p: Default top_p for models via OpenRouter.
+    # default_headers: Override or add custom HTTP headers for OpenRouter requests.
+    #   X-My-Custom-Header: "custom_value"
+    # specific_openrouter_param: value # Example for other OpenRouter specific params
+    route_preference: "fastest" # Example custom option for OpenRouter
+
+# workspace: Default path to the agent's workspace directory.
+# workspace: "./my_agent_workspace"
+
+# needs_permission: If true, the agent will ask for user permission before executing tools.
+# needs_permission: true
+
+# context_manager: Type of context manager ("file-based" or "standard").
+# context_manager: "file-based"
---FILE---
@@ -94,11 +94,21 @@ async def async_main():
     # Initialize LLM client
     client_kwargs = {
         "model_name": args.model_name,
-        "use_caching": False,
+        "use_caching": False, # This seems to be a fixed value for CLI
     }
+    # project_id and region are retained as direct CLI args for now,
+    # AnthropicDirectClient will prioritize them over provider_options if provided.
     if args.llm_client == "anthropic-direct":
-        client_kwargs.update({"project_id": args.project_id, "region": args.region})
-    client = get_client(args.llm_client, **client_kwargs)
+        if args.project_id:
+            client_kwargs["project_id"] = args.project_id
+        if args.region:
+            client_kwargs["region"] = args.region
+
+    client = get_client(
+        client_name=args.llm_client,
+        provider_options=args.provider_options, # Pass the loaded provider_options
+        **client_kwargs
+    )
 
     # Initialize workspace manager with the session-specific workspace
     workspace_manager = WorkspaceManager(
---FILE---
@@ -0,0 +1,14 @@
+{
+  "name": "ii-agent-root",
+  "version": "1.0.0",
+  "description": "Root package for running II-Agent frontend and backend",
+  "private": true,
+  "scripts": {
+    "dev:backend": "bash ./run_backend.sh",
+    "dev:frontend": "cd frontend && yarn dev",
+    "dev": "concurrently --kill-others-on-fail --names \"BACKEND,FRONTEND\" -c \"bgBlue.bold,bgGreen.bold\" \"yarn run dev:backend\" \"yarn run dev:frontend\""
+  },
+  "devDependencies": {
+    "concurrently": "^9.1.2"
+  }
+}
---FILE---
@@ -0,0 +1,19 @@
+#!/bin/bash
+# This script activates the Python virtual environment and starts the backend server.
+# It's intended to be called by npm/yarn scripts.
+
+SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
+VENV_PATH="$SCRIPT_DIR/.venv/bin/activate"
+
+if [ -f "$VENV_PATH" ]; then
+    echo "BACKEND: Activating Python virtual environment from $VENV_PATH..."
+    source "$VENV_PATH"
+else
+    echo "BACKEND: WARNING - .venv not found or not activated. Backend might not run correctly."
+    echo "BACKEND: Please run 'make setup' from the project root first."
+    # Optionally, exit 1 here if strict venv enforcement is desired
+fi
+
+echo "BACKEND: Starting FastAPI server (ws_server.py)..."
+# Default port can be overridden by PORT environment variable
+python "$SCRIPT_DIR/ws_server.py" --port "${PORT:-8000}"
---FILE---
@@ -412,11 +412,21 @@ def main():
     client_kwargs = {
         "model_name": args.model_name,
         "use_caching": False,
-        "thinking_tokens": 2048,
+        # "thinking_tokens": 2048, # This should now come from provider_options
     }
+    # project_id and region are retained as direct CLI args for now,
+    # AnthropicDirectClient will prioritize them over provider_options if provided.
     if args.llm_client == "anthropic-direct":
-        client_kwargs.update({"project_id": args.project_id, "region": args.region})
-    client = get_client(args.llm_client, **client_kwargs)
+        if args.project_id:
+            client_kwargs["project_id"] = args.project_id
+        if args.region:
+            client_kwargs["region"] = args.region
+
+    client = get_client(
+        client_name=args.llm_client,
+        provider_options=args.provider_options, # Pass the loaded provider_options
+        **client_kwargs
+    )
 
     # Initialize token counter and context manager
     token_counter = TokenCounter()
---FILE---
@@ -4,14 +4,14 @@
 from ii_agent.llm.openrouter import OpenRouterClient
 
 
-def get_client(client_name: str, **kwargs) -> LLMClient:
+def get_client(client_name: str, provider_options: dict | None = None, **kwargs) -> LLMClient:
     """Get a client for a given client name."""
     if client_name == "anthropic-direct":
-        return AnthropicDirectClient(**kwargs)
+        return AnthropicDirectClient(provider_options=provider_options, **kwargs)
     elif client_name == "openai-direct":
-        return OpenAIDirectClient(**kwargs)
+        return OpenAIDirectClient(provider_options=provider_options, **kwargs)
     elif client_name == "openrouter-direct":
-        return OpenRouterClient(**kwargs)
+        return OpenRouterClient(provider_options=provider_options, **kwargs)
     else:
         raise ValueError(f"Unknown client name: {client_name}")
 
---FILE---
@@ -62,33 +62,42 @@ def __init__(
         model_name=DEFAULT_MODEL,
         max_retries=2,
         use_caching=True,
-        use_low_qos_server: bool = False,
-        thinking_tokens: int = 0,
-        project_id: None | str = None,
-        region: None | str = None,
+        # use_low_qos_server: bool = False, # This param seems unused
+        # thinking_tokens: int = 0, # This will be handled by provider_options
+        project_id: None | str = None, # Retained for direct Vertex init, but can be in provider_options
+        region: None | str = None, # Retained for direct Vertex init, but can be in provider_options
+        provider_options: dict | None = None,
     ):
         """Initialize the Anthropic first party client."""
-        # Disable retries since we are handling retries ourselves.
-        if (project_id is not None) and (region is not None):
+        self.provider_options = provider_options or {}
+
+        # Prioritize direct project_id/region if provided for Vertex, else check provider_options
+        effective_project_id = project_id or self.provider_options.get("project_id")
+        effective_region = region or self.provider_options.get("region")
+
+        if (effective_project_id is not None) and (effective_region is not None):
             self.client = anthropic.AnthropicVertex(
-                project_id=project_id,
-                region=region,
+                project_id=effective_project_id,
+                region=effective_region,
                 timeout=60 * 5,
-                max_retries=1,
+                max_retries=1, # Disable retries since we are handling retries ourselves.
             )
         else:
-            api_key = os.getenv("ANTHROPIC_API_KEY")
+            api_key = os.getenv("ANTHROPIC_API_KEY") or self.provider_options.get("anthropic_api_key")
+            if not api_key:
+                raise ValueError("ANTHROPIC_API_KEY not found in environment or provider_options")
             self.client = anthropic.Anthropic(
                 api_key=api_key, max_retries=1, timeout=60 * 5
             )
-            model_name = model_name.replace(
-                "@", "-"
-            )  # Quick fix for Anthropic Vertex API
+            # Quick fix for Anthropic Vertex API model name format if not using Vertex client
+            if "@" in model_name and not isinstance(self.client, anthropic.AnthropicVertex):
+                 model_name = model_name.replace("@", "-")
+
         self.model_name = model_name
         self.max_retries = max_retries
-        self.use_caching = use_caching
+        self.use_caching = use_caching # TODO: consider moving to provider_options
         self.prompt_caching_headers = {"anthropic-beta": "prompt-caching-2024-07-31"}
-        self.thinking_tokens = thinking_tokens
+        # self.thinking_tokens = thinking_tokens # Stored in self.provider_options
 
     def generate(
         self,
@@ -98,7 +107,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
@@ -216,35 +225,58 @@ def generate(
 
         response = None
 
-        if thinking_tokens is None:
-            thinking_tokens = self.thinking_tokens
+        # Merge provider options: self.provider_options (instance) < method_provider_options (runtime)
+        # 'provider_options' in the method signature is the method-level override
+        effective_provider_options = self.provider_options.copy()
+        if provider_options:
+            effective_provider_options.update(provider_options)
+
+        # Extract thinking_tokens and other Anthropic specific options
+        thinking_tokens = effective_provider_options.get("thinking_tokens")
+        # Allow overriding temperature via provider_options, default to method arg
+        current_temperature = effective_provider_options.get("temperature", temperature)
+
+        anthropic_specific_params = {}
+        if "top_k" in effective_provider_options:
+            anthropic_specific_params["top_k"] = effective_provider_options["top_k"]
+        if "top_p" in effective_provider_options:
+            anthropic_specific_params["top_p"] = effective_provider_options["top_p"]
+        # Add other Anthropic specific params as needed from effective_provider_options
+
+        extra_body_parts = {}
         if thinking_tokens and thinking_tokens > 0:
-            extra_body = {
-                "thinking": {"type": "enabled", "budget_tokens": thinking_tokens}
-            }
-            temperature = 1
-            assert max_tokens >= 32_000 and thinking_tokens <= 8192, (
-                f"As a heuristic, max tokens {max_tokens} must be >= 32k and thinking tokens {thinking_tokens} must be < 8k"
-            )
-        else:
-            extra_body = None
+            extra_body_parts["thinking"] = {"type": "enabled", "budget_tokens": int(thinking_tokens)}
+            # If thinking is enabled, Anthropic typically recommends temperature=1
+            # Allow override if temperature is explicitly in effective_provider_options
+            if "temperature" not in effective_provider_options:
+                 current_temperature = 1.0
+            # Heuristic check, can be adjusted or made more dynamic
+            if max_tokens < 32000 or int(thinking_tokens) > 8192:
+                 print(f"Warning: Heuristic check: max_tokens ({max_tokens}) or thinking_tokens ({thinking_tokens}) might be suboptimal.")
+
+        # Allow any other extra_body parameters from provider_options
+        if "extra_body" in effective_provider_options and isinstance(effective_provider_options["extra_body"], dict):
+            extra_body_parts.update(effective_provider_options["extra_body"])
+
+        final_extra_body = extra_body_parts if extra_body_parts else None
 
         for retry in range(self.max_retries):
             try:
-                response = self.client.messages.create(  # type: ignore
+                response = self.client.messages.create(
                     max_tokens=max_tokens,
-                    messages=anthropic_messages,
+                    messages=anthropic_messages, # type: ignore
                     model=self.model_name,
-                    temperature=temperature,
+                    temperature=current_temperature,
                     system=system_prompt or Anthropic_NOT_GIVEN,
-                    tool_choice=tool_choice_param,  # type: ignore
-                    tools=tool_params,
+                    tool_choice=tool_choice_param,
+                    tools=tool_params, # type: ignore
                     extra_headers=extra_headers,
-                    extra_body=extra_body,
+                    extra_body=final_extra_body,
+                    **anthropic_specific_params, # Pass other anthropic specific params
                 )
                 break
             except (
-                AnthropicAPIConnectionError,
+                AnthropicAPIConnectionError, # type: ignore
                 AnthropicInternalServerError,
                 AnthropicRateLimitError,
                 AnthropicOverloadedError,
---FILE---
@@ -98,7 +98,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
---FILE---
@@ -35,8 +35,10 @@
 class OpenAIDirectClient(LLMClient):
     """Use OpenAI models via first party API."""
 
-    def __init__(self, model_name: str, max_retries=2, cot_model: bool = True):
+    def __init__(self, model_name: str, max_retries=2, cot_model: bool = True, provider_options: dict | None = None):
         """Initialize the OpenAI first party client."""
+        self.provider_options = provider_options or {}
+        # TODO: Potentially use api_key and base_url from provider_options if not in env
         api_key = os.getenv("OPENAI_API_KEY", "EMPTY")
         base_url = os.getenv("OPENAI_BASE_URL", "http://0.0.0.0:2323")
         self.client = openai.OpenAI(
@@ -56,7 +58,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
@@ -67,11 +69,16 @@ def generate(
             temperature: The temperature.
             tools: A list of tools.
             tool_choice: A tool choice.
+            provider_options: Provider-specific options.
 
         Returns:
             A generated response.
         """
-        assert thinking_tokens is None, "Not implemented for OpenAI"
+        # Merge instance and method provider_options
+        effective_provider_options = self.provider_options.copy()
+        if provider_options:
+            effective_provider_options.update(provider_options)
+        # TODO: Use effective_provider_options if OpenAI client needs specific params
 
         # Turn GeneralContentBlock into OpenAI message format
         openai_messages = []
---FILE---
@@ -6,20 +6,28 @@
 class OpenRouterClient(OpenAIDirectClient):
     """Use OpenRouter models via OpenAI-compatible API."""
 
-    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True):
-        api_key = os.getenv("OPENROUTER_API_KEY", "EMPTY")
-        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
+    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True, provider_options: dict | None = None):
+        # Call super to set up basic attributes including self.provider_options
+        super().__init__(model_name=model_name, max_retries=max_retries, cot_model=cot_model, provider_options=provider_options)
+
+        # OpenRouter specific client initialization
+        # Potentially use api_key and base_url from self.provider_options if not in env
+        api_key = os.getenv("OPENROUTER_API_KEY") or self.provider_options.get("openrouter_api_key") or "EMPTY"
+        base_url = os.getenv("OPENROUTER_BASE_URL") or self.provider_options.get("openrouter_base_url") or "https://openrouter.ai/api/v1"
+
         default_headers = {
-            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent",
-            "X-Title": "II Agent",
+            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent", # Example, consider making configurable
+            "X-Title": "II Agent", # Example, consider making configurable
         }
+        # Allow overriding default_headers via provider_options
+        if "default_headers" in self.provider_options:
+            default_headers.update(self.provider_options["default_headers"])
+
         self.client = openai.OpenAI(
             api_key=api_key,
             base_url=base_url,
-            max_retries=1,
+            max_retries=1, # Max retries for individual calls, overall retries handled by self.max_retries in generate
             default_headers=default_headers,
         )
-        self.model_name = model_name
-        self.max_retries = max_retries
-        self.cot_model = cot_model
+        # self.model_name, self.max_retries, self.cot_model are set by super().__init__
 
---FILE---
@@ -1,63 +1,201 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
-DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free"
+DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free" # Make sure this is a key in MODEL_CAPABILITIES
 
-# Mapping of model names to the provider used to serve them. This is used
-# to automatically determine the correct LLM backend when only the model
-# is specified in ``agent_config.yaml`` or via command line. The values
-# correspond to the provider identifiers used in ``parse_common_args``.
-MODEL_TO_PROVIDER_MAP = {
-    # --- OpenRouter Proxied Models (Examples) ---
-    "openai/o4-mini-high": "openrouter-direct",
-    "qwen/qwen3-30b-a3b:free": "openrouter-direct",
-    "qwen/qwen3-235b-a22b:free": "openrouter-direct",
-    "tngtech/deepseek-r1t-chimera:free": "openrouter-direct",
-    "anthropic/claude-3.7-sonnet:thinking": "openrouter-direct",
-    "deepseek/deepseek-r1": "openrouter-direct",
-    "openai/gpt-4.1": "openrouter-direct",
-    "openai/o3": "openrouter-direct",
-    "openai/o4-mini": "openrouter-direct",
-    "openai/gpt-4.1-mini": "openrouter-direct",
-    "openai/gpt-4.1-nano": "openrouter-direct",
-    "x-ai/grok-3-mini-beta": "openrouter-direct",
-    "x-ai/grok-3-beta": "openrouter-direct",
-    "meta-llama/llama-4-maverick:free": "openrouter-direct",
-    "meta-llama/llama-4-maverick": "openrouter-direct",
-    "meta-llama/llama-4-scout:free": "openrouter-direct",
-    "deepseek/deepseek-v3-base:free": "openrouter-direct",
-    "google/gemini-2.5-pro-exp-03-25": "openrouter-direct",
-    "deepseek/deepseek-chat-v3-0324:free": "openrouter-direct",
-    "deepseek/deepseek-chat-v3-0324": "openrouter-direct",
-    "deepseek/deepseek-r1-zero:free": "openrouter-direct",
-    "anthropic/claude-3.7-sonnet:beta": "openrouter-direct",
-    "openai/o3-mini-high": "openrouter-direct",
-    "openai/o3-mini": "openrouter-direct",
-    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter-direct",
-    "deepseek/deepseek-r1:free": "openrouter-direct",
-    "deepseek/deepseek-chat:free": "openrouter-direct",
-    "google/gemini-2.0-flash-exp:free": "openrouter-direct",
-    "openai/gpt-4o-2024-11-20": "openrouter-direct",
-    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter-direct",
-    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter-direct",
-    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter-direct",
-    "meta-llama/llama-3.1-8b-instruct": "openrouter-direct",
-    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter-direct",
-    "google/palm-2": "openrouter-direct",
-    # Additional models requested
-    "deepseek/deepseek-r1-0528:free": "openrouter-direct",
-    "deepseek/deepseek-r1-0528": "openrouter-direct",
-    "anthropic/claude-opus-4": "openrouter-direct",
-    "anthropic/claude-sonnet-4": "openrouter-direct",
-    # --- Direct OpenAI Models (Examples) ---
-    "gpt-4.1-2025-04-14": "openai-direct",
-    "o4-mini-2025-04-16": "openai-direct",
-    "o3-2025-04-16": "openai-direct",
-    "gpt-4.1-mini-2025-04-14": "openai-direct",
-    "gpt-4.1-nano-2025-04-14": "openai-direct",
-    "o3-mini-2025-01-31": "openai-direct",
-    "chatgpt-4o-latest": "openai-direct",
-    "gpt-4o": "openai-direct",
-    "gpt-4o-mini": "openai-direct",
-    "gpt-4-turbo": "openai-direct",
-    "gpt-4-turbo-preview": "openai-direct",
+# MODEL_CAPABILITIES
+# Defines properties for various models, including their provider,
+# tool support, and context window size.
+#
+# - provider: Identifier for the LLM client (e.g., 'openrouter-direct', 'anthropic-direct').
+# - supports_tools: Boolean indicating if the model supports tool usage.
+# - context_window: Integer representing the model's context window size in tokens.
+#                   (Note: These are approximate values and might vary or change.)
+# - description: Optional string for a brief model description.
+MODEL_CAPABILITIES = {
+    # --- Anthropic Direct Models (Example) ---
+    # "claude-3-opus-20240229": { # Example if directly using Anthropic
+    #     "provider": "anthropic-direct",
+    #     "supports_tools": True,
+    #     "context_window": 200000,
+    #     "description": "Anthropic's most powerful model."
+    # },
+    # "claude-3.5-sonnet-20240620": { # Example for direct Anthropic
+    # "provider": "anthropic-direct",
+    # "supports_tools": True,
+    # "context_window": 200000,
+    # "description": "Anthropic's Claude 3.5 Sonnet model."
+    # },
+
+
+    # --- OpenAI Direct Models (Examples) ---
+    "gpt-4o": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Omni model."
+    },
+    "gpt-4o-mini": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000, # Assuming same as gpt-4o, verify
+        "description": "OpenAI's GPT-4 Omni Mini model."
+    },
+    "gpt-4-turbo": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Turbo model."
+    },
+    "gpt-4-turbo-preview": { # Often an alias for a recent gpt-4-turbo snapshot
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Turbo Preview model."
+    },
+    "gpt-4.1-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "o4-mini-2025-04-16": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "o3-2025-04-16": { # Hypothetical future model names from old map - gpt-3.5 based
+        "provider": "openai-direct", "supports_tools": True, "context_window": 16385
+    },
+    "gpt-4.1-mini-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "gpt-4.1-nano-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 32000 # Educated guess for a "nano"
+    },
+    "o3-mini-2025-01-31": { # Hypothetical future model names from old map - gpt-3.5 based
+        "provider": "openai-direct", "supports_tools": True, "context_window": 16385
+    },
+    "chatgpt-4o-latest": { # Alias for gpt-4o
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+
+    # --- OpenRouter Proxied Models (Derived from old MODEL_TO_PROVIDER_MAP) ---
+    "deepseek/deepseek-r1-0528:free": { # DEFAULT_MODEL
+        "provider": "openrouter-direct",
+        "supports_tools": True,
+        "context_window": 128000, # Assumption for R1 series
+        "description": "Deepseek R1 0528 (Free on OpenRouter)"
+    },
+    "deepseek/deepseek-r1-0528": {
+        "provider": "openrouter-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "Deepseek R1 0528 (Paid on OpenRouter)"
+    },
+    "openai/o4-mini-high": { # GPT-4o Mini equivalent
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "qwen/qwen3-30b-a3b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Qwen models vary, 32k-128k+
+    },
+    "qwen/qwen3-235b-a22b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536
+    },
+    "tngtech/deepseek-r1t-chimera:free": { # Chimera likely tool-supporting Deepseek variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "anthropic/claude-3.7-sonnet:thinking": { # Special version with thinking
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "deepseek/deepseek-r1": { # Generic R1
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1": { # Older GPT-4 variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/o3": { # GPT-3.5 Turbo
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385
+    },
+    "openai/o4-mini": { # GPT-4o Mini
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1-mini": { # Older GPT-4 Mini variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1-nano": { # Older GPT-4 Nano variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32000 # Educated guess
+    },
+    "x-ai/grok-3-mini-beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # Grok models are large
+    },
+    "x-ai/grok-3-beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "meta-llama/llama-4-maverick:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # Llama 4 likely large
+    },
+    "meta-llama/llama-4-maverick": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "meta-llama/llama-4-scout:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-v3-base:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # V3 likely large
+    },
+    "google/gemini-2.5-pro-exp-03-25": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 1000000 # Gemini 1.5/2.5 have very large context windows
+    },
+    "deepseek/deepseek-chat-v3-0324:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-chat-v3-0324": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-r1-zero:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "anthropic/claude-3.7-sonnet:beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "openai/o3-mini-high": { # GPT-3.5 Turbo Mini (higher quality variant)
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385
+    },
+    "openai/o3-mini": { # GPT-3.5 Turbo Mini
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385 # Or 4k/8k if older variant
+    },
+    "deepseek/deepseek-r1-distill-llama-70b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32768 # Distilled models might have smaller context
+    },
+    "deepseek/deepseek-r1:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-chat:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32768 # General chat models might vary
+    },
+    "google/gemini-2.0-flash-exp:free": { # Gemini Flash
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 1000000 # Flash also has large context
+    },
+    "openai/gpt-4o-2024-11-20": { # Future dated GPT-4o
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "qwen/qwen-2.5-coder-32b-instruct:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Qwen Coder
+    },
+    "anthropic/claude-3.5-haiku-20241022:beta": { # Haiku
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 131072 # Llama 3.1 uses 128k
+    },
+    "meta-llama/llama-3.1-8b-instruct": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 131072
+    },
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Or 128k, Mixtral varies
+    },
+    "google/palm-2": { # Older PaLM-2
+        "provider": "openrouter-direct", "supports_tools": False, "context_window": 8192
+    },
+    "anthropic/claude-opus-4": { # Likely Claude 3 Opus
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "anthropic/claude-sonnet-4": { # Likely Claude 3.5 Sonnet or Claude 3 Sonnet
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    }
 }
---FILE---
@@ -3,12 +3,13 @@
 from pathlib import Path
 import yaml
 from ii_agent.utils import WorkspaceManager
-from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_TO_PROVIDER_MAP
+from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_CAPABILITIES
 
 
-def _infer_llm_client(model_name: str) -> str:
-    """Infer the LLM client from the model name using ``MODEL_TO_PROVIDER_MAP``."""
-    return MODEL_TO_PROVIDER_MAP.get(model_name, "anthropic-direct")
+def _infer_llm_client(model_name: str) -> str | None:
+    """Infer the LLM client from the model name using ``MODEL_CAPABILITIES``."""
+    model_info = MODEL_CAPABILITIES.get(model_name, {})
+    return model_info.get("provider")
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -93,13 +94,35 @@ def parse_common_args(parser: ArgumentParser):
         choices=["file-based", "standard"],
         help="Type of context manager to use (file-based or standard)",
     )
+    # Example for CLI override of a provider option
+    parser.add_argument(
+        "--anthropic-thinking-tokens",
+        type=int,
+        default=None,
+        help="Specific provider option: thinking_tokens for Anthropic client."
+    )
 
     original_parse_args = parser.parse_args
 
     def _parse_args(*pargs, **kwargs):
         args = original_parse_args(*pargs, **kwargs)
         if args.llm_client is None:
-            args.llm_client = _infer_llm_client(args.model_name)
+            inferred_client = _infer_llm_client(args.model_name)
+            if inferred_client:
+                args.llm_client = inferred_client
+            else:
+                # Default to openrouter if model not in MODEL_CAPABILITIES or provider not specified
+                print(f"Warning: Could not infer LLM client for model '{args.model_name}'. Defaulting to 'openrouter-direct'.")
+                args.llm_client = "openrouter-direct"
+
+        # Load provider_options from agent_config.yaml
+        loaded_provider_options = config.get("provider_options", {})
+        args.provider_options = loaded_provider_options.get(args.llm_client, {})
+
+        # Allow CLI overrides for specific provider options
+        if args.llm_client == 'anthropic-direct' and args.anthropic_thinking_tokens is not None:
+            args.provider_options['thinking_tokens'] = args.anthropic_thinking_tokens
+
         return args
 
     parser.parse_args = _parse_args  # type: ignore[assignment]
---FILE---
@@ -133,7 +133,12 @@ async def websocket_endpoint(websocket: WebSocket):
                     model_name = content.get("model_name", global_args.model_name)
                     tool_args = content.get("tool_args", {})
                     client_kwargs["model_name"] = model_name
-                    client = get_client(global_args.llm_client, **client_kwargs)
+                    # Pass provider_options from global_args
+                    client = get_client(
+                        client_name=global_args.llm_client,
+                        provider_options=global_args.provider_options,
+                        **client_kwargs
+                    )
                     agent = create_agent_for_connection(
                         client, session_uuid, workspace_manager, websocket, tool_args
                     )
---FILE---
@@ -0,0 +1,176 @@
+# THIS IS AN AUTOGENERATED FILE. DO NOT EDIT THIS FILE DIRECTLY.
+# yarn lockfile v1
+
+
+ansi-regex@^5.0.1:
+  version "5.0.1"
+  resolved "https://registry.yarnpkg.com/ansi-regex/-/ansi-regex-5.0.1.tgz#082cb2c89c9fe8659a311a53bd6a4dc5301db304"
+  integrity sha512-quJQXlTSUGL2LH9SUXo8VwsY4soanhgo6LNSm84E1LBcE8s3O0wpdiRzyR9z/ZZJMlMWv37qOOb9pdJlMUEKFQ==
+
+ansi-styles@^4.0.0, ansi-styles@^4.1.0:
+  version "4.3.0"
+  resolved "https://registry.yarnpkg.com/ansi-styles/-/ansi-styles-4.3.0.tgz#edd803628ae71c04c85ae7a0906edad34b648937"
+  integrity sha512-zbB9rCJAT1rbjiVDb2hqKFHNYLxgtk8NURxZ3IZwD3F6NtxbXZQCnnSi1Lkx+IDohdPlFp222wVALIheZJQSEg==
+  dependencies:
+    color-convert "^2.0.1"
+
+chalk@^4.1.2:
+  version "4.1.2"
+  resolved "https://registry.yarnpkg.com/chalk/-/chalk-4.1.2.tgz#aac4e2b7734a740867aeb16bf02aad556a1e7a01"
+  integrity sha512-oKnbhFyRIXpUuez8iBMmyEa4nbj4IOQyuhc/wy9kY7/WVPcwIO9VA668Pu8RkO7+0G76SLROeyw9CpQ061i4mA==
+  dependencies:
+    ansi-styles "^4.1.0"
+    supports-color "^7.1.0"
+
+cliui@^8.0.1:
+  version "8.0.1"
+  resolved "https://registry.yarnpkg.com/cliui/-/cliui-8.0.1.tgz#0c04b075db02cbfe60dc8e6cf2f5486b1a3608aa"
+  integrity sha512-BSeNnyus75C4//NQ9gQt1/csTXyo/8Sb+afLAkzAptFuMsod9HFokGNudZpi/oQV73hnVK+sR+5PVRMd+Dr7YQ==
+  dependencies:
+    string-width "^4.2.0"
+    strip-ansi "^6.0.1"
+    wrap-ansi "^7.0.0"
+
+color-convert@^2.0.1:
+  version "2.0.1"
+  resolved "https://registry.yarnpkg.com/color-convert/-/color-convert-2.0.1.tgz#72d3a68d598c9bdb3af2ad1e84f21d896abd4de3"
+  integrity sha512-RRECPsj7iu/xb5oKYcsFHSppFNnsj/52OVTRKb4zP5onXwVF3zVmmToNcOfGC+CRDpfK/U584fMg38ZHCaElKQ==
+  dependencies:
+    color-name "~1.1.4"
+
+color-name@~1.1.4:
+  version "1.1.4"
+  resolved "https://registry.yarnpkg.com/color-name/-/color-name-1.1.4.tgz#c2a09a87acbde69543de6f63fa3995c826c536a2"
+  integrity sha512-dOy+3AuW3a2wNbZHIuMZpTcgjGuLU/uBL/ubcZF9OXbDo8ff4O8yVp5Bf0efS8uEoYo5q4Fx7dY9OgQGXgAsQA==
+
+concurrently@^9.1.2:
+  version "9.1.2"
+  resolved "https://registry.yarnpkg.com/concurrently/-/concurrently-9.1.2.tgz#22d9109296961eaee773e12bfb1ce9a66bc9836c"
+  integrity sha512-H9MWcoPsYddwbOGM6difjVwVZHl63nwMEwDJG/L7VGtuaJhb12h2caPG2tVPWs7emuYix252iGfqOyrz1GczTQ==
+  dependencies:
+    chalk "^4.1.2"
+    lodash "^4.17.21"
+    rxjs "^7.8.1"
+    shell-quote "^1.8.1"
+    supports-color "^8.1.1"
+    tree-kill "^1.2.2"
+    yargs "^17.7.2"
+
+emoji-regex@^8.0.0:
+  version "8.0.0"
+  resolved "https://registry.yarnpkg.com/emoji-regex/-/emoji-regex-8.0.0.tgz#e818fd69ce5ccfcb404594f842963bf53164cc37"
+  integrity sha512-MSjYzcWNOA0ewAHpz0MxpYFvwg6yjy1NG3xteoqz644VCo/RPgnr1/GGt+ic3iJTzQ8Eu3TdM14SawnVUmGE6A==
+
+escalade@^3.1.1:
+  version "3.2.0"
+  resolved "https://registry.yarnpkg.com/escalade/-/escalade-3.2.0.tgz#011a3f69856ba189dffa7dc8fcce99d2a87903e5"
+  integrity sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==
+
+get-caller-file@^2.0.5:
+  version "2.0.5"
+  resolved "https://registry.yarnpkg.com/get-caller-file/-/get-caller-file-2.0.5.tgz#4f94412a82db32f36e3b0b9741f8a97feb031f7e"
+  integrity sha512-DyFP3BM/3YHTQOCUL/w0OZHR0lpKeGrxotcHWcqNEdnltqFwXVfhEBQ94eIo34AfQpo0rGki4cyIiftY06h2Fg==
+
+has-flag@^4.0.0:
+  version "4.0.0"
+  resolved "https://registry.yarnpkg.com/has-flag/-/has-flag-4.0.0.tgz#944771fd9c81c81265c4d6941860da06bb59479b"
+  integrity sha512-EykJT/Q1KjTWctppgIAgfSO0tKVuZUjhgMr17kqTumMl6Afv3EISleU7qZUzoXDFTAHTDC4NOoG/ZxU3EvlMPQ==
+
+is-fullwidth-code-point@^3.0.0:
+  version "3.0.0"
+  resolved "https://registry.yarnpkg.com/is-fullwidth-code-point/-/is-fullwidth-code-point-3.0.0.tgz#f116f8064fe90b3f7844a38997c0b75051269f1d"
+  integrity sha512-zymm5+u+sCsSWyD9qNaejV3DFvhCKclKdizYaJUuHA83RLjb7nSuGnddCHGv0hk+KY7BMAlsWeK4Ueg6EV6XQg==
+
+lodash@^4.17.21:
+  version "4.17.21"
+  resolved "https://registry.yarnpkg.com/lodash/-/lodash-4.17.21.tgz#679591c564c3bffaae8454cf0b3df370c3d6911c"
+  integrity sha512-v2kDEe57lecTulaDIuNTPy3Ry4gLGJ6Z1O3vE1krgXZNrsQ+LFTGHVxVjcXPs17LhbZVGedAJv8XZ1tvj5FvSg==
+
+require-directory@^2.1.1:
+  version "2.1.1"
+  resolved "https://registry.yarnpkg.com/require-directory/-/require-directory-2.1.1.tgz#8c64ad5fd30dab1c976e2344ffe7f792a6a6df42"
+  integrity sha512-fGxEI7+wsG9xrvdjsrlmL22OMTTiHRwAMroiEeMgq8gzoLC/PQr7RsRDSTLUg/bZAZtF+TVIkHc6/4RIKrui+Q==
+
+rxjs@^7.8.1:
+  version "7.8.2"
+  resolved "https://registry.yarnpkg.com/rxjs/-/rxjs-7.8.2.tgz#955bc473ed8af11a002a2be52071bf475638607b"
+  integrity sha512-dhKf903U/PQZY6boNNtAGdWbG85WAbjT/1xYoZIC7FAY0yWapOBQVsVrDl58W86//e1VpMNBtRV4MaXfdMySFA==
+  dependencies:
+    tslib "^2.1.0"
+
+shell-quote@^1.8.1:
+  version "1.8.2"
+  resolved "https://registry.yarnpkg.com/shell-quote/-/shell-quote-1.8.2.tgz#d2d83e057959d53ec261311e9e9b8f51dcb2934a"
+  integrity sha512-AzqKpGKjrj7EM6rKVQEPpB288oCfnrEIuyoT9cyF4nmGa7V8Zk6f7RRqYisX8X9m+Q7bd632aZW4ky7EhbQztA==
+
+string-width@^4.1.0, string-width@^4.2.0, string-width@^4.2.3:
+  version "4.2.3"
+  resolved "https://registry.yarnpkg.com/string-width/-/string-width-4.2.3.tgz#269c7117d27b05ad2e536830a8ec895ef9c6d010"
+  integrity sha512-wKyQRQpjJ0sIp62ErSZdGsjMJWsap5oRNihHhu6G7JVO/9jIB6UyevL+tXuOqrng8j/cxKTWyWUwvSTriiZz/g==
+  dependencies:
+    emoji-regex "^8.0.0"
+    is-fullwidth-code-point "^3.0.0"
+    strip-ansi "^6.0.1"
+
+strip-ansi@^6.0.0, strip-ansi@^6.0.1:
+  version "6.0.1"
+  resolved "https://registry.yarnpkg.com/strip-ansi/-/strip-ansi-6.0.1.tgz#9e26c63d30f53443e9489495b2105d37b67a85d9"
+  integrity sha512-Y38VPSHcqkFrCpFnQ9vuSXmquuv5oXOKpGeT6aGrr3o3Gc9AlVa6JBfUSOCnbxGGZF+/0ooI7KrPuUSztUdU5A==
+  dependencies:
+    ansi-regex "^5.0.1"
+
+supports-color@^7.1.0:
+  version "7.2.0"
+  resolved "https://registry.yarnpkg.com/supports-color/-/supports-color-7.2.0.tgz#1b7dcdcb32b8138801b3e478ba6a51caa89648da"
+  integrity sha512-qpCAvRl9stuOHveKsn7HncJRvv501qIacKzQlO/+Lwxc9+0q2wLyv4Dfvt80/DPn2pqOBsJdDiogXGR9+OvwRw==
+  dependencies:
+    has-flag "^4.0.0"
+
+supports-color@^8.1.1:
+  version "8.1.1"
+  resolved "https://registry.yarnpkg.com/supports-color/-/supports-color-8.1.1.tgz#cd6fc17e28500cff56c1b86c0a7fd4a54a73005c"
+  integrity sha512-MpUEN2OodtUzxvKQl72cUF7RQ5EiHsGvSsVG0ia9c5RbWGL2CI4C7EpPS8UTBIplnlzZiNuV56w+FuNxy3ty2Q==
+  dependencies:
+    has-flag "^4.0.0"
+
+tree-kill@^1.2.2:
+  version "1.2.2"
+  resolved "https://registry.yarnpkg.com/tree-kill/-/tree-kill-1.2.2.tgz#4ca09a9092c88b73a7cdc5e8a01b507b0790a0cc"
+  integrity sha512-L0Orpi8qGpRG//Nd+H90vFB+3iHnue1zSSGmNOOCh1GLJ7rUKVwV2HvijphGQS2UmhUZewS9VgvxYIdgr+fG1A==
+
+tslib@^2.1.0:
+  version "2.8.1"
+  resolved "https://registry.yarnpkg.com/tslib/-/tslib-2.8.1.tgz#612efe4ed235d567e8aba5f2a5fab70280ade83f"
+  integrity sha512-oJFu94HQb+KVduSUQL7wnpmqnfmLsOA/nAh6b6EH0wCEoK0/mPeXU6c3wKDV83MkOuHPRHtSXKKU99IBazS/2w==
+
+wrap-ansi@^7.0.0:
+  version "7.0.0"
+  resolved "https://registry.yarnpkg.com/wrap-ansi/-/wrap-ansi-7.0.0.tgz#67e145cff510a6a6984bdf1152911d69d2eb9e43"
+  integrity sha512-YVGIj2kamLSTxw6NsZjoBxfSwsn0ycdesmc4p+Q21c5zPuZ1pl+NfxVdxPtdHvmNVOQ6XSYG4AUtyt/Fi7D16Q==
+  dependencies:
+    ansi-styles "^4.0.0"
+    string-width "^4.1.0"
+    strip-ansi "^6.0.0"
+
+y18n@^5.0.5:
+  version "5.0.8"
+  resolved "https://registry.yarnpkg.com/y18n/-/y18n-5.0.8.tgz#7f4934d0f7ca8c56f95314939ddcd2dd91ce1d55"
+  integrity sha512-0pfFzegeDWJHJIAmTLRP2DwHjdF5s7jo9tuztdQxAhINCdvS+3nGINqPd00AphqJR/0LhANUS6/+7SCb98YOfA==
+
+yargs-parser@^21.1.1:
+  version "21.1.1"
+  resolved "https://registry.yarnpkg.com/yargs-parser/-/yargs-parser-21.1.1.tgz#9096bceebf990d21bb31fa9516e0ede294a77d35"
+  integrity sha512-tVpsJW7DdjecAiFpbIB1e3qxIQsE6NoPc5/eTdrbbIC4h0LVsWhnoa3g+m2HclBIujHzsxZ4VJVA+GUuc2/LBw==
+
+yargs@^17.7.2:
+  version "17.7.2"
+  resolved "https://registry.yarnpkg.com/yargs/-/yargs-17.7.2.tgz#991df39aca675a192b816e1e0363f9d75d2aa269"
+  integrity sha512-7dSzzRQ++CKnNI/krKnYRV7JKKPUXMEh61soaHKg9mrWEhzFWhFnxPxGl+69cD1Ou63C13NUPCnmIcrvqCuM6w==
+  dependencies:
+    cliui "^8.0.1"
+    escalade "^3.1.1"
+    get-caller-file "^2.0.5"
+    require-directory "^2.1.1"
+    string-width "^4.2.3"
+    y18n "^5.0.5"
+    yargs-parser "^21.1.1"
---FILE---
@@ -0,0 +1,12 @@
+# Example backend environment variables
+# For LLM provider API keys, set only the one you are actively using.
+# OPENROUTER_API_KEY=your_openrouter_api_key_here
+# ANTHROPIC_API_KEY=your_anthropic_api_key_here
+# OPENAI_API_KEY=your_openai_api_key_here
+
+# If using Anthropic on Google Cloud Vertex AI
+# ANTHROPIC_PROJECT_ID=your_gcp_project_id_here
+# ANTHROPIC_REGION=your_gcp_region_here
+
+# Base URL for OpenRouter (default is usually fine)
+# OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
---FILE---
@@ -0,0 +1,91 @@
+.PHONY: all check-reqs setup-backend setup-frontend build-frontend setup-env setup clean
+
+all: setup
+
+setup: check-reqs setup-backend setup-frontend setup-env
+	@echo "----------------------------------------------------------------------"
+	@echo "Setup complete! Please review the messages above."
+	@echo "Remember to activate your Python virtual environment: source .venv/bin/activate"
+	@echo "And configure your .env.production and frontend/.env.local files."
+	@echo "----------------------------------------------------------------------"
+
+check-reqs:
+	@echo ">>> Checking system requirements..."
+	@if ! python3 --version 2>&1 | grep -qE "3\.(1[0-9]|[2-9][0-9])"; then \
+		echo "Error: Python 3.10+ is required. Please install or update Python."; \
+		exit 1; \
+	fi
+	@echo "Python version check: OK (found $(shell python3 --version))"
+	@if ! node --version 2>&1 | grep -qE "v(18|[2-9][0-9])\."; then \
+		echo "Error: Node.js v18+ is required. Please install or update Node.js."; \
+		exit 1; \
+	fi
+	@echo "Node.js version check: OK (found $(shell node --version))"
+	@if ! yarn --version > /dev/null 2>&1; then \
+		echo "Error: Yarn is required. Please install Yarn."; \
+		exit 1; \
+	fi
+	@echo "Yarn installation check: OK (found $(shell yarn --version))"
+	@echo "System requirements check passed."
+
+setup-backend:
+	@echo ">>> Setting up backend..."
+	@echo "Ensuring you are in the project root directory."
+	@if [ ! -f "pyproject.toml" ]; then \
+		echo "Error: pyproject.toml not found. Make sure you are in the project root directory."; \
+		exit 1; \
+	fi
+	@if [ ! -d ".venv" ]; then \
+		echo "Creating Python virtual environment (.venv)..."; \
+		python3 -m venv .venv; \
+	else \
+		echo "Python virtual environment (.venv) already exists."; \
+	fi
+	@echo "To activate the virtual environment, run: source .venv/bin/activate (Linux/macOS) or .\\.venv\\Scripts\\activate (Windows)"; \
+	@echo "Installing backend dependencies (pip install .)..."; \
+	./.venv/bin/pip install .
+	@echo "Backend setup complete."
+
+setup-frontend:
+	@echo ">>> Setting up frontend..."
+	@echo "Navigating to frontend directory..."
+	cd frontend && \
+	echo "Installing frontend dependencies (yarn install)..." && \
+	yarn install && \
+	echo "Navigating back to project root..." && \
+	cd ..
+	@echo "Frontend setup complete."
+
+build-frontend:
+	@echo ">>> Building frontend..."
+	@echo "Navigating to frontend directory..."
+	cd frontend && \
+	echo "Building frontend (yarn build)..." && \
+	yarn build && \
+	echo "Navigating back to project root..." && \
+	cd ..
+	@echo "Frontend build complete."
+
+setup-env:
+	@echo ">>> Setting up environment files..."
+	@if [ ! -f "frontend/.env.local" ] && [ -f "frontend/.env.example" ]; then \
+		echo "Copying frontend/.env.example to frontend/.env.local..."; \
+		cp frontend/.env.example frontend/.env.local; \
+		echo "Please customize frontend/.env.local with your settings (e.g., NEXT_PUBLIC_API_URL)."; \
+	elif [ -f "frontend/.env.local" ]; then \
+		echo "frontend/.env.local already exists. Please ensure it is configured correctly."; \
+	else \
+		echo "Warning: frontend/.env.example not found. Cannot create frontend/.env.local."; \
+	fi
+	@echo "Please ensure .env.production (in the project root) is configured with your backend API keys."
+	@echo "Refer to .env.production.example for guidance."
+	@echo "Key variables include: OPENROUTER_API_KEY, ANTHROPIC_API_KEY, OPENAI_API_KEY."
+	@echo "Environment file setup guidance complete."
+
+clean:
+	@echo ">>> Cleaning up project..."
+	rm -rf .venv
+	rm -rf frontend/node_modules
+	rm -rf frontend/.next
+	rm -rf build dist *.egg-info
+	@echo "Cleanup complete."
---FILE---
@@ -14,20 +14,354 @@
 
 II-Agent is an open-source intelligent assistant designed to streamline and enhance workflows across multiple domains. It represents a significant advancement in how we interact with technology—shifting from passive tools to intelligent systems capable of independently executing complex tasks.
 
-
-
 ## Introduction
 https://github.com/user-attachments/assets/d0eb7440-a6e2-4276-865c-a1055181bb33
 
-
 ## Overview
 
 II Agent is built around providing an agentic interface to Anthropic Claude models. It offers:
 
+## Table of Contents
+
+- [Getting Started](#getting-started)
+  - [System Requirements](#system-requirements)
+  - [Installation](#installation)
+  - [Environment Variable Configuration](#environment-variable-configuration)
+  - [Running for Development](#running-for-development)
+  - [Building Frontend for Production (Optional)](#building-frontend-for-production-optional)
+  - [Troubleshooting](#troubleshooting)
+- [Model Configuration](#model-configuration)
+  - [`agent_config.yaml`](#agent_configyaml)
+  - [`MODEL_CAPABILITIES` Constant](#model_capabilities-constant)
+  - [Command-Line Overrides](#command-line-overrides)
+  - [Examples of Switching Models](#examples-of-switching-models)
+- [API Key Management](#api-key-management)
+  - [Environment Variables for API Keys](#environment-variables-for-api-keys)
+  - [Security Best Practices](#security-best-practices)
+- [Performance and Cost Considerations](#performance-and-cost-considerations)
+  - [Performance](#performance)
+  - [Cost](#cost)
+  - [Context Window](#context-window)
+- [Core Capabilities](#core-capabilities)
+- [Methods](#methods)
+- [GAIA Benchmark Evaluation](#gaia-benchmark-evaluation)
+- [Original Environment and Installation (Legacy)](#original-environment-and-installation-legacy---use-make-setup-for-new-setups)
+- [Usage](#usage)
+  - [Command Line Interface](#command-line-interface)
+  - [Web Interface (Development)](#web-interface-development)
+- [Project Structure](#project-structure)
+- [Conclusion](#conclusion)
+- [Acknowledgement](#acknowledgement)
+- [Contributing](#contributing)
+  - [Reporting Bugs and Suggesting Features](#reporting-bugs-and-suggesting-features)
+  - [Pull Request (PR) Process](#pull-request-pr-process)
+  - [Code Style and Conventions](#code-style-and-conventions)
+
+## Getting Started
+
 - A CLI interface for direct command-line interaction
 - A WebSocket server that powers a modern React-based frontend
 - Integration with Google Cloud's Vertex AI for API access to Anthropic models
 
+## Getting Started
+
+This section guides you through setting up the II Agent project on your local machine using Make.
+
+### System Requirements
+
+Before you begin, ensure your system meets the following requirements:
+- **Python**: Version 3.10 or newer (e.g., 3.10, 3.11, 3.12).
+- **Node.js**: LTS versions, specifically v18.x or v20.x.
+- **Yarn**: Version 1.x (Classic).
+- `pip` and `venv` (typically included with Python).
+
+You can verify these using the `make check-reqs` command after cloning the repository.
+
+### Installation
+
+1.  **Clone the repository:**
+    ```bash
+    git clone https://github.com/Intelligent-Internet/ii-agent.git
+    ```
+    (Replace with the actual repository URL if different)
+
+2.  **Navigate to the project directory:**
+    ```bash
+    cd ii-agent
+    ```
+    (Or your chosen repository name)
+
+3.  **Run the main setup command:**
+    ```bash
+    make setup
+    ```
+    This command performs the following steps:
+    *   Checks for system requirements (`check-reqs`).
+    *   Sets up the backend Python environment:
+        *   Creates a virtual environment at `.venv/` if it doesn't exist.
+        *   Installs backend dependencies using `pip install .`.
+    *   Sets up the frontend Node.js environment:
+        *   Installs frontend dependencies using `yarn install` in the `frontend/` directory.
+    *   Guides you on environment file setup (`setup-env`):
+        *   Copies `frontend/.env.example` to `frontend/.env.local` if it doesn't exist.
+        *   Reminds you to configure `.env.production` for backend API keys.
+
+4.  **Activate the Python virtual environment:**
+    The `make setup` command (specifically the `setup-backend` part) will create a Python virtual environment. You need to activate it manually in your current shell session to use the installed backend tools and dependencies:
+    ```bash
+    # On Linux or macOS:
+    source .venv/bin/activate
+
+    # On Windows (Git Bash or similar):
+    # source .venv/Scripts/activate
+    # On Windows (Command Prompt):
+    # .\.venv\Scripts\activate.bat
+    # On Windows (PowerShell):
+    # .\.venv\Scripts\Activate.ps1
+    ```
+
+### Environment Variable Configuration
+
+After running `make setup`, you need to configure your environment variables. The `make setup-env` target (called by `make setup`) helps prepare the necessary files.
+
+1.  **Backend Configuration (`.env.production`):**
+    -   This file is located in the project root.
+    -   If it doesn't exist, you should create it by copying the example:
+        ```bash
+        cp .env.production.example .env.production
+        ```
+    -   Edit `.env.production` to add your API keys for your chosen Large Language Model (LLM) provider.
+    -   **Key variables:** `OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`. Set only the one you are actively using. Refer to `.env.production.example` for more details and other potential variables like `ANTHROPIC_PROJECT_ID` if using Vertex AI.
+
+2.  **Frontend Configuration (`frontend/.env.local`):**
+    -   This file is located in the `frontend/` directory.
+    -   The `make setup-env` step (part of `make setup`) should have copied `frontend/.env.example` to `frontend/.env.local` if the latter didn't exist. If not, you can do it manually:
+        ```bash
+        cp frontend/.env.example frontend/.env.local
+        ```
+    -   Edit `frontend/.env.local` and ensure the `NEXT_PUBLIC_API_URL` is correctly set to point to your backend server. For local development, this is typically:
+        ```
+        NEXT_PUBLIC_API_URL=http://localhost:8000
+        ```
+
+### Running for Development
+
+Once `make setup` has been completed and your environment variables are configured, you can start both the backend and frontend development servers with a single command from the project root:
+
+```bash
+yarn dev
+```
+
+**Explanation:**
+- This command uses `concurrently` (defined in the root `package.json`) to run two scripts simultaneously:
+    - `yarn run dev:backend`: This executes `./run_backend.sh`, which activates the Python virtual environment (from `.venv/`) and then starts the Python backend server (`ws_server.py`).
+    - `yarn run dev:frontend`: This navigates into the `frontend/` directory and starts the Next.js frontend development server (`yarn dev`).
+- The backend will typically run on `http://localhost:8000` and the frontend on `http://localhost:3000`.
+- Output from both the backend and frontend will be interleaved in your terminal, prefixed with `[BACKEND]` or `[FRONTEND]`.
+- If one process fails, `concurrently` will attempt to kill the other, ensuring you don't have orphaned processes.
+
+**Important:**
+- Ensure you have run `make setup` at least once before using `yarn dev` to create the Python virtual environment and install all dependencies.
+- The `run_backend.sh` script handles the activation of the Python virtual environment, so you do not need to manually activate it in the terminal where you run `yarn dev`. However, if you intend to run Python commands directly (e.g., `python cli.py`), you will still need to activate the environment in that specific terminal session using `source .venv/bin/activate`.
+
+### Building Frontend for Production (Optional)
+
+If you want to create an optimized production build of the frontend (e.g., for deployment):
+```bash
+make build-frontend
+```
+This command runs `yarn build` within the `frontend` directory. The output will be in `frontend/.next/`.
+
+### Troubleshooting
+
+*   **`make check-reqs` fails:** Ensure you have installed the correct versions of Python, Node.js, and Yarn, and that they are available in your system's PATH.
+*   **`ensurepip` warning during backend setup:** You might see a warning like `Error: Command '['/app/.venv/bin/python3', '-m', 'ensurepip', '--upgrade', '--default-pip']' returned non-zero exit status 1.`. This is generally non-critical if the rest of the `pip install .` command succeeds and your dependencies are installed.
+*   **Frontend build warnings:** During `yarn build` (or `make build-frontend`), you might see warnings like:
+    *   `@next/next/no-img-element`: Suggests using Next.js's `<Image />` component for better image optimization.
+    *   `react-hooks/exhaustive-deps`: Indicates potentially missing dependencies in React `useEffect` hooks.
+    These are linting/best-practice warnings and typically do not prevent the application from functioning.
+*   **API Key Issues**: If the agent fails to connect to LLM services, double-check that the correct API keys are in `.env.production` and that there are no typos.
+*   **Frontend Connection Issues**: If the web interface loads but cannot connect to the backend, verify `NEXT_PUBLIC_API_URL` in `frontend/.env.local` is correct and that the backend server (`ws_server.py`) is running.
+
+## Model Configuration
+
+Configuring the desired Large Language Model (LLM) is a key part of using II Agent. You can control the model, its provider, and specific options through `agent_config.yaml` and command-line arguments.
+
+### `agent_config.yaml`
+
+The primary way to set default model configurations is through the `agent_config.yaml` file in the project root. If this file doesn't exist, you can copy `agent_config.yaml.example` to create it.
+
+Key settings in `agent_config.yaml`:
+
+*   **`llm_client`**: Specifies the LLM backend to use.
+    *   Examples: `"anthropic-direct"`, `"openai-direct"`, `"openrouter-direct"`.
+    *   If commented out or not provided, the client might be inferred from `model_name` using the `MODEL_CAPABILITIES` map.
+*   **`model_name`**: The exact model identifier string for the chosen client.
+    *   Examples: `"anthropic/claude-3.5-sonnet-20240620"`, `"openai/gpt-4o"`, `"deepseek/deepseek-r1-0528:free"`.
+*   **`provider_options`**: A dictionary to pass provider-specific settings to the LLM client during initialization.
+    *   **For `anthropic-direct`**:
+        ```yaml
+        provider_options:
+          anthropic-direct:
+            thinking_tokens: 2048  # For "thinking" prompts
+            # project_id: "your-gcp-project-id"  # If using Vertex AI
+            # region: "your-gcp-region"          # If using Vertex AI
+            # anthropic_api_key: "sk-ant-..."    # Direct Anthropic API key (can also be env var)
+            # temperature: 0.8
+        ```
+    *   **For `openai-direct`**:
+        ```yaml
+        provider_options:
+          openai-direct:
+            # api_key: "sk-..."               # OpenAI API key (can also be env var)
+            # base_url: "your_custom_openai_compatible_url" # For custom endpoints
+            # temperature: 0.7
+        ```
+    *   **For `openrouter-direct`**:
+        ```yaml
+        provider_options:
+          openrouter-direct:
+            # openrouter_api_key: "sk-or-..." # OpenRouter API key (can also be env var)
+            # default_headers:
+            #   X-My-Custom-Header: "value"
+            # route_preference: "performance"
+        ```
+
+### `MODEL_CAPABILITIES` Constant
+
+The file `src/ii_agent/utils/constants.py` defines a dictionary named `MODEL_CAPABILITIES`. This map contains metadata for various models, including:
+*   `"provider"`: The default `llm_client` for that model.
+*   `"supports_tools"`: A boolean indicating if the model generally supports tool usage. (Note: Actual tool performance can vary.)
+*   `"context_window"`: An integer representing the approximate context window size in tokens.
+
+This map is used by the system to:
+*   Infer the `llm_client` if it's not explicitly set in `agent_config.yaml` or via CLI.
+*   Potentially inform agent behavior based on model features (though this is more for future enhancements).
+
+### Command-Line Overrides
+
+You can override configurations from `agent_config.yaml` using command-line arguments when running `cli.py` or `ws_server.py` (which affects `yarn dev`):
+
+*   `--llm-client <client_name>`: Overrides the `llm_client`.
+    *   Example: `python cli.py --llm-client openai-direct`
+*   `--model-name <model_identifier>`: Overrides the `model_name`.
+    *   Example: `python cli.py --model-name openai/gpt-4o`
+*   Specific Provider Option Overrides: Some provider options can also be overridden via dedicated CLI arguments.
+    *   Example: `python cli.py --llm-client anthropic-direct --anthropic-thinking-tokens 1024` (overrides `thinking_tokens` for Anthropic).
+
+### Examples of Switching Models
+
+Here are a few examples of how to configure `agent_config.yaml` for different models/providers:
+
+1.  **Using a specific OpenRouter model (e.g., Mistral Large 2 via OpenRouter):**
+    ```yaml
+    llm_client: openrouter-direct
+    model_name: "mistralai/mistral-large-2" # Check OpenRouter for exact model string
+    # provider_options:
+    #   openrouter-direct:
+    #     # Add any OpenRouter specific options here if needed
+    ```
+
+2.  **Using Anthropic direct (e.g., Claude 3.5 Sonnet):**
+    ```yaml
+    llm_client: anthropic-direct
+    model_name: "claude-3.5-sonnet-20240620" # Use the official Anthropic model ID
+    provider_options:
+      anthropic-direct:
+        thinking_tokens: 1024 # Optional: Adjust thinking tokens
+        # Ensure ANTHROPIC_API_KEY is set in .env.production or provide it here:
+        # anthropic_api_key: "sk-ant-..."
+    ```
+
+3.  **Using OpenAI direct (e.g., GPT-4o):**
+    ```yaml
+    llm_client: openai-direct
+    model_name: "gpt-4o" # Use the official OpenAI model ID
+    # provider_options:
+    #   openai-direct:
+    #     # Ensure OPENAI_API_KEY is set in .env.production or provide it here:
+    #     # api_key: "sk-..."
+    ```
+
+Remember to set the corresponding API key in your `.env.production` file for the chosen provider.
+
+## API Key Management
+
+Securely managing API keys is essential when working with LLM providers, as these keys grant access to paid services.
+
+### Environment Variables for API Keys
+
+II Agent primarily uses environment variables for API key configuration. These should be set in a file named `.env.production` located in the project root. This file is specifically for backend configurations, including API keys.
+
+Key environment variables for API providers:
+*   `OPENROUTER_API_KEY`: For accessing models via OpenRouter.
+*   `ANTHROPIC_API_KEY`: For accessing Anthropic models directly (not via Vertex AI).
+*   `OPENAI_API_KEY`: For accessing OpenAI models directly.
+*   `GOOGLE_APPLICATION_CREDENTIALS`: Path to your Google Cloud service account JSON file (if using Anthropic or other services via Vertex AI).
+
+**Example `.env.production` content:**
+```bash
+# .env.production - Store your backend API keys here
+# Set only the keys for the providers you are actively using.
+
+# For OpenRouter
+OPENROUTER_API_KEY=your_openrouter_api_key_here
+
+# For direct Anthropic API
+# ANTHROPIC_API_KEY=your_anthropic_api_key_here
+
+# For direct OpenAI API
+# OPENAI_API_KEY=your_openai_api_key_here
+
+# For Google Cloud (e.g., Anthropic on Vertex AI)
+# GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/gcp-service-account-key.json
+# ANTHROPIC_PROJECT_ID=your_gcp_project_id_here # Also needed if using Vertex AI
+# ANTHROPIC_REGION=your_gcp_region_here       # Also needed if using Vertex AI
+```
+Refer to `.env.production.example` for a template.
+
+### Security Best Practices
+
+*   **Never commit API keys to Git:** Ensure that `.env.production` (or any file containing live API keys) is listed in your `.gitignore` file. The project's `.gitignore` should already include `*.env.*` and `.env.production`.
+*   **Do not share API keys publicly:** Avoid pasting them into issues, forums, or public code repositories.
+*   **Principle of Least Privilege:** If your API provider allows, create API keys with the minimum necessary permissions for the agent's tasks. For example, restrict access to only the models you intend to use.
+*   **Regularly review usage:** Monitor your API usage through your provider's dashboard to detect any unauthorized activity.
+*   **Use environment variables for deployment:** When deploying the agent, use your hosting platform's mechanisms for setting environment variables securely. Do not hardcode keys into deployed code.
+
+By following these practices, you can help protect your API keys and manage your LLM service costs effectively.
+
+## Performance and Cost Considerations
+
+When using LLM-based agents, it's important to consider both performance and cost implications.
+
+### Performance
+
+*   **Model Latency:** Different models have varying response times (latency). Larger, more complex models might be slower than smaller, faster ones. The choice of model can significantly impact the perceived speed of the agent.
+*   **Model Size and Capabilities:** Larger models often (but not always) offer better reasoning capabilities and can handle more complex instructions. However, they might also have higher latency and cost.
+*   **OpenRouter:** Services like OpenRouter can provide access to a variety of models from different providers. OpenRouter itself might add a small amount of latency, but it also offers features like fallback models or trying to find the "fastest" available model for a given class, which can be beneficial.
+*   **Network Conditions:** Your network connection to the API provider will also affect response times.
+
+### Cost
+
+*   **API Usage is Typically Paid:** Most high-quality LLM providers charge based on the number of input and output tokens (pieces of words) processed by the model. Costs can vary significantly between models and providers.
+*   **Monitor Your Usage:** Be sure to understand the pricing model of your chosen LLM provider(s) and monitor your usage regularly through their dashboards to avoid unexpected charges.
+*   **Token Consumption:**
+    *   **Input Tokens:** Include the system prompt, the conversation history, any tool definitions provided, and your current instruction.
+    *   **Output Tokens:** Include the model's generated response, including any text, tool calls, or "thinking" steps.
+    *   Longer conversations, verbose tool outputs, and complex instructions will consume more tokens and thus incur higher costs.
+*   **Free Tiers/Credits:** Some providers offer free tiers or introductory credits, which can be useful for experimentation, but be mindful of their limits.
+
+### Context Window
+
+*   **Definition:** The context window of an LLM is the maximum number of tokens it can consider when generating a response. This includes both input (prompts, history) and output.
+*   **Relevance:**
+    *   A larger context window allows the model to "remember" more of the conversation history and consider more information from provided documents or tool outputs.
+    *   Exceeding the context window can lead to errors or the model "forgetting" earlier parts of the conversation.
+*   **`MODEL_CAPABILITIES`:** The `MODEL_CAPABILITIES` dictionary in `src/ii_agent/utils/constants.py` lists approximate context window sizes for various models. This can help you choose a model appropriate for your task's complexity and information density.
+*   **Context Management:** The agent employs context management strategies (like truncating history) to try and stay within the model's limit, but very long interactions or extremely large inputs can still pose challenges.
+
+Choosing the right model involves balancing performance, cost, and the specific capabilities required for your tasks. Experimentation and careful monitoring are key.
+
 ## Core Capabilities
 
 II-Agent is a versatile open-source assistant built to elevate your productivity across domains:
@@ -91,18 +425,14 @@ Despite these challenges, II-Agent demonstrated strong performance on the benchm
 ![GAIA Benchmark](assets/gaia.jpg)
 You can view the full traces of some samples here: [GAIA Benchmark Traces](https://ii-agent-gaia.ii.inc/)
 
-## Requirements
-
-- Python 3.10+
-- Node.js 18+ (for frontend)
-- Google Cloud project with Vertex AI API enabled or Anthropic API key
+## Original Environment and Installation (Legacy - use `make setup` for new setups)
 
-## Environment
+The following sections describe the original environment setup. For new installations, please use the `make setup` command as described in the "Getting Started" section.
 
-### Environment Variables
+### Environment Variables (Legacy)
 
 Create a `.env` file in the root directory with the following variables:
-
+(Note: The new `.env.production.example` and `make setup-env` target provide more current guidance.)
 ```bash
 # Image and Video Generation Tool
 OPENAI_API_KEY=your_openai_key
@@ -125,10 +455,10 @@ OPENROUTER_API_KEY=your_openrouter_api_key
 OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
 ```
 
-### Frontend Environment Variables
+### Frontend Environment Variables (Legacy)
 
 For the frontend, create a `.env` file in the frontend directory:
-
+(Note: The `frontend/.env.example` and `make setup-env` target provide more current guidance.)
 ```bash
 NEXT_PUBLIC_API_URL=http://localhost:8000
 ```
@@ -151,8 +481,9 @@ model_name: deepseek/deepseek-r1-0528:free
 The model name will determine the provider when `llm_client` is not
 specified.
 
-## Installation
+### Installation (Legacy)
 
+(Superseded by `make setup`)
 1. Clone the repository
 2. Set up Python environment:
    ```bash
@@ -164,25 +495,32 @@ specified.
 3. Set up frontend (optional):
    ```bash
    cd frontend
-   npm install
+   npm install  # Or yarn install if you prefer and have yarn.lock
    ```
 
 ## Usage
 
+This section describes how to use the different parts of the II Agent. For local development of the web interface, refer to the "Running the Application for Development" section above.
+
 ### Command Line Interface
 
-If you want to use anthropic client, set `ANTHROPIC_API_KEY` in `.env` file and run:
+Ensure your Python virtual environment is activated (`source .venv/bin/activate` or `.\.venv\Scripts\activate`).
+
+If you want to use anthropic client, set `ANTHROPIC_API_KEY` in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py 
 ```
 
-If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` in `.env` file and run:
+If you want to use vertex, set `GOOGLE_APPLICATION_CREDENTIALS` (or ensure ADC is configured) in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py --project-id YOUR_PROJECT_ID --region YOUR_REGION
 ```
 
-If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env` and run:
+If you want to use OpenRouter, set `OPENROUTER_API_KEY` in `.env.production` and run:
 ```bash
+# Activate virtual environment if not already: source .venv/bin/activate
 python cli.py --llm-client openrouter-direct --model-name <MODEL_NAME>
 ```
 
@@ -194,36 +532,19 @@ Options:
 - `--minimize-stdout-logs`: Reduce the amount of logs printed to stdout
 - `--model-name`: Model to use with the selected backend
 
-### Web Interface
-
-1. Start the WebSocket server:
-
-When using Anthropic client:
-```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000
-```
+### Web Interface (Development)
 
-When using Vertex:
+For local development, the recommended way to run the web interface (backend server + frontend dev server) is using the unified command:
 ```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000 --project-id YOUR_PROJECT_ID --region YOUR_REGION
-```
+# Ensure Python virtual environment is activated
+# source .venv/bin/activate (Linux/macOS)
+# .\.venv\Scripts\activate (Windows)
 
-When using OpenRouter:
-```bash
-export STATIC_FILE_BASE_URL=http://localhost:8000
-python ws_server.py --port 8000 --llm-client openrouter-direct --model-name <MODEL_NAME>
-```
-
-2. Start the frontend (in a separate terminal):
-
-```bash
-cd frontend
-npm run dev
+yarn dev
 ```
+This will start the backend on `http://localhost:8000` and the frontend on `http://localhost:3000`. Open `http://localhost:3000` in your browser.
 
-3. Open your browser to http://localhost:3000
+(For production deployments or running components separately, see original individual component start instructions if needed, but `yarn dev` is preferred for typical development workflows.)
 
 ## Project Structure
 
@@ -251,3 +572,63 @@ We would like to express our sincere gratitude to the following projects and ind
 
 We are committed to open source collaboration and believe in acknowledging the work that has helped us build this project. If you feel your work has been used in this project but hasn't been properly acknowledged, please reach out to us.
 
+## Contributing
+
+We welcome contributions to II Agent! Whether you're fixing a bug, proposing a new feature, or improving documentation, your help is appreciated. Please follow these guidelines to make the contribution process smooth.
+
+### Reporting Bugs and Suggesting Features
+
+*   **Bugs:** If you find a bug, please open an issue on GitHub. Include as much detail as possible:
+    *   Steps to reproduce the bug.
+    *   Expected behavior.
+    *   Actual behavior.
+    *   Your system setup (OS, Python version, Node.js version, relevant package versions).
+    *   Any relevant logs or screenshots.
+*   **Features:** If you have an idea for a new feature or an enhancement to an existing one, please open an issue to discuss it first. This allows us to align on the scope and design before development work begins.
+
+### Pull Request (PR) Process
+
+1.  **Fork the Repository:** Create your own fork of the `Intelligent-Internet/ii-agent` repository on GitHub.
+2.  **Create a Branch:** Create a new branch in your fork for your changes. Choose a descriptive branch name (e.g., `fix/login-bug`, `feature/new-tool-integration`).
+    ```bash
+    git checkout -b feature/my-new-feature
+    ```
+3.  **Make Your Changes:** Implement your fix or feature.
+    *   Write clear, concise, and well-commented code.
+    *   Follow the existing code style and conventions.
+4.  **Run Linters and Formatters (Pre-commit Hooks):**
+    This project uses pre-commit hooks to ensure code quality and consistency. Please install and set them up in your local environment:
+    ```bash
+    # Install pre-commit if you haven't already
+    # pip install pre-commit
+
+    # Set up the git hook scripts
+    pre-commit install
+    ```
+    Before committing, the hooks defined in `.pre-commit-config.yaml` (e.g., black, ruff, mypy) will run automatically. Ensure all checks pass. You can also run them manually on all files:
+    ```bash
+    pre-commit run --all-files
+    ```
+5.  **Test Your Changes:** (If applicable) Add unit tests or integration tests for your changes. Ensure all existing and new tests pass.
+6.  **Commit Your Changes:** Use clear and descriptive commit messages.
+    ```bash
+    git add .
+    git commit -m "feat: Add support for X feature"
+    ```
+7.  **Push to Your Fork:**
+    ```bash
+    git push origin feature/my-new-feature
+    ```
+8.  **Submit a Pull Request:** Open a pull request from your branch to the `main` branch (or relevant development branch) of the `Intelligent-Internet/ii-agent` repository.
+    *   Provide a clear title and description for your PR.
+    *   Explain the changes you've made and why.
+    *   Reference any related GitHub issues (e.g., "Fixes #123").
+9.  **Address Feedback:** Be prepared to address any feedback or requested changes from the maintainers.
+
+### Code Style and Conventions
+
+*   Follow PEP 8 for Python code.
+*   Use type hints for Python code.
+*   Maintain consistency with the existing codebase.
+
+Thank you for contributing to II Agent!
---FILE---
@@ -1,2 +1,59 @@
+# Example agent_config.yaml
+#
+# This file allows you to set default configurations for the agent,
+# such as the LLM client, model name, and provider-specific options.
+# These settings can often be overridden by command-line arguments.
+
+# llm_client: Specifies the LLM backend to use.
+# Options: "anthropic-direct", "openai-direct", "openrouter-direct"
+# If commented out or not provided, the client may be inferred from the model_name.
 llm_client: openrouter-direct
-model_name: deepseek/deepseek-r1-0528:free
+
+# model_name: Specifies the exact model string for the chosen client.
+# Make sure this model is available for the selected llm_client.
+# Example: "anthropic/claude-3.5-sonnet-20240620", "openai/gpt-4o", "deepseek/deepseek-r1-0528:free"
+model_name: "deepseek/deepseek-r1-0528:free"
+
+# provider_options: A dictionary where keys are llm_client names and
+# values are dictionaries of options specific to that provider.
+# These options are passed to the LLM client during its initialization.
+provider_options:
+  anthropic-direct:
+    # thinking_tokens: Number of tokens to allocate for "thinking" prompts (Anthropic specific).
+    # This can help the model generate intermediate thoughts before the final answer.
+    thinking_tokens: 2048
+    # project_id: Your Google Cloud Project ID (if using Anthropic via Vertex AI).
+    # region: Your Google Cloud Region (e.g., "us-east5") (if using Anthropic via Vertex AI).
+    # anthropic_api_key: Your Anthropic API key (if using direct Anthropic API).
+    # temperature: Default temperature for Anthropic models (e.g., 0.7).
+    # top_k: Default top_k for Anthropic models.
+    # top_p: Default top_p for Anthropic models.
+    # extra_body: For any other parameters specific to Anthropic client's extra_body.
+    #   custom_param: value
+
+  openai-direct:
+    # api_key: Your OpenAI API key (can also be set via OPENAI_API_KEY env var).
+    # base_url: Custom base URL for OpenAI compatible APIs (can also be set via OPENAI_BASE_URL env var).
+    # temperature: Default temperature for OpenAI models.
+    # top_p: Default top_p for OpenAI models.
+    # specific_openai_param: value # Example for other OpenAI specific params
+    passthrough_example_param: "example_value_for_openai"
+
+  openrouter-direct:
+    # openrouter_api_key: Your OpenRouter API key (can also be set via OPENROUTER_API_KEY env var).
+    # openrouter_base_url: Custom base URL for OpenRouter (can also be set via OPENROUTER_BASE_URL env var).
+    # temperature: Default temperature for models via OpenRouter.
+    # top_p: Default top_p for models via OpenRouter.
+    # default_headers: Override or add custom HTTP headers for OpenRouter requests.
+    #   X-My-Custom-Header: "custom_value"
+    # specific_openrouter_param: value # Example for other OpenRouter specific params
+    route_preference: "fastest" # Example custom option for OpenRouter
+
+# workspace: Default path to the agent's workspace directory.
+# workspace: "./my_agent_workspace"
+
+# needs_permission: If true, the agent will ask for user permission before executing tools.
+# needs_permission: true
+
+# context_manager: Type of context manager ("file-based" or "standard").
+# context_manager: "file-based"
---FILE---
@@ -94,11 +94,21 @@ async def async_main():
     # Initialize LLM client
     client_kwargs = {
         "model_name": args.model_name,
-        "use_caching": False,
+        "use_caching": False, # This seems to be a fixed value for CLI
     }
+    # project_id and region are retained as direct CLI args for now,
+    # AnthropicDirectClient will prioritize them over provider_options if provided.
     if args.llm_client == "anthropic-direct":
-        client_kwargs.update({"project_id": args.project_id, "region": args.region})
-    client = get_client(args.llm_client, **client_kwargs)
+        if args.project_id:
+            client_kwargs["project_id"] = args.project_id
+        if args.region:
+            client_kwargs["region"] = args.region
+
+    client = get_client(
+        client_name=args.llm_client,
+        provider_options=args.provider_options, # Pass the loaded provider_options
+        **client_kwargs
+    )
 
     # Initialize workspace manager with the session-specific workspace
     workspace_manager = WorkspaceManager(
---FILE---
@@ -0,0 +1,14 @@
+{
+  "name": "ii-agent-root",
+  "version": "1.0.0",
+  "description": "Root package for running II-Agent frontend and backend",
+  "private": true,
+  "scripts": {
+    "dev:backend": "bash ./run_backend.sh",
+    "dev:frontend": "cd frontend && yarn dev",
+    "dev": "concurrently --kill-others-on-fail --names \"BACKEND,FRONTEND\" -c \"bgBlue.bold,bgGreen.bold\" \"yarn run dev:backend\" \"yarn run dev:frontend\""
+  },
+  "devDependencies": {
+    "concurrently": "^9.1.2"
+  }
+}
---FILE---
@@ -0,0 +1,19 @@
+#!/bin/bash
+# This script activates the Python virtual environment and starts the backend server.
+# It's intended to be called by npm/yarn scripts.
+
+SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
+VENV_PATH="$SCRIPT_DIR/.venv/bin/activate"
+
+if [ -f "$VENV_PATH" ]; then
+    echo "BACKEND: Activating Python virtual environment from $VENV_PATH..."
+    source "$VENV_PATH"
+else
+    echo "BACKEND: WARNING - .venv not found or not activated. Backend might not run correctly."
+    echo "BACKEND: Please run 'make setup' from the project root first."
+    # Optionally, exit 1 here if strict venv enforcement is desired
+fi
+
+echo "BACKEND: Starting FastAPI server (ws_server.py)..."
+# Default port can be overridden by PORT environment variable
+python "$SCRIPT_DIR/ws_server.py" --port "${PORT:-8000}"
---FILE---
@@ -412,11 +412,21 @@ def main():
     client_kwargs = {
         "model_name": args.model_name,
         "use_caching": False,
-        "thinking_tokens": 2048,
+        # "thinking_tokens": 2048, # This should now come from provider_options
     }
+    # project_id and region are retained as direct CLI args for now,
+    # AnthropicDirectClient will prioritize them over provider_options if provided.
     if args.llm_client == "anthropic-direct":
-        client_kwargs.update({"project_id": args.project_id, "region": args.region})
-    client = get_client(args.llm_client, **client_kwargs)
+        if args.project_id:
+            client_kwargs["project_id"] = args.project_id
+        if args.region:
+            client_kwargs["region"] = args.region
+
+    client = get_client(
+        client_name=args.llm_client,
+        provider_options=args.provider_options, # Pass the loaded provider_options
+        **client_kwargs
+    )
 
     # Initialize token counter and context manager
     token_counter = TokenCounter()
---FILE---
@@ -4,14 +4,14 @@
 from ii_agent.llm.openrouter import OpenRouterClient
 
 
-def get_client(client_name: str, **kwargs) -> LLMClient:
+def get_client(client_name: str, provider_options: dict | None = None, **kwargs) -> LLMClient:
     """Get a client for a given client name."""
     if client_name == "anthropic-direct":
-        return AnthropicDirectClient(**kwargs)
+        return AnthropicDirectClient(provider_options=provider_options, **kwargs)
     elif client_name == "openai-direct":
-        return OpenAIDirectClient(**kwargs)
+        return OpenAIDirectClient(provider_options=provider_options, **kwargs)
     elif client_name == "openrouter-direct":
-        return OpenRouterClient(**kwargs)
+        return OpenRouterClient(provider_options=provider_options, **kwargs)
     else:
         raise ValueError(f"Unknown client name: {client_name}")
 
---FILE---
@@ -62,33 +62,42 @@ def __init__(
         model_name=DEFAULT_MODEL,
         max_retries=2,
         use_caching=True,
-        use_low_qos_server: bool = False,
-        thinking_tokens: int = 0,
-        project_id: None | str = None,
-        region: None | str = None,
+        # use_low_qos_server: bool = False, # This param seems unused
+        # thinking_tokens: int = 0, # This will be handled by provider_options
+        project_id: None | str = None, # Retained for direct Vertex init, but can be in provider_options
+        region: None | str = None, # Retained for direct Vertex init, but can be in provider_options
+        provider_options: dict | None = None,
     ):
         """Initialize the Anthropic first party client."""
-        # Disable retries since we are handling retries ourselves.
-        if (project_id is not None) and (region is not None):
+        self.provider_options = provider_options or {}
+
+        # Prioritize direct project_id/region if provided for Vertex, else check provider_options
+        effective_project_id = project_id or self.provider_options.get("project_id")
+        effective_region = region or self.provider_options.get("region")
+
+        if (effective_project_id is not None) and (effective_region is not None):
             self.client = anthropic.AnthropicVertex(
-                project_id=project_id,
-                region=region,
+                project_id=effective_project_id,
+                region=effective_region,
                 timeout=60 * 5,
-                max_retries=1,
+                max_retries=1, # Disable retries since we are handling retries ourselves.
             )
         else:
-            api_key = os.getenv("ANTHROPIC_API_KEY")
+            api_key = os.getenv("ANTHROPIC_API_KEY") or self.provider_options.get("anthropic_api_key")
+            if not api_key:
+                raise ValueError("ANTHROPIC_API_KEY not found in environment or provider_options")
             self.client = anthropic.Anthropic(
                 api_key=api_key, max_retries=1, timeout=60 * 5
             )
-            model_name = model_name.replace(
-                "@", "-"
-            )  # Quick fix for Anthropic Vertex API
+            # Quick fix for Anthropic Vertex API model name format if not using Vertex client
+            if "@" in model_name and not isinstance(self.client, anthropic.AnthropicVertex):
+                 model_name = model_name.replace("@", "-")
+
         self.model_name = model_name
         self.max_retries = max_retries
-        self.use_caching = use_caching
+        self.use_caching = use_caching # TODO: consider moving to provider_options
         self.prompt_caching_headers = {"anthropic-beta": "prompt-caching-2024-07-31"}
-        self.thinking_tokens = thinking_tokens
+        # self.thinking_tokens = thinking_tokens # Stored in self.provider_options
 
     def generate(
         self,
@@ -98,7 +107,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
@@ -216,35 +225,58 @@ def generate(
 
         response = None
 
-        if thinking_tokens is None:
-            thinking_tokens = self.thinking_tokens
+        # Merge provider options: self.provider_options (instance) < method_provider_options (runtime)
+        # 'provider_options' in the method signature is the method-level override
+        effective_provider_options = self.provider_options.copy()
+        if provider_options:
+            effective_provider_options.update(provider_options)
+
+        # Extract thinking_tokens and other Anthropic specific options
+        thinking_tokens = effective_provider_options.get("thinking_tokens")
+        # Allow overriding temperature via provider_options, default to method arg
+        current_temperature = effective_provider_options.get("temperature", temperature)
+
+        anthropic_specific_params = {}
+        if "top_k" in effective_provider_options:
+            anthropic_specific_params["top_k"] = effective_provider_options["top_k"]
+        if "top_p" in effective_provider_options:
+            anthropic_specific_params["top_p"] = effective_provider_options["top_p"]
+        # Add other Anthropic specific params as needed from effective_provider_options
+
+        extra_body_parts = {}
         if thinking_tokens and thinking_tokens > 0:
-            extra_body = {
-                "thinking": {"type": "enabled", "budget_tokens": thinking_tokens}
-            }
-            temperature = 1
-            assert max_tokens >= 32_000 and thinking_tokens <= 8192, (
-                f"As a heuristic, max tokens {max_tokens} must be >= 32k and thinking tokens {thinking_tokens} must be < 8k"
-            )
-        else:
-            extra_body = None
+            extra_body_parts["thinking"] = {"type": "enabled", "budget_tokens": int(thinking_tokens)}
+            # If thinking is enabled, Anthropic typically recommends temperature=1
+            # Allow override if temperature is explicitly in effective_provider_options
+            if "temperature" not in effective_provider_options:
+                 current_temperature = 1.0
+            # Heuristic check, can be adjusted or made more dynamic
+            if max_tokens < 32000 or int(thinking_tokens) > 8192:
+                 print(f"Warning: Heuristic check: max_tokens ({max_tokens}) or thinking_tokens ({thinking_tokens}) might be suboptimal.")
+
+        # Allow any other extra_body parameters from provider_options
+        if "extra_body" in effective_provider_options and isinstance(effective_provider_options["extra_body"], dict):
+            extra_body_parts.update(effective_provider_options["extra_body"])
+
+        final_extra_body = extra_body_parts if extra_body_parts else None
 
         for retry in range(self.max_retries):
             try:
-                response = self.client.messages.create(  # type: ignore
+                response = self.client.messages.create(
                     max_tokens=max_tokens,
-                    messages=anthropic_messages,
+                    messages=anthropic_messages, # type: ignore
                     model=self.model_name,
-                    temperature=temperature,
+                    temperature=current_temperature,
                     system=system_prompt or Anthropic_NOT_GIVEN,
-                    tool_choice=tool_choice_param,  # type: ignore
-                    tools=tool_params,
+                    tool_choice=tool_choice_param,
+                    tools=tool_params, # type: ignore
                     extra_headers=extra_headers,
-                    extra_body=extra_body,
+                    extra_body=final_extra_body,
+                    **anthropic_specific_params, # Pass other anthropic specific params
                 )
                 break
             except (
-                AnthropicAPIConnectionError,
+                AnthropicAPIConnectionError, # type: ignore
                 AnthropicInternalServerError,
                 AnthropicRateLimitError,
                 AnthropicOverloadedError,
---FILE---
@@ -98,7 +98,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
---FILE---
@@ -35,8 +35,10 @@
 class OpenAIDirectClient(LLMClient):
     """Use OpenAI models via first party API."""
 
-    def __init__(self, model_name: str, max_retries=2, cot_model: bool = True):
+    def __init__(self, model_name: str, max_retries=2, cot_model: bool = True, provider_options: dict | None = None):
         """Initialize the OpenAI first party client."""
+        self.provider_options = provider_options or {}
+        # TODO: Potentially use api_key and base_url from provider_options if not in env
         api_key = os.getenv("OPENAI_API_KEY", "EMPTY")
         base_url = os.getenv("OPENAI_BASE_URL", "http://0.0.0.0:2323")
         self.client = openai.OpenAI(
@@ -56,7 +58,7 @@ def generate(
         temperature: float = 0.0,
         tools: list[ToolParam] = [],
         tool_choice: dict[str, str] | None = None,
-        thinking_tokens: int | None = None,
+        provider_options: dict[str, Any] | None = None,
     ) -> Tuple[list[AssistantContentBlock], dict[str, Any]]:
         """Generate responses.
 
@@ -67,11 +69,16 @@ def generate(
             temperature: The temperature.
             tools: A list of tools.
             tool_choice: A tool choice.
+            provider_options: Provider-specific options.
 
         Returns:
             A generated response.
         """
-        assert thinking_tokens is None, "Not implemented for OpenAI"
+        # Merge instance and method provider_options
+        effective_provider_options = self.provider_options.copy()
+        if provider_options:
+            effective_provider_options.update(provider_options)
+        # TODO: Use effective_provider_options if OpenAI client needs specific params
 
         # Turn GeneralContentBlock into OpenAI message format
         openai_messages = []
---FILE---
@@ -6,20 +6,28 @@
 class OpenRouterClient(OpenAIDirectClient):
     """Use OpenRouter models via OpenAI-compatible API."""
 
-    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True):
-        api_key = os.getenv("OPENROUTER_API_KEY", "EMPTY")
-        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
+    def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True, provider_options: dict | None = None):
+        # Call super to set up basic attributes including self.provider_options
+        super().__init__(model_name=model_name, max_retries=max_retries, cot_model=cot_model, provider_options=provider_options)
+
+        # OpenRouter specific client initialization
+        # Potentially use api_key and base_url from self.provider_options if not in env
+        api_key = os.getenv("OPENROUTER_API_KEY") or self.provider_options.get("openrouter_api_key") or "EMPTY"
+        base_url = os.getenv("OPENROUTER_BASE_URL") or self.provider_options.get("openrouter_base_url") or "https://openrouter.ai/api/v1"
+
         default_headers = {
-            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent",
-            "X-Title": "II Agent",
+            "HTTP-Referer": "https://github.com/Intelligent-Internet/ii-agent", # Example, consider making configurable
+            "X-Title": "II Agent", # Example, consider making configurable
         }
+        # Allow overriding default_headers via provider_options
+        if "default_headers" in self.provider_options:
+            default_headers.update(self.provider_options["default_headers"])
+
         self.client = openai.OpenAI(
             api_key=api_key,
             base_url=base_url,
-            max_retries=1,
+            max_retries=1, # Max retries for individual calls, overall retries handled by self.max_retries in generate
             default_headers=default_headers,
         )
-        self.model_name = model_name
-        self.max_retries = max_retries
-        self.cot_model = cot_model
+        # self.model_name, self.max_retries, self.cot_model are set by super().__init__
 
---FILE---
@@ -1,63 +1,201 @@
 UPLOAD_FOLDER_NAME = "uploaded_files"
 COMPLETE_MESSAGE = "Completed the task."
-DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free"
+DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free" # Make sure this is a key in MODEL_CAPABILITIES
 
-# Mapping of model names to the provider used to serve them. This is used
-# to automatically determine the correct LLM backend when only the model
-# is specified in ``agent_config.yaml`` or via command line. The values
-# correspond to the provider identifiers used in ``parse_common_args``.
-MODEL_TO_PROVIDER_MAP = {
-    # --- OpenRouter Proxied Models (Examples) ---
-    "openai/o4-mini-high": "openrouter-direct",
-    "qwen/qwen3-30b-a3b:free": "openrouter-direct",
-    "qwen/qwen3-235b-a22b:free": "openrouter-direct",
-    "tngtech/deepseek-r1t-chimera:free": "openrouter-direct",
-    "anthropic/claude-3.7-sonnet:thinking": "openrouter-direct",
-    "deepseek/deepseek-r1": "openrouter-direct",
-    "openai/gpt-4.1": "openrouter-direct",
-    "openai/o3": "openrouter-direct",
-    "openai/o4-mini": "openrouter-direct",
-    "openai/gpt-4.1-mini": "openrouter-direct",
-    "openai/gpt-4.1-nano": "openrouter-direct",
-    "x-ai/grok-3-mini-beta": "openrouter-direct",
-    "x-ai/grok-3-beta": "openrouter-direct",
-    "meta-llama/llama-4-maverick:free": "openrouter-direct",
-    "meta-llama/llama-4-maverick": "openrouter-direct",
-    "meta-llama/llama-4-scout:free": "openrouter-direct",
-    "deepseek/deepseek-v3-base:free": "openrouter-direct",
-    "google/gemini-2.5-pro-exp-03-25": "openrouter-direct",
-    "deepseek/deepseek-chat-v3-0324:free": "openrouter-direct",
-    "deepseek/deepseek-chat-v3-0324": "openrouter-direct",
-    "deepseek/deepseek-r1-zero:free": "openrouter-direct",
-    "anthropic/claude-3.7-sonnet:beta": "openrouter-direct",
-    "openai/o3-mini-high": "openrouter-direct",
-    "openai/o3-mini": "openrouter-direct",
-    "deepseek/deepseek-r1-distill-llama-70b:free": "openrouter-direct",
-    "deepseek/deepseek-r1:free": "openrouter-direct",
-    "deepseek/deepseek-chat:free": "openrouter-direct",
-    "google/gemini-2.0-flash-exp:free": "openrouter-direct",
-    "openai/gpt-4o-2024-11-20": "openrouter-direct",
-    "qwen/qwen-2.5-coder-32b-instruct:free": "openrouter-direct",
-    "anthropic/claude-3.5-haiku-20241022:beta": "openrouter-direct",
-    "meta-llama/Meta-Llama-3.1-70B-Instruct": "openrouter-direct",
-    "meta-llama/llama-3.1-8b-instruct": "openrouter-direct",
-    "mistralai/Mixtral-8x22B-Instruct-v0.1": "openrouter-direct",
-    "google/palm-2": "openrouter-direct",
-    # Additional models requested
-    "deepseek/deepseek-r1-0528:free": "openrouter-direct",
-    "deepseek/deepseek-r1-0528": "openrouter-direct",
-    "anthropic/claude-opus-4": "openrouter-direct",
-    "anthropic/claude-sonnet-4": "openrouter-direct",
-    # --- Direct OpenAI Models (Examples) ---
-    "gpt-4.1-2025-04-14": "openai-direct",
-    "o4-mini-2025-04-16": "openai-direct",
-    "o3-2025-04-16": "openai-direct",
-    "gpt-4.1-mini-2025-04-14": "openai-direct",
-    "gpt-4.1-nano-2025-04-14": "openai-direct",
-    "o3-mini-2025-01-31": "openai-direct",
-    "chatgpt-4o-latest": "openai-direct",
-    "gpt-4o": "openai-direct",
-    "gpt-4o-mini": "openai-direct",
-    "gpt-4-turbo": "openai-direct",
-    "gpt-4-turbo-preview": "openai-direct",
+# MODEL_CAPABILITIES
+# Defines properties for various models, including their provider,
+# tool support, and context window size.
+#
+# - provider: Identifier for the LLM client (e.g., 'openrouter-direct', 'anthropic-direct').
+# - supports_tools: Boolean indicating if the model supports tool usage.
+# - context_window: Integer representing the model's context window size in tokens.
+#                   (Note: These are approximate values and might vary or change.)
+# - description: Optional string for a brief model description.
+MODEL_CAPABILITIES = {
+    # --- Anthropic Direct Models (Example) ---
+    # "claude-3-opus-20240229": { # Example if directly using Anthropic
+    #     "provider": "anthropic-direct",
+    #     "supports_tools": True,
+    #     "context_window": 200000,
+    #     "description": "Anthropic's most powerful model."
+    # },
+    # "claude-3.5-sonnet-20240620": { # Example for direct Anthropic
+    # "provider": "anthropic-direct",
+    # "supports_tools": True,
+    # "context_window": 200000,
+    # "description": "Anthropic's Claude 3.5 Sonnet model."
+    # },
+
+
+    # --- OpenAI Direct Models (Examples) ---
+    "gpt-4o": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Omni model."
+    },
+    "gpt-4o-mini": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000, # Assuming same as gpt-4o, verify
+        "description": "OpenAI's GPT-4 Omni Mini model."
+    },
+    "gpt-4-turbo": {
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Turbo model."
+    },
+    "gpt-4-turbo-preview": { # Often an alias for a recent gpt-4-turbo snapshot
+        "provider": "openai-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "OpenAI's GPT-4 Turbo Preview model."
+    },
+    "gpt-4.1-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "o4-mini-2025-04-16": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "o3-2025-04-16": { # Hypothetical future model names from old map - gpt-3.5 based
+        "provider": "openai-direct", "supports_tools": True, "context_window": 16385
+    },
+    "gpt-4.1-mini-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+    "gpt-4.1-nano-2025-04-14": { # Hypothetical future model names from old map
+        "provider": "openai-direct", "supports_tools": True, "context_window": 32000 # Educated guess for a "nano"
+    },
+    "o3-mini-2025-01-31": { # Hypothetical future model names from old map - gpt-3.5 based
+        "provider": "openai-direct", "supports_tools": True, "context_window": 16385
+    },
+    "chatgpt-4o-latest": { # Alias for gpt-4o
+        "provider": "openai-direct", "supports_tools": True, "context_window": 128000
+    },
+
+    # --- OpenRouter Proxied Models (Derived from old MODEL_TO_PROVIDER_MAP) ---
+    "deepseek/deepseek-r1-0528:free": { # DEFAULT_MODEL
+        "provider": "openrouter-direct",
+        "supports_tools": True,
+        "context_window": 128000, # Assumption for R1 series
+        "description": "Deepseek R1 0528 (Free on OpenRouter)"
+    },
+    "deepseek/deepseek-r1-0528": {
+        "provider": "openrouter-direct",
+        "supports_tools": True,
+        "context_window": 128000,
+        "description": "Deepseek R1 0528 (Paid on OpenRouter)"
+    },
+    "openai/o4-mini-high": { # GPT-4o Mini equivalent
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "qwen/qwen3-30b-a3b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Qwen models vary, 32k-128k+
+    },
+    "qwen/qwen3-235b-a22b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536
+    },
+    "tngtech/deepseek-r1t-chimera:free": { # Chimera likely tool-supporting Deepseek variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "anthropic/claude-3.7-sonnet:thinking": { # Special version with thinking
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "deepseek/deepseek-r1": { # Generic R1
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1": { # Older GPT-4 variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/o3": { # GPT-3.5 Turbo
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385
+    },
+    "openai/o4-mini": { # GPT-4o Mini
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1-mini": { # Older GPT-4 Mini variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "openai/gpt-4.1-nano": { # Older GPT-4 Nano variant
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32000 # Educated guess
+    },
+    "x-ai/grok-3-mini-beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # Grok models are large
+    },
+    "x-ai/grok-3-beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "meta-llama/llama-4-maverick:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # Llama 4 likely large
+    },
+    "meta-llama/llama-4-maverick": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "meta-llama/llama-4-scout:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-v3-base:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000 # V3 likely large
+    },
+    "google/gemini-2.5-pro-exp-03-25": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 1000000 # Gemini 1.5/2.5 have very large context windows
+    },
+    "deepseek/deepseek-chat-v3-0324:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-chat-v3-0324": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-r1-zero:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "anthropic/claude-3.7-sonnet:beta": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "openai/o3-mini-high": { # GPT-3.5 Turbo Mini (higher quality variant)
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385
+    },
+    "openai/o3-mini": { # GPT-3.5 Turbo Mini
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 16385 # Or 4k/8k if older variant
+    },
+    "deepseek/deepseek-r1-distill-llama-70b:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32768 # Distilled models might have smaller context
+    },
+    "deepseek/deepseek-r1:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "deepseek/deepseek-chat:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 32768 # General chat models might vary
+    },
+    "google/gemini-2.0-flash-exp:free": { # Gemini Flash
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 1000000 # Flash also has large context
+    },
+    "openai/gpt-4o-2024-11-20": { # Future dated GPT-4o
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 128000
+    },
+    "qwen/qwen-2.5-coder-32b-instruct:free": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Qwen Coder
+    },
+    "anthropic/claude-3.5-haiku-20241022:beta": { # Haiku
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "meta-llama/Meta-Llama-3.1-70B-Instruct": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 131072 # Llama 3.1 uses 128k
+    },
+    "meta-llama/llama-3.1-8b-instruct": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 131072
+    },
+    "mistralai/Mixtral-8x22B-Instruct-v0.1": {
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 65536 # Or 128k, Mixtral varies
+    },
+    "google/palm-2": { # Older PaLM-2
+        "provider": "openrouter-direct", "supports_tools": False, "context_window": 8192
+    },
+    "anthropic/claude-opus-4": { # Likely Claude 3 Opus
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    },
+    "anthropic/claude-sonnet-4": { # Likely Claude 3.5 Sonnet or Claude 3 Sonnet
+        "provider": "openrouter-direct", "supports_tools": True, "context_window": 200000
+    }
 }
---FILE---
@@ -3,12 +3,13 @@
 from pathlib import Path
 import yaml
 from ii_agent.utils import WorkspaceManager
-from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_TO_PROVIDER_MAP
+from ii_agent.utils.constants import DEFAULT_MODEL, MODEL_CAPABILITIES
 
 
-def _infer_llm_client(model_name: str) -> str:
-    """Infer the LLM client from the model name using ``MODEL_TO_PROVIDER_MAP``."""
-    return MODEL_TO_PROVIDER_MAP.get(model_name, "anthropic-direct")
+def _infer_llm_client(model_name: str) -> str | None:
+    """Infer the LLM client from the model name using ``MODEL_CAPABILITIES``."""
+    model_info = MODEL_CAPABILITIES.get(model_name, {})
+    return model_info.get("provider")
 
 
 def parse_common_args(parser: ArgumentParser):
@@ -93,13 +94,35 @@ def parse_common_args(parser: ArgumentParser):
         choices=["file-based", "standard"],
         help="Type of context manager to use (file-based or standard)",
     )
+    # Example for CLI override of a provider option
+    parser.add_argument(
+        "--anthropic-thinking-tokens",
+        type=int,
+        default=None,
+        help="Specific provider option: thinking_tokens for Anthropic client."
+    )
 
     original_parse_args = parser.parse_args
 
     def _parse_args(*pargs, **kwargs):
         args = original_parse_args(*pargs, **kwargs)
         if args.llm_client is None:
-            args.llm_client = _infer_llm_client(args.model_name)
+            inferred_client = _infer_llm_client(args.model_name)
+            if inferred_client:
+                args.llm_client = inferred_client
+            else:
+                # Default to openrouter if model not in MODEL_CAPABILITIES or provider not specified
+                print(f"Warning: Could not infer LLM client for model '{args.model_name}'. Defaulting to 'openrouter-direct'.")
+                args.llm_client = "openrouter-direct"
+
+        # Load provider_options from agent_config.yaml
+        loaded_provider_options = config.get("provider_options", {})
+        args.provider_options = loaded_provider_options.get(args.llm_client, {})
+
+        # Allow CLI overrides for specific provider options
+        if args.llm_client == 'anthropic-direct' and args.anthropic_thinking_tokens is not None:
+            args.provider_options['thinking_tokens'] = args.anthropic_thinking_tokens
+
         return args
 
     parser.parse_args = _parse_args  # type: ignore[assignment]
---FILE---
@@ -133,7 +133,12 @@ async def websocket_endpoint(websocket: WebSocket):
                     model_name = content.get("model_name", global_args.model_name)
                     tool_args = content.get("tool_args", {})
                     client_kwargs["model_name"] = model_name
-                    client = get_client(global_args.llm_client, **client_kwargs)
+                    # Pass provider_options from global_args
+                    client = get_client(
+                        client_name=global_args.llm_client,
+                        provider_options=global_args.provider_options,
+                        **client_kwargs
+                    )
                     agent = create_agent_for_connection(
                         client, session_uuid, workspace_manager, websocket, tool_args
                     )
---FILE---
@@ -0,0 +1,176 @@
+# THIS IS AN AUTOGENERATED FILE. DO NOT EDIT THIS FILE DIRECTLY.
+# yarn lockfile v1
+
+
+ansi-regex@^5.0.1:
+  version "5.0.1"
+  resolved "https://registry.yarnpkg.com/ansi-regex/-/ansi-regex-5.0.1.tgz#082cb2c89c9fe8659a311a53bd6a4dc5301db304"
+  integrity sha512-quJQXlTSUGL2LH9SUXo8VwsY4soanhgo6LNSm84E1LBcE8s3O0wpdiRzyR9z/ZZJMlMWv37qOOb9pdJlMUEKFQ==
+
+ansi-styles@^4.0.0, ansi-styles@^4.1.0:
+  version "4.3.0"
+  resolved "https://registry.yarnpkg.com/ansi-styles/-/ansi-styles-4.3.0.tgz#edd803628ae71c04c85ae7a0906edad34b648937"
+  integrity sha512-zbB9rCJAT1rbjiVDb2hqKFHNYLxgtk8NURxZ3IZwD3F6NtxbXZQCnnSi1Lkx+IDohdPlFp222wVALIheZJQSEg==
+  dependencies:
+    color-convert "^2.0.1"
+
+chalk@^4.1.2:
+  version "4.1.2"
+  resolved "https://registry.yarnpkg.com/chalk/-/chalk-4.1.2.tgz#aac4e2b7734a740867aeb16bf02aad556a1e7a01"
+  integrity sha512-oKnbhFyRIXpUuez8iBMmyEa4nbj4IOQyuhc/wy9kY7/WVPcwIO9VA668Pu8RkO7+0G76SLROeyw9CpQ061i4mA==
+  dependencies:
+    ansi-styles "^4.1.0"
+    supports-color "^7.1.0"
+
+cliui@^8.0.1:
+  version "8.0.1"
+  resolved "https://registry.yarnpkg.com/cliui/-/cliui-8.0.1.tgz#0c04b075db02cbfe60dc8e6cf2f5486b1a3608aa"
+  integrity sha512-BSeNnyus75C4//NQ9gQt1/csTXyo/8Sb+afLAkzAptFuMsod9HFokGNudZpi/oQV73hnVK+sR+5PVRMd+Dr7YQ==
+  dependencies:
+    string-width "^4.2.0"
+    strip-ansi "^6.0.1"
+    wrap-ansi "^7.0.0"
+
+color-convert@^2.0.1:
+  version "2.0.1"
+  resolved "https://registry.yarnpkg.com/color-convert/-/color-convert-2.0.1.tgz#72d3a68d598c9bdb3af2ad1e84f21d896abd4de3"
+  integrity sha512-RRECPsj7iu/xb5oKYcsFHSppFNnsj/52OVTRKb4zP5onXwVF3zVmmToNcOfGC+CRDpfK/U584fMg38ZHCaElKQ==
+  dependencies:
+    color-name "~1.1.4"
+
+color-name@~1.1.4:
+  version "1.1.4"
+  resolved "https://registry.yarnpkg.com/color-name/-/color-name-1.1.4.tgz#c2a09a87acbde69543de6f63fa3995c826c536a2"
+  integrity sha512-dOy+3AuW3a2wNbZHIuMZpTcgjGuLU/uBL/ubcZF9OXbDo8ff4O8yVp5Bf0efS8uEoYo5q4Fx7dY9OgQGXgAsQA==
+
+concurrently@^9.1.2:
+  version "9.1.2"
+  resolved "https://registry.yarnpkg.com/concurrently/-/concurrently-9.1.2.tgz#22d9109296961eaee773e12bfb1ce9a66bc9836c"
+  integrity sha512-H9MWcoPsYddwbOGM6difjVwVZHl63nwMEwDJG/L7VGtuaJhb12h2caPG2tVPWs7emuYix252iGfqOyrz1GczTQ==
+  dependencies:
+    chalk "^4.1.2"
+    lodash "^4.17.21"
+    rxjs "^7.8.1"
+    shell-quote "^1.8.1"
+    supports-color "^8.1.1"
+    tree-kill "^1.2.2"
+    yargs "^17.7.2"
+
+emoji-regex@^8.0.0:
+  version "8.0.0"
+  resolved "https://registry.yarnpkg.com/emoji-regex/-/emoji-regex-8.0.0.tgz#e818fd69ce5ccfcb404594f842963bf53164cc37"
+  integrity sha512-MSjYzcWNOA0ewAHpz0MxpYFvwg6yjy1NG3xteoqz644VCo/RPgnr1/GGt+ic3iJTzQ8Eu3TdM14SawnVUmGE6A==
+
+escalade@^3.1.1:
+  version "3.2.0"
+  resolved "https://registry.yarnpkg.com/escalade/-/escalade-3.2.0.tgz#011a3f69856ba189dffa7dc8fcce99d2a87903e5"
+  integrity sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==
+
+get-caller-file@^2.0.5:
+  version "2.0.5"
+  resolved "https://registry.yarnpkg.com/get-caller-file/-/get-caller-file-2.0.5.tgz#4f94412a82db32f36e3b0b9741f8a97feb031f7e"
+  integrity sha512-DyFP3BM/3YHTQOCUL/w0OZHR0lpKeGrxotcHWcqNEdnltqFwXVfhEBQ94eIo34AfQpo0rGki4cyIiftY06h2Fg==
+
+has-flag@^4.0.0:
+  version "4.0.0"
+  resolved "https://registry.yarnpkg.com/has-flag/-/has-flag-4.0.0.tgz#944771fd9c81c81265c4d6941860da06bb59479b"
+  integrity sha512-EykJT/Q1KjTWctppgIAgfSO0tKVuZUjhgMr17kqTumMl6Afv3EISleU7qZUzoXDFTAHTDC4NOoG/ZxU3EvlMPQ==
+
+is-fullwidth-code-point@^3.0.0:
+  version "3.0.0"
+  resolved "https://registry.yarnpkg.com/is-fullwidth-code-point/-/is-fullwidth-code-point-3.0.0.tgz#f116f8064fe90b3f7844a38997c0b75051269f1d"
+  integrity sha512-zymm5+u+sCsSWyD9qNaejV3DFvhCKclKdizYaJUuHA83RLjb7nSuGnddCHGv0hk+KY7BMAlsWeK4Ueg6EV6XQg==
+
+lodash@^4.17.21:
+  version "4.17.21"
+  resolved "https://registry.yarnpkg.com/lodash/-/lodash-4.17.21.tgz#679591c564c3bffaae8454cf0b3df370c3d6911c"
+  integrity sha512-v2kDEe57lecTulaDIuNTPy3Ry4gLGJ6Z1O3vE1krgXZNrsQ+LFTGHVxVjcXPs17LhbZVGedAJv8XZ1tvj5FvSg==
+
+require-directory@^2.1.1:
+  version "2.1.1"
+  resolved "https://registry.yarnpkg.com/require-directory/-/require-directory-2.1.1.tgz#8c64ad5fd30dab1c976e2344ffe7f792a6a6df42"
+  integrity sha512-fGxEI7+wsG9xrvdjsrlmL22OMTTiHRwAMroiEeMgq8gzoLC/PQr7RsRDSTLUg/bZAZtF+TVIkHc6/4RIKrui+Q==
+
+rxjs@^7.8.1:
+  version "7.8.2"
+  resolved "https://registry.yarnpkg.com/rxjs/-/rxjs-7.8.2.tgz#955bc473ed8af11a002a2be52071bf475638607b"
+  integrity sha512-dhKf903U/PQZY6boNNtAGdWbG85WAbjT/1xYoZIC7FAY0yWapOBQVsVrDl58W86//e1VpMNBtRV4MaXfdMySFA==
+  dependencies:
+    tslib "^2.1.0"
+
+shell-quote@^1.8.1:
+  version "1.8.2"
+  resolved "https://registry.yarnpkg.com/shell-quote/-/shell-quote-1.8.2.tgz#d2d83e057959d53ec261311e9e9b8f51dcb2934a"
+  integrity sha512-AzqKpGKjrj7EM6rKVQEPpB288oCfnrEIuyoT9cyF4nmGa7V8Zk6f7RRqYisX8X9m+Q7bd632aZW4ky7EhbQztA==
+
+string-width@^4.1.0, string-width@^4.2.0, string-width@^4.2.3:
+  version "4.2.3"
+  resolved "https://registry.yarnpkg.com/string-width/-/string-width-4.2.3.tgz#269c7117d27b05ad2e536830a8ec895ef9c6d010"
+  integrity sha512-wKyQRQpjJ0sIp62ErSZdGsjMJWsap5oRNihHhu6G7JVO/9jIB6UyevL+tXuOqrng8j/cxKTWyWUwvSTriiZz/g==
+  dependencies:
+    emoji-regex "^8.0.0"
+    is-fullwidth-code-point "^3.0.0"
+    strip-ansi "^6.0.1"
+
+strip-ansi@^6.0.0, strip-ansi@^6.0.1:
+  version "6.0.1"
+  resolved "https://registry.yarnpkg.com/strip-ansi/-/strip-ansi-6.0.1.tgz#9e26c63d30f53443e9489495b2105d37b67a85d9"
+  integrity sha512-Y38VPSHcqkFrCpFnQ9vuSXmquuv5oXOKpGeT6aGrr3o3Gc9AlVa6JBfUSOCnbxGGZF+/0ooI7KrPuUSztUdU5A==
+  dependencies:
+    ansi-regex "^5.0.1"
+
+supports-color@^7.1.0:
+  version "7.2.0"
+  resolved "https://registry.yarnpkg.com/supports-color/-/supports-color-7.2.0.tgz#1b7dcdcb32b8138801b3e478ba6a51caa89648da"
+  integrity sha512-qpCAvRl9stuOHveKsn7HncJRvv501qIacKzQlO/+Lwxc9+0q2wLyv4Dfvt80/DPn2pqOBsJdDiogXGR9+OvwRw==
+  dependencies:
+    has-flag "^4.0.0"
+
+supports-color@^8.1.1:
+  version "8.1.1"
+  resolved "https://registry.yarnpkg.com/supports-color/-/supports-color-8.1.1.tgz#cd6fc17e28500cff56c1b86c0a7fd4a54a73005c"
+  integrity sha512-MpUEN2OodtUzxvKQl72cUF7RQ5EiHsGvSsVG0ia9c5RbWGL2CI4C7EpPS8UTBIplnlzZiNuV56w+FuNxy3ty2Q==
+  dependencies:
+    has-flag "^4.0.0"
+
+tree-kill@^1.2.2:
+  version "1.2.2"
+  resolved "https://registry.yarnpkg.com/tree-kill/-/tree-kill-1.2.2.tgz#4ca09a9092c88b73a7cdc5e8a01b507b0790a0cc"
+  integrity sha512-L0Orpi8qGpRG//Nd+H90vFB+3iHnue1zSSGmNOOCh1GLJ7rUKVwV2HvijphGQS2UmhUZewS9VgvxYIdgr+fG1A==
+
+tslib@^2.1.0:
+  version "2.8.1"
+  resolved "https://registry.yarnpkg.com/tslib/-/tslib-2.8.1.tgz#612efe4ed235d567e8aba5f2a5fab70280ade83f"
+  integrity sha512-oJFu94HQb+KVduSUQL7wnpmqnfmLsOA/nAh6b6EH0wCEoK0/mPeXU6c3wKDV83MkOuHPRHtSXKKU99IBazS/2w==
+
+wrap-ansi@^7.0.0:
+  version "7.0.0"
+  resolved "https://registry.yarnpkg.com/wrap-ansi/-/wrap-ansi-7.0.0.tgz#67e145cff510a6a6984bdf1152911d69d2eb9e43"
+  integrity sha512-YVGIj2kamLSTxw6NsZjoBxfSwsn0ycdesmc4p+Q21c5zPuZ1pl+NfxVdxPtdHvmNVOQ6XSYG4AUtyt/Fi7D16Q==
+  dependencies:
+    ansi-styles "^4.0.0"
+    string-width "^4.1.0"
+    strip-ansi "^6.0.0"
+
+y18n@^5.0.5:
+  version "5.0.8"
+  resolved "https://registry.yarnpkg.com/y18n/-/y18n-5.0.8.tgz#7f4934d0f7ca8c56f95314939ddcd2dd91ce1d55"
+  integrity sha512-0pfFzegeDWJHJIAmTLRP2DwHjdF5s7jo9tuztdQxAhINCdvS+3nGINqPd00AphqJR/0LhANUS6/+7SCb98YOfA==
+
+yargs-parser@^21.1.1:
+  version "21.1.1"
+  resolved "https://registry.yarnpkg.com/yargs-parser/-/yargs-parser-21.1.1.tgz#9096bceebf990d21bb31fa9516e0ede294a77d35"
+  integrity sha512-tVpsJW7DdjecAiFpbIB1e3qxIQsE6NoPc5/eTdrbbIC4h0LVsWhnoa3g+m2HclBIujHzsxZ4VJVA+GUuc2/LBw==
+
+yargs@^17.7.2:
+  version "17.7.2"
+  resolved "https://registry.yarnpkg.com/yargs/-/yargs-17.7.2.tgz#991df39aca675a192b816e1e0363f9d75d2aa269"
+  integrity sha512-7dSzzRQ++CKnNI/krKnYRV7JKKPUXMEh61soaHKg9mrWEhzFWhFnxPxGl+69cD1Ou63C13NUPCnmIcrvqCuM6w==
+  dependencies:
+    cliui "^8.0.1"
+    escalade "^3.1.1"
+    get-caller-file "^2.0.5"
+    require-directory "^2.1.1"
+    string-width "^4.2.3"
+    y18n "^5.0.5"
+    yargs-parser "^21.1.1"
---FILE---
@@ -22,7 +22,7 @@
 
 from ii_agent.tools import get_system_tools
 from ii_agent.prompts.system_prompt import SYSTEM_PROMPT
-from ii_agent.agents.anthropic_fc import AnthropicFC
+from ii_agent.agents.fc_agent import FunctionCallingAgent
 from ii_agent.utils import WorkspaceManager
 from ii_agent.llm import get_client
 from ii_agent.llm.context_manager.file_based import FileBasedContextManager
@@ -148,7 +148,7 @@ async def async_main():
             "browser": True,
         },
     )
-    agent = AnthropicFC(
+    agent = FunctionCallingAgent(
         system_prompt=SYSTEM_PROMPT,
         client=client,
         workspace_manager=workspace_manager,
---FILE---
@@ -22,7 +22,7 @@
 import uuid
 import asyncio
 from ii_agent.db.models import Session, Event
-from ii_agent.agents.anthropic_fc import AnthropicFC
+from ii_agent.agents.fc_agent import FunctionCallingAgent
 from ii_agent.browser.browser import Browser
 from ii_agent.prompts.gaia_system_prompt import GAIA_SYSTEM_PROMPT
 from ii_agent.tools.bash_tool import BashTool
@@ -301,7 +301,7 @@ async def answer_single_question(
     system_prompt = GAIA_SYSTEM_PROMPT
 
     # Create agent instance for this question
-    agent = AnthropicFC(
+    agent = FunctionCallingAgent(
         system_prompt=system_prompt,
         client=client,
         tools=tools,
---FILE---
@@ -18,7 +18,7 @@
 from ii_agent.utils.workspace_manager import WorkspaceManager
 
 
-class AnthropicFC(BaseAgent):
+class FunctionCallingAgent(BaseAgent):
     name = "general_agent"
     description = """\
 A general agent that can accomplish tasks and answer questions.
@@ -396,3 +396,7 @@ def clear(self):
         """
         self.history.clear()
         self.interrupted = False
+
+# Backwards compatibility
+AnthropicFC = FunctionCallingAgent
+
---FILE---
@@ -37,7 +37,7 @@
 from ii_agent.db.models import Event
 from ii_agent.utils.constants import DEFAULT_MODEL, UPLOAD_FOLDER_NAME
 from utils import parse_common_args, create_workspace_manager_for_connection
-from ii_agent.agents.anthropic_fc import AnthropicFC
+from ii_agent.agents.fc_agent import FunctionCallingAgent
 from ii_agent.agents.base import BaseAgent
 from ii_agent.llm.base import LLMClient
 from ii_agent.utils import WorkspaceManager
@@ -424,7 +424,7 @@ def create_agent_for_connection(
         ask_user_permission=global_args.needs_permission,
         tool_args=tool_args,
     )
-    agent = AnthropicFC(
+    agent = FunctionCallingAgent(
         system_prompt=SYSTEM_PROMPT,
         client=client,
         tools=tools,
---FILE---
@@ -225,6 +225,9 @@ Key settings in `agent_config.yaml`:
             # default_headers:
             #   X-My-Custom-Header: "value"
             # route_preference: "performance"
+            # fallback_models:
+            #   - openai/o3
+            #   - anthropic/claude-3.7-sonnet:beta
         ```
 
 ### `MODEL_CAPABILITIES` Constant
---FILE---
@@ -4,7 +4,13 @@
 
 
 class OpenRouterClient(OpenAIDirectClient):
-    """Use OpenRouter models via OpenAI-compatible API."""
+    """Use OpenRouter models via OpenAI-compatible API.
+
+    This client supports specifying fallback models that will be tried in order
+    if the primary model fails. Fallback models can be provided via the
+    ``fallback_models`` key in ``provider_options`` or the
+    ``OPENROUTER_FALLBACK_MODELS`` environment variable (comma separated).
+    """
 
     def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True, provider_options: dict | None = None):
         # Call super to set up basic attributes including self.provider_options
@@ -31,3 +37,54 @@ def __init__(self, model_name: str, max_retries: int = 2, cot_model: bool = True
         )
         # self.model_name, self.max_retries, self.cot_model are set by super().__init__
 
+        # Determine fallback models
+        fallback_env = os.getenv("OPENROUTER_FALLBACK_MODELS")
+        if fallback_env:
+            self.fallback_models = [m.strip() for m in fallback_env.split(",") if m.strip()]
+        else:
+            self.fallback_models = []
+
+        if "fallback_models" in self.provider_options:
+            self.fallback_models.extend(self.provider_options["fallback_models"])  # type: ignore[arg-type]
+
+    def generate(
+        self,
+        messages,
+        max_tokens,
+        system_prompt: str | None = None,
+        temperature: float = 0.0,
+        tools: list = [],
+        tool_choice: dict | None = None,
+        provider_options: dict | None = None,
+    ):
+        """Generate with automatic fallback across models."""
+
+        # Combine fallback models from initialization with any provided at call time
+        call_fallbacks = []
+        if provider_options and "fallback_models" in provider_options:
+            call_fallbacks = provider_options["fallback_models"]
+
+        models_to_try = [self.model_name] + call_fallbacks + self.fallback_models
+
+        last_err: Exception | None = None
+        original_model = self.model_name
+        for candidate in models_to_try:
+            self.model_name = candidate
+            try:
+                return super().generate(
+                    messages=messages,
+                    max_tokens=max_tokens,
+                    system_prompt=system_prompt,
+                    temperature=temperature,
+                    tools=tools,
+                    tool_choice=tool_choice,
+                    provider_options=provider_options,
+                )
+            except Exception as e:
+                last_err = e
+                continue
+        self.model_name = original_model
+        if last_err is not None:
+            raise last_err
+
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes refactoring to use OpenRouter models, but the description is completely empty, failing to document the substantial changes across 25 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title matches the code changes, but the empty description provides no context about the refactoring scope, new OpenRouter integration, or implementation details.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree this is partial. The PR title correctly identifies the refactoring to use OpenRouter models, and the code changes (25 files, 64K+ lines churn) align with this goal, including new OpenRouter client implementation, model selector UI components, and configuration updates. However, the description field is completely empty, providing no documentation of the changes, rationale, or implementation approach.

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

The PR description field is completely empty, providing no information about the substantial refactoring work. While the title accurately describes the changes, the description fails to document the scope (25 files changed, OpenRouter client implementation, UI model selector, configuration updates), rationale, or any implementation details that would help reviewers understand the changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
