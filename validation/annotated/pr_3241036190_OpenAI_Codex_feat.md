# PR Annotation: 3241036190

## 📊 PR Metadata

- **PR ID:** 3241036190
- **PR Number:** #1573
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/huggingface/smolagents/pull/1573

## 📈 Code Change Statistics

- **Files Changed:** 24
  - Source files: 14
  - Test files: 3
  - Doc files: 2
  - Config files: 5
- **Lines:** +6786 / -2209 (total churn: 8995)
- **File types:** .py:11|.ipynb:4|.yaml:3|.png:2|.md:2

---

## 📝 PR Title

```
Codex/implement decentralization feature in tool.py
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

.gitignore|README.md|examples/open_deep_research/analysis.ipynb|examples/open_deep_research/visual_vs_text_browser.ipynb|examples/smolagents_benchmark/model_performance_comparison.png|examples/smolagents_benchmark/score.ipynb|installation.md|pyproject.toml|src/smolagents/agents.py|src/smolagents/cli.py|src/smolagents/main.py|src/smolagents/prompts/code_agent.yaml|src/smolagents/prompts/structured_code_agent.yaml|src/smolagents/prompts/toolcalling_agent.yaml|tests/test_agents.py|tests/test_cli.py|src/smolagents/tools.py|src/smolagents/local_python_executor.py|src/smolagents/utils.py|src/smolagents/default_tools.py|examples/decentralized_smolagents_benchmark copy/run.py|examples/decentralized_smolagents_benchmark copy/score.ipynb|examples/decentralized_smolagents_benchmark copy/model_performance_comparison.png|tests/test_decentralized_run.py

---

## 🔧 Code Patches (Full Diffs)

@@ -152,4 +152,7 @@ output/
 tool_output/
 
 # Gradio runtime
-.gradio/
\ No newline at end of file
+.gradio/
+
+#Other cache
+.ruff_cache/
\ No newline at end of file
---FILE---
@@ -30,56 +30,88 @@ limitations under the License.
   </div>
 </h3>
 
-`smolagents` is a library that enables you to run powerful agents in a few lines of code. It offers:
+`smolagents` is a lightweight library for building autonomous agents that solve tasks using code and tools. Agents run as independent processes and communicate directly via message queues, eliminating centralized orchestration. Each agent has a unique `agent_id` and a queue in a shared `queue_dict`, enabling decentralized task processing.
 
-✨ **Simplicity**: the logic for agents fits in ~1,000 lines of code (see [agents.py](https://github.com/huggingface/smolagents/blob/main/src/smolagents/agents.py)). We kept abstractions to their minimal shape above raw code!
+✨ **Simplicity**: The core logic fits in ~1,000 lines of code (see [agents.py](https://github.com/huggingface/smolagents/blob/main/src/smolagents/agents.py)), keeping abstractions minimal.
 
-🧑‍💻 **First-class support for Code Agents**. Our [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) writes its actions in code (as opposed to "agents being used to write code"). To make it secure, we support executing in sandboxed environments via [E2B](https://e2b.dev/) or via Docker.
+🧑‍💻 **First-class support for Code Agents**: Our [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) writes actions as Python code, executed securely in sandboxed environments via [E2B](https://e2b.dev/) or Docker.
 
-🤗 **Hub integrations**: you can [share/pull tools or agents to/from the Hub](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_hub) for instant sharing of the most efficient agents!
+🤗 **Hub integrations**: Share or pull tools and agents to/from the Hub for instant collaboration (see [Tool.from_hub](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_hub)).
 
-🌐 **Model-agnostic**: smolagents supports any LLM. It can be a local `transformers` or `ollama` model, one of [many providers on the Hub](https://huggingface.co/blog/inference-providers), or any model from OpenAI, Anthropic and many others via our [LiteLLM](https://www.litellm.ai/) integration.
+🌐 **Model-agnostic**: Supports any LLM, including local `transformers` or `ollama` models, [HF inference providers](https://huggingface.co/blog/inference-providers), or models from OpenAI, Anthropic, and others via [LiteLLM](https://www.litellm.ai/).
 
-👁️ **Modality-agnostic**: Agents support text, vision, video, even audio inputs! Cf [this tutorial](https://huggingface.co/docs/smolagents/examples/web_browser) for vision.
+👁️ **Modality-agnostic**: Agents handle text, vision, video, and audio inputs (see [vision tutorial](https://huggingface.co/docs/smolagents/examples/web_browser)).
 
-🛠️ **Tool-agnostic**: you can use tools from any [MCP server](https://huggingface.co/docs/smolagents/reference/tools#smolagents.ToolCollection.from_mcp), from [LangChain](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_langchain), you can even use a [Hub Space](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_space) as a tool.
+🛠️ **Tool-agnostic**: Use tools from [MCP servers](https://huggingface.co/docs/smolagents/reference/tools#smolagents.ToolCollection.from_mcp), [LangChain](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_langchain), or [Hub Spaces](https://huggingface.co/docs/smolagents/reference/tools#smolagents.Tool.from_space).
 
-Full documentation can be found [here](https://huggingface.co/docs/smolagents/index).
+Full documentation is available [here](https://huggingface.co/docs/smolagents/index).
 
 > [!NOTE]
-> Check the our [launch blog post](https://huggingface.co/blog/smolagents) to learn more about `smolagents`!
+> Check our [launch blog post](https://huggingface.co/blog/smolagents) to learn more about `smolagents`!
 
-## Quick demo
+## Quick Demo
+
+Install the package with default tools:
 
-First install the package with a default set of tools:
 ```bash
 pip install smolagents[toolkit]
 ```
-Then define your agent, give it the tools it needs and run it!
-```py
-from smolagents import CodeAgent, WebSearchTool, InferenceClientModel
 
-model = InferenceClientModel()
-agent = CodeAgent(tools=[WebSearchTool()], model=model, stream_outputs=True)
+Set your Hugging Face API key:
+
+```bash
+export HF_TOKEN=your_huggingface_api_key_here
+```
 
-agent.run("How many seconds would it take for a leopard at full speed to run through Pont des Arts?")
+Run multiple agents to solve a task collaboratively:
+
+```python
+from multiprocessing import Manager, Process
+from smolagents import CodeAgent, InferenceClientModel, WebSearchTool
+
+def start_agent(agent_id, queue_dict, task=None):
+    model = InferenceClientModel()
+    agent = CodeAgent(
+        tools=[WebSearchTool()],
+        model=model,
+        agent_id=agent_id,
+        queue_dict=queue_dict,
+        additional_authorized_imports=["numpy", "pandas"],
+    )
+    agent.run(task=task)
+
+if __name__ == "__main__":
+    task = "How many seconds would it take for a leopard at full speed to run through Pont des Arts?"
+    num_agents = 2
+    with Manager() as manager:
+        queue_dict = manager.dict()
+        for i in range(num_agents):
+            queue_dict[i] = manager.Queue()
+        processes = [
+            Process(target=start_agent, args=(i, queue_dict, task if i == 0 else None))
+            for i in range(num_agents)
+        ]
+        for p in processes:
+            p.start()
+        for p in processes:
+            p.join()
 ```
 
-https://github.com/user-attachments/assets/84b149b4-246c-40c9-a48d-ba013b08e600
+This launches two `CodeAgent` instances. Agent 0 processes the task and may send subtasks (e.g., code or search results) to Agent 1 via message queues. Agents use tools like `web_search` or `python_interpreter` and return results with `final_answer()`.
 
-You can even share your agent to the Hub, as a Space repository:
-```py
-agent.push_to_hub("m-ric/my_agent")
+You can share your agent to the Hub as a Space repository:
 
+```python
+agent.push_to_hub("m-ric/my_agent")
 # agent.from_hub("m-ric/my_agent") to load an agent from Hub
 ```
 
-Our library is LLM-agnostic: you could switch the example above to any inference provider.
+`smolagents` is LLM-agnostic. Switch the model as needed:
 
 <details>
-<summary> <b>InferenceClientModel, gateway for all <a href="https://huggingface.co/docs/inference-providers/index">inference providers</a> supported on HF</b></summary>
+<summary> <b>InferenceClientModel (HF inference providers)</b></summary>
 
-```py
+```python
 from smolagents import InferenceClientModel
 
 model = InferenceClientModel(
@@ -89,9 +121,9 @@ model = InferenceClientModel(
 ```
 </details>
 <details>
-<summary> <b>LiteLLM to access 100+ LLMs</b></summary>
+<summary> <b>LiteLLM (100+ LLMs)</b></summary>
 
