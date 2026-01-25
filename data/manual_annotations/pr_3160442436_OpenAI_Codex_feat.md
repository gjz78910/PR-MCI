# PR Annotation: 3160442436

## 📊 PR Metadata

- **PR ID:** 3160442436
- **PR Number:** #815
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bruin-data/bruin/pull/815

## 📈 Code Change Statistics

- **Files Changed:** 18
  - Source files: 7
  - Test files: 0
  - Doc files: 5
  - Config files: 6
- **Lines:** +450 / -10 (total churn: 460)
- **File types:** .go:10|.md:2|.png:2|.yml:2|.mjs:1

---

## 📝 PR Title

```
feat/quickbooks
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/.vitepress/config.mjs|docs/ingestion/quickbooks.md|integration-tests/expected_connections_schema.json|pkg/config/connections.go|pkg/config/manager.go|pkg/config/testdata/simple.yml|pkg/config/testdata/simple_win.yml|pkg/connection/connection.go|pkg/quickbooks/client.go|pkg/quickbooks/config.go|docs/ingestion/media/mixpanel.png|docs/ingestion/mixpanel.md|pkg/config/manager_test.go|pkg/mixpanel/client.go|pkg/mixpanel/config.go|pkg/python/uv.go|docs/ingestion/media/quickbook_ingestion.png|cmd/run.go

---

## 🔧 Code Patches (Full Diffs)

@@ -207,6 +207,7 @@ export default withMermaid({
                             {text: "Personio", link: "/ingestion/personio"},
                             {text: "PhantomBuster", link: "/ingestion/phantombuster"},
                             {text: "Pipedrive", link: "/ingestion/pipedrive"},
+                            {text: "QuickBooks", link: "/ingestion/quickbooks"},
                             {text: "Salesforce", link: "/ingestion/salesforce"},
                             {text: "SAP HANA", link: "/ingestion/sap_hana"},
                             {text: "S3", link: "/ingestion/s3"},
---FILE---
@@ -0,0 +1,48 @@
+# QuickBooks
+[QuickBooks](https://quickbooks.intuit.com/) is an accounting software package developed by Intuit.
+
+Bruin supports QuickBooks as a source for [Ingestr assets](/assets/ingestr), so you can ingest data from QuickBooks into your data warehouse.
+
+To connect to QuickBooks you must add a configuration item to the `.bruin.yml` file and the asset file. You will need `company_id`, `client_id`, `client_secret` and `refresh_token`.
+
+Follow the steps below to correctly set up QuickBooks as a data source and run ingestion.
+
+### Step 1: Add a connection to .bruin.yml file
+Add the connection configuration to the connections section of `.bruin.yml`:
+
+```yaml
+connections:
+  quickbooks:
+    - name: "quickbooks"
+      company_id: "123456"
+      client_id: "cid"
+      client_secret: "csecret"
+      refresh_token: "rtoken"
+```
+
+### Step 2: Create an asset file for data ingestion
+Create an [asset configuration](/assets/ingestr#asset-structure) file to define the data flow:
+
+```yaml
+name: public.quickbooks_customers
+type: ingestr
+
+parameters:
+  source_connection: quickbooks
+  source_table: 'customers'
+
+  destination: postgres
+```
+
+- `source_connection`: name of the QuickBooks connection defined in `.bruin.yml`.
+- `source_table`: QuickBooks table to ingest. Available tables are listed in the [Ingestr documentation](https://github.com/bruin-data/ingestr/blob/main/docs/supported-sources/quickbooks.md#tables).
+- `destination`: name of the destination connection.
+
+### Step 3: [Run](/commands/run) asset to ingest data
+```
+bruin run assets/quickbooks_asset.yml
+```
+
+Executing this command ingests data from QuickBooks into your Postgres database.
+
+<img alt="quickbooks" src="./media/quickbook_ingestion.png">
---FILE---
@@ -517,6 +517,12 @@
           },
           "type": "array"
         },
+        "quickbooks": {
+          "items": {
+            "$ref": "#/$defs/QuickBooksConnection"
+          },
+          "type": "array"
+        },
         "emr_serverless": {
           "items": {
             "$ref": "#/$defs/EMRServerlessConnection"
@@ -1352,6 +1358,34 @@
         "api_token"
       ]
     },
+    "QuickBooksConnection": {
+      "properties": {
+        "name": {
+          "type": "string"
+        },
+        "company_id": {
+          "type": "string"
+        },
+        "client_id": {
+          "type": "string"
+        },
+        "client_secret": {
+          "type": "string"
+        },
+        "refresh_token": {
+          "type": "string"
+        },
+        "environment": {
+          "type": "string"
+        },
+        "minor_version": {
+          "type": "string"
+        }
+      },
+      "additionalProperties": false,
+      "type": "object",
+      "required": ["name", "company_id", "client_id", "client_secret", "refresh_token"]
+    },
     "PostgresConnection": {
       "properties": {
         "name": {
---FILE---
@@ -637,6 +637,20 @@ func (c PipedriveConnection) GetName() string {
 	return c.Name
 }
 
+type QuickBooksConnection struct {
+	Name         string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
+	CompanyID    string `yaml:"company_id,omitempty" json:"company_id" mapstructure:"company_id"`
+	ClientID     string `yaml:"client_id,omitempty" json:"client_id" mapstructure:"client_id"`
+	ClientSecret string `yaml:"client_secret,omitempty" json:"client_secret" mapstructure:"client_secret"`
+	RefreshToken string `yaml:"refresh_token,omitempty" json:"refresh_token" mapstructure:"refresh_token"`
+	Environment  string `yaml:"environment,omitempty" json:"environment" mapstructure:"environment"`
+	MinorVersion string `yaml:"minor_version,omitempty" json:"minor_version" mapstructure:"minor_version"`
+}
+
+func (c QuickBooksConnection) GetName() string {
+	return c.Name
+}
+
 type EMRServerlessConnection struct {
 	Name          string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	AccessKey     string `yaml:"access_key" json:"access_key" mapstructure:"access_key"`
---FILE---
@@ -66,6 +66,7 @@ type Connections struct {
 	Personio            []PersonioConnection            `yaml:"personio,omitempty" json:"personio,omitempty" mapstructure:"personio"`
 	Kinesis             []KinesisConnection             `yaml:"kinesis,omitempty" json:"kinesis,omitempty" mapstructure:"kinesis"`
 	Pipedrive           []PipedriveConnection           `yaml:"pipedrive,omitempty" json:"pipedrive,omitempty" mapstructure:"pipedrive"`
+	QuickBooks          []QuickBooksConnection          `yaml:"quickbooks,omitempty" json:"quickbooks,omitempty" mapstructure:"quickbooks"`
 	EMRServerless       []EMRServerlessConnection       `yaml:"emr_serverless,omitempty" json:"emr_serverless,omitempty" mapstructure:"emr_serverless"`
 	GoogleAnalytics     []GoogleAnalyticsConnection     `yaml:"googleanalytics,omitempty" json:"googleanalytics,omitempty" mapstructure:"googleanalytics"`
 	AppLovin            []AppLovinConnection            `yaml:"applovin,omitempty" json:"applovin,omitempty" mapstructure:"applovin"`
@@ -724,6 +725,13 @@ func (c *Config) AddConnection(environmentName, name, connType string, creds map
 		}
 		conn.Name = name
 		env.Connections.Pipedrive = append(env.Connections.Pipedrive, conn)
+	case "quickbooks":
+		var conn QuickBooksConnection
+		if err := mapstructure.Decode(creds, &conn); err != nil {
+			return fmt.Errorf("failed to decode credentials: %w", err)
+		}
+		conn.Name = name
+		env.Connections.QuickBooks = append(env.Connections.QuickBooks, conn)
 	case "emr_serverless":
 		var conn EMRServerlessConnection
 		if err := mapstructure.Decode(creds, &conn); err != nil {
@@ -948,6 +956,8 @@ func (c *Config) DeleteConnection(environmentName, connectionName string) error
 		env.Connections.Kinesis = removeConnection(env.Connections.Kinesis, connectionName)
 	case "pipedrive":
 		env.Connections.Pipedrive = removeConnection(env.Connections.Pipedrive, connectionName)
+	case "quickbooks":
+		env.Connections.QuickBooks = removeConnection(env.Connections.QuickBooks, connectionName)
 	case "emr_serverless":
 		env.Connections.EMRServerless = removeConnection(env.Connections.EMRServerless, connectionName)
 	case "googleanalytics":
---FILE---
@@ -242,6 +242,12 @@ environments:
       pipedrive:
         - name: "pipedrive-1"
           api_token: "token-123"
+      quickbooks:
+        - name: "quickbooks-1"
+          company_id: "123456"
+          client_id: "cid"
+          client_secret: "csecret"
+          refresh_token: "rtoken"
       emr_serverless:
         - name: emr_serverless-test
           access_key: AKIAEXAMPLE
---FILE---
@@ -243,6 +243,12 @@ environments:
       pipedrive:
         - name: "pipedrive-1"
           api_token: "token-123"
+      quickbooks:
+        - name: "quickbooks-1"
+          company_id: "123456"
+          client_id: "cid"
+          client_secret: "csecret"
+          refresh_token: "rtoken"
       emr_serverless:
         - name: emr_serverless-test
           access_key: AKIAEXAMPLE
---FILE---
@@ -52,6 +52,7 @@ import (
 	"github.com/bruin-data/bruin/pkg/phantombuster"
 	"github.com/bruin-data/bruin/pkg/pipedrive"
 	"github.com/bruin-data/bruin/pkg/postgres"
+	"github.com/bruin-data/bruin/pkg/quickbooks"
 	"github.com/bruin-data/bruin/pkg/s3"
 	"github.com/bruin-data/bruin/pkg/salesforce"
 	"github.com/bruin-data/bruin/pkg/sftp"
@@ -109,6 +110,7 @@ type Manager struct {
 	Personio        map[string]*personio.Client
 	Kinesis         map[string]*kinesis.Client
 	Pipedrive       map[string]*pipedrive.Client
+	QuickBooks      map[string]*quickbooks.Client
 	Frankfurter     map[string]*frankfurter.Client
 	EMRSeverless    map[string]*emr_serverless.Client
 	GoogleAnalytics map[string]*googleanalytics.Client
@@ -364,6 +366,12 @@ func (m *Manager) GetConnection(name string) (interface{}, error) {
 	}
 	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.Pipedrive))...)
 
+	connQuickBooks, err := m.GetQuickBooksConnectionWithoutDefault(name)
+	if err == nil {
+		return connQuickBooks, nil
+	}
+	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.QuickBooks))...)
+
 	connEMRServerless, err := m.GetEMRServerlessConnectionWithoutDefault(name)
 	if err == nil {
 		return connEMRServerless, nil
@@ -1364,6 +1372,25 @@ func (m *Manager) GetPipedriveConnectionWithoutDefault(name string) (*pipedrive.
 	return db, nil
 }
 
+func (m *Manager) GetQuickBooksConnection(name string) (*quickbooks.Client, error) {
+	db, err := m.GetQuickBooksConnectionWithoutDefault(name)
+	if err == nil {
+		return db, nil
+	}
+	return m.GetQuickBooksConnectionWithoutDefault("quickbooks-default")
+}
+
+func (m *Manager) GetQuickBooksConnectionWithoutDefault(name string) (*quickbooks.Client, error) {
+	if m.QuickBooks == nil {
+		return nil, errors.New("no quickbooks connections found")
+	}
+	db, ok := m.QuickBooks[name]
+	if !ok {
+		return nil, errors.Errorf("quickbooks connection not found for '%s'", name)
+	}
+	return db, nil
+}
+
 func (m *Manager) GetEMRServerlessConnection(name string) (*emr_serverless.Client, error) {
 	db, err := m.GetEMRServerlessConnectionWithoutDefault(name)
 	if err == nil {
@@ -2649,6 +2676,30 @@ func (m *Manager) AddPipedriveConnectionFromConfig(connection *config.PipedriveC
 	return nil
 }
 
+func (m *Manager) AddQuickBooksConnectionFromConfig(connection *config.QuickBooksConnection) error {
+	m.mutex.Lock()
+	if m.QuickBooks == nil {
+		m.QuickBooks = make(map[string]*quickbooks.Client)
+	}
+	m.mutex.Unlock()
+
+	client, err := quickbooks.NewClient(quickbooks.Config{
+		CompanyID:    connection.CompanyID,
+		ClientID:     connection.ClientID,
+		ClientSecret: connection.ClientSecret,
+		RefreshToken: connection.RefreshToken,
+		Environment:  connection.Environment,
+		MinorVersion: connection.MinorVersion,
+	})
+	if err != nil {
+		return err
+	}
+	m.mutex.Lock()
+	defer m.mutex.Unlock()
+	m.QuickBooks[connection.Name] = client
+	return nil
+}
+
 func (m *Manager) AddGoogleAnalyticsConnectionFromConfig(connection *config.GoogleAnalyticsConnection) error {
 	m.mutex.Lock()
 	if m.GoogleAnalytics == nil {
@@ -2968,6 +3019,7 @@ func NewManagerFromConfig(cm *config.Config) (*Manager, []error) {
 	processConnections(cm.SelectedEnvironment.Connections.ApplovinMax, connectionManager.AddApplovinMaxConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Kinesis, connectionManager.AddKinesisConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Pipedrive, connectionManager.AddPipedriveConnectionFromConfig, &wg, &errList, &mu)
+	processConnections(cm.SelectedEnvironment.Connections.QuickBooks, connectionManager.AddQuickBooksConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.EMRServerless, connectionManager.AddEMRServerlessConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.GoogleAnalytics, connectionManager.AddGoogleAnalyticsConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.AppLovin, connectionManager.AddAppLovinConnectionFromConfig, &wg, &errList, &mu)
---FILE---
@@ -0,0 +1,16 @@
+package quickbooks
+
+// Client provides access to QuickBooks via ingestr.
+type Client struct {
+	config Config
+}
+
+// NewClient initializes a QuickBooks client with given configuration.
+func NewClient(c Config) (*Client, error) {
+	return &Client{config: c}, nil
+}
+
+// GetIngestrURI returns the ingestr URI for the client.
+func (c *Client) GetIngestrURI() (string, error) {
+	return c.config.GetIngestrURI(), nil
+}
---FILE---
@@ -0,0 +1,26 @@
+package quickbooks
+
+import "fmt"
+
+// Config holds credentials for QuickBooks connection.
+type Config struct {
+	CompanyID    string `yaml:"company_id" json:"company_id" mapstructure:"company_id"`
+	ClientID     string `yaml:"client_id" json:"client_id" mapstructure:"client_id"`
+	ClientSecret string `yaml:"client_secret" json:"client_secret" mapstructure:"client_secret"`
+	RefreshToken string `yaml:"refresh_token" json:"refresh_token" mapstructure:"refresh_token"`
+	Environment  string `yaml:"environment,omitempty" json:"environment,omitempty" mapstructure:"environment"`
+	MinorVersion string `yaml:"minor_version,omitempty" json:"minor_version,omitempty" mapstructure:"minor_version"`
+}
+
+// GetIngestrURI builds an ingestr URI for QuickBooks.
+func (c *Config) GetIngestrURI() string {
+	uri := fmt.Sprintf("quickbooks://?company_id=%s&client_id=%s&client_secret=%s&refresh_token=%s",
+		c.CompanyID, c.ClientID, c.ClientSecret, c.RefreshToken)
+	if c.Environment != "" {
+		uri += "&environment=" + c.Environment
+	}
+	if c.MinorVersion != "" {
+		uri += "&minor_version=" + c.MinorVersion
+	}
+	return uri
+}
---FILE---
@@ -201,6 +201,7 @@ export default withMermaid({
                             {text: "Kinesis", link: "/ingestion/kinesis.md"},
                             {text: "Klaviyo", link: "/ingestion/klaviyo.md"},
                             {text: "LinkedIn Ads", link: "/ingestion/linkedinads.md"},
+                            {text: "Mixpanel", link: "/ingestion/mixpanel"},
                             {text: "MongoDB", link: "/ingestion/mongo"},
                             {text: "MySQL", link: "/ingestion/mysql"},
                             {text: "Notion", link: "/ingestion/notion"},
---FILE---
@@ -0,0 +1,49 @@
+# Mixpanel
+[Mixpanel](https://mixpanel.com/) is an analytics service used for tracking user interactions with web and mobile applications.
+
+Bruin supports Mixpanel as a source for [Ingestr assets](/assets/ingestr). You can ingest data from Mixpanel into your data platform.
+
+To set up a Mixpanel connection, add a configuration item in the `.bruin.yml` file and in your asset file. The configuration requires `username`, `password`, `project_id` and optionally `server` (defaults to `eu`).
+
+Follow these steps to set up Mixpanel and run ingestion.
+
+### Step 1: Add a connection to the .bruin.yml file
+```yaml
+connections:
+  mixpanel:
+    - name: "mixpanel"
+      username: "service-account-username"
+      password: "service-account-secret"
+      project_id: "12345"
+      server: "eu"
+```
+- `username`: Mixpanel service account username.
+- `password`: Secret associated with the service account.
+- `project_id`: The numeric project ID.
+- `server`: (Optional) Server region (`us`, `eu`, or `in`). Defaults to `eu`.
+
+### Step 2: Create an asset file for data ingestion
+Create an [asset configuration](/assets/ingestr#asset-structure) file (e.g., `mixpanel_ingestion.yml`) inside the assets folder with the following content:
+```yaml
+name: public.mixpanel
+type: ingestr
+
+parameters:
+  source_connection: mixpanel
+  source_table: 'events'
+
+  destination: postgres
+```
+- `name`: The name of the asset.
+- `type`: Always `ingestr` for Mixpanel.
+- `source_connection`: The Mixpanel connection name defined in `.bruin.yml`.
+- `source_table`: Name of the Mixpanel table to ingest.
+- `destination`: The destination connection name.
+
+### Step 3: [Run](/commands/run) asset to ingest data
+```
+bruin run assets/mixpanel_ingestion.yml
+```
+Running this command ingests data from Mixpanel into your Postgres database.
+
+<img alt="Mixpanel" src="./media/mixpanel.png">
---FILE---
@@ -520,6 +520,12 @@
         "quickbooks": {
           "items": {
             "$ref": "#/$defs/QuickBooksConnection"
+        },
+        "type": "array"
+      },
+        "mixpanel": {
+          "items": {
+            "$ref": "#/$defs/MixpanelConnection"
           },
           "type": "array"
         },
@@ -1386,6 +1392,18 @@
       "type": "object",
       "required": ["name", "company_id", "client_id", "client_secret", "refresh_token"]
     },
+    "MixpanelConnection": {
+      "properties": {
+        "name": {"type": "string"},
+        "username": {"type": "string"},
+        "password": {"type": "string"},
+        "project_id": {"type": "string"},
+        "server": {"type": "string"}
+      },
+      "additionalProperties": false,
+      "type": "object",
+      "required": ["name", "username", "password", "project_id"]
+    },
     "PostgresConnection": {
       "properties": {
         "name": {
---FILE---
@@ -637,6 +637,18 @@ func (c PipedriveConnection) GetName() string {
 	return c.Name
 }
 
+type MixpanelConnection struct {
+	Name      string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
+	Username  string `yaml:"username,omitempty" json:"username" mapstructure:"username"`
+	Password  string `yaml:"password,omitempty" json:"password" mapstructure:"password"`
+	ProjectID string `yaml:"project_id,omitempty" json:"project_id" mapstructure:"project_id"`
+	Server    string `yaml:"server,omitempty" json:"server,omitempty" mapstructure:"server"`
+}
+
+func (c MixpanelConnection) GetName() string {
+	return c.Name
+}
+
 type QuickBooksConnection struct {
 	Name         string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	CompanyID    string `yaml:"company_id,omitempty" json:"company_id" mapstructure:"company_id"`
---FILE---
@@ -66,6 +66,7 @@ type Connections struct {
 	Personio            []PersonioConnection            `yaml:"personio,omitempty" json:"personio,omitempty" mapstructure:"personio"`
 	Kinesis             []KinesisConnection             `yaml:"kinesis,omitempty" json:"kinesis,omitempty" mapstructure:"kinesis"`
 	Pipedrive           []PipedriveConnection           `yaml:"pipedrive,omitempty" json:"pipedrive,omitempty" mapstructure:"pipedrive"`
+	Mixpanel            []MixpanelConnection            `yaml:"mixpanel,omitempty" json:"mixpanel,omitempty" mapstructure:"mixpanel"`
 	QuickBooks          []QuickBooksConnection          `yaml:"quickbooks,omitempty" json:"quickbooks,omitempty" mapstructure:"quickbooks"`
 	EMRServerless       []EMRServerlessConnection       `yaml:"emr_serverless,omitempty" json:"emr_serverless,omitempty" mapstructure:"emr_serverless"`
 	GoogleAnalytics     []GoogleAnalyticsConnection     `yaml:"googleanalytics,omitempty" json:"googleanalytics,omitempty" mapstructure:"googleanalytics"`
@@ -725,6 +726,13 @@ func (c *Config) AddConnection(environmentName, name, connType string, creds map
 		}
 		conn.Name = name
 		env.Connections.Pipedrive = append(env.Connections.Pipedrive, conn)
+	case "mixpanel":
+		var conn MixpanelConnection
+		if err := mapstructure.Decode(creds, &conn); err != nil {
+			return fmt.Errorf("failed to decode credentials: %w", err)
+		}
+		conn.Name = name
+		env.Connections.Mixpanel = append(env.Connections.Mixpanel, conn)
 	case "quickbooks":
 		var conn QuickBooksConnection
 		if err := mapstructure.Decode(creds, &conn); err != nil {
@@ -956,6 +964,8 @@ func (c *Config) DeleteConnection(environmentName, connectionName string) error
 		env.Connections.Kinesis = removeConnection(env.Connections.Kinesis, connectionName)
 	case "pipedrive":
 		env.Connections.Pipedrive = removeConnection(env.Connections.Pipedrive, connectionName)
+	case "mixpanel":
+		env.Connections.Mixpanel = removeConnection(env.Connections.Mixpanel, connectionName)
 	case "quickbooks":
 		env.Connections.QuickBooks = removeConnection(env.Connections.QuickBooks, connectionName)
 	case "emr_serverless":
---FILE---
@@ -387,6 +387,15 @@ func TestLoadFromFile(t *testing.T) {
 					APIToken: "token-123",
 				},
 			},
+			Mixpanel: []MixpanelConnection{
+				{
+					Name:      "mixpanel-1",
+					Username:  "user-123",
+					Password:  "secret-123",
+					ProjectID: "12345",
+					Server:    "eu",
+				},
+			},
 			EMRServerless: []EMRServerlessConnection{
 				{
 					Name:          "emr_serverless-test",
---FILE---
@@ -242,6 +242,12 @@ environments:
       pipedrive:
         - name: "pipedrive-1"
           api_token: "token-123"
+      mixpanel:
+        - name: "mixpanel-1"
+          username: "user-123"
+          password: "secret-123"
+          project_id: "12345"
+          server: "eu"
       quickbooks:
         - name: "quickbooks-1"
           company_id: "123456"
---FILE---
@@ -243,6 +243,12 @@ environments:
       pipedrive:
         - name: "pipedrive-1"
           api_token: "token-123"
+      mixpanel:
+        - name: "mixpanel-1"
+          username: "user-123"
+          password: "secret-123"
+          project_id: "12345"
+          server: "eu"
       quickbooks:
         - name: "quickbooks-1"
           company_id: "123456"
---FILE---
@@ -43,6 +43,7 @@ import (
 	"github.com/bruin-data/bruin/pkg/kinesis"
 	"github.com/bruin-data/bruin/pkg/klaviyo"
 	"github.com/bruin-data/bruin/pkg/linkedinads"
+	"github.com/bruin-data/bruin/pkg/mixpanel"
 	"github.com/bruin-data/bruin/pkg/mongo"
 	"github.com/bruin-data/bruin/pkg/mssql"
 	"github.com/bruin-data/bruin/pkg/mysql"
@@ -110,6 +111,7 @@ type Manager struct {
 	Personio        map[string]*personio.Client
 	Kinesis         map[string]*kinesis.Client
 	Pipedrive       map[string]*pipedrive.Client
+	Mixpanel        map[string]*mixpanel.Client
 	QuickBooks      map[string]*quickbooks.Client
 	Frankfurter     map[string]*frankfurter.Client
 	EMRSeverless    map[string]*emr_serverless.Client
@@ -366,6 +368,12 @@ func (m *Manager) GetConnection(name string) (interface{}, error) {
 	}
 	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.Pipedrive))...)
 
+	connMixpanel, err := m.GetMixpanelConnectionWithoutDefault(name)
+	if err == nil {
+		return connMixpanel, nil
+	}
+	availableConnectionNames = append(availableConnectionNames, slices.Collect(maps.Keys(m.Mixpanel))...)
+
 	connQuickBooks, err := m.GetQuickBooksConnectionWithoutDefault(name)
 	if err == nil {
 		return connQuickBooks, nil
@@ -1372,6 +1380,25 @@ func (m *Manager) GetPipedriveConnectionWithoutDefault(name string) (*pipedrive.
 	return db, nil
 }
 
+func (m *Manager) GetMixpanelConnection(name string) (*mixpanel.Client, error) {
+	db, err := m.GetMixpanelConnectionWithoutDefault(name)
+	if err == nil {
+		return db, nil
+	}
+	return m.GetMixpanelConnectionWithoutDefault("mixpanel-default")
+}
+
+func (m *Manager) GetMixpanelConnectionWithoutDefault(name string) (*mixpanel.Client, error) {
+	if m.Mixpanel == nil {
+		return nil, errors.New("no mixpanel connections found")
+	}
+	db, ok := m.Mixpanel[name]
+	if !ok {
+		return nil, errors.Errorf("mixpanel connection not found for '%s'", name)
+	}
+	return db, nil
+}
+
 func (m *Manager) GetQuickBooksConnection(name string) (*quickbooks.Client, error) {
 	db, err := m.GetQuickBooksConnectionWithoutDefault(name)
 	if err == nil {
@@ -2700,6 +2727,28 @@ func (m *Manager) AddQuickBooksConnectionFromConfig(connection *config.QuickBook
 	return nil
 }
 
+func (m *Manager) AddMixpanelConnectionFromConfig(connection *config.MixpanelConnection) error {
+	m.mutex.Lock()
+	if m.Mixpanel == nil {
+		m.Mixpanel = make(map[string]*mixpanel.Client)
+	}
+	m.mutex.Unlock()
+
+	client, err := mixpanel.NewClient(mixpanel.Config{
+		Username:  connection.Username,
+		Password:  connection.Password,
+		ProjectID: connection.ProjectID,
+		Server:    connection.Server,
+	})
+	if err != nil {
+		return err
+	}
+	m.mutex.Lock()
+	defer m.mutex.Unlock()
+	m.Mixpanel[connection.Name] = client
+	return nil
+}
+
 func (m *Manager) AddGoogleAnalyticsConnectionFromConfig(connection *config.GoogleAnalyticsConnection) error {
 	m.mutex.Lock()
 	if m.GoogleAnalytics == nil {
@@ -3019,6 +3068,7 @@ func NewManagerFromConfig(cm *config.Config) (*Manager, []error) {
 	processConnections(cm.SelectedEnvironment.Connections.ApplovinMax, connectionManager.AddApplovinMaxConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Kinesis, connectionManager.AddKinesisConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Pipedrive, connectionManager.AddPipedriveConnectionFromConfig, &wg, &errList, &mu)
+	processConnections(cm.SelectedEnvironment.Connections.Mixpanel, connectionManager.AddMixpanelConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.QuickBooks, connectionManager.AddQuickBooksConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.EMRServerless, connectionManager.AddEMRServerlessConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.GoogleAnalytics, connectionManager.AddGoogleAnalyticsConnectionFromConfig, &wg, &errList, &mu)
---FILE---
@@ -0,0 +1,13 @@
+package mixpanel
+
+type Client struct {
+	config Config
+}
+
+func (c *Client) GetIngestrURI() (string, error) {
+	return c.config.GetIngestrURI(), nil
+}
+
+func NewClient(c Config) (*Client, error) {
+	return &Client{c}, nil
+}
---FILE---
@@ -0,0 +1,30 @@
+package mixpanel
+
+import (
+	"net/url"
+	"strings"
+)
+
+// Config describes credentials for Mixpanel connection.
+type Config struct {
+	Username  string `yaml:"username" json:"username" mapstructure:"username"`
+	Password  string `yaml:"password" json:"password" mapstructure:"password"`
+	ProjectID string `yaml:"project_id" json:"project_id" mapstructure:"project_id"`
+	Server    string `yaml:"server,omitempty" json:"server,omitempty" mapstructure:"server"`
+}
+
+// GetIngestrURI builds the Mixpanel ingestr URI.
+func (c *Config) GetIngestrURI() string {
+	params := url.Values{}
+	params.Set("username", c.Username)
+	params.Set("password", c.Password)
+	params.Set("project_id", c.ProjectID)
+
+	server := strings.TrimSpace(c.Server)
+	if server == "" {
+		server = "eu"
+	}
+	params.Set("server", server)
+
+	return "mixpanel://?" + params.Encode()
+}
---FILE---
@@ -34,7 +34,7 @@ var AvailablePythonVersions = map[string]bool{
 const (
 	UvVersion               = "0.6.16"
 	pythonVersionForIngestr = "3.11"
-	ingestrVersion          = "0.13.56"
+	ingestrVersion          = "0.13.58"
 )
 
 // UvChecker handles checking and installing the uv package manager.
---FILE---
@@ -655,8 +655,8 @@ type QuickBooksConnection struct {
 	ClientID     string `yaml:"client_id,omitempty" json:"client_id" mapstructure:"client_id"`
 	ClientSecret string `yaml:"client_secret,omitempty" json:"client_secret" mapstructure:"client_secret"`
 	RefreshToken string `yaml:"refresh_token,omitempty" json:"refresh_token" mapstructure:"refresh_token"`
-	Environment  string `yaml:"environment,omitempty" json:"environment" mapstructure:"environment"`
-	MinorVersion string `yaml:"minor_version,omitempty" json:"minor_version" mapstructure:"minor_version"`
+	Environment  string `yaml:"environment,omitempty" json:"environment,omitempty" mapstructure:"environment"`
+	MinorVersion string `yaml:"minor_version,omitempty" json:"minor_version,omitempty" mapstructure:"minor_version"`
 }
 
 func (c QuickBooksConnection) GetName() string {
---FILE---
@@ -387,6 +387,15 @@ func TestLoadFromFile(t *testing.T) {
 					APIToken: "token-123",
 				},
 			},
+			QuickBooks: []QuickBooksConnection{
+				{
+					Name:         "quickbooks-1",
+					CompanyID:    "123456",
+					ClientID:     "cid",
+					ClientSecret: "csecret",
+					RefreshToken: "rtoken",
+				},
+			},
 			Mixpanel: []MixpanelConnection{
 				{
 					Name:      "mixpanel-1",
---FILE---
@@ -18,8 +18,15 @@ connections:
       client_id: "cid"
       client_secret: "csecret"
       refresh_token: "rtoken"
+      environment: production
 ```
 
