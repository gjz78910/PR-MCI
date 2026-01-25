# PR Annotation: 3219790544

## 📊 PR Metadata

- **PR ID:** 3219790544
- **PR Number:** #897
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bruin-data/bruin/pull/897

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 3
  - Test files: 0
  - Doc files: 3
  - Config files: 6
- **Lines:** +168 / -33 (total churn: 201)
- **File types:** .go:6|.md:2|.yml:2|.json:1|.png:1

---

## 📝 PR Title

```
feat/add-pulse-connection-as-source
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/ingestion/pulse.md|integration-tests/expected_connections_schema.json|pkg/config/connections.go|pkg/config/manager.go|pkg/config/manager_test.go|pkg/config/testdata/simple.yml|pkg/config/testdata/simple_win.yml|pkg/connection/connection.go|pkg/pulse/client.go|pkg/pulse/config.go|docs/ingestion/isoc_pulse.md|docs/ingestion/media/isoc_pulse_ingestion.png

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,43 @@
+# Pulse
+
+[Internet Society Pulse](https://pulse.internetsociety.org/) provides metrics on internet health and security.
+
+Bruin supports Pulse as a source for [Ingestr assets](/assets/ingestr), allowing you to ingest Pulse data into your warehouse.
+
+This uses the `isoc-pulse` source from [Ingestr](https://github.com/bruin-data/ingestr), generating `isoc-pulse://` URIs.
+## Step 1: Add a connection to .bruin.yml file
+
+Add a Pulse configuration under the `connections` section:
+
+```yaml
+connections:
+  pulse:
+    - name: "my-pulse"
+      token: "your_token_here"
+```
+
+- `token`: API token for the Pulse API.
+
+## Step 2: Create an asset file for data ingestion
+
+Create an asset configuration file, e.g. `pulse_ingestion.asset.yml`:
+
+```yaml
+name: public.https_adoption_us
+type: ingestr
+connection: postgres
+
+parameters:
+  source_connection: my-pulse
+  source_table: "https:US"
+  destination: postgres
+```
+
+- `source_connection`: The Pulse connection defined in `.bruin.yml`.
+- `source_table`: The metric to ingest.
+
+## Step 3: Run the asset
+
+```
+bruin run assets/pulse_ingestion.asset.yml
+```
---FILE---
@@ -665,6 +665,12 @@
           },
           "type": "array"
         },
+        "pulse": {
+          "items": {
+            "$ref": "#/$defs/PulseConnection"
+          },
+          "type": "array"
+        },
         "tableau": {
           "items": {
             "$ref": "#/$defs/TableauConnection"
@@ -1123,6 +1129,22 @@
         "token"
       ]
     },