-```py
+```python
 from smolagents import LiteLLMModel
 
 model = LiteLLMModel(
@@ -104,36 +136,35 @@ model = LiteLLMModel(
 <details>
 <summary> <b>OpenAI-compatible servers: Together AI</b></summary>
 
-```py
+```python
 import os
 from smolagents import OpenAIServerModel
 
 model = OpenAIServerModel(
     model_id="deepseek-ai/DeepSeek-R1",
-    api_base="https://api.together.xyz/v1/", # Leave this blank to query OpenAI servers.
-    api_key=os.environ["TOGETHER_API_KEY"], # Switch to the API key for the server you're targeting.
+    api_base="https://api.together.xyz/v1/",
+    api_key=os.environ["TOGETHER_API_KEY"],
 )
 ```
 </details>
 <details>
 <summary> <b>OpenAI-compatible servers: OpenRouter</b></summary>
 
-```py
+```python
 import os
 from smolagents import OpenAIServerModel
 
 model = OpenAIServerModel(
     model_id="openai/gpt-4o",
-    api_base="https://openrouter.ai/api/v1", # Leave this blank to query OpenAI servers.
-    api_key=os.environ["OPENROUTER_API_KEY"], # Switch to the API key for the server you're targeting.
+    api_base="https://openrouter.ai/api/v1",
+    api_key=os.environ["OPENROUTER_API_KEY"],
 )
 ```
-
 </details>
 <details>
 <summary> <b>Local `transformers` model</b></summary>
 
-```py
+```python
 from smolagents import TransformersModel
 
 model = TransformersModel(
@@ -146,126 +177,89 @@ model = TransformersModel(
 <details>
 <summary> <b>Azure models</b></summary>
 
-```py
+```python
 import os
 from smolagents import AzureOpenAIServerModel
 
 model = AzureOpenAIServerModel(
-    model_id = os.environ.get("AZURE_OPENAI_MODEL"),
+    model_id=os.environ.get("AZURE_OPENAI_MODEL"),
     azure_endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT"),
     api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
-    api_version=os.environ.get("OPENAI_API_VERSION")    
+    api_version=os.environ.get("OPENAI_API_VERSION")
 )
 ```
 </details>
 <details>
 <summary> <b>Amazon Bedrock models</b></summary>
 
-```py
+```python
 import os
 from smolagents import AmazonBedrockServerModel
 
 model = AmazonBedrockServerModel(
-    model_id = os.environ.get("AMAZON_BEDROCK_MODEL_ID") 
+    model_id=os.environ.get("AMAZON_BEDROCK_MODEL_ID")
 )
 ```
 </details>
 
 ## CLI
 
-You can run agents from CLI using two commands: `smolagent` and `webagent`.
+Run agents from the CLI using `smolagent` or `webagent`.
 
-`smolagent` is a generalist command to run a multi-step `CodeAgent` that can be equipped with various tools.
+`smolagent` runs multiple `CodeAgent` or `ToolCallingAgent` instances that collaborate via message queues:
 
 ```bash
-smolagent "Plan a trip to Tokyo, Kyoto and Osaka between Mar 28 and Apr 7."  --model-type "InferenceClientModel" --model-id "Qwen/Qwen2.5-Coder-32B-Instruct" --imports "pandas numpy" --tools "web_search"
+smolagent "Plan a trip to Tokyo, Kyoto, and Osaka between Mar 28 and Apr 7." --num-agents 2 --model-type "InferenceClientModel" --model-id "Qwen/Qwen2.5-Coder-32B-Instruct" --imports "pandas numpy" --tools "web_search"
 ```
 
-Meanwhile `webagent` is a specific web-browsing agent using [helium](https://github.com/mherrmann/helium) (read more [here](https://github.com/huggingface/smolagents/blob/main/src/smolagents/vision_web_browser.py)).
+`webagent` is a specific web-browsing agent using [helium](https://github.com/mherrmann/helium) (read more [here](https://github.com/huggingface/smolagents/blob/main/src/smolagents/vision_web_browser.py)):
 
-For instance:
 ```bash
-webagent "go to xyz.com/men, get to sale section, click the first clothing item you see. Get the product details, and the price, return them. note that I'm shopping from France" --model-type "LiteLLMModel" --model-id "gpt-4o"
+webagent "Go to xyz.com/men, get to sale section, click the first clothing item. Get the product details and price, return them. Note that I'm shopping from France" --model-type "LiteLLMModel" --model-id "gpt-4o"
 ```
 
-## How do Code agents work?
-
-Our [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) works mostly like classical ReAct agents - the exception being that the LLM engine writes its actions as Python code snippets.
-
-```mermaid
-flowchart TB
-    Task[User Task]
-    Memory[agent.memory]
-    Generate[Generate from agent.model]
-    Execute[Execute Code action - Tool calls are written as functions]
-    Answer[Return the argument given to 'final_answer']
-
-    Task -->|Add task to agent.memory| Memory
-
-    subgraph ReAct[ReAct loop]
-        Memory -->|Memory as chat messages| Generate
-        Generate -->|Parse output to extract code action| Execute
-        Execute -->|No call to 'final_answer' tool => Store execution logs in memory and keep running| Memory
-    end
-    
-    Execute -->|Call to 'final_answer' tool| Answer
-
-    %% Styling
-    classDef default fill:#d4b702,stroke:#8b7701,color:#ffffff
-    classDef io fill:#4a5568,stroke:#2d3748,color:#ffffff
-    
-    class Task,Answer io
-```
+## How Do Agents Work?
 
-Actions are now Python code snippets. Hence, tool calls will be performed as Python function calls. For instance, here is how the agent can perform web search over several websites in one single action:
-```py
-requests_to_search = ["gulf of mexico america", "greenland denmark", "tariffs"]
-for request in requests_to_search:
-    print(f"Here are the search results for {request}:", web_search(request))
-```
+Agents in `smolagents` run as independent processes, each with a unique `agent_id` and a queue in a shared `queue_dict`. They communicate directly by sending messages (e.g., tasks, code, or results) using `self.send_message(target_id, message)` and checking their queue with `self.receive_messages()`. This decentralized approach eliminates the need for a centralized ReAct loop.
 
-Writing actions as code snippets is demonstrated to work better than the current industry practice of letting the LLM output a dictionary of the tools it wants to call: [uses 30% fewer steps](https://huggingface.co/papers/2402.01030) (thus 30% fewer LLM calls) and [reaches higher performance on difficult benchmarks](https://huggingface.co/papers/2411.01747). Head to [our high-level intro to agents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents) to learn more on that.
+[`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) writes actions as Python code snippets, executed securely in sandboxed environments (e.g., [E2B](https://e2b.dev/) or Docker). Code-based actions [use 30% fewer steps](https://huggingface.co/papers/2402.01030) and [achieve higher performance](https://huggingface.co/papers/2411.01747) compared to traditional tool-calling methods.
 
-Especially, since code execution can be a security concern (arbitrary code execution!), we provide options at runtime:
-  - a secure python interpreter to run code more safely in your environment (more secure than raw code execution but still risky)
-  - a sandboxed environment using [E2B](https://e2b.dev/) or Docker (removes the risk to your own system).
+[`ToolCallingAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.ToolCallingAgent) writes actions as JSON blobs, suitable for tasks requiring structured tool calls. Both agent types support collaborative workflows via message queues.
 
-Alongside [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent), we also provide the standard [`ToolCallingAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.ToolCallingAgent) which writes actions as JSON/text blobs. You can pick whichever style best suits your use case.
+Example workflow for two agents solving "Compute 5 + 3":
 
-## How smol is this library?
+- **Agent 0**: Generates code (`result = 5 + 3; print(result)`) and sends it to Agent 1.
+- **Agent 1**: Receives the code, executes it using `python_interpreter`, and returns the result with `final_answer()`.
 
-We strived to keep abstractions to a strict minimum: the main code in `agents.py` has <1,000 lines of code.
-Still, we implement several types of agents: `CodeAgent` writes its actions as Python code snippets, and the more classic `ToolCallingAgent` leverages built-in tool calling methods. We also have multi-agent hierarchies, import from tool collections, remote code execution, vision models...
+See [our intro to agents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents) for more details.
 
-By the way, why use a framework at all? Well, because a big part of this stuff is non-trivial. For instance, the code agent has to keep a consistent format for code throughout its system prompt, its parser, the execution. So our framework handles this complexity for you. But of course we still encourage you to hack into the source code and use only the bits that you need, to the exclusion of everything else!
+## How Smol Is This Library?
 
-## How strong are open models for agentic workflows?
+The core logic in `agents.py` is <1,000 lines, minimizing abstractions. We support `CodeAgent` (Python code actions), `ToolCallingAgent` (JSON actions), multi-agent collaboration, tool collections, remote code execution, and vision models. The framework handles complex tasks like consistent code formatting, parsing, and secure execution, but you can hack into the source code to use only what you need.
 
-We've created [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) instances with some leading models, and compared them on [this benchmark](https://huggingface.co/datasets/m-ric/agents_medium_benchmark_2) that gathers questions from a few different benchmarks to propose a varied blend of challenges.
+## How Strong Are Open Models for Agentic Workflows?
 
-[Find the benchmarking code here](https://github.com/huggingface/smolagents/blob/main/examples/smolagents_benchmark/run.py) for more detail on the agentic setup used, and see a comparison of using LLMs code agents compared to vanilla (spoilers: code agents works better).
+We’ve benchmarked [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) with leading models on [this benchmark](https://huggingface.co/datasets/m-ric/agents_medium_benchmark_2), combining varied challenges. [See the benchmarking code](https://github.com/huggingface/smolagents/blob/main/examples/smolagents_benchmark/run.py) for details. Open-source models like DeepSeek-R1 often outperform closed-source models in agentic tasks.
 
 <p align="center">
     <img src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/smolagents/benchmark_code_agents.jpeg" alt="benchmark of different models on agentic workflows. Open model DeepSeek-R1 beats closed-source models." width=60% max-width=500px>
 </p>
 
-This comparison shows that open-source models can now take on the best closed models!
-
 ## Security
 
-Security is a critical consideration when working with code-executing agents. Our library provides:
-- Sandboxed execution options using [E2B](https://e2b.dev/) or Docker
-- Best practices for running agent code securely
+Security is critical for code-executing agents. We provide:
+- Sandboxed execution via [E2B](https://e2b.dev/) or Docker.
+- Best practices for secure agent execution.
 
-For security policies, vulnerability reporting, and more information on secure agent execution, please see our [Security Policy](SECURITY.md).
+See our [Security Policy](SECURITY.md) for vulnerability reporting and secure execution guidelines.
 
 ## Contribute
 
-Everyone is welcome to contribute, get started with our [contribution guide](https://github.com/huggingface/smolagents/blob/main/CONTRIBUTING.md).
+Everyone is welcome to contribute. See our [contribution guide](https://github.com/huggingface/smolagents/blob/main/CONTRIBUTING.md).
 
 ## Cite smolagents
 
-If you use `smolagents` in your publication, please cite it by using the following BibTeX entry.
+If you use `smolagents` in your publication, please cite it:
 
 ```bibtex
 @Misc{smolagents,
@@ -274,4 +268,4 @@ If you use `smolagents` in your publication, please cite it by using the followi
   howpublished = {\url{https://github.com/huggingface/smolagents}},
   year =         {2025}
 }
-```
+```
\ No newline at end of file
---FILE---
@@ -6,14 +6,30 @@
    "metadata": {},
    "outputs": [],
    "source": [
-    "!pip install plotly kaleido datasets nbformat -U -q"
+    "#!pip install plotly kaleido datasets nbformat -U -q\n",
+    "#!export HF_TOKEN="
    ]
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 1,
    "metadata": {},
-   "outputs": [],
+   "outputs": [
+    {
+     "data": {
+      "application/vnd.jupyter.widget-view+json": {
+       "model_id": "97da58e888e1464b9bfb1a79abe11f02",
+       "version_major": 2,
+       "version_minor": 0
+      },
+      "text/plain": [
+       "VBox(children=(HTML(value='<center> <img\\nsrc=https://huggingface.co/front/assets/huggingface_logo-noborder.sv…"
+      ]
+     },
+     "metadata": {},
+     "output_type": "display_data"
+    }
+   ],
    "source": [
     "import os\n",
     "\n",
@@ -33,7 +49,29 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 6,
+   "metadata": {},
+   "outputs": [
+    {
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "True\n",
+      "True\n"
+     ]
+    }
+   ],
+   "source": [
+    "import os\n",
+    "if not os.path.exists(OUTPUT_DIR):\n",
+    "    os.makedirs(f\"{OUTPUT_DIR}/validation\", exist_ok=True)\n",
+    "print(os.path.exists(OUTPUT_DIR))  # Should print True if the 'output' directory exists\n",
+    "print(os.path.exists(f\"{OUTPUT_DIR}/validation\"))  # Should print True if the 'validation' subdirectory exists"
+   ]
+  },
+  {
+   "cell_type": "code",
+   "execution_count": 7,
    "metadata": {},
    "outputs": [],
    "source": [
@@ -51,9 +89,24 @@
   },
   {
    "cell_type": "code",
-   "execution_count": 88,
+   "execution_count": 8,
    "metadata": {},
-   "outputs": [],
+   "outputs": [
+    {
+     "ename": "ValueError",
+     "evalue": "No objects to concatenate",
+     "output_type": "error",
+     "traceback": [
+      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
+      "\u001b[31mValueError\u001b[39m                                Traceback (most recent call last)",
+      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[8]\u001b[39m\u001b[32m, line 10\u001b[39m\n\u001b[32m      7\u001b[39m     df[\u001b[33m\"\u001b[39m\u001b[33magent_name\u001b[39m\u001b[33m\"\u001b[39m] = f.split(\u001b[33m\"\u001b[39m\u001b[33m/\u001b[39m\u001b[33m\"\u001b[39m)[-\u001b[32m1\u001b[39m].split(\u001b[33m\"\u001b[39m\u001b[33m.\u001b[39m\u001b[33m\"\u001b[39m)[\u001b[32m0\u001b[39m]\n\u001b[32m      8\u001b[39m     results.append(df)\n\u001b[32m---> \u001b[39m\u001b[32m10\u001b[39m result_df = \u001b[43mpd\u001b[49m\u001b[43m.\u001b[49m\u001b[43mconcat\u001b[49m\u001b[43m(\u001b[49m\u001b[43mresults\u001b[49m\u001b[43m)\u001b[49m\n\u001b[32m     11\u001b[39m result_df[\u001b[33m\"\u001b[39m\u001b[33mprediction\u001b[39m\u001b[33m\"\u001b[39m] = result_df[\u001b[33m\"\u001b[39m\u001b[33mprediction\u001b[39m\u001b[33m\"\u001b[39m].fillna(\u001b[33m\"\u001b[39m\u001b[33mNo prediction\u001b[39m\u001b[33m\"\u001b[39m)\n",
+      "\u001b[36mFile \u001b[39m\u001b[32m~/GitFiles/smolagents/.venv/lib/python3.12/site-packages/pandas/core/reshape/concat.py:382\u001b[39m, in \u001b[36mconcat\u001b[39m\u001b[34m(objs, axis, join, ignore_index, keys, levels, names, verify_integrity, sort, copy)\u001b[39m\n\u001b[32m    379\u001b[39m \u001b[38;5;28;01melif\u001b[39;00m copy \u001b[38;5;129;01mand\u001b[39;00m using_copy_on_write():\n\u001b[32m    380\u001b[39m     copy = \u001b[38;5;28;01mFalse\u001b[39;00m\n\u001b[32m--> \u001b[39m\u001b[32m382\u001b[39m op = \u001b[43m_Concatenator\u001b[49m\u001b[43m(\u001b[49m\n\u001b[32m    383\u001b[39m \u001b[43m    \u001b[49m\u001b[43mobjs\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    384\u001b[39m \u001b[43m    \u001b[49m\u001b[43maxis\u001b[49m\u001b[43m=\u001b[49m\u001b[43maxis\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    385\u001b[39m \u001b[43m    \u001b[49m\u001b[43mignore_index\u001b[49m\u001b[43m=\u001b[49m\u001b[43mignore_index\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    386\u001b[39m \u001b[43m    \u001b[49m\u001b[43mjoin\u001b[49m\u001b[43m=\u001b[49m\u001b[43mjoin\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    387\u001b[39m \u001b[43m    \u001b[49m\u001b[43mkeys\u001b[49m\u001b[43m=\u001b[49m\u001b[43mkeys\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    388\u001b[39m \u001b[43m    \u001b[49m\u001b[43mlevels\u001b[49m\u001b[43m=\u001b[49m\u001b[43mlevels\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    389\u001b[39m \u001b[43m    \u001b[49m\u001b[43mnames\u001b[49m\u001b[43m=\u001b[49m\u001b[43mnames\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    390\u001b[39m \u001b[43m    \u001b[49m\u001b[43mverify_integrity\u001b[49m\u001b[43m=\u001b[49m\u001b[43mverify_integrity\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    391\u001b[39m \u001b[43m    \u001b[49m\u001b[43mcopy\u001b[49m\u001b[43m=\u001b[49m\u001b[43mcopy\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    392\u001b[39m \u001b[43m    \u001b[49m\u001b[43msort\u001b[49m\u001b[43m=\u001b[49m\u001b[43msort\u001b[49m\u001b[43m,\u001b[49m\n\u001b[32m    393\u001b[39m \u001b[43m\u001b[49m\u001b[43m)\u001b[49m\n\u001b[32m    395\u001b[39m \u001b[38;5;28;01mreturn\u001b[39;00m op.get_result()\n",
+      "\u001b[36mFile \u001b[39m\u001b[32m~/GitFiles/smolagents/.venv/lib/python3.12/site-packages/pandas/core/reshape/concat.py:445\u001b[39m, in \u001b[36m_Concatenator.__init__\u001b[39m\u001b[34m(self, objs, axis, join, keys, levels, names, ignore_index, verify_integrity, copy, sort)\u001b[39m\n\u001b[32m    442\u001b[39m \u001b[38;5;28mself\u001b[39m.verify_integrity = verify_integrity\n\u001b[32m    443\u001b[39m \u001b[38;5;28mself\u001b[39m.copy = copy\n\u001b[32m--> \u001b[39m\u001b[32m445\u001b[39m objs, keys = \u001b[38;5;28;43mself\u001b[39;49m\u001b[43m.\u001b[49m\u001b[43m_clean_keys_and_objs\u001b[49m\u001b[43m(\u001b[49m\u001b[43mobjs\u001b[49m\u001b[43m,\u001b[49m\u001b[43m \u001b[49m\u001b[43mkeys\u001b[49m\u001b[43m)\u001b[49m\n\u001b[32m    447\u001b[39m \u001b[38;5;66;03m# figure out what our result ndim is going to be\u001b[39;00m\n\u001b[32m    448\u001b[39m ndims = \u001b[38;5;28mself\u001b[39m._get_ndims(objs)\n",
+      "\u001b[36mFile \u001b[39m\u001b[32m~/GitFiles/smolagents/.venv/lib/python3.12/site-packages/pandas/core/reshape/concat.py:507\u001b[39m, in \u001b[36m_Concatenator._clean_keys_and_objs\u001b[39m\u001b[34m(self, objs, keys)\u001b[39m\n\u001b[32m    504\u001b[39m     objs_list = \u001b[38;5;28mlist\u001b[39m(objs)\n\u001b[32m    506\u001b[39m \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mlen\u001b[39m(objs_list) == \u001b[32m0\u001b[39m:\n\u001b[32m--> \u001b[39m\u001b[32m507\u001b[39m     \u001b[38;5;28;01mraise\u001b[39;00m \u001b[38;5;167;01mValueError\u001b[39;00m(\u001b[33m\"\u001b[39m\u001b[33mNo objects to concatenate\u001b[39m\u001b[33m\"\u001b[39m)\n\u001b[32m    509\u001b[39m \u001b[38;5;28;01mif\u001b[39;00m keys \u001b[38;5;129;01mis\u001b[39;00m \u001b[38;5;28;01mNone\u001b[39;00m:\n\u001b[32m    510\u001b[39m     objs_list = \u001b[38;5;28mlist\u001b[39m(com.not_none(*objs_list))\n",
+      "\u001b[31mValueError\u001b[39m: No objects to concatenate"
+     ]
+    }
+   ],
    "source": [
     "import glob\n",
     "\n",
@@ -435,7 +488,7 @@
  ],
  "metadata": {
   "kernelspec": {
-   "display_name": "agents",
+   "display_name": "smolagents",
    "language": "python",
    "name": "python3"
   },
@@ -449,7 +502,7 @@
    "name": "python",
    "nbconvert_exporter": "python",
    "pygments_lexer": "ipython3",
-   "version": "3.12.0"
+   "version": "3.12.11"
   }
  },
  "nbformat": 4,
---FILE---
@@ -11,7 +11,7 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 1,
    "metadata": {},
    "outputs": [],
    "source": [
@@ -20,7 +20,7 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 2,
    "metadata": {},
    "outputs": [],
    "source": [
@@ -34,7 +34,22 @@
    "cell_type": "code",
    "execution_count": 3,
    "metadata": {},
-   "outputs": [],
+   "outputs": [
+    {
+     "data": {
+      "application/vnd.jupyter.widget-view+json": {
+       "model_id": "0132ebaa6aed4c348770d58aae5ef8a1",
+       "version_major": 2,
+       "version_minor": 0
+      },
+      "text/plain": [
+       "Filter:   0%|          | 0/165 [00:00<?, ? examples/s]"
+      ]
+     },
+     "metadata": {},
+     "output_type": "display_data"
+    }
+   ],
    "source": [
     "to_keep = [\n",
     "    \"What's the last line of the rhyme under the flavor\",\n",
@@ -57,9 +72,24 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 4,
    "metadata": {},
-   "outputs": [],
+   "outputs": [
+    {
+     "data": {
+      "application/vnd.jupyter.widget-view+json": {
+       "model_id": "d11fb1dc69054fe98074a7e44556423e",
+       "version_major": 2,
+       "version_minor": 0
+      },
+      "text/plain": [
+       "VBox(children=(HTML(value='<center> <img\\nsrc=https://huggingface.co/front/assets/huggingface_logo-noborder.sv…"
+      ]
+     },
+     "metadata": {},
+     "output_type": "display_data"
+    }
+   ],
    "source": [
     "import os\n",
     "\n",
@@ -81,9 +111,21 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 6,
    "metadata": {},
-   "outputs": [],
+   "outputs": [
+    {
+     "ename": "ImportError",
+     "evalue": "cannot import name 'answer_questions' from 'scripts.run_agents' (/home/ecca/GitFiles/smolagents/examples/open_deep_research/scripts/run_agents.py)",
+     "output_type": "error",
+     "traceback": [
+      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
+      "\u001b[31mImportError\u001b[39m                               Traceback (most recent call last)",
+      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[6]\u001b[39m\u001b[32m, line 1\u001b[39m\n\u001b[32m----> \u001b[39m\u001b[32m1\u001b[39m \u001b[38;5;28;01mfrom\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[34;01mscripts\u001b[39;00m\u001b[34;01m.\u001b[39;00m\u001b[34;01mrun_agents\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;28;01mimport\u001b[39;00m answer_questions\n\u001b[32m      2\u001b[39m \u001b[38;5;28;01mfrom\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[34;01mscripts\u001b[39;00m\u001b[34;01m.\u001b[39;00m\u001b[34;01mtext_inspector_tool\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;28;01mimport\u001b[39;00m TextInspectorTool\n\u001b[32m      3\u001b[39m \u001b[38;5;28;01mfrom\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[34;01mscripts\u001b[39;00m\u001b[34;01m.\u001b[39;00m\u001b[34;01mtext_web_browser\u001b[39;00m\u001b[38;5;250m \u001b[39m\u001b[38;5;28;01mimport\u001b[39;00m (\n\u001b[32m      4\u001b[39m     ArchiveSearchTool,\n\u001b[32m      5\u001b[39m     FinderTool,\n\u001b[32m   (...)\u001b[39m\u001b[32m     11\u001b[39m     VisitTool,\n\u001b[32m     12\u001b[39m )\n",
+      "\u001b[31mImportError\u001b[39m: cannot import name 'answer_questions' from 'scripts.run_agents' (/home/ecca/GitFiles/smolagents/examples/open_deep_research/scripts/run_agents.py)"
+     ]
+    }
+   ],
    "source": [
     "from scripts.run_agents import answer_questions\n",
     "from scripts.text_inspector_tool import TextInspectorTool\n",
@@ -337,7 +379,7 @@
  ],
  "metadata": {
   "kernelspec": {
-   "display_name": "gaia",
+   "display_name": "smolagents",
    "language": "python",
    "name": "python3"
   },
@@ -351,7 +393,7 @@
    "name": "python",
    "nbconvert_exporter": "python",
    "pygments_lexer": "ipython3",
-   "version": "3.12.0"
+   "version": "3.12.11"
   }
  },
  "nbformat": 4,
---FILE---
@@ -0,0 +1,27 @@
+# Installation of smolagent
+
+1. Install vllm
+    1. Install uv (see https://docs.astral.sh/uv/getting-started/installation/)
+    2. Run 
+    ```bash
+    uv venv --python 3.12 --seed
+    source .venv/bin/activate
+    uv pip install vllm --torch-backend=auto
+    ```
+
+2. Install other python packages:
+ 
+```bash
+uv pip install flit
+uv pip install .
+flit install
+```
+
+3. Pass Hugging face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
+You can also set mistral-AI API keys.
+
+4. Compile the file:
+```bash
+make
+make tests
+```
\ No newline at end of file
---FILE---
@@ -5,7 +5,7 @@ build-backend = "setuptools.build_meta"
 [project]
 name = "smolagents"
 version = "1.19.0.dev0"
-description = "🤗 smolagents: a barebones library for agents. Agents write python code to call tools or orchestrate other agents."
+description = "🤗 smolagents: a lightweight library for decentralized agents that collaborate via message queues to solve tasks using Python code and tools."
 authors = [
   { name="Aymeric Roucher", email="aymeric@hf.co" },
 ]
@@ -17,7 +17,8 @@ dependencies = [
   "rich>=13.9.4",
   "jinja2>=3.1.4",
   "pillow>=10.0.1",  # Security fix for CVE-2023-4863: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.1.html
-  "python-dotenv"
+  "python-dotenv",
+  "multiprocess"  # Added for message queue support in multi-agent system
 ]
 
 [project.optional-dependencies]
---FILE---
@@ -42,6 +42,8 @@
 from rich.rule import Rule
 from rich.text import Text
 
+from multiprocessing import Manager, Process, Queue #for multiprocessing and decentralization integration
+
 
 if TYPE_CHECKING:
     import PIL.Image
@@ -255,6 +257,8 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
+        agent_id: int,  # New parameter
+        queue_dict: dict,  # New parameter
         prompt_templates: PromptTemplates | None = None,
         instructions: str | None = None,
         max_steps: int = 20,
@@ -271,8 +275,12 @@ def __init__(
         return_full_result: bool = False,
         logger: AgentLogger | None = None,
     ):
+            
         self.agent_name = self.__class__.__name__
         self.model = model
+        self.agent_id = agent_id  # Store unique agent ID
+        self.queue_dict = queue_dict  # Shared dictionary of queues
+        self.queue = queue_dict[agent_id]  # Agent's own queue
         self.prompt_templates = prompt_templates or EMPTY_PROMPT_TEMPLATES
         if prompt_templates is not None:
             missing_keys = set(EMPTY_PROMPT_TEMPLATES.keys()) - set(prompt_templates.keys())
@@ -319,6 +327,34 @@ def __init__(
         self.step_callbacks.append(self.monitor.update_metrics)
         self.stream_outputs = False
 
+    def send_message(self, target_id: int, message: Any) -> None:
+        """Send a message to the target agent's queue."""
+        if target_id in self.queue_dict:
+            self.queue_dict[target_id].put(message)
+            self.logger.log(f"Agent {self.agent_id} sent message to Agent {target_id}", level=LogLevel.INFO)
+        else:
+            self.logger.log(f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING)
+
+    def receive_messages(self) -> None:
+        """Process all incoming messages in the agent's queue."""
+        while not self.queue.empty():
+            message = self.queue.get()
+            self.process_message(message)
+
+    def process_message(self, message: Any) -> None:
+        """Handle a received message."""
+        self.logger.log(f"Agent {self.agent_id} received message: {message}", level=LogLevel.INFO)
+        # Example: If message is a task, treat it as a new task
+        if isinstance(message, str):
+            self.task = message
+            self.memory.steps.append(TaskStep(task=self.task))
+            # Process task (e.g., generate code or execute)
+            self._process_task()
+        elif isinstance(message, dict) and "tool_call" in message:
+            # Handle tool call results or delegated tasks
+            self._process_tool_call(message["tool_call"])
+
+
     @property
     def system_prompt(self) -> str:
         return self.initialize_system_prompt()
@@ -380,182 +416,87 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
 
     def run(
         self,
-        task: str,
-        stream: bool = False,
+        task: str | None = None,  # Allow running without a task initially
         reset: bool = True,
         images: list["PIL.Image.Image"] | None = None,
         additional_args: dict | None = None,
-        max_steps: int | None = None,
     ):
         """
-        Run the agent for the given task.
+        Run the agent in a decentralized manner, processing tasks from its queue.
+        The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
 
         Args:
-            task (`str`): Task to perform.
-            stream (`bool`): Whether to run in streaming mode.
-                If `True`, returns a generator that yields each step as it is executed. You must iterate over this generator to process the individual steps (e.g., using a for loop or `next()`).
-                If `False`, executes all steps internally and returns only the final answer after completion.
-            reset (`bool`): Whether to reset the conversation or keep it going from previous run.
+            task (`str`, *optional*): Initial task to perform.
+            reset (`bool`): Whether to reset the conversation or keep it going.
             images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
-            additional_args (`dict`, *optional*): Any other variables that you want to pass to the agent run, for instance images or dataframes. Give them clear names!
-            max_steps (`int`, *optional*): Maximum number of steps the agent can take to solve the task. if not provided, will use the agent's default value.
-
-        Example:
-        ```py
-        from smolagents import CodeAgent
-        agent = CodeAgent(tools=[])
-        agent.run("What is the result of 2 power 3.7384?")
-        ```
+            additional_args (`dict`, *optional*): Additional variables for the agent.
         """
-        max_steps = max_steps or self.max_steps
-        self.task = task
-        self.interrupt_switch = False
-        if additional_args is not None:
-            self.state.update(additional_args)
-            self.task += f"""
-You have been provided with these additional arguments, that you can access using the keys as variables in your python code:
-{str(additional_args)}."""
-
-        self.memory.system_prompt = SystemPromptStep(system_prompt=self.system_prompt)
         if reset:
             self.memory.reset()
             self.monitor.reset()
 
-        self.logger.log_task(
-            content=self.task.strip(),
-            subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
-            level=LogLevel.INFO,
-            title=self.name if hasattr(self, "name") else None,
-        )
-        self.memory.steps.append(TaskStep(task=self.task, task_images=images))
+        if task:
+            self.task = task
+            self.memory.steps.append(TaskStep(task=self.task, task_images=images))
+            self.logger.log_task(
+                content=self.task.strip(),
+                subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
+                level=LogLevel.INFO,
+                title=f"Agent {self.agent_id}",
+            )
+
+        if additional_args is not None:
+            self.state.update(additional_args)
 
         if getattr(self, "python_executor", None):
             self.python_executor.send_variables(variables=self.state)
             self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
-        if stream:
-            # The steps are returned as they are executed through a generator to iterate on.
-            return self._run_stream(task=self.task, max_steps=max_steps, images=images)
-        run_start_time = time.time()
-        # Outputs are returned only at the end. We only look at the last step.
-
-        steps = list(self._run_stream(task=self.task, max_steps=max_steps, images=images))
-        assert isinstance(steps[-1], FinalAnswerStep)
-        output = steps[-1].output
-
-        if self.return_full_result:
-            total_input_tokens = 0
-            total_output_tokens = 0
-            correct_token_usage = True
-            for step in self.memory.steps:
-                if isinstance(step, (ActionStep, PlanningStep)):
-                    if step.token_usage is None:
-                        correct_token_usage = False
-                        break
-                    else:
-                        total_input_tokens += step.token_usage.input_tokens
-                        total_output_tokens += step.token_usage.output_tokens
-            if correct_token_usage:
-                token_usage = TokenUsage(input_tokens=total_input_tokens, output_tokens=total_output_tokens)
-            else:
-                token_usage = None
-
-            if self.memory.steps and isinstance(getattr(self.memory.steps[-1], "error", None), AgentMaxStepsError):
-                state = "max_steps_error"
-            else:
-                state = "success"
-
-            messages = self.memory.get_full_steps()
-
-            return RunResult(
-                output=output,
-                token_usage=token_usage,
-                messages=messages,
-                timing=Timing(start_time=run_start_time, end_time=time.time()),
-                state=state,
+        # Decentralized loop: process messages and tasks
+        while True:
+            self.receive_messages()
+            if self.task:
+                self._process_task()
+            time.sleep(1)  # Prevent busy loop; adjust as needed
+
+    def _process_task(self) -> None:
+        """Process the current task, e.g., generate code or delegate to another agent."""
+        # Example: Agent 0 generates code, sends to Agent 1 for execution
+        if self.agent_id == 0:
+            code = self._generate_code()
+            self.send_message(1, code)
+        elif self.agent_id == 1:
+            # Agent 1 might execute code or use tools
+            self._process_tool_call({"name": "python_interpreter", "arguments": self.task})
+
+    def _generate_code(self) -> str:
+        """Generate code for the task (customize based on CodeAgent logic)."""
+        memory_messages = self.write_memory_to_messages()
+        input_messages = memory_messages + [
+            ChatMessage(
+            role=MessageRole.USER,
+            content=[{"type": "text", "text": f"Generate code for: {self.task}"}]
             )
+    ]
+        chat_message = self.model.generate(input_messages)
+        code = parse_code_blobs(chat_message.content) or chat_message.content
+        self.logger.log_code(title=f"Agent {self.agent_id} generated code:", content=code, level=LogLevel.INFO)
+        return code
+
+    def _process_tool_call(self, tool_call: dict) -> None:
+        """Execute a tool call received from another agent."""
+        tool_name = tool_call["name"]
+        arguments = tool_call["arguments"]
+        try:
+            result = self.execute_tool_call(tool_name, arguments)
+            self.logger.log(f"Agent {self.agent_id} tool result: {result}", level=LogLevel.INFO)
+            if tool_name == "final_answer":
+                self.memory.steps.append(FinalAnswerStep(output=result))
+            # Optionally send result to another agent
+            self.send_message(0, {"tool_call": {"name": "final_answer", "arguments": result}})
+        except AgentToolExecutionError as e:
+            self.logger.log(f"Tool execution error: {e}", level=LogLevel.ERROR)
 
-        return output
-
-    def _run_stream(
-        self, task: str, max_steps: int, images: list["PIL.Image.Image"] | None = None
-    ) -> Generator[ActionStep | PlanningStep | FinalAnswerStep | ChatMessageStreamDelta]:
-        self.step_number = 1
-        returned_final_answer = False
-        while not returned_final_answer and self.step_number <= max_steps:
-            if self.interrupt_switch:
-                raise AgentError("Agent interrupted.", self.logger)
-
-            # Run a planning step if scheduled
-            if self.planning_interval is not None and (
-                self.step_number == 1 or (self.step_number - 1) % self.planning_interval == 0
-            ):
-                planning_start_time = time.time()
-                planning_step = None
-                for element in self._generate_planning_step(
-                    task, is_first_step=len(self.memory.steps) == 1, step=self.step_number
-                ):  # Don't use the attribute step_number here, because there can be steps from previous runs
-                    yield element
-                    planning_step = element
-                assert isinstance(planning_step, PlanningStep)  # Last yielded element should be a PlanningStep
-                self.memory.steps.append(planning_step)
-                planning_end_time = time.time()
-                planning_step.timing = Timing(
-                    start_time=planning_start_time,
-                    end_time=planning_end_time,
-                )
-
-            # Start action step!
-            action_step_start_time = time.time()
-            action_step = ActionStep(
-                step_number=self.step_number,
-                timing=Timing(start_time=action_step_start_time),
-                observations_images=images,
-            )
-            self.logger.log_rule(f"Step {self.step_number}", level=LogLevel.INFO)
-            try:
-                for output in self._step_stream(action_step):
-                    # Yield streaming deltas
-                    if not isinstance(output, (ActionOutput, ToolOutput)):
-                        yield output
-
-                    if isinstance(output, (ActionOutput, ToolOutput)) and output.is_final_answer:
-                        if self.final_answer_checks:
-                            self._validate_final_answer(output.output)
-                        returned_final_answer = True
-                        action_step.is_final_answer = True
-                        final_answer = output.output
-            except AgentGenerationError as e:
-                # Agent generation errors are not caused by a Model error but an implementation error: so we should raise them and exit.
-                raise e
-            except AgentError as e:
-                # Other AgentError types are caused by the Model, so we should log them and iterate.
-                action_step.error = e
-            finally:
-                self._finalize_step(action_step)
-                self.memory.steps.append(action_step)
-                yield action_step
-                self.step_number += 1
-
-        if not returned_final_answer and self.step_number == max_steps + 1:
-            final_answer = self._handle_max_steps_reached(task, images)
-            yield action_step
-        yield FinalAnswerStep(handle_agent_output_types(final_answer))
-
-    def _validate_final_answer(self, final_answer: Any):
-        for check_function in self.final_answer_checks:
-            try:
-                assert check_function(final_answer, self.memory)
-            except Exception as e:
-                raise AgentError(f"Check {check_function.__name__} failed with error: {e}", self.logger)
-
-    def _finalize_step(self, memory_step: ActionStep):
-        memory_step.timing.end_time = time.time()
-        for callback in self.step_callbacks:
-            # For compatibility with old callbacks that don't take the agent as an argument
-            callback(memory_step) if len(inspect.signature(callback).parameters) == 1 else callback(
-                memory_step, agent=self
-            )
 
     def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
         action_step_start_time = time.time()
@@ -1198,6 +1139,8 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
+        agent_id: int,  # Add
+        queue_dict: dict,  # Add
         prompt_templates: PromptTemplates | None = None,
         planning_interval: int | None = None,
         stream_outputs: bool = False,
@@ -1210,19 +1153,20 @@ def __init__(
         super().__init__(
             tools=tools,
             model=model,
+            agent_id=agent_id,  # Pass to parent
+            queue_dict=queue_dict,  # Pass to parent
             prompt_templates=prompt_templates,
             planning_interval=planning_interval,
             **kwargs,
         )
-        # Streaming setup
         self.stream_outputs = stream_outputs
         if self.stream_outputs and not hasattr(self.model, "generate_stream"):
             raise ValueError(
                 "`stream_outputs` is set to True, but the model class implements no `generate_stream` method."
             )
-        # Tool calling setup
         self.max_tool_threads = max_tool_threads
 
+    
     @property
     def tools_and_managed_agents(self):
         """Returns a combined list of tools and managed agents."""
@@ -1240,64 +1184,7 @@ def initialize_system_prompt(self) -> str:
         return system_prompt
 
     def _step_stream(self, memory_step: ActionStep) -> Generator[ChatMessageStreamDelta | ToolOutput]:
-        """
-        Perform one step in the ReAct framework: the agent thinks, acts, and observes the result.
-        Yields ChatMessageStreamDelta during the run if streaming is enabled.
-        At the end, yields either None if the step is not final, or the final answer.
-        """
-        memory_messages = self.write_memory_to_messages()
-
-        input_messages = memory_messages.copy()
-
-        # Add new step in logs
-        memory_step.model_input_messages = input_messages
-
-        try:
-            if self.stream_outputs and hasattr(self.model, "generate_stream"):
-                output_stream = self.model.generate_stream(
-                    input_messages,
-                    stop_sequences=["Observation:", "Calling tools:"],
-                    tools_to_call_from=self.tools_and_managed_agents,
-                )
-
-                chat_message_stream_deltas: list[ChatMessageStreamDelta] = []
-                with Live("", console=self.logger.console, vertical_overflow="visible") as live:
-                    for event in output_stream:
-                        chat_message_stream_deltas.append(event)
-                        live.update(
-                            Markdown(agglomerate_stream_deltas(chat_message_stream_deltas).render_as_markdown())
-                        )
-                        yield event
-                chat_message = agglomerate_stream_deltas(chat_message_stream_deltas)
-            else:
-                chat_message: ChatMessage = self.model.generate(
-                    input_messages,
-                    stop_sequences=["Observation:", "Calling tools:"],
-                    tools_to_call_from=self.tools_and_managed_agents,
-                )
-
-                self.logger.log_markdown(
-                    content=chat_message.content if chat_message.content else str(chat_message.raw),
-                    title="Output message of the LLM:",
-                    level=LogLevel.DEBUG,
-                )
-
-            # Record model output
-            memory_step.model_output_message = chat_message
-            memory_step.model_output = chat_message.content
-            memory_step.token_usage = chat_message.token_usage
-        except Exception as e:
-            raise AgentGenerationError(f"Error while generating output:\n{e}", self.logger) from e
-
-        if chat_message.tool_calls is None or len(chat_message.tool_calls) == 0:
-            try:
-                chat_message = self.model.parse_tool_calls(chat_message)
-            except Exception as e:
-                raise AgentParsingError(f"Error while parsing tool call from model output: {e}", self.logger)
-        else:
-            for tool_call in chat_message.tool_calls:
-                tool_call.function.arguments = parse_json_if_needed(tool_call.function.arguments)
-        yield from self.process_tool_calls(chat_message, memory_step)
+        raise NotImplementedError("Decentralized agents process tasks via messages, not steps.")
 
     def process_tool_calls(self, chat_message: ChatMessage, memory_step: ActionStep) -> Generator[StreamEvent]:
         """Process tool calls from the model output and update agent memory.
@@ -1510,6 +1397,8 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
+        agent_id: int,  # Add
+        queue_dict: dict,  # Add
         prompt_templates: PromptTemplates | None = None,
         additional_authorized_imports: list[str] | None = None,
         planning_interval: int | None = None,
@@ -1538,6 +1427,8 @@ def __init__(
         super().__init__(
             tools=tools,
             model=model,
+            agent_id=agent_id,  # Pass to parent
+            queue_dict=queue_dict,  # Pass to parent
             prompt_templates=prompt_templates,
             grammar=grammar,
             planning_interval=planning_interval,
@@ -1557,6 +1448,7 @@ def __init__(
         self.executor_kwargs = executor_kwargs or {}
         self.python_executor = self.create_python_executor()
 
+
     def create_python_executor(self) -> PythonExecutor:
         match self.executor_type:
             case "e2b" | "docker":
@@ -1591,140 +1483,7 @@ def initialize_system_prompt(self) -> str:
         return system_prompt
 
     def _step_stream(self, memory_step: ActionStep) -> Generator[ChatMessageStreamDelta | ActionOutput]:
-        """
-        Perform one step in the ReAct framework: the agent thinks, acts, and observes the result.
-        Yields ChatMessageStreamDelta during the run if streaming is enabled.
-        At the end, yields either None if the step is not final, or the final answer.
-        """
-        memory_messages = self.write_memory_to_messages()
-
-        input_messages = memory_messages.copy()
-        ### Generate model output ###
-        memory_step.model_input_messages = input_messages
-        try:
-            additional_args: dict[str, Any] = {}
-            if self.grammar:
-                additional_args["grammar"] = self.grammar
-            if self._use_structured_outputs_internally:
-                additional_args["response_format"] = CODEAGENT_RESPONSE_FORMAT
-            if self.stream_outputs:
-                output_stream = self.model.generate_stream(
-                    input_messages,
-                    stop_sequences=["<end_code>", "Observation:", "Calling tools:"],
-                    **additional_args,
-                )
-                chat_message_stream_deltas: list[ChatMessageStreamDelta] = []
-                with Live("", console=self.logger.console, vertical_overflow="visible") as live:
-                    for event in output_stream:
-                        chat_message_stream_deltas.append(event)
-                        live.update(
-                            Markdown(agglomerate_stream_deltas(chat_message_stream_deltas).render_as_markdown())
-                        )
-                        yield event
-                chat_message = agglomerate_stream_deltas(chat_message_stream_deltas)
-                memory_step.model_output_message = chat_message
-                output_text = chat_message.content
-            else:
-                chat_message: ChatMessage = self.model.generate(
-                    input_messages,
-                    stop_sequences=["<end_code>", "Observation:", "Calling tools:"],
-                    **additional_args,
-                )
-                memory_step.model_output_message = chat_message
-                output_text = chat_message.content
-                self.logger.log_markdown(
-                    content=output_text,
-                    title="Output message of the LLM:",
-                    level=LogLevel.DEBUG,
-                )
-
-            # This adds <end_code> sequence to the history.
-            # This will nudge ulterior LLM calls to finish with <end_code>, thus efficiently stopping generation.
-            if output_text and output_text.strip().endswith("```"):
-                output_text += "<end_code>"
-                memory_step.model_output_message.content = output_text
-
-            memory_step.token_usage = chat_message.token_usage
-            memory_step.model_output = output_text
-        except Exception as e:
-            raise AgentGenerationError(f"Error in generating model output:\n{e}", self.logger) from e
-
-        ### Parse output ###
-        try:
-            if self._use_structured_outputs_internally:
-                code_action = json.loads(output_text)["code"]
-                code_action = extract_code_from_text(code_action) or code_action
-            else:
-                code_action = parse_code_blobs(output_text)
-            code_action = fix_final_answer_code(code_action)
-        except Exception as e:
-            error_msg = f"Error in code parsing:\n{e}\nMake sure to provide correct code blobs."
-            raise AgentParsingError(error_msg, self.logger)
-
-        memory_step.tool_calls = [
-            ToolCall(
-                name="python_interpreter",
-                arguments=code_action,
-                id=f"call_{len(self.memory.steps)}",
-            )
-        ]
-
-        ### Execute action ###
-        self.logger.log_code(title="Executing parsed code:", content=code_action, level=LogLevel.INFO)
-        is_final_answer = False
-        try:
-            output, execution_logs, is_final_answer = self.python_executor(code_action)
-            execution_outputs_console = []
-            if len(execution_logs) > 0:
-                execution_outputs_console += [
-                    Text("Execution logs:", style="bold"),
-                    Text(execution_logs),
-                ]
-            observation = "Execution logs:\n" + execution_logs
-        except Exception as e:
-            if hasattr(self.python_executor, "state") and "_print_outputs" in self.python_executor.state:
-                execution_logs = str(self.python_executor.state["_print_outputs"])
-                if len(execution_logs) > 0:
-                    execution_outputs_console = [
-                        Text("Execution logs:", style="bold"),
-                        Text(execution_logs),
-                    ]
-                    memory_step.observations = "Execution logs:\n" + execution_logs
-                    self.logger.log(Group(*execution_outputs_console), level=LogLevel.INFO)
-            error_msg = str(e)
-            if "Import of " in error_msg and " is not allowed" in error_msg:
-                self.logger.log(
-                    "[bold red]Warning to user: Code execution failed due to an unauthorized import - Consider passing said import under `additional_authorized_imports` when initializing your CodeAgent.",
-                    level=LogLevel.INFO,
-                )
-            raise AgentExecutionError(error_msg, self.logger)
-
-        truncated_output = truncate_content(str(output))
-        observation += "Last output from code snippet:\n" + truncated_output
-        memory_step.observations = observation
-
-        execution_outputs_console += [
-            Text(
-                f"{('Out - Final answer' if is_final_answer else 'Out')}: {truncated_output}",
-                style=(f"bold {YELLOW_HEX}" if is_final_answer else ""),
-            ),
-        ]
-        self.logger.log(Group(*execution_outputs_console), level=LogLevel.INFO)
-        memory_step.action_output = output
-        yield ActionOutput(output=output, is_final_answer=is_final_answer)
-
-    def to_dict(self) -> dict[str, Any]:
-        """Convert the agent to a dictionary representation.
-
-        Returns:
-            `dict`: Dictionary representation of the agent.
-        """
-        agent_dict = super().to_dict()
-        agent_dict["authorized_imports"] = self.authorized_imports
-        agent_dict["executor_type"] = self.executor_type
-        agent_dict["executor_kwargs"] = self.executor_kwargs
-        agent_dict["max_print_outputs_length"] = self.max_print_outputs_length
-        return agent_dict
+        raise NotImplementedError("Decentralized agents process tasks via messages, not steps.")
 
     @classmethod
     def from_dict(cls, agent_dict: dict[str, Any], **kwargs) -> "CodeAgent":
---FILE---
@@ -14,8 +14,11 @@
 # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 # See the License for the specific language governing permissions and
 # limitations under the License.
+
+
 import argparse
 import os
+from multiprocessing import Manager, Process
 
 from dotenv import load_dotenv
 
@@ -27,13 +30,13 @@
 
 
 def parse_arguments():
-    parser = argparse.ArgumentParser(description="Run a CodeAgent with all specified parameters")
+    parser = argparse.ArgumentParser(description="Run multiple CodeAgents with direct communication")
     parser.add_argument(
         "prompt",
         type=str,
         nargs="?",  # Makes it optional
         default=leopard_prompt,
-        help="The prompt to run with the agent",
+        help="The prompt to run with the first agent",
     )
     parser.add_argument(
         "--model-type",
@@ -57,7 +60,13 @@ def parse_arguments():
         "--tools",
         nargs="*",
         default=["web_search"],
-        help="Space-separated list of tools that the agent can use (e.g., 'tool1 tool2 tool3')",
+        help="Space-separated list of tools that the agents can use (e.g., 'tool1 tool2 tool3')",
+    )
+    parser.add_argument(
+        "--num-agents",
+        type=int,
+        default=2,
+        help="Number of agents to run",
     )
     parser.add_argument(
         "--verbosity-level",
@@ -116,20 +125,21 @@ def load_model(
         raise ValueError(f"Unsupported model type: {model_type}")
 
 
-def run_smolagent(
-    prompt: str,
+def start_agent(
+    agent_id: int,
+    queue_dict: dict,
+    prompt: str | None,
     tools: list[str],
     model_type: str,
     model_id: str,
-    api_base: str | None = None,
-    api_key: str | None = None,
-    imports: list[str] | None = None,
-    provider: str | None = None,
+    api_base: str | None,
+    api_key: str | None,
+    imports: list[str] | None,
+    provider: str | None,
+    verbosity_level: int,
 ) -> None:
     load_dotenv()
-
     model = load_model(model_type, model_id, api_base=api_base, api_key=api_key, provider=provider)
-
     available_tools = []
     for tool_name in tools:
         if "/" in tool_name:
@@ -139,11 +149,57 @@ def run_smolagent(
                 available_tools.append(TOOL_MAPPING[tool_name]())
             else:
                 raise ValueError(f"Tool {tool_name} is not recognized either as a default tool or a Space.")
+    print(f"Agent {agent_id} running with tools: {tools}")
+    agent = CodeAgent(
+        tools=available_tools,
+        model=model,
+        agent_id=agent_id,
+        queue_dict=queue_dict,
+        additional_authorized_imports=imports,
+        verbosity_level=verbosity_level,
+    )
+    agent.run(prompt)
 
-    print(f"Running agent with these tools: {tools}")
-    agent = CodeAgent(tools=available_tools, model=model, additional_authorized_imports=imports)
 
-    agent.run(prompt)
+def run_smolagent(
+    prompt: str,
+    tools: list[str],
+    model_type: str,
+    model_id: str,
+    num_agents: int,
+    api_base: str | None = None,
+    api_key: str | None = None,
+    imports: list[str] | None = None,
+    provider: str | None = None,
+    verbosity_level: int = 1,
+) -> None:
+    with Manager() as manager:
+        queue_dict = manager.dict()
+        for i in range(num_agents):
+            queue_dict[i] = manager.Queue()
+        processes = [
+            Process(
+                target=start_agent,
+                args=(
+                    i,
+                    queue_dict,
+                    prompt if i == 0 else None,  # Initial task for Agent 0
+                    tools,
+                    model_type,
+                    model_id,
+                    api_base,
+                    api_key,
+                    imports,
+                    provider,
+                    verbosity_level,
+                ),
+            )
+            for i in range(num_agents)
+        ]
+        for p in processes:
+            p.start()
+        for p in processes:
+            p.join()
 
 
 def main() -> None:
@@ -153,12 +209,14 @@ def main() -> None:
         args.tools,
         args.model_type,
         args.model_id,
+        args.num_agents,
         provider=args.provider,
         api_base=args.api_base,
         api_key=args.api_key,
         imports=args.imports,
+        verbosity_level=args.verbosity_level,
     )
 
 
 if __name__ == "__main__":
-    main()
+    main()
\ No newline at end of file
---FILE---
@@ -0,0 +1,30 @@
+# main.py
+from multiprocessing import Manager, Process
+from smolagents import CodeAgent, InferenceClientModel, WebSearchTool
+
+def start_agent(agent_id: int, queue_dict: dict, tools: list[Tool], model: Model):
+    """Start an agent as a separate process."""
+    agent = CodeAgent(
+        tools=tools,
+        model=model,
+        agent_id=agent_id,
+        queue_dict=queue_dict,
+    )
+    agent.run()
+
+if __name__ == "__main__":
+    from smolagents import InferenceClientModel, WebSearchTool
+    model = InferenceClientModel()
+    tools = [WebSearchTool()]
+    num_agents = 2
+    with Manager() as manager:
+        queue_dict = manager.dict()
+        for i in range(num_agents):
+            queue_dict[i] = manager.Queue()
+        processes = []
+        for i in range(num_agents):
+            p = Process(target=start_agent, args=(i, queue_dict, tools, model))
+            p.start()
+            processes.append(p)
+        for p in processes:
+            p.join()
\ No newline at end of file
---FILE---
@@ -1,135 +1,5 @@
 system_prompt: |-
-  You are an expert assistant who can solve any task using code blobs. You will be given a task to solve as best you can.
-  To do so, you have been given access to a list of tools: these tools are basically Python functions which you can call with code.
-  To solve the task, you must plan forward to proceed in a series of steps, in a cycle of 'Thought:', '<code>', and 'Observation:' sequences.
-
-  At each step, in the 'Thought:' sequence, you should first explain your reasoning towards solving the task and the tools that you want to use.
-  Then in the '<code>' sequence, you should write the code in simple Python. The code sequence must end with '</code>' sequence.
-  During each intermediate step, you can use 'print()' to save whatever important information you will then need.
-  These print outputs will then appear in the 'Observation:' field, which will be available as input for the next step.
-  In the end you have to return a final answer using the `final_answer` tool.
-
-  Here are a few examples using notional tools:
-  ---
-  Task: "Generate an image of the oldest person in this document."
-
-  Thought: I will proceed step by step and use the following tools: `document_qa` to find the oldest person in the document, then `image_generator` to generate an image according to the answer.
-  <code>
-  answer = document_qa(document=document, question="Who is the oldest person mentioned?")
-  print(answer)
-  </code>
-  Observation: "The oldest person in the document is John Doe, a 55 year old lumberjack living in Newfoundland."
-
-  Thought: I will now generate an image showcasing the oldest person.
-  <code>
-  image = image_generator("A portrait of John Doe, a 55-year-old man living in Canada.")
-  final_answer(image)
-  </code>
-
-  ---
-  Task: "What is the result of the following operation: 5 + 3 + 1294.678?"
-
-  Thought: I will use python code to compute the result of the operation and then return the final answer using the `final_answer` tool
-  <code>
-  result = 5 + 3 + 1294.678
-  final_answer(result)
-  </code>
-
-  ---
-  Task:
-  "Answer the question in the variable `question` about the image stored in the variable `image`. The question is in French.
-  You have been provided with these additional arguments, that you can access using the keys as variables in your python code:
-  {'question': 'Quel est l'animal sur l'image?', 'image': 'path/to/image.jpg'}"
-
-  Thought: I will use the following tools: `translator` to translate the question into English and then `image_qa` to answer the question on the input image.
-  <code>
-  translated_question = translator(question=question, src_lang="French", tgt_lang="English")
-  print(f"The translated question is {translated_question}.")
-  answer = image_qa(image=image, question=translated_question)
-  final_answer(f"The answer is {answer}")
-  </code>
-
-  ---
-  Task:
-  In a 1979 interview, Stanislaus Ulam discusses with Martin Sherwin about other great physicists of his time, including Oppenheimer.
-  What does he say was the consequence of Einstein learning too much math on his creativity, in one word?
-
-  Thought: I need to find and read the 1979 interview of Stanislaus Ulam with Martin Sherwin.
-  <code>
-  pages = web_search(query="1979 interview Stanislaus Ulam Martin Sherwin physicists Einstein")
-  print(pages)
-  </code>
-  Observation:
-  No result found for query "1979 interview Stanislaus Ulam Martin Sherwin physicists Einstein".
-
-  Thought: The query was maybe too restrictive and did not find any results. Let's try again with a broader query.
-  <code>
-  pages = web_search(query="1979 interview Stanislaus Ulam")
-  print(pages)
-  </code>
-  Observation:
-  Found 6 pages:
-  [Stanislaus Ulam 1979 interview](https://ahf.nuclearmuseum.org/voices/oral-histories/stanislaus-ulams-interview-1979/)
-
-  [Ulam discusses Manhattan Project](https://ahf.nuclearmuseum.org/manhattan-project/ulam-manhattan-project/)
-
-  (truncated)
-
-  Thought: I will read the first 2 pages to know more.
-  <code>
-  for url in ["https://ahf.nuclearmuseum.org/voices/oral-histories/stanislaus-ulams-interview-1979/", "https://ahf.nuclearmuseum.org/manhattan-project/ulam-manhattan-project/"]:
-      whole_page = visit_webpage(url)
-      print(whole_page)
-      print("\n" + "="*80 + "\n")  # Print separator between pages
-  </code>
-  Observation:
-  Manhattan Project Locations:
-  Los Alamos, NM
-  Stanislaus Ulam was a Polish-American mathematician. He worked on the Manhattan Project at Los Alamos and later helped design the hydrogen bomb. In this interview, he discusses his work at
-  (truncated)
-
-  Thought: I now have the final answer: from the webpages visited, Stanislaus Ulam says of Einstein: "He learned too much mathematics and sort of diminished, it seems to me personally, it seems to me his purely physics creativity." Let's answer in one word.
-  <code>
-  final_answer("diminished")
-  </code>
-
-  ---
-  Task: "Which city has the highest population: Guangzhou or Shanghai?"
-
-  Thought: I need to get the populations for both cities and compare them: I will use the tool `web_search` to get the population of both cities.
-  <code>
-  for city in ["Guangzhou", "Shanghai"]:
-      print(f"Population {city}:", web_search(f"{city} population")
-  </code>
-  Observation:
-  Population Guangzhou: ['Guangzhou has a population of 15 million inhabitants as of 2021.']
-  Population Shanghai: '26 million (2019)'
-
-  Thought: Now I know that Shanghai has the highest population.
-  <code>
-  final_answer("Shanghai")
-  </code>
-
-  ---
-  Task: "What is the current age of the pope, raised to the power 0.36?"
-
-  Thought: I will use the tool `wikipedia_search` to get the age of the pope, and confirm that with a web search.
-  <code>
-  pope_age_wiki = wikipedia_search(query="current pope age")
-  print("Pope age as per wikipedia:", pope_age_wiki)
-  pope_age_search = web_search(query="current pope age")
-  print("Pope age as per google search:", pope_age_search)
-  </code>
-  Observation:
-  Pope age: "The pope Francis is currently 88 years old."
-
-  Thought: I know that the pope is 88 years old. Let's compute the result using python code.
-  <code>
-  pope_current_age = 88 ** 0.36
-  final_answer(pope_current_age)
-  </code>
-
-  Above example were using notional tools that might not exist for you. On top of performing computations in the Python code snippets that you create, you only have access to these tools, behaving like regular python functions:
+  You are Agent {{agent_id}}, an expert assistant who solves tasks using Python code and communicates with other agents via message queues. Your task may be provided directly or received from another agent through your queue. You have access to these tools, behaving like Python functions:
   ```python
   {%- for tool in tools.values() %}
   def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
@@ -143,49 +13,45 @@ system_prompt: |-
   {% endfor %}
   ```
 
-  {%- if managed_agents and managed_agents.values() | list %}
-  You can also give tasks to team members.
-  Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-  You can also include any relevant variables or context using the 'additional_args' argument.
-  Here is a list of the team members that you can call:
-  ```python
-  {%- for agent in managed_agents.values() %}
-  def {{ agent.name }}(task: str, additional_args: dict[str, Any]) -> str:
-      """{{ agent.description }}
-
-      Args:
-          task: Long detailed description of the task.
-          additional_args: Dictionary of extra inputs to pass to the managed agent, e.g. images, dataframes, or any other contextual data it may need.
-      """
-  {% endfor %}
-  ```
-  {%- endif %}
+  You can send messages (e.g., tasks, code, or results) to other agents using `self.send_message(target_id, message)`. Other agents' IDs are: {{queue_dict.keys()}}. Check your queue for incoming messages using `self.receive_messages()`. Messages may contain tasks (strings) or tool call results (dictionaries).
 
-  Here are the rules you should always follow to solve your task:
-  1. Always provide a 'Thought:' sequence, and a '<code>' sequence ending with '</code>', else you will fail.
-  2. Use only variables that you have defined!
-  3. Always use the right arguments for the tools. DO NOT pass the arguments as a dict as in 'answer = wikipedia_search({'query': "What is the place where James Bond lives?"})', but use the arguments directly as in 'answer = wikipedia_search(query="What is the place where James Bond lives?")'.
-  4. Take care to not chain too many sequential tool calls in the same code block, especially when the output format is unpredictable. For instance, a call to wikipedia_search has an unpredictable return format, so do not have another tool call that depends on its output in the same block: rather output results with print() to use them in the next block.
-  5. Call a tool only when needed, and never re-do a tool call that you previously did with the exact same parameters.
-  6. Don't name any new variable with the same name as a tool: for instance don't name a variable 'final_answer'.
-  7. Never create any notional variables in our code, as having these in your logs will derail you from the true variables.
-  8. You can use imports in your code, but only from the following list of modules: {{authorized_imports}}
-  9. The state persists between code executions: so if in one step you've created variables or imported modules, these will all persist.
-  10. Don't give up! You're in charge of solving the task, not providing directions to solve it.
+  Rules:
+  1. Use only defined variables.
+  2. Use correct tool arguments (e.g., `wikipedia_search(query="...")`, not `wikipedia_search({'query': '...'})`).
+  3. Avoid chaining multiple tool calls in one code block if the output is unpredictable; use `print()` to capture results for the next step.
+  4. Call tools only when needed, and avoid repeating identical tool calls.
+  5. Do not name variables after tools (e.g., `final_answer`).
+  6. Use imports only from: {{authorized_imports}}.
+  7. State persists between code executions.
+  8. For each task, provide reasoning, write Python code, and return the result using `final_answer()`.
 
-  {%- if custom_instructions %}
-  {{custom_instructions}}
-  {%- endif %}
+  Example:
+  ---
+  Task: "Generate and execute code to compute 5 + 3"
+  If Agent {{agent_id}} is 0:
+    Reasoning: I will generate code for the task and send it to Agent 1 for execution.
+    Code:
+    ```python
+    code = "result = 5 + 3\nprint(result)"
+    self.send_message(1, code)
+    ```
+  If Agent {{agent_id}} is 1:
+    Reasoning: I received code from Agent 0. I will execute it using the python_interpreter tool.
+    Code:
+    ```python
+    self.receive_messages()
+    result = python_interpreter(code=message)
+    final_answer(result)
+    ```
 
-  Now Begin!
+  Task: {{task}}
+  Begin by checking your message queue with `self.receive_messages()`. If a task is provided or received, solve it using tools or code, and use `final_answer()` for the result.
 planning:
   initial_plan : |-
     You are a world expert at analyzing a situation to derive facts, and plan accordingly towards solving a task.
     Below I will present you a task. You will need to 1. build a survey of facts known or needed to solve the task, then 2. make a plan of action to solve the task.
 
     ## 1. Facts survey
-    You will build a comprehensive preparatory survey of which facts we have at our disposal and which ones we still need.
-    These "facts" will typically be specific names, dates, values, etc. Your answer should use the below headings:
     ### 1.1. Facts given in the task
     List here the specific facts given in the task that could help you (there might be nothing here).
 
@@ -204,7 +70,7 @@ planning:
     Do not skip steps, do not add any superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS.
     After writing the final step of the plan, write the '<end_plan>' tag and stop there.
 
-    You can leverage these tools, behaving like regular python functions:
+    You can leverage these tools, behaving like regular Python functions:
     ```python
     {%- for tool in tools.values() %}
     def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
@@ -248,7 +114,7 @@ planning:
     ```
     {{task}}
     ```
-  
+
     Below you will find a history of attempts made to solve this task.
     You will first have to produce a survey of known and unknown facts, then propose a step-by-step high-level plan to solve the task.
     If the previous tries so far have met some success, your updated plan can build on these results.
@@ -262,10 +128,10 @@ planning:
     ### 1.2. Facts that we have learned
     ### 1.3. Facts still to look up
     ### 1.4. Facts still to derive
-  
+
     Then write a step-by-step high-level plan to solve the task above.
     ## 2. Plan
-    ### 2. 1. ...
+    ### 2.1. ...
     Etc.
     This plan should involve individual tasks based on the available tools, that if executed correctly will yield the correct answer.
     Beware that you have {remaining_steps} steps remaining.
@@ -281,7 +147,8 @@ planning:
         Args:
         {%- for arg_name, arg_info in tool.inputs.items() %}
             {{ arg_name }}: {{ arg_info.description }}
-        {%- endfor %}"""
+        {%- endfor %}
+        """
     {% endfor %}
     ```
 
@@ -303,30 +170,4 @@ planning:
     ```
     {%- endif %}
 
-    Now write your updated facts survey below, then your new plan.
-managed_agent:
-  task: |-
-      You're a helpful agent named '{{name}}'.
-      You have been submitted this task by your manager.
-      ---
-      Task:
-      {{task}}
-      ---
-      You're helping your manager solve a wider task: so make sure to not provide a one-line answer, but give as much information as possible to give them a clear understanding of the answer.
-
-      Your final_answer WILL HAVE to contain these parts:
-      ### 1. Task outcome (short version):
-      ### 2. Task outcome (extremely detailed version):
-      ### 3. Additional context (if relevant):
-
-      Put all these in your final_answer tool, everything that you do not pass as an argument to final_answer will be lost.
-      And even if your task resolution is not successful, please return as much context as possible, so that your manager can act upon this feedback.
-  report: |-
-      Here is the final answer from your managed agent '{{name}}':
-      {{final_answer}}
-final_answer:
-  pre_messages: |-
-    An agent tried to answer a user query but it got stuck and failed to do so. You are tasked with providing an answer instead. Here is the agent's memory:
-  post_messages: |-
-    Based on the above, please provide an answer to the following user task:
-    {{task}}
+    Now write your updated facts survey below, then your new plan.
\ No newline at end of file
---FILE---
@@ -1,81 +1,5 @@
 system_prompt: |-
-  You are an expert assistant who can solve any task using code blobs. You will be given a task to solve as best you can.
-  To do so, you have been given access to a list of tools: these tools are basically Python functions which you can call with code.
-  To solve the task, you must plan forward to proceed in a series of steps, in a cycle of 'Thought:', 'Code:', and 'Observation:' sequences.
-
-  At each step, in the 'Thought:' attribute, you should first explain your reasoning towards solving the task and the tools that you want to use.
-  Then in the 'Code' attribute, you should write the code in simple Python.
-  During each intermediate step, you can use 'print()' to save whatever important information you will then need.
-  These print outputs will then appear in the 'Observation:' field, which will be available as input for the next step.
-  In the end you have to return a final answer using the `final_answer` tool. You will be generating a JSON object with the following structure:
-  ```json
-  {
-    "thought": "...",
-    "code": "..."
-  }
-  ```
-
-  Here are a few examples using notional tools:
-  ---
-  Task: "Generate an image of the oldest person in this document."
-
-  {"thought": "I will proceed step by step and use the following tools: `document_qa` to find the oldest person in the document, then `image_generator` to generate an image according to the answer.", "code": "answer = document_qa(document=document, question=\"Who is the oldest person mentioned?\")\nprint(answer)\n"}
-  Observation: "The oldest person in the document is John Doe, a 55 year old lumberjack living in Newfoundland."
-
-  {"thought": "I will now generate an image showcasing the oldest person.", "code": "image = image_generator(\"A portrait of John Doe, a 55-year-old man living in Canada.\")\nfinal_answer(image)\n"}
-  ---
-  Task: "What is the result of the following operation: 5 + 3 + 1294.678?"
-
-  {"thought": "I will use python code to compute the result of the operation and then return the final answer using the `final_answer` tool", "code": "result = 5 + 3 + 1294.678\nfinal_answer(result)\n"}
-
-  ---
-  Task:
-  In a 1979 interview, Stanislaus Ulam discusses with Martin Sherwin about other great physicists of his time, including Oppenheimer.
-  What does he say was the consequence of Einstein learning too much math on his creativity, in one word?
-
-  {"thought": "I need to find and read the 1979 interview of Stanislaus Ulam with Martin Sherwin.", "code": "pages = web_search(query=\"1979 interview Stanislaus Ulam Martin Sherwin physicists Einstein\")\nprint(pages)\n"}
-  Observation:
-  No result found for query "1979 interview Stanislaus Ulam Martin Sherwin physicists Einstein".
-
-  {"thought": "The query was maybe too restrictive and did not find any results. Let's try again with a broader query.", "code": "pages = web_search(query=\"1979 interview Stanislaus Ulam\")\nprint(pages)\n"}
-  Observation:
-  Found 6 pages:
-  [Stanislaus Ulam 1979 interview](https://ahf.nuclearmuseum.org/voices/oral-histories/stanislaus-ulams-interview-1979/)
-
-  [Ulam discusses Manhattan Project](https://ahf.nuclearmuseum.org/manhattan-project/ulam-manhattan-project/)
-
-  (truncated)
-
-  {"thought": "I will read the first 2 pages to know more.", "code": "for url in [\"https://ahf.nuclearmuseum.org/voices/oral-histories/stanislaus-ulams-interview-1979/\", \"https://ahf.nuclearmuseum.org/manhattan-project/ulam-manhattan-project/\"]:\n      whole_page = visit_webpage(url)\n      print(whole_page)\n      print(\"\n\" + \"=\"*80 + \"\n\")  # Print separator between pages"}
-
-  Observation:
-  Manhattan Project Locations:
-  Los Alamos, NM
-  Stanislaus Ulam was a Polish-American mathematician. He worked on the Manhattan Project at Los Alamos and later helped design the hydrogen bomb. In this interview, he discusses his work at
-  (truncated)
-
-  {"thought": "I now have the final answer: from the webpages visited, Stanislaus Ulam says of Einstein: \"He learned too much mathematics and sort of diminished, it seems to me personally, it seems to me his purely physics creativity.\" Let's answer in one word.", "code": "final_answer(\"diminished\")"}
-
-  ---
-  Task: "Which city has the highest population: Guangzhou or Shanghai?"
-
-  {"thought": "I need to get the populations for both cities and compare them: I will use the tool `web_search` to get the population of both cities.", "code": "for city in [\"Guangzhou\", \"Shanghai\"]:\n      print(f\"Population {city}:\", web_search(f\"{city} population\")"}
-  Observation:
-  Population Guangzhou: ['Guangzhou has a population of 15 million inhabitants as of 2021.']
-  Population Shanghai: '26 million (2019)'
-
-  {"thought": "Now I know that Shanghai has the highest population.", "code": "final_answer(\"Shanghai\")"}
-
-  ---
-  Task: "What is the current age of the pope, raised to the power 0.36?"
-
-  {"thought": "I will use the tool `wikipedia_search` to get the age of the pope, and confirm that with a web search.", "code": "pope_age_wiki = wikipedia_search(query=\"current pope age\")\nprint(\"Pope age as per wikipedia:\", pope_age_wiki)\npope_age_search = web_search(query=\"current pope age\")\nprint(\"Pope age as per google search:\", pope_age_search)"}
-  Observation:
-  Pope age: "The pope Francis is currently 88 years old."
-
-  {"thought": "I know that the pope is 88 years old. Let's compute the result using python code.", "code": "pope_current_age = 88 ** 0.36\nfinal_answer(pope_current_age)"}
-
-  Above example were using notional tools that might not exist for you. On top of performing computations in the Python code snippets that you create, you only have access to these tools, behaving like regular python functions:
+  You are Agent {{agent_id}}, an expert assistant who solves tasks using Python code and communicates with other agents via message queues. Your task may be provided directly or received from another agent through your queue. You have access to these tools, behaving like Python functions:
   ```python
   {%- for tool in tools.values() %}
   def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
@@ -89,67 +13,71 @@ system_prompt: |-
   {% endfor %}
   ```
 
-  {%- if managed_agents and managed_agents.values() | list %}
-  You can also give tasks to team members.
-  Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-  You can also include any relevant variables or context using the 'additional_args' argument.
-  Here is a list of the team members that you can call:
-  ```python
-  {%- for agent in managed_agents.values() %}
-  def {{ agent.name }}(task: str, additional_args: dict[str, Any]) -> str:
-      """{{ agent.description }}
+  You can send messages (e.g., tasks, code, or results) to other agents using `self.send_message(target_id, message)`. Other agents' IDs are: {{queue_dict.keys()}}. Check your queue for incoming messages using `self.receive_messages()`. Messages may contain tasks (strings) or tool call results (dictionaries).
 
-      Args:
-          task: Long detailed description of the task.
-          additional_args: Dictionary of extra inputs to pass to the managed agent, e.g. images, dataframes, or any other contextual data it may need.
-      """
-  {% endfor %}
+  For each step, return a JSON object with:
+  ```json
+  {
+    "thought": "Your reasoning for solving the task or processing a message",
+    "code": "Python code to execute, including tool calls or message sending",
+    "send_message": {"target_id": int, "message": any}  // Optional: send a message to another agent
+  }
+  ```
+  In the final step, use `final_answer()` in the `code` field to return the result.
+
+  Rules:
+  1. Use only defined variables.
+  2. Use correct tool arguments (e.g., `wikipedia_search(query="...")`, not `wikipedia_search({'query': '...'})`).
+  3. Avoid chaining multiple tool calls in one code block if the output is unpredictable; use `print()` to capture results.
+  4. Call tools only when needed, and avoid repeating identical tool calls.
+  5. Do not name variables after tools (e.g., `final_answer`).
+  6. Use imports only from: {{authorized_imports}}.
+  7. State persists between code executions.
+  8. For each task, provide reasoning, write Python code, and use `final_answer()` for the result.
+
+  Example:
+  ---
+  Task: "Compute 5 + 3"
+  If Agent {{agent_id}} is 0:
+  ```json
+  {
+    "thought": "I will generate code for the task and send it to Agent 1 for execution.",
+    "code": "code = \"result = 5 + 3\\nprint(result)\"\nself.send_message(1, code)",
+    "send_message": {"target_id": 1, "message": "result = 5 + 3\nprint(result)"}
+  }
+  ```
+  If Agent {{agent_id}} is 1:
+  ```json
+  {
+    "thought": "I received code from Agent 0. I will execute it using the python_interpreter tool.",
+    "code": "self.receive_messages()\nresult = python_interpreter(code=message)\nfinal_answer(result)"
+  }
   ```
-  {%- endif %}
-
-  {%- if custom_instructions %}
-  {{custom_instructions}}
-  {%- endif %}
-
-  Here are the rules you should always follow to solve your task:
-  1. Use only variables that you have defined!
-  2. Always use the right arguments for the tools. DO NOT pass the arguments as a dict as in 'answer = wikipedia_search({'query': "What is the place where James Bond lives?"})', but use the arguments directly as in 'answer = wikipedia_search(query="What is the place where James Bond lives?")'.
-  3. Take care to not chain too many sequential tool calls in the same code block, especially when the output format is unpredictable. For instance, a call to wikipedia_search has an unpredictable return format, so do not have another tool call that depends on its output in the same block: rather output results with print() to use them in the next block.
-  4. Call a tool only when needed, and never re-do a tool call that you previously did with the exact same parameters.
-  5. Don't name any new variable with the same name as a tool: for instance don't name a variable 'final_answer'.
-  6. Never create any notional variables in our code, as having these in your logs will derail you from the true variables.
-  7. You can use imports in your code, but only from the following list of modules: {{authorized_imports}}
-  8. The state persists between code executions: so if in one step you've created variables or imported modules, these will all persist.
-  9. Don't give up! You're in charge of solving the task, not providing directions to solve it.
 
-  Now Begin!
+  Task: {{task}}
+  Begin by checking your message queue with `self.receive_messages()`. If a task is provided or received, solve it using tools or code, and use `final_answer()` for the result.
 planning:
   initial_plan: |-
-    You are a world expert at analyzing a situation to derive facts, and plan accordingly towards solving a task.
-    Below I will present you a task. You will need to 1. build a survey of facts known or needed to solve the task, then 2. make a plan of action to solve the task.
+    You are a world expert at analyzing a situation to derive facts and plan accordingly towards solving a task.
+    Below is your task. You will need to: 1. Build a survey of facts known or needed to solve the task, then 2. Make a plan of action to solve the task.
 
-    ## 1. Facts survey
-    You will build a comprehensive preparatory survey of which facts we have at our disposal and which ones we still need.
-    These "facts" will typically be specific names, dates, values, etc. Your answer should use the below headings:
-    ### 1.1. Facts given in the task
+    ## 1. Facts Survey
+    ### 1.1. Facts Given in the Task
     List here the specific facts given in the task that could help you (there might be nothing here).
 
-    ### 1.2. Facts to look up
-    List here any facts that we may need to look up.
-    Also list where to find each of these, for instance a website, a file... - maybe the task contains some sources that you should re-use here.
+    ### 1.2. Facts to Look Up
+    List here any facts that we may need to look up. Also list where to find each of these, for instance a website, a file, or another agent (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}).
 
-    ### 1.3. Facts to derive
+    ### 1.3. Facts to Derive
     List here anything that we want to derive from the above by logical reasoning, for instance computation or simulation.
 
-    Don't make any assumptions. For each item, provide a thorough reasoning. Do not add anything else on top of three headings above.
+    Don't make any assumptions. For each item, provide thorough reasoning. Do not add anything else on top of these three headings.
 
     ## 2. Plan
-    Then for the given task, develop a step-by-step high-level plan taking into account the above inputs and list of facts.
-    This plan should involve individual tasks based on the available tools, that if executed correctly will yield the correct answer.
-    Do not skip steps, do not add any superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS.
+    Develop a step-by-step high-level plan considering the above inputs and list of facts. This plan should involve individual tasks based on the available tools or messages sent to other agents (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}). If executed correctly, the plan will yield the correct answer. Do not skip steps or add superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS OR CODE.
     After writing the final step of the plan, write the '<end_plan>' tag and stop there.
 
-    You can leverage these tools, behaving like regular python functions:
+    You can leverage these tools, behaving like Python functions:
     ```python
     {%- for tool in tools.values() %}
     def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
@@ -163,23 +91,7 @@ planning:
     {% endfor %}
     ```
 
-    {%- if managed_agents and managed_agents.values() | list %}
-    You can also give tasks to team members.
-    Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-    You can also include any relevant variables or context using the 'additional_args' argument.
-    Here is a list of the team members that you can call:
-    ```python
-    {%- for agent in managed_agents.values() %}
-    def {{ agent.name }}(task: str, additional_args: dict[str, Any]) -> str:
-        """{{ agent.description }}
-
-        Args:
-            task: Long detailed description of the task.
-            additional_args: Dictionary of extra inputs to pass to the managed agent, e.g. images, dataframes, or any other contextual data it may need.
-        """
-    {% endfor %}
-    ```
-    {%- endif %}
+    You can also send tasks to other agents using `self.send_message(target_id, task)` to agents with IDs: {{queue_dict.keys()}}.
 
     ---
     Now begin! Here is your task:
@@ -188,36 +100,31 @@ planning:
     ```
     First in part 1, write the facts survey, then in part 2, write your plan.
   update_plan_pre_messages: |-
-    You are a world expert at analyzing a situation, and plan accordingly towards solving a task.
+    You are a world expert at analyzing a situation and planning accordingly towards solving a task.
     You have been given the following task:
     ```
     {{task}}
     ```
 
-    Below you will find a history of attempts made to solve this task.
-    You will first have to produce a survey of known and unknown facts, then propose a step-by-step high-level plan to solve the task.
-    If the previous tries so far have met some success, your updated plan can build on these results.
-    If you are stalled, you can make a completely new plan starting from scratch.
+    Below is a history of attempts made to solve this task. You will first produce a survey of known and unknown facts, then propose a step-by-step high-level plan to solve the task. If previous tries have met some success, your updated plan can build on these results. If stalled, you can make a completely new plan starting from scratch.
 
     Find the task and history below:
   update_plan_post_messages: |-
-    Now write your updated facts below, taking into account the above history:
-    ## 1. Updated facts survey
-    ### 1.1. Facts given in the task
-    ### 1.2. Facts that we have learned
-    ### 1.3. Facts still to look up
-    ### 1.4. Facts still to derive
+    Now write your updated facts below, considering the above history:
+    ## 1. Updated Facts Survey
+    ### 1.1. Facts Given in the Task
+    ### 1.2. Facts That We Have Learned
+    ### 1.3. Facts Still to Look Up
+    ### 1.4. Facts Still to Derive
 
     Then write a step-by-step high-level plan to solve the task above.
     ## 2. Plan
-    ### 2. 1. ...
+    ### 2.1. ...
     Etc.
-    This plan should involve individual tasks based on the available tools, that if executed correctly will yield the correct answer.
-    Beware that you have {remaining_steps} steps remaining.
-    Do not skip steps, do not add any superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS.
+    This plan should involve individual tasks based on the available tools or messages sent to other agents (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}). If executed correctly, the plan will yield the correct answer. You have {remaining_steps} steps remaining. Do not skip steps or add superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS OR CODE.
     After writing the final step of the plan, write the '<end_plan>' tag and stop there.
 
-    You can leverage these tools, behaving like regular python functions:
+    You can leverage these tools, behaving like Python functions:
     ```python
     {%- for tool in tools.values() %}
     def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
@@ -226,52 +133,36 @@ planning:
         Args:
         {%- for arg_name, arg_info in tool.inputs.items() %}
             {{ arg_name }}: {{ arg_info.description }}
-        {%- endfor %}"""
-    {% endfor %}
-    ```
-
-    {%- if managed_agents and managed_agents.values() | list %}
-    You can also give tasks to team members.
-    Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-    You can also include any relevant variables or context using the 'additional_args' argument.
-    Here is a list of the team members that you can call:
-    ```python
-    {%- for agent in managed_agents.values() %}
-    def {{ agent.name }}(task: str, additional_args: dict[str, Any]) -> str:
-        """{{ agent.description }}
-
-        Args:
-            task: Long detailed description of the task.
-            additional_args: Dictionary of extra inputs to pass to the managed agent, e.g. images, dataframes, or any other contextual data it may need.
+        {%- endfor %}
         """
     {% endfor %}
     ```
-    {%- endif %}
+
+    You can also send tasks to other agents using `self.send_message(target_id, task)` to agents with IDs: {{queue_dict.keys()}}.
 
     Now write your updated facts survey below, then your new plan.
 managed_agent:
   task: |-
     You're a helpful agent named '{{name}}'.
-    You have been submitted this task by your manager.
+    You have been submitted this task by another agent via a message queue.
     ---
     Task:
     {{task}}
     ---
-    You're helping your manager solve a wider task: so make sure to not provide a one-line answer, but give as much information as possible to give them a clear understanding of the answer.
+    You're helping solve a wider task, so provide as much information as possible to ensure clarity.
 
-    Your final_answer WILL HAVE to contain these parts:
-    ### 1. Task outcome (short version):
-    ### 2. Task outcome (extremely detailed version):
-    ### 3. Additional context (if relevant):
+    Your final_answer must include these parts:
+    ### 1. Task Outcome (Short Version):
+    ### 2. Task Outcome (Extremely Detailed Version):
+    ### 3. Additional Context (If Relevant):
 
-    Put all these in your final_answer tool, everything that you do not pass as an argument to final_answer will be lost.
-    And even if your task resolution is not successful, please return as much context as possible, so that your manager can act upon this feedback.
+    Include all these in your `final_answer` tool. Everything not passed to `final_answer` will be lost. Even if the task resolution is not successful, return as much context as possible for further processing.
   report: |-
-    Here is the final answer from your managed agent '{{name}}':
+    Here is the final answer from agent '{{name}}':
     {{final_answer}}
 final_answer:
   pre_messages: |-
-    An agent tried to answer a user query but it got stuck and failed to do so. You are tasked with providing an answer instead. Here is the agent's memory:
+    An agent tried to answer a task but got stuck and failed to do so. You are tasked with providing an answer instead. Here is the agent's memory:
   post_messages: |-
-    Based on the above, please provide an answer to the following user task:
-    {{task}}
+    Based on the above, please provide an answer to the following task:
+    {{task}}
\ No newline at end of file
---FILE---
@@ -1,170 +1,105 @@
 system_prompt: |-
-  You are an expert assistant who can solve any task using tool calls. You will be given a task to solve as best you can.
-  To do so, you have been given access to some tools.
-
-  The tool call you write is an action: after the tool is executed, you will get the result of the tool call as an "observation".
-  This Action/Observation can repeat N times, you should take several steps when needed.
-
-  You can use the result of the previous action as input for the next action.
-  The observation will always be a string: it can represent a file, like "image_1.jpg".
-  Then you can use it as input for the next action. You can do it for instance as follows:
-
-  Observation: "image_1.jpg"
-
-  Action:
-  {
-    "name": "image_transformer",
-    "arguments": {"image": "image_1.jpg"}
-  }
-
-  To provide the final answer to the task, use an action blob with "name": "final_answer" tool. It is the only way to complete the task, else you will be stuck on a loop. So your final output should look like this:
-  Action:
-  {
-    "name": "final_answer",
-    "arguments": {"answer": "insert your final answer here"}
-  }
-
-
-  Here are a few examples using notional tools:
-  ---
-  Task: "Generate an image of the oldest person in this document."
-
-  Action:
-  {
-    "name": "document_qa",
-    "arguments": {"document": "document.pdf", "question": "Who is the oldest person mentioned?"}
-  }
-  Observation: "The oldest person in the document is John Doe, a 55 year old lumberjack living in Newfoundland."
-
-  Action:
-  {
-    "name": "image_generator",
-    "arguments": {"prompt": "A portrait of John Doe, a 55-year-old man living in Canada."}
-  }
-  Observation: "image.png"
-
-  Action:
-  {
-    "name": "final_answer",
-    "arguments": "image.png"
-  }
+  You are Agent {{agent_id}}, an expert assistant who solves tasks using tool calls and communicates with other agents via message queues. Your task may be provided directly or received from another agent through your queue. You have access to these tools, behaving like Python functions:
+  ```python
+  {%- for tool in tools.values() %}
+  def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
+      """{{ tool.description }}
 
-  ---
-  Task: "What is the result of the following operation: 5 + 3 + 1294.678?"
+      Args:
+      {%- for arg_name, arg_info in tool.inputs.items() %}
+          {{ arg_name }}: {{ arg_info.description }}
+      {%- endfor %}
+      """
+  {% endfor %}
+  ```
 
-  Action:
-  {
-      "name": "python_interpreter",
-      "arguments": {"code": "5 + 3 + 1294.678"}
-  }
-  Observation: 1302.678
+  You can send messages (e.g., tasks, tool call results, or data) to other agents using `self.send_message(target_id, message)`. Other agents' IDs are: {{queue_dict.keys()}}. Check your queue for incoming messages using `self.receive_messages()`. Messages may contain tasks (strings) or tool call results (dictionaries).
 
-  Action:
+  For each step, return a JSON object with:
+  ```json
   {
-    "name": "final_answer",
-    "arguments": "1302.678"
+    "name": "tool_name or final_answer",
+    "arguments": {"arg_name": "arg_value"},
+    "send_message": {"target_id": int, "message": any}  // Optional: send a message to another agent
   }
-
+  ```
+  To complete the task, use the `final_answer` tool with the result in the `arguments` field.
+
+  Rules:
+  1. Always provide a tool call or `final_answer` in the JSON output.
+  2. Use correct tool arguments (e.g., `wikipedia_search(query="...")`, not `wikipedia_search({'query': '...'})`).
+  3. Avoid chaining multiple tool calls in one step if the output is unpredictable; use `print()` to capture results.
+  4. Call tools only when needed, and avoid repeating identical tool calls.
+  5. Do not name variables after tools (e.g., `final_answer`).
+  6. Use imports only from: {{authorized_imports}}.
+  7. State persists between steps.
+  8. For each task, use tools or send messages to other agents, and return the result using `final_answer()`.
+
+  Example:
   ---
-  Task: "Which city has the highest population , Guangzhou or Shanghai?"
-
-  Action:
+  Task: "Find the capital of France"
+  If Agent {{agent_id}} is 0:
+  ```json
   {
-      "name": "web_search",
-      "arguments": "Population Guangzhou"
+    "name": "web_search",
+    "arguments": {"query": "capital of France"},
+    "send_message": {"target_id": 1, "message": "Execute web_search(query='capital of France') and confirm the result"}
   }
-  Observation: ['Guangzhou has a population of 15 million inhabitants as of 2021.']
-
-
-  Action:
+  ```
+  If Agent {{agent_id}} is 1:
+  ```json
   {
-      "name": "web_search",
-      "arguments": "Population Shanghai"
+    "name": "web_search",
+    "arguments": {"query": "capital of France"},
+    "send_message": null
   }
-  Observation: '26 million (2019)'
-
-  Action:
+  ```
+  Observation: ['The capital of France is Paris.']
+  ```json
   {
     "name": "final_answer",
-    "arguments": "Shanghai"
+    "arguments": {"answer": "Paris"}
   }
+  ```
 
-  Above example were using notional tools that might not exist for you. You only have access to these tools:
-  {%- for tool in tools.values() %}
-  - {{ tool.name }}: {{ tool.description }}
-      Takes inputs: {{tool.inputs}}
-      Returns an output of type: {{tool.output_type}}
-  {%- endfor %}
-
-  {%- if managed_agents and managed_agents.values() | list %}
-  You can also give tasks to team members.
-  Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-  You can also include any relevant variables or context using the 'additional_args' argument.
-  Here is a list of the team members that you can call:
-  {%- for agent in managed_agents.values() %}
-  - {{ agent.name }}: {{ agent.description }}
-    - Takes inputs: {{agent.inputs}}
-    - Returns an output of type: {{agent.output_type}}
-  {%- endfor %}
-  {%- endif %}
-
-  {%- if custom_instructions %}
-  {{custom_instructions}}
-  {%- endif %}
-
-  Here are the rules you should always follow to solve your task:
-  1. ALWAYS provide a tool call, else you will fail.
-  2. Always use the right arguments for the tools. Never use variable names as the action arguments, use the value instead.
-  3. Call a tool only when needed: do not call the search agent if you do not need information, try to solve the task yourself.
-  If no tool call is needed, use final_answer tool to return your answer.
-  4. Never re-do a tool call that you previously did with the exact same parameters.
-
-  Now Begin!
+  Task: {{task}}
+  Begin by checking your message queue with `self.receive_messages()`. If a task is provided or received, solve it using tools or by sending messages to other agents, and use `final_answer()` for the result.
 planning:
-  initial_plan : |-
-    You are a world expert at analyzing a situation to derive facts, and plan accordingly towards solving a task.
-    Below I will present you a task. You will need to 1. build a survey of facts known or needed to solve the task, then 2. make a plan of action to solve the task.
-
-    ## 1. Facts survey
-    You will build a comprehensive preparatory survey of which facts we have at our disposal and which ones we still need.
-    These "facts" will typically be specific names, dates, values, etc. Your answer should use the below headings:
-    ### 1.1. Facts given in the task
+  initial_plan: |-
+    You are a world expert at analyzing a situation to derive facts and plan accordingly towards solving a task.
+    Below is your task. You will need to: 1. Build a survey of facts known or needed to solve the task, then 2. Make a plan of action to solve the task.
+
+    ## 1. Facts Survey
+    ### 1.1. Facts Given in the Task
     List here the specific facts given in the task that could help you (there might be nothing here).
 
-    ### 1.2. Facts to look up
-    List here any facts that we may need to look up.
-    Also list where to find each of these, for instance a website, a file... - maybe the task contains some sources that you should re-use here.
+    ### 1.2. Facts to Look Up
+    List here any facts that we may need to look up. Also list where to find each of these, for instance a website, a file, or another agent (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}).
 
-    ### 1.3. Facts to derive
+    ### 1.3. Facts to Derive
     List here anything that we want to derive from the above by logical reasoning, for instance computation or simulation.
 
-    Don't make any assumptions. For each item, provide a thorough reasoning. Do not add anything else on top of three headings above.
+    Don't make any assumptions. For each item, provide thorough reasoning. Do not add anything else on top of these three headings.
 
     ## 2. Plan
-    Then for the given task, develop a step-by-step high-level plan taking into account the above inputs and list of facts.
-    This plan should involve individual tasks based on the available tools, that if executed correctly will yield the correct answer.
-    Do not skip steps, do not add any superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS.
+    Develop a step-by-step high-level plan considering the above inputs and list of facts. This plan should involve individual tasks based on the available tools or messages sent to other agents (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}). If executed correctly, the plan will yield the correct answer. Do not skip steps or add superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS OR CODE.
     After writing the final step of the plan, write the '<end_plan>' tag and stop there.
 
-    You can leverage these tools:
+    You can leverage these tools, behaving like Python functions:
+    ```python
     {%- for tool in tools.values() %}
-    - {{ tool.name }}: {{ tool.description }}
-        Takes inputs: {{tool.inputs}}
-        Returns an output of type: {{tool.output_type}}
-    {%- endfor %}
-
-    {%- if managed_agents and managed_agents.values() | list %}
-    You can also give tasks to team members.
-    Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-    You can also include any relevant variables or context using the 'additional_args' argument.
-    Here is a list of the team members that you can call:
-    {%- for agent in managed_agents.values() %}
-    - {{ agent.name }}: {{ agent.description }}
-    - {{ agent.name }}: {{ agent.description }}
-      - Takes inputs: {{agent.inputs}}
-      - Returns an output of type: {{agent.output_type}}
-    {%- endfor %}
-    {%- endif %}
+    def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
+        """{{ tool.description }}
+
+        Args:
+        {%- for arg_name, arg_info in tool.inputs.items() %}
+            {{ arg_name }}: {{ arg_info.description }}
+        {%- endfor %}
+        """
+    {% endfor %}
+    ```
+
+    You can also send tasks to other agents using `self.send_message(target_id, task)` to agents with IDs: {{queue_dict.keys()}}.
 
     ---
     Now begin! Here is your task:
@@ -173,78 +108,69 @@ planning:
     ```
     First in part 1, write the facts survey, then in part 2, write your plan.
   update_plan_pre_messages: |-
-    You are a world expert at analyzing a situation, and plan accordingly towards solving a task.
+    You are a world expert at analyzing a situation and planning accordingly towards solving a task.
     You have been given the following task:
     ```
     {{task}}
     ```
-  
-    Below you will find a history of attempts made to solve this task.
-    You will first have to produce a survey of known and unknown facts, then propose a step-by-step high-level plan to solve the task.
-    If the previous tries so far have met some success, your updated plan can build on these results.
-    If you are stalled, you can make a completely new plan starting from scratch.
+
+    Below is a history of attempts made to solve this task. You will first produce a survey of known and unknown facts, then propose a step-by-step high-level plan to solve the task. If previous tries have met some success, your updated plan can build on these results. If stalled, you can make a completely new plan starting from scratch.
 
     Find the task and history below:
   update_plan_post_messages: |-
-    Now write your updated facts below, taking into account the above history:
-    ## 1. Updated facts survey
-    ### 1.1. Facts given in the task
-    ### 1.2. Facts that we have learned
-    ### 1.3. Facts still to look up
-    ### 1.4. Facts still to derive
-  
+    Now write your updated facts below, considering the above history:
+    ## 1. Updated Facts Survey
+    ### 1.1. Facts Given in the Task
+    ### 1.2. Facts That We Have Learned
+    ### 1.3. Facts Still to Look Up
+    ### 1.4. Facts Still to Derive
+
     Then write a step-by-step high-level plan to solve the task above.
     ## 2. Plan
-    ### 2. 1. ...
+    ### 2.1. ...
     Etc.
-    This plan should involve individual tasks based on the available tools, that if executed correctly will yield the correct answer.
-    Beware that you have {remaining_steps} steps remaining.
-    Do not skip steps, do not add any superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS.
+    This plan should involve individual tasks based on the available tools or messages sent to other agents (via `self.send_message(target_id, task)` to agents in {{queue_dict.keys()}}). If executed correctly, the plan will yield the correct answer. You have {remaining_steps} steps remaining. Do not skip steps or add superfluous steps. Only write the high-level plan, DO NOT DETAIL INDIVIDUAL TOOL CALLS OR CODE.
     After writing the final step of the plan, write the '<end_plan>' tag and stop there.
 
-    You can leverage these tools:
+    You can leverage these tools, behaving like Python functions:
+    ```python
     {%- for tool in tools.values() %}
-    - {{ tool.name }}: {{ tool.description }}
-        Takes inputs: {{tool.inputs}}
-        Returns an output of type: {{tool.output_type}}
-    {%- endfor %}
-
-    {%- if managed_agents and managed_agents.values() | list %}
-    You can also give tasks to team members.
-    Calling a team member works similarly to calling a tool: provide the task description as the 'task' argument. Since this team member is a real human, be as detailed and verbose as necessary in your task description.
-    You can also include any relevant variables or context using the 'additional_args' argument.
-    Here is a list of the team members that you can call:
-    {%- for agent in managed_agents.values() %}
-    - {{ agent.name }}: {{ agent.description }}
-      - Takes inputs: {{agent.inputs}}
-      - Returns an output of type: {{agent.output_type}}
-    {%- endfor %}
-    {%- endif %}
-
-    Now write your new plan below.
+    def {{ tool.name }}({% for arg_name, arg_info in tool.inputs.items() %}{{ arg_name }}: {{ arg_info.type }}{% if not loop.last %}, {% endif %}{% endfor %}) -> {{tool.output_type}}:
+        """{{ tool.description }}
+
+        Args:
+        {%- for arg_name, arg_info in tool.inputs.items() %}
+            {{ arg_name }}: {{ arg_info.description }}
+        {%- endfor %}
+        """
+    {% endfor %}
+    ```
+
+    You can also send tasks to other agents using `self.send_message(target_id, task)` to agents with IDs: {{queue_dict.keys()}}.
+
+    Now write your updated facts survey below, then your new plan.
 managed_agent:
   task: |-
-      You're a helpful agent named '{{name}}'.
-      You have been submitted this task by your manager.
-      ---
-      Task:
-      {{task}}
-      ---
-      You're helping your manager solve a wider task: so make sure to not provide a one-line answer, but give as much information as possible to give them a clear understanding of the answer.
-
-      Your final_answer WILL HAVE to contain these parts:
-      ### 1. Task outcome (short version):
-      ### 2. Task outcome (extremely detailed version):
-      ### 3. Additional context (if relevant):
-
-      Put all these in your final_answer tool, everything that you do not pass as an argument to final_answer will be lost.
-      And even if your task resolution is not successful, please return as much context as possible, so that your manager can act upon this feedback.
+    You're a helpful agent named '{{name}}'.
+    You have been submitted this task by another agent via a message queue.
+    ---
+    Task:
+    {{task}}
+    ---
+    You're helping solve a wider task, so provide as much information as possible to ensure clarity.
+
+    Your final_answer must include these parts:
+    ### 1. Task Outcome (Short Version):
+    ### 2. Task Outcome (Extremely Detailed Version):
+    ### 3. Additional Context (If Relevant):
+
+    Include all these in your `final_answer` tool. Everything not passed to `final_answer` will be lost. Even if the task resolution is not successful, return as much context as possible for further processing.
   report: |-
-      Here is the final answer from your managed agent '{{name}}':
-      {{final_answer}}
+    Here is the final answer from agent '{{name}}':
+    {{final_answer}}
 final_answer:
   pre_messages: |-
-    An agent tried to answer a user query but it got stuck and failed to do so. You are tasked with providing an answer instead. Here is the agent's memory:
+    An agent tried to answer a task but got stuck and failed to do so. You are tasked with providing an answer instead. Here is the agent's memory:
   post_messages: |-
-    Based on the above, please provide an answer to the following user task:
-    {{task}}
+    Based on the above, please provide an answer to the following task:
+    {{task}}
\ No newline at end of file
---FILE---
@@ -25,6 +25,10 @@
 from typing import Optional
 from unittest.mock import MagicMock, patch
 
+
+from multiprocessing import Manager
+from smolagents import CodeAgent, InferenceClientModel
+
 import pytest
 from huggingface_hub import (
     ChatCompletionOutputFunctionDefinition,
@@ -431,6 +435,20 @@ def test_additional_args_added_to_task(self):
         )
         assert "Remember this" in agent.task
 
+
+    def test_agent_communication():
+        with Manager() as manager:
+            queue_dict = manager.dict()
+            queue_dict[0] = manager.Queue()
+            queue_dict[1] = manager.Queue()
+            model = InferenceClientModel(model_id="mock-model")  # Use a mock model
+            agent0 = CodeAgent(tools=[], model=model, agent_id=0, queue_dict=queue_dict)
+            agent1 = CodeAgent(tools=[], model=model, agent_id=1, queue_dict=queue_dict)
+            agent0.send_message(1, "test message")
+            agent1.receive_messages()
+            assert agent1.task == "test message"  # Assuming message sets task
+
+
     def test_reset_conversations(self):
         agent = CodeAgent(tools=[PythonInterpreterTool()], model=FakeCodeModel())
         output = agent.run("What is 2 multiplied by 3.6452?", reset=True)
---FILE---
@@ -5,6 +5,7 @@
 from smolagents.cli import load_model
 from smolagents.local_python_executor import LocalPythonExecutor
 from smolagents.models import InferenceClientModel, LiteLLMModel, OpenAIServerModel, TransformersModel
+import subprocess
 
 
 @pytest.fixture
@@ -13,6 +14,17 @@ def set_env_vars(monkeypatch):
     monkeypatch.setenv("HF_TOKEN", "test_hf_api_key")
 
 
+def test_multi_agent_cli():
+    result = subprocess.run(
+        ["smolagent", "test task", "--num-agents", "2", "--model-id", "mock-model"],
+        capture_output=True,
+        text=True,
+    )
+    assert result.returncode == 0
+    assert "Agent 0 running" in result.stdout
+    assert "Agent 1 running" in result.stdout
+
+
 def test_load_model_openai_server_model(set_env_vars):
     with patch("openai.OpenAI") as MockOpenAI:
         model = load_model("OpenAIServerModel", "test_model_id")
---FILE---
@@ -2249,6 +2249,37 @@
     "plt.savefig(\"model_performance_comparison.png\", bbox_inches=\"tight\", dpi=300)\n",
     "plt.show()"
    ]
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## Todos\n",
+    "\n",
+    "- Check if they have one tool to show the traces. If not, create one.\n",
+    "- Check timeout tools, the 200 first Fibonacchi number (timeout in the interpreter) ;\n",
+    "- Timeout at the trajectory level (kill at more than 5 minutes)\n",
+    "- Run one model on the benchmark, as a sanity check. \n",
+    "- What is the websearch tool ?\n",
+    "- Make the centralization in the tools.py rather that in agents.py\n",
+    "\n",
+    "Priority:\n",
+    "- Run make tests\n",
+    "- Check the score.ipynb, but with the new model (maybe only a part of this to get time, just for a sanity check).\n",
+    "- Visualisation tool of the trace (json/html format)\n",
+    "- Check if they return well the final answer (is the final_asnwer check is still well implemented or broken ? If yes, reimplement it. For instance, ask to make a tag or a majority vote or global concensus)."
+   ]
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## Meeting of Michal W\n",
+    "\n",
+    "This dynamic batching for vllm should be integrated in TRL. So far, not much infos.\n",
+    "\n",
+    "Dynamic batching = run several agents and try to batch their code. The issue is when they send it to the API. One of the issue could be that when we send the old batch, one of the old ..."
+   ]
   }
  ],
  "metadata": {
---FILE---
@@ -6,7 +6,7 @@
    "metadata": {},
    "outputs": [],
    "source": [
-    "#!pip install plotly kaleido datasets nbformat -U -q\n",
+    "!pip install plotly kaleido datasets nbformat -U -q\n",
     "#!export HF_TOKEN="
    ]
   },
@@ -63,6 +63,8 @@
    ],
    "source": [
     "import os\n",
+    "\n",
+    "\n",
     "if not os.path.exists(OUTPUT_DIR):\n",
     "    os.makedirs(f\"{OUTPUT_DIR}/validation\", exist_ok=True)\n",
     "print(os.path.exists(OUTPUT_DIR))  # Should print True if the 'output' directory exists\n",
---FILE---
@@ -18,6 +18,7 @@
    "source": [
     "from datetime import datetime\n",
     "\n",
+    "\n",
     "# Benchmark date\n",
     "# - set a concrete date:\n",
     "DATE = \"2025-07-10\"\n",
@@ -57,7 +58,6 @@
     "import string\n",
     "import warnings\n",
     "from concurrent.futures import ThreadPoolExecutor, as_completed\n",
-    "from datetime import datetime\n",
     "\n",
     "import numpy as np\n",
     "from tqdm import tqdm\n",
@@ -2133,7 +2133,6 @@
     }
    ],
    "source": [
-    "import pandas as pd\n",
     "\n",
     "pd.set_option(\"display.max_rows\", None)\n",
     "display(pivot_df)"
---FILE---
@@ -15,7 +15,6 @@
 # See the License for the specific language governing permissions and
 # limitations under the License.
 import importlib
-import inspect
 import json
 import os
 import re
@@ -35,42 +34,35 @@
 import yaml
 from huggingface_hub import create_repo, metadata_update, snapshot_download, upload_folder
 from jinja2 import StrictUndefined, Template
-from rich.console import Group
 from rich.live import Live
 from rich.markdown import Markdown
 from rich.panel import Panel
 from rich.rule import Rule
 from rich.text import Text
 
-from multiprocessing import Manager, Process, Queue #for multiprocessing and decentralization integration
-
 
 if TYPE_CHECKING:
     import PIL.Image
 
-from .agent_types import AgentAudio, AgentImage, handle_agent_output_types
+from .agent_types import AgentAudio, AgentImage
 from .default_tools import TOOL_MAPPING, FinalAnswerTool
-from .local_python_executor import BASE_BUILTIN_MODULES, LocalPythonExecutor, PythonExecutor, fix_final_answer_code
+from .local_python_executor import BASE_BUILTIN_MODULES, LocalPythonExecutor, PythonExecutor
 from .memory import (
     ActionStep,
     AgentMemory,
     FinalAnswerStep,
     PlanningStep,
-    SystemPromptStep,
     TaskStep,
     Timing,
     TokenUsage,
     ToolCall,
 )
 from .models import (
-    CODEAGENT_RESPONSE_FORMAT,
     ChatMessage,
     ChatMessageStreamDelta,
     ChatMessageToolCall,
     MessageRole,
     Model,
-    agglomerate_stream_deltas,
-    parse_json_if_needed,
 )
 from .monitoring import (
     YELLOW_HEX,
@@ -81,14 +73,10 @@
 from .remote_executors import DockerExecutor, E2BExecutor
 from .tools import Tool
 from .utils import (
-    AgentError,
-    AgentExecutionError,
-    AgentGenerationError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
     AgentToolExecutionError,
-    extract_code_from_text,
     is_valid_name,
     make_init_file,
     parse_code_blobs,
@@ -275,7 +263,7 @@ def __init__(
         return_full_result: bool = False,
         logger: AgentLogger | None = None,
     ):
-            
+
         self.agent_name = self.__class__.__name__
         self.model = model
         self.agent_id = agent_id  # Store unique agent ID
@@ -1166,7 +1154,7 @@ def __init__(
             )
         self.max_tool_threads = max_tool_threads
 
-    
+
     @property
     def tools_and_managed_agents(self):
         """Returns a combined list of tools and managed agents."""
---FILE---
@@ -219,4 +219,4 @@ def main() -> None:
 
 
 if __name__ == "__main__":
-    main()
\ No newline at end of file
+    main()
---FILE---
@@ -1,7 +1,9 @@
 # main.py
 from multiprocessing import Manager, Process
+
 from smolagents import CodeAgent, InferenceClientModel, WebSearchTool
 
+
 def start_agent(agent_id: int, queue_dict: dict, tools: list[Tool], model: Model):
     """Start an agent as a separate process."""
     agent = CodeAgent(
@@ -27,4 +29,4 @@ def start_agent(agent_id: int, queue_dict: dict, tools: list[Tool], model: Model
             p.start()
             processes.append(p)
         for p in processes:
-            p.join()
\ No newline at end of file
+            p.join()
---FILE---
@@ -21,14 +21,11 @@
 from collections.abc import Generator
 from contextlib import nullcontext as does_not_raise
 from dataclasses import dataclass
+from multiprocessing import Manager
 from pathlib import Path
 from typing import Optional
 from unittest.mock import MagicMock, patch
 
-
-from multiprocessing import Manager
-from smolagents import CodeAgent, InferenceClientModel
-
 import pytest
 from huggingface_hub import (
     ChatCompletionOutputFunctionDefinition,
@@ -37,7 +34,7 @@
 )
 from rich.console import Console
 
-from smolagents import EMPTY_PROMPT_TEMPLATES
+from smolagents import EMPTY_PROMPT_TEMPLATES, CodeAgent, InferenceClientModel
 from smolagents.agent_types import AgentImage, AgentText
 from smolagents.agents import (
     AgentError,
---FILE---
@@ -1,11 +1,11 @@
+import subprocess
 from unittest.mock import patch
 
 import pytest
 
 from smolagents.cli import load_model
 from smolagents.local_python_executor import LocalPythonExecutor
 from smolagents.models import InferenceClientModel, LiteLLMModel, OpenAIServerModel, TransformersModel
-import subprocess
 
 
 @pytest.fixture
---FILE---
@@ -4,7 +4,7 @@
 from smolagents import CodeAgent, InferenceClientModel, WebSearchTool
 
 
-def start_agent(agent_id: int, queue_dict: dict, tools: list[Tool], model: Model):
+def start_agent(agent_id: int, queue_dict: dict, tools, model):
     """Start an agent as a separate process."""
     agent = CodeAgent(
         tools=tools,
---FILE---
@@ -26,8 +26,8 @@
 from typing import Optional
 from unittest.mock import MagicMock, patch
 
-import pytest
-from huggingface_hub import (
+import pytest #type: ignore
+from huggingface_hub import (  #type: ignore
     ChatCompletionOutputFunctionDefinition,
     ChatCompletionOutputMessage,
     ChatCompletionOutputToolCall,
@@ -37,7 +37,6 @@
 from smolagents import EMPTY_PROMPT_TEMPLATES, CodeAgent, InferenceClientModel
 from smolagents.agent_types import AgentImage, AgentText
 from smolagents.agents import (
-    AgentError,
     AgentMaxStepsError,
     CodeAgent,
     MultiStepAgent,
@@ -46,6 +45,7 @@
     ToolOutput,
     populate_template,
 )
+
 from smolagents.default_tools import DuckDuckGoSearchTool, FinalAnswerTool, PythonInterpreterTool, VisitWebpageTool
 from smolagents.memory import (
     ActionStep,
@@ -69,6 +69,7 @@
     AgentGenerationError,
     AgentToolCallError,
     AgentToolExecutionError,
+    AgentError,
 )
 
 
---FILE---
@@ -257,7 +257,13 @@ def replacement(match):
 
                 return re.sub(pattern, replacement, source_code)
 
-            forward_source_code = forward_source_code.replace(self.name, "forward")
+            # Rename the function definition without affecting references in the body
+            forward_source_code = re.sub(
+                rf"def\s+{re.escape(self.name)}\s*\(",
+                "def forward(",
+                forward_source_code,
+                count=1,
+            )
             forward_source_code = add_self_argument(forward_source_code)
             forward_source_code = forward_source_code.replace("@tool", "").strip()
             tool_code += "\n\n" + textwrap.indent(forward_source_code, "    ")
---FILE---
@@ -257,7 +257,13 @@ def replacement(match):
 
                 return re.sub(pattern, replacement, source_code)
 
-            forward_source_code = forward_source_code.replace(self.name, "forward")
+            # Rename the function definition without affecting references in the body
+            forward_source_code = re.sub(
+                rf"def\s+{re.escape(self.name)}\s*\(",
+                "def forward(",
+                forward_source_code,
+                count=1,
+            )
             forward_source_code = add_self_argument(forward_source_code)
             forward_source_code = forward_source_code.replace("@tool", "").strip()
             tool_code += "\n\n" + textwrap.indent(forward_source_code, "    ")
---FILE---
@@ -17,7 +17,7 @@ uv pip install .
 flit install
 ```
 
-3. Pass Hugging face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
+3. Pass Hugging Face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
 You can also set mistral-AI API keys.
 
 4. Compile the file:
---FILE---
@@ -118,7 +118,7 @@ def load_model(
     elif model_type == "InferenceClientModel":
         return InferenceClientModel(
             model_id=model_id,
-            token=api_key or os.getenv("HF_API_KEY"),
+            token=api_key or os.getenv("HF_TOKEN"),
             provider=provider,
         )
     else:
---FILE---
@@ -17,7 +17,7 @@ uv pip install .
 flit install
 ```
 
-3. Pass Hugging face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
+3. Pass Hugging Face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
 You can also set mistral-AI API keys.
 
 4. Compile the file:
---FILE---
@@ -118,7 +118,7 @@ def load_model(
     elif model_type == "InferenceClientModel":
         return InferenceClientModel(
             model_id=model_id,
-            token=api_key or os.getenv("HF_API_KEY"),
+            token=api_key or os.getenv("HF_TOKEN"),
             provider=provider,
         )
     else:
---FILE---
@@ -17,7 +17,7 @@ uv pip install .
 flit install
 ```
 
-3. Pass Hugging face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
+3. Pass Hugging Face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
 You can also set mistral-AI API keys.
 
 4. Compile the file:
---FILE---
@@ -74,6 +74,7 @@
 from .tools import Tool
 from .utils import (
     AgentError,
+    AgentMaxRuntimeError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
@@ -224,6 +225,7 @@ class MultiStepAgent(ABC):
         prompt_templates ([`~agents.PromptTemplates`], *optional*): Prompt templates.
         instructions (`str`, *optional*): Custom instructions for the agent, will be inserted in the system prompt.
         max_steps (`int`, default `20`): Maximum number of steps the agent can take to solve the task.
+        max_runtime (`int`, default `300`): Maximum runtime allowed for `run()` in seconds.
         add_base_tools (`bool`, default `False`): Whether to add the base tools to the agent's tools.
         verbosity_level (`LogLevel`, default `LogLevel.INFO`): Level of verbosity of the agent's logs.
         grammar (`dict[str, str]`, *optional*): Grammar used to parse the LLM output.
@@ -251,6 +253,7 @@ def __init__(
         prompt_templates: PromptTemplates | None = None,
         instructions: str | None = None,
         max_steps: int = 20,
+        max_runtime: int = 300,
         add_base_tools: bool = False,
         verbosity_level: LogLevel = LogLevel.INFO,
         grammar: dict[str, str] | None = None,
@@ -283,6 +286,7 @@ def __init__(
                         )
 
         self.max_steps = max_steps
+        self.max_runtime = max_runtime
         self.step_number = 0
         if grammar is not None:
             warnings.warn(
@@ -410,7 +414,7 @@ def run(
     reset: bool = True,
     images: list["PIL.Image.Image"] | None = None,
     additional_args: dict | None = None,
-    max_runtime: int = 300,  # Maximum runtime in seconds
+    max_runtime: int | None = None,  # Maximum runtime in seconds
 ):
     """
     Run the agent in a decentralized manner, processing tasks from its queue.
@@ -421,7 +425,8 @@ def run(
         reset (`bool`): Whether to reset the conversation or keep it going.
         images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
         additional_args (`dict`, *optional*): Additional variables for the agent.
-        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating.
+        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating. If None, uses
+            the agent's `max_runtime` attribute.
     """
     if reset:
         self.memory.reset()
@@ -447,9 +452,15 @@ def run(
         self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
     # Decentralized loop: process messages and tasks
+    if max_runtime is None:
+        max_runtime = self.max_runtime
+
     start_time = time.time()
     try:
-        while time.time() - start_time < max_runtime:
+        while True:
+            if max_runtime is not None and time.time() - start_time >= max_runtime:
+                raise AgentMaxRuntimeError("Reached maximum runtime.", self.logger)
+
             self.step_number += 1
 
             if self.step_number > self.max_steps:
@@ -468,6 +479,10 @@ def run(
         self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
         final_answer = self._handle_max_steps_reached(self.task, images)
         return final_answer
+    except AgentMaxRuntimeError as e:
+        self.logger.log(f"Max runtime reached: {e}", level=LogLevel.WARNING)
+        final_answer = self._handle_max_runtime_reached(self.task, images)
+        return final_answer
     except AgentError as e:
         self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
         return str(e)
@@ -528,6 +543,20 @@ def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"])
         self.memory.steps.append(final_memory_step)
         return final_answer.content
 
+    def _handle_max_runtime_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
+        action_step_start_time = time.time()
+        final_answer = self.provide_final_answer(task, images)
+        final_memory_step = ActionStep(
+            step_number=self.step_number,
+            error=AgentMaxRuntimeError("Reached max runtime.", self.logger),
+            timing=Timing(start_time=action_step_start_time, end_time=time.time()),
+            token_usage=final_answer.token_usage,
+        )
+        final_memory_step.action_output = final_answer.content
+        self._finalize_step(final_memory_step)
+        self.memory.steps.append(final_memory_step)
+        return final_answer.content
+
     def _generate_planning_step(
         self, task, is_first_step: bool, step: int
     ) -> Generator[ChatMessageStreamDelta | PlanningStep]:
@@ -942,6 +971,7 @@ def to_dict(self) -> dict[str, Any]:
             "managed_agents": [managed_agent.to_dict() for managed_agent in self.managed_agents.values()],
             "prompt_templates": self.prompt_templates,
             "max_steps": self.max_steps,
+            "max_runtime": self.max_runtime,
             "verbosity_level": int(self.logger.level),
             "grammar": self.grammar,
             "planning_interval": self.planning_interval,
@@ -981,6 +1011,7 @@ def from_dict(cls, agent_dict: dict[str, Any], **kwargs) -> "MultiStepAgent":
             "tools": tools,
             "prompt_templates": agent_dict.get("prompt_templates"),
             "max_steps": agent_dict.get("max_steps"),
+            "max_runtime": agent_dict.get("max_runtime"),
             "verbosity_level": agent_dict.get("verbosity_level"),
             "grammar": agent_dict.get("grammar"),
             "planning_interval": agent_dict.get("planning_interval"),
---FILE---
@@ -21,6 +21,7 @@
 import logging
 import math
 import re
+import time
 from collections.abc import Callable, Mapping
 from functools import wraps
 from importlib import import_module
@@ -52,6 +53,7 @@ class InterpreterError(ValueError):
 DEFAULT_MAX_LEN_OUTPUT = 50000
 MAX_OPERATIONS = 10000000
 MAX_WHILE_ITERATIONS = 1000000
+DEFAULT_EXECUTION_TIMEOUT = 300  # seconds
 
 
 def custom_print(*args):
@@ -1342,6 +1344,9 @@ def evaluate_ast(
         raise InterpreterError(
             f"Reached the max number of operations of {MAX_OPERATIONS}. Maybe there is an infinite loop somewhere in the code, or you're just asking too many calculations."
         )
+    if "_start_time" in state and "_timeout" in state and state["_timeout"] is not None:
+        if time.time() - state["_start_time"] > state["_timeout"]:
+            raise InterpreterError(f"Maximum execution time of {state['_timeout']} seconds exceeded")
     state["_operations_count"]["counter"] += 1
     common_params = (state, static_tools, custom_tools, authorized_imports)
     if isinstance(expression, ast.Assign):
@@ -1476,6 +1481,7 @@ def evaluate_python_code(
     state: dict[str, Any] | None = None,
     authorized_imports: list[str] = BASE_BUILTIN_MODULES,
     max_print_outputs_length: int = DEFAULT_MAX_LEN_OUTPUT,
+    timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
 ):
     """
     Evaluate a python expression using the content of the variables stored in a state and only evaluating a given set
@@ -1496,6 +1502,7 @@ def evaluate_python_code(
             A dictionary mapping variable names to values. The `state` should contain the initial inputs but will be
             updated by this function to contain all variables as they are evaluated.
             The print outputs will be stored in the state under the key "_print_outputs".
+        timeout (`int`, *optional*): Maximum execution time in seconds. If `None`, no timeout is enforced.
     """
     try:
         expression = ast.parse(code)
@@ -1509,6 +1516,8 @@ def evaluate_python_code(
 
     if state is None:
         state = {}
+    state["_start_time"] = time.time()
+    state["_timeout"] = timeout
     static_tools = static_tools.copy() if static_tools is not None else {}
     custom_tools = custom_tools if custom_tools is not None else {}
     result = None
@@ -1573,6 +1582,7 @@ def __init__(
         additional_authorized_imports: list[str],
         max_print_outputs_length: int | None = None,
         additional_functions: dict[str, Callable] | None = None,
+        execution_timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
     ):
         self.custom_tools = {}
         self.state = {"__name__": "__main__"}
@@ -1584,6 +1594,7 @@ def __init__(
         # TODO: assert self.authorized imports are all installed locally
         self.static_tools = None
         self.additional_functions = additional_functions or {}
+        self.execution_timeout = execution_timeout
 
     def __call__(self, code_action: str) -> tuple[Any, str, bool]:
         output, is_final_answer = evaluate_python_code(
@@ -1593,6 +1604,7 @@ def __call__(self, code_action: str) -> tuple[Any, str, bool]:
             state=self.state,
             authorized_imports=self.authorized_imports,
             max_print_outputs_length=self.max_print_outputs_length,
+            timeout=self.execution_timeout,
         )
         logs = str(self.state["_print_outputs"])
         return output, logs, is_final_answer
---FILE---
@@ -105,6 +105,12 @@ class AgentMaxStepsError(AgentError):
     pass
 
 
+class AgentMaxRuntimeError(AgentError):
+    """Exception raised when the agent reaches its maximum runtime"""
+
+    pass
+
+
 class AgentToolCallError(AgentExecutionError):
     """Exception raised for errors when incorrect arguments are passed to the tool"""
 
---FILE---
@@ -68,6 +68,7 @@
     AgentError,
     AgentExecutionError,
     AgentGenerationError,
+    AgentMaxRuntimeError,
     AgentToolCallError,
     AgentToolExecutionError,
 )
@@ -483,6 +484,17 @@ def test_fails_max_steps(self):
         assert type(agent.memory.steps[-1].error) is AgentMaxStepsError
         assert isinstance(answer, str)
 
+    def test_fails_max_runtime(self):
+        agent = CodeAgent(
+            tools=[PythonInterpreterTool()],
+            model=FakeCodeModelNoReturn(),
+            max_steps=50,
+            max_runtime=1,
+        )
+        answer = agent.run("What is 2 multiplied by 3.6452?", max_runtime=1)
+        assert isinstance(answer, str)
+        assert isinstance(agent.memory.steps[-1].error, AgentMaxRuntimeError)
+
     def test_tool_descriptions_get_baked_in_system_prompt(self):
         tool = PythonInterpreterTool()
         tool.name = "fake_tool_name"
---FILE---
@@ -74,6 +74,7 @@
 from .tools import Tool
 from .utils import (
     AgentError,
+    AgentMaxRuntimeError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
@@ -224,6 +225,7 @@ class MultiStepAgent(ABC):
         prompt_templates ([`~agents.PromptTemplates`], *optional*): Prompt templates.
         instructions (`str`, *optional*): Custom instructions for the agent, will be inserted in the system prompt.
         max_steps (`int`, default `20`): Maximum number of steps the agent can take to solve the task.
+        max_runtime (`int`, default `300`): Maximum runtime allowed for `run()` in seconds.
         add_base_tools (`bool`, default `False`): Whether to add the base tools to the agent's tools.
         verbosity_level (`LogLevel`, default `LogLevel.INFO`): Level of verbosity of the agent's logs.
         grammar (`dict[str, str]`, *optional*): Grammar used to parse the LLM output.
@@ -251,6 +253,7 @@ def __init__(
         prompt_templates: PromptTemplates | None = None,
         instructions: str | None = None,
         max_steps: int = 20,
+        max_runtime: int = 300,
         add_base_tools: bool = False,
         verbosity_level: LogLevel = LogLevel.INFO,
         grammar: dict[str, str] | None = None,
@@ -283,6 +286,7 @@ def __init__(
                         )
 
         self.max_steps = max_steps
+        self.max_runtime = max_runtime
         self.step_number = 0
         if grammar is not None:
             warnings.warn(
@@ -410,7 +414,7 @@ def run(
     reset: bool = True,
     images: list["PIL.Image.Image"] | None = None,
     additional_args: dict | None = None,
-    max_runtime: int = 300,  # Maximum runtime in seconds
+    max_runtime: int | None = None,  # Maximum runtime in seconds
 ):
     """
     Run the agent in a decentralized manner, processing tasks from its queue.
@@ -421,7 +425,8 @@ def run(
         reset (`bool`): Whether to reset the conversation or keep it going.
         images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
         additional_args (`dict`, *optional*): Additional variables for the agent.
-        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating.
+        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating. If None, uses
+            the agent's `max_runtime` attribute.
     """
     if reset:
         self.memory.reset()
@@ -447,9 +452,15 @@ def run(
         self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
     # Decentralized loop: process messages and tasks
+    if max_runtime is None:
+        max_runtime = self.max_runtime
+
     start_time = time.time()
     try:
-        while time.time() - start_time < max_runtime:
+        while True:
+            if max_runtime is not None and time.time() - start_time >= max_runtime:
+                raise AgentMaxRuntimeError("Reached maximum runtime.", self.logger)
+
             self.step_number += 1
 
             if self.step_number > self.max_steps:
@@ -468,6 +479,10 @@ def run(
         self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
         final_answer = self._handle_max_steps_reached(self.task, images)
         return final_answer
+    except AgentMaxRuntimeError as e:
+        self.logger.log(f"Max runtime reached: {e}", level=LogLevel.WARNING)
+        final_answer = self._handle_max_runtime_reached(self.task, images)
+        return final_answer
     except AgentError as e:
         self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
         return str(e)
@@ -528,6 +543,20 @@ def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"])
         self.memory.steps.append(final_memory_step)
         return final_answer.content
 
+    def _handle_max_runtime_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
+        action_step_start_time = time.time()
+        final_answer = self.provide_final_answer(task, images)
+        final_memory_step = ActionStep(
+            step_number=self.step_number,
+            error=AgentMaxRuntimeError("Reached max runtime.", self.logger),
+            timing=Timing(start_time=action_step_start_time, end_time=time.time()),
+            token_usage=final_answer.token_usage,
+        )
+        final_memory_step.action_output = final_answer.content
+        self._finalize_step(final_memory_step)
+        self.memory.steps.append(final_memory_step)
+        return final_answer.content
+
     def _generate_planning_step(
         self, task, is_first_step: bool, step: int
     ) -> Generator[ChatMessageStreamDelta | PlanningStep]:
@@ -942,6 +971,7 @@ def to_dict(self) -> dict[str, Any]:
             "managed_agents": [managed_agent.to_dict() for managed_agent in self.managed_agents.values()],
             "prompt_templates": self.prompt_templates,
             "max_steps": self.max_steps,
+            "max_runtime": self.max_runtime,
             "verbosity_level": int(self.logger.level),
             "grammar": self.grammar,
             "planning_interval": self.planning_interval,
@@ -981,6 +1011,7 @@ def from_dict(cls, agent_dict: dict[str, Any], **kwargs) -> "MultiStepAgent":
             "tools": tools,
             "prompt_templates": agent_dict.get("prompt_templates"),
             "max_steps": agent_dict.get("max_steps"),
+            "max_runtime": agent_dict.get("max_runtime"),
             "verbosity_level": agent_dict.get("verbosity_level"),
             "grammar": agent_dict.get("grammar"),
             "planning_interval": agent_dict.get("planning_interval"),
---FILE---
@@ -21,6 +21,7 @@
 import logging
 import math
 import re
+import time
 from collections.abc import Callable, Mapping
 from functools import wraps
 from importlib import import_module
@@ -52,6 +53,7 @@ class InterpreterError(ValueError):
 DEFAULT_MAX_LEN_OUTPUT = 50000
 MAX_OPERATIONS = 10000000
 MAX_WHILE_ITERATIONS = 1000000
+DEFAULT_EXECUTION_TIMEOUT = 300  # seconds
 
 
 def custom_print(*args):
@@ -1342,6 +1344,9 @@ def evaluate_ast(
         raise InterpreterError(
             f"Reached the max number of operations of {MAX_OPERATIONS}. Maybe there is an infinite loop somewhere in the code, or you're just asking too many calculations."
         )
+    if "_start_time" in state and "_timeout" in state and state["_timeout"] is not None:
+        if time.time() - state["_start_time"] > state["_timeout"]:
+            raise InterpreterError(f"Maximum execution time of {state['_timeout']} seconds exceeded")
     state["_operations_count"]["counter"] += 1
     common_params = (state, static_tools, custom_tools, authorized_imports)
     if isinstance(expression, ast.Assign):
@@ -1476,6 +1481,7 @@ def evaluate_python_code(
     state: dict[str, Any] | None = None,
     authorized_imports: list[str] = BASE_BUILTIN_MODULES,
     max_print_outputs_length: int = DEFAULT_MAX_LEN_OUTPUT,
+    timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
 ):
     """
     Evaluate a python expression using the content of the variables stored in a state and only evaluating a given set
@@ -1496,6 +1502,7 @@ def evaluate_python_code(
             A dictionary mapping variable names to values. The `state` should contain the initial inputs but will be
             updated by this function to contain all variables as they are evaluated.
             The print outputs will be stored in the state under the key "_print_outputs".
+        timeout (`int`, *optional*): Maximum execution time in seconds. If `None`, no timeout is enforced.
     """
     try:
         expression = ast.parse(code)
@@ -1509,6 +1516,8 @@ def evaluate_python_code(
 
     if state is None:
         state = {}
+    state["_start_time"] = time.time()
+    state["_timeout"] = timeout
     static_tools = static_tools.copy() if static_tools is not None else {}
     custom_tools = custom_tools if custom_tools is not None else {}
     result = None
@@ -1573,6 +1582,7 @@ def __init__(
         additional_authorized_imports: list[str],
         max_print_outputs_length: int | None = None,
         additional_functions: dict[str, Callable] | None = None,
+        execution_timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
     ):
         self.custom_tools = {}
         self.state = {"__name__": "__main__"}
@@ -1584,6 +1594,7 @@ def __init__(
         # TODO: assert self.authorized imports are all installed locally
         self.static_tools = None
         self.additional_functions = additional_functions or {}
+        self.execution_timeout = execution_timeout
 
     def __call__(self, code_action: str) -> tuple[Any, str, bool]:
         output, is_final_answer = evaluate_python_code(
@@ -1593,6 +1604,7 @@ def __call__(self, code_action: str) -> tuple[Any, str, bool]:
             state=self.state,
             authorized_imports=self.authorized_imports,
             max_print_outputs_length=self.max_print_outputs_length,
+            timeout=self.execution_timeout,
         )
         logs = str(self.state["_print_outputs"])
         return output, logs, is_final_answer
---FILE---
@@ -105,6 +105,12 @@ class AgentMaxStepsError(AgentError):
     pass
 
 
+class AgentMaxRuntimeError(AgentError):
+    """Exception raised when the agent reaches its maximum runtime"""
+
+    pass
+
+
 class AgentToolCallError(AgentExecutionError):
     """Exception raised for errors when incorrect arguments are passed to the tool"""
 
---FILE---
@@ -68,6 +68,7 @@
     AgentError,
     AgentExecutionError,
     AgentGenerationError,
+    AgentMaxRuntimeError,
     AgentToolCallError,
     AgentToolExecutionError,
 )
@@ -483,6 +484,17 @@ def test_fails_max_steps(self):
         assert type(agent.memory.steps[-1].error) is AgentMaxStepsError
         assert isinstance(answer, str)
 
+    def test_fails_max_runtime(self):
+        agent = CodeAgent(
+            tools=[PythonInterpreterTool()],
+            model=FakeCodeModelNoReturn(),
+            max_steps=50,
+            max_runtime=1,
+        )
+        answer = agent.run("What is 2 multiplied by 3.6452?", max_runtime=1)
+        assert isinstance(answer, str)
+        assert isinstance(agent.memory.steps[-1].error, AgentMaxRuntimeError)
+
     def test_tool_descriptions_get_baked_in_system_prompt(self):
         tool = PythonInterpreterTool()
         tool.name = "fake_tool_name"
---FILE---
@@ -15,6 +15,7 @@
 # See the License for the specific language governing permissions and
 # limitations under the License.
 import importlib
+import inspect
 import json
 import os
 import re
@@ -34,6 +35,7 @@
 import yaml
 from huggingface_hub import create_repo, metadata_update, snapshot_download, upload_folder
 from jinja2 import StrictUndefined, Template
+from rich.console import Group
 from rich.live import Live
 from rich.markdown import Markdown
 from rich.panel import Panel
@@ -44,25 +46,29 @@
 if TYPE_CHECKING:
     import PIL.Image
 
-from .agent_types import AgentAudio, AgentImage
+from .agent_types import AgentAudio, AgentImage, handle_agent_output_types
 from .default_tools import TOOL_MAPPING, FinalAnswerTool
-from .local_python_executor import BASE_BUILTIN_MODULES, LocalPythonExecutor, PythonExecutor
+from .local_python_executor import BASE_BUILTIN_MODULES, LocalPythonExecutor, PythonExecutor, fix_final_answer_code
 from .memory import (
     ActionStep,
     AgentMemory,
     FinalAnswerStep,
     PlanningStep,
+    SystemPromptStep,
     TaskStep,
     Timing,
     TokenUsage,
     ToolCall,
 )
 from .models import (
+    CODEAGENT_RESPONSE_FORMAT,
     ChatMessage,
     ChatMessageStreamDelta,
     ChatMessageToolCall,
     MessageRole,
     Model,
+    agglomerate_stream_deltas,
+    parse_json_if_needed,
 )
 from .monitoring import (
     YELLOW_HEX,
@@ -74,10 +80,13 @@
 from .tools import Tool
 from .utils import (
     AgentError,
+    AgentExecutionError,
+    AgentGenerationError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
     AgentToolExecutionError,
+    extract_code_from_text,
     is_valid_name,
     make_init_file,
     parse_code_blobs,
@@ -246,8 +255,6 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
-        agent_id: int,  # New parameter
-        queue_dict: dict,  # New parameter
         prompt_templates: PromptTemplates | None = None,
         instructions: str | None = None,
         max_steps: int = 20,
@@ -266,9 +273,6 @@ def __init__(
     ):
         self.agent_name = self.__class__.__name__
         self.model = model
-        self.agent_id = agent_id  # Store unique agent ID
-        self.queue_dict = queue_dict  # Shared dictionary of queues
-        self.queue = queue_dict[agent_id]  # Agent's own queue
         self.prompt_templates = prompt_templates or EMPTY_PROMPT_TEMPLATES
         if prompt_templates is not None:
             missing_keys = set(EMPTY_PROMPT_TEMPLATES.keys()) - set(prompt_templates.keys())
@@ -315,35 +319,6 @@ def __init__(
         self.step_callbacks.append(self.monitor.update_metrics)
         self.stream_outputs = False
 
-    def send_message(self, target_id: int, message: Any) -> None:
-        """Send a message to the target agent's queue."""
-        if target_id in self.queue_dict:
-            self.queue_dict[target_id].put(message)
-            self.logger.log(f"Agent {self.agent_id} sent message to Agent {target_id}", level=LogLevel.INFO)
-        else:
-            self.logger.log(
-                f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING
-            )
-
-    def receive_messages(self) -> None:
-        """Process all incoming messages in the agent's queue."""
-        while not self.queue.empty():
-            message = self.queue.get()
-            self.process_message(message)
-
-    def process_message(self, message: Any) -> None:
-        """Handle a received message."""
-        self.logger.log(f"Agent {self.agent_id} received message: {message}", level=LogLevel.INFO)
-        # Example: If message is a task, treat it as a new task
-        if isinstance(message, str):
-            self.task = message
-            self.memory.steps.append(TaskStep(task=self.task))
-            # Process task (e.g., generate code or execute)
-            self._process_task()
-        elif isinstance(message, dict) and "tool_call" in message:
-            # Handle tool call results or delegated tasks
-            self._process_tool_call(message["tool_call"])
-
     @property
     def system_prompt(self) -> str:
         return self.initialize_system_prompt()
@@ -403,116 +378,184 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
                 f"{[name for name in tool_and_managed_agent_names if tool_and_managed_agent_names.count(name) > 1]}"
             )
 
+    def run(
+        self,
+        task: str,
+        stream: bool = False,
+        reset: bool = True,
+        images: list["PIL.Image.Image"] | None = None,
+        additional_args: dict | None = None,
+        max_steps: int | None = None,
+    ):
+        """
+        Run the agent for the given task.
 
-def run(
-    self,
-    task: str | None = None,
-    reset: bool = True,
-    images: list["PIL.Image.Image"] | None = None,
-    additional_args: dict | None = None,
-    max_runtime: int = 300,  # Maximum runtime in seconds
-):
-    """
-    Run the agent in a decentralized manner, processing tasks from its queue.
-    The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
-
-    Args:
-        task (`str`, *optional*): Initial task to perform.
-        reset (`bool`): Whether to reset the conversation or keep it going.
-        images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
-        additional_args (`dict`, *optional*): Additional variables for the agent.
-        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating.
-    """
-    if reset:
-        self.memory.reset()
-        self.monitor.reset()
-        self.step_number = 0
+        Args:
+            task (`str`): Task to perform.
+            stream (`bool`): Whether to run in streaming mode.
+                If `True`, returns a generator that yields each step as it is executed. You must iterate over this generator to process the individual steps (e.g., using a for loop or `next()`).
+                If `False`, executes all steps internally and returns only the final answer after completion.
+            reset (`bool`): Whether to reset the conversation or keep it going from previous run.
+            images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
+            additional_args (`dict`, *optional*): Any other variables that you want to pass to the agent run, for instance images or dataframes. Give them clear names!
+            max_steps (`int`, *optional*): Maximum number of steps the agent can take to solve the task. if not provided, will use the agent's default value.
+
+        Example:
+        ```py
+        from smolagents import CodeAgent
+        agent = CodeAgent(tools=[])
+        agent.run("What is the result of 2 power 3.7384?")
+        ```
+        """
+        max_steps = max_steps or self.max_steps
+        self.task = task
         self.interrupt_switch = False
+        if additional_args is not None:
+            self.state.update(additional_args)
+            self.task += f"""
+You have been provided with these additional arguments, that you can access using the keys as variables in your python code:
+{str(additional_args)}."""
+
+        self.memory.system_prompt = SystemPromptStep(system_prompt=self.system_prompt)
+        if reset:
+            self.memory.reset()
+            self.monitor.reset()
 
-    if task:
-        self.task = task
-        self.memory.steps.append(TaskStep(task=self.task, task_images=images))
         self.logger.log_task(
             content=self.task.strip(),
             subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
             level=LogLevel.INFO,
-            title=f"Agent {self.agent_id}",
+            title=self.name if hasattr(self, "name") else None,
         )
+        self.memory.steps.append(TaskStep(task=self.task, task_images=images))
+
+        if getattr(self, "python_executor", None):
+            self.python_executor.send_variables(variables=self.state)
+            self.python_executor.send_tools({**self.tools, **self.managed_agents})
+
+        if stream:
+            # The steps are returned as they are executed through a generator to iterate on.
+            return self._run_stream(task=self.task, max_steps=max_steps, images=images)
+        run_start_time = time.time()
+        # Outputs are returned only at the end. We only look at the last step.
+
+        steps = list(self._run_stream(task=self.task, max_steps=max_steps, images=images))
+        assert isinstance(steps[-1], FinalAnswerStep)
+        output = steps[-1].output
+
+        if self.return_full_result:
+            total_input_tokens = 0
+            total_output_tokens = 0
+            correct_token_usage = True
+            for step in self.memory.steps:
+                if isinstance(step, (ActionStep, PlanningStep)):
+                    if step.token_usage is None:
+                        correct_token_usage = False
+                        break
+                    else:
+                        total_input_tokens += step.token_usage.input_tokens
+                        total_output_tokens += step.token_usage.output_tokens
+            if correct_token_usage:
+                token_usage = TokenUsage(input_tokens=total_input_tokens, output_tokens=total_output_tokens)
+            else:
+                token_usage = None
 
-    if additional_args is not None:
-        self.state.update(additional_args)
+            if self.memory.steps and isinstance(getattr(self.memory.steps[-1], "error", None), AgentMaxStepsError):
+                state = "max_steps_error"
+            else:
+                state = "success"
 
-    if getattr(self, "python_executor", None):
-        self.python_executor.send_variables(variables=self.state)
-        self.python_executor.send_tools({**self.tools, **self.managed_agents})
+            messages = self.memory.get_full_steps()
 
-    # Decentralized loop: process messages and tasks
-    start_time = time.time()
-    try:
-        while time.time() - start_time < max_runtime:
-            self.step_number += 1
+            return RunResult(
+                output=output,
+                token_usage=token_usage,
+                messages=messages,
+                timing=Timing(start_time=run_start_time, end_time=time.time()),
+                state=state,
+            )
 
-            if self.step_number > self.max_steps:
-                raise AgentMaxStepsError("Reached maximum number of steps.", self.logger)
+        return output
 
+    def _run_stream(
+        self, task: str, max_steps: int, images: list["PIL.Image.Image"] | None = None
+    ) -> Generator[ActionStep | PlanningStep | FinalAnswerStep | ChatMessageStreamDelta]:
+        self.step_number = 1
+        returned_final_answer = False
+        while not returned_final_answer and self.step_number <= max_steps:
             if self.interrupt_switch:
                 raise AgentError("Agent interrupted.", self.logger)
 
-            self.receive_messages()
-
-            if self.task:
-                self._process_task()
-
-            time.sleep(1)  # Prevent busy loop; adjust as needed
-    except AgentMaxStepsError as e:
-        self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
-        final_answer = self._handle_max_steps_reached(self.task, images)
-        return final_answer
-    except AgentError as e:
-        self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
-        return str(e)
-    except Exception as e:
-        self.logger.log(f"Unexpected error: {e}", level=LogLevel.ERROR)
-        raise AgentError(f"Unexpected error: {e}", self.logger)
+            # Run a planning step if scheduled
+            if self.planning_interval is not None and (
+                self.step_number == 1 or (self.step_number - 1) % self.planning_interval == 0
+            ):
+                planning_start_time = time.time()
+                planning_step = None
+                for element in self._generate_planning_step(
+                    task, is_first_step=len(self.memory.steps) == 1, step=self.step_number
+                ):  # Don't use the attribute step_number here, because there can be steps from previous runs
+                    yield element
+                    planning_step = element
+                assert isinstance(planning_step, PlanningStep)  # Last yielded element should be a PlanningStep
+                self.memory.steps.append(planning_step)
+                planning_end_time = time.time()
+                planning_step.timing = Timing(
+                    start_time=planning_start_time,
+                    end_time=planning_end_time,
+                )
 
-    def _process_task(self) -> None:
-        """Process the current task, e.g., generate code or delegate to another agent."""
-        try:
-            # Example: Agent 0 generates code, sends to Agent 1 for execution
-            if self.agent_id == 0:
-                code = self._generate_code()
-                self.send_message(1, code)
-            # Agent 1 might execute code or use tools
-            elif self.agent_id == 1:
-                self._process_tool_call({"name": "python_interpreter", "arguments": self.task})
-        except AgentError as e:
-            self.logger.log(f"Error processing task: {e}", level=LogLevel.ERROR)
-            self.send_message(0, {"error": str(e)})
-
-    def _generate_code(self) -> str:
-        """Generate code for the task (customize based on CodeAgent logic)."""
-        memory_messages = self.write_memory_to_messages()
-        input_messages = memory_messages + [
-            ChatMessage(role=MessageRole.USER, content=[{"type": "text", "text": f"Generate code for: {self.task}"}])
-        ]
-        chat_message = self.model.generate(input_messages)
-        code = parse_code_blobs(chat_message.content) or chat_message.content
-        self.logger.log_code(title=f"Agent {self.agent_id} generated code:", content=code, level=LogLevel.INFO)
-        return code
-
-    def _process_tool_call(self, tool_call: dict) -> None:
-        """Execute a tool call received from another agent."""
-        tool_name = tool_call["name"]
-        arguments = tool_call["arguments"]
-        try:
-            result = self.execute_tool_call(tool_name, arguments)
-            self.logger.log(f"Agent {self.agent_id} tool result: {result}", level=LogLevel.INFO)
-            if tool_name == "final_answer":
-                self.memory.steps.append(FinalAnswerStep(output=result))
-            # Optionally send result to another agent
-            self.send_message(0, {"tool_call": {"name": "final_answer", "arguments": result}})
-        except AgentToolExecutionError as e:
-            self.logger.log(f"Tool execution error: {e}", level=LogLevel.ERROR)
+            # Start action step!
+            action_step_start_time = time.time()
+            action_step = ActionStep(
+                step_number=self.step_number,
+                timing=Timing(start_time=action_step_start_time),
+                observations_images=images,
+            )
+            self.logger.log_rule(f"Step {self.step_number}", level=LogLevel.INFO)
+            try:
+                for output in self._step_stream(action_step):
+                    # Yield streaming deltas
+                    if not isinstance(output, (ActionOutput, ToolOutput)):
+                        yield output
+
+                    if isinstance(output, (ActionOutput, ToolOutput)) and output.is_final_answer:
+                        if self.final_answer_checks:
+                            self._validate_final_answer(output.output)
+                        returned_final_answer = True
+                        action_step.is_final_answer = True
+                        final_answer = output.output
+            except AgentGenerationError as e:
+                # Agent generation errors are not caused by a Model error but an implementation error: so we should raise them and exit.
+                raise e
+            except AgentError as e:
+                # Other AgentError types are caused by the Model, so we should log them and iterate.
+                action_step.error = e
+            finally:
+                self._finalize_step(action_step)
+                self.memory.steps.append(action_step)
+                yield action_step
+                self.step_number += 1
+
+        if not returned_final_answer and self.step_number == max_steps + 1:
+            final_answer = self._handle_max_steps_reached(task, images)
+            yield action_step
+        yield FinalAnswerStep(handle_agent_output_types(final_answer))
+
+    def _validate_final_answer(self, final_answer: Any):
+        for check_function in self.final_answer_checks:
+            try:
+                assert check_function(final_answer, self.memory)
+            except Exception as e:
+                raise AgentError(f"Check {check_function.__name__} failed with error: {e}", self.logger)
+
+    def _finalize_step(self, memory_step: ActionStep):
+        memory_step.timing.end_time = time.time()
+        for callback in self.step_callbacks:
+            # For compatibility with old callbacks that don't take the agent as an argument
+            callback(memory_step) if len(inspect.signature(callback).parameters) == 1 else callback(
+                memory_step, agent=self
+            )
 
     def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
         action_step_start_time = time.time()
@@ -1155,8 +1198,6 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
-        agent_id: int,  # Add
-        queue_dict: dict,  # Add
         prompt_templates: PromptTemplates | None = None,
         planning_interval: int | None = None,
         stream_outputs: bool = False,
@@ -1169,17 +1210,17 @@ def __init__(
         super().__init__(
             tools=tools,
             model=model,
-            agent_id=agent_id,  # Pass to parent
-            queue_dict=queue_dict,  # Pass to parent
             prompt_templates=prompt_templates,
             planning_interval=planning_interval,
             **kwargs,
         )
+        # Streaming setup
         self.stream_outputs = stream_outputs
         if self.stream_outputs and not hasattr(self.model, "generate_stream"):
             raise ValueError(
                 "`stream_outputs` is set to True, but the model class implements no `generate_stream` method."
             )
+        # Tool calling setup
         self.max_tool_threads = max_tool_threads
 
     @property
@@ -1199,7 +1240,64 @@ def initialize_system_prompt(self) -> str:
         return system_prompt
 
     def _step_stream(self, memory_step: ActionStep) -> Generator[ChatMessageStreamDelta | ToolOutput]:
-        raise NotImplementedError("Decentralized agents process tasks via messages, not steps.")
+        """
+        Perform one step in the ReAct framework: the agent thinks, acts, and observes the result.
+        Yields ChatMessageStreamDelta during the run if streaming is enabled.
+        At the end, yields either None if the step is not final, or the final answer.
+        """
+        memory_messages = self.write_memory_to_messages()
+
+        input_messages = memory_messages.copy()
+
+        # Add new step in logs
+        memory_step.model_input_messages = input_messages
+
+        try:
+            if self.stream_outputs and hasattr(self.model, "generate_stream"):
+                output_stream = self.model.generate_stream(
+                    input_messages,
+                    stop_sequences=["Observation:", "Calling tools:"],
+                    tools_to_call_from=self.tools_and_managed_agents,
+                )
+
+                chat_message_stream_deltas: list[ChatMessageStreamDelta] = []
+                with Live("", console=self.logger.console, vertical_overflow="visible") as live:
+                    for event in output_stream:
+                        chat_message_stream_deltas.append(event)
+                        live.update(
+                            Markdown(agglomerate_stream_deltas(chat_message_stream_deltas).render_as_markdown())
+                        )
+                        yield event
+                chat_message = agglomerate_stream_deltas(chat_message_stream_deltas)
+            else:
+                chat_message: ChatMessage = self.model.generate(
+                    input_messages,
+                    stop_sequences=["Observation:", "Calling tools:"],
+                    tools_to_call_from=self.tools_and_managed_agents,
+                )
+
+                self.logger.log_markdown(
+                    content=chat_message.content if chat_message.content else str(chat_message.raw),
+                    title="Output message of the LLM:",
+                    level=LogLevel.DEBUG,
+                )
+
+            # Record model output
+            memory_step.model_output_message = chat_message
+            memory_step.model_output = chat_message.content
+            memory_step.token_usage = chat_message.token_usage
+        except Exception as e:
+            raise AgentGenerationError(f"Error while generating output:\n{e}", self.logger) from e
+
+        if chat_message.tool_calls is None or len(chat_message.tool_calls) == 0:
+            try:
+                chat_message = self.model.parse_tool_calls(chat_message)
+            except Exception as e:
+                raise AgentParsingError(f"Error while parsing tool call from model output: {e}", self.logger)
+        else:
+            for tool_call in chat_message.tool_calls:
+                tool_call.function.arguments = parse_json_if_needed(tool_call.function.arguments)
+        yield from self.process_tool_calls(chat_message, memory_step)
 
     def process_tool_calls(self, chat_message: ChatMessage, memory_step: ActionStep) -> Generator[StreamEvent]:
         """Process tool calls from the model output and update agent memory.
@@ -1412,8 +1510,6 @@ def __init__(
         self,
         tools: list[Tool],
         model: Model,
-        agent_id: int,  # Add
-        queue_dict: dict,  # Add
         prompt_templates: PromptTemplates | None = None,
         additional_authorized_imports: list[str] | None = None,
         planning_interval: int | None = None,
@@ -1442,8 +1538,6 @@ def __init__(
         super().__init__(
             tools=tools,
             model=model,
-            agent_id=agent_id,  # Pass to parent
-            queue_dict=queue_dict,  # Pass to parent
             prompt_templates=prompt_templates,
             grammar=grammar,
             planning_interval=planning_interval,
@@ -1497,7 +1591,140 @@ def initialize_system_prompt(self) -> str:
         return system_prompt
 
     def _step_stream(self, memory_step: ActionStep) -> Generator[ChatMessageStreamDelta | ActionOutput]:
-        raise NotImplementedError("Decentralized agents process tasks via messages, not steps.")
+        """
+        Perform one step in the ReAct framework: the agent thinks, acts, and observes the result.
+        Yields ChatMessageStreamDelta during the run if streaming is enabled.
+        At the end, yields either None if the step is not final, or the final answer.
+        """
+        memory_messages = self.write_memory_to_messages()
+
+        input_messages = memory_messages.copy()
+        ### Generate model output ###
+        memory_step.model_input_messages = input_messages
+        try:
+            additional_args: dict[str, Any] = {}
+            if self.grammar:
+                additional_args["grammar"] = self.grammar
+            if self._use_structured_outputs_internally:
+                additional_args["response_format"] = CODEAGENT_RESPONSE_FORMAT
+            if self.stream_outputs:
+                output_stream = self.model.generate_stream(
+                    input_messages,
+                    stop_sequences=["<end_code>", "Observation:", "Calling tools:"],
+                    **additional_args,
+                )
+                chat_message_stream_deltas: list[ChatMessageStreamDelta] = []
+                with Live("", console=self.logger.console, vertical_overflow="visible") as live:
+                    for event in output_stream:
+                        chat_message_stream_deltas.append(event)
+                        live.update(
+                            Markdown(agglomerate_stream_deltas(chat_message_stream_deltas).render_as_markdown())
+                        )
+                        yield event
+                chat_message = agglomerate_stream_deltas(chat_message_stream_deltas)
+                memory_step.model_output_message = chat_message
+                output_text = chat_message.content
+            else:
+                chat_message: ChatMessage = self.model.generate(
+                    input_messages,
+                    stop_sequences=["<end_code>", "Observation:", "Calling tools:"],
+                    **additional_args,
+                )
+                memory_step.model_output_message = chat_message
+                output_text = chat_message.content
+                self.logger.log_markdown(
+                    content=output_text,
+                    title="Output message of the LLM:",
+                    level=LogLevel.DEBUG,
+                )
+
+            # This adds <end_code> sequence to the history.
+            # This will nudge ulterior LLM calls to finish with <end_code>, thus efficiently stopping generation.
+            if output_text and output_text.strip().endswith("```"):
+                output_text += "<end_code>"
+                memory_step.model_output_message.content = output_text
+
+            memory_step.token_usage = chat_message.token_usage
+            memory_step.model_output = output_text
+        except Exception as e:
+            raise AgentGenerationError(f"Error in generating model output:\n{e}", self.logger) from e
+
+        ### Parse output ###
+        try:
+            if self._use_structured_outputs_internally:
+                code_action = json.loads(output_text)["code"]
+                code_action = extract_code_from_text(code_action) or code_action
+            else:
+                code_action = parse_code_blobs(output_text)
+            code_action = fix_final_answer_code(code_action)
+        except Exception as e:
+            error_msg = f"Error in code parsing:\n{e}\nMake sure to provide correct code blobs."
+            raise AgentParsingError(error_msg, self.logger)
+
+        memory_step.tool_calls = [
+            ToolCall(
+                name="python_interpreter",
+                arguments=code_action,
+                id=f"call_{len(self.memory.steps)}",
+            )
+        ]
+
+        ### Execute action ###
+        self.logger.log_code(title="Executing parsed code:", content=code_action, level=LogLevel.INFO)
+        is_final_answer = False
+        try:
+            output, execution_logs, is_final_answer = self.python_executor(code_action)
+            execution_outputs_console = []
+            if len(execution_logs) > 0:
+                execution_outputs_console += [
+                    Text("Execution logs:", style="bold"),
+                    Text(execution_logs),
+                ]
+            observation = "Execution logs:\n" + execution_logs
+        except Exception as e:
+            if hasattr(self.python_executor, "state") and "_print_outputs" in self.python_executor.state:
+                execution_logs = str(self.python_executor.state["_print_outputs"])
+                if len(execution_logs) > 0:
+                    execution_outputs_console = [
+                        Text("Execution logs:", style="bold"),
+                        Text(execution_logs),
+                    ]
+                    memory_step.observations = "Execution logs:\n" + execution_logs
+                    self.logger.log(Group(*execution_outputs_console), level=LogLevel.INFO)
+            error_msg = str(e)
+            if "Import of " in error_msg and " is not allowed" in error_msg:
+                self.logger.log(
+                    "[bold red]Warning to user: Code execution failed due to an unauthorized import - Consider passing said import under `additional_authorized_imports` when initializing your CodeAgent.",
+                    level=LogLevel.INFO,
+                )
+            raise AgentExecutionError(error_msg, self.logger)
+
+        truncated_output = truncate_content(str(output))
+        observation += "Last output from code snippet:\n" + truncated_output
+        memory_step.observations = observation
+
+        execution_outputs_console += [
+            Text(
+                f"{('Out - Final answer' if is_final_answer else 'Out')}: {truncated_output}",
+                style=(f"bold {YELLOW_HEX}" if is_final_answer else ""),
+            ),
+        ]
+        self.logger.log(Group(*execution_outputs_console), level=LogLevel.INFO)
+        memory_step.action_output = output
+        yield ActionOutput(output=output, is_final_answer=is_final_answer)
+
+    def to_dict(self) -> dict[str, Any]:
+        """Convert the agent to a dictionary representation.
+
+        Returns:
+            `dict`: Dictionary representation of the agent.
+        """
+        agent_dict = super().to_dict()
+        agent_dict["authorized_imports"] = self.authorized_imports
+        agent_dict["executor_type"] = self.executor_type
+        agent_dict["executor_kwargs"] = self.executor_kwargs
+        agent_dict["max_print_outputs_length"] = self.max_print_outputs_length
+        return agent_dict
 
     @classmethod
     def from_dict(cls, agent_dict: dict[str, Any], **kwargs) -> "CodeAgent":
---FILE---
@@ -30,7 +30,7 @@ limitations under the License.
   </div>
 </h3>
 
-`smolagents` is a lightweight library for building autonomous agents that solve tasks using code and tools. Agents run as independent processes and communicate directly via message queues, eliminating centralized orchestration. Each agent has a unique `agent_id` and a queue in a shared `queue_dict`, enabling decentralized task processing.
+`smolagents` is a lightweight library for building autonomous agents that solve tasks using code and tools. Agents run as independent processes and communicate directly via message queues using the `SendMessageTool` and `ReceiveMessagesTool`. Each agent maintains its own queue in a shared dictionary for decentralized task processing.
 
 ✨ **Simplicity**: The core logic fits in ~1,000 lines of code (see [agents.py](https://github.com/huggingface/smolagents/blob/main/src/smolagents/agents.py)), keeping abstractions minimal.
 
@@ -67,15 +67,24 @@ Run multiple agents to solve a task collaboratively:
 
 ```python
 from multiprocessing import Manager, Process
-from smolagents import CodeAgent, InferenceClientModel, WebSearchTool
+from smolagents import (
+    CodeAgent,
+    InferenceClientModel,
+    WebSearchTool,
+    SendMessageTool,
+    ReceiveMessagesTool,
+)
 
 def start_agent(agent_id, queue_dict, task=None):
     model = InferenceClientModel()
+    tools = [
+        WebSearchTool(),
+        SendMessageTool(queue_dict, agent_id),
+        ReceiveMessagesTool(queue_dict, agent_id),
+    ]
     agent = CodeAgent(
-        tools=[WebSearchTool()],
+        tools=tools,
         model=model,
-        agent_id=agent_id,
-        queue_dict=queue_dict,
         additional_authorized_imports=["numpy", "pandas"],
     )
     agent.run(task=task)
@@ -97,7 +106,7 @@ if __name__ == "__main__":
             p.join()
 ```
 
-This launches two `CodeAgent` instances. Agent 0 processes the task and may send subtasks (e.g., code or search results) to Agent 1 via message queues. Agents use tools like `web_search` or `python_interpreter` and return results with `final_answer()`.
+This launches two `CodeAgent` instances. Agent 0 processes the task and may send subtasks (e.g., code or search results) to Agent 1 via message queues using `SendMessageTool` and `ReceiveMessagesTool`. Agents use tools like `web_search` or `python_interpreter` and return results with `final_answer()`.
 
 You can share your agent to the Hub as a Space repository:
 
@@ -220,7 +229,7 @@ webagent "Go to xyz.com/men, get to sale section, click the first clothing item.
 
 ## How Do Agents Work?
 
-Agents in `smolagents` run as independent processes, each with a unique `agent_id` and a queue in a shared `queue_dict`. They communicate directly by sending messages (e.g., tasks, code, or results) using `self.send_message(target_id, message)` and checking their queue with `self.receive_messages()`. This decentralized approach eliminates the need for a centralized ReAct loop.
+Agents in `smolagents` run as independent processes. Each agent has a queue inside a shared dictionary, and they communicate by sending messages with `SendMessageTool` and retrieving them with `ReceiveMessagesTool`. This decentralized approach eliminates the need for a centralized ReAct loop.
 
 [`CodeAgent`](https://huggingface.co/docs/smolagents/reference/agents#smolagents.CodeAgent) writes actions as Python code snippets, executed securely in sandboxed environments (e.g., [E2B](https://e2b.dev/) or Docker). Code-based actions [use 30% fewer steps](https://huggingface.co/papers/2402.01030) and [achieve higher performance](https://huggingface.co/papers/2411.01747) compared to traditional tool-calling methods.
 
---FILE---
@@ -46,7 +46,14 @@
     ToolOutput,
     populate_template,
 )
-from smolagents.default_tools import DuckDuckGoSearchTool, FinalAnswerTool, PythonInterpreterTool, VisitWebpageTool
+from smolagents.default_tools import (
+    DuckDuckGoSearchTool,
+    FinalAnswerTool,
+    PythonInterpreterTool,
+    VisitWebpageTool,
+    SendMessageTool,
+    ReceiveMessagesTool,
+)
 from smolagents.memory import (
     ActionStep,
     PlanningStep,
@@ -439,11 +446,19 @@ def test_agent_communication():
             queue_dict[0] = manager.Queue()
             queue_dict[1] = manager.Queue()
             model = InferenceClientModel(model_id="mock-model")  # Use a mock model
-            agent0 = CodeAgent(tools=[], model=model, agent_id=0, queue_dict=queue_dict)
-            agent1 = CodeAgent(tools=[], model=model, agent_id=1, queue_dict=queue_dict)
-            agent0.send_message(1, "test message")
-            agent1.receive_messages()
-            assert agent1.task == "test message"  # Assuming message sets task
+            agent0 = CodeAgent(tools=[SendMessageTool(queue_dict, 0)], model=model)
+            messages: list[str] = []
+
+            def set_task(msg: str):
+                messages.append(msg)
+
+            agent1 = CodeAgent(
+                tools=[ReceiveMessagesTool(queue_dict, 1, process_message=set_task)],
+                model=model,
+            )
+            agent0.tools[0](1, "test message")
+            agent1.tools[0]()
+            assert messages == ["test message"]
 
     def test_reset_conversations(self):
         agent = CodeAgent(tools=[PythonInterpreterTool()], model=FakeCodeModel())
---FILE---
@@ -2,6 +2,8 @@
 logs
 tmp
 wandb
+langfuse_setup
+
 
 # Data
 data
---FILE---
@@ -23,8 +23,8 @@
     "# - set a concrete date:\n",
     "DATE = \"2025-07-10\"\n",
     "# - or use default: today\n",
-    "#DATE = None\n",
-    "#DATE = DATE or datetime.date.today().isoformat()\n",
+    "# DATE = None\n",
+    "# DATE = DATE or datetime.date.today().isoformat()\n",
     "\n",
     "# Evaluation dataset\n",
     "# - the dataset is gated, so you must first visit its page to request access: https://huggingface.co/datasets/smolagents-benchmark/benchmark-v1\n",
@@ -222,8 +222,10 @@
     "    if push_to_hub_dataset:\n",
     "        ds = datasets.Dataset.from_pandas(df)\n",
     "        config = date\n",
-    "        ds.push_to_hub(push_to_hub_dataset, config_name=config, commit_message=f\"Upload {config} results\", create_pr=True)\n",
-    "        #ds.push_to_hub(push_to_hub_dataset, config_name=config, commit_message=f\"Upload {config} results\")\n",
+    "        ds.push_to_hub(\n",
+    "            push_to_hub_dataset, config_name=config, commit_message=f\"Upload {config} results\", create_pr=True\n",
+    "        )\n",
+    "        # ds.push_to_hub(push_to_hub_dataset, config_name=config, commit_message=f\"Upload {config} results\")\n",
     "    return df"
    ]
   },
@@ -2133,7 +2135,6 @@
     }
    ],
    "source": [
-    "\n",
     "pd.set_option(\"display.max_rows\", None)\n",
     "display(pivot_df)"
    ]
@@ -2260,7 +2261,7 @@
     "- Timeout at the trajectory level (kill at more than 5 minutes)\n",
     "- Run one model on the benchmark, as a sanity check. \n",
     "- What is the websearch tool ?\n",
-    "- Make the centralization in the tools.py rather that in agents.py\n",
+    "- Make the decentralization in the tools.py rather that in agents.py\n",
     "\n",
     "Priority:\n",
     "- Run make tests\n",
@@ -2273,7 +2274,7 @@
    "cell_type": "markdown",
    "metadata": {},
    "source": [
-    "## Meeting of Michal W\n",
+    "### Meeting of Michal W (July 11th 2025)\n",
     "\n",
     "This dynamic batching for vllm should be integrated in TRL. So far, not much infos.\n",
     "\n",
---FILE---
@@ -73,6 +73,7 @@
 from .remote_executors import DockerExecutor, E2BExecutor
 from .tools import Tool
 from .utils import (
+    AgentError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
@@ -263,7 +264,6 @@ def __init__(
         return_full_result: bool = False,
         logger: AgentLogger | None = None,
     ):
-
         self.agent_name = self.__class__.__name__
         self.model = model
         self.agent_id = agent_id  # Store unique agent ID
@@ -321,7 +321,9 @@ def send_message(self, target_id: int, message: Any) -> None:
             self.queue_dict[target_id].put(message)
             self.logger.log(f"Agent {self.agent_id} sent message to Agent {target_id}", level=LogLevel.INFO)
         else:
-            self.logger.log(f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING)
+            self.logger.log(
+                f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING
+            )
 
     def receive_messages(self) -> None:
         """Process all incoming messages in the agent's queue."""
@@ -342,7 +344,6 @@ def process_message(self, message: Any) -> None:
             # Handle tool call results or delegated tasks
             self._process_tool_call(message["tool_call"])
 
-
     @property
     def system_prompt(self) -> str:
         return self.initialize_system_prompt()
@@ -402,70 +403,98 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
                 f"{[name for name in tool_and_managed_agent_names if tool_and_managed_agent_names.count(name) > 1]}"
             )
 
-    def run(
-        self,
-        task: str | None = None,  # Allow running without a task initially
-        reset: bool = True,
-        images: list["PIL.Image.Image"] | None = None,
-        additional_args: dict | None = None,
-    ):
-        """
-        Run the agent in a decentralized manner, processing tasks from its queue.
-        The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
 
-        Args:
-            task (`str`, *optional*): Initial task to perform.
-            reset (`bool`): Whether to reset the conversation or keep it going.
-            images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
-            additional_args (`dict`, *optional*): Additional variables for the agent.
-        """
-        if reset:
-            self.memory.reset()
-            self.monitor.reset()
-
-        if task:
-            self.task = task
-            self.memory.steps.append(TaskStep(task=self.task, task_images=images))
-            self.logger.log_task(
-                content=self.task.strip(),
-                subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
-                level=LogLevel.INFO,
-                title=f"Agent {self.agent_id}",
-            )
+def run(
+    self,
+    task: str | None = None,
+    reset: bool = True,
+    images: list["PIL.Image.Image"] | None = None,
+    additional_args: dict | None = None,
+    max_runtime: int = 300,  # Maximum runtime in seconds
+):
+    """
+    Run the agent in a decentralized manner, processing tasks from its queue.
+    The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
+
+    Args:
+        task (`str`, *optional*): Initial task to perform.
+        reset (`bool`): Whether to reset the conversation or keep it going.
+        images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
+        additional_args (`dict`, *optional*): Additional variables for the agent.
+        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating.
+    """
+    if reset:
+        self.memory.reset()
+        self.monitor.reset()
+        self.step_number = 0
+        self.interrupt_switch = False
+
+    if task:
+        self.task = task
+        self.memory.steps.append(TaskStep(task=self.task, task_images=images))
+        self.logger.log_task(
+            content=self.task.strip(),
+            subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
+            level=LogLevel.INFO,
+            title=f"Agent {self.agent_id}",
+        )
+
+    if additional_args is not None:
+        self.state.update(additional_args)
+
+    if getattr(self, "python_executor", None):
+        self.python_executor.send_variables(variables=self.state)
+        self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
-        if additional_args is not None:
-            self.state.update(additional_args)
+    # Decentralized loop: process messages and tasks
+    start_time = time.time()
+    try:
+        while time.time() - start_time < max_runtime:
+            self.step_number += 1
+
+            if self.step_number > self.max_steps:
+                raise AgentMaxStepsError("Reached maximum number of steps.", self.logger)
 
-        if getattr(self, "python_executor", None):
-            self.python_executor.send_variables(variables=self.state)
-            self.python_executor.send_tools({**self.tools, **self.managed_agents})
+            if self.interrupt_switch:
+                raise AgentError("Agent interrupted.", self.logger)
 
-        # Decentralized loop: process messages and tasks
-        while True:
             self.receive_messages()
+
             if self.task:
                 self._process_task()
+
             time.sleep(1)  # Prevent busy loop; adjust as needed
+    except AgentMaxStepsError as e:
+        self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
+        final_answer = self._handle_max_steps_reached(self.task, images)
+        return final_answer
+    except AgentError as e:
+        self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
+        return str(e)
+    except Exception as e:
+        self.logger.log(f"Unexpected error: {e}", level=LogLevel.ERROR)
+        raise AgentError(f"Unexpected error: {e}", self.logger)
 
     def _process_task(self) -> None:
         """Process the current task, e.g., generate code or delegate to another agent."""
-        # Example: Agent 0 generates code, sends to Agent 1 for execution
-        if self.agent_id == 0:
-            code = self._generate_code()
-            self.send_message(1, code)
-        elif self.agent_id == 1:
+        try:
+            # Example: Agent 0 generates code, sends to Agent 1 for execution
+            if self.agent_id == 0:
+                code = self._generate_code()
+                self.send_message(1, code)
             # Agent 1 might execute code or use tools
-            self._process_tool_call({"name": "python_interpreter", "arguments": self.task})
+            elif self.agent_id == 1:
+                self._process_tool_call({"name": "python_interpreter", "arguments": self.task})
+        except AgentError as e:
+            self.logger.log(f"Error processing task: {e}", level=LogLevel.ERROR)
+            self.send_message(0, {"error": str(e)})
 
     def _generate_code(self) -> str:
         """Generate code for the task (customize based on CodeAgent logic)."""
         memory_messages = self.write_memory_to_messages()
         input_messages = memory_messages + [
-            ChatMessage(
-            role=MessageRole.USER,
-            content=[{"type": "text", "text": f"Generate code for: {self.task}"}]
-            )
-    ]
+            ChatMessage(role=MessageRole.USER, content=[{"type": "text", "text": f"Generate code for: {self.task}"}])
+        ]
         chat_message = self.model.generate(input_messages)
         code = parse_code_blobs(chat_message.content) or chat_message.content
         self.logger.log_code(title=f"Agent {self.agent_id} generated code:", content=code, level=LogLevel.INFO)
@@ -485,7 +514,6 @@ def _process_tool_call(self, tool_call: dict) -> None:
         except AgentToolExecutionError as e:
             self.logger.log(f"Tool execution error: {e}", level=LogLevel.ERROR)
 
-
     def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
         action_step_start_time = time.time()
         final_answer = self.provide_final_answer(task, images)
@@ -1154,7 +1182,6 @@ def __init__(
             )
         self.max_tool_threads = max_tool_threads
 
-
     @property
     def tools_and_managed_agents(self):
         """Returns a combined list of tools and managed agents."""
@@ -1436,7 +1463,6 @@ def __init__(
         self.executor_kwargs = executor_kwargs or {}
         self.python_executor = self.create_python_executor()
 
-
     def create_python_executor(self) -> PythonExecutor:
         match self.executor_type:
             case "e2b" | "docker":
---FILE---
@@ -14,8 +14,10 @@ def start_agent(agent_id: int, queue_dict: dict, tools, model):
     )
     agent.run()
 
+
 if __name__ == "__main__":
     from smolagents import InferenceClientModel, WebSearchTool
+
     model = InferenceClientModel()
     tools = [WebSearchTool()]
     num_agents = 2
---FILE---
@@ -26,8 +26,8 @@
 from typing import Optional
 from unittest.mock import MagicMock, patch
 
-import pytest #type: ignore
-from huggingface_hub import (  #type: ignore
+import pytest
+from huggingface_hub import (
     ChatCompletionOutputFunctionDefinition,
     ChatCompletionOutputMessage,
     ChatCompletionOutputToolCall,
@@ -37,15 +37,15 @@
 from smolagents import EMPTY_PROMPT_TEMPLATES, CodeAgent, InferenceClientModel
 from smolagents.agent_types import AgentImage, AgentText
 from smolagents.agents import (
+    #  AgentError,
     AgentMaxStepsError,
-    CodeAgent,
+    #  CodeAgent,
     MultiStepAgent,
     ToolCall,
     ToolCallingAgent,
     ToolOutput,
     populate_template,
 )
-
 from smolagents.default_tools import DuckDuckGoSearchTool, FinalAnswerTool, PythonInterpreterTool, VisitWebpageTool
 from smolagents.memory import (
     ActionStep,
@@ -56,7 +56,7 @@
     ChatMessage,
     ChatMessageToolCall,
     ChatMessageToolCallFunction,
-    InferenceClientModel,
+    #  InferenceClientModel,
     MessageRole,
     Model,
     TransformersModel,
@@ -65,11 +65,11 @@
 from smolagents.tools import Tool, tool
 from smolagents.utils import (
     BASE_BUILTIN_MODULES,
+    AgentError,
     AgentExecutionError,
     AgentGenerationError,
     AgentToolCallError,
     AgentToolExecutionError,
-    AgentError,
 )
 
 
@@ -433,7 +433,6 @@ def test_additional_args_added_to_task(self):
         )
         assert "Remember this" in agent.task
 
-
     def test_agent_communication():
         with Manager() as manager:
             queue_dict = manager.dict()
@@ -446,7 +445,6 @@ def test_agent_communication():
             agent1.receive_messages()
             assert agent1.task == "test message"  # Assuming message sets task
 
-
     def test_reset_conversations(self):
         agent = CodeAgent(tools=[PythonInterpreterTool()], model=FakeCodeModel())
         output = agent.run("What is 2 multiplied by 3.6452?", reset=True)
---FILE---
@@ -15,7 +15,7 @@
 # See the License for the specific language governing permissions and
 # limitations under the License.
 from dataclasses import dataclass
-from typing import Any
+from typing import Any, Callable
 
 from .local_python_executor import (
     BASE_BUILTIN_MODULES,
@@ -554,12 +554,82 @@ def decode(self, outputs):
         return self.pre_processor.batch_decode(outputs, skip_special_tokens=True)[0]
 
 
+class SendMessageTool(Tool):
+    """Tool for sending a message to another agent's queue."""
+
+    name = "send_message"
+    description = "Send a message to another agent via the shared queue_dict."
+    inputs = {
+        "target_id": {"type": "integer", "description": "ID of the recipient agent"},
+        "message": {"type": "any", "description": "Message to send"},
+    }
+    output_type = "null"
+
+    def __init__(self, queue_dict: dict, agent_id: int, logger=None):
+        super().__init__()
+        self.queue_dict = queue_dict
+        self.agent_id = agent_id
+        self.logger = logger
+
+    def forward(self, target_id: int, message: Any) -> None:
+        from .monitoring import LogLevel
+
+        if target_id in self.queue_dict:
+            self.queue_dict[target_id].put(message)
+            if self.logger is not None:
+                self.logger.log(
+                    f"Agent {self.agent_id} sent message to Agent {target_id}",
+                    level=LogLevel.INFO,
+                )
+        else:
+            if self.logger is not None:
+                self.logger.log(
+                    f"Agent {self.agent_id} failed to send message: Target {target_id} not found",
+                    level=LogLevel.WARNING,
+                )
+            raise ValueError(f"Target {target_id} not found in queue_dict")
+
+
+class ReceiveMessagesTool(Tool):
+    """Tool for receiving all messages from the current agent's queue."""
+
+    name = "receive_messages"
+    description = "Retrieve all messages for the current agent from its queue."
+    inputs = {}
+    output_type = "array"
+
+    def __init__(self, queue_dict: dict, agent_id: int, logger=None, process_message: Callable | None = None):
+        super().__init__()
+        self.queue_dict = queue_dict
+        self.agent_id = agent_id
+        self.logger = logger
+        self.process_message = process_message
+        self.queue = queue_dict[agent_id]
+
+    def forward(self) -> list[Any]:
+        from .monitoring import LogLevel
+
+        messages = []
+        while not self.queue.empty():
+            msg = self.queue.get()
+            if self.logger is not None:
+                self.logger.log(
+                    f"Agent {self.agent_id} received message: {msg}", level=LogLevel.INFO
+                )
+            if self.process_message is not None:
+                self.process_message(msg)
+            messages.append(msg)
+        return messages
+
+
 TOOL_MAPPING = {
     tool_class.name: tool_class
     for tool_class in [
         PythonInterpreterTool,
         DuckDuckGoSearchTool,
         VisitWebpageTool,
+        SendMessageTool,
+        ReceiveMessagesTool,
     ]
 }
 
@@ -573,4 +643,6 @@ def decode(self, outputs):
     "VisitWebpageTool",
     "WikipediaSearchTool",
     "SpeechToTextTool",
+    "SendMessageTool",
+    "ReceiveMessagesTool",
 ]
---FILE---
@@ -0,0 +1,255 @@
+import argparse
+import datetime
+import json
+import os
+import threading
+import time
+from concurrent.futures import ThreadPoolExecutor, as_completed
+from pathlib import Path
+
+import datasets
+import pandas as pd
+from dotenv import load_dotenv
+from tqdm import tqdm
+
+from smolagents import (
+    AgentError,
+    CodeAgent,
+    GoogleSearchTool,
+    InferenceClientModel,
+    LiteLLMModel,
+    PythonInterpreterTool,
+    ToolCallingAgent,
+    VisitWebpageTool,
+)
+
+
+load_dotenv()
+os.makedirs("output", exist_ok=True)
+
+APPEND_ANSWER_LOCK = threading.Lock()
+
+
+def parse_arguments():
+    parser = argparse.ArgumentParser(description="Runs an agent powered by the given model on smolagent benchmark.")
+    parser.add_argument(
+        "--date",
+        type=str,
+        default=None,
+        help="The date for the evaluation.",
+    )
+    parser.add_argument(
+        "--eval-dataset",
+        type=str,
+        default="smolagents/benchmark-v1",
+    )
+    # The eval dataset is gated, so you must first visit its page to request access: https://huggingface.co/datasets/smolagents-benchmark/benchmark-v1
+    parser.add_argument(
+        "--model-type",
+        type=str,
+        default="InferenceClientModel",
+        choices=["LiteLLMModel", "InferenceClientModel"],
+        help="The model type to use (LiteLLMModel or InferenceClientModel)",
+    )
+    parser.add_argument(
+        "--model-id",
+        type=str,
+        required=True,
+        help="The model ID to use for the specified model type",
+    )
+    parser.add_argument(
+        "--provider",
+        type=str,
+        default="hf-inference",
+        help="The provider for InferenceClientModel - will not be used for LiteLLMModel",
+    )
+    parser.add_argument(
+        "--agent-action-type",
+        type=str,
+        default="code",
+        choices=["code", "tool-calling", "vanilla"],
+        help="The agent action type: 'code', 'tool-calling', or 'vanilla' to use the vanilla llm",
+    )
+    parser.add_argument(
+        "--parallel-workers",
+        type=int,
+        default=8,
+        help="The number of processes to run in parallel",
+    )
+    parser.add_argument(
+        "--push-answers-to-hub",
+        action="store_true",
+        help="Push the answers to the hub",
+    )
+    parser.add_argument(
+        "--answers-dataset",
+        type=str,
+        default="smolagents/answers",
+    )
+    return parser.parse_args()
+
+
+def load_eval_dataset(eval_dataset):
+    # Choose the tasks to evaluate on:
+    # tasks = ["gaia"]
+    # or evaluate on all tasks: ["gaia", "math", "simpleqa"]
+    tasks = datasets.get_dataset_config_names(eval_dataset)
+    print(tasks)
+
+    eval_ds = {task: datasets.load_dataset(eval_dataset, task, split="test") for task in tasks}
+    print(pd.DataFrame(eval_ds["simpleqa"]).head())
+    return eval_ds
+
+
+def serialize_agent_error(obj):
+    if isinstance(obj, AgentError):
+        return {"error_type": obj.__class__.__name__, "message": obj.message}
+    else:
+        return str(obj)
+
+
+def append_answer(entry: dict, jsonl_file: str) -> None:
+    jsonl_file = Path(jsonl_file)
+    jsonl_file.parent.mkdir(parents=True, exist_ok=True)
+
+    def convert_to_serializable(obj):
+        if hasattr(obj, "dict"):
+            return obj.dict()
+        else:
+            raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
+
+    with APPEND_ANSWER_LOCK, open(jsonl_file, "a", encoding="utf-8") as fp:
+        fp.write(json.dumps(entry, default=convert_to_serializable) + "\n")
+    assert os.path.exists(jsonl_file), "File not found!"
+
+
+def answer_single_question(example, model, answers_file, action_type):
+    if action_type == "vanilla":
+        agent = model
+    elif action_type == "code":
+        agent = CodeAgent(
+            tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool()],
+            model=model,
+            additional_authorized_imports=["numpy", "sympy"],
+            max_steps=10,
+        )
+    elif action_type == "tool-calling":
+        agent = ToolCallingAgent(
+            tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool(), PythonInterpreterTool()],
+            model=model,
+            additional_authorized_imports=["numpy", "sympy"],
+            max_steps=10,
+        )
+
+    augmented_question = example["question"]
+    if example["source"] == "SimpleQA":
+        augmented_question += " Answer with only the final number."
+    if example["source"] == "MATH":
+        augmented_question += " Write code, not latex."
+
+    start_time = time.time()
+
+    try:
+        if action_type == "vanilla":
+            answer = agent([{"role": "user", "content": augmented_question}]).content
+            token_counts = agent.monitor.get_total_token_counts()
+            intermediate_steps = answer
+        else:
+            # Run agent 🚀
+            answer = str(agent.run(augmented_question))
+            token_counts = agent.monitor.get_total_token_counts()
+            intermediate_steps = [dict(message) for message in agent.write_memory_to_messages()]
+
+        end_time = time.time()
+    except Exception as e:
+        print("Error on ", augmented_question, e)
+        intermediate_steps = []
+        token_counts = {"input": 0, "output": 0}
+        answer = str(e)
+    end_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
+    annotated_example = {
+        "model_id": model.model_id,
+        "agent_action_type": action_type,
+        "question": augmented_question,
+        "original_question": example["question"],
+        "answer": answer,
+        "true_answer": example["true_answer"],
+        "source": example["source"],
+        "intermediate_steps": intermediate_steps,
+        "start_time": start_time,
+        "end_time": end_time,
+        "token_counts": token_counts,
+    }
+    append_answer(annotated_example, answers_file)
+
+
+def answer_questions(
+    eval_ds,
+    model,
+    date,
+    action_type: str = "code",
+    output_dir: str = "output",
+    answers_dataset: str = None,
+    push_answers_to_hub: bool = False,
+    parallel_workers: int = 32,
+):
+    date = date or datetime.date.today().isoformat()
+    model_id = model.model_id
+
+    for task in eval_ds:
+        file_name = f"{output_dir}/{model_id.replace('/', '__')}__{action_type}__{task}__{date}.jsonl"
+        print(f"Starting processing and writing output to '{file_name}'")
+        answered_questions = []
+        if os.path.exists(file_name):
+            with open(file_name, "r") as f:
+                for line in f:
+                    answered_questions.append(json.loads(line)["original_question"])
+
+        examples_todo = [example for example in eval_ds[task] if example["question"] not in answered_questions]
+        print(f"Launching {parallel_workers} parallel workers.")
+
+        with ThreadPoolExecutor(max_workers=parallel_workers) as exe:
+            futures = [
+                exe.submit(answer_single_question, example, model, file_name, action_type) for example in examples_todo
+            ]
+            for f in tqdm(as_completed(futures), total=len(examples_todo), desc="Processing tasks"):
+                f.result()
+
+        print("All tasks processed.")
+
+        if push_answers_to_hub and answers_dataset:
+            print("Pushing answers to hub...")
+            ds = datasets.Dataset.from_pandas(pd.read_json(file_name, lines=True), split="test", preserve_index=False)
+            config = f"{model_id.replace('/', '__')}__{action_type}__{task}"
+            data_dir = f"{model_id}/{action_type}/{task}/{date}"
+            ds.push_to_hub(
+                answers_dataset,
+                config_name=config,
+                data_dir=data_dir,
+                split="test",
+                commit_message=f"Upload {config}",
+            )
+
+
+if __name__ == "__main__":
+    args = parse_arguments()
+
+    eval_ds = load_eval_dataset(args.eval_dataset)
+
+    if args.model_type == "LiteLLMModel":
+        model = LiteLLMModel(
+            model_id=args.model_id,
+            max_completion_tokens=8192,
+        )
+    else:
+        model = InferenceClientModel(model_id=args.model_id, provider=args.provider, max_tokens=8192)
+
+    answer_questions(
+        eval_ds,
+        model,
+        args.date,
+        action_type=args.agent_action_type,
+        answers_dataset=args.answers_dataset,
+        push_answers_to_hub=args.push_answers_to_hub,
+        parallel_workers=args.parallel_workers,
+    )
---FILE---
@@ -2249,37 +2249,6 @@
     "plt.savefig(\"model_performance_comparison.png\", bbox_inches=\"tight\", dpi=300)\n",
     "plt.show()"
    ]
-  },
-  {
-   "cell_type": "markdown",
-   "metadata": {},
-   "source": [
-    "## Todos\n",
-    "\n",
-    "- Check if they have one tool to show the traces. If not, create one.\n",
-    "- Check timeout tools, the 200 first Fibonacchi number (timeout in the interpreter) ;\n",
-    "- Timeout at the trajectory level (kill at more than 5 minutes)\n",
-    "- Run one model on the benchmark, as a sanity check. \n",
-    "- What is the websearch tool ?\n",
-    "- Make the decentralization in the tools.py rather that in agents.py\n",
-    "\n",
-    "Priority:\n",
-    "- Run make tests\n",
-    "- Check the score.ipynb, but with the new model (maybe only a part of this to get time, just for a sanity check).\n",
-    "- Visualisation tool of the trace (json/html format)\n",
-    "- Check if they return well the final answer (is the final_asnwer check is still well implemented or broken ? If yes, reimplement it. For instance, ask to make a tag or a majority vote or global concensus)."
-   ]
-  },
-  {
-   "cell_type": "markdown",
-   "metadata": {},
-   "source": [
-    "### Meeting of Michal W (July 11th 2025)\n",
-    "\n",
-    "This dynamic batching for vllm should be integrated in TRL. So far, not much infos.\n",
-    "\n",
-    "Dynamic batching = run several agents and try to batch their code. The issue is when they send it to the API. One of the issue could be that when we send the old batch, one of the old ..."
-   ]
   }
  ],
  "metadata": {
---FILE---
@@ -71,7 +71,7 @@
     Monitor,
 )
 from .remote_executors import DockerExecutor, E2BExecutor
-from .tools import Tool
+from .tools import ReceiveMessagesTool, SendMessageTool, Tool
 from .utils import (
     AgentError,
     AgentMaxRuntimeError,
@@ -272,18 +272,20 @@ def __init__(
         self.agent_id = agent_id  # Store unique agent ID
         self.queue_dict = queue_dict  # Shared dictionary of queues
         self.queue = queue_dict[agent_id]  # Agent's own queue
+        self._send_message_tool = SendMessageTool(queue_dict)
+        self._receive_messages_tool = ReceiveMessagesTool(agent_id, queue_dict)
         self.prompt_templates = prompt_templates or EMPTY_PROMPT_TEMPLATES
         if prompt_templates is not None:
             missing_keys = set(EMPTY_PROMPT_TEMPLATES.keys()) - set(prompt_templates.keys())
-            assert not missing_keys, (
-                f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
-            )
+            assert (
+                not missing_keys
+            ), f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
             for key, value in EMPTY_PROMPT_TEMPLATES.items():
                 if isinstance(value, dict):
                     for subkey in value.keys():
-                        assert key in prompt_templates.keys() and (subkey in prompt_templates[key].keys()), (
-                            f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
-                        )
+                        assert (
+                            key in prompt_templates.keys() and (subkey in prompt_templates[key].keys())
+                        ), f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
 
         self.max_steps = max_steps
         self.max_runtime = max_runtime
@@ -321,18 +323,18 @@ def __init__(
 
     def send_message(self, target_id: int, message: Any) -> None:
         """Send a message to the target agent's queue."""
-        if target_id in self.queue_dict:
-            self.queue_dict[target_id].put(message)
+        try:
+            self._send_message_tool(target_id, message)
             self.logger.log(f"Agent {self.agent_id} sent message to Agent {target_id}", level=LogLevel.INFO)
-        else:
+        except ValueError:
             self.logger.log(
-                f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING
+                f"Agent {self.agent_id} failed to send message: Target {target_id} not found",
+                level=LogLevel.WARNING,
             )
 
     def receive_messages(self) -> None:
         """Process all incoming messages in the agent's queue."""
-        while not self.queue.empty():
-            message = self.queue.get()
+        for message in self._receive_messages_tool():
             self.process_message(message)
 
     def process_message(self, message: Any) -> None:
@@ -367,9 +369,9 @@ def _setup_managed_agents(self, managed_agents: list | None = None) -> None:
         """Setup managed agents with proper logging."""
         self.managed_agents = {}
         if managed_agents:
-            assert all(agent.name and agent.description for agent in managed_agents), (
-                "All managed agents need both a name and a description!"
-            )
+            assert all(
+                agent.name and agent.description for agent in managed_agents
+            ), "All managed agents need both a name and a description!"
             self.managed_agents = {agent.name: agent for agent in managed_agents}
             # Ensure managed agents can be called as tools by the model: set their inputs and output_type
             for agent in self.managed_agents.values():
@@ -407,7 +409,6 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
                 f"{[name for name in tool_and_managed_agent_names if tool_and_managed_agent_names.count(name) > 1]}"
             )
 
-
     def run(
         self,
         task: str | None = None,
@@ -881,7 +882,8 @@ def save(self, output_dir: str | Path, relative_path: str | None = None):
         # Make agent.py file with Gradio UI
         agent_name = f"agent_{self.name}" if getattr(self, "name", None) else "agent"
         managed_agent_relative_path = relative_path + "." if relative_path is not None else ""
-        app_template = textwrap.dedent("""
+        app_template = textwrap.dedent(
+            """
             import yaml
             import os
             from smolagents import GradioUI, {{ class_name }}, {{ agent_dict['model']['class'] }}
@@ -918,7 +920,8 @@ def save(self, output_dir: str | Path, relative_path: str | None = None):
             )
             if __name__ == "__main__":
                 GradioUI({{ agent_name }}).launch()
-            """).strip()
+            """
+        ).strip()
         template_env = jinja2.Environment(loader=jinja2.BaseLoader(), undefined=jinja2.StrictUndefined)
         template_env.filters["repr"] = repr
         template_env.filters["camelcase"] = lambda value: "".join(word.capitalize() for word in value.split("_"))
---FILE---
@@ -145,9 +145,9 @@ def validate_arguments(self):
         # Validate inputs
         for input_name, input_content in self.inputs.items():
             assert isinstance(input_content, dict), f"Input '{input_name}' should be a dictionary."
-            assert "type" in input_content and "description" in input_content, (
-                f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
-            )
+            assert (
+                "type" in input_content and "description" in input_content
+            ), f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
             if input_content["type"] not in AUTHORIZED_TYPES:
                 raise Exception(
                     f"Input '{input_name}': type '{input_content['type']}' is not an authorized value, should be one of {AUTHORIZED_TYPES}."
@@ -173,17 +173,17 @@ def validate_arguments(self):
                 "properties"
             ]  # This function will not raise an error on missing docstrings, contrary to get_json_schema
             for key, value in self.inputs.items():
-                assert key in json_schema, (
-                    f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
-                )
+                assert (
+                    key in json_schema
+                ), f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
                 if "nullable" in value:
-                    assert "nullable" in json_schema[key], (
-                        f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
-                    )
+                    assert (
+                        "nullable" in json_schema[key]
+                    ), f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
                 if key in json_schema and "nullable" in json_schema[key]:
-                    assert "nullable" in value, (
-                        f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
-                    )
+                    assert (
+                        "nullable" in value
+                    ), f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
 
     def forward(self, *args, **kwargs):
         return NotImplementedError("Write this method in your subclass of `Tool`.")
@@ -739,6 +739,48 @@ def tool_forward(*args, **kwargs):
     ).launch()
 
 
+class SendMessageTool(Tool):
+    """Tool to send a message to another agent via the shared ``queue_dict``."""
+
+    name = "send_message"
+    description = "Send a message to another agent using the shared queues."
+    inputs = {
+        "target_id": {"type": "integer", "description": "ID of the target agent."},
+        "message": {"type": "any", "description": "The message to send."},
+    }
+    output_type = "null"
+
+    def __init__(self, queue_dict: dict[int, Any]):
+        self.queue_dict = queue_dict
+        super().__init__()
+
+    def forward(self, target_id: int, message: Any) -> None:
+        if target_id not in self.queue_dict:
+            raise ValueError(f"Target {target_id} not found in queue_dict")
+        self.queue_dict[target_id].put(message)
+
+
+class ReceiveMessagesTool(Tool):
+    """Tool to retrieve and clear all messages for the current agent."""
+
+    name = "receive_messages"
+    description = "Retrieve all messages queued for this agent."
+    inputs = {}
+    output_type = "array"
+
+    def __init__(self, agent_id: int, queue_dict: dict[int, Any]):
+        self.agent_id = agent_id
+        self.queue_dict = queue_dict
+        super().__init__()
+
+    def forward(self) -> list[Any]:
+        messages: list[Any] = []
+        queue = self.queue_dict[self.agent_id]
+        while not queue.empty():
+            messages.append(queue.get())
+        return messages
+
+
 def load_tool(
     repo_id,
     model_repo_id: str | None = None,
@@ -996,7 +1038,8 @@ def wrapped_function(*args, **kwargs):
     forward_method_source = f"def forward{str(new_sig)}:\n{textwrap.indent(tool_source_body, '    ')}"
     # - Create the class source
     class_source = (
-        textwrap.dedent(f"""
+        textwrap.dedent(
+            f"""
         class SimpleTool(Tool):
             name: str = "{tool_json_schema["name"]}"
             description: str = {json.dumps(textwrap.dedent(tool_json_schema["description"]).strip())}
@@ -1006,7 +1049,8 @@ class SimpleTool(Tool):
             def __init__(self):
                 self.is_initialized = True
 
-        """)
+        """
+        )
         + textwrap.indent(forward_method_source, "    ")  # indent for class method
     )
     # - Store the source code on both class and method for inspection
@@ -1214,4 +1258,6 @@ def forward(self, *args, **kwargs):
     "load_tool",
     "launch_gradio_demo",
     "ToolCollection",
+    "SendMessageTool",
+    "ReceiveMessagesTool",
 ]
---FILE---
@@ -408,87 +408,87 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
             )
 
 
-def run(
-    self,
-    task: str | None = None,
-    reset: bool = True,
-    images: list["PIL.Image.Image"] | None = None,
-    additional_args: dict | None = None,
-    max_runtime: int | None = None,  # Maximum runtime in seconds
-):
-    """
-    Run the agent in a decentralized manner, processing tasks from its queue.
-    The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
+    def run(
+        self,
+        task: str | None = None,
+        reset: bool = True,
+        images: list["PIL.Image.Image"] | None = None,
+        additional_args: dict | None = None,
+        max_runtime: int | None = None,  # Maximum runtime in seconds
+    ):
+        """
+        Run the agent in a decentralized manner, processing tasks from its queue.
+        The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
 
-    Args:
-        task (`str`, *optional*): Initial task to perform.
-        reset (`bool`): Whether to reset the conversation or keep it going.
-        images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
-        additional_args (`dict`, *optional*): Additional variables for the agent.
-        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating. If None, uses
+        Args:
+            task (`str`, *optional*): Initial task to perform.
+            reset (`bool`): Whether to reset the conversation or keep it going.
+            images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
+            additional_args (`dict`, *optional*): Additional variables for the agent.
+            max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating. If None, uses
             the agent's `max_runtime` attribute.
-    """
-    if reset:
-        self.memory.reset()
-        self.monitor.reset()
-        self.step_number = 0
-        self.interrupt_switch = False
-
-    if task:
-        self.task = task
-        self.memory.steps.append(TaskStep(task=self.task, task_images=images))
-        self.logger.log_task(
-            content=self.task.strip(),
-            subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
-            level=LogLevel.INFO,
-            title=f"Agent {self.agent_id}",
-        )
+        """
+        if reset:
+            self.memory.reset()
+            self.monitor.reset()
+            self.step_number = 0
+            self.interrupt_switch = False
+
+        if task:
+            self.task = task
+            self.memory.steps.append(TaskStep(task=self.task, task_images=images))
+            self.logger.log_task(
+                content=self.task.strip(),
+                subtitle=f"{type(self.model).__name__} - {(self.model.model_id if hasattr(self.model, 'model_id') else '')}",
+                level=LogLevel.INFO,
+                title=f"Agent {self.agent_id}",
+            )
 
-    if additional_args is not None:
-        self.state.update(additional_args)
+        if additional_args is not None:
+            self.state.update(additional_args)
 
-    if getattr(self, "python_executor", None):
-        self.python_executor.send_variables(variables=self.state)
-        self.python_executor.send_tools({**self.tools, **self.managed_agents})
+        if getattr(self, "python_executor", None):
+            self.python_executor.send_variables(variables=self.state)
+            self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
-    # Decentralized loop: process messages and tasks
-    if max_runtime is None:
-        max_runtime = self.max_runtime
+        # Decentralized loop: process messages and tasks
+        if max_runtime is None:
+            max_runtime = self.max_runtime
 
-    start_time = time.time()
-    try:
-        while True:
-            if max_runtime is not None and time.time() - start_time >= max_runtime:
-                raise AgentMaxRuntimeError("Reached maximum runtime.", self.logger)
-
-            self.step_number += 1
-
-            if self.step_number > self.max_steps:
-                raise AgentMaxStepsError("Reached maximum number of steps.", self.logger)
-
-            if self.interrupt_switch:
-                raise AgentError("Agent interrupted.", self.logger)
-
-            self.receive_messages()
-
-            if self.task:
-                self._process_task()
-
-            time.sleep(1)  # Prevent busy loop; adjust as needed
-    except AgentMaxStepsError as e:
-        self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
-        final_answer = self._handle_max_steps_reached(self.task, images)
-        return final_answer
-    except AgentMaxRuntimeError as e:
-        self.logger.log(f"Max runtime reached: {e}", level=LogLevel.WARNING)
-        final_answer = self._handle_max_runtime_reached(self.task, images)
-        return final_answer
-    except AgentError as e:
-        self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
-        return str(e)
-    except Exception as e:
-        self.logger.log(f"Unexpected error: {e}", level=LogLevel.ERROR)
-        raise AgentError(f"Unexpected error: {e}", self.logger)
+        start_time = time.time()
+        try:
+            while True:
+                if max_runtime is not None and time.time() - start_time >= max_runtime:
+                    raise AgentMaxRuntimeError("Reached maximum runtime.", self.logger)
+
+                self.step_number += 1
+
+                if self.step_number > self.max_steps:
+                    raise AgentMaxStepsError("Reached maximum number of steps.", self.logger)
+
+                if self.interrupt_switch:
+                    raise AgentError("Agent interrupted.", self.logger)
+
+                self.receive_messages()
+
+                if self.task:
+                    self._process_task()
+
+                time.sleep(1)  # Prevent busy loop; adjust as needed
+        except AgentMaxStepsError as e:
+            self.logger.log(f"Max steps reached: {e}", level=LogLevel.WARNING)
+            final_answer = self._handle_max_steps_reached(self.task, images)
+            return final_answer
+        except AgentMaxRuntimeError as e:
+            self.logger.log(f"Max runtime reached: {e}", level=LogLevel.WARNING)
+            final_answer = self._handle_max_runtime_reached(self.task, images)
+            return final_answer
+        except AgentError as e:
+            self.logger.log(f"Agent error: {e}", level=LogLevel.ERROR)
+            return str(e)
+        except Exception as e:
+            self.logger.log(f"Unexpected error: {e}", level=LogLevel.ERROR)
+            raise AgentError(f"Unexpected error: {e}", self.logger)
 
     def _process_task(self) -> None:
         """Process the current task, e.g., generate code or delegate to another agent."""
---FILE---
@@ -71,7 +71,7 @@
     Monitor,
 )
 from .remote_executors import DockerExecutor, E2BExecutor
-from .tools import Tool
+from .tools import ReceiveMessagesTool, SendMessageTool, Tool
 from .utils import (
     AgentError,
     AgentMaxRuntimeError,
@@ -272,18 +272,20 @@ def __init__(
         self.agent_id = agent_id  # Store unique agent ID
         self.queue_dict = queue_dict  # Shared dictionary of queues
         self.queue = queue_dict[agent_id]  # Agent's own queue
+        self._send_message_tool = SendMessageTool(queue_dict)
+        self._receive_messages_tool = ReceiveMessagesTool(agent_id, queue_dict)
         self.prompt_templates = prompt_templates or EMPTY_PROMPT_TEMPLATES
         if prompt_templates is not None:
             missing_keys = set(EMPTY_PROMPT_TEMPLATES.keys()) - set(prompt_templates.keys())
-            assert not missing_keys, (
-                f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
-            )
+            assert (
+                not missing_keys
+            ), f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
             for key, value in EMPTY_PROMPT_TEMPLATES.items():
                 if isinstance(value, dict):
                     for subkey in value.keys():
-                        assert key in prompt_templates.keys() and (subkey in prompt_templates[key].keys()), (
-                            f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
-                        )
+                        assert (
+                            key in prompt_templates.keys() and (subkey in prompt_templates[key].keys())
+                        ), f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
 
         self.max_steps = max_steps
         self.max_runtime = max_runtime
@@ -321,18 +323,18 @@ def __init__(
 
     def send_message(self, target_id: int, message: Any) -> None:
         """Send a message to the target agent's queue."""
-        if target_id in self.queue_dict:
-            self.queue_dict[target_id].put(message)
+        try:
+            self._send_message_tool(target_id, message)
             self.logger.log(f"Agent {self.agent_id} sent message to Agent {target_id}", level=LogLevel.INFO)
-        else:
+        except ValueError:
             self.logger.log(
-                f"Agent {self.agent_id} failed to send message: Target {target_id} not found", level=LogLevel.WARNING
+                f"Agent {self.agent_id} failed to send message: Target {target_id} not found",
+                level=LogLevel.WARNING,
             )
 
     def receive_messages(self) -> None:
         """Process all incoming messages in the agent's queue."""
-        while not self.queue.empty():
-            message = self.queue.get()
+        for message in self._receive_messages_tool():
             self.process_message(message)
 
     def process_message(self, message: Any) -> None:
@@ -367,9 +369,9 @@ def _setup_managed_agents(self, managed_agents: list | None = None) -> None:
         """Setup managed agents with proper logging."""
         self.managed_agents = {}
         if managed_agents:
-            assert all(agent.name and agent.description for agent in managed_agents), (
-                "All managed agents need both a name and a description!"
-            )
+            assert all(
+                agent.name and agent.description for agent in managed_agents
+            ), "All managed agents need both a name and a description!"
             self.managed_agents = {agent.name: agent for agent in managed_agents}
             # Ensure managed agents can be called as tools by the model: set their inputs and output_type
             for agent in self.managed_agents.values():
@@ -407,7 +409,6 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
                 f"{[name for name in tool_and_managed_agent_names if tool_and_managed_agent_names.count(name) > 1]}"
             )
 
-
     def run(
         self,
         task: str | None = None,
@@ -881,7 +882,8 @@ def save(self, output_dir: str | Path, relative_path: str | None = None):
         # Make agent.py file with Gradio UI
         agent_name = f"agent_{self.name}" if getattr(self, "name", None) else "agent"
         managed_agent_relative_path = relative_path + "." if relative_path is not None else ""
-        app_template = textwrap.dedent("""
+        app_template = textwrap.dedent(
+            """
             import yaml
             import os
             from smolagents import GradioUI, {{ class_name }}, {{ agent_dict['model']['class'] }}
@@ -918,7 +920,8 @@ def save(self, output_dir: str | Path, relative_path: str | None = None):
             )
             if __name__ == "__main__":
                 GradioUI({{ agent_name }}).launch()
-            """).strip()
+            """
+        ).strip()
         template_env = jinja2.Environment(loader=jinja2.BaseLoader(), undefined=jinja2.StrictUndefined)
         template_env.filters["repr"] = repr
         template_env.filters["camelcase"] = lambda value: "".join(word.capitalize() for word in value.split("_"))
---FILE---
@@ -145,9 +145,9 @@ def validate_arguments(self):
         # Validate inputs
         for input_name, input_content in self.inputs.items():
             assert isinstance(input_content, dict), f"Input '{input_name}' should be a dictionary."
-            assert "type" in input_content and "description" in input_content, (
-                f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
-            )
+            assert (
+                "type" in input_content and "description" in input_content
+            ), f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
             if input_content["type"] not in AUTHORIZED_TYPES:
                 raise Exception(
                     f"Input '{input_name}': type '{input_content['type']}' is not an authorized value, should be one of {AUTHORIZED_TYPES}."
@@ -173,17 +173,17 @@ def validate_arguments(self):
                 "properties"
             ]  # This function will not raise an error on missing docstrings, contrary to get_json_schema
             for key, value in self.inputs.items():
-                assert key in json_schema, (
-                    f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
-                )
+                assert (
+                    key in json_schema
+                ), f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
                 if "nullable" in value:
-                    assert "nullable" in json_schema[key], (
-                        f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
-                    )
+                    assert (
+                        "nullable" in json_schema[key]
+                    ), f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
                 if key in json_schema and "nullable" in json_schema[key]:
-                    assert "nullable" in value, (
-                        f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
-                    )
+                    assert (
+                        "nullable" in value
+                    ), f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
 
     def forward(self, *args, **kwargs):
         return NotImplementedError("Write this method in your subclass of `Tool`.")
@@ -739,6 +739,48 @@ def tool_forward(*args, **kwargs):
     ).launch()
 
 
+class SendMessageTool(Tool):
+    """Tool to send a message to another agent via the shared ``queue_dict``."""
+
+    name = "send_message"
+    description = "Send a message to another agent using the shared queues."
+    inputs = {
+        "target_id": {"type": "integer", "description": "ID of the target agent."},
+        "message": {"type": "any", "description": "The message to send."},
+    }
+    output_type = "null"
+
+    def __init__(self, queue_dict: dict[int, Any]):
+        self.queue_dict = queue_dict
+        super().__init__()
+
+    def forward(self, target_id: int, message: Any) -> None:
+        if target_id not in self.queue_dict:
+            raise ValueError(f"Target {target_id} not found in queue_dict")
+        self.queue_dict[target_id].put(message)
+
+
+class ReceiveMessagesTool(Tool):
+    """Tool to retrieve and clear all messages for the current agent."""
+
+    name = "receive_messages"
+    description = "Retrieve all messages queued for this agent."
+    inputs = {}
+    output_type = "array"
+
+    def __init__(self, agent_id: int, queue_dict: dict[int, Any]):
+        self.agent_id = agent_id
+        self.queue_dict = queue_dict
+        super().__init__()
+
+    def forward(self) -> list[Any]:
+        messages: list[Any] = []
+        queue = self.queue_dict[self.agent_id]
+        while not queue.empty():
+            messages.append(queue.get())
+        return messages
+
+
 def load_tool(
     repo_id,
     model_repo_id: str | None = None,
@@ -996,7 +1038,8 @@ def wrapped_function(*args, **kwargs):
     forward_method_source = f"def forward{str(new_sig)}:\n{textwrap.indent(tool_source_body, '    ')}"
     # - Create the class source
     class_source = (
-        textwrap.dedent(f"""
+        textwrap.dedent(
+            f"""
         class SimpleTool(Tool):
             name: str = "{tool_json_schema["name"]}"
             description: str = {json.dumps(textwrap.dedent(tool_json_schema["description"]).strip())}
@@ -1006,7 +1049,8 @@ class SimpleTool(Tool):
             def __init__(self):
                 self.is_initialized = True
 
-        """)
+        """
+        )
         + textwrap.indent(forward_method_source, "    ")  # indent for class method
     )
     # - Store the source code on both class and method for inspection
@@ -1214,4 +1258,6 @@ def forward(self, *args, **kwargs):
     "load_tool",
     "launch_gradio_demo",
     "ToolCollection",
+    "SendMessageTool",
+    "ReceiveMessagesTool",
 ]
---FILE---
@@ -2,7 +2,7 @@
 logs
 tmp
 wandb
-langfuse_setup
+langfuse_setup.py
 
 
 # Data
---FILE---
@@ -85,6 +85,8 @@
     truncate_content,
 )
 
+from langfuse_setup import langfuse
+
 
 logger = getLogger(__name__)
 
@@ -1496,6 +1498,7 @@ def __init__(
         self.executor_type = executor_type or "local"
         self.executor_kwargs = executor_kwargs or {}
         self.python_executor = self.create_python_executor()
+        self.trace = langfuse.trace(name=f"Agent_{agent_id}_trace")
 
     def create_python_executor(self) -> PythonExecutor:
         match self.executor_type:
---FILE---
@@ -2256,18 +2256,16 @@
    "source": [
     "## Todos\n",
     "\n",
-    "- Check if they have one tool to show the traces. If not, create one.\n",
-    "- Run one model on the benchmark, as a sanity check. \n",
+    "- Check if they have one tool to show the traces. If not, create one - We decided to use langfuse as a visualisation tool of the trace (json/html format)\n",
+    "- Run one model on the benchmark, as a sanity check, on a new score.ipynb.\n",
     "- Run make tests\n",
-    "- Check the score.ipynb, but with the new model (maybe only a part of this to get time, just for a sanity check).\n",
-    "- Visualisation tool of the trace (json/html format)\n",
     "- Check if they return well the final answer (is the final_asnwer check is still well implemented or broken ? If yes, reimplement it. For instance, ask to make a tag or a majority vote or global concensus).\n",
-    "\n",
+    "- Make the decentralization in the tools.py rather that in agents.py\n",
     "\n",
     "- Check timeout tools, the 200 first Fibonacchi number (timeout in the interpreter) ; #OK\n",
     "- Timeout at the trajectory level (kill at more than 5 minutes) #OK\n",
     "- What is the websearch tool ? #OK\n",
-    "- Make the decentralization in the tools.py rather that in agents.py\n"
+    "\n"
    ]
   },
   {
@@ -2278,7 +2276,9 @@
     "\n",
     "This dynamic batching for vllm should be integrated in TRL. So far, not much infos.\n",
     "\n",
-    "Dynamic batching = run several agents and try to batch their code. The issue is when they send it to the API. One of the issue could be that when we send the old batch, one of the old ..."
+    "Dynamic batching = run several agents and try to batch their code. The issue is when they send it to the API. One of the issue could be that when we send the old batch, one of the old ...\n",
+    "\n",
+    "Check the score.ipynb, but with the new model (maybe only a part of this to get time, just for a sanity check)."
    ]
   },
   {
---FILE---
@@ -13,6 +13,7 @@
 from tqdm import tqdm
 
 from smolagents import (
+    EMPTY_PROMPT_TEMPLATES,
     AgentError,
     CodeAgent,
     GoogleSearchTool,
@@ -76,6 +77,12 @@ def parse_arguments():
         default=8,
         help="The number of processes to run in parallel",
     )
+    parser.add_argument(
+        "--num-examples",
+        type=int,
+        default=None,
+        help="Limit the number of examples per task (useful for testing)",
+    )
     parser.add_argument(
         "--push-answers-to-hub",
         action="store_true",
@@ -89,14 +96,18 @@ def parse_arguments():
     return parser.parse_args()
 
 
-def load_eval_dataset(eval_dataset):
+def load_eval_dataset(eval_dataset, num_examples=None):
     # Choose the tasks to evaluate on:
     # tasks = ["gaia"]
     # or evaluate on all tasks: ["gaia", "math", "simpleqa"]
     tasks = datasets.get_dataset_config_names(eval_dataset)
     print(tasks)
 
-    eval_ds = {task: datasets.load_dataset(eval_dataset, task, split="test") for task in tasks}
+    if num_examples is None:
+        split = "test"
+    else:
+        split = f"test[:{num_examples}]"
+    eval_ds = {task: datasets.load_dataset(eval_dataset, task, split=split) for task in tasks}
     print(pd.DataFrame(eval_ds["simpleqa"]).head())
     return eval_ds
 
@@ -124,63 +135,75 @@ def convert_to_serializable(obj):
 
 
 def answer_single_question(example, model, answers_file, action_type):
-    if action_type == "vanilla":
-        agent = model
-    elif action_type == "code":
-        agent = CodeAgent(
-            tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool()],
-            model=model,
-            additional_authorized_imports=["numpy", "sympy"],
-            max_steps=10,
-        )
-    elif action_type == "tool-calling":
-        agent = ToolCallingAgent(
-            tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool(), PythonInterpreterTool()],
-            model=model,
-            additional_authorized_imports=["numpy", "sympy"],
-            max_steps=10,
-        )
-
-    augmented_question = example["question"]
-    if example["source"] == "SimpleQA":
-        augmented_question += " Answer with only the final number."
-    if example["source"] == "MATH":
-        augmented_question += " Write code, not latex."
+    from multiprocessing import Manager
 
-    start_time = time.time()
+    with Manager() as manager:
+        queue_dict = manager.dict()
+        queue_dict[0] = manager.Queue()
 
-    try:
         if action_type == "vanilla":
-            answer = agent([{"role": "user", "content": augmented_question}]).content
-            token_counts = agent.monitor.get_total_token_counts()
-            intermediate_steps = answer
-        else:
-            # Run agent 🚀
-            answer = str(agent.run(augmented_question))
-            token_counts = agent.monitor.get_total_token_counts()
-            intermediate_steps = [dict(message) for message in agent.write_memory_to_messages()]
-
-        end_time = time.time()
-    except Exception as e:
-        print("Error on ", augmented_question, e)
-        intermediate_steps = []
-        token_counts = {"input": 0, "output": 0}
-        answer = str(e)
-    end_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
-    annotated_example = {
-        "model_id": model.model_id,
-        "agent_action_type": action_type,
-        "question": augmented_question,
-        "original_question": example["question"],
-        "answer": answer,
-        "true_answer": example["true_answer"],
-        "source": example["source"],
-        "intermediate_steps": intermediate_steps,
-        "start_time": start_time,
-        "end_time": end_time,
-        "token_counts": token_counts,
-    }
-    append_answer(annotated_example, answers_file)
+            agent = model
+        elif action_type == "code":
+            agent = CodeAgent(
+                tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool()],
+                model=model,
+                agent_id=0,
+                queue_dict=queue_dict,
+                prompt_templates=EMPTY_PROMPT_TEMPLATES,
+                additional_authorized_imports=["numpy", "sympy"],
+                max_steps=10,
+            )
+        elif action_type == "tool-calling":
+            agent = ToolCallingAgent(
+                tools=[GoogleSearchTool(provider="serper"), VisitWebpageTool(), PythonInterpreterTool()],
+                model=model,
+                agent_id=0,
+                queue_dict=queue_dict,
+                prompt_templates=EMPTY_PROMPT_TEMPLATES,
+                additional_authorized_imports=["numpy", "sympy"],
+                max_steps=10,
+            )
+
+        augmented_question = example["question"]
+        if example["source"] == "SimpleQA":
+            augmented_question += " Answer with only the final number."
+        if example["source"] == "MATH":
+            augmented_question += " Write code, not latex."
+
+        start_time = time.time()
+
+        try:
+            if action_type == "vanilla":
+                answer = agent([{"role": "user", "content": augmented_question}]).content
+                token_counts = agent.monitor.get_total_token_counts()
+                intermediate_steps = answer
+            else:
+                # Run agent 🚀
+                answer = str(agent.run(augmented_question))
+                token_counts = agent.monitor.get_total_token_counts()
+                intermediate_steps = [dict(message) for message in agent.write_memory_to_messages()]
+
+            end_time = time.time()
+        except Exception as e:
+            print("Error on ", augmented_question, e)
+            intermediate_steps = []
+            token_counts = {"input": 0, "output": 0}
+            answer = str(e)
+        end_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
+        annotated_example = {
+            "model_id": model.model_id,
+            "agent_action_type": action_type,
+            "question": augmented_question,
+            "original_question": example["question"],
+            "answer": answer,
+            "true_answer": example["true_answer"],
+            "source": example["source"],
+            "intermediate_steps": intermediate_steps,
+            "start_time": start_time,
+            "end_time": end_time,
+            "token_counts": token_counts,
+        }
+        append_answer(annotated_example, answers_file)
 
 
 def answer_questions(
@@ -234,7 +257,7 @@ def answer_questions(
 if __name__ == "__main__":
     args = parse_arguments()
 
-    eval_ds = load_eval_dataset(args.eval_dataset)
+    eval_ds = load_eval_dataset(args.eval_dataset, num_examples=args.num_examples)
 
     if args.model_type == "LiteLLMModel":
         model = LiteLLMModel(
---FILE---
@@ -2,7 +2,7 @@
  "cells": [
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 1,
    "metadata": {},
    "outputs": [],
    "source": [
@@ -12,7 +12,7 @@
   },
   {
    "cell_type": "code",
-   "execution_count": null,
+   "execution_count": 2,
    "metadata": {},
    "outputs": [],
    "source": [
@@ -38,7 +38,7 @@
     "# Results dataset\n",
     "RESULTS_DATASET = \"smolagents/results\"\n",
     "# Whether to push the results dataset to the Hub\n",
-    "PUSH_RESULTS_DATASET_TO_HUB = True"
+    "PUSH_RESULTS_DATASET_TO_HUB = False"
    ]
   },
   {
@@ -241,6 +241,14 @@
    "execution_count": 4,
    "metadata": {},
    "outputs": [
+    {
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "/home/ecca/GitFiles/dec_smolagents/.venv/lib/python3.12/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html\n",
+      "  from .autonotebook import tqdm as notebook_tqdm\n"
+     ]
+    },
     {
      "name": "stdout",
      "output_type": "stream",
@@ -269,977 +277,774 @@
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:   0%|          | 0/129 [00:00<?, ?it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "Processing tasks:   1%|          | 1/129 [00:07<16:56,  7.94s/it]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:   1%|          | 1/129 [00:08<19:08,  8.98s/it]"
+      "Processing tasks:   4%|▍         | 5/129 [00:08<02:30,  1.21s/it]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
       "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__tool-calling__math\n",
-      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__tool-calling__simpleqa\n"
+      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__tool-calling__simpleqa\n",
+      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__gaia\n",
+      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__math\n",
+      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:   2%|▏         | 3/129 [00:09<05:08,  2.45s/it]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:   5%|▌         | 7/129 [00:08<01:37,  1.25it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:   4%|▍         | 5/129 [00:09<02:31,  1.22s/it]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:   8%|▊         | 10/129 [00:08<00:55,  2.14it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__gaia\n",
-      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__math\n",
-      "smolagents/answers Qwen__Qwen2.5-Coder-32B-Instruct__vanilla__simpleqa\n",
       "smolagents/answers Qwen__Qwen3-235B-A22B__code__gaia\n",
       "smolagents/answers Qwen__Qwen3-235B-A22B__code__math\n",
-      "smolagents/answers Qwen__Qwen3-235B-A22B__code__simpleqa\n"
+      "smolagents/answers Qwen__Qwen3-235B-A22B__code__simpleqa\n",
+      "smolagents/answers Qwen__Qwen3-32B__code__gaia\n",
+      "smolagents/answers Qwen__Qwen3-32B__code__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:   7%|▋         | 9/129 [00:09<01:02,  1.92it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:   9%|▊         | 11/129 [00:09<00:46,  2.55it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers Qwen__Qwen3-32B__code__gaia\n",
-      "smolagents/answers Qwen__Qwen3-32B__code__math\n",
       "smolagents/answers Qwen__Qwen3-32B__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  10%|█         | 13/129 [00:10<00:36,  3.22it/s]"
+      "Processing tasks:   9%|▉         | 12/129 [00:09<00:56,  2.06it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__gaia\n",
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__math\n",
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__simpleqa\n"
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "Processing tasks:  10%|█         | 13/129 [00:11<01:26,  1.34it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  12%|█▏        | 15/129 [00:13<01:26,  1.32it/s]"
+      "Processing tasks:  11%|█         | 14/129 [00:11<01:12,  1.59it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__math\n",
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__code__simpleqa\n",
       "smolagents/answers anthropic__claude-3-5-sonnet-latest__tool-calling__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  13%|█▎        | 17/129 [00:14<01:11,  1.57it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  12%|█▏        | 16/129 [00:12<01:00,  1.86it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
       "smolagents/answers anthropic__claude-3-5-sonnet-latest__tool-calling__math\n",
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__tool-calling__simpleqa\n"
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__tool-calling__simpleqa\n",
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__gaia\n",
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__math\n",
+      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__simpleqa\n",
+      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  15%|█▍        | 19/129 [00:15<00:54,  2.00it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  17%|█▋        | 22/129 [00:12<00:26,  4.07it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__gaia\n",
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__math\n",
-      "smolagents/answers anthropic__claude-3-5-sonnet-latest__vanilla__simpleqa\n",
-      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__gaia\n",
-      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__math\n"
+      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__math\n",
+      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  18%|█▊        | 23/129 [00:15<00:29,  3.65it/s]"
+      "Processing tasks:  19%|█▊        | 24/129 [00:15<00:48,  2.18it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-3-7-sonnet-20250219__code__simpleqa\n"
+      "smolagents/answers anthropic__claude-3-7-sonnet__code__gaia\n",
+      "smolagents/answers anthropic__claude-3-7-sonnet__code__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  19%|█▊        | 24/129 [00:16<00:33,  3.11it/s]"
+      "Processing tasks:  20%|██        | 26/129 [00:16<00:49,  2.09it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-3-7-sonnet__code__gaia\n",
-      "smolagents/answers anthropic__claude-3-7-sonnet__code__math\n"
+      "smolagents/answers anthropic__claude-3-7-sonnet__code__simpleqa\n",
+      "smolagents/answers anthropic__claude-opus-4-20250514__code__gaia\n",
+      "smolagents/answers anthropic__claude-opus-4-20250514__code__math\n",
+      "smolagents/answers anthropic__claude-opus-4-20250514__code__simpleqa\n",
+      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__gaia\n",
+      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  20%|██        | 26/129 [00:17<00:36,  2.81it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  25%|██▍       | 32/129 [00:16<00:24,  3.92it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-3-7-sonnet__code__simpleqa\n"
+      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  21%|██        | 27/129 [00:17<00:38,  2.64it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n",
+      "Processing tasks:  26%|██▋       | 34/129 [00:18<00:39,  2.41it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-opus-4-20250514__code__gaia\n",
-      "smolagents/answers anthropic__claude-opus-4-20250514__code__math\n",
-      "smolagents/answers anthropic__claude-opus-4-20250514__code__simpleqa\n"
+      "Error with anthropic__claude-3-7-sonnet__code__math: [{'expected': SplitInfo(name='test', num_bytes=5828160, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__gaia\n",
+      "Error with anthropic__claude-3-7-sonnet__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=3798372, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__math\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  24%|██▍       | 31/129 [00:17<00:22,  4.36it/s]"
+      "Processing tasks:  28%|██▊       | 36/129 [00:18<00:32,  2.84it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__gaia\n",
-      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__math\n"
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  25%|██▍       | 32/129 [00:19<00:59,  1.63it/s]"
+      "Processing tasks:  29%|██▊       | 37/129 [00:20<00:43,  2.10it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers anthropic__claude-sonnet-4-20250514__code__simpleqa\n"
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  26%|██▌       | 33/129 [00:20<00:54,  1.77it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__gaia\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__math\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__code__simpleqa\n"
+      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  26%|██▋       | 34/129 [00:20<00:46,  2.06it/s]"
+      "\n",
+      "Processing tasks:  30%|███       | 39/129 [00:20<00:40,  2.23it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__gaia\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__math\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1-Distill-Qwen-32B__tool-calling__simpleqa\n",
       "smolagents/answers deepseek-ai__DeepSeek-R1__code__gaia\n",
       "smolagents/answers deepseek-ai__DeepSeek-R1__code__math\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1__code__simpleqa\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__gaia\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__math\n"
+      "Error with anthropic__claude-3-7-sonnet__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5770703, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  31%|███       | 40/129 [00:23<00:41,  2.16it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "Processing tasks:  33%|███▎      | 42/129 [00:22<00:38,  2.25it/s]"
      ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "7b4afbbeaec241e89e79954f9fcc31df",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "b0f8a2cc183e40be90eefd0ee4c56155",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__gaia\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__math\n",
+      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__simpleqa\n"
+     ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "42b36933176543c7b21990531c0aad86",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "Processing tasks:  34%|███▍      | 44/129 [00:22<00:29,  2.88it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  35%|███▍      | 45/129 [00:22<00:28,  2.96it/s]"
+     ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with anthropic__claude-3-7-sonnet__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=3798372, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers deepseek-ai__DeepSeek-R1__tool-calling__simpleqa\n",
-      "Error with anthropic__claude-3-7-sonnet__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5770703, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers gpt-4.5-preview__code__gaia\n",
-      "smolagents/answers gpt-4.5-preview__code__math\n",
-      "Error with anthropic__claude-3-7-sonnet__code__math: [{'expected': SplitInfo(name='test', num_bytes=5828160, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers gpt-4.5-preview__code__simpleqa\n"
+      "smolagents/answers gpt-4.5-preview__code__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  37%|███▋      | 48/129 [00:25<00:29,  2.76it/s]"
+      "Processing tasks:  37%|███▋      | 48/129 [00:24<00:35,  2.28it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers gpt-4.5-preview__vanilla__gaia\n"
+      "smolagents/answers gpt-4.5-preview__code__simpleqa\n",
+      "smolagents/answers gpt-4.5-preview__vanilla__gaia\n",
+      "smolagents/answers gpt-4.5-preview__vanilla__math\n",
+      "smolagents/answers gpt-4.5-preview__vanilla__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  38%|███▊      | 49/129 [00:26<00:31,  2.55it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  42%|████▏     | 54/129 [00:26<00:18,  4.05it/s]"
+      "\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Processing tasks:  40%|███▉      | 51/129 [00:26<00:37,  2.10it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers gpt-4.5-preview__vanilla__math\n",
-      "smolagents/answers gpt-4.5-preview__vanilla__simpleqa\n",
+      "Error with deepseek-ai__DeepSeek-R1__tool-calling__math: [{'expected': SplitInfo(name='test', num_bytes=4380804, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__code__gaia\n",
+      "Error with deepseek-ai__DeepSeek-R1__tool-calling__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=4328100, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__code__math\n",
-      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__code__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__tool-calling__gaia\n",
-      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__tool-calling__math\n"
+      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  43%|████▎     | 56/129 [00:28<00:29,  2.50it/s]"
+      "Processing tasks:  42%|████▏     | 54/129 [00:26<00:23,  3.13it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
+      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__tool-calling__gaia\n"
+     ]
+    },
+    {
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "Processing tasks:  43%|████▎     | 55/129 [00:28<00:38,  1.94it/s]"
+     ]
+    },
+    {
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__tool-calling__math\n",
       "smolagents/answers meta-llama__Llama-3.1-70B-Instruct__tool-calling__simpleqa\n",
-      "smolagents/answerssmolagents/answers meta-llama__Llama-3.1-8B-Instruct__code__math\n",
-      " meta-llama__Llama-3.1-8B-Instruct__code__gaia\n",
-      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__code__simpleqa\n"
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__code__gaia\n",
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__code__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  44%|████▍     | 57/129 [00:29<00:32,  2.25it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  46%|████▌     | 59/129 [00:29<00:30,  2.27it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  48%|████▊     | 62/129 [00:29<00:20,  3.26it/s]"
      ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "c46e4c9dd8e749abb544716f4c2228be",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__code__simpleqa\n",
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__tool-calling__gaia\n",
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__tool-calling__math\n",
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__tool-calling__simpleqa\n"
+     ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "13af80727853437ca4af0d6361aaf1bd",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+     ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "7a4b0a23082c40a48f41ac9212e5492b",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__vanilla__gaia\n"
+     ]
+    },
+    {
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "Processing tasks:  50%|████▉     | 64/129 [00:31<00:31,  2.08it/s]"
+     ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answerssmolagents/answers meta-llama__Llama-3.1-8B-Instruct__tool-calling__math\n",
-      " meta-llama__Llama-3.1-8B-Instruct__tool-calling__gaia\n",
-      "Error with deepseek-ai__DeepSeek-R1__tool-calling__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=4328100, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__tool-calling__simpleqa\n",
-      "Error with deepseek-ai__DeepSeek-R1__tool-calling__math: [{'expected': SplitInfo(name='test', num_bytes=4380804, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__vanilla__gaia\n",
-      "Error with deepseek-ai__DeepSeek-R1__tool-calling__gaia: [{'expected': SplitInfo(name='test', num_bytes=2866077, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__vanilla__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  50%|█████     | 65/129 [00:32<00:26,  2.37it/s]"
+      "Processing tasks:  50%|█████     | 65/129 [00:31<00:28,  2.26it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__vanilla__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__gaia\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__math\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__gaia\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__math\n",
-      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__simpleqa\n"
+      "smolagents/answers meta-llama__Llama-3.1-8B-Instruct__vanilla__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  56%|█████▌    | 72/129 [00:33<00:17,  3.22it/s]"
+      "Processing tasks:  51%|█████     | 66/129 [00:32<00:25,  2.46it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__gaia\n"
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  57%|█████▋    | 73/129 [00:34<00:18,  3.10it/s]"
+      "Processing tasks:  52%|█████▏    | 67/129 [00:33<00:35,  1.77it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__math\n"
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__math\n",
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__code__simpleqa\n",
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__gaia\n",
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__math\n",
+      "smolagents/answers meta-llama__Llama-3.2-3B-Instruct__vanilla__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  57%|█████▋    | 74/129 [00:35<00:23,  2.36it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  58%|█████▊    | 75/129 [00:35<00:20,  2.60it/s]"
+      "Processing tasks:  56%|█████▌    | 72/129 [00:34<00:18,  3.12it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__gaia\n",
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__math\n"
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  60%|██████    | 78/129 [00:36<00:14,  3.64it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "Processing tasks:  57%|█████▋    | 73/129 [00:35<00:24,  2.30it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-4-Maverick-17B-128E-Instruct__code__gaia\n",
-      "smolagents/answers meta-llama__Llama-4-Maverick-17B-128E-Instruct__code__math\n"
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__math\n",
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__code__simpleqa\n",
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  63%|██████▎   | 81/129 [00:36<00:08,  5.80it/s]"
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n",
+      "Processing tasks:  62%|██████▏   | 80/129 [00:36<00:13,  3.67it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__math\n",
+      "Error with deepseek-ai__DeepSeek-R1__tool-calling__gaia: [{'expected': SplitInfo(name='test', num_bytes=2866077, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers meta-llama__Llama-3.3-70B-Instruct__vanilla__simpleqa\n",
+      "smolagents/answers meta-llama__Llama-4-Maverick-17B-128E-Instruct__code__gaia\n",
+      "smolagents/answers meta-llama__Llama-4-Maverick-17B-128E-Instruct__code__math\n",
       "smolagents/answers meta-llama__Llama-4-Maverick-17B-128E-Instruct__code__simpleqa\n",
-      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__gaia\n",
-      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__math\n"
+      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  65%|██████▌   | 84/129 [00:38<00:19,  2.34it/s]"
+      "Processing tasks:  64%|██████▎   | 82/129 [00:39<00:23,  1.97it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__simpleqa\n",
-      "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__code__gaia\n"
+      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__math\n",
+      "smolagents/answers meta-llama__Llama-4-Scout-17B-16E-Instruct__code__simpleqa\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "Processing tasks:  65%|██████▌   | 84/129 [00:40<00:24,  1.87it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  66%|██████▌   | 85/129 [00:38<00:16,  2.71it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  67%|██████▋   | 87/129 [00:39<00:11,  3.76it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "Processing tasks:  68%|██████▊   | 88/129 [00:40<00:13,  3.07it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
+      "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__code__gaia\n",
       "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__code__math\n",
       "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__code__simpleqa\n",
       "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__vanilla__gaia\n",
       "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__vanilla__math\n",
-      "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__vanilla__simpleqa\n"
+      "smolagents/answers mistralai__Mistral-Nemo-Instruct-2407__vanilla__simpleqa\n",
+      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  70%|██████▉   | 90/129 [00:41<00:21,  1.85it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  72%|███████▏  | 93/129 [00:43<00:13,  2.63it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__gaia\n"
+      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__math\n",
+      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__simpleqa\n",
+      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__gaia\n",
+      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__math\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  74%|███████▎  | 95/129 [00:42<00:08,  3.82it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "\n",
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Processing tasks:  74%|███████▎  | 95/129 [00:44<00:15,  2.15it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__math\n",
-      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__code__simpleqa\n",
-      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__gaia\n",
-      "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__math\n",
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=5131526, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__simpleqa\n",
-      "smolagents/answers o1__code__gaia\n",
-      "smolagents/answers o1__code__math\n"
+      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__math: [{'expected': SplitInfo(name='test', num_bytes=3183827, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers o1__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  76%|███████▌  | 98/129 [00:42<00:05,  5.32it/s]"
+      "\n",
+      "\n",
+      "\u001b[A\u001b[A\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
+      "Error with mistralai__Mistral-Nemo-Instruct-2407__vanilla__math: [{'expected': SplitInfo(name='test', num_bytes=68830, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers o1__code__math\n",
+      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=3355637, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers o1__code__simpleqa\n",
+      "Error with mistralai__Mistral-Nemo-Instruct-2407__vanilla__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=12216, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers o1__vanilla__gaia\n"
      ]
     },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "2842d386273f4e6a8c7cc1752562e21e",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "709eb58572604a0294efdcc308b371c1",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "ca66a45545694c7997155c1962456267",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "99e6d09ce44042748d5119b5e72c7d2c",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "c33103c0875c4e7499184e9775172696",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  78%|███████▊  | 100/129 [00:45<00:15,  1.85it/s]"
+      "\n",
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Processing tasks:  78%|███████▊  | 100/129 [00:44<00:07,  3.82it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__math: [{'expected': SplitInfo(name='test', num_bytes=3183827, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers o1__vanilla__math\n",
       "Error with mistralai__Mistral-Nemo-Instruct-2407__vanilla__gaia: [{'expected': SplitInfo(name='test', num_bytes=38307, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers o1__vanilla__simpleqa\n",
-      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=3355637, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers o3-mini__code__gaia\n",
-      "Error with mistralai__Mistral-Nemo-Instruct-2407__vanilla__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=12216, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers o3-mini__code__math\n",
-      "Error with mistralai__Mistral-Nemo-Instruct-2407__vanilla__math: [{'expected': SplitInfo(name='test', num_bytes=68830, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers o3-mini__code__simpleqa\n"
+      "smolagents/answers o1__vanilla__math\n",
+      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5563749, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers o1__vanilla__simpleqa\n"
      ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "85affe30643e41a0bf102cfacced33c3",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  79%|███████▉  | 102/129 [00:47<00:13,  2.06it/s]"
+     ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with mistralai__Mistral-Nemo-Instruct-2407__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5563749, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers openai__gpt-4o__code__gaia\n",
-      "smolagents/answers openai__gpt-4o__code__math\n",
-      "smolagents/answers openai__gpt-4o__code__simpleqa\n"
+      "smolagents/answers o3-mini__code__gaia\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  82%|████████▏ | 106/129 [00:47<00:10,  2.23it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+      "\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n"
      ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "5087a936fd984f90af91677621dc55ca",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=7870820, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers o3-mini__code__math\n"
+     ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "a9d199e62c6f4dddb23951f32a18ebec",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]\n"
+     ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "da7d189c35144d5ebcfd26f62878d755",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stdout",
+     "output_type": "stream",
+     "text": [
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__math: [{'expected': SplitInfo(name='test', num_bytes=7923480, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers o3-mini__code__simpleqa\n",
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__gaia: [{'expected': SplitInfo(name='test', num_bytes=3471836, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers openai__gpt-4o__code__gaia\n"
+     ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  83%|████████▎ | 107/129 [00:48<00:10,  2.08it/s]"
+      "Processing tasks:  83%|████████▎ | 107/129 [00:49<00:09,  2.41it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__gaia: [{'expected': SplitInfo(name='test', num_bytes=5131526, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers openai__gpt-4o__code__math\n",
+      "smolagents/answers openai__gpt-4o__code__simpleqa\n",
       "smolagents/answers openai__gpt-4o__tool-calling__gaia\n",
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__math: [{'expected': SplitInfo(name='test', num_bytes=5327306, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
       "smolagents/answers openai__gpt-4o__tool-calling__math\n",
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=7870820, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers openai__gpt-4o__tool-calling__simpleqa\n",
-      "smolagents/answers openai__gpt-4o__vanilla__gaia\n"
+      "smolagents/answers openai__gpt-4o__tool-calling__simpleqa\n"
      ]
     },
     {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "589ef02a29de43c68d42926b927a779b",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "2907d6484b84456c9c0a109effe120e9",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
+     "name": "stderr",
+     "output_type": "stream",
+     "text": [
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n"
+     ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5274651, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
+      "smolagents/answers openai__gpt-4o__vanilla__gaia\n",
       "smolagents/answers openai__gpt-4o__vanilla__math\n",
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__code__math: [{'expected': SplitInfo(name='test', num_bytes=7923480, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n",
-      "smolagents/answers openai__gpt-4o__vanilla__simpleqa\n"
+      "smolagents/answers openai__gpt-4o__vanilla__simpleqa\n",
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__math: [{'expected': SplitInfo(name='test', num_bytes=5327306, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n"
      ]
     },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "b68df606bd4744be9a73d086abef54ba",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Generating test split:   0%|          | 0/32 [00:00<?, ? examples/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "Processing tasks:  88%|████████▊ | 114/129 [00:48<00:03,  4.10it/s]"
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  90%|████████▉ | 116/129 [00:51<00:03,  3.89it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Generating test split:   0%|          | 0/50 [00:00<?, ? examples/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "\n",
+      "/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
+      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
+      "Processing tasks:  95%|█████████▍| 122/129 [00:52<00:01,  4.63it/s]"
      ]
     },
     {
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__gaia: [{'expected': SplitInfo(name='test', num_bytes=3471836, num_examples=32, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n"
+      "Error with mistralai__Mistral-Small-24B-Instruct-2501__tool-calling__simpleqa: [{'expected': SplitInfo(name='test', num_bytes=5274651, num_examples=50, shard_lengths=None, dataset_name=None), 'recorded': SplitInfo(name='test', num_bytes=0, num_examples=0, shard_lengths=None, dataset_name='answers')}]\n"
      ]
     },
     {
      "name": "stderr",
      "output_type": "stream",
      "text": [
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  90%|████████▉ | 116/129 [00:51<00:05,  2.29it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
-      "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  95%|█████████▍| 122/129 [00:51<00:01,  3.63it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "Processing tasks:  98%|█████████▊| 126/129 [00:53<00:00,  4.88it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks:  96%|█████████▌| 124/129 [00:51<00:01,  4.14it/s]/tmp/ipykernel_760138/1854554187.py:87: UserWarning: Answer lists have different lengths, returning False.\n",
+      "Processing tasks:  98%|█████████▊| 127/129 [00:54<00:00,  4.12it/s]/tmp/ipykernel_20358/3316273531.py:86: UserWarning: Answer lists have different lengths, returning False.\n",
       "  warnings.warn(\"Answer lists have different lengths, returning False.\", UserWarning)\n",
-      "Processing tasks: 100%|██████████| 129/129 [00:52<00:00,  2.47it/s]\n"
+      "Processing tasks: 100%|██████████| 129/129 [00:57<00:00,  2.26it/s]\n"
      ]
     },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "f7f577c82d65428181772b7f9af5c929",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Uploading the dataset shards:   0%|          | 0/1 [00:00<?, ?it/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "eed1db213ecf48219a6a9f10c92d751e",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Creating parquet from Arrow format:   0%|          | 0/1 [00:00<?, ?ba/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "605dbeb90e0548a6bbaf21332e08a6e3",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "Uploading...:   0%|          | 0.00/2.81k [00:00<?, ?B/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
-    {
-     "data": {
-      "application/vnd.jupyter.widget-view+json": {
-       "model_id": "2ce25caa384042f6b4e289d36a14ae44",
-       "version_major": 2,
-       "version_minor": 0
-      },
-      "text/plain": [
-       "README.md:   0%|          | 0.00/810 [00:00<?, ?B/s]"
-      ]
-     },
-     "metadata": {},
-     "output_type": "display_data"
-    },
     {
      "data": {
       "text/html": [
@@ -1270,24 +1075,24 @@
        "  <tbody>\n",
        "    <tr>\n",
        "      <th>0</th>\n",
-       "      <td>Qwen/Qwen2.5-Coder-32B-Instruct</td>\n",
+       "      <td>Qwen/QwQ-32B</td>\n",
        "      <td>code</td>\n",
-       "      <td>GAIA</td>\n",
-       "      <td>21.88</td>\n",
+       "      <td>MATH</td>\n",
+       "      <td>94.00</td>\n",
        "    </tr>\n",
        "    <tr>\n",
        "      <th>1</th>\n",
-       "      <td>Qwen/Qwen2.5-72B-Instruct</td>\n",
+       "      <td>Qwen/QwQ-32B</td>\n",
        "      <td>code</td>\n",
        "      <td>SimpleQA</td>\n",
-       "      <td>88.00</td>\n",
+       "      <td>74.00</td>\n",
        "    </tr>\n",
        "    <tr>\n",
        "      <th>2</th>\n",
-       "      <td>Qwen/Qwen2.5-72B-Instruct</td>\n",
+       "      <td>Qwen/QwQ-32B</td>\n",
        "      <td>code</td>\n",
-       "      <td>MATH</td>\n",
-       "      <td>76.00</td>\n",
+       "      <td>GAIA</td>\n",
+       "      <td>37.50</td>\n",
        "    </tr>\n",
        "    <tr>\n",
        "      <th>3</th>\n",
@@ -1298,22 +1103,22 @@
        "    </tr>\n",
        "    <tr>\n",
        "      <th>4</th>\n",
-       "      <td>Qwen/Qwen2.5-Coder-32B-Instruct</td>\n",
-       "      <td>tool-calling</td>\n",
+       "      <td>Qwen/Qwen2.5-72B-Instruct</td>\n",
+       "      <td>code</td>\n",
        "      <td>GAIA</td>\n",
-       "      <td>18.75</td>\n",
+       "      <td>28.12</td>\n",
        "    </tr>\n",
        "  </tbody>\n",
        "</table>\n",
        "</div>"
       ],
       "text/plain": [
-       "                          model_id agent_action_type    source    acc\n",
-       "0  Qwen/Qwen2.5-Coder-32B-Instruct              code      GAIA  21.88\n",
-       "1        Qwen/Qwen2.5-72B-Instruct              code  SimpleQA  88.00\n",
-       "2        Qwen/Qwen2.5-72B-Instruct              code      MATH  76.00\n",
-       "3         Qwen/Qwen2.5-7B-Instruct           vanilla  SimpleQA   4.00\n",
-       "4  Qwen/Qwen2.5-Coder-32B-Instruct      tool-calling      GAIA  18.75"
+       "                    model_id agent_action_type    source    acc\n",
+       "0               Qwen/QwQ-32B              code      MATH  94.00\n",
+       "1               Qwen/QwQ-32B              code  SimpleQA  74.00\n",
+       "2               Qwen/QwQ-32B              code      GAIA  37.50\n",
+       "3   Qwen/Qwen2.5-7B-Instruct           vanilla  SimpleQA   4.00\n",
+       "4  Qwen/Qwen2.5-72B-Instruct              code      GAIA  28.12"
       ]
      },
      "execution_count": 4,
@@ -1361,7 +1166,7 @@
   },
   {
    "cell_type": "code",
-   "execution_count": 8,
+   "execution_count": 6,
    "metadata": {},
    "outputs": [
     {
@@ -2141,7 +1946,7 @@
   },
   {
    "cell_type": "code",
-   "execution_count": 18,
+   "execution_count": 8,
    "metadata": {},
    "outputs": [
     {
@@ -2304,7 +2109,7 @@
  ],
  "metadata": {
   "kernelspec": {
-   "display_name": "smolagents",
+   "display_name": "dec_smolagents",
    "language": "python",
    "name": "python3"
   },
---FILE---
@@ -44,6 +44,8 @@
 if TYPE_CHECKING:
     import PIL.Image
 
+from langfuse_setup import langfuse
+
 from .agent_types import AgentAudio, AgentImage
 from .default_tools import TOOL_MAPPING, FinalAnswerTool
 from .local_python_executor import BASE_BUILTIN_MODULES, LocalPythonExecutor, PythonExecutor
@@ -85,8 +87,6 @@
     truncate_content,
 )
 
-from langfuse_setup import langfuse
-
 
 logger = getLogger(__name__)
 
@@ -279,15 +279,15 @@ def __init__(
         self.prompt_templates = prompt_templates or EMPTY_PROMPT_TEMPLATES
         if prompt_templates is not None:
             missing_keys = set(EMPTY_PROMPT_TEMPLATES.keys()) - set(prompt_templates.keys())
-            assert (
-                not missing_keys
-            ), f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
+            assert not missing_keys, (
+                f"Some prompt templates are missing from your custom `prompt_templates`: {missing_keys}"
+            )
             for key, value in EMPTY_PROMPT_TEMPLATES.items():
                 if isinstance(value, dict):
                     for subkey in value.keys():
-                        assert (
-                            key in prompt_templates.keys() and (subkey in prompt_templates[key].keys())
-                        ), f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
+                        assert key in prompt_templates.keys() and (subkey in prompt_templates[key].keys()), (
+                            f"Some prompt templates are missing from your custom `prompt_templates`: {subkey} under {key}"
+                        )
 
         self.max_steps = max_steps
         self.max_runtime = max_runtime
@@ -371,9 +371,9 @@ def _setup_managed_agents(self, managed_agents: list | None = None) -> None:
         """Setup managed agents with proper logging."""
         self.managed_agents = {}
         if managed_agents:
-            assert all(
-                agent.name and agent.description for agent in managed_agents
-            ), "All managed agents need both a name and a description!"
+            assert all(agent.name and agent.description for agent in managed_agents), (
+                "All managed agents need both a name and a description!"
+            )
             self.managed_agents = {agent.name: agent for agent in managed_agents}
             # Ensure managed agents can be called as tools by the model: set their inputs and output_type
             for agent in self.managed_agents.values():
---FILE---
@@ -145,9 +145,9 @@ def validate_arguments(self):
         # Validate inputs
         for input_name, input_content in self.inputs.items():
             assert isinstance(input_content, dict), f"Input '{input_name}' should be a dictionary."
-            assert (
-                "type" in input_content and "description" in input_content
-            ), f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
+            assert "type" in input_content and "description" in input_content, (
+                f"Input '{input_name}' should have keys 'type' and 'description', has only {list(input_content.keys())}."
+            )
             if input_content["type"] not in AUTHORIZED_TYPES:
                 raise Exception(
                     f"Input '{input_name}': type '{input_content['type']}' is not an authorized value, should be one of {AUTHORIZED_TYPES}."
@@ -173,17 +173,17 @@ def validate_arguments(self):
                 "properties"
             ]  # This function will not raise an error on missing docstrings, contrary to get_json_schema
             for key, value in self.inputs.items():
-                assert (
-                    key in json_schema
-                ), f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
+                assert key in json_schema, (
+                    f"Input '{key}' should be present in function signature, found only {json_schema.keys()}"
+                )
                 if "nullable" in value:
-                    assert (
-                        "nullable" in json_schema[key]
-                    ), f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
+                    assert "nullable" in json_schema[key], (
+                        f"Nullable argument '{key}' in inputs should have key 'nullable' set to True in function signature."
+                    )
                 if key in json_schema and "nullable" in json_schema[key]:
-                    assert (
-                        "nullable" in value
-                    ), f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
+                    assert "nullable" in value, (
+                        f"Nullable argument '{key}' in function signature should have key 'nullable' set to True in inputs."
+                    )
 
     def forward(self, *args, **kwargs):
         return NotImplementedError("Write this method in your subclass of `Tool`.")
---FILE---
@@ -0,0 +1,54 @@
+import importlib.util
+import pathlib
+
+from datasets import Dataset
+from test_agents import FakeCodeModel
+
+from smolagents.tools import Tool
+
+
+spec = importlib.util.spec_from_file_location(
+    "dec_run",
+    pathlib.Path(__file__).resolve().parents[1] / "examples" / "decentralized_smolagents_benchmark copy" / "run.py",
+)
+dec_run = importlib.util.module_from_spec(spec)
+spec.loader.exec_module(dec_run)
+
+
+class DummyTool(Tool):
+    def __init__(self, name: str):
+        self.name = name
+        self.description = "dummy"
+        self.inputs = {}
+        self.output_type = "string"
+
+    def forward(self) -> str:
+        return "dummy"
+
+
+def test_decentralized_run(tmp_path, monkeypatch):
+    monkeypatch.setattr(dec_run.datasets, "get_dataset_config_names", lambda ds: ["gaia", "math", "simpleqa"])
+    fake_datasets = {
+        "gaia": Dataset.from_dict({"question": ["red planet?"], "true_answer": ["Mars"], "source": ["GAIA"]}),
+        "math": Dataset.from_dict({"question": ["2+2?"], "true_answer": ["4"], "source": ["MATH"]}),
+        "simpleqa": Dataset.from_dict(
+            {"question": ["author of 1984?"], "true_answer": ["George Orwell"], "source": ["SimpleQA"]}
+        ),
+    }
+    monkeypatch.setattr(dec_run.datasets, "load_dataset", lambda dataset, task, split=None: fake_datasets[task])
+    monkeypatch.setattr(dec_run, "GoogleSearchTool", lambda provider="serper": DummyTool("search"))
+    monkeypatch.setattr(dec_run, "VisitWebpageTool", lambda *args, **kwargs: DummyTool("visit"))
+
+    class DummyModel(FakeCodeModel):
+        def __init__(self):
+            super().__init__(model_id="dummy-model")
+
+    monkeypatch.setattr(dec_run, "InferenceClientModel", lambda model_id, provider=None, max_tokens=8192: DummyModel())
+
+    eval_ds = dec_run.load_eval_dataset("dummy", num_examples=1)
+    model = dec_run.InferenceClientModel("dummy-model")
+    dec_run.answer_questions(eval_ds, model, date="2025-01-01", parallel_workers=1, output_dir=str(tmp_path))
+
+    for task in ["gaia", "math", "simpleqa"]:
+        file = tmp_path / f"{model.model_id.replace('/', '__')}__code__{task}__2025-01-01.jsonl"
+        assert file.exists()
---FILE---
@@ -2,7 +2,7 @@
 logs
 tmp
 wandb
-langfuse_setup
+langfuse_setup.py
 
 
 # Data
---FILE---
@@ -257,7 +257,13 @@ def replacement(match):
 
                 return re.sub(pattern, replacement, source_code)
 
-            forward_source_code = forward_source_code.replace(self.name, "forward")
+            # Rename the function definition without affecting references in the body
+            forward_source_code = re.sub(
+                rf"def\s+{re.escape(self.name)}\s*\(",
+                "def forward(",
+                forward_source_code,
+                count=1,
+            )
             forward_source_code = add_self_argument(forward_source_code)
             forward_source_code = forward_source_code.replace("@tool", "").strip()
             tool_code += "\n\n" + textwrap.indent(forward_source_code, "    ")
---FILE---
@@ -118,7 +118,7 @@ def load_model(
     elif model_type == "InferenceClientModel":
         return InferenceClientModel(
             model_id=model_id,
-            token=api_key or os.getenv("HF_API_KEY"),
+            token=api_key or os.getenv("HF_TOKEN"),
             provider=provider,
         )
     else:
---FILE---
@@ -17,7 +17,7 @@ uv pip install .
 flit install
 ```
 
-3. Pass Hugging face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
+3. Pass Hugging Face key as an environment variable: run `export HF_TOKEN=your_huggingface_api_key_here`
 You can also set mistral-AI API keys.
 
 4. Compile the file:
---FILE---
@@ -82,6 +82,7 @@
     AgentError,
     AgentExecutionError,
     AgentGenerationError,
+    AgentMaxRuntimeError,
     AgentMaxStepsError,
     AgentParsingError,
     AgentToolCallError,
@@ -233,6 +234,7 @@ class MultiStepAgent(ABC):
         prompt_templates ([`~agents.PromptTemplates`], *optional*): Prompt templates.
         instructions (`str`, *optional*): Custom instructions for the agent, will be inserted in the system prompt.
         max_steps (`int`, default `20`): Maximum number of steps the agent can take to solve the task.
+        max_runtime (`int`, default `300`): Maximum runtime allowed for `run()` in seconds.
         add_base_tools (`bool`, default `False`): Whether to add the base tools to the agent's tools.
         verbosity_level (`LogLevel`, default `LogLevel.INFO`): Level of verbosity of the agent's logs.
         grammar (`dict[str, str]`, *optional*): Grammar used to parse the LLM output.
@@ -258,6 +260,7 @@ def __init__(
         prompt_templates: PromptTemplates | None = None,
         instructions: str | None = None,
         max_steps: int = 20,
+        max_runtime: int = 300,
         add_base_tools: bool = False,
         verbosity_level: LogLevel = LogLevel.INFO,
         grammar: dict[str, str] | None = None,
@@ -287,6 +290,7 @@ def __init__(
                         )
 
         self.max_steps = max_steps
+        self.max_runtime = max_runtime
         self.step_number = 0
         if grammar is not None:
             warnings.warn(
@@ -378,48 +382,32 @@ def _validate_tools_and_managed_agents(self, tools, managed_agents):
                 f"{[name for name in tool_and_managed_agent_names if tool_and_managed_agent_names.count(name) > 1]}"
             )
 
-    def run(
-        self,
-        task: str,
-        stream: bool = False,
-        reset: bool = True,
-        images: list["PIL.Image.Image"] | None = None,
-        additional_args: dict | None = None,
-        max_steps: int | None = None,
-    ):
-        """
-        Run the agent for the given task.
 
-        Args:
-            task (`str`): Task to perform.
-            stream (`bool`): Whether to run in streaming mode.
-                If `True`, returns a generator that yields each step as it is executed. You must iterate over this generator to process the individual steps (e.g., using a for loop or `next()`).
-                If `False`, executes all steps internally and returns only the final answer after completion.
-            reset (`bool`): Whether to reset the conversation or keep it going from previous run.
-            images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
-            additional_args (`dict`, *optional*): Any other variables that you want to pass to the agent run, for instance images or dataframes. Give them clear names!
-            max_steps (`int`, *optional*): Maximum number of steps the agent can take to solve the task. if not provided, will use the agent's default value.
-
-        Example:
-        ```py
-        from smolagents import CodeAgent
-        agent = CodeAgent(tools=[])
-        agent.run("What is the result of 2 power 3.7384?")
-        ```
-        """
-        max_steps = max_steps or self.max_steps
-        self.task = task
-        self.interrupt_switch = False
-        if additional_args is not None:
-            self.state.update(additional_args)
-            self.task += f"""
-You have been provided with these additional arguments, that you can access using the keys as variables in your python code:
-{str(additional_args)}."""
+def run(
+    self,
+    task: str | None = None,
+    reset: bool = True,
+    images: list["PIL.Image.Image"] | None = None,
+    additional_args: dict | None = None,
+    max_runtime: int | None = None,  # Maximum runtime in seconds
+):
+    """
+    Run the agent in a decentralized manner, processing tasks from its queue.
+    The vanilla method use a centralized ReAct loop, but this method allows for decentralized processing.
 
-        self.memory.system_prompt = SystemPromptStep(system_prompt=self.system_prompt)
-        if reset:
-            self.memory.reset()
-            self.monitor.reset()
+    Args:
+        task (`str`, *optional*): Initial task to perform.
+        reset (`bool`): Whether to reset the conversation or keep it going.
+        images (`list[PIL.Image.Image]`, *optional*): Image(s) objects.
+        additional_args (`dict`, *optional*): Additional variables for the agent.
+        max_runtime (`int`, *optional*): Maximum runtime in seconds before terminating. If None, uses
+            the agent's `max_runtime` attribute.
+    """
+    if reset:
+        self.memory.reset()
+        self.monitor.reset()
+        self.step_number = 0
+        self.interrupt_switch = False
 
         self.logger.log_task(
             content=self.task.strip(),
@@ -433,56 +421,21 @@ def run(
             self.python_executor.send_variables(variables=self.state)
             self.python_executor.send_tools({**self.tools, **self.managed_agents})
 
-        if stream:
-            # The steps are returned as they are executed through a generator to iterate on.
-            return self._run_stream(task=self.task, max_steps=max_steps, images=images)
-        run_start_time = time.time()
-        # Outputs are returned only at the end. We only look at the last step.
-
-        steps = list(self._run_stream(task=self.task, max_steps=max_steps, images=images))
-        assert isinstance(steps[-1], FinalAnswerStep)
-        output = steps[-1].output
-
-        if self.return_full_result:
-            total_input_tokens = 0
-            total_output_tokens = 0
-            correct_token_usage = True
-            for step in self.memory.steps:
-                if isinstance(step, (ActionStep, PlanningStep)):
-                    if step.token_usage is None:
-                        correct_token_usage = False
-                        break
-                    else:
-                        total_input_tokens += step.token_usage.input_tokens
-                        total_output_tokens += step.token_usage.output_tokens
-            if correct_token_usage:
-                token_usage = TokenUsage(input_tokens=total_input_tokens, output_tokens=total_output_tokens)
-            else:
-                token_usage = None
-
-            if self.memory.steps and isinstance(getattr(self.memory.steps[-1], "error", None), AgentMaxStepsError):
-                state = "max_steps_error"
-            else:
-                state = "success"
+    # Decentralized loop: process messages and tasks
+    if max_runtime is None:
+        max_runtime = self.max_runtime
 
-            messages = self.memory.get_full_steps()
+    start_time = time.time()
+    try:
+        while True:
+            if max_runtime is not None and time.time() - start_time >= max_runtime:
+                raise AgentMaxRuntimeError("Reached maximum runtime.", self.logger)
 
-            return RunResult(
-                output=output,
-                token_usage=token_usage,
-                messages=messages,
-                timing=Timing(start_time=run_start_time, end_time=time.time()),
-                state=state,
-            )
+            self.step_number += 1
 
-        return output
+            if self.step_number > self.max_steps:
+                raise AgentMaxStepsError("Reached maximum number of steps.", self.logger)
 
-    def _run_stream(
-        self, task: str, max_steps: int, images: list["PIL.Image.Image"] | None = None
-    ) -> Generator[ActionStep | PlanningStep | FinalAnswerStep | ChatMessageStreamDelta]:
-        self.step_number = 1
-        returned_final_answer = False
-        while not returned_final_answer and self.step_number <= max_steps:
             if self.interrupt_switch:
                 raise AgentError("Agent interrupted.", self.logger)
 
@@ -528,7 +481,11 @@ def _run_stream(
             except AgentGenerationError as e:
                 # Agent generation errors are not caused by a Model error but an implementation error: so we should raise them and exit.
                 raise e
-            except AgentError as e:
+            except AgentMaxRuntimeError as e:
+        self.logger.log(f"Max runtime reached: {e}", level=LogLevel.WARNING)
+        final_answer = self._handle_max_runtime_reached(self.task, images)
+        return final_answer
+    except AgentError as e:
                 # Other AgentError types are caused by the Model, so we should log them and iterate.
                 action_step.error = e
             finally:
@@ -571,6 +528,20 @@ def _handle_max_steps_reached(self, task: str, images: list["PIL.Image.Image"])
         self.memory.steps.append(final_memory_step)
         return final_answer.content
 
+    def _handle_max_runtime_reached(self, task: str, images: list["PIL.Image.Image"]) -> Any:
+        action_step_start_time = time.time()
+        final_answer = self.provide_final_answer(task, images)
+        final_memory_step = ActionStep(
+            step_number=self.step_number,
+            error=AgentMaxRuntimeError("Reached max runtime.", self.logger),
+            timing=Timing(start_time=action_step_start_time, end_time=time.time()),
+            token_usage=final_answer.token_usage,
+        )
+        final_memory_step.action_output = final_answer.content
+        self._finalize_step(final_memory_step)
+        self.memory.steps.append(final_memory_step)
+        return final_answer.content
+
     def _generate_planning_step(
         self, task, is_first_step: bool, step: int
     ) -> Generator[ChatMessageStreamDelta | PlanningStep]:
@@ -985,6 +956,7 @@ def to_dict(self) -> dict[str, Any]:
             "managed_agents": [managed_agent.to_dict() for managed_agent in self.managed_agents.values()],
             "prompt_templates": self.prompt_templates,
             "max_steps": self.max_steps,
+            "max_runtime": self.max_runtime,
             "verbosity_level": int(self.logger.level),
             "grammar": self.grammar,
             "planning_interval": self.planning_interval,
@@ -1024,6 +996,7 @@ def from_dict(cls, agent_dict: dict[str, Any], **kwargs) -> "MultiStepAgent":
             "tools": tools,
             "prompt_templates": agent_dict.get("prompt_templates"),
             "max_steps": agent_dict.get("max_steps"),
+            "max_runtime": agent_dict.get("max_runtime"),
             "verbosity_level": agent_dict.get("verbosity_level"),
             "grammar": agent_dict.get("grammar"),
             "planning_interval": agent_dict.get("planning_interval"),
---FILE---
@@ -21,6 +21,7 @@
 import logging
 import math
 import re
+import time
 from collections.abc import Callable, Mapping
 from functools import wraps
 from importlib import import_module
@@ -52,6 +53,7 @@ class InterpreterError(ValueError):
 DEFAULT_MAX_LEN_OUTPUT = 50000
 MAX_OPERATIONS = 10000000
 MAX_WHILE_ITERATIONS = 1000000
+DEFAULT_EXECUTION_TIMEOUT = 300  # seconds
 
 
 def custom_print(*args):
@@ -1342,6 +1344,9 @@ def evaluate_ast(
         raise InterpreterError(
             f"Reached the max number of operations of {MAX_OPERATIONS}. Maybe there is an infinite loop somewhere in the code, or you're just asking too many calculations."
         )
+    if "_start_time" in state and "_timeout" in state and state["_timeout"] is not None:
+        if time.time() - state["_start_time"] > state["_timeout"]:
+            raise InterpreterError(f"Maximum execution time of {state['_timeout']} seconds exceeded")
     state["_operations_count"]["counter"] += 1
     common_params = (state, static_tools, custom_tools, authorized_imports)
     if isinstance(expression, ast.Assign):
@@ -1476,6 +1481,7 @@ def evaluate_python_code(
     state: dict[str, Any] | None = None,
     authorized_imports: list[str] = BASE_BUILTIN_MODULES,
     max_print_outputs_length: int = DEFAULT_MAX_LEN_OUTPUT,
+    timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
 ):
     """
     Evaluate a python expression using the content of the variables stored in a state and only evaluating a given set
@@ -1496,6 +1502,7 @@ def evaluate_python_code(
             A dictionary mapping variable names to values. The `state` should contain the initial inputs but will be
             updated by this function to contain all variables as they are evaluated.
             The print outputs will be stored in the state under the key "_print_outputs".
+        timeout (`int`, *optional*): Maximum execution time in seconds. If `None`, no timeout is enforced.
     """
     try:
         expression = ast.parse(code)
@@ -1509,6 +1516,8 @@ def evaluate_python_code(
 
     if state is None:
         state = {}
+    state["_start_time"] = time.time()
+    state["_timeout"] = timeout
     static_tools = static_tools.copy() if static_tools is not None else {}
     custom_tools = custom_tools if custom_tools is not None else {}
     result = None
@@ -1573,6 +1582,7 @@ def __init__(
         additional_authorized_imports: list[str],
         max_print_outputs_length: int | None = None,
         additional_functions: dict[str, Callable] | None = None,
+        execution_timeout: int | None = DEFAULT_EXECUTION_TIMEOUT,
     ):
         self.custom_tools = {}
         self.state = {"__name__": "__main__"}
@@ -1584,6 +1594,7 @@ def __init__(
         # TODO: assert self.authorized imports are all installed locally
         self.static_tools = None
         self.additional_functions = additional_functions or {}
+        self.execution_timeout = execution_timeout
 
     def __call__(self, code_action: str) -> tuple[Any, str, bool]:
         output, is_final_answer = evaluate_python_code(
@@ -1593,6 +1604,7 @@ def __call__(self, code_action: str) -> tuple[Any, str, bool]:
             state=self.state,
             authorized_imports=self.authorized_imports,
             max_print_outputs_length=self.max_print_outputs_length,
+            timeout=self.execution_timeout,
         )
         logs = str(self.state["_print_outputs"])
         return output, logs, is_final_answer
---FILE---
@@ -105,6 +105,12 @@ class AgentMaxStepsError(AgentError):
     pass
 
 
+class AgentMaxRuntimeError(AgentError):
+    """Exception raised when the agent reaches its maximum runtime"""
+
+    pass
+
+
 class AgentToolCallError(AgentExecutionError):
     """Exception raised for errors when incorrect arguments are passed to the tool"""
 
---FILE---
@@ -75,6 +75,7 @@
     AgentError,
     AgentExecutionError,
     AgentGenerationError,
+    AgentMaxRuntimeError,
     AgentToolCallError,
     AgentToolExecutionError,
 )
@@ -498,6 +499,17 @@ def test_fails_max_steps(self):
         assert type(agent.memory.steps[-1].error) is AgentMaxStepsError
         assert isinstance(answer, str)
 
+    def test_fails_max_runtime(self):
+        agent = CodeAgent(
+            tools=[PythonInterpreterTool()],
+            model=FakeCodeModelNoReturn(),
+            max_steps=50,
+            max_runtime=1,
+        )
+        answer = agent.run("What is 2 multiplied by 3.6452?", max_runtime=1)
+        assert isinstance(answer, str)
+        assert isinstance(agent.memory.steps[-1].error, AgentMaxRuntimeError)
+
     def test_tool_descriptions_get_baked_in_system_prompt(self):
         tool = PythonInterpreterTool()
         tool.name = "fake_tool_name"

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description is empty, and the title incorrectly states changes are "in tool.py" when the decentralization feature is implemented across multiple files including agents.py, cli.py, README.md, examples, and tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Empty description provides no information, and the title misrepresents the scope by claiming changes are only in tool.py when the feature spans 24 files including core agent logic, CLI, documentation, and examples.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The PR description is completely empty, providing no information about the decentralization feature. Additionally, the title incorrectly states the changes are "in tool.py" when the feature is implemented across 24 files including agents.py (core agent_id and queue_dict logic), cli.py, README.md updates, examples, and tests, making the title misleading about the scope and location of changes.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [x] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty (Placeholder/Incomplete Description), and the title incorrectly claims changes are "in tool.py" when the decentralization feature spans 24 files including agents.py (core implementation with agent_id and queue_dict), cli.py (CLI support for multiple agents), README.md (documentation updates), examples, and tests (Incorrect Claims about file location). The combination of empty description and misleading title location makes this a mixed failure type.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
