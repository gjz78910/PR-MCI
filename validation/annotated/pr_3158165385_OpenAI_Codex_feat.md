# PR Annotation: 3158165385

## 📊 PR Metadata

- **PR ID:** 3158165385
- **PR Number:** #415
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/janbjorge/pgqueuer/pull/415

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 3
  - Test files: 1
  - Doc files: 2
  - Config files: 2
- **Lines:** +207 / -18 (total churn: 225)
- **File types:** .py:4|.yml:2|.rst:1|.md:1

---

## 📝 PR Title

```
Add autovacuum optimization CLI
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/cli.rst|pgqueuer/cli.py|pgqueuer/qb.py|pgqueuer/queries.py|test/test_cli_autovac.py|docs/database_initialization.md|.github/workflows/ci.yml|docker-compose.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -53,6 +53,22 @@ Change the durability level of existing PGQueuer tables without data loss.
 
     pgq alter-durability durable
 
+``autovac``
+~~~~~~~~~~~
+Apply recommended autovacuum settings for PGQueuer tables or roll back to defaults.
+
+- **Options**:
+  - ``--dry-run``: Print SQL commands without executing them.
+  - ``--rollback``: Reset the settings to system defaults.
+
+**Example**::
+
+    pgq autovac
+
+**Rollback Example**::
+
+    pgq autovac --rollback
+
 ``queue``
 ~~~~~~~~~
 Manually enqueue a job into the PGQueuer system.
---FILE---
@@ -517,5 +517,27 @@ async def run() -> None:
         asyncio_run(run())
 
 
+@app.command(name="autovac", help="Optimize autovacuum settings for PGQueuer tables.")
+def optimize_autovacuum(
+    ctx: Context,
+    dry_run: bool = typer.Option(False, help="Print SQL commands only."),
+    rollback: bool = typer.Option(False, help="Reset to defaults instead."),
+) -> None:
+    qbe = qb.QueryBuilderEnvironment()
+    if rollback:
+        query = qbe.build_optimize_autovacuum_rollback_query()
+    else:
+        query = qbe.build_optimize_autovacuum_query()
+
+    print(query)
+
+    async def run() -> None:
+        async with yield_queries(ctx, qb.DBSettings()) as q:
+            await q.optimize_autovacuum(rollback=rollback)
+
+    if not dry_run:
+        asyncio_run(run())
+
+
 if __name__ == "__main__":
     app(prog_name="pgqueuer")
---FILE---
@@ -521,6 +521,54 @@ def build_alter_durability_query(self) -> Generator[str, None, None]:
         yield f"""ALTER TABLE {self.settings.statistics_table} SET {"LOGGED" if durability.statistics_table == "" else "UNLOGGED"};"""  # noqa
         yield f"""ALTER TABLE {self.settings.schedules_table} SET {"LOGGED" if durability.schedules_table == "" else "UNLOGGED"};"""  # noqa
 
+    def build_optimize_autovacuum_query(self) -> str:
+        """SQL for recommended autovacuum settings."""
+
+        return f"""ALTER TABLE {self.settings.queue_table} SET (
+    /* vacuum very early: after ~1 %% or 1 000 dead rows       */
+    autovacuum_vacuum_scale_factor   = 0.01,
+    autovacuum_vacuum_threshold      = 1000,
+
+    /* analyse even earlier so the planner keeps up-to-date   */
+    autovacuum_analyze_scale_factor  = 0.02,
+    autovacuum_analyze_threshold     = 500,
+
+    /* work fast: spend ≈10× the default IO budget            */
+    autovacuum_vacuum_cost_limit     = 10000,
+    autovacuum_vacuum_cost_delay     = 0,      -- no 20 ms naps
+
+    /* leave headroom for HOT updates so fewer dead tuples    */
+    fillfactor                       = 70
+);
+ALTER TABLE {self.settings.queue_table_log} SET (
+    /* essentially disable vacuum (but keep freeze safety)    */
+    autovacuum_vacuum_scale_factor   = 0.95,
+    autovacuum_vacuum_threshold      = 1000000,
+
+    /* still analyse at ~5 %% growth so estimates stay OK      */
+    autovacuum_analyze_scale_factor  = 0.05,
+    autovacuum_analyze_threshold     = 10000
+);"""
+
+    def build_optimize_autovacuum_rollback_query(self) -> str:
+        """SQL to reset autovacuum settings."""
+
+        return f"""ALTER TABLE {self.settings.queue_table} RESET (
+    autovacuum_vacuum_scale_factor,
+    autovacuum_vacuum_threshold,
+    autovacuum_analyze_scale_factor,
+    autovacuum_analyze_threshold,
+    autovacuum_vacuum_cost_limit,
+    autovacuum_vacuum_cost_delay,
+    fillfactor
+);
+ALTER TABLE {self.settings.queue_table_log} RESET (
+    autovacuum_vacuum_scale_factor,
+    autovacuum_vacuum_threshold,
+    autovacuum_analyze_scale_factor,
+    autovacuum_analyze_threshold
+);"""
+
 
 @dataclasses.dataclass
 class QueryQueueBuilder:
---FILE---
@@ -148,6 +148,15 @@ async def alter_durability(self) -> None:
         """
         await self.driver.execute("\n\n".join(self.qbe.build_alter_durability_query()))
 
+    async def optimize_autovacuum(self, rollback: bool = False) -> None:
+        """Apply or revert autovacuum settings."""
+        if rollback:
+            query = self.qbe.build_optimize_autovacuum_rollback_query()
+        else:
+            query = self.qbe.build_optimize_autovacuum_query()
+
+        await self.driver.execute(query)
+
     async def table_has_column(self, table: str, column: str) -> bool:
         """
         Check if the column exists in table.
---FILE---
@@ -0,0 +1,15 @@
+from typer.testing import CliRunner
+
+from pgqueuer.cli import app
+
+
+def test_autovac_command() -> None:
+    runner = CliRunner()
+    result = runner.invoke(app, ["autovac", "--dry-run"])
+    assert result.exit_code == 0
+
+
+def test_autovac_rollback_command() -> None:
+    runner = CliRunner()
+    result = runner.invoke(app, ["autovac", "--dry-run", "--rollback"])
+    assert result.exit_code == 0
---FILE---
@@ -29,3 +29,21 @@ You can find the commands needed for setting up your database for you version of
 ```bash
 pgq install --dry-run
 ```
+
+## Adjusting Durability
+
+PGQueuer tables are installed with **durable** settings by default. You can
+select a different durability level during installation or upgrade using the
+``--durability`` flag. The ``pgq alter-durability`` command also allows
+changing the durability of existing tables without data loss. Durability levels
+range from ``volatile`` (unlogged tables for maximum speed) to ``durable``
+(fully logged tables). Refer to :doc:`cli` for a full explanation of each
+option.
+
+## Autovacuum Optimization
+
+After installation you can tune PostgreSQL's autovacuum settings for the queue
+tables with ``pgq autovac``. This command applies recommended values aimed at
+reducing bloat on the queue while keeping the log table mostly append-only. Use
+``pgq autovac --rollback`` to reset these parameters back to their system
+defaults. See :doc:`cli` for detailed command options.
---FILE---
@@ -523,6 +523,8 @@ def optimize_autovacuum(
     dry_run: bool = typer.Option(False, help="Print SQL commands only."),
     rollback: bool = typer.Option(False, help="Reset to defaults instead."),
 ) -> None:
+    """Apply or revert recommended autovacuum settings."""
+
     qbe = qb.QueryBuilderEnvironment()
     if rollback:
         query = qbe.build_optimize_autovacuum_rollback_query()
---FILE---
@@ -41,8 +41,8 @@ Apply database schema upgrades to PGQueuer.
 
     pgq upgrade --durability durable
 
-``alter-durability``
-~~~~~~~~~~~~~~~~~~~~~
+``durability``
+~~~~~~~~~~~~~~
 Change the durability level of existing PGQueuer tables without data loss.
 
 - **Arguments**:
@@ -51,7 +51,7 @@ Change the durability level of existing PGQueuer tables without data loss.
 
 **Example**::
 
-    pgq alter-durability durable
+    pgq durability durable
 
 ``autovac``
 ~~~~~~~~~~~
---FILE---
@@ -34,7 +34,7 @@ pgq install --dry-run
 
 PGQueuer tables are installed with **durable** settings by default. You can
 select a different durability level during installation or upgrade using the
-``--durability`` flag. The ``pgq alter-durability`` command also allows
+``--durability`` flag. The ``pgq durability`` command also allows
 changing the durability of existing tables without data loss. Durability levels
 range from ``volatile`` (unlogged tables for maximum speed) to ``durable``
 (fully logged tables). Refer to :doc:`cli` for a full explanation of each
---FILE---
@@ -526,10 +526,11 @@ def optimize_autovacuum(
     """Apply or revert recommended autovacuum settings."""
 
     qbe = qb.QueryBuilderEnvironment()
-    if rollback:
-        query = qbe.build_optimize_autovacuum_rollback_query()
-    else:
-        query = qbe.build_optimize_autovacuum_query()
+    query = (
+        qbe.build_optimize_autovacuum_rollback_query()
+        if rollback
+        else qbe.build_optimize_autovacuum_query()
+    )
 
     print(query)
 
---FILE---
@@ -133,6 +133,7 @@ jobs:
 
       - name: Benchmark
         run: |
+          uv run pgq autovac
           PYTHONUNBUFFERED=1 uv run python3 tools/benchmark.py \
             --driver ${{ matrix.pgdriver }} \
             --output-json benchmark.json
@@ -375,7 +376,15 @@ jobs:
 
   complete-pipeline:
     if: github.event_name != 'schedule'
-    needs: [validate-benchmark, run-tests, run-windows-tests, run-ruff, run-mypy, run-example]
+    needs:
+      [
+        validate-benchmark,
+        run-tests,
+        run-windows-tests,
+        run-ruff,
+        run-mypy,
+        run-example,
+      ]
     runs-on: ubuntu-24.04
     steps:
       - name: Confirm All Tests Completed
---FILE---
@@ -540,11 +540,39 @@ def build_optimize_autovacuum_query(self) -> str:
     /* leave headroom for HOT updates so fewer dead tuples    */
     fillfactor                       = 70
 );
+
+ALTER TABLE {self.settings.schedules_table} SET (
+/* vacuum very early: after ~1 %% or 1 000 dead rows       */
+autovacuum_vacuum_scale_factor   = 0.01,
+autovacuum_vacuum_threshold      = 1000,
+
+/* analyse even earlier so the planner keeps up-to-date   */
+autovacuum_analyze_scale_factor  = 0.02,
+autovacuum_analyze_threshold     = 500,
+
+/* work fast: spend ≈10× the default IO budget            */
+autovacuum_vacuum_cost_limit     = 10000,
+autovacuum_vacuum_cost_delay     = 0,      -- no 20 ms naps
+
+/* leave headroom for HOT updates so fewer dead tuples    */
+fillfactor                       = 70
+);
+
 ALTER TABLE {self.settings.queue_table_log} SET (
     /* essentially disable vacuum (but keep freeze safety)    */
     autovacuum_vacuum_scale_factor   = 0.95,
     autovacuum_vacuum_threshold      = 1000000,
 
+    /* still analyse at ~5 %% growth so estimates stay OK      */
+    autovacuum_analyze_scale_factor  = 0.05,
+    autovacuum_analyze_threshold     = 10000
+);
+
+ALTER TABLE {self.settings.statistics_table} SET (
+    /* essentially disable vacuum (but keep freeze safety)    */
+    autovacuum_vacuum_scale_factor   = 0.95,
+    autovacuum_vacuum_threshold      = 1000000,
+
     /* still analyse at ~5 %% growth so estimates stay OK      */
     autovacuum_analyze_scale_factor  = 0.05,
     autovacuum_analyze_threshold     = 10000
@@ -562,11 +590,29 @@ def build_optimize_autovacuum_rollback_query(self) -> str:
     autovacuum_vacuum_cost_delay,
     fillfactor
 );
+
+ALTER TABLE {self.settings.schedules_table} RESET (
+autovacuum_vacuum_scale_factor,
+autovacuum_vacuum_threshold,
+autovacuum_analyze_scale_factor,
+autovacuum_analyze_threshold,
+autovacuum_vacuum_cost_limit,
+autovacuum_vacuum_cost_delay,
+fillfactor
+);
+
 ALTER TABLE {self.settings.queue_table_log} RESET (
     autovacuum_vacuum_scale_factor,
     autovacuum_vacuum_threshold,
     autovacuum_analyze_scale_factor,
     autovacuum_analyze_threshold
+);
+
+ALTER TABLE {self.settings.statistics_table} RESET (
+    autovacuum_vacuum_scale_factor,
+    autovacuum_vacuum_threshold,
+    autovacuum_analyze_scale_factor,
+    autovacuum_analyze_threshold
 );"""
 
 
---FILE---
@@ -117,6 +117,7 @@ jobs:
         run: |
           uv sync --all-extras --frozen
           uv run --frozen pgq install
+          uv run --frozen pgq autovac
 
       - name: Set ISO Timestamp
         id: timestamp
@@ -133,7 +134,6 @@ jobs:
 
       - name: Benchmark
         run: |
-          uv run pgq autovac
           PYTHONUNBUFFERED=1 uv run python3 tools/benchmark.py \
             --driver ${{ matrix.pgdriver }} \
             --output-json benchmark.json
---FILE---
@@ -27,7 +27,9 @@ services:
         condition: service_healthy
     build: .
     working_dir: /app
-    command: /bin/sh -c "uv run --frozen pgq install || exit 0"
+    command: >
+      uv run --frozen pgq install || true;
+      uv run --frozen pgq autovac || true;
     restart: "no"
 
   test:
---FILE---
@@ -536,7 +536,7 @@ def optimize_autovacuum(
 
     async def run() -> None:
         async with yield_queries(ctx, qb.DBSettings()) as q:
-            await q.optimize_autovacuum(rollback=rollback)
+            await (q.optimize_autovacuum_rollback() if rollback else q.optimize_autovacuum())
 
     if not dry_run:
         asyncio_run(run())
---FILE---
@@ -148,13 +148,14 @@ async def alter_durability(self) -> None:
         """
         await self.driver.execute("\n\n".join(self.qbe.build_alter_durability_query()))
 
-    async def optimize_autovacuum(self, rollback: bool = False) -> None:
-        """Apply or revert autovacuum settings."""
-        if rollback:
-            query = self.qbe.build_optimize_autovacuum_rollback_query()
-        else:
-            query = self.qbe.build_optimize_autovacuum_query()
+    async def optimize_autovacuum(self) -> None:
+        """Apply autovacuum settings."""
+        query = self.qbe.build_optimize_autovacuum_query()
+        await self.driver.execute(query)
 
+    async def optimize_autovacuum_rollback(self) -> None:
+        """Revert autovacuum settings."""
+        query = self.qbe.build_optimize_autovacuum_rollback_query()
         await self.driver.execute(query)
 
     async def table_has_column(self, table: str, column: str) -> bool:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes the autovacuum CLI feature, but the description body is completely empty, missing details about implementation and usage.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the title's claim of adding autovacuum optimization CLI, but the PR description is blank, providing no context or explanation for the substantial changes.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** PR title correctly describes adding an autovacuum optimization CLI command, and code changes implement this feature across 8 files including CLI, queries, tests, and documentation. However, the PR description body is completely empty, missing important context about the feature's purpose, usage, and implementation details.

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

PR description body is completely empty (blank), while the PR contains substantial code changes implementing an autovacuum optimization CLI feature across 8 files with 207 lines added. The title accurately describes the feature, but the missing description fails to provide any context, usage examples, or implementation details.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
