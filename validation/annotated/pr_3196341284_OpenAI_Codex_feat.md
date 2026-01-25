# PR Annotation: 3196341284

## 📊 PR Metadata

- **PR ID:** 3196341284
- **PR Number:** #423
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/janbjorge/pgqueuer/pull/423

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 2
  - Test files: 0
  - Doc files: 1
  - Config files: 1
- **Lines:** +202 / -59 (total churn: 261)
- **File types:** .py:2|.md:1|.yml:1

---

## 📝 PR Title

```
Add drain benchmark strategy
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/benchmark.md|tools/benchmark.py|pgqueuer/helpers.py|.github/workflows/ci.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -11,6 +11,18 @@ PGQueuer underwent benchmark testing to evaluate its performance across varying
 
 PGQueuer includes a built-in benchmarking tool to help you assess performance in your environment. You can customize various parameters such as timer duration, number of workers, and batch sizes for enqueueing and dequeueing.
 
+### Drain Strategy
+
+The benchmarking tool also supports a **drain** strategy. This mode enqueues a fixed
+number of jobs and measures how long PGQueuer takes to empty the queue. Specify
+the amount of work with the ``--jobs`` option:
+
+```bash
+python3 tools/benchmark.py --strategy drain --jobs 5000
+```
+
+Use this strategy when you want to evaluate batch processing performance.
+
 ## Running the Benchmark
 
 To run a benchmark, use the following command, ensuring you have set the appropriate environment variables for your PostgreSQL credentials.
---FILE---
@@ -20,7 +20,7 @@
 from tabulate import tabulate
 from tqdm.asyncio import tqdm
 
-from pgqueuer import PgQueuer
+from pgqueuer import PgQueuer, types
 from pgqueuer.db import AsyncpgDriver, AsyncpgPoolDriver, PsycopgDriver, dsn
 from pgqueuer.models import Job
 from pgqueuer.qb import add_prefix
@@ -39,6 +39,7 @@ class StrategyEnum(str, Enum):
     """Available benchmarking strategies."""
 
     throughput = "throughput"
+    drain = "drain"
 
 
 class BenchmarkResult(BaseModel):
@@ -99,6 +100,10 @@ class Settings(BaseModel):
         10,
         help="Batch size for enqueue tasks.",
     )
+    jobs: int = typer.Option(
+        1000,
+        help="Number of jobs to enqueue for the drain strategy.",
+    )
     output_json: Path | None = typer.Option(
         None,
         help="Output JSON file for benchmark metrics.",
@@ -115,6 +120,7 @@ def pretty_print(self) -> None:
                     ["Dequeue Batch Size", self.dequeue_batch_size],
                     ["Enqueue Tasks", self.enqueue],
                     ["Enqueue Batch Size", self.enqueue_batch_size],
+                    ["Jobs", self.jobs],
                     ["Output JSON", self.output_json or "None"],
                 ],
                 headers=["Field", "Value"],
@@ -152,6 +158,7 @@ class Consumer:
     pgq: PgQueuer
     batch_size: int
     bar: tqdm
+    mode: types.QueueExecutionMode = types.QueueExecutionMode.continuous
 
     async def run(self) -> None:
         @self.pgq.entrypoint("asyncfetch")
@@ -162,7 +169,7 @@ async def asyncfetch(job: Job) -> None:
         def syncfetch(job: Job) -> None:
             self.bar.update()
 
-        await self.pgq.run(batch_size=self.batch_size)
+        await self.pgq.run(batch_size=self.batch_size, mode=self.mode)
 
 
 @dataclass
@@ -282,6 +289,77 @@ async def teardown(self) -> None:  # pragma: no cover - nothing to clean up
         pass
 
 
+@dataclass
+class DrainStrategy:
+    """Benchmark strategy that drains a pre-populated queue."""
+
+    settings: Settings
+    pgqs: list[PgQueuer] = dataclass_field(default_factory=list, init=False)
+    tqdm_format_dict: dict[str, str] = dataclass_field(default_factory=dict, init=False)
+
+    async def setup(self) -> None:
+        loop = asyncio.get_event_loop()
+        for sig in (signal.SIGINT, signal.SIGTERM):
+            loop.add_signal_handler(sig, self.graceful_shutdown)
+
+        self.settings.pretty_print()
+        queries = await make_queries(self.settings.driver, dsn())
+        await queries.clear_statistics_log()
+        await queries.clear_queue()
+
+        entrypoints = ["syncfetch", "asyncfetch"] * self.settings.jobs
+        await queries.enqueue(
+            random.sample(entrypoints, k=self.settings.jobs),
+            [b"" for _ in range(self.settings.jobs)],
+            [0] * self.settings.jobs,
+        )
+
+    def graceful_shutdown(self) -> None:
+        for qm in self.pgqs:
+            qm.shutdown.set()
+
+    async def run(self) -> BenchmarkResult:
+        queries = [
+            await make_queries(self.settings.driver, dsn()) for _ in range(self.settings.dequeue)
+        ]
+        for q in queries:
+            self.pgqs.append(PgQueuer(q.driver))
+
+        start = datetime.now(timezone.utc)
+        with tqdm(
+            total=self.settings.jobs,
+            ascii=True,
+            unit=" job",
+            unit_scale=True,
+            file=sys.stdout,
+        ) as bar:
+            tasks = [
+                Consumer(
+                    pgq,
+                    self.settings.dequeue_batch_size,
+                    bar,
+                    types.QueueExecutionMode.drain,
+                ).run()
+                for pgq in self.pgqs
+            ]
+            await asyncio.gather(*tasks)
+            self.tqdm_format_dict.update(bar.format_dict)
+        elapsed = datetime.now(timezone.utc) - start
+        return BenchmarkResult(
+            created_at=datetime.now(timezone.utc),
+            driver=self.settings.driver,
+            strategy=StrategyEnum.drain,
+            elapsed=elapsed,
+            github_ref_name=os.environ.get("REF_NAME", ""),
+            queued=0,
+            rate=self.settings.jobs / elapsed.total_seconds(),
+            steps=self.settings.jobs,
+        )
+
+    async def teardown(self) -> None:  # pragma: no cover - nothing to clean up
+        pass
+
+
 @dataclass
 class BenchmarkRunner:
     """Execute benchmarks using a chosen strategy."""
@@ -307,6 +385,7 @@ def main(
     dequeue_batch_size: int = typer.Option(10),
     enqueue: int = typer.Option(1),
     enqueue_batch_size: int = typer.Option(10),
+    jobs: int = typer.Option(1000, help="Number of jobs for the drain strategy"),
     output_json: Path | None = typer.Option(None),
     strategy: StrategyEnum = typer.Option(StrategyEnum.throughput, "-s", "--strategy"),
 ) -> None:
@@ -318,9 +397,13 @@ def main(
         dequeue_batch_size=dequeue_batch_size,
         enqueue=enqueue,
         enqueue_batch_size=enqueue_batch_size,
+        jobs=jobs,
         output_json=output_json,
     )
-    strategy_impl: BenchmarkStrategy = ThroughputStrategy(settings)
+    if strategy is StrategyEnum.drain:
+        strategy_impl: BenchmarkStrategy = DrainStrategy(settings)
+    else:
+        strategy_impl = ThroughputStrategy(settings)
     runner = BenchmarkRunner(settings=settings, strategy=strategy_impl)
     uvloop.run(runner.execute())
 
---FILE---
@@ -12,12 +12,14 @@
 import asyncio
 import contextlib
 import random
+import sys
 from dataclasses import dataclass, field
 from datetime import datetime, timedelta, timezone
 from typing import Callable, Generator
 from urllib.parse import parse_qs, urlencode, urlparse, urlunparse
 
 from croniter import croniter
+from tqdm.asyncio import tqdm
 
 from . import listeners, models
 
@@ -204,3 +206,8 @@ def add_schema_to_dsn(dsn: str, schema: str) -> str:
     query["options"] = options
 
     return urlunparse(parts._replace(query=urlencode(query, doseq=True)))
+
+
+def job_progress_bar(total: int | None = None) -> tqdm:
+    """Return a progress bar configured for job throughput measurements."""
+    return tqdm(total=total, ascii=True, unit=" job", unit_scale=True, file=sys.stdout)
---FILE---
@@ -5,7 +5,6 @@
 import os
 import random
 import signal
-import sys
 from contextlib import suppress
 from dataclasses import dataclass, field as dataclass_field
 from datetime import datetime, timedelta, timezone
@@ -22,6 +21,7 @@
 
 from pgqueuer import PgQueuer, types
 from pgqueuer.db import AsyncpgDriver, AsyncpgPoolDriver, PsycopgDriver, dsn
+from pgqueuer.helpers import job_progress_bar
 from pgqueuer.models import Job
 from pgqueuer.qb import add_prefix
 from pgqueuer.queries import Queries
@@ -235,7 +235,7 @@ async def run_dequeuers(self) -> None:
         ]
         for q in queries:
             self.pgqs.append(PgQueuer(q.driver))
-        with tqdm(ascii=True, unit=" job", unit_scale=True, file=sys.stdout) as bar:
+        with job_progress_bar() as bar:
             tasks = [
                 Consumer(pgq, self.settings.dequeue_batch_size, bar).run() for pgq in self.pgqs
             ]
@@ -326,13 +326,7 @@ async def run(self) -> BenchmarkResult:
             self.pgqs.append(PgQueuer(q.driver))
 
         start = datetime.now(timezone.utc)
-        with tqdm(
-            total=self.settings.jobs,
-            ascii=True,
-            unit=" job",
-            unit_scale=True,
-            file=sys.stdout,
-        ) as bar:
+        with job_progress_bar(total=self.settings.jobs) as bar:
             tasks = [
                 Consumer(
                     pgq,
@@ -400,10 +394,11 @@ def main(
         jobs=jobs,
         output_json=output_json,
     )
-    if strategy is StrategyEnum.drain:
-        strategy_impl: BenchmarkStrategy = DrainStrategy(settings)
-    else:
-        strategy_impl = ThroughputStrategy(settings)
+    match strategy:
+        case StrategyEnum.drain:
+            strategy_impl: BenchmarkStrategy = DrainStrategy(settings)
+        case _:
+            strategy_impl = ThroughputStrategy(settings)
     runner = BenchmarkRunner(settings=settings, strategy=strategy_impl)
     uvloop.run(runner.execute())
 
---FILE---
@@ -71,7 +71,7 @@ def pretty_print(self) -> None:
         )
 
 
-class Settings(BaseModel):
+class ThroughputSettings(BaseModel):
     driver: DriverEnum = typer.Option(
         DriverEnum.apg,
         help="Postgres driver to use.",
@@ -100,10 +100,6 @@ class Settings(BaseModel):
         10,
         help="Batch size for enqueue tasks.",
     )
-    jobs: int = typer.Option(
-        1000,
-        help="Number of jobs to enqueue for the drain strategy.",
-    )
     output_json: Path | None = typer.Option(
         None,
         help="Output JSON file for benchmark metrics.",
@@ -120,7 +116,50 @@ def pretty_print(self) -> None:
                     ["Dequeue Batch Size", self.dequeue_batch_size],
                     ["Enqueue Tasks", self.enqueue],
                     ["Enqueue Batch Size", self.enqueue_batch_size],
+                    ["Output JSON", self.output_json or "None"],
+                ],
+                headers=["Field", "Value"],
+                tablefmt=os.environ.get(add_prefix("TABLEFMT"), "pretty"),
+                colalign=("left", "left"),
+            )
+        )
+
+
+class DrainSettings(BaseModel):
+    driver: DriverEnum = typer.Option(
+        DriverEnum.apg,
+        help="Postgres driver to use.",
+    )
+    strategy: StrategyEnum = typer.Option(
+        StrategyEnum.drain,
+        help="Benchmarking strategy to execute.",
+    )
+    jobs: int = typer.Option(
+        1000,
+        help="Number of jobs to enqueue for the drain strategy.",
+    )
+    dequeue: int = typer.Option(
+        5,
+        help="Number of concurrent dequeue tasks.",
+    )
+    dequeue_batch_size: int = typer.Option(
+        10,
+        help="Batch size for dequeue tasks.",
+    )
+    output_json: Path | None = typer.Option(
+        None,
+        help="Output JSON file for benchmark metrics.",
+    )
+
+    def pretty_print(self) -> None:
+        print(
+            tabulate(
+                [
+                    ["Driver", self.driver],
+                    ["Strategy", self.strategy],
                     ["Jobs", self.jobs],
+                    ["Dequeue Tasks", self.dequeue],
+                    ["Dequeue Batch Size", self.dequeue_batch_size],
                     ["Output JSON", self.output_json or "None"],
                 ],
                 headers=["Field", "Value"],
@@ -206,7 +245,7 @@ async def teardown(self) -> None:
 class ThroughputStrategy:
     """Replicate the original benchmark measuring throughput."""
 
-    settings: Settings
+    settings: ThroughputSettings
     shutdown: asyncio.Event = dataclass_field(
         default_factory=asyncio.Event,
         init=False,
@@ -293,7 +332,7 @@ async def teardown(self) -> None:  # pragma: no cover - nothing to clean up
 class DrainStrategy:
     """Benchmark strategy that drains a pre-populated queue."""
 
-    settings: Settings
+    settings: DrainSettings
     pgqs: list[PgQueuer] = dataclass_field(default_factory=list, init=False)
     tqdm_format_dict: dict[str, str] = dataclass_field(default_factory=dict, init=False)
 
@@ -358,7 +397,7 @@ async def teardown(self) -> None:  # pragma: no cover - nothing to clean up
 class BenchmarkRunner:
     """Execute benchmarks using a chosen strategy."""
 
-    settings: Settings
+    settings: ThroughputSettings | DrainSettings
     strategy: BenchmarkStrategy
 
     async def execute(self) -> None:
@@ -383,22 +422,31 @@ def main(
     output_json: Path | None = typer.Option(None),
     strategy: StrategyEnum = typer.Option(StrategyEnum.throughput, "-s", "--strategy"),
 ) -> None:
-    settings = Settings(
-        driver=driver,
-        strategy=strategy,
-        timer=timer,
-        dequeue=dequeue,
-        dequeue_batch_size=dequeue_batch_size,
-        enqueue=enqueue,
-        enqueue_batch_size=enqueue_batch_size,
-        jobs=jobs,
-        output_json=output_json,
-    )
-    match strategy:
-        case StrategyEnum.drain:
-            strategy_impl: BenchmarkStrategy = DrainStrategy(settings)
-        case _:
-            strategy_impl = ThroughputStrategy(settings)
+    settings: ThroughputSettings | DrainSettings
+    if strategy is StrategyEnum.drain:
+        drain_settings = DrainSettings(
+            driver=driver,
+            strategy=strategy,
+            jobs=jobs,
+            dequeue=dequeue,
+            dequeue_batch_size=dequeue_batch_size,
+            output_json=output_json,
+        )
+        strategy_impl: BenchmarkStrategy = DrainStrategy(drain_settings)
+        settings = drain_settings
+    else:
+        tp_settings = ThroughputSettings(
+            driver=driver,
+            strategy=strategy,
+            timer=timer,
+            dequeue=dequeue,
+            dequeue_batch_size=dequeue_batch_size,
+            enqueue=enqueue,
+            enqueue_batch_size=enqueue_batch_size,
+            output_json=output_json,
+        )
+        strategy_impl = ThroughputStrategy(tp_settings)
+        settings = tp_settings
     runner = BenchmarkRunner(settings=settings, strategy=strategy_impl)
     uvloop.run(runner.execute())
 
---FILE---
@@ -18,7 +18,7 @@ number of jobs and measures how long PGQueuer takes to empty the queue. Specify
 the amount of work with the ``--jobs`` option:
 
 ```bash
