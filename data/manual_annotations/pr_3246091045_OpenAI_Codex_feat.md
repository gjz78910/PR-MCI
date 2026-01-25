# PR Annotation: 3246091045

## 📊 PR Metadata

- **PR ID:** 3246091045
- **PR Number:** #440
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/janbjorge/pgqueuer/pull/440

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 2
  - Test files: 1
  - Doc files: 4
  - Config files: 0
- **Lines:** +94 / -7 (total churn: 101)
- **File types:** .rst:2|.md:2|.py:2

---

## 📝 PR Title

```
Add PGQueuer runner image
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docker/runner/Dockerfile|docs/cli.rst|docs/development.md|pgqueuer/cli.py|test/test_cli_run_envvar.py|docs/index.rst|docs/runner.md

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,5 @@
+FROM ghcr.io/astral-sh/uv:python3.12-bookworm
+WORKDIR /app
+COPY . /app
+RUN uv pip install .
+ENTRYPOINT ["pgq", "run"]
---FILE---
@@ -141,6 +141,8 @@ This design minimizes disruptions and ensures job integrity.
     # Using the traditional approach
     python3 -m pgqueuer run <module+factory-function>
 
+You can also set the factory path via the ``PGQUEUER_FACTORY`` environment variable instead of passing it as an argument.
+
 ### Queue Execution Modes
 
 The `run` command supports two execution modes:
---FILE---
@@ -24,4 +24,22 @@ Performs a more thorough cleanup by removing containers, networks, volumes, and
 
 ## Using Docker Compose Directly
 
-All of these Makefile targets delegate work to Docker Compose. If you prefer controlling the process yourself or passing extra flags, you can run commands like `docker compose -f docker-compose.yml build` or `docker compose -f docker-compose.yml up -d db`. Running Docker Compose commands directly can be particularly useful for advanced scenarios that extend beyond the defaults offered by the Makefile.
\ No newline at end of file
+All of these Makefile targets delegate work to Docker Compose. If you prefer controlling the process yourself or passing extra flags, you can run commands like `docker compose -f docker-compose.yml build` or `docker compose -f docker-compose.yml up -d db`. Running Docker Compose commands directly can be particularly useful for advanced scenarios that extend beyond the defaults offered by the Makefile.
+
+## Runner Docker Image
+
+PGQueuer also ships a lightweight Dockerfile for running workers. Build the image and mount your application code when starting a container:
+
+```bash
+# Build the image
+docker build -f docker/runner/Dockerfile -t pgqueuer-runner .
+
+# Run the worker
+docker run --rm -v $(pwd):/app pgqueuer-runner myapp.create_pgqueuer
+```
+
+You can provide the factory path via the `PGQUEUER_FACTORY` environment variable instead of a command-line argument:
+
+```bash
+docker run --rm -v $(pwd):/app -e PGQUEUER_FACTORY='myapp.create_pgqueuer' pgqueuer-runner
+```
\ No newline at end of file
---FILE---
@@ -368,8 +368,7 @@ async def run() -> None:
 @app.command(help="Start a PGQueuer.")
 def run(
     factory_fn: str = typer.Argument(
-        ...,
-        help="Path to a function returning a Queries instance.",
+        ..., envvar="PGQUEUER_FACTORY", help="Path to a function returning a Queries instance."
     ),
     dequeue_timeout: float = typer.Option(
         30.0,
@@ -416,6 +415,7 @@ def run(
     """
     Run the job manager, pulling tasks from the queue and handling them with workers.
     """
+
     logconfig.setup_fancy_logger(log_level)
 
     asyncio_run(
---FILE---
@@ -0,0 +1,34 @@
+from typing import Any, Callable, Coroutine
+
+import pytest
+from typer.testing import CliRunner
+
+import pgqueuer.cli as cli
+from pgqueuer import factories
+from pgqueuer.cli import app
+
+
+def test_run_factory_envvar(monkeypatch: pytest.MonkeyPatch) -> None:
+    called: dict[str, Any] = {}
+
+    def fake_load_factory(ref: str) -> Callable[[], None]:
+        called["ref"] = ref
+        return lambda: None
+
+    async def fake_runit(factory: Callable[[], None], **kwargs: Any) -> None:
+        called["factory"] = factory
+
+    monkeypatch.setattr(factories, "load_factory", fake_load_factory)
+    monkeypatch.setattr(cli.supervisor, "runit", fake_runit)
+
+    def fake_asyncio_run(coro: Coroutine[Any, Any, Any]) -> None:
+        import asyncio
+        asyncio.run(coro)
+
+    monkeypatch.setattr(cli, "asyncio_run", fake_asyncio_run)
+
+    runner = CliRunner()
+    result = runner.invoke(app, ["run"], env={"PGQUEUER_FACTORY": "mod:create"})
+    assert result.exit_code == 0
+    assert called["ref"] == "mod:create"
+
---FILE---
@@ -1,5 +1,11 @@
-FROM ghcr.io/astral-sh/uv:python3.12-bookworm
+# --- Stage 1: build dependencies and the PGQueuer package
+FROM ghcr.io/astral-sh/uv:python3.12-bookworm AS builder
+WORKDIR /src
+COPY . /src
+RUN uv pip install --no-cache-dir .
+
+# --- Stage 2: minimal runtime image
+FROM python:3.12-slim
 WORKDIR /app
-COPY . /app
-RUN uv pip install .
+COPY --from=builder /usr/local /usr/local
 ENTRYPOINT ["pgq", "run"]
---FILE---
@@ -183,3 +183,4 @@ Durability determines the logging behavior of PGQueuer tables, affecting perform
 - **Use Case**: Ideal for production environments where data integrity is critical.
 
 Choosing a durability level involves trade-offs between performance and data safety. The ``volatile`` level maximizes performance but risks data loss during crashes. The ``balanced`` level offers a compromise, with critical data protected while auxiliary data is optimized for speed. The ``durable`` level ensures full data safety at the expense of performance.
+
---FILE---
@@ -42,4 +42,6 @@ You can provide the factory path via the `PGQUEUER_FACTORY` environment variable
 
 ```bash
 docker run --rm -v $(pwd):/app -e PGQUEUER_FACTORY='myapp.create_pgqueuer' pgqueuer-runner
