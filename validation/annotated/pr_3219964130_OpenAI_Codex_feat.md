# PR Annotation: 3219964130

## 📊 PR Metadata

- **PR ID:** 3219964130
- **PR Number:** #433
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/janbjorge/pgqueuer/pull/433

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 6
  - Test files: 1
  - Doc files: 3
  - Config files: 2
- **Lines:** +986 / -671 (total churn: 1657)
- **File types:** .py:7|.md:2|.rst:1|.toml:1|.lock:1

---

## 📝 PR Title

```
Add optional Sentry telemetry
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

README.md|docs/index.rst|docs/sentry.md|pgqueuer/__init__.py|pgqueuer/qm.py|pgqueuer/sm.py|pgqueuer/telemetry.py|pyproject.toml|test/test_telemetry.py|uv.lock|pgqueuer/executors.py|pgqueuer/queries.py

---

## 🔧 Code Patches (Full Diffs)

@@ -18,6 +18,7 @@ PGQueuer is a minimalist, high-performance job queue library for Python, leverag
 - **⚛️ Efficient Concurrency Handling**: Supports `FOR UPDATE SKIP LOCKED` to ensure reliable concurrency control and smooth job processing without contention.
 - **🚧 Real-time Notifications**: Uses PostgreSQL's `LISTEN` and `NOTIFY` commands for real-time job status updates.
 - **👨‍🎓 Batch Processing**: Supports large job batches, optimizing enqueueing and dequeuing with minimal overhead.
+- **📈 Optional Sentry Telemetry**: Install with `pgqueuer[sentry]` to trace job and schedule execution.
 - **⏳ Graceful Shutdowns**: Built-in signal handling ensures safe job processing shutdown without data loss.
 - **⌛ Recurring Job Scheduling**: Register and manage recurring tasks using cron-like expressions for periodic execution.
 
---FILE---
@@ -67,3 +67,4 @@ Start a short-lived producer that will enqueue 10,000 jobs.
    benchmark
    celery-comparison
    prometheus-metrics-service
+   sentry
---FILE---
@@ -0,0 +1,10 @@
+# Sentry Telemetry
+
+PGQueuer supports optional integration with Sentry's queues instrumentation. Install the extra dependencies with:
+
+```bash
+pip install "pgqueuer[sentry]"
+```
+
+Once installed, job and schedule execution will automatically create spans when using `QueueManager` and `SchedulerManager`. These spans are grouped under the operations `pgqueuer.job` and `pgqueuer.schedule`.
+
---FILE---
@@ -4,6 +4,7 @@
 from .qm import QueueManager
 from .queries import Queries
 from .sm import SchedulerManager
+from .telemetry import Telemetry
 
 try:
     from ._version import version as __version__
@@ -20,4 +21,5 @@
     "Queries",
     "QueueManager",
     "SchedulerManager",
+    "Telemetry",
 ]
---FILE---
@@ -34,6 +34,7 @@
     models,
     qb,
     queries,
+    telemetry,
     tm,
     types,
 )
@@ -73,6 +74,10 @@ class QueueManager:
         default_factory=asyncio.Event,
     )
     queries: queries.Queries = dataclasses.field(init=False)
+    telemetry: telemetry.Telemetry = dataclasses.field(
+        default_factory=telemetry.Telemetry,
+        repr=False,
+    )
 
     # Per entrypoint
     entrypoint_registry: dict[str, executors.AbstractEntrypointExecutor] = dataclasses.field(
@@ -592,7 +597,8 @@ async def _dispatch(
                 # concurrency limit semaphore.
                 ctx = self.get_context(job.id)
                 if not ctx.cancellation.cancel_called:
-                    await executor.execute(job, ctx)
+                    with self.telemetry.job_span(job):
+                        await executor.execute(job, ctx)
             except Exception as e:
                 logconfig.logger.exception(
                     "Exception while processing entrypoint/job-id: %s/%s",
---FILE---
@@ -9,7 +9,7 @@
 
 import croniter
 
-from . import db, executors, helpers, logconfig, models, queries, tm
+from . import db, executors, helpers, logconfig, models, queries, telemetry, tm
 
 warnings.simplefilter("default", DeprecationWarning)
 
@@ -39,6 +39,10 @@ class SchedulerManager:
     queries: queries.Queries = dataclasses.field(
         init=False,
     )
+    telemetry: telemetry.Telemetry = dataclasses.field(
+        default_factory=telemetry.Telemetry,
+        repr=False,
+    )
     registry: dict[models.CronExpressionEntrypoint, executors.AbstractScheduleExecutor] = (
         dataclasses.field(
             init=False,
@@ -211,7 +215,8 @@ async def heartbeat() -> None:
         task_manager.add(asyncio.create_task(heartbeat()))
 
         try:
-            await executor.execute(schedule)
+            with self.telemetry.schedule_span(schedule):
+                await executor.execute(schedule)
         except Exception:
             logconfig.logger.exception(
                 "Exception while processing entrypoint/expression: %s/%s",
---FILE---
@@ -0,0 +1,55 @@
+from __future__ import annotations
+
+import contextlib
+from dataclasses import dataclass, field
+from typing import Any, Iterator
+
+from . import models
+
+
+@dataclass
+class Telemetry:
+    """Lazy Sentry instrumentation for queue and schedule execution."""
+
+    _sdk: Any | None = field(default=None, init=False, repr=False)
+
+    def _load_sdk(self) -> bool:
+        if self._sdk is not None:
+            return self._sdk is not False
+        try:
+            import sentry_sdk
+        except ModuleNotFoundError:
+            self._sdk = False
+            return False
+        else:
+            self._sdk = sentry_sdk
+            return True
+
+    @contextlib.contextmanager
+    def job_span(self, job: models.Job) -> Iterator[None]:
+        """Context manager tracing the execution of ``job``."""
+        if not self._load_sdk():
+            yield
+        else:
+            assert self._sdk
+            with self._sdk.start_span(
+                op="pgqueuer.job",
+                description=job.entrypoint,
+                data={"job_id": int(job.id)},
+            ):
+                yield
+
+    @contextlib.contextmanager
+    def schedule_span(self, schedule: models.Schedule) -> Iterator[None]:
+        """Context manager tracing the execution of ``schedule``."""
+        if not self._load_sdk():
+            yield
+        else:
+            assert self._sdk
+            with self._sdk.start_span(
+                op="pgqueuer.schedule",
+                description=schedule.entrypoint,
+                data={"schedule_id": int(schedule.id)},
+            ):
+                yield
+
---FILE---
@@ -62,6 +62,7 @@ pgq = "pgqueuer.__main__:main"
 [project.optional-dependencies]
 asyncpg = ["asyncpg>=0.30.0"]
 psycopg = ["psycopg>=3.2.0"]
+sentry = ["sentry-sdk>=2.2.0"]
 dev = [
     "async-timeout>=4.0.3",
     "asyncpg",
@@ -82,6 +83,7 @@ dev = [
     "types-croniter",
     "types-tabulate",
     "uvicorn",
+    "sentry-sdk>=2.2.0",
     "time-machine>=2.16.0",
 ]
 docs = [
---FILE---
@@ -0,0 +1,67 @@
+from types import SimpleNamespace
+import types
+
+import pytest
+
+from pgqueuer import models, telemetry, helpers
+
+
+def test_job_span_without_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
+    tel = telemetry.Telemetry()
+    # ensure sentry_sdk import fails
+    monkeypatch.setitem(__import__('sys').modules, 'sentry_sdk', None)
+    job = models.Job(
+        id=models.JobId(1),
+        priority=1,
+        created=helpers.utc_now(),
+        updated=helpers.utc_now(),
+        heartbeat=helpers.utc_now(),
+        execute_after=helpers.utc_now(),
+        status="queued",
+        entrypoint="ep",
+        payload=None,
+        queue_manager_id=None,
+        headers=None,
+    )
+    with tel.job_span(job):
+        pass
+
+
+def test_job_span_with_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
+    captured: dict[str, bool] = {}
+
+    class DummySpan:
+        def __enter__(self) -> None:
+            captured['entered'] = True
+
+        def __exit__(
+            self,
+            exc_type: type[BaseException] | None,
+            exc: BaseException | None,
+            tb: types.TracebackType | None,
+        ) -> None:
+            captured['exited'] = True
+
+    dummy_sdk = SimpleNamespace(start_span=lambda **_: DummySpan())
+    monkeypatch.setitem(__import__('sys').modules, 'sentry_sdk', dummy_sdk)
+    tel = telemetry.Telemetry()
+    job = models.Job(
+        id=models.JobId(1),
+        priority=1,
+        created=helpers.utc_now(),
+        updated=helpers.utc_now(),
+        heartbeat=helpers.utc_now(),
+        execute_after=helpers.utc_now(),
+        status="queued",
+        entrypoint="ep",
+        payload=None,
+        queue_manager_id=None,
+        headers=None,
+    )
+    with tel.job_span(job):
+        assert captured.get('entered')
+    assert captured.get('exited')
+
+
+
+
---FILE---
@@ -18,7 +18,7 @@ PGQueuer is a minimalist, high-performance job queue library for Python, leverag
 - **⚛️ Efficient Concurrency Handling**: Supports `FOR UPDATE SKIP LOCKED` to ensure reliable concurrency control and smooth job processing without contention.
 - **🚧 Real-time Notifications**: Uses PostgreSQL's `LISTEN` and `NOTIFY` commands for real-time job status updates.
 - **👨‍🎓 Batch Processing**: Supports large job batches, optimizing enqueueing and dequeuing with minimal overhead.
-- **📈 Optional Sentry Telemetry**: Install with `pgqueuer[sentry]` to trace job and schedule execution.
+- **📈 Optional Sentry Telemetry**: Install with `pgqueuer[sentry]` and use `TracedEntrypointExecutor` to trace work.
 - **⏳ Graceful Shutdowns**: Built-in signal handling ensures safe job processing shutdown without data loss.
 - **⌛ Recurring Job Scheduling**: Register and manage recurring tasks using cron-like expressions for periodic execution.
 
---FILE---
@@ -6,5 +6,5 @@ PGQueuer supports optional integration with Sentry's queues instrumentation. Ins
 pip install "pgqueuer[sentry]"
 ```
 