-python3 tools/benchmark.py --strategy drain --jobs 5000
+python3 tools/benchmark.py --strategy drain --jobs 50000
 ```
 
 Use this strategy when you want to evaluate batch processing performance.
---FILE---
@@ -12,14 +12,12 @@
 import asyncio
 import contextlib
 import random
-import sys
 from dataclasses import dataclass, field
 from datetime import datetime, timedelta, timezone
 from typing import Callable, Generator
 from urllib.parse import parse_qs, urlencode, urlparse, urlunparse
 
 from croniter import croniter
-from tqdm.asyncio import tqdm
 
 from . import listeners, models
 
@@ -207,7 +205,3 @@ def add_schema_to_dsn(dsn: str, schema: str) -> str:
 
     return urlunparse(parts._replace(query=urlencode(query, doseq=True)))
 
-
-def job_progress_bar(total: int | None = None) -> tqdm:
-    """Return a progress bar configured for job throughput measurements."""
-    return tqdm(total=total, ascii=True, unit=" job", unit_scale=True, file=sys.stdout)
---FILE---
@@ -5,6 +5,7 @@
 import os
 import random
 import signal
+import sys
 from contextlib import suppress
 from dataclasses import dataclass, field as dataclass_field
 from datetime import datetime, timedelta, timezone
@@ -21,11 +22,15 @@
 
 from pgqueuer import PgQueuer, types
 from pgqueuer.db import AsyncpgDriver, AsyncpgPoolDriver, PsycopgDriver, dsn
-from pgqueuer.helpers import job_progress_bar
 from pgqueuer.models import Job
 from pgqueuer.qb import add_prefix
 from pgqueuer.queries import Queries
 
+
+def job_progress_bar(total: int | None = None) -> tqdm:
+    """Return a progress bar configured for job throughput measurements."""
+    return tqdm(total=total, ascii=True, unit=" job", unit_scale=True, file=sys.stdout)
+
 app = typer.Typer(add_completion=False)
 
 
@@ -135,7 +140,7 @@ class DrainSettings(BaseModel):
         help="Benchmarking strategy to execute.",
     )
     jobs: int = typer.Option(
-        1000,
+        50_000,
         help="Number of jobs to enqueue for the drain strategy.",
     )
     dequeue: int = typer.Option(
@@ -397,15 +402,15 @@ async def teardown(self) -> None:  # pragma: no cover - nothing to clean up
 class BenchmarkRunner:
     """Execute benchmarks using a chosen strategy."""
 
-    settings: ThroughputSettings | DrainSettings
     strategy: BenchmarkStrategy
+    output_json: Path | None
 
     async def execute(self) -> None:
         await self.strategy.setup()
         result = await self.strategy.run()
         await self.strategy.teardown()
-        if self.settings.output_json:
-            with open(self.settings.output_json, "w") as f:
+        if self.output_json:
+            with open(self.output_json, "w") as f:
                 json.dump(result.model_dump(mode="json"), f)
         result.pretty_print()
 
@@ -418,11 +423,10 @@ def main(
     dequeue_batch_size: int = typer.Option(10),
     enqueue: int = typer.Option(1),
     enqueue_batch_size: int = typer.Option(10),
-    jobs: int = typer.Option(1000, help="Number of jobs for the drain strategy"),
+    jobs: int = typer.Option(50_000, help="Number of jobs for the drain strategy"),
     output_json: Path | None = typer.Option(None),
     strategy: StrategyEnum = typer.Option(StrategyEnum.throughput, "-s", "--strategy"),
 ) -> None:
-    settings: ThroughputSettings | DrainSettings
     if strategy is StrategyEnum.drain:
         drain_settings = DrainSettings(
             driver=driver,
@@ -433,7 +437,6 @@ def main(
             output_json=output_json,
         )
         strategy_impl: BenchmarkStrategy = DrainStrategy(drain_settings)
-        settings = drain_settings
     else:
         tp_settings = ThroughputSettings(
             driver=driver,
@@ -446,8 +449,7 @@ def main(
             output_json=output_json,
         )
         strategy_impl = ThroughputStrategy(tp_settings)
-        settings = tp_settings
-    runner = BenchmarkRunner(settings=settings, strategy=strategy_impl)
+    runner = BenchmarkRunner(strategy=strategy_impl, output_json=output_json)
     uvloop.run(runner.execute())
 
 
---FILE---
@@ -77,6 +77,7 @@ jobs:
         os: [ubuntu-24.04]
         pgdriver: ["apg", "apgpool", "psy"]
         postgres-version: ["16"]
+        strategy: ["throughput", "drain"]
 
     env:
       PGUSER: pgquser
@@ -151,6 +152,7 @@ jobs:
         run: |
           PYTHONUNBUFFERED=1 uv run python3 tools/benchmark.py \
             --driver ${{ matrix.pgdriver }} \
+            --strategy ${{ matrix.strategy }} \
             --output-json benchmark.json
 
       - name: Commit and Push Benchmark to Artifact Repository
@@ -165,7 +167,7 @@ jobs:
           git config user.name "github-actions[bot]"
           git config user.email "github-actions[bot]@users.noreply.github.com"
           git add .
-          git commit -m "Add benchmark-${{ matrix.pgdriver }}-${{ env.TIMESTAMP }}.json"
+          git commit -m "Add benchmark-${{ matrix.strategy }}-${{ matrix.pgdriver }}-${{ env.TIMESTAMP }}.json"
           push_with_retry() {
             local retries=5
             local count=0
---FILE---
@@ -204,4 +204,3 @@ def add_schema_to_dsn(dsn: str, schema: str) -> str:
     query["options"] = options
 
     return urlunparse(parts._replace(query=urlencode(query, doseq=True)))
-
---FILE---
@@ -31,6 +31,7 @@ def job_progress_bar(total: int | None = None) -> tqdm:
     """Return a progress bar configured for job throughput measurements."""
     return tqdm(total=total, ascii=True, unit=" job", unit_scale=True, file=sys.stdout)
 
+
 app = typer.Typer(add_completion=False)
 
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is empty while code implements a complete drain benchmark strategy with new classes, settings, documentation, and CI integration.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Blank description fails to document the drain strategy feature addition, including DrainStrategy class, DrainSettings, helper functions, and workflow updates.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Empty description provides no context for the substantial feature implementation, making code review difficult without examining diffs.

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

PR description is completely empty (blank), while code changes implement a comprehensive drain benchmark strategy including new DrainStrategy class, DrainSettings configuration, helper functions, documentation updates, and CI workflow modifications across 4 files with 202 additions and 59 deletions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