-```
\ No newline at end of file
+```
+
+See [Runner Docker Image](runner.md) for more details.
---FILE---
@@ -68,3 +68,4 @@ Start a short-lived producer that will enqueue 10,000 jobs.
    celery-comparison
    prometheus-metrics-service
    tracing
+   runner
---FILE---
@@ -0,0 +1,17 @@
+# Runner Docker Image
+
+PGQueuer ships a lightweight Dockerfile for running workers. Build the image and mount your application code when starting a container:
+
+```bash
+# Build the image
+docker build -f docker/runner/Dockerfile -t pgqueuer-runner .
+
+# Run the worker
+docker run --rm -v $(pwd):/app pgqueuer-runner myapp.create_pgqueuer
+```
+
+You can provide the factory path via the `PGQUEUER_FACTORY` environment variable instead of a command-line argument:
+
+```bash
+docker run --rm -v $(pwd):/app -e PGQUEUER_FACTORY='myapp.create_pgqueuer' pgqueuer-runner
+```
---FILE---
@@ -31,4 +31,5 @@ def fake_asyncio_run(coro: Coroutine[Any, Any, Any]) -> None:
     result = runner.invoke(app, ["run"], env={"PGQUEUER_FACTORY": "mod:create"})
     assert result.exit_code == 0
     assert called["ref"] == "mod:create"
+    assert callable(called["factory"])
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes adding a runner image, but the empty description omits the additional environment variable support and documentation changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title matches the Dockerfile addition, the description fails to mention the PGQUEUER_FACTORY environment variable feature and extensive documentation updates.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR title correctly describes adding a PGQueuer runner image, which aligns with the Dockerfile creation, but the completely empty description omits significant additional changes including environment variable support for factory paths, multi-stage Docker build optimization, comprehensive documentation updates, and test additions.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [x] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [ ] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty, omitting significant changes beyond the runner image: addition of PGQUEUER_FACTORY environment variable support in the CLI, implementation of a multi-stage Docker build for optimization, creation of comprehensive documentation for the runner image, addition of tests for the environment variable feature, and updates to multiple documentation files, even though the title accurately describes the main feature.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