-Once installed, job and schedule execution will automatically create spans when using `QueueManager` and `SchedulerManager`. These spans are grouped under the operations `pgqueuer.job` and `pgqueuer.schedule`.
+Use :class:`pgqueuer.executors.TracedEntrypointExecutor` to instrument job execution and pass a :class:`pgqueuer.telemetry.Telemetry` instance to :meth:`pgqueuer.queries.Queries.enqueue` to record producer spans.
 
---FILE---
@@ -23,7 +23,7 @@
 import async_timeout
 from croniter import croniter
 
-from . import db, errors, helpers, models, queries
+from . import db, errors, helpers, models, queries, telemetry
 
 AsyncEntrypoint: TypeAlias = Callable[[models.Job], Awaitable[None]]
 SyncEntrypoint: TypeAlias = Callable[[models.Job], None]
@@ -195,6 +195,20 @@ async def execute(self, job: models.Job, context: models.Context) -> None:
             raise errors.MaxTimeExceeded(self.max_time) from e
 
 
+@dataclasses.dataclass
+class TracedEntrypointExecutor(EntrypointExecutor):
+    """Entrypoint executor that instruments job execution."""
+
+    telemetry: telemetry.Telemetry = dataclasses.field(
+        default_factory=telemetry.Telemetry,
+        repr=False,
+    )
+
+    async def execute(self, job: models.Job, context: models.Context) -> None:
+        with self.telemetry.job_span(job):
+            await super().execute(job, context)
+
+
 ######## Schedulers ########
 
 