+- `company_id`: The QuickBooks company (realm) id.
+- `client_id`: OAuth client id from your Intuit application.
+- `client_secret`: OAuth client secret.
+- `refresh_token`: OAuth refresh token used to obtain access tokens.
+- `environment`: Optional environment name, either production or sandbox. Defaults to production.
+
 ### Step 2: Create an asset file for data ingestion
 Create an [asset configuration](/assets/ingestr#asset-structure) file to define the data flow:
 
---FILE---
@@ -423,8 +423,9 @@ func Run(isDebug *bool) *cli.Command {
 				return nil
 			}
 			sendTelemetry(s, c)
+			infoPrinter.Printf("\nStart date: %s\n", startDate.Format(time.RFC3339))
+			infoPrinter.Printf("End date:   %s\n", endDate.Format(time.RFC3339))
 			infoPrinter.Printf("\n%s\n", executionStartLog)
-			infoPrinter.Println()
 			if runConfig.SensorMode != "" {
 				if !(runConfig.SensorMode == "skip" || runConfig.SensorMode == "once" || runConfig.SensorMode == "wait") {
 					errorPrinter.Printf("invalid value for '--mode' flag: '%s', valid options are --skip ,--once, --wait", runConfig.SensorMode)
---FILE---
@@ -1,6 +1,8 @@
 package quickbooks
 
-import "fmt"
+import (
+	"net/url"
+)
 
 // Config holds credentials for QuickBooks connection.
 type Config struct {
@@ -14,13 +16,17 @@ type Config struct {
 
 // GetIngestrURI builds an ingestr URI for QuickBooks.
 func (c *Config) GetIngestrURI() string {
-	uri := fmt.Sprintf("quickbooks://?company_id=%s&client_id=%s&client_secret=%s&refresh_token=%s",
-		c.CompanyID, c.ClientID, c.ClientSecret, c.RefreshToken)
+	u := url.Values{}
+	u.Set("company_id", c.CompanyID)
+	u.Set("client_id", c.ClientID)
+	u.Set("client_secret", c.ClientSecret)
+	u.Set("refresh_token", c.RefreshToken)
+
 	if c.Environment != "" {
-		uri += "&environment=" + c.Environment
+		u.Set("environment", c.Environment)
 	}
 	if c.MinorVersion != "" {
-		uri += "&minor_version=" + c.MinorVersion
+		u.Set("minor_version", c.MinorVersion)
 	}
-	return uri
+	return "quickbooks://?" + u.Encode()
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title only mentions QuickBooks feature, but code changes also add Mixpanel connection support, and the description is completely empty.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title understates scope by only mentioning QuickBooks when the PR also implements Mixpanel integration, and the description body is blank, providing no context for the substantial changes.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** PR title mentions only "feat/quickbooks" but the code changes implement both QuickBooks and Mixpanel connection features across 18 files with 450 lines added. The description body is completely empty, missing important context about both features. The title accurately describes part of the changes but omits the Mixpanel feature entirely.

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

PR title only mentions "feat/quickbooks" but the code changes include both QuickBooks and Mixpanel connection implementations. The PR adds Mixpanel client, config, manager methods, documentation, and schema definitions alongside QuickBooks, yet the title omits this significant feature entirely. Additionally, the description body is completely empty.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
