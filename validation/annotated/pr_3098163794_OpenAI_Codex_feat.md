# PR Annotation: 3098163794

## 📊 PR Metadata

- **PR ID:** 3098163794
- **PR Number:** #1679
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/basetenlabs/truss/pull/1679

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 7
  - Test files: 3
  - Doc files: 4
  - Config files: 1
- **Lines:** +338 / -122 (total churn: 460)
- **File types:** .py:10|.mdx:2|.txt:1|.patch:1

---

## 📝 PR Title

```
Add websocket ping settings BT-1479
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

truss/base/truss_config.py|truss/templates/control/control/server.py|truss/templates/server/truss_server.py|truss/tests/test_config.py|truss/tests/test_model_inference.py|truss/templates/control/requirements.txt|docs/chains/doc_gen/API-reference.mdx|docs/chains/doc_gen/generated-reference.mdx|docs/chains/doc_gen/reference.patch|truss-chains/tests/test_framework.py|truss-chains/truss_chains/deployment/code_gen.py|truss-chains/truss_chains/framework.py|truss-chains/truss_chains/public_types.py|truss/cli/cli.py

---

## 🔧 Code Patches (Full Diffs)

@@ -213,6 +213,8 @@ class HTTPOptions(pydantic.BaseModel):
 
 class WebsocketOptions(pydantic.BaseModel):
     kind: Literal["websocket"] = "websocket"
+    ping_interval: Optional[int] = None
+    ping_timeout: Optional[int] = None
 
 
 class GRPCOptions(pydantic.BaseModel):
---FILE---
@@ -1,9 +1,12 @@
 import asyncio
 import os
+from pathlib import Path
 
 import uvicorn
 from application import create_app
 
+from truss.base import truss_config
+
 CONTROL_SERVER_PORT = int(os.environ.get("CONTROL_SERVER_PORT", "8080"))
 INFERENCE_SERVER_PORT = int(os.environ.get("INFERENCE_SERVER_PORT", "8090"))
 
@@ -47,6 +50,17 @@ def run(self):
             f"Starting live reload server on port {self._control_server_port}"
         )
 
+        config_path = os.path.join(self._inf_serv_home, "config.yaml")
+        if os.path.exists(config_path):
+            websocket_options = truss_config.TrussConfig.from_yaml(
+                Path(config_path)
+            ).runtime.transport
+            ping_interval = getattr(websocket_options, "ping_interval", None)
+            ping_timeout = getattr(websocket_options, "ping_timeout", None)
+        else:
+            ping_interval = None
+            ping_timeout = None
+
         cfg = uvicorn.Config(
             application,
             host=application.state.control_server_host,
@@ -55,6 +69,8 @@ def run(self):
             # httptools installed, which does not work with our requests & version
             # of uvicorn.
             http="h11",
+            ws_ping_interval=ping_interval,
+            ws_ping_timeout=ping_timeout,
         )
         cfg.setup_event_loop()
 
---FILE---
@@ -474,6 +474,12 @@ def start(self):
             timeout_graceful_shutdown=TIMEOUT_GRACEFUL_SHUTDOWN,
             log_config=log_config.make_log_config(log_level),
             ws_max_size=WS_MAX_MSG_SZ_BYTES,
+            ws_ping_interval=self._config["runtime"]
+            .get("transport", {})
+            .get("ping_interval"),
+            ws_ping_timeout=self._config["runtime"]
+            .get("transport", {})
+            .get("ping_timeout"),
         )
         cfg.setup_event_loop()  # Call this so uvloop gets used
         server = uvicorn.Server(config=cfg)
---FILE---
@@ -755,6 +755,30 @@ def test_resources_transport_read_from_new_yaml(tmp_path):
     assert config_new.runtime.is_websocket_endpoint is True
 
 
+def test_websocket_options_ping_values(tmp_path):
+    yaml_content = """
+    runtime:
+      transport:
+        kind: websocket
+        ping_interval: 5
+        ping_timeout: 10
+    """
+    config_path = tmp_path / "config.yaml"
+    config_path.write_text(yaml_content)
+
+    config = TrussConfig.from_yaml(config_path)
+    assert isinstance(config.runtime.transport, WebsocketOptions)
+    assert config.runtime.transport.ping_interval == 5
+    assert config.runtime.transport.ping_timeout == 10
+
+    out_path = tmp_path / "out.yaml"
+    config.write_to_yaml_file(out_path, verbose=False)
+
+    dumped = yaml.safe_load(out_path.read_text())
+    assert dumped["runtime"]["transport"]["ping_interval"] == 5
+    assert dumped["runtime"]["transport"]["ping_timeout"] == 10
+
+
 def test_resources_transport_read_unspecified(tmp_path):
     yaml_content = """
     """
---FILE---
@@ -2007,3 +2007,43 @@ async def predict(self, inputs):
             error=None,
             message="WebSocket is not implemented on this deployment.",
         )
+
+
+@pytest.mark.asyncio
+@pytest.mark.integration
+async def test_truss_server_passes_ping_options():
+    model = """
+    import fastapi
+
+    class Model:
+        async def websocket(self, websocket: fastapi.WebSocket):
+            try:
+                while True:
+                    text = await websocket.receive_text()
+                    if text == "done":
+                        return
+                    await websocket.send_text(text)
+            except fastapi.WebSocketDisconnect:
+                pass
+    """
+    config = """
+    runtime:
+      transport:
+        kind: websocket
+        ping_interval: 1
+        ping_timeout: 1
+    """
+    with ensure_kill_all(), _temp_truss(model, config) as tr:
+        container, urls = tr.docker_run_for_test()
+        async with websockets.connect(urls.websockets_url) as websocket:
+            await websocket.send("hello")
+            assert await websocket.recv() == "hello"
+
+            await asyncio.sleep(2)
+
+            await websocket.send("world")
+            assert await websocket.recv() == "world"
+
+            await websocket.send("done")
+            with pytest.raises(websockets.exceptions.ConnectionClosed):
+                await websocket.recv()
---FILE---
@@ -213,8 +213,8 @@ class HTTPOptions(pydantic.BaseModel):
 
 class WebsocketOptions(pydantic.BaseModel):
     kind: Literal["websocket"] = "websocket"
-    ping_interval: Optional[int] = None
-    ping_timeout: Optional[int] = None
+    ping_interval_seconds: Optional[float] = None
+    ping_timeout_seconds: Optional[float] = None
 
 
 class GRPCOptions(pydantic.BaseModel):
@@ -272,8 +272,12 @@ def _handle_legacy_input(cls, values: dict) -> dict:
     @pydantic.model_validator(mode="after")
     def sync_is_websocket(self) -> "Runtime":
         transport = self.transport
-        if self.is_websocket_endpoint is True:
+        if (
+            self.is_websocket_endpoint is True
+            and transport.kind != TransportKind.WEBSOCKET
+        ):
             transport = WebsocketOptions()
+
         is_websocket_endpoint = transport.kind == TransportKind.WEBSOCKET
 
         # Only update if values actually change and bypass validation to avoid inifite
---FILE---
@@ -1,12 +1,11 @@
 import asyncio
 import os
-from pathlib import Path
+import pathlib
 
 import uvicorn
+import yaml
 from application import create_app
 
-from truss.base import truss_config
-
 CONTROL_SERVER_PORT = int(os.environ.get("CONTROL_SERVER_PORT", "8080"))
 INFERENCE_SERVER_PORT = int(os.environ.get("INFERENCE_SERVER_PORT", "8090"))
 
@@ -32,6 +31,12 @@ def __init__(
         self._control_server_port = control_server_port
         self._inference_server_port = inference_server_port
 
+        config_path = pathlib.Path(self._inf_serv_home) / "config.yaml"
+        if config_path.exists():
+            self._config = yaml.safe_load(config_path.read_text())
+        else:
+            self._config = {}
+
     def run(self):
         application = create_app(
             {
@@ -50,16 +55,14 @@ def run(self):
             f"Starting live reload server on port {self._control_server_port}"
         )
 
-        config_path = os.path.join(self._inf_serv_home, "config.yaml")
-        if os.path.exists(config_path):
-            websocket_options = truss_config.TrussConfig.from_yaml(
-                Path(config_path)
-            ).runtime.transport
-            ping_interval = getattr(websocket_options, "ping_interval", None)
-            ping_timeout = getattr(websocket_options, "ping_timeout", None)
-        else:
-            ping_interval = None
-            ping_timeout = None
+        extra_kwargs = {}
+        if self._config:
+            transport = self._config.get("runtime", {}).get("transport", {})
+            if transport and transport["kind"] == "websocket":
+                if ping_interval_seconds := transport.get("ping_interval_seconds"):
+                    extra_kwargs["ws_ping_interval"] = ping_interval_seconds
+                if ping_timeout_seconds := transport.get("ping_timeout_seconds"):
+                    extra_kwargs["ws_ping_timeout"] = ping_timeout_seconds
 
         cfg = uvicorn.Config(
             application,
@@ -69,8 +72,7 @@ def run(self):
             # httptools installed, which does not work with our requests & version
             # of uvicorn.
             http="h11",
-            ws_ping_interval=ping_interval,
-            ws_ping_timeout=ping_timeout,
+            **extra_kwargs,
         )
         cfg.setup_event_loop()
 
---FILE---
@@ -6,7 +6,7 @@ loguru>=0.7.2
 python-json-logger>=2.0.2
 tenacity>=8.1.0
  # To avoid divergence, this should follow the latest release.
-truss==0.9.90
+truss==0.9.96
 uvicorn>=0.24.0
 uvloop>=0.19.0
 websockets>=10.0
---FILE---
@@ -462,6 +462,21 @@ def start(self):
             if self._config["runtime"].get("enable_debug_logs", False)
             else "INFO"
         )
+        extra_kwargs = {}
+        # We don't pass these if not set, to not override the default.
+        if (
+            ws_ping_interval_seconds := self._config["runtime"]
+            .get("transport", {})
+            .get("ping_interval_seconds")
+        ):
+            extra_kwargs["ws_ping_interval"] = ws_ping_interval_seconds
+        if (
+            ws_ping_timeout_seconds := self._config["runtime"]
+            .get("transport", {})
+            .get("ping_timeout_seconds")
+        ):
+            extra_kwargs["ws_ping_timeout"] = ws_ping_timeout_seconds
+
         cfg = uvicorn.Config(
             self.create_application(),
             # We hard-code the http parser as h11 (the default) in case the user has
@@ -474,12 +489,7 @@ def start(self):
             timeout_graceful_shutdown=TIMEOUT_GRACEFUL_SHUTDOWN,
             log_config=log_config.make_log_config(log_level),
             ws_max_size=WS_MAX_MSG_SZ_BYTES,
-            ws_ping_interval=self._config["runtime"]
-            .get("transport", {})
-            .get("ping_interval"),
-            ws_ping_timeout=self._config["runtime"]
-            .get("transport", {})
-            .get("ping_timeout"),
+            **extra_kwargs,
         )
         cfg.setup_event_loop()  # Call this so uvloop gets used
         server = uvicorn.Server(config=cfg)
---FILE---
@@ -2011,7 +2011,9 @@ async def predict(self, inputs):
 
 @pytest.mark.asyncio
 @pytest.mark.integration
-async def test_truss_server_passes_ping_options():
+async def test_websocket_ping_timeout_behavior(caplog):
+    # This test uses control server to assert end-to-end setup, because both servers
+    # need to be customized.
     model = """
     import fastapi
 
@@ -2020,30 +2022,45 @@ async def websocket(self, websocket: fastapi.WebSocket):
             try:
                 while True:
                     text = await websocket.receive_text()
-                    if text == "done":
-                        return
                     await websocket.send_text(text)
             except fastapi.WebSocketDisconnect:
                 pass
     """
-    config = """
+
+    no_ping_config = """
     runtime:
       transport:
         kind: websocket
-        ping_interval: 1
-        ping_timeout: 1
     """
-    with ensure_kill_all(), _temp_truss(model, config) as tr:
+
+    with ensure_kill_all(), _temp_truss(model, no_ping_config) as tr:
         container, urls = tr.docker_run_for_test()
-        async with websockets.connect(urls.websockets_url) as websocket:
-            await websocket.send("hello")
-            assert await websocket.recv() == "hello"
 
-            await asyncio.sleep(2)
+        with caplog.at_level(logging.DEBUG, logger="websockets.client"):
+            async with websockets.connect(urls.websockets_url) as websocket:
+                await websocket.send("hello")
+                assert await websocket.recv() == "hello"
+                await asyncio.sleep(3)
 
-            await websocket.send("world")
-            assert await websocket.recv() == "world"
+        # Default is 20 seconds, so we don't expect any PING/PONG in this case.
+        assert "PING" not in caplog.text
 
-            await websocket.send("done")
-            with pytest.raises(websockets.exceptions.ConnectionClosed):
-                await websocket.recv()
+    ping_config = """
+    runtime:
+      transport:
+        kind: websocket
+        ping_interval_seconds: 1
+        ping_timeout_seconds: 1
+    """
+
+    with ensure_kill_all(), _temp_truss(model, ping_config) as tr:
+        container, urls = tr.docker_run_for_test()
+
+        with caplog.at_level(logging.DEBUG, logger="websockets.client"):
+            async with websockets.connect(urls.websockets_url) as websocket:
+                await websocket.send("hello")
+                assert await websocket.recv() == "hello"
+                await asyncio.sleep(3)
+
+        # We wait 3 seconds, so there should be ~3 PING/PONGS
+        assert 2 <= caplog.text.count("PING") <= 4
---FILE---
@@ -147,14 +147,15 @@ Bases: `pydantic.BaseModel`
 
 **Parameters:**
 
-| Name                     | Type               | Default                                  | Description                                                                                                                                                                                                                                                   |
-|--------------------------|--------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
-| `enable_b10_tracing`     | *bool*             | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
-| `enable_debug_logs`      | *bool*             | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
-| `env_variables`          | *Mapping[str,str]* | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
-| `health_checks`          | *HealthChecks*     | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
-| `metadata`               | *JsonValue\|None*  | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
-| `streaming_read_timeout` | *int*              | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+| Name                      | Type                                                 | Default                                  | Description                                                                                                                                                                                                                                                   |
+|---------------------------|------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
+| `enable_b10_tracing`      | *bool*                                               | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
+| `enable_debug_logs`       | *bool*                                               | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
+| `env_variables`           | *Mapping[str,str]*                                   | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
+| `health_checks`           | *HealthChecks*                                       | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
+| `metadata`                | *JsonValue\|None*                                    | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
+| `streaming_read_timeout`  | *int*                                                | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+| `transport`               | *Union[HTTPOptions\|WebsocketOptions\|GRPCOptions]'* | `None`                                   | Allows to customize certain transport protocols, e.g. websocket pings.                                                                                                                                                                                        |
 
 ### *class* `truss_chains.RPCOptions`
 
---FILE---
@@ -152,14 +152,15 @@ Bases: `pydantic.BaseModel`
 
 **Parameters:**
 
-| Name                     | Type               | Default                                  | Description                                                                                                                                                                                                                                                   |
-|--------------------------|--------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
-| `enable_b10_tracing`     | *bool*             | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
-| `enable_debug_logs`      | *bool*             | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
-| `env_variables`          | *Mapping[str,str]* | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
-| `health_checks`          | *HealthChecks*     | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
-| `metadata`               | *JsonValue\|None*  | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
-| `streaming_read_timeout` | *int*              | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+| Name                     | Type                                                                                                                    | Default                                  | Description                                                                                                                                                                                                                                                   |
+|--------------------------|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
+| `enable_b10_tracing`     | *bool*                                                                                                                  | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
+| `enable_debug_logs`      | *bool*                                                                                                                  | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
+| `env_variables`          | *Mapping[str,str]*                                                                                                      | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
+| `health_checks`          | *HealthChecks*                                                                                                          | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
+| `metadata`               | *JsonValue\|None*                                                                                                       | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
+| `streaming_read_timeout` | *int*                                                                                                                   | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+| `transport`              | *Annotated[HTTPOptions\|WebsocketOptions\|GRPCOptions,FieldInfo(annotation=NoneType,required=True,discriminator='kind'* | `None`                                   | Allows to customize certain transport protocols, e.g. websocket pings.                                                                                                                                                                                        |
 
 #### enable_b10_tracing *: bool*
 
@@ -173,6 +174,8 @@ Bases: `pydantic.BaseModel`
 
 #### streaming_read_timeout *: int*
 
+#### transport *: Annotated[HTTPOptions | WebsocketOptions | GRPCOptions, FieldInfo(annotation=NoneType, required=True, discriminator='kind')] | None*
+
 
 ### *class* `truss_chains.RPCOptions`
 
---FILE---
@@ -1,5 +1,5 @@
---- docs/chains/doc_gen/generated-reference.mdx	2025-04-29 14:19:34.254503958 -0700
-+++ docs/chains/doc_gen/API-reference.mdx	2025-04-29 14:19:34.249504137 -0700
+--- docs/chains/doc_gen/generated-reference.mdx	2025-05-29 14:47:13.463614822 -0700
++++ docs/chains/doc_gen/API-reference.mdx	2025-05-29 14:47:02.053745872 -0700
 @@ -15,7 +15,7 @@
  Inheriting from this class adds validations to make sure subclasses adhere to the
  chainlet pattern and facilitates remote chainlet deployment.
@@ -159,10 +159,20 @@
 
 
  ### *class* `truss_chains.ChainletOptions`
-@@ -161,19 +156,6 @@
- | `metadata`               | *JsonValue\|None*  | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
- | `streaming_read_timeout` | *int*              | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+@@ -152,30 +147,15 @@
 
+ **Parameters:**
+
+-| Name                     | Type                                                                                                                    | Default                                  | Description                                                                                                                                                                                                                                                   |
+-|--------------------------|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
+-| `enable_b10_tracing`     | *bool*                                                                                                                  | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
+-| `enable_debug_logs`      | *bool*                                                                                                                  | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
+-| `env_variables`          | *Mapping[str,str]*                                                                                                      | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
+-| `health_checks`          | *HealthChecks*                                                                                                          | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
+-| `metadata`               | *JsonValue\|None*                                                                                                       | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
+-| `streaming_read_timeout` | *int*                                                                                                                   | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
+-| `transport`              | *Annotated[HTTPOptions\|WebsocketOptions\|GRPCOptions,FieldInfo(annotation=NoneType,required=True,discriminator='kind'* | `None`                                   | Allows to customize certain transport protocols, e.g. websocket pings.                                                                                                                                                                                        |
+-
 -#### enable_b10_tracing *: bool*
 -
 -#### enable_debug_logs *: bool*
@@ -175,11 +185,21 @@
 -
 -#### streaming_read_timeout *: int*
 -
+-#### transport *: Annotated[HTTPOptions | WebsocketOptions | GRPCOptions, FieldInfo(annotation=NoneType, required=True, discriminator='kind')] | None*
 -
++| Name                      | Type                                                 | Default                                  | Description                                                                                                                                                                                                                                                   |
++|---------------------------|------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
++| `enable_b10_tracing`      | *bool*                                               | `False`                                  | enables baseten-internal trace data collection. This helps baseten engineers better analyze chain performance in case of issues. It is independent of a potentially user-configured tracing instrumentation. Turning this on, could add performance overhead. |
++| `enable_debug_logs`       | *bool*                                               | `False`                                  | Sets log level to debug in deployed server.                                                                                                                                                                                                                   |
++| `env_variables`           | *Mapping[str,str]*                                   | `{}`                                     | static environment variables available to the deployed chainlet.                                                                                                                                                                                              |
++| `health_checks`           | *HealthChecks*                                       | `truss.base.truss_config.HealthChecks()` | Configures health checks for the chainlet. See [guide](https://docs.baseten.co/truss/guides/custom-health-checks#chains).                                                                                                                                     |
++| `metadata`                | *JsonValue\|None*                                    | `None`                                   | Arbitrary JSON object to describe chainlet.                                                                                                                                                                                                                   |
++| `streaming_read_timeout`  | *int*                                                | `60`                                     | Amount of time (in seconds) between each streamed chunk before a timeout is triggered.                                                                                                                                                                        |
++| `transport`               | *Union[HTTPOptions\|WebsocketOptions\|GRPCOptions]'* | `None`                                   | Allows to customize certain transport protocols, e.g. websocket pings.                                                                                                                                                                                        |
+
  ### *class* `truss_chains.RPCOptions`
 
- Bases: `pydantic.BaseModel`
-@@ -190,17 +172,9 @@
+@@ -193,17 +173,9 @@
  | `use_binary`        | *bool*  | `False`   | Whether to send data in binary format. This can give a parsing speedup and message size reduction (~25%) for numpy arrays. Use `NumpyArrayField` as a field type on pydantic models for integration and set this option to `True`. For simple text data, there is no significant benefit. |
  | `concurrency_limit` | *int*   | `300`     | The maximum number of concurrent requests to send to the remote chainlet. Excessive requests will be queued and a warning will be shown. Try to design your algorithm in a way that spreads requests evenly over time so that this the default value can be used.                         |
 
@@ -188,17 +208,17 @@
 -#### retries *: int*
 -
 -#### timeout_sec *: float*
--
--#### use_binary *: bool*
 
--### `truss_chains.mark_entrypoint`
+-#### use_binary *: bool*
 +### *function* `truss_chains.mark_entrypoint`
 
+-### `truss_chains.mark_entrypoint`
+-
 -### `truss_chains.mark_entrypoint`
 
  Decorator to mark a chainlet as the entrypoint of a chain.
 
-@@ -208,11 +182,11 @@
+@@ -211,11 +183,11 @@
  CLI push command simplifies: only the file, not the class within, must be specified.
 
  Optionally a display name for the Chain (not the Chainlet) can be set (effectively
@@ -212,7 +232,7 @@
  import truss_chains as chains
 
  @chains.mark_entrypoint
-@@ -238,7 +212,7 @@
+@@ -241,7 +213,7 @@
 
  This is specified as a class variable for each chainlet class, e.g.:
 
@@ -221,7 +241,7 @@
  import truss_chains as chains
 
 
-@@ -254,34 +228,13 @@
+@@ -257,34 +229,13 @@
 
  **Parameters:**
 
@@ -263,7 +283,7 @@
 
 
  ### *class* `truss_chains.DockerImage`
-@@ -290,46 +243,25 @@
+@@ -293,46 +244,25 @@
 
  Configures the docker image in which a remoted chainlet is deployed.
 
@@ -323,7 +343,7 @@
 
  ### *class* `truss_chains.BasetenImage`
 
-@@ -338,11 +270,11 @@
+@@ -341,11 +271,11 @@
  Default images, curated by baseten, for different python versions. If a Chainlet
  uses GPUs, drivers will be included in the image.
 
@@ -340,7 +360,7 @@
 
 
  ### *class* `truss_chains.CustomImage`
-@@ -353,43 +285,36 @@
+@@ -356,43 +286,36 @@
 
  **Parameters:**
 
@@ -399,7 +419,7 @@
  It is important to understand the difference between predict_concurrency and
  the concurrency target (used for autoscaling, i.e. adding or removing replicas).
  Furthermore, the `predict_concurrency` of a single instance is implemented in
-@@ -400,11 +325,6 @@
+@@ -403,11 +326,6 @@
  - With a threadpool if it’s a synchronous function. This requires
    that the threads don’t have significant CPU load (due to the GIL).
 
@@ -411,7 +431,7 @@
 
  ### *class* `truss_chains.Assets`
 
-@@ -412,7 +332,7 @@
+@@ -415,7 +333,7 @@
 
  For example, model weight caching can be used like this:
 
@@ -420,7 +440,7 @@
  import truss_chains as chains
  from truss.base import truss_config
 
-@@ -423,36 +343,22 @@
+@@ -426,36 +344,22 @@
  chains.Assets(cached=[mistral_cache], ...)
  ```
 