@@ -267,3 +281,17 @@ async def execute(self, schedule: models.Schedule) -> None:
         This method calls the provided asynchronous function when the job is triggered.
         """
         await self.parameters.func(schedule)
+
+
+@dataclasses.dataclass
+class TracedScheduleExecutor(ScheduleExecutor):
+    """Schedule executor that instruments schedule runs."""
+
+    telemetry: telemetry.Telemetry = dataclasses.field(
+        default_factory=telemetry.Telemetry,
+        repr=False,
+    )
+
+    async def execute(self, schedule: models.Schedule) -> None:
+        with self.telemetry.schedule_span(schedule):
+            await super().execute(schedule)
---FILE---
@@ -34,7 +34,6 @@
     models,
     qb,
     queries,
-    telemetry,
     tm,
     types,
 )
@@ -74,10 +73,6 @@ class QueueManager:
         default_factory=asyncio.Event,
     )
     queries: queries.Queries = dataclasses.field(init=False)
-    telemetry: telemetry.Telemetry = dataclasses.field(
-        default_factory=telemetry.Telemetry,
-        repr=False,
-    )
 
     # Per entrypoint
     entrypoint_registry: dict[str, executors.AbstractEntrypointExecutor] = dataclasses.field(
@@ -597,8 +592,7 @@ async def _dispatch(
                 # concurrency limit semaphore.
                 ctx = self.get_context(job.id)
                 if not ctx.cancellation.cancel_called:
-                    with self.telemetry.job_span(job):
-                        await executor.execute(job, ctx)
+                    await executor.execute(job, ctx)
             except Exception as e:
                 logconfig.logger.exception(
                     "Exception while processing entrypoint/job-id: %s/%s",
---FILE---
@@ -21,7 +21,7 @@
 
 from pgqueuer.types import CronEntrypoint
 
-from . import db, errors, helpers, models, qb, query_helpers
+from . import db, errors, helpers, models, qb, query_helpers, telemetry
 
 
 def is_unique_violation(exc: Exception) -> bool:
@@ -279,6 +279,7 @@ async def enqueue(
         execute_after: timedelta | None | list[timedelta | None] = None,
         dedupe_key: str | list[str | None] | None = None,
         headers: dict[str, str] | list[dict[str, str] | None] | None = None,
+        telemetry: telemetry.Telemetry | None = None,
     ) -> list[models.JobId]:
         """
         Insert new jobs into the queue.
