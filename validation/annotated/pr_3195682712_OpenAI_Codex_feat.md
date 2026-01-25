# PR Annotation: 3195682712

## 📊 PR Metadata

- **PR ID:** 3195682712
- **PR Number:** #865
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bruin-data/bruin/pull/865

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 3
  - Test files: 0
  - Doc files: 3
  - Config files: 6
- **Lines:** +174 / -0 (total churn: 174)
- **File types:** .go:6|.yml:2|.md:1|.mjs:1|.json:1

---

## 📝 PR Title

```
feat/add-linear-connection-as-source
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/.vitepress/config.mjs|docs/ingestion/linear.md|integration-tests/expected_connections_schema.json|pkg/config/connections.go|pkg/config/manager.go|pkg/config/manager_test.go|pkg/config/testdata/simple.yml|pkg/config/testdata/simple_win.yml|pkg/connection/connection.go|pkg/linear/client.go|pkg/linear/config.go|docs/ingestion/media/linear_ingestion.png

---

## 🔧 Code Patches (Full Diffs)

@@ -203,6 +203,7 @@ export default withMermaid({
                             {text: "Kinesis", link: "/ingestion/kinesis.md"},
                             {text: "Klaviyo", link: "/ingestion/klaviyo.md"},
                             {text: "LinkedIn Ads", link: "/ingestion/linkedinads.md"},
+                            {text: "Linear", link: "/ingestion/linear"},
                             {text: "Mixpanel", link: "/ingestion/mixpanel"},
                             {text: "MongoDB", link: "/ingestion/mongo"},
                             {text: "MySQL", link: "/ingestion/mysql"},
---FILE---
@@ -0,0 +1,39 @@
+# Linear
+[Linear](https://linear.app/) is a project management platform for software teams.
+
+Bruin supports Linear as a source for [Ingestr assets](/assets/ingestr). You can ingest data from Linear into your data platform.
+
+To set up a Linear connection, add a configuration item in the `.bruin.yml` file and in your asset file. The configuration requires `api_key`.
+
+### Step 1: Add a connection to the .bruin.yml file
+```yaml
+connections:
+  linear:
+    - name: "linear"
+      api_key: "lin_api_123"
+```
+- `api_key`: Linear API key.
+
+### Step 2: Create an asset file for data ingestion
+Create an [asset configuration](/assets/ingestr#asset-structure) file (e.g., `linear_ingestion.yml`) inside the assets folder with the following content:
+```yaml
+name: public.linear
+type: ingestr
+
+parameters:
+  source_connection: linear
+  source_table: 'teams'
+
+  destination: postgres
+```
+- `name`: The name of the asset.
+- `type`: Always `ingestr` for Linear.
+- `source_connection`: The Linear connection name defined in `.bruin.yml`.
+- `source_table`: Name of the Linear table to ingest (`issues`, `projects`, `teams`, or `users`).
+- `destination`: The destination connection name.
+
+### Step 3: [Run](/commands/run) asset to ingest data
+```
+bruin run assets/linear_ingestion.yml
+```
+Running this command ingests data from Linear into your Postgres database.
---FILE---
@@ -503,6 +503,12 @@
           },
           "type": "array"
         },
+        "linear": {
+          "items": {
+            "$ref": "#/$defs/LinearConnection"
+          },
+          "type": "array"
+        },
         "gcs": {
           "items": {
             "$ref": "#/$defs/GCSConnection"
@@ -1209,6 +1215,22 @@
         "account_ids"
       ]
     },
+    "LinearConnection": {
+      "properties": {
+        "name": {
+          "type": "string"
+        },
+        "api_key": {
+          "type": "string"
+        }
+      },
+      "additionalProperties": false,
+      "type": "object",
+      "required": [
+        "name",
+        "api_key"
+      ]
+    },
     "MixpanelConnection": {
       "properties": {
         "name": {
---FILE---
@@ -607,6 +607,15 @@ func (c LinkedInAdsConnection) GetName() string {
 	return c.Name
 }
 
+type LinearConnection struct {
+	Name   string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
+	APIKey string `yaml:"api_key,omitempty" json:"api_key" mapstructure:"api_key"`
+}
+
+func (c LinearConnection) GetName() string {
+	return c.Name
+}
+
 type GCSConnection struct {
 	Name               string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	ServiceAccountFile string `yaml:"service_account_file,omitempty" json:"service_account_file" mapstructure:"service_account_file"`
---FILE---
@@ -61,6 +61,7 @@ type Connections struct {
 	GoogleAds           []GoogleAdsConnection           `yaml:"googleads,omitempty" json:"googleads,omitempty" mapstructure:"googleads"`
 	AppStore            []AppStoreConnection            `yaml:"appstore,omitempty" json:"appstore,omitempty" mapstructure:"appstore"`
 	LinkedInAds         []LinkedInAdsConnection         `yaml:"linkedinads,omitempty" json:"linkedinads,omitempty" mapstructure:"linkedinads"`
+	Linear              []LinearConnection              `yaml:"linear,omitempty" json:"linear,omitempty" mapstructure:"linear"`
 	GCS                 []GCSConnection                 `yaml:"gcs,omitempty" json:"gcs,omitempty" mapstructure:"gcs"`
 	ApplovinMax         []ApplovinMaxConnection         `yaml:"applovinmax,omitempty" json:"applovinmax,omitempty" mapstructure:"applovinmax"`
 	Personio            []PersonioConnection            `yaml:"personio,omitempty" json:"personio,omitempty" mapstructure:"personio"`
@@ -688,6 +689,13 @@ func (c *Config) AddConnection(environmentName, name, connType string, creds map
 		}
 		conn.Name = name
 		env.Connections.LinkedInAds = append(env.Connections.LinkedInAds, conn)
+	case "linear":
+		var conn LinearConnection
+		if err := mapstructure.Decode(creds, &conn); err != nil {
+			return fmt.Errorf("failed to decode credentials: %w", err)
+		}
+		conn.Name = name
+		env.Connections.Linear = append(env.Connections.Linear, conn)
 	case "gcs":
 		var conn GCSConnection
 		if err := mapstructure.Decode(creds, &conn); err != nil {
@@ -984,6 +992,8 @@ func (c *Config) DeleteConnection(environmentName, connectionName string) error
 		env.Connections.AppStore = removeConnection(env.Connections.AppStore, connectionName)
 	case "linkedinads":
 		env.Connections.LinkedInAds = removeConnection(env.Connections.LinkedInAds, connectionName)
+	case "linear":
+		env.Connections.Linear = removeConnection(env.Connections.Linear, connectionName)
 	case "gcs":
 		env.Connections.GCS = removeConnection(env.Connections.GCS, connectionName)
 	case "clickhouse":
@@ -1130,6 +1140,7 @@ func (c *Connections) MergeFrom(source *Connections) error {
 	mergeConnectionList(&c.DynamoDB, source.DynamoDB)
 	mergeConnectionList(&c.AppStore, source.AppStore)
 	mergeConnectionList(&c.LinkedInAds, source.LinkedInAds)
+	mergeConnectionList(&c.Linear, source.Linear)
 	mergeConnectionList(&c.GCS, source.GCS)
 	mergeConnectionList(&c.Personio, source.Personio)
 	mergeConnectionList(&c.EMRServerless, source.EMRServerless)
---FILE---
@@ -354,6 +354,12 @@ func TestLoadFromFile(t *testing.T) {
 					AccountIds:  "account-id-123,account-id-456",
 				},
 			},
+			Linear: []LinearConnection{
+				{
+					Name:   "linear-1",
+					APIKey: "api-key-123",
+				},
+			},
 			GCS: []GCSConnection{
 				{
 					Name:               "gcs-1",
---FILE---
@@ -214,6 +214,9 @@ environments:
         - name: "linkedinads-1"
           access_token: "access-token-123"
           account_ids: "account-id-123,account-id-456"
+      linear:
+        - name: "linear-1"
+          api_key: "api-key-123"
       clickhouse:
         - name: "conn-clickhouse"
           host: "clickhousehost"
---FILE---
@@ -215,6 +215,9 @@ environments:
         - name: "linkedinads-1"
           access_token: "access-token-123"
           account_ids: "account-id-123,account-id-456"
+      linear:
+        - name: "linear-1"
+          api_key: "api-key-123"
       clickhouse:
         - name: "conn-clickhouse"
           host: "clickhousehost"
---FILE---
@@ -43,6 +43,7 @@ import (
 	"github.com/bruin-data/bruin/pkg/kafka"
 	"github.com/bruin-data/bruin/pkg/kinesis"
 	"github.com/bruin-data/bruin/pkg/klaviyo"
+	"github.com/bruin-data/bruin/pkg/linear"
 	"github.com/bruin-data/bruin/pkg/linkedinads"
 	"github.com/bruin-data/bruin/pkg/mixpanel"
 	"github.com/bruin-data/bruin/pkg/mongo"
@@ -109,6 +110,7 @@ type Manager struct {
 	GitHub          map[string]*github.Client
 	AppStore        map[string]*appstore.Client
 	LinkedInAds     map[string]*linkedinads.Client
+	Linear          map[string]*linear.Client
 	ClickHouse      map[string]*clickhouse.Client
 	GCS             map[string]*gcs.Client
 	ApplovinMax     map[string]*applovinmax.Client
@@ -346,6 +348,12 @@ func (m *Manager) GetConnection(name string) (interface{}, error) {
 	}
 	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.LinkedInAds))...)
 
+	connLinear, err := m.GetLinearConnectionWithoutDefault(name)
+	if err == nil {
+		return connLinear, nil
+	}
+	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.Linear))...)
+
 	connApplovinMax, err := m.GetApplovinMaxConnectionWithoutDefault(name)
 	if err == nil {
 		return connApplovinMax, nil
@@ -1317,6 +1325,25 @@ func (m *Manager) GetLinkedInAdsConnectionWithoutDefault(name string) (*linkedin
 	return db, nil
 }
 
+func (m *Manager) GetLinearConnection(name string) (*linear.Client, error) {
+	db, err := m.GetLinearConnectionWithoutDefault(name)
+	if err == nil {
+		return db, nil
+	}
+	return m.GetLinearConnectionWithoutDefault("linear-default")
+}
+
+func (m *Manager) GetLinearConnectionWithoutDefault(name string) (*linear.Client, error) {
+	if m.Linear == nil {
+		return nil, errors.New("no linear connections found")
+	}
+	db, ok := m.Linear[name]
+	if !ok {
+		return nil, errors.Errorf("linear connection not found for '%s'", name)
+	}
+	return db, nil
+}
+
 func (m *Manager) GetGCSConnection(name string) (*gcs.Client, error) {
 	db, err := m.GetGCSConnectionWithoutDefault(name)
 	if err == nil {
@@ -2715,6 +2742,25 @@ func (m *Manager) AddLinkedInAdsConnectionFromConfig(connection *config.LinkedIn
 	return nil
 }
 
+func (m *Manager) AddLinearConnectionFromConfig(connection *config.LinearConnection) error {
+	m.mutex.Lock()
+	if m.Linear == nil {
+		m.Linear = make(map[string]*linear.Client)
+	}
+	m.mutex.Unlock()
+
+	client, err := linear.NewClient(linear.Config{
+		APIKey: connection.APIKey,
+	})
+	if err != nil {
+		return err
+	}
+	m.mutex.Lock()
+	defer m.mutex.Unlock()
+	m.Linear[connection.Name] = client
+	return nil
+}
+
 func (m *Manager) AddGCSConnectionFromConfig(connection *config.GCSConnection) error {
 	m.mutex.Lock()
 	if m.GCS == nil {
@@ -3250,6 +3296,7 @@ func NewManagerFromConfig(cm *config.Config) (*Manager, []error) {
 	processConnections(cm.SelectedEnvironment.Connections.GitHub, connectionManager.AddGitHubConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.AppStore, connectionManager.AddAppStoreConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.LinkedInAds, connectionManager.AddLinkedInAdsConnectionFromConfig, &wg, &errList, &mu)
+	processConnections(cm.SelectedEnvironment.Connections.Linear, connectionManager.AddLinearConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.GCS, connectionManager.AddGCSConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Personio, connectionManager.AddPersonioConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.ApplovinMax, connectionManager.AddApplovinMaxConnectionFromConfig, &wg, &errList, &mu)
---FILE---
@@ -0,0 +1,16 @@
+package linear
+
+// Client provides access to Linear via ingestr.
+type Client struct {
+	config Config
+}
+
+// NewClient initializes a Linear client with given configuration.
+func NewClient(c Config) (*Client, error) {
+	return &Client{config: c}, nil
+}
+
+// GetIngestrURI returns the ingestr URI for the client.
+func (c *Client) GetIngestrURI() (string, error) {
+	return c.config.GetIngestrURI(), nil
+}
---FILE---
@@ -0,0 +1,15 @@
+package linear
+
+import "net/url"
+
+// Config holds credentials for Linear connection.
+type Config struct {
+	APIKey string `yaml:"api_key" json:"api_key" mapstructure:"api_key"`
+}
+
+// GetIngestrURI builds the Linear ingestr URI.
+func (c *Config) GetIngestrURI() string {
+	u := url.Values{}
+	u.Set("api_key", c.APIKey)
+	return "linear://?" + u.Encode()
+}
---FILE---
@@ -37,3 +37,5 @@ parameters:
 bruin run assets/linear_ingestion.yml
 ```
 Running this command ingests data from Linear into your Postgres database.
+
+<img alt="Linear" src="./media/linear_ingestion.png">

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is completely empty while code implements comprehensive Linear connection feature with structs, client, config, documentation, and schema updates.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description field is blank despite substantial implementation adding Linear as a data source connection with full integration across config, manager, and client layers.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Empty description fails to document the feature addition, making it impossible for reviewers to understand the changes without examining code.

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

PR description is completely empty (blank), while code changes implement a full Linear connection feature including new struct definitions, client implementation, configuration management, documentation, JSON schema updates, and integration across multiple files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
