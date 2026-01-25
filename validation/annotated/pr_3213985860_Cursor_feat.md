# PR Annotation: 3213985860

## 📊 PR Metadata

- **PR ID:** 3213985860
- **PR Number:** #2541
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/514-labs/moose/pull/2541

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 9
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +261 / -40 (total churn: 301)
- **File types:** .rs:8|.hbs:1

---

## 📝 PR Title

```
Add optional dependency management to prod command
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

apps/framework-cli/src/cli.rs|apps/framework-cli/src/cli/commands.rs|apps/framework-cli/src/utilities/docker.rs|apps/framework-cli/src/utilities/prod-docker-compose.yml.hbs|apps/framework-cli/src/cli/local_webserver.rs|apps/framework-cli/src/cli/watcher.rs|apps/framework-cli/src/framework/data_model/parser.rs|apps/framework-cli/src/framework/typescript/export_collectors.rs|apps/framework-cli/src/framework/typescript/parser.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -396,7 +396,7 @@ pub async fn top_command_handler(
                 details: "Please provide a subcommand".to_string(),
             })),
         },
-        Commands::Prod {} => {
+        Commands::Prod { start_include_dependencies } => {
             info!("Running prod command");
             info!("Moose Version: {}", CLI_VERSION);
 
@@ -407,6 +407,12 @@ pub async fn top_command_handler(
 
             check_project_name(&project_arc.name())?;
 
+            // If start_include_dependencies is true, manage Docker containers like dev mode
+            if *start_include_dependencies {
+                let docker_client = DockerClient::new(&settings);
+                run_local_infrastructure(&project_arc, &settings, &docker_client)?.show();
+            }
+
             let redis_client = setup_redis_client(project_arc.clone()).await.map_err(|e| {
                 RoutineFailure::error(Message {
                     action: "Prod".to_string(),
---FILE---
@@ -93,7 +93,11 @@ pub enum Commands {
     /// Starts a local development environment to build your data-intensive app or service
     Dev {},
     /// Start a remote environment for use in cloud deployments
-    Prod {},
+    Prod {
+        /// Include and manage dependencies (ClickHouse, Redpanda, etc.) using Docker containers
+        #[arg(long)]
+        start_include_dependencies: bool,
+    },
     /// Generates helpers for your data models (i.e. sdk, api tokens)
     Generate(GenerateArgs),
     /// Clears all temporary data and stops development infrastructure
---FILE---
@@ -14,6 +14,7 @@ use crate::project::Project;
 use crate::utilities::constants::REDPANDA_CONTAINER_NAME;
 
 static COMPOSE_FILE: &str = include_str!("docker-compose.yml.hbs");
+static PROD_COMPOSE_FILE: &str = include_str!("prod-docker-compose.yml.hbs");
 
 type ContainerName = String;
 type ContainerId = String;
@@ -383,11 +384,18 @@ impl DockerClient {
             }
         }
 
-        let rendered = handlebars
-            .render_template(COMPOSE_FILE, &data)
-            .map_err(|e| std::io::Error::other(e.to_string()))?;
-
-        Ok(std::fs::write(compose_file, rendered)?)
+        if project.is_production {
+            let rendered = handlebars
+                .render_template(PROD_COMPOSE_FILE, &data)
+                .map_err(|e| std::io::Error::other(e.to_string()))?;
+            Ok(std::fs::write(compose_file, rendered)?)
+        }
+        else {
+            let rendered = handlebars
+                .render_template(COMPOSE_FILE, &data)
+                .map_err(|e| std::io::Error::other(e.to_string()))?;
+            Ok(std::fs::write(compose_file, rendered)?)
+        }
     }
 
     /// Runs rpk cluster info command
---FILE---
@@ -0,0 +1,184 @@
+volumes:
+  redpanda-0: null
+  clickhouse-0-data: null
+  clickhouse-0-logs: null
+  clickhouse-0-users: null
+  redis-data:
+  {{#if scripts_feature}}
+  temporal-data:
+  postgresql-data:
+  {{/if}}
+
+{{#if scripts_feature}}
+configs:
+  temporal-config:
+    # Using the "content" property to inline the config
+    content: |
+      limit.maxIDLength:
+        - value: 255
+          constraints: {}
+      system.forceSearchAttributesCacheRefreshOnRead:
+        - value: true # Dev setup only. Please don't turn this on in production.
+          constraints: {}
+{{/if}}
+
+services:
+  redis:
+    image: redis:latest
+    ports:
+      - "6379:6379"
+    command: ["redis-server", "--appendonly", "yes"]
+    volumes:
+      - redis-data:/data
+    deploy:
+      resources:
+        reservations:
+          cpus: '2.0'
+          memory: 4G
+  {{#if streaming_engine}}
+  redpanda:
+    image: docker.redpanda.com/redpandadata/redpanda:v24.3.11
+    ports:
+      - "9092:9092"
+      - "19092:19092"
+      - "9644:9644"
+    volumes:
+      - redpanda-0:/var/lib/redpanda/data
+    command:
+      - redpanda
+      - start
+      - --kafka-addr=internal://0.0.0.0:9092,external://0.0.0.0:19092
+      - --advertise-kafka-addr=internal://redpanda:9092,external://localhost:19092
+      - --pandaproxy-addr=internal://0.0.0.0:8082,external://0.0.0.0:18082
+      - --advertise-pandaproxy-addr=internal://redpanda:8082,external://localhost:18082
+      - --mode=dev-container
+      - --smp=1
+      - --memory=2G
+      - --node-id=0
+    deploy:
+      resources:
+        reservations:
+          cpus: '4.0'
+          memory: 8G
+    healthcheck:
+      test:
+        ["CMD-SHELL", "rpk cluster health | grep -E 'Healthy:.+true' || exit 1"]
+      interval: 15s
+      timeout: 3s
+      retries: 5
+      start_period: 5s
+  {{/if}}
+  clickhousedb:
+    image: docker.io/clickhouse/clickhouse-server:${CLICKHOUSE_VERSION:-24.12}
+    volumes:
+      {{#if clickhouse_host_data_path}}
+      - "{{clickhouse_host_data_path}}:/var/lib/clickhouse/"
+      {{else}}
+      - clickhouse-0-data:/var/lib/clickhouse/
+      {{/if}}
+      - clickhouse-0-logs:/var/log/clickhouse-server/
+      - clickhouse-0-users:/etc/clickhouse-server/users.d
+    environment:
+      - CLICKHOUSE_DB=${DB_NAME:-local}
+      - CLICKHOUSE_USER=${CLICKHOUSE_USER:-panda}
+      - CLICKHOUSE_PASSWORD=${CLICKHOUSE_PASSWORD:-pandapass}
+      - CLICKHOUSE_DEFAULT_ACCESS_MANAGEMENT=1
+    ports:
+      - "${CLICKHOUSE_HOST_PORT:-18123}:8123"
+      - "9000:9000"
+    deploy:
+      resources:
+        reservations:
+          cpus: '4.0'
+          memory: 16G
+    healthcheck:
+      test: ["CMD-SHELL", "clickhouse-client -q 'select version()'"]
+      interval: 5s
+      retries: 2
+      start_period: 20s
+      timeout: 20s
+    ulimits:
+      nofile:
+        soft: 20000
+        hard: 40000
+
+  {{#if scripts_feature}}
+  postgresql:
+    container_name: temporal-postgresql
+    environment:
+      POSTGRES_PASSWORD: ${TEMPORAL_DB_PASSWORD:-temporal}
+      POSTGRES_USER: ${TEMPORAL_DB_USER:-temporal}
+    image: postgres:${POSTGRESQL_VERSION:-13}
+    networks:
+      temporal-network:
+        aliases:
+          - postgresql
+    ports:
+      - ${TEMPORAL_DB_PORT:-5432}:5432
+    volumes:
+      - postgresql-data:/var/lib/postgresql/data
+
+  temporal:
+    container_name: temporal
+    depends_on:
+      - postgresql
+    environment:
+      - DB=postgres12
+      - DB_PORT=${TEMPORAL_DB_PORT:-5432}
+      - POSTGRES_USER=${TEMPORAL_DB_USER:-temporal}
+      - POSTGRES_PWD=${TEMPORAL_DB_PASSWORD:-temporal}
+      - POSTGRES_SEEDS=postgresql
+      - DYNAMIC_CONFIG_FILE_PATH=/etc/temporal/config/dynamicconfig/development-sql.yaml
+    image: temporalio/auto-setup:${TEMPORAL_VERSION}
+    networks:
+      - temporal-network
+    ports:
+      - ${TEMPORAL_PORT:-7233}:7233
+    configs:
+      - source: temporal-config
+        target: /etc/temporal/config/dynamicconfig/development-sql.yaml
+        mode: 0444
+    volumes:
+      - temporal-data:/var/temporal/data
+    deploy:
+      resources:
+        reservations:
+          cpus: '2.0'
+          memory: 4G
+    healthcheck:
+      test: ["CMD-SHELL", "tctl --address temporal:${TEMPORAL_PORT:-7233} workflow list"]
+      interval: 1s
+      retries: 30
+      timeout: 5s
+
+  temporal-admin-tools:
+    container_name: temporal-admin-tools
+    depends_on:
+      - temporal
+    environment:
+      - TEMPORAL_ADDRESS=temporal:${TEMPORAL_PORT:-7233}
+      - TEMPORAL_CLI_ADDRESS=temporal:${TEMPORAL_PORT:-7233}
+    image: temporalio/admin-tools:${TEMPORAL_ADMINTOOLS_VERSION}
+    networks:
+      - temporal-network
+    stdin_open: true
+    tty: true
+
+  temporal-ui:
+    container_name: temporal-ui
+    depends_on:
+      - temporal
+    environment:
+      - TEMPORAL_ADDRESS=temporal:${TEMPORAL_PORT:-7233}
+      - TEMPORAL_CORS_ORIGINS=${TEMPORAL_UI_CORS_ORIGINS:-http://localhost:3000}
+    image: temporalio/ui:${TEMPORAL_UI_VERSION}
+    networks:
+      - temporal-network
+    ports:
+      - ${TEMPORAL_UI_PORT:-8080}:8080
+
+networks:
+  temporal-network:
+    driver: bridge
+    name: temporal-network
+  {{/if}}
---FILE---
@@ -396,7 +396,9 @@ pub async fn top_command_handler(
                 details: "Please provide a subcommand".to_string(),
             })),
         },
-        Commands::Prod { start_include_dependencies } => {
+        Commands::Prod {
+            start_include_dependencies,
+        } => {
             info!("Running prod command");
             info!("Moose Version: {}", CLI_VERSION);
 
---FILE---
@@ -389,8 +389,7 @@ impl DockerClient {
                 .render_template(PROD_COMPOSE_FILE, &data)
                 .map_err(|e| std::io::Error::other(e.to_string()))?;
             Ok(std::fs::write(compose_file, rendered)?)
-        }
-        else {
+        } else {
             let rendered = handlebars
                 .render_template(COMPOSE_FILE, &data)
                 .map_err(|e| std::io::Error::other(e.to_string()))?;
---FILE---
@@ -90,7 +90,6 @@ fn load_project() -> Result<Project, RoutineFailure> {
 
 fn check_project_name(name: &str) -> Result<(), RoutineFailure> {
     let project_name_regex = Regex::new(PROJECT_NAME_ALLOW_PATTERN).unwrap();
-
     if !project_name_regex.is_match(name) {
         return Err(RoutineFailure::error(Message {
             action: "Init".to_string(),
---FILE---
@@ -692,12 +692,18 @@ async fn handle_json_array_body(
                         "errorType": "ValidationError",
                         "failedAt": chrono::Utc::now().to_rfc3339(),
                         "source": "api",
+                        "requestBody": String::from_utf8_lossy(&body),
+                        "topic": topic_name,
                     }))
                     .unwrap()
                 }),
             )
             .await;
         }
+        warn!(
+            "Bad JSON in request to topic {}: {}. Body: {:?}",
+            topic_name, e, body
+        );
         return bad_json_response(e);
     }
     let res_arr = send_to_kafka(
@@ -708,6 +714,10 @@ async fn handle_json_array_body(
     .await;
 
     if res_arr.iter().any(|res| res.is_err()) {
+        error!(
+            "Internal server error sending to topic {}. Body: {:?}",
+            topic_name, body
+        );
         return internal_server_error_response();
     }
 
---FILE---
@@ -291,7 +291,6 @@ impl FileWatcher {
                 redis_client,
             )
             .await
-            .unwrap()
         };
 
         tokio::spawn(watch_task);
---FILE---
@@ -36,7 +36,8 @@ pub fn parse_data_model_file(
     // TODO - Remove this if when we have deprecated v0.3 of the internal deployment
     if !file_path
         .file_name()
-        .is_some_and(|file_name| file_name.to_str().unwrap().contains("generated"))
+        .and_then(|n| n.to_str())
+        .is_some_and(|s| s.contains("generated"))
     {
         if let Some(ext) = file_path.extension() {
             match ext.to_str() {
---FILE---
@@ -46,30 +46,31 @@ async fn collect_exports(
     let args = vec![file_path_str];
     let process = bin::run(command_name, project_path, &args)?;
 
-    let mut stdout = process
-        .stdout
-        .unwrap_or_else(|| panic!("{process_name} process did not have a handle to stdout"));
+    let mut stdout = process.stdout.ok_or_else(|| ExportCollectorError::Other {
+        message: format!("{process_name} process did not have a handle to stdout"),
+    })?;
 
-    let mut stderr = process
-        .stderr
-        .unwrap_or_else(|| panic!("{process_name} process did not have a handle to stderr"));
+    let mut stderr = process.stderr.ok_or_else(|| ExportCollectorError::Other {
+        message: format!("{process_name} process did not have a handle to stderr"),
+    })?;
 
     let mut raw_string_stderr: String = String::new();
     stderr.read_to_string(&mut raw_string_stderr).await?;
 
     if !raw_string_stderr.is_empty() {
-        Err(ExportCollectorError::Other {
+        return Err(ExportCollectorError::Other {
             message: format!(
                 "Error collecting exports in the file {file:?}: \n{raw_string_stderr}"
             ),
-        })
-    } else {
-        let mut raw_string_stdout: String = String::new();
-        stdout.read_to_string(&mut raw_string_stdout).await?;
-
-        Ok(serde_json::from_str(&raw_string_stdout)
-            .inspect_err(|_| debug!("Invalid JSON from exports: {}", raw_string_stdout))?)
+        });
     }
+
+    let mut raw_string_stdout: String = String::new();
+    stdout.read_to_string(&mut raw_string_stdout).await?;
+
+    serde_json::from_str(&raw_string_stdout).map_err(|e| ExportCollectorError::Other {
+        message: format!("Invalid JSON from exports: {e}\nRaw output: {raw_string_stdout}"),
+    })
 }
 
 pub async fn get_data_model_configs(
---FILE---
@@ -95,21 +95,27 @@ pub fn extract_data_model_from_file(
     if !ts_return_code.success() {
         return Err(TypescriptParsingError::TypescriptCompilerError(None));
     }
-    let output = fs::read(
-        output_dir.join(
-            path.file_name()
-                .unwrap()
-                .to_str()
-                .unwrap()
-                .replace(".ts", ".json"),
-        ),
-    )
-    .map_err(|e| TypescriptParsingError::OtherError {
-        message: format!("Unable to read output of compiler: {e}"),
+    let json_path = path.with_extension("json");
+    let output_file_name = json_path
+        .file_name()
+        .ok_or_else(|| TypescriptParsingError::OtherError {
+            message: "Missing file name in path".to_string(),
+        })?
+        .to_str()
+        .ok_or_else(|| TypescriptParsingError::OtherError {
+            message: "File name is not valid UTF-8".to_string(),
+        })?;
+    let output = fs::read(output_dir.join(output_file_name)).map_err(|e| {
+        TypescriptParsingError::OtherError {
+            message: format!("Unable to read output of compiler: {e}"),
+        }
     })?;
 
-    let mut output_json = serde_json::from_slice::<Value>(&output)
-        .map_err(|_| TypescriptParsingError::TypescriptCompilerError(None))?;
+    let mut output_json = serde_json::from_slice::<Value>(&output).map_err(|e| {
+        TypescriptParsingError::OtherError {
+            message: format!("Unable to parse output JSON: {e}"),
+        }
+    })?;
 
     if let Some(error_type) = output_json.get("error_type") {
         if let Some(error_type) = error_type.as_str() {
---FILE---
@@ -1,5 +1,7 @@
 volumes:
+  {{#if streaming_engine}}
   redpanda-0: null
+  {{/if}}
   clickhouse-0-data: null
   clickhouse-0-logs: null
   clickhouse-0-users: null

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes adding optional dependency management to the prod command, and the code implements this by adding a `start_include_dependencies` flag that manages Docker containers when enabled.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title correctly states adding optional dependency management, and the code adds the optional flag with logic to run local infrastructure (Docker containers) for dependencies like ClickHouse and Redpanda when the flag is enabled.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned. The title accurately describes adding optional dependency management to the prod command, and the code implements this by adding a `start_include_dependencies` boolean flag that, when enabled, manages Docker containers for dependencies (ClickHouse, Redpanda, Redis, etc.) similar to dev mode.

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