@@ -302,19 +303,32 @@ async def enqueue(
             entrypoint, payload, priority, execute_after, dedupe_key, headers
         )
 
+        if telemetry:
+            trace_headers = telemetry.trace_headers()
+            for i, hdr in enumerate(normed_params.headers):
+                normed_params.headers[i] = {**(hdr or {}), **trace_headers}
+
         try:
-            return [
-                models.JobId(row["id"])
-                for row in await self.driver.fetch(
-                    self.qbq.build_enqueue_query(),
-                    normed_params.priority,
+            rows = await self.driver.fetch(
+                self.qbq.build_enqueue_query(),
+                normed_params.priority,
+                normed_params.entrypoint,
+                normed_params.payload,
+                normed_params.execute_after,
+                normed_params.dedupe_key,
+                [to_json(x).decode() for x in normed_params.headers],
+            )
+            job_ids = [models.JobId(row["id"]) for row in rows]
+            if telemetry:
+                for ep, payload_bytes, jid in zip(
                     normed_params.entrypoint,
                     normed_params.payload,
-                    normed_params.execute_after,
-                    normed_params.dedupe_key,
-                    [to_json(x).decode() for x in normed_params.headers],
-                )
-            ]
+                    job_ids,
+                ):
+                    size = len(payload_bytes or b"")
+                    with telemetry.publish_span(ep, str(jid), size):
+                        pass
+            return job_ids
         except Exception as e:
             if is_unique_violation(e):
                 raise errors.DuplicateJobError(normed_params.dedupe_key) from e
---FILE---
@@ -9,7 +9,7 @@
 
 import croniter
 
-from . import db, executors, helpers, logconfig, models, queries, telemetry, tm
+from . import db, executors, helpers, logconfig, models, queries, tm
 
 warnings.simplefilter("default", DeprecationWarning)
 
@@ -39,10 +39,6 @@ class SchedulerManager:
     queries: queries.Queries = dataclasses.field(
         init=False,
     )
