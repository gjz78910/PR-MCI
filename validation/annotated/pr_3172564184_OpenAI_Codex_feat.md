# PR Annotation: 3172564184

## 📊 PR Metadata

- **PR ID:** 3172564184
- **PR Number:** #2560
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2560

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +26 / -4 (total churn: 30)
- **File types:** .py:2

---

## 📝 PR Title

```
[alpha_factory] auto-start inproc bus
```

## 📄 PR Description (Body)

```
## Summary
- auto-start in-process EventBus consumer when Kafka is missing
- guard AgentManager to avoid starting the consumer twice
- document fallback behaviour in module docs

## Testing
- `python scripts/check_python_deps.py`
- `python check_env.py --auto-install`
- `pytest -q` *(fails: ModuleNotFoundError: No module named 'alpha_factory_v1.demos.alpha_agi_insight_v1.src.agents.base_agent')*
- `pre-commit run --files alpha_factory_v1/backend/agent_runner.py alpha_factory_v1/backend/agent_manager.py` *(fails: proto-verify, verify-requirements-lock)*

------
https://chatgpt.com/codex/tasks/task_e_685aca5337c48333bbe9e8db8a841302
```

---

## 📁 Files Changed

alpha_factory_v1/backend/agent_manager.py|alpha_factory_v1/backend/agent_runner.py

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,10 @@
 # SPDX-License-Identifier: Apache-2.0
-"""Agent scheduling and heartbeat management."""
+"""Agent scheduling and heartbeat management.
+
+The manager relies on :class:`EventBus` which now auto-starts the drain loop
+whenever Kafka is missing. ``start()`` therefore no longer needs to start the
+consumer explicitly.
+"""
 
 from __future__ import annotations
 
@@ -52,7 +57,11 @@ async def start(self) -> None:
             if init_async:
                 await init_async()
 
-        await self.bus.start_consumer()
+        # The EventBus schedules its consumer automatically when Kafka is
+        # unavailable. Calling ``start_consumer`` here would race with the
+        # scheduled task, so we only invoke it if nothing started yet.
+        if getattr(self.bus, "_consumer_task", None) is None:
+            await self.bus.start_consumer()
         self._hb_task = asyncio.create_task(hb_watch(self.runners))
         self._reg_task = asyncio.create_task(regression_guard(self.runners))
 
---FILE---
@@ -1,6 +1,11 @@
 # SPDX-License-Identifier: Apache-2.0
 # This code is a conceptual research prototype.
-"""Agent scheduling and health monitoring utilities."""
+"""Agent scheduling and health monitoring utilities.
+
+The :class:`EventBus` falls back to an in-memory queue when Kafka is
+unavailable. In that mode the consumer drain loop is automatically scheduled
+on creation so queued events do not accumulate when running in development.
+"""
 
 from __future__ import annotations
 
@@ -40,7 +45,11 @@ def _env_float(name: str, default: float) -> float:
 
 
 class EventBus:
-    """Simple Kafka/in-memory event bus."""
+    """Simple Kafka/in-memory event bus.
+
+    When Kafka is missing, messages are stored in local queues and a drain
+    consumer is started automatically to prevent unbounded growth.
+    """
 
     def __init__(self, broker: str | None, dev_mode: bool, *, max_queue_size: int = 1024) -> None:
         self._queues: Dict[str, asyncio.Queue[Dict[str, Any]]] | None = None
@@ -58,6 +67,10 @@ def __init__(self, broker: str | None, dev_mode: bool, *, max_queue_size: int =
             if broker and not dev_mode:
                 log.warning("Kafka unavailable → falling back to in-proc bus")
             self._queues = {}
+            try:
+                asyncio.get_running_loop().create_task(self.start_consumer())
+            except RuntimeError:
+                pass
 
     def publish(self, topic: str, msg: Dict[str, Any]) -> None:
         if self._producer:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately captures all three changes: auto-start consumer in EventBus when Kafka is missing, guard in AgentManager to prevent double-start, and documentation updates in both files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the summary: EventBus auto-starts consumer in __init__ when queues are created, AgentManager checks for existing consumer task before starting, and both files have updated docstrings explaining the fallback behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** All three claimed changes are present in code: EventBus.__init__ auto-starts consumer via create_task when Kafka is unavailable, AgentManager.start() guards against double-start by checking _consumer_task attribute, and both files include updated docstrings documenting the fallback behavior.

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