@@ -443,14 +463,14 @@
 -    more details.
 -
 -#### get_spec()
--
--Returns parsed and validated assets.
 +| Name            | Type                         | Default | Description                                                                                                                                                     |
 +|-----------------|------------------------------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
 +| `cached`        | *Iterable[ModelRepo]*        | `()`    | One or more `truss_config.ModelRepo` objects.                                                                                                                   |
 +| `secret_keys`   | *Iterable[str]*              | `()`    | Names of secrets stored on baseten, that the chainlet should have access to. You can manage secrets on baseten [here](https://app.baseten.co/settings/secrets). |
 +| `external_data` | *Iterable[ExternalDataItem]* | `()`    | Data to be downloaded from public URLs and made available in the deployment (via `context.data_dir`).                                                           |
 
+-Returns parsed and validated assets.
+-
 -* **Return type:**
 -  *AssetSpec*
 
@@ -464,7 +484,7 @@
 
  Deploys a chain remotely (with all dependent chainlets).
 
-@@ -472,14 +378,12 @@
+@@ -475,14 +379,12 @@
  | `include_git_info`      | *bool*                          | `False`     | Whether to attach git versioning info (sha, branch, tag) to deployments made from within a git repo. If set to True in .trussrc, it will always be attached. |
 
  * **Returns:**
@@ -482,7 +502,7 @@
 
  Handle for a deployed chain.
 
-@@ -487,49 +391,40 @@
+@@ -490,49 +392,40 @@
  bundles the individual services for each chainlet in the chain, and provides
  utilities to query their status, invoke the entrypoint etc.
 
@@ -545,7 +565,7 @@
 
  Helper to specify file paths relative to the *immediately calling* module.
 
-@@ -547,12 +442,12 @@
+@@ -550,12 +443,12 @@
  You can now in `root/sub_package/chainlet.py` point to the requirements
  file like this:
 
@@ -560,7 +580,7 @@
  This helper uses the directory of the immediately calling module as an
  absolute reference point for resolving the file location. Therefore,
  you MUST NOT wrap the instantiation of `make_abs_path_here` into a
-@@ -560,7 +455,7 @@
+@@ -563,7 +456,7 @@
 
  Ok:
 
@@ -569,7 +589,7 @@
  def foo(path: AbsPath):
      abs_path = path.abs_path
 
-@@ -570,7 +465,7 @@
+@@ -573,7 +466,7 @@
 
  Not Ok:
 
@@ -578,7 +598,7 @@
  def foo(path: str):
      dangerous_value = make_abs_path_here(path).abs_path
 
-@@ -578,33 +473,37 @@
+@@ -581,33 +474,37 @@
  foo("./somewhere")
  ```
 
@@ -631,7 +651,7 @@
  import os
  import truss_chains as chains
 
-@@ -631,7 +530,7 @@
+@@ -634,7 +531,7 @@
      print(result)
  ```
 
@@ -640,7 +660,7 @@
  for more details.
 
 
-@@ -644,47 +543,13 @@
+@@ -647,47 +544,13 @@
 
  **Parameters:**
 
@@ -695,7 +715,7 @@
 
 
  ### *class* `truss_chains.StubBase`
-@@ -700,7 +565,7 @@
+@@ -703,7 +566,7 @@
  in user-code for wrapping a deployed truss model into the Chains framework. It
  flexibly supports JSON and pydantic inputs and output. Example usage:
 
@@ -704,7 +724,7 @@
  import pydantic
  import truss_chains as chains
 
-@@ -711,18 +576,18 @@
+@@ -714,18 +577,18 @@
 
  class DeployedWhisper(chains.StubBase):
      # Input JSON, output JSON.
@@ -726,7 +746,7 @@
          return await self.predict_async(data, output_model=WhisperOutput)
 
 
-@@ -743,10 +608,10 @@
+@@ -746,10 +609,10 @@
 
  **Parameters:**
 
@@ -741,7 +761,7 @@
 
 
  #### *classmethod* from_url(predict_url, context_or_api_key, options=None)
-@@ -756,27 +621,25 @@
+@@ -759,27 +622,25 @@
 
  **Parameters:**
 
@@ -788,7 +808,7 @@
 
 
  ### *class* `truss_chains.RemoteErrorDetail`
-@@ -789,62 +652,21 @@
+@@ -792,62 +653,21 @@
 
  **Parameters:**
 
@@ -799,7 +819,13 @@
 -| `exception_message`     | *str*                                                          |
 -| `user_stack_trace`      | *list[[StackFrame](#truss_chains.RemoteErrorDetail.StackFrame* |
 -
--
++| Name                    | Type               |
++|-------------------------|--------------------|
++| `exception_cls_name`    | *str*              |
++| `exception_module_name` | *str\|None*        |
++| `exception_message`     | *str*              |
++| `user_stack_trace`      | *list[StackFrame]* |
+
 -#### *class* StackFrame(, filename, lineno, name, line)
 -
 -Bases: `pydantic.BaseModel`
@@ -824,13 +850,7 @@
 -#### line *: str | None*
 -
 -#### lineno *: int | None*
-+| Name                    | Type               |
-+|-------------------------|--------------------|
-+| `exception_cls_name`    | *str*              |
-+| `exception_module_name` | *str\|None*        |
-+| `exception_message`     | *str*              |
-+| `user_stack_trace`      | *list[StackFrame]* |
-
+-
 -#### name *: str*
 -
 -#### to_frame_summary()
---FILE---
@@ -749,6 +749,36 @@ async def run_remote(self, websocket: chains.WebSocketProtocol) -> int:
                 return 1
 
 
+def test_raises_websocket_with_wrong_transport():
+    match = (
+        rf"{TEST_FILE}:\d+ \(WebsocketWrongTransport\) \[kind: INVALID_CONFIG_ERROR\].*"
+        r"`options\.transport` must be `WebsocketOptions`, got `GRPCOptions`"
+    )
+    with pytest.raises(public_types.ChainsUsageError, match=match), _raise_errors():
+
+        class WebsocketWrongTransport(chains.ChainletBase):
+            remote_config = chains.RemoteConfig(
+                options=chains.ChainletOptions(transport={"kind": "grpc"})
+            )
+
+            async def run_remote(self, websocket: chains.WebSocketProtocol) -> None: ...
+
+
+def test_raises_http_with_websocket_transport():
+    match = (
+        rf"{TEST_FILE}:\d+ \(HttpWebsocketTransport\) \[kind: INVALID_CONFIG_ERROR\].*"
+        r"WebsocketOptions can only be used for websocket endpoints"
+    )
+    with pytest.raises(public_types.ChainsUsageError, match=match), _raise_errors():
+
+        class HttpWebsocketTransport(chains.ChainletBase):
+            remote_config = chains.RemoteConfig(
+                options=chains.ChainletOptions(transport={"kind": "websocket"})
+            )
+
+            async def run_remote(self) -> None: ...
+
+
 def test_raises_engine_builder_validation():
     match = (
         rf"{TEST_FILE}:\d+ \(Llama7BChainlet\) \[kind: TYPE_ERROR\].*"
---FILE---
@@ -716,7 +716,11 @@ def _gen_truss_config(
     config.resources.accelerator = compute.accelerator
     config.runtime.predict_concurrency = compute.predict_concurrency
     if chainlet_descriptor.endpoint.is_websocket:
-        config.runtime.transport = truss_config.WebsocketOptions()
+        if transport := remote_config.options.transport:
+            assert isinstance(transport, truss_config.WebsocketOptions), transport
+            config.runtime.transport = transport
+        else:
+            config.runtime.transport = truss_config.WebsocketOptions()
 
     assets = remote_config.get_asset_spec()
     config.secrets = {k: v for k, v in assets.secrets.items()}
---FILE---
@@ -39,7 +39,7 @@
 import pydantic
 from typing_extensions import ParamSpec
 
-from truss.base import custom_types, trt_llm_config
+from truss.base import custom_types, trt_llm_config, truss_config
 from truss_chains import private_types, public_types, utils
 
 _SIMPLE_TYPES = {int, float, complex, bool, str, bytes, None, pydantic.BaseModel}
@@ -933,6 +933,32 @@ def _validate_health_check(
     return private_types.HealthCheckAPIDescriptor(is_async=is_async)
 
 
+def _validate_transport_options(
+    remote_config: public_types.RemoteConfig,
+    descriptor: private_types.EndpointAPIDescriptor,
+    location: _ErrorLocation,
+) -> None:
+    if not (transport := remote_config.options.transport):
+        return
+
+    if descriptor.is_websocket:
+        if not isinstance(transport, truss_config.WebsocketOptions):
+            _collect_error(
+                f"For chainlet endpoints that serve websockets, `options.transport` "
+                f"must be `{truss_config.WebsocketOptions.__name__}`, got "
+                f"`{transport.__class__.__name__}`.",
+                _ErrorKind.INVALID_CONFIG_ERROR,
+                location,
+            )
+    else:
+        if isinstance(transport, truss_config.WebsocketOptions):
+            _collect_error(
+                f"{truss_config.WebsocketOptions.__name__} can only be used for websocket endpoints.",
+                _ErrorKind.INVALID_CONFIG_ERROR,
+                location,
+            )
+
+
 def validate_and_register_cls(cls: Type[private_types.ABCChainlet]) -> None:
     """Note that validation errors will only be collected, not raised, and Chainlets.
     with issues, are still added to the registry.  Use `raise_validation_errors` to
@@ -976,6 +1002,10 @@ def validate_and_register_cls(cls: Type[private_types.ABCChainlet]) -> None:
         src_path=src_path,
         health_check=_validate_health_check(cls, location),
     )
+
+    _validate_transport_options(
+        cls.remote_config, chainlet_descriptor.endpoint, location
+    )
     logging.debug(
         f"Descriptor for {cls}:\n{pprint.pformat(chainlet_descriptor, indent=4)}\n"
     )
---FILE---
@@ -214,7 +214,12 @@ class DockerImage(custom_types.SafeModelNonSerializable):
     apt_requirements: list[str] = pydantic.Field(default_factory=list)
     data_dir: Optional[AbsPath] = None
     external_package_dirs: Optional[list[AbsPath]] = None
-    truss_server_version_override: Optional[str] = None
+    truss_server_version_override: Optional[str] = pydantic.Field(
+        None,
+        description=truss_config.Runtime.model_fields[
+            "truss_server_version_override"
+        ].description,
+    )
 
     @pydantic.model_validator(mode="before")
     @classmethod
@@ -389,6 +394,7 @@ class ChainletOptions(custom_types.SafeModelNonSerializable):
         health_checks: Configures health checks for the chainlet. See `guide <https://docs.baseten.co/truss/guides/custom-health-checks#chains>`_.
         metadata: Arbitrary JSON object to describe chainlet.
         streaming_read_timeout: Amount of time (in seconds) between each streamed chunk before a timeout is triggered.
+        transport: Allows to customize certain transport protocols, e.g. websocket pings.
     """
 
     enable_b10_tracing: bool = False
@@ -397,6 +403,7 @@ class ChainletOptions(custom_types.SafeModelNonSerializable):
     health_checks: truss_config.HealthChecks = truss_config.HealthChecks()
     metadata: Optional[JsonType] = None
     streaming_read_timeout: int = 60
+    transport: Optional[truss_config.Transport] = None
 
 
 class RemoteConfig(custom_types.SafeModelNonSerializable):
---FILE---
@@ -176,9 +176,7 @@ def is_v1(self) -> bool:
     @property
     def is_v2(self) -> bool:
         self._check_volume_consistent()
-        return len(self.models) >= 1 and any(
-            model.use_volume is True for model in self.models
-        )
+        return len(self.models) >= 1 and any(model.use_volume for model in self.models)
 
     def _check_volume_consistent(self):
         """Check if all models have the same volume folder."""
@@ -258,10 +256,7 @@ def _check_legacy_workers(cls, values: dict) -> dict:
 
     @pydantic.model_validator(mode="before")
     def _handle_legacy_input(cls, values: dict) -> dict:
-        if (
-            values.get("transport") is None
-            and values.get("is_websocket_endpoint") is True
-        ):
+        if values.get("transport") is None and values.get("is_websocket_endpoint"):
             warnings.warn(
                 "`is_websocket_endpoint` is deprecated, use `transport.kind == websocket`",
                 DeprecationWarning,
@@ -272,10 +267,7 @@ def _handle_legacy_input(cls, values: dict) -> dict:
     @pydantic.model_validator(mode="after")
     def sync_is_websocket(self) -> "Runtime":
         transport = self.transport
-        if (
-            self.is_websocket_endpoint is True
-            and transport.kind != TransportKind.WEBSOCKET
-        ):
+        if self.is_websocket_endpoint and transport.kind != TransportKind.WEBSOCKET:
             transport = WebsocketOptions()
 
         is_websocket_endpoint = transport.kind == TransportKind.WEBSOCKET
@@ -302,7 +294,9 @@ def _validate_semver(cls, value: Optional[str]) -> Optional[str]:
         try:
             packaging.version.Version(value)
         except packaging.version.InvalidVersion as e:
-            raise ValueError(f"Invalid version string: {value}") from e
+            raise ValueError(
+                f"Invalid version string: `{value}` - must be parsable as semver, e.g. '0.9.0'."
+            ) from e
         return value
 
     @pydantic.model_serializer(mode="wrap")
---FILE---
@@ -1324,7 +1324,10 @@ def push_chain(
         console.print(promote_warning, style="yellow")
 
     if not remote:
-        remote = remote_cli.inquire_remote_name()
+        if dryrun:
+            remote = ""
+        else:
+            remote = remote_cli.inquire_remote_name()
 
     if not include_git_info:
         include_git_info = user_config.settings.include_git_info
---FILE---
@@ -58,7 +58,7 @@ def run(self):
         extra_kwargs = {}
         if self._config:
             transport = self._config.get("runtime", {}).get("transport", {})
-            if transport and transport["kind"] == "websocket":
+            if transport and transport.get("kind") == "websocket":
                 if ping_interval_seconds := transport.get("ping_interval_seconds"):
                     extra_kwargs["ws_ping_interval"] = ping_interval_seconds
                 if ping_timeout_seconds := transport.get("ping_timeout_seconds"):
---FILE---
@@ -760,23 +760,23 @@ def test_websocket_options_ping_values(tmp_path):
     runtime:
       transport:
         kind: websocket
-        ping_interval: 5
-        ping_timeout: 10
+        ping_interval_seconds: 5
+        ping_timeout_seconds: 10
     """
     config_path = tmp_path / "config.yaml"
     config_path.write_text(yaml_content)
 
     config = TrussConfig.from_yaml(config_path)
     assert isinstance(config.runtime.transport, WebsocketOptions)
-    assert config.runtime.transport.ping_interval == 5
-    assert config.runtime.transport.ping_timeout == 10
+    assert config.runtime.transport.ping_interval_seconds == 5
+    assert config.runtime.transport.ping_timeout_seconds == 10
 
     out_path = tmp_path / "out.yaml"
     config.write_to_yaml_file(out_path, verbose=False)
 
     dumped = yaml.safe_load(out_path.read_text())
-    assert dumped["runtime"]["transport"]["ping_interval"] == 5
-    assert dumped["runtime"]["transport"]["ping_timeout"] == 10
+    assert dumped["runtime"]["transport"]["ping_interval_seconds"] == 5
+    assert dumped["runtime"]["transport"]["ping_timeout_seconds"] == 10
 
 
 def test_resources_transport_read_unspecified(tmp_path):
---FILE---
@@ -951,6 +951,9 @@ def _validate_transport_options(
                 location,
             )
     else:
+        # TODO: non-websocket implies HTTP, it would be better to make the alternative
+        #  kind explicit with an enum instead of `is_websocket` and then assert that
+        #  which transport options can be used.
         if isinstance(transport, truss_config.WebsocketOptions):
             _collect_error(
                 f"{truss_config.WebsocketOptions.__name__} can only be used for websocket endpoints.",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title correctly identifies adding websocket ping settings, but empty description fails to document the implementation details, configuration changes, test additions, and documentation updates included in this PR.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes the feature addition, but missing description omits important implementation details like field naming changes (ping_interval to ping_interval_seconds), server integration, validation logic, and comprehensive test coverage.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** While the title correctly identifies the feature being added, the complete absence of a PR description means implementation approach, configuration schema changes, test strategy, and integration details remain undocumented, resulting in partial alignment.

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

PR description is completely empty, providing no information about the websocket ping settings implementation, including the addition of ping_interval_seconds and ping_timeout_seconds fields, server configuration updates, validation logic, test coverage, documentation changes, and dependency updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