-    telemetry: telemetry.Telemetry = dataclasses.field(
-        default_factory=telemetry.Telemetry,
-        repr=False,
-    )
     registry: dict[models.CronExpressionEntrypoint, executors.AbstractScheduleExecutor] = (
         dataclasses.field(
             init=False,
@@ -215,8 +211,7 @@ async def heartbeat() -> None:
         task_manager.add(asyncio.create_task(heartbeat()))
 
         try:
-            with self.telemetry.schedule_span(schedule):
-                await executor.execute(schedule)
+            await executor.execute(schedule)
         except Exception:
             logconfig.logger.exception(
                 "Exception while processing entrypoint/expression: %s/%s",
---FILE---
@@ -9,7 +9,7 @@
 
 @dataclass
 class Telemetry:
-    """Lazy Sentry instrumentation for queue and schedule execution."""
+    """Lazy Sentry instrumentation for queue operations."""
 
     _sdk: Any | None = field(default=None, init=False, repr=False)
 
@@ -25,18 +25,50 @@ def _load_sdk(self) -> bool:
             self._sdk = sentry_sdk
             return True
 
+    def trace_headers(self) -> dict[str, str]:
+        """Return trace headers for propagation."""
+        if not self._load_sdk():
+            return {}
+        assert self._sdk
+        return {
+            "sentry-trace": self._sdk.get_traceparent(),
+            "baggage": self._sdk.get_baggage(),
+        }
+
     @contextlib.contextmanager
-    def job_span(self, job: models.Job) -> Iterator[None]:
+    def publish_span(self, queue: str, message_id: str, size: int) -> Iterator[None]:
+        """Trace queue publish events."""
+        if not self._load_sdk():
+            yield
+        else:
+            assert self._sdk
+            with self._sdk.start_span(
+                op="queue.publish",
+                description=queue,
+            ) as span:
+                span.set_data("messaging.message.id", message_id)
+                span.set_data("messaging.destination.name", queue)
+                span.set_data("messaging.message.body.size", size)
+                yield
+
+    @contextlib.contextmanager
+    def job_span(self, job: models.Job, retry_count: int = 0) -> Iterator[None]:
         """Context manager tracing the execution of ``job``."""
         if not self._load_sdk():
             yield
         else:
             assert self._sdk
             with self._sdk.start_span(
-                op="pgqueuer.job",
+                op="queue.process",
                 description=job.entrypoint,
-                data={"job_id": int(job.id)},
-            ):
+            ) as span:
+                span.set_data("messaging.message.id", int(job.id))
+                span.set_data("messaging.destination.name", job.entrypoint)
+                span.set_data(
+                    "messaging.message.body.size",
+                    len(job.payload or b""),
+                )
+                span.set_data("messaging.message.retry.count", retry_count)
                 yield
 
     @contextlib.contextmanager
---FILE---
@@ -1,15 +1,14 @@
-from types import SimpleNamespace
 import types
+from types import SimpleNamespace
 
 import pytest
 
-from pgqueuer import models, telemetry, helpers
+from pgqueuer import helpers, models, telemetry
 
 
 def test_job_span_without_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
     tel = telemetry.Telemetry()
-    # ensure sentry_sdk import fails
-    monkeypatch.setitem(__import__('sys').modules, 'sentry_sdk', None)
+    monkeypatch.setitem(__import__("sys").modules, "sentry_sdk", None)
     job = models.Job(
         id=models.JobId(1),
         priority=1,
@@ -32,18 +31,25 @@ def test_job_span_with_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
 
     class DummySpan:
         def __enter__(self) -> None:
-            captured['entered'] = True
+            captured["entered"] = True
+
+        def set_data(self, *_: object, **__: object) -> None:
+            pass
 
         def __exit__(
             self,
             exc_type: type[BaseException] | None,
             exc: BaseException | None,
             tb: types.TracebackType | None,
         ) -> None:
-            captured['exited'] = True
+            captured["exited"] = True
 
-    dummy_sdk = SimpleNamespace(start_span=lambda **_: DummySpan())
-    monkeypatch.setitem(__import__('sys').modules, 'sentry_sdk', dummy_sdk)
+    dummy_sdk = SimpleNamespace(
+        start_span=lambda **_: DummySpan(),
+        get_traceparent=lambda: "tp",
+        get_baggage=lambda: "bg",
+    )
+    monkeypatch.setitem(__import__("sys").modules, "sentry_sdk", dummy_sdk)
     tel = telemetry.Telemetry()
     job = models.Job(
         id=models.JobId(1),
@@ -59,8 +65,15 @@ def __exit__(
         headers=None,
     )
     with tel.job_span(job):
-        assert captured.get('entered')
-    assert captured.get('exited')
+        assert captured.get("entered")
+    assert captured.get("exited")
+
+
+def test_trace_headers(monkeypatch: pytest.MonkeyPatch) -> None:
+    dummy_sdk = SimpleNamespace(get_traceparent=lambda: "tp", get_baggage=lambda: "bg")
+    monkeypatch.setitem(__import__("sys").modules, "sentry_sdk", dummy_sdk)
+    tel = telemetry.Telemetry()
+    assert tel.trace_headers() == {"sentry-trace": "tp", "baggage": "bg"}
 
 
 
---FILE---
@@ -8,3 +8,11 @@ pip install "pgqueuer[sentry]"
 
 Use :class:`pgqueuer.executors.TracedEntrypointExecutor` to instrument job execution and pass a :class:`pgqueuer.telemetry.Telemetry` instance to :meth:`pgqueuer.queries.Queries.enqueue` to record producer spans.
 
+Configure Sentry by providing a DSN when initializing ``sentry_sdk``:
+
+```python
+import sentry_sdk
+
+sentry_sdk.init(dsn="https://examplePublicKey@o0.ingest.sentry.io/0")
+```
+
---FILE---
@@ -92,12 +92,8 @@ async def execute(self, job: models.Job, context: models.Context) -> None:
 
 
 @dataclasses.dataclass
-class EntrypointExecutor(AbstractEntrypointExecutor):
-    """
-    Job executor that wraps an entrypoint function.
-
-    Executes the provided function when processing a job.
-    """
+class _BasicEntrypointExecutor(AbstractEntrypointExecutor):
+    """Uninstrumented executor that wraps an entrypoint function."""
 
     is_async: bool = dataclasses.field(init=False)
 
@@ -118,6 +114,25 @@ async def execute(self, job: models.Job, context: models.Context) -> None:
             await anyio.to_thread.run_sync(cast(SyncEntrypoint, self.parameters.func), job)
 
 
+@dataclasses.dataclass
+class TracedEntrypointExecutor(_BasicEntrypointExecutor):
+    """Entrypoint executor that instruments job execution."""
+
+    telemetry: telemetry.Telemetry = dataclasses.field(
+        default_factory=telemetry.Telemetry,
+        repr=False,
+    )
+
+    async def execute(self, job: models.Job, context: models.Context) -> None:
+        with self.telemetry.job_span(job):
+            await super().execute(job, context)
+
+
+@dataclasses.dataclass
+class EntrypointExecutor(TracedEntrypointExecutor):
+    """Default executor with tracing enabled."""
+
+
 @dataclasses.dataclass
 class RetryWithBackoffEntrypointExecutor(EntrypointExecutor):
     # maximum retry attempts
@@ -195,20 +210,6 @@ async def execute(self, job: models.Job, context: models.Context) -> None:
             raise errors.MaxTimeExceeded(self.max_time) from e
 
 
-@dataclasses.dataclass
-class TracedEntrypointExecutor(EntrypointExecutor):
-    """Entrypoint executor that instruments job execution."""
-
-    telemetry: telemetry.Telemetry = dataclasses.field(
-        default_factory=telemetry.Telemetry,
-        repr=False,
-    )
-
-    async def execute(self, job: models.Job, context: models.Context) -> None:
-        with self.telemetry.job_span(job):
-            await super().execute(job, context)
-
-
 ######## Schedulers ########
 
 
@@ -266,13 +267,8 @@ def next_in(self) -> timedelta:
 
 
 @dataclasses.dataclass
-class ScheduleExecutor(AbstractScheduleExecutor):
-    """
-    Job executor that wraps an entrypoint function.
-
-    This executor runs the provided function according to the defined schedule.
-    It is a concrete implementation of AbstractScheduleExecutor.
-    """
+class _BasicScheduleExecutor(AbstractScheduleExecutor):
+    """Uninstrumented schedule executor that wraps an entrypoint function."""
 
     async def execute(self, schedule: models.Schedule) -> None:
         """
@@ -284,7 +280,7 @@ async def execute(self, schedule: models.Schedule) -> None:
 
 
 @dataclasses.dataclass
-class TracedScheduleExecutor(ScheduleExecutor):
+class TracedScheduleExecutor(_BasicScheduleExecutor):
     """Schedule executor that instruments schedule runs."""
 
     telemetry: telemetry.Telemetry = dataclasses.field(
@@ -295,3 +291,8 @@ class TracedScheduleExecutor(ScheduleExecutor):
     async def execute(self, schedule: models.Schedule) -> None:
         with self.telemetry.schedule_span(schedule):
             await super().execute(schedule)
+
+
+@dataclasses.dataclass
+class ScheduleExecutor(TracedScheduleExecutor):
+    """Default schedule executor with tracing enabled."""
---FILE---
@@ -299,39 +299,43 @@ async def enqueue(
         Raises:
             ValueError: If the lengths of the lists provided do not match when using multiple jobs.
         """
-        normed_params = query_helpers.normalize_enqueue_params(
+        normed = query_helpers.normalize_enqueue_params(
             entrypoint, payload, priority, execute_after, dedupe_key, headers
         )
 
         if telemetry:
             trace_headers = telemetry.trace_headers()
-            for i, hdr in enumerate(normed_params.headers):
-                normed_params.headers[i] = {**(hdr or {}), **trace_headers}
+            normed.headers = [
+                {**(hdr or {}), **trace_headers} for hdr in normed.headers
+            ]
 
         try:
             rows = await self.driver.fetch(
                 self.qbq.build_enqueue_query(),
-                normed_params.priority,
-                normed_params.entrypoint,
-                normed_params.payload,
-                normed_params.execute_after,
-                normed_params.dedupe_key,
-                [to_json(x).decode() for x in normed_params.headers],
+                normed.priority,
+                normed.entrypoint,
+                normed.payload,
+                normed.execute_after,
+                normed.dedupe_key,
+                [to_json(x).decode() for x in normed.headers],
             )
             job_ids = [models.JobId(row["id"]) for row in rows]
             if telemetry:
                 for ep, payload_bytes, jid in zip(
-                    normed_params.entrypoint,
-                    normed_params.payload,
+                    normed.entrypoint,
+                    normed.payload,
                     job_ids,
                 ):
-                    size = len(payload_bytes or b"")
-                    with telemetry.publish_span(ep, str(jid), size):
+                    with telemetry.publish_span(
+                        ep,
+                        str(jid),
+                        len(payload_bytes or b""),
+                    ):
                         pass
             return job_ids
         except Exception as e:
             if is_unique_violation(e):
-                raise errors.DuplicateJobError(normed_params.dedupe_key) from e
+                raise errors.DuplicateJobError(normed.dedupe_key) from e
             raise
 
     async def queued_work(self, entrypoints: list[str]) -> int:
---FILE---
@@ -44,7 +44,7 @@ def publish_span(self, queue: str, message_id: str, size: int) -> Iterator[None]
             assert self._sdk
             with self._sdk.start_span(
                 op="queue.publish",
-                description=queue,
+                name=queue,
             ) as span:
                 span.set_data("messaging.message.id", message_id)
                 span.set_data("messaging.destination.name", queue)
@@ -60,7 +60,7 @@ def job_span(self, job: models.Job, retry_count: int = 0) -> Iterator[None]:
             assert self._sdk
             with self._sdk.start_span(
                 op="queue.process",
-                description=job.entrypoint,
+                name=job.entrypoint,
             ) as span:
                 span.set_data("messaging.message.id", int(job.id))
                 span.set_data("messaging.destination.name", job.entrypoint)
@@ -80,8 +80,8 @@ def schedule_span(self, schedule: models.Schedule) -> Iterator[None]:
             assert self._sdk
             with self._sdk.start_span(
                 op="pgqueuer.schedule",
-                description=schedule.entrypoint,
-                data={"schedule_id": int(schedule.id)},
-            ):
+                name=schedule.entrypoint,
+            ) as span:
+                span.set_data("schedule_id", int(schedule.id))
                 yield
 
---FILE---
@@ -30,8 +30,9 @@ def test_job_span_with_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
     captured: dict[str, bool] = {}
 
     class DummySpan:
-        def __enter__(self) -> None:
+        def __enter__(self) -> "DummySpan":
             captured["entered"] = True
+            return self
 
         def set_data(self, *_: object, **__: object) -> None:
             pass
---FILE---
@@ -258,6 +258,7 @@ async def enqueue(
         execute_after: timedelta | None = None,
         dedupe_key: str | None = None,
         headers: dict[str, str] | None = None,
+        telemetry: telemetry.Telemetry | None = None,
     ) -> list[models.JobId]: ...
 
     @overload
@@ -269,6 +270,7 @@ async def enqueue(
         execute_after: list[timedelta | None] | None = None,
         dedupe_key: list[str | None] | None = None,
         headers: list[dict[str, str] | None] | None = None,
+        telemetry: telemetry.Telemetry | None = None,
     ) -> list[models.JobId]: ...
 
     async def enqueue(
@@ -300,11 +302,16 @@ async def enqueue(
             ValueError: If the lengths of the lists provided do not match when using multiple jobs.
         """
         normed = query_helpers.normalize_enqueue_params(
-            entrypoint, payload, priority, execute_after, dedupe_key, headers
+            entrypoint,
+            payload,
+            priority,
+            execute_after,
+            dedupe_key,
+            headers,
         )
 
-        if telemetry:
-            trace_headers = telemetry.trace_headers()
+        trace_headers = telemetry.trace_headers() if telemetry else None
+        if trace_headers:
             normed.headers = [
                 {**(hdr or {}), **trace_headers} for hdr in normed.headers
             ]
@@ -319,25 +326,24 @@ async def enqueue(
                 normed.dedupe_key,
                 [to_json(x).decode() for x in normed.headers],
             )
-            job_ids = [models.JobId(row["id"]) for row in rows]
-            if telemetry:
-                for ep, payload_bytes, jid in zip(
-                    normed.entrypoint,
-                    normed.payload,
-                    job_ids,
-                ):
-                    with telemetry.publish_span(
-                        ep,
-                        str(jid),
-                        len(payload_bytes or b""),
-                    ):
-                        pass
-            return job_ids
         except Exception as e:
             if is_unique_violation(e):
                 raise errors.DuplicateJobError(normed.dedupe_key) from e
             raise
 
+        job_ids: list[models.JobId] = []
+        for row, ep, payload_bytes in zip(
+            rows,
+            normed.entrypoint,
+            normed.payload,
+        ):
+            jid = models.JobId(row["id"])
+            job_ids.append(jid)
+            if telemetry:
+                with telemetry.publish_span(ep, str(jid), len(payload_bytes or b"")):
+                    pass
+        return job_ids
+
     async def queued_work(self, entrypoints: list[str]) -> int:
         rows = await self.driver.fetch(self.qbq.build_has_queued_work(), entrypoints)
         return rows[0]["queued_work"] if rows else 0
---FILE---
@@ -3,7 +3,7 @@
 
 import pytest
 
-from pgqueuer import helpers, models, telemetry
+from pgqueuer import db, helpers, models, queries, telemetry
 
 
 def test_job_span_without_sdk(monkeypatch: pytest.MonkeyPatch) -> None:
@@ -77,5 +77,56 @@ def test_trace_headers(monkeypatch: pytest.MonkeyPatch) -> None:
     assert tel.trace_headers() == {"sentry-trace": "tp", "baggage": "bg"}
 
 
+@pytest.mark.asyncio()
+async def test_enqueue_tracing(
+    apgdriver: db.Driver,
+    monkeypatch: pytest.MonkeyPatch,
+) -> None:
+    captured: list[dict] = []
+
+    def start_span(**kwargs: object) -> object:
+        class DummySpan:
+            def __enter__(self) -> "DummySpan":
+                captured.append(kwargs)
+                return self
+
+            def set_data(self, *_: object, **__: object) -> None:
+                pass
+
+            def __exit__(
+                self,
+                exc_type: type[BaseException] | None,
+                exc: BaseException | None,
+                tb: types.TracebackType | None,
+            ) -> None:
+                pass
+
+        return DummySpan()
+
+    dummy_sdk = SimpleNamespace(
+        start_span=start_span,
+        get_traceparent=lambda: "tp",
+        get_baggage=lambda: "bg",
+    )
+
+    monkeypatch.setitem(__import__("sys").modules, "sentry_sdk", dummy_sdk)
+    tel = telemetry.Telemetry()
+    q = queries.Queries(apgdriver)
+
+    jids = await q.enqueue("ep", b"a", priority=0, telemetry=tel)
+
+    assert captured and captured[0]["op"] == "queue.publish"
+    row = await apgdriver.fetch(
+        f"SELECT headers FROM {q.qbe.settings.queue_table} WHERE id=$1",
+        int(jids[0]),
+    )
+    headers = row[0]["headers"]
+    if isinstance(headers, str):
+        import json
+
+        headers = json.loads(headers)
+    assert headers["sentry-trace"] == "tp"
+
+
 
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is completely empty, providing no information about the Sentry telemetry implementation, integration points, or usage instructions that are present in the code.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description contains only blank lines, failing to document the new telemetry module, integration with QueueManager and SchedulerManager, documentation updates, and test implementation.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The description is completely empty, providing no information about the Sentry telemetry feature implementation, integration details, or usage that are present in the code changes.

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

The description is completely empty (contains only blank lines), while the code implements a complete Sentry telemetry integration including a new telemetry.py module, integration with QueueManager and SchedulerManager, documentation updates, test file, and configuration changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