+    "PulseConnection": {
+      "properties": {
+        "name": {
+          "type": "string"
+        },
+        "token": {
+          "type": "string"
+        }
+      },
+      "additionalProperties": false,
+      "type": "object",
+      "required": [
+        "name",
+        "token"
+      ]
+    },
     "KafkaConnection": {
       "properties": {
         "name": {
---FILE---
@@ -874,6 +874,15 @@ func (c ISOCPulseConnection) GetName() string {
 	return c.Name
 }
 
+type PulseConnection struct {
+	Name  string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
+	Token string `yaml:"token,omitempty" json:"token" mapstructure:"token"`
+}
+
+func (c PulseConnection) GetName() string {
+	return c.Name
+}
+
 type TableauConnection struct {
 	Name                      string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	Host                      string `yaml:"host,omitempty" json:"host" mapstructure:"host"`
---FILE---
@@ -88,6 +88,7 @@ type Connections struct {
 	Attio               []AttioConnection               `yaml:"attio,omitempty" json:"attio,omitempty" mapstructure:"attio"`
 	Sftp                []SFTPConnection                `yaml:"sftp,omitempty" json:"sftp,omitempty" mapstructure:"sftp"`
 	ISOCPulse           []ISOCPulseConnection           `yaml:"isoc_pulse,omitempty" json:"isoc_pulse,omitempty" mapstructure:"isoc_pulse"`
+	Pulse               []PulseConnection               `yaml:"pulse,omitempty" json:"pulse,omitempty" mapstructure:"pulse"`
 	Tableau             []TableauConnection             `yaml:"tableau,omitempty" json:"tableau,omitempty" mapstructure:"tableau"`
 	byKey               map[string]any
 	typeNameMap         map[string]string
@@ -888,6 +889,13 @@ func (c *Config) AddConnection(environmentName, name, connType string, creds map
 		}
 		conn.Name = name
 		env.Connections.ISOCPulse = append(env.Connections.ISOCPulse, conn)
+	case "pulse":
+		var conn PulseConnection
+		if err := mapstructure.Decode(creds, &conn); err != nil {
+			return fmt.Errorf("failed to decode credentials: %w", err)
+		}
+		conn.Name = name
+		env.Connections.Pulse = append(env.Connections.Pulse, conn)
 	case "tableau":
 		var conn TableauConnection
 		if err := mapstructure.Decode(creds, &conn); err != nil {
@@ -1056,6 +1064,8 @@ func (c *Config) DeleteConnection(environmentName, connectionName string) error
 		env.Connections.Sftp = removeConnection(env.Connections.Sftp, connectionName)
 	case "isoc_pulse":
 		env.Connections.ISOCPulse = removeConnection(env.Connections.ISOCPulse, connectionName)
+	case "pulse":
+		env.Connections.Pulse = removeConnection(env.Connections.Pulse, connectionName)
 	case "tableau":
 		env.Connections.Tableau = removeConnection(env.Connections.Tableau, connectionName)
 	default:
@@ -1169,6 +1179,7 @@ func (c *Connections) MergeFrom(source *Connections) error {
 	mergeConnectionList(&c.Sftp, source.Sftp)
 	mergeConnectionList(&c.Attio, source.Attio)
 	mergeConnectionList(&c.ISOCPulse, source.ISOCPulse)
+	mergeConnectionList(&c.Pulse, source.Pulse)
 	mergeConnectionList(&c.Tableau, source.Tableau)
 	c.buildConnectionKeyMap()
 	return nil
---FILE---
@@ -554,6 +554,12 @@ func TestLoadFromFile(t *testing.T) {
 					Token: "isoc-pulse-token-123",
 				},
 			},
+			Pulse: []PulseConnection{
+				{
+					Name:  "pulse-1",
+					Token: "pulse-token-123",
+				},
+			},
 			Zoom: []ZoomConnection{
 				{
 					Name:         "zoom-1",
---FILE---
@@ -350,6 +350,9 @@ environments:
       isoc_pulse:
         - name: "isoc_pulse-1"
           token: "isoc-pulse-token-123"
+      pulse:
+        - name: "pulse-1"
+          token: "pulse-token-123"
 
   prod:
     connections:
---FILE---
@@ -350,6 +350,9 @@ environments:
       isoc_pulse:
         - name: "isoc_pulse-1"
           token: "isoc-pulse-token-123"
+      pulse:
+        - name: "pulse-1"
+          token: "pulse-token-123"
 
   prod:
     connections:
---FILE---
@@ -54,6 +54,7 @@ import (
 	"github.com/bruin-data/bruin/pkg/pinterest"
 	"github.com/bruin-data/bruin/pkg/pipedrive"
 	"github.com/bruin-data/bruin/pkg/postgres"
+	"github.com/bruin-data/bruin/pkg/pulse"
 	"github.com/bruin-data/bruin/pkg/quickbooks"
 	"github.com/bruin-data/bruin/pkg/s3"
 	"github.com/bruin-data/bruin/pkg/salesforce"
@@ -137,6 +138,7 @@ type Manager struct {
 	Attio                map[string]*attio.Client
 	Sftp                 map[string]*sftp.Client
 	ISOCPulse            map[string]*isocpulse.Client
+	Pulse                map[string]*pulse.Client
 	Tableau              map[string]*tableau.Client
 	mutex                sync.Mutex
 	availableConnections map[string]any
@@ -1584,6 +1586,26 @@ func (m *Manager) AddISOCPulseConnectionFromConfig(connection *config.ISOCPulseC
 	return nil
 }
 
+func (m *Manager) AddPulseConnectionFromConfig(connection *config.PulseConnection) error {
+	m.mutex.Lock()
+	if m.Pulse == nil {
+		m.Pulse = make(map[string]*pulse.Client)
+	}
+	m.mutex.Unlock()
+
+	client, err := pulse.NewClient(pulse.Config{
+		Token: connection.Token,
+	})
+	if err != nil {
+		return err
+	}
+	m.mutex.Lock()
+	defer m.mutex.Unlock()
+	m.Pulse[connection.Name] = client
+	m.availableConnections[connection.Name] = client
+	return nil
+}
+
 func (m *Manager) AddZoomConnectionFromConfig(connection *config.ZoomConnection) error {
 	m.mutex.Lock()
 	if m.Zoom == nil {
@@ -2033,6 +2055,7 @@ func NewManagerFromConfig(cm *config.Config) (*Manager, []error) {
 	processConnections(cm.SelectedEnvironment.Connections.Attio, connectionManager.AddAttioConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Sftp, connectionManager.AddSftpConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.ISOCPulse, connectionManager.AddISOCPulseConnectionFromConfig, &wg, &errList, &mu)
+	processConnections(cm.SelectedEnvironment.Connections.Pulse, connectionManager.AddPulseConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Tableau, connectionManager.AddTableauConnectionFromConfig, &wg, &errList, &mu)
 	wg.Wait()
 	return connectionManager, errList
---FILE---
@@ -0,0 +1,19 @@
+package pulse
+
+// Client is a Pulse connection client.
+type Client struct {
+	cfg Config
+}
+
+// NewClient creates a new Pulse client.
+func NewClient(cfg Config) (*Client, error) {
+	if _, err := cfg.GetIngestrURI(); err != nil {
+		return nil, err
+	}
+	return &Client{cfg: cfg}, nil
+}
+
+// GetIngestrURI returns the ingestr URI for this client.
+func (c *Client) GetIngestrURI() (string, error) {
+	return c.cfg.GetIngestrURI()
+}
---FILE---
@@ -0,0 +1,26 @@
+package pulse
+
+import (
+	"errors"
+	"net/url"
+)
+
+// Config describes credentials for Pulse connection.
+type Config struct {
+	Token string `yaml:"token" json:"token" mapstructure:"token"`
+}
+
+// GetIngestrURI builds the Pulse ingestr URI.
+func (c Config) GetIngestrURI() (string, error) {
+	token := c.Token
+	if token == "" {
+		return "", errors.New("token is required")
+	}
+	u := url.URL{
+		Scheme: "isoc-pulse",
+		RawQuery: url.Values{
+			"token": []string{token},
+		}.Encode(),
+	}
+	return u.String(), nil
+}
---FILE---
@@ -34,46 +34,16 @@ parameters:
 - `type`: Set to `ingestr` to use the ingestr data pipeline.
 - `connection`: The destination connection (e.g., `postgres`).
 - `source_connection`: The name of the Pulse connection defined in `.bruin.yml`.
-- `source_table`: The metric to ingest (see below for options).
+- `source_table`: The metric to ingest. You can find the available source tables [here](https://bruin-data.github.io/ingestr/supported-sources/isoc-pulse.html#tables).
 
 ## Step 3: [Run](/commands/run) asset to ingest data
 
 ```
 bruin run assets/pulse_ingestion.asset.yml
 ```
-This command will ingest data from the specified Internet Society Pulse metric into your destination database.
+This command will ingest data from the specified Internet Society Pulse metrics into your destination database.
 
-## Supported Metrics and Tables
 
-You can ingest a variety of metrics from Internet Society Pulse. The `source_table` parameter supports the following (see [full list](https://bruin-data.github.io/ingestr/supported-sources/isoc-pulse.html#tables)):
+<img alt="isoc_pulse" src="./media/isoc_pulse_ingestion.png">
 
-- `https` (global HTTPS adoption)
-- `https:US` (country-specific, e.g., US)
-- `https:topsites` (top sites data)
-- `ipv6` (global IPv6 adoption)
-- `roa:4:US` (ROA IPv4 data by country)
-- `net_loss:shutdown:IN` (internet shutdowns in India)
-- ...and more
-
-Refer to the [Pulse documentation](https://bruin-data.github.io/ingestr/supported-sources/isoc-pulse.html#tables) for the full list and parameter syntax.
-
-## Example: Internet Shutdowns in US
-
-```yaml
-name: public.net_shutdown_us
-type: ingestr
-connection: postgres
-
-parameters:
-  source_connection: my-pulse
-  source_table: 'net_loss:shutdown:US'
-  destination: postgres
-```
-
-## Notes
-- You must obtain your API token from the Internet Society Pulse platform.
-- The `source_table` parameter uses a colon-separated syntax for metric, options, and country codes (e.g., `https:topsites:US`).
-- Country codes should follow the ISO 3166-1 alpha-2 format (e.g., US, GB, DE).
-
-For more details and advanced usage, see the [official documentation](https://pulse.internetsociety.org/api/docs).
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title correctly indicates adding Pulse connection support, but empty description omits implementation details about the new connection type, client package, and configuration changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title matches the feature addition, but missing description fails to document the new PulseConnection struct, client implementation, and integration points added to the codebase.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title accurately describes adding Pulse connection as a source, but the empty description omits important implementation details about the new connection type, client package, configuration integration, and documentation updates.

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

The PR description is completely empty, omitting details about the new PulseConnection struct, pulse client package implementation, configuration manager integration, schema updates, test additions, and documentation changes that constitute the feature implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
