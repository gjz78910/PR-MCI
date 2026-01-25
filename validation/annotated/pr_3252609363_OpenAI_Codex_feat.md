# PR Annotation: 3252609363

## 📊 PR Metadata

- **PR ID:** 3252609363
- **PR Number:** #928
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bruin-data/bruin/pull/928

## 📈 Code Change Statistics

- **Files Changed:** 22
  - Source files: 12
  - Test files: 0
  - Doc files: 3
  - Config files: 7
- **Lines:** +537 / -24 (total churn: 561)
- **File types:** .go:14|.yml:2|.json:1|.mjs:1|.md:1

---

## 📝 PR Title

```
feat: add InfluxDB connection
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

pkg/config/connections.go|pkg/config/manager.go|pkg/connection/connection.go|pkg/influxdb/client.go|pkg/influxdb/config.go|pkg/influxdb/config_test.go|pkg/python/uv.go|integration-tests/expected_connections_schema.json|pkg/config/manager_test.go|pkg/config/testdata/simple.yml|pkg/config/testdata/simple_win.yml|docs/.vitepress/config.mjs|docs/ingestion/influxdb.md|docs/ingestion/media/influxdb_ingestion.png|.gitignore|pkg/secrets/vault.go|pkg/secrets/vault_test.go|pkg/tableau/client.go|integration-tests/integration-test.go|integration-tests/test-pipelines/happy-path/assets/happy.py|pkg/connection/connection_test.go|pkg/python/operator.go

---

## 🔧 Code Patches (Full Diffs)

@@ -886,6 +886,20 @@ func (c ISOCPulseConnection) GetName() string {
 	return c.Name
 }
 
+type InfluxDBConnection struct {
+	Name   string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
+	Host   string `yaml:"host,omitempty" json:"host" mapstructure:"host"`
+	Port   int    `yaml:"port,omitempty" json:"port" mapstructure:"port"`
+	Token  string `yaml:"token,omitempty" json:"token" mapstructure:"token"`
+	Org    string `yaml:"org,omitempty" json:"org" mapstructure:"org"`
+	Bucket string `yaml:"bucket,omitempty" json:"bucket" mapstructure:"bucket"`
+	Secure string `yaml:"secure,omitempty" json:"secure" mapstructure:"secure" default:"true"`
+}
+
+func (c InfluxDBConnection) GetName() string {
+	return c.Name
+}
+
 type TableauConnection struct {
 	Name                      string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	Host                      string `yaml:"host,omitempty" json:"host" mapstructure:"host"`
---FILE---
@@ -89,6 +89,7 @@ type Connections struct {
 	Attio               []AttioConnection               `yaml:"attio,omitempty" json:"attio,omitempty" mapstructure:"attio"`
 	Sftp                []SFTPConnection                `yaml:"sftp,omitempty" json:"sftp,omitempty" mapstructure:"sftp"`
 	ISOCPulse           []ISOCPulseConnection           `yaml:"isoc_pulse,omitempty" json:"isoc_pulse,omitempty" mapstructure:"isoc_pulse"`
+	InfluxDB            []InfluxDBConnection            `yaml:"influxdb,omitempty" json:"influxdb,omitempty" mapstructure:"influxdb"`
 	Tableau             []TableauConnection             `yaml:"tableau,omitempty" json:"tableau,omitempty" mapstructure:"tableau"`
 	byKey               map[string]any
 	typeNameMap         map[string]string
@@ -882,6 +883,13 @@ func (c *Config) AddConnection(environmentName, name, connType string, creds map
 		}
 		conn.Name = name
 		env.Connections.ISOCPulse = append(env.Connections.ISOCPulse, conn)
+	case "influxdb":
+		var conn InfluxDBConnection
+		if err := mapstructure.Decode(creds, &conn); err != nil {
+			return fmt.Errorf("failed to decode credentials: %w", err)
+		}
+		conn.Name = name
+		env.Connections.InfluxDB = append(env.Connections.InfluxDB, conn)
 	case "tableau":
 		var conn TableauConnection
 		if err := mapstructure.Decode(creds, &conn); err != nil {
@@ -1052,6 +1060,8 @@ func (c *Config) DeleteConnection(environmentName, connectionName string) error
 		env.Connections.Sftp = removeConnection(env.Connections.Sftp, connectionName)
 	case "isoc_pulse":
 		env.Connections.ISOCPulse = removeConnection(env.Connections.ISOCPulse, connectionName)
+	case "influxdb":
+		env.Connections.InfluxDB = removeConnection(env.Connections.InfluxDB, connectionName)
 	case "tableau":
 		env.Connections.Tableau = removeConnection(env.Connections.Tableau, connectionName)
 	default:
---FILE---
@@ -38,6 +38,7 @@ import (
 	"github.com/bruin-data/bruin/pkg/gsheets"
 	"github.com/bruin-data/bruin/pkg/hana"
 	"github.com/bruin-data/bruin/pkg/hubspot"
+	"github.com/bruin-data/bruin/pkg/influxdb"
 	"github.com/bruin-data/bruin/pkg/isocpulse"
 	"github.com/bruin-data/bruin/pkg/kafka"
 	"github.com/bruin-data/bruin/pkg/kinesis"
@@ -139,6 +140,7 @@ type Manager struct {
 	Attio                map[string]*attio.Client
 	Sftp                 map[string]*sftp.Client
 	ISOCPulse            map[string]*isocpulse.Client
+	InfluxDB             map[string]*influxdb.Client
 	Tableau              map[string]*tableau.Client
 	Generic              map[string]*config.GenericConnection
 	mutex                sync.Mutex
@@ -1422,6 +1424,31 @@ func (m *Manager) AddISOCPulseConnectionFromConfig(connection *config.ISOCPulseC
 	return nil
 }
 
+func (m *Manager) AddInfluxDBConnectionFromConfig(connection *config.InfluxDBConnection) error {
+	m.mutex.Lock()
+	if m.InfluxDB == nil {
+		m.InfluxDB = make(map[string]*influxdb.Client)
+	}
+	m.mutex.Unlock()
+
+	client, err := influxdb.NewClient(influxdb.Config{
+		Host:   connection.Host,
+		Port:   connection.Port,
+		Token:  connection.Token,
+		Org:    connection.Org,
+		Bucket: connection.Bucket,
+		Secure: connection.Secure,
+	})
+	if err != nil {
+		return err
+	}
+	m.mutex.Lock()
+	defer m.mutex.Unlock()
+	m.InfluxDB[connection.Name] = client
+	m.availableConnections[connection.Name] = client
+	return nil
+}
+
 func (m *Manager) AddZoomConnectionFromConfig(connection *config.ZoomConnection) error {
 	m.mutex.Lock()
 	if m.Zoom == nil {
@@ -1863,6 +1890,7 @@ func NewManagerFromConfig(cm *config.Config) (config.ConnectionGetter, []error)
 	processConnections(cm.SelectedEnvironment.Connections.Attio, connectionManager.AddAttioConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Sftp, connectionManager.AddSftpConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.ISOCPulse, connectionManager.AddISOCPulseConnectionFromConfig, &wg, &errList, &mu)
+	processConnections(cm.SelectedEnvironment.Connections.InfluxDB, connectionManager.AddInfluxDBConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Tableau, connectionManager.AddTableauConnectionFromConfig, &wg, &errList, &mu)
 	processConnections(cm.SelectedEnvironment.Connections.Generic, connectionManager.AddGenericConnectionFromConfig, &wg, &errList, &mu)
 	wg.Wait()
---FILE---
@@ -0,0 +1,17 @@
+package influxdb
+
+type Client struct {
+	config Config
+}
+
+type InfluxConfig interface {
+	GetIngestrURI() string
+}
+
+func NewClient(c Config) (*Client, error) {
+	return &Client{config: c}, nil
+}
+
+func (c *Client) GetIngestrURI() (string, error) {
+	return c.config.GetIngestrURI(), nil
+}
---FILE---
@@ -0,0 +1,38 @@
+package influxdb
+
+import (
+	"fmt"
+	"net/url"
+)
+
+type Config struct {
+	Host   string
+	Port   int
+	Token  string
+	Org    string
+	Bucket string
+	Secure string
+}
+
+func (c Config) GetIngestrURI() string {
+	if c.Secure == "" {
+		c.Secure = "true"
+	}
+	u := &url.URL{
+		Scheme: "influxdb",
+		Host:   fmt.Sprintf("%s:%d", c.Host, c.Port),
+	}
+	q := u.Query()
+	if c.Token != "" {
+		q.Set("token", c.Token)
+	}
+	if c.Org != "" {
+		q.Set("org", c.Org)
+	}
+	if c.Bucket != "" {
+		q.Set("bucket", c.Bucket)
+	}
+	q.Set("secure", c.Secure)
+	u.RawQuery = q.Encode()
+	return u.String()
+}
---FILE---
@@ -0,0 +1,19 @@
+package influxdb
+
+import "testing"
+
+func TestConfig_GetIngestrURI(t *testing.T) {
+	t.Parallel()
+	c := Config{
+		Host:   "localhost",
+		Port:   8086,
+		Token:  "my-token",
+		Org:    "my-org",
+		Bucket: "metrics",
+		Secure: "false",
+	}
+	want := "influxdb://localhost:8086?bucket=metrics&org=my-org&secure=false&token=my-token"
+	if got := c.GetIngestrURI(); got != want {
+		t.Errorf("expected %s, got %s", want, got)
+	}
+}
---FILE---
@@ -39,7 +39,7 @@ var AvailablePythonVersions = map[string]bool{
 const (
 	UvVersion               = "0.6.16"
 	pythonVersionForIngestr = "3.11"
-	ingestrVersion          = "0.13.73"
+	ingestrVersion          = "0.13.75"
 	sqlfluffVersion         = "3.4.1"
 )
 
---FILE---
@@ -889,11 +889,11 @@ func (c ISOCPulseConnection) GetName() string {
 type InfluxDBConnection struct {
 	Name   string `yaml:"name,omitempty" json:"name" mapstructure:"name"`
 	Host   string `yaml:"host,omitempty" json:"host" mapstructure:"host"`
-	Port   int    `yaml:"port,omitempty" json:"port" mapstructure:"port"`
+	Port   int    `yaml:"port,omitempty" json:"port,omitempty" mapstructure:"port"`
 	Token  string `yaml:"token,omitempty" json:"token" mapstructure:"token"`
 	Org    string `yaml:"org,omitempty" json:"org" mapstructure:"org"`
 	Bucket string `yaml:"bucket,omitempty" json:"bucket" mapstructure:"bucket"`
-	Secure string `yaml:"secure,omitempty" json:"secure" mapstructure:"secure" default:"true"`
+	Secure string `yaml:"secure,omitempty" json:"secure,omitempty" mapstructure:"secure" default:"true"`
 }
 
 func (c InfluxDBConnection) GetName() string {
---FILE---
@@ -18,9 +18,15 @@ func (c Config) GetIngestrURI() string {
 	if c.Secure == "" {
 		c.Secure = "true"
 	}
+
 	u := &url.URL{
 		Scheme: "influxdb",
-		Host:   fmt.Sprintf("%s:%d", c.Host, c.Port),
+	}
+
+	if c.Port != 0 {
+		u.Host = fmt.Sprintf("%s:%d", c.Host, c.Port)
+	} else {
+		u.Host = c.Host
 	}
 	q := u.Query()
 	if c.Token != "" {
@@ -34,5 +40,6 @@ func (c Config) GetIngestrURI() string {
 	}
 	q.Set("secure", c.Secure)
 	u.RawQuery = q.Encode()
+	fmt.Print(u.String())
 	return u.String()
 }
---FILE---
@@ -395,6 +395,12 @@
           },
           "type": "array"
         },
+        "influxdb": {
+          "items": {
+            "$ref": "#/$defs/InfluxDBConnection"
+          },
+          "type": "array"
+        },
         "appsflyer": {
           "items": {
             "$ref": "#/$defs/AppsflyerConnection"
@@ -1924,6 +1930,40 @@
         "api_key"
       ]
     },
+    "InfluxDBConnection": {
+      "properties": {
+        "name": {
+          "type": "string"
+        },
+        "host": {
+          "type": "string"
+        },
+        "port":{
+          "type": "integer"
+        },
+        "secure": {
+          "type": "string"
+        },
+        "token": {
+          "type": "string"
+        },
+        "org": {
+          "type": "string"
+        },
+        "bucket": {
+          "type": "string"
+        }
+      },
+      "additionalProperties": false,
+      "type": "object",
+      "required": [
+        "name",
+        "host",
+        "token",
+        "org",
+        "bucket"
+      ]
+    },
     "SynapseConnection": {
       "properties": {
         "name": {
---FILE---
@@ -206,6 +206,17 @@ func TestLoadFromFile(t *testing.T) {
 					APIKey: "stripekey",
 				},
 			},
+			InfluxDB: []InfluxDBConnection{
+				{
+					Name:   "influxdb-1",
+					Host:   "influxdb-host",
+					Token:  "influxdb-token",
+					Org:    "influxdb-org",
+					Bucket: "influxdb-bucket",
+					Secure: "true",
+					
+				},
+			},
 			Appsflyer: []AppsflyerConnection{
 				{
 					Name:   "conn19",
---FILE---
@@ -356,6 +356,13 @@ environments:
       isoc_pulse:
         - name: "isoc_pulse-1"
           token: "isoc-pulse-token-123"
+      influxdb:
+        - name: "influxdb-1"
+          host: "influxdb-host"
+          token: "influxdb-token"
+          org: "influxdb-org"
+          bucket: "influxdb-bucket"
+          secure: "true"
 
   prod:
     connections:
---FILE---
@@ -356,6 +356,13 @@ environments:
       isoc_pulse:
         - name: "isoc_pulse-1"
           token: "isoc-pulse-token-123"
+      influxdb:
+        - name: "influxdb-1"
+          host: "influxdb-host"
+          token: "influxdb-token"
+          org: "influxdb-org"
+          bucket: "influxdb-bucket"
+          secure: "true"
 
   prod:
     connections:
---FILE---
@@ -199,6 +199,7 @@ export default withMermaid({
                             {text: "Google Analytics", link: "/ingestion/google_analytics.md"},
                             {text: "Gorgias", link: "/ingestion/gorgias"},
                             {text: "Hubspot", link: "/ingestion/hubspot.md"},
+                            {text: "InfluxDB", link: "/ingestion/influxdb.md"},
                             {text: "Internet Society Pulse", link: "/ingestion/isoc_pulse.md"},
                             {text: "Kafka", link: "/ingestion/kafka.md"},
                             {text: "Kinesis", link: "/ingestion/kinesis.md"},
---FILE---
@@ -0,0 +1,53 @@
+# InfluxDB
+[InfluxDB](https://www.influxdata.com/) is a time series database optimized for storing high throughput metrics.
+
+Bruin supports InfluxDB as a source for [Ingestr assets](/assets/ingestr). You can ingest data from InfluxDB into your data platform.
+
+To set up a InfluxDB connection, add a configuration item in the `.bruin.yml` file and in your asset file. The configuration requires `host`, `org`, `token`, `bucket` and optionally `port` and `secure`.
+
+Follow these steps to set up InfluxDB and run ingestion.
+
+### Step 1: Add a connection to the .bruin.yml file
+```yaml
+connections:
+  influxdb:
+    - name: influxdb
+      host: eu-central-76.aws.cloud2.influxdata.com
+      token: token_1
+      org: my-org
+      bucket: my-ingestr-bucket
+```
+- `host`: The host address of the database server.
+- `port`: The port number the database server is listening on. If you do not specify a port, the default is 8086 for self-hosted InfluxDB and 443 for InfluxDB Cloud.
+- `token`: Authentication token.
+- `org`: Name of the organization.
+- `bucket`: Bucket that stores the measurements.
+- `secure`: Optional. Use HTTPS when true (default) or HTTP when false.
+
+
+### Step 2: Create an asset file for data ingestion
+Create an [asset configuration](/assets/ingestr#asset-structure) file (e.g., `influxDB_ingestion.yml`) inside the assets folder with the following content:
+```yaml
+name: public.influxdb
+type: ingestr
+connection: neon
+
+parameters:
+  source_connection: influxdb
+  source_table: 'climate'
+
+  destination: postgres
+```
+- `name`: The name of the asset.
+- `type`: Always `ingestr` for InfluxDB.
+- `source_connection`: The InfluxDB connection name defined in `.bruin.yml`.
+- `source_table`: Name of the InfluxDB table to ingest. The measurement name should be provided as the value for --source-table.
+- `destination`: The destination connection name.
+
+### Step 3: [Run](/commands/run) asset to ingest data
+```
+bruin run assets/influxDB_ingestion.yml
+```
+Running this command ingests data from InfluxDB into your Postgres database.
+
+<img alt="InfluxDB" src="./media/influxdb_ingestion.png">
---FILE---
@@ -214,7 +214,6 @@ func TestLoadFromFile(t *testing.T) {
 					Org:    "influxdb-org",
 					Bucket: "influxdb-bucket",
 					Secure: "true",
-					
 				},
 			},
 			Appsflyer: []AppsflyerConnection{
---FILE---
@@ -152,4 +152,6 @@ venv
 logs/runs
 logs/exports
 .claude
-bruin
\ No newline at end of file
+bruin
+
+__debug_bin*
\ No newline at end of file
---FILE---
@@ -176,7 +176,7 @@ func (c *Client) GetConnection(name string) any {
 	}
 
 	if secretType == "generic" {
-		return connections.Generic[0]
+		return &(connections.Generic[0])
 	}
 
 	environment := config.Environment{
---FILE---
@@ -124,7 +124,7 @@ func TestClient_GetConnection_ReturnsGenericConnection(t *testing.T) {
 
 	conn := c.GetConnection("test-connection")
 	require.NotNil(t, conn)
-	require.Equal(t, "somevalue", conn.(config.GenericConnection).Value)
+	require.Equal(t, "somevalue", conn.(*config.GenericConnection).Value)
 }
 
 // Additional tests for newVaultClientWithToken and newVaultClientWithKubernetesAuth would require
---FILE---
@@ -7,8 +7,10 @@ import (
 	"fmt"
 	"io"
 	"net/http"
+	"os"
 	"time"
 
+	"github.com/bruin-data/bruin/pkg/executor"
 	"github.com/pkg/errors"
 )
 
@@ -159,6 +161,69 @@ func (c *Client) RefreshWorksheet(ctx context.Context, workbookID string) error
 	return c.refreshResource(ctx, "workbooks", workbookID, "workbook")
 }
 
+func (c *Client) pollJobStatus(ctx context.Context, jobID string) error {
+	ctx, cancel := context.WithTimeout(ctx, 3*time.Minute)
+	defer cancel()
+	statusURL := fmt.Sprintf("https://%s/api/%s/sites/%s/jobs/%s", c.config.Host, c.config.APIVersion, c.siteID, jobID)
+	var writer io.Writer = os.Stdout
+	if w := ctx.Value(executor.KeyPrinter); w != nil {
+		if wr, ok := w.(io.Writer); ok {
+			writer = wr
+		}
+	}
+	if _, err := writer.Write([]byte(fmt.Sprintf("Refresh started asynchronously, waiting for job to complete, job ID: %s\n", jobID))); err != nil {
+		return errors.Wrap(err, "failed to write log output")
+	}
+	for {
+		select {
+		case <-ctx.Done():
+			return errors.New("timed out waiting for Tableau job to complete")
+		default:
+			req, err := http.NewRequestWithContext(ctx, http.MethodGet, statusURL, nil)
+			if err != nil {
+				return errors.Wrap(err, "failed to create job status request")
+			}
+			req.Header.Set("X-Tableau-Auth", c.authToken)
+			req.Header.Set("Accept", "application/json")
+
+			resp, err := c.httpClient.Do(req)
+			if err != nil {
+				return errors.Wrap(err, "failed to perform job status request")
+			}
+			body, _ := io.ReadAll(resp.Body)
+			resp.Body.Close()
+
+			var jobResp struct {
+				Job struct {
+					ID                string `json:"id"`
+					Type              string `json:"type"`
+					CreatedAt         string `json:"createdAt"`
+					StartedAt         string `json:"startedAt"`
+					CompletedAt       string `json:"completedAt"`
+					FinishCode        string `json:"finishCode"`
+					ExtractRefreshJob struct {
+						Notes string `json:"notes"`
+					} `json:"extractRefreshJob"`
+				} `json:"job"`
+			}
+			if err := json.Unmarshal(body, &jobResp); err != nil {
+				return errors.Wrap(err, "failed to decode job status response")
+			}
+
+			if jobResp.Job.CompletedAt != "" {
+				if jobResp.Job.FinishCode == "0" {
+					return nil
+				} else {
+					errNotes := jobResp.Job.ExtractRefreshJob.Notes
+					return errors.Errorf("Tableau job failed: finishCode=%s, notes=%s", jobResp.Job.FinishCode, errNotes)
+				}
+			}
+
+			time.Sleep(5 * time.Second)
+		}
+	}
+}
+
 func (c *Client) refreshResource(ctx context.Context, resourceType, resourceID, payloadKey string) error {
 	if err := c.authenticate(ctx); err != nil {
 		return errors.Wrap(err, "failed to authenticate with Tableau")
@@ -193,11 +258,26 @@ func (c *Client) refreshResource(ctx context.Context, resourceType, resourceID,
 	}
 	defer resp.Body.Close()
 
+	if resp.StatusCode == http.StatusAccepted { // 202
+		// Parse job ID from response
+		var jobResp struct {
+			Job struct {
+				ID string `json:"id"`
+			} `json:"job"`
+		}
+		if err := json.NewDecoder(resp.Body).Decode(&jobResp); err != nil {
+			return errors.Wrap(err, "failed to decode Tableau job response")
+		}
+		if jobResp.Job.ID == "" {
+			return errors.New("missing job ID in Tableau response")
+		}
+		return c.pollJobStatus(ctx, jobResp.Job.ID)
+	}
+
 	if resp.StatusCode != http.StatusOK {
 		body, _ := io.ReadAll(resp.Body)
 		return errors.Errorf("refresh failed with status %d: %s", resp.StatusCode, string(body))
 	}
-
 	return nil
 }
 
---FILE---
@@ -746,6 +746,20 @@ func getTasks(binary string, currentFolder string) []e2e.Task {
 				e2e.AssertByContains,
 			},
 		},
+		{
+			Name:    "python-happy-path-run",
+			Command: binary,
+			Args: []string{
+				"run",
+				filepath.Join(currentFolder, "test-pipelines/happy-path/assets/happy.py"),
+			},
+			Expected: e2e.Output{
+				ExitCode: 0,
+			},
+			Asserts: []func(*e2e.Task) error{
+				e2e.AssertByExitCode,
+			},
+		},
 		{
 			Name:    "python-variable-injection",
 			Command: binary,
---FILE---
@@ -0,0 +1,24 @@
+""" @bruin
+
+name: python_asset_happy
+image: python:3.11
+depends:
+    - products
+
+secrets:
+    - key: KEY1
+      inject_as: INJECTED1  
+    - key: chess-default
+
+@bruin """
+
+import os
+
+if os.getenv('INJECTED1') != "value1":
+    raise Exception("KEY1 is not injected correctly")
+
+if os.getenv('chess-default') != '{"name":"chess-default","players":["erik","vadimer2"]}':
+    print( os.getenv('chess-default'))
+    raise Exception("chess-default is not injected correctly")
+
+
---FILE---
@@ -99,6 +99,10 @@ type ConnectionGetter interface {
 	GetConnection(name string) any
 }
 
+type ConnectionDetailsGetter interface {
+	GetConnectionDetails(name string) any
+}
+
 func (c *Connections) ConnectionsSummaryList() map[string]string {
 	if c.typeNameMap == nil {
 		c.buildConnectionKeyMap()
---FILE---
@@ -78,6 +78,7 @@ import (
 )
 
 type Manager struct {
+	AllConnectionDetails map[string]any
 	BigQuery             map[string]*bigquery.Client
 	Snowflake            map[string]*snowflake.DB
 	Postgres             map[string]*postgres.Client
@@ -155,6 +156,14 @@ func (m *Manager) GetConnection(name string) any {
 	return connection
 }
 
+func (m *Manager) GetConnectionDetails(name string) any {
+	connection, ok := m.AllConnectionDetails[name]
+	if !ok {
+		return nil
+	}
+	return connection
+}
+
 func (m *Manager) AddBqConnectionFromConfig(connection *config.GoogleCloudPlatformConnection) error {
 	m.mutex.Lock()
 	if m.BigQuery == nil {
@@ -198,6 +207,7 @@ func (m *Manager) AddBqConnectionFromConfig(connection *config.GoogleCloudPlatfo
 	defer m.mutex.Unlock()
 	m.BigQuery[connection.Name] = db
 	m.availableConnections[connection.Name] = db
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -241,6 +251,7 @@ func (m *Manager) AddSfConnectionFromConfig(connection *config.SnowflakeConnecti
 	defer m.mutex.Unlock()
 	m.Snowflake[connection.Name] = db
 	m.availableConnections[connection.Name] = db
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -272,6 +283,7 @@ func (m *Manager) AddAthenaConnectionFromConfig(connection *config.AthenaConnect
 		Database:        connection.Database,
 	})
 	m.availableConnections[connection.Name] = m.Athena[connection.Name]
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -310,6 +322,7 @@ func (m *Manager) addRedshiftConnectionFromConfig(connection *config.RedshiftCon
 	defer m.mutex.Unlock()
 	m.Postgres[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -359,6 +372,7 @@ func (m *Manager) addPgLikeConnectionFromConfig(connection *config.PostgresConne
 	defer m.mutex.Unlock()
 	m.Postgres[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -385,6 +399,7 @@ func (m *Manager) AddMsSQLConnectionFromConfig(connection *config.MsSQLConnectio
 	defer m.mutex.Unlock()
 	m.MsSQL[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -411,6 +426,7 @@ func (m *Manager) AddSynapseSQLConnectionFromConfig(connection *config.SynapseCo
 	defer m.mutex.Unlock()
 	m.MsSQL[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -438,6 +454,7 @@ func (m *Manager) AddDatabricksConnectionFromConfig(connection *config.Databrick
 	defer m.mutex.Unlock()
 	m.Databricks[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -464,6 +481,7 @@ func (m *Manager) AddMongoConnectionFromConfig(connection *config.MongoConnectio
 	defer m.mutex.Unlock()
 	m.Mongo[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -491,6 +509,7 @@ func (m *Manager) AddMySQLConnectionFromConfig(connection *config.MySQLConnectio
 	defer m.mutex.Unlock()
 	m.Mysql[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -513,6 +532,7 @@ func (m *Manager) AddNotionConnectionFromConfig(connection *config.NotionConnect
 	defer m.mutex.Unlock()
 	m.Notion[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -536,6 +556,7 @@ func (m *Manager) AddShopifyConnectionFromConfig(connection *config.ShopifyConne
 	defer m.mutex.Unlock()
 	m.Shopify[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -560,6 +581,7 @@ func (m *Manager) AddGorgiasConnectionFromConfig(connection *config.GorgiasConne
 	defer m.mutex.Unlock()
 	m.Gorgias[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -582,6 +604,7 @@ func (m *Manager) AddKlaviyoConnectionFromConfig(connection *config.KlaviyoConne
 	defer m.mutex.Unlock()
 	m.Klaviyo[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -604,6 +627,7 @@ func (m *Manager) AddAdjustConnectionFromConfig(connection *config.AdjustConnect
 	defer m.mutex.Unlock()
 	m.Adjust[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -630,6 +654,7 @@ func (m *Manager) AddHANAConnectionFromConfig(connection *config.HANAConnection)
 	defer m.mutex.Unlock()
 	m.HANA[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -653,6 +678,7 @@ func (m *Manager) AddFacebookAdsConnectionFromConfig(connection *config.Facebook
 	defer m.mutex.Unlock()
 	m.FacebookAds[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -675,6 +701,7 @@ func (m *Manager) AddStripeConnectionFromConfig(connection *config.StripeConnect
 	defer m.mutex.Unlock()
 	m.Stripe[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -697,6 +724,7 @@ func (m *Manager) AddAppsflyerConnectionFromConfig(connection *config.AppsflyerC
 	defer m.mutex.Unlock()
 	m.Appsflyer[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -735,6 +763,7 @@ func (m *Manager) AddGoogleSheetsConnectionFromConfig(connection *config.GoogleS
 	defer m.mutex.Unlock()
 	m.GoogleSheets[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -764,6 +793,7 @@ func (m *Manager) AddSpannerConnectionFromConfig(connection *config.SpannerConne
 	defer m.mutex.Unlock()
 	m.Spanner[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -787,6 +817,7 @@ func (m *Manager) AddSolidgateConnectionFromConfig(connection *config.SolidgateC
 	defer m.mutex.Unlock()
 	m.Solidgate[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -809,6 +840,7 @@ func (m *Manager) AddSmartsheetConnectionFromConfig(connection *config.Smartshee
 	defer m.mutex.Unlock()
 	m.Smartsheet[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -833,6 +865,7 @@ func (m *Manager) AddSftpConnectionFromConfig(connection *config.SFTPConnection)
 	defer m.mutex.Unlock()
 	m.Sftp[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -859,6 +892,7 @@ func (m *Manager) AddKafkaConnectionFromConfig(connection *config.KafkaConnectio
 
 	m.Kafka[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -882,6 +916,7 @@ func (m *Manager) AddDuckDBConnectionFromConfig(connection *config.DuckDBConnect
 
 	m.DuckDB[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -911,6 +946,7 @@ func (m *Manager) AddClickHouseConnectionFromConfig(connection *config.ClickHous
 
 	m.ClickHouse[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -931,6 +967,7 @@ func (m *Manager) AddChessConnectionFromConfig(connection *config.ChessConnectio
 	defer m.mutex.Unlock()
 	m.Chess[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -952,6 +989,7 @@ func (m *Manager) AddHubspotConnectionFromConfig(connection *config.HubspotConne
 	defer m.mutex.Unlock()
 	m.Hubspot[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -973,6 +1011,7 @@ func (m *Manager) AddAirtableConnectionFromConfig(connection *config.AirtableCon
 	defer m.mutex.Unlock()
 	m.Airtable[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -998,6 +1037,7 @@ func (m *Manager) AddS3ConnectionFromConfig(connection *config.S3Connection) err
 	defer m.mutex.Unlock()
 	m.S3[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1017,6 +1057,7 @@ func (m *Manager) AddSlackConnectionFromConfig(connection *config.SlackConnectio
 	defer m.mutex.Unlock()
 	m.Slack[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1036,6 +1077,7 @@ func (m *Manager) AddAsanaConnectionFromConfig(connection *config.AsanaConnectio
 	}
 	m.Asana[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1056,6 +1098,7 @@ func (m *Manager) AddDynamoDBConnectionFromConfig(connection *config.DynamoDBCon
 	}
 	m.DynamoDB[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1077,6 +1120,7 @@ func (m *Manager) AddGoogleAdsConnectionFromConfig(connection *config.GoogleAdsC
 	}
 	m.GoogleAds[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1099,6 +1143,7 @@ func (m *Manager) AddZendeskConnectionFromConfig(connection *config.ZendeskConne
 	defer m.mutex.Unlock()
 	m.Zendesk[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1121,6 +1166,7 @@ func (m *Manager) AddTikTokAdsConnectionFromConfig(connection *config.TikTokAdsC
 	defer m.mutex.Unlock()
 	m.TikTokAds[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1145,6 +1191,7 @@ func (m *Manager) AddGitHubConnectionFromConfig(connection *config.GitHubConnect
 	defer m.mutex.Unlock()
 	m.GitHub[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1170,6 +1217,7 @@ func (m *Manager) AddAppStoreConnectionFromConfig(connection *config.AppStoreCon
 	defer m.mutex.Unlock()
 	m.AppStore[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1191,6 +1239,7 @@ func (m *Manager) AddLinkedInAdsConnectionFromConfig(connection *config.LinkedIn
 	defer m.mutex.Unlock()
 	m.LinkedInAds[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1211,6 +1260,7 @@ func (m *Manager) AddLinearConnectionFromConfig(connection *config.LinearConnect
 	defer m.mutex.Unlock()
 	m.Linear[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1236,6 +1286,7 @@ func (m *Manager) AddGCSConnectionFromConfig(connection *config.GCSConnection) e
 	defer m.mutex.Unlock()
 	m.GCS[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1252,6 +1303,7 @@ func (m *Manager) AddPersonioConnectionFromConfig(connection *config.PersonioCon
 		ClientSecret: connection.ClientSecret,
 	})
 	m.availableConnections[connection.Name] = m.Personio[connection.Name]
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1273,6 +1325,7 @@ func (m *Manager) AddApplovinMaxConnectionFromConfig(connection *config.Applovin
 	defer m.mutex.Unlock()
 	m.ApplovinMax[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1294,6 +1347,7 @@ func (m *Manager) AddAppLovinConnectionFromConfig(connection *config.AppLovinCon
 	defer m.mutex.Unlock()
 	m.AppLovin[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1315,6 +1369,7 @@ func (m *Manager) AddPipedriveConnectionFromConfig(connection *config.PipedriveC
 	defer m.mutex.Unlock()
 	m.Pipedrive[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1335,6 +1390,7 @@ func (m *Manager) AddClickupConnectionFromConfig(connection *config.ClickupConne
 	defer m.mutex.Unlock()
 	m.Clickup[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1360,6 +1416,7 @@ func (m *Manager) AddQuickBooksConnectionFromConfig(connection *config.QuickBook
 	defer m.mutex.Unlock()
 	m.QuickBooks[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1380,6 +1437,7 @@ func (m *Manager) AddPinterestConnectionFromConfig(connection *config.PinterestC
 	defer m.mutex.Unlock()
 	m.Pinterest[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1401,6 +1459,7 @@ func (m *Manager) AddTrustpilotConnectionFromConfig(connection *config.Trustpilo
 	defer m.mutex.Unlock()
 	m.Trustpilot[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1421,6 +1480,7 @@ func (m *Manager) AddISOCPulseConnectionFromConfig(connection *config.ISOCPulseC
 	defer m.mutex.Unlock()
 	m.ISOCPulse[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1468,6 +1528,7 @@ func (m *Manager) AddZoomConnectionFromConfig(connection *config.ZoomConnection)
 	defer m.mutex.Unlock()
 	m.Zoom[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1491,6 +1552,7 @@ func (m *Manager) AddMixpanelConnectionFromConfig(connection *config.MixpanelCon
 	defer m.mutex.Unlock()
 	m.Mixpanel[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1512,6 +1574,7 @@ func (m *Manager) AddGoogleAnalyticsConnectionFromConfig(connection *config.Goog
 	defer m.mutex.Unlock()
 	m.GoogleAnalytics[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1534,6 +1597,7 @@ func (m *Manager) AddSalesforceConnectionFromConfig(connection *config.Salesforc
 	defer m.mutex.Unlock()
 	m.Salesforce[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1554,6 +1618,7 @@ func (m *Manager) AddSQLiteConnectionFromConfig(connection *config.SQLiteConnect
 	defer m.mutex.Unlock()
 	m.SQLite[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1578,6 +1643,7 @@ func (m *Manager) AddOracleConnectionFromConfig(connection *config.OracleConnect
 	defer m.mutex.Unlock()
 	m.Oracle[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1600,6 +1666,7 @@ func (m *Manager) AddKinesisConnectionFromConfig(connection *config.KinesisConne
 	defer m.mutex.Unlock()
 	m.Kinesis[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1624,6 +1691,7 @@ func (m *Manager) AddDB2ConnectionFromConfig(connection *config.DB2Connection) e
 	defer m.mutex.Unlock()
 	m.DB2[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1644,6 +1712,7 @@ func (m *Manager) AddPhantombusterConnectionFromConfig(connection *config.Phanto
 	defer m.mutex.Unlock()
 	m.Phantombuster[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1664,6 +1733,7 @@ func (m *Manager) AddAttioConnectionFromConfig(connection *config.AttioConnectio
 	defer m.mutex.Unlock()
 	m.Attio[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1689,6 +1759,7 @@ func (m *Manager) AddElasticsearchConnectionFromConfig(connection *config.Elasti
 	defer m.mutex.Unlock()
 	m.Elasticsearch[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1707,8 +1778,7 @@ func (m *Manager) AddFrankfurterConnectionFromConfig(connection *config.Frankfur
 	defer m.mutex.Unlock()
 	m.Frankfurter[connection.Name] = client
 	m.availableConnections[connection.Name] = client
-	m.Frankfurter[connection.Name] = client
-	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1731,19 +1801,21 @@ func (m *Manager) AddEMRServerlessConnectionFromConfig(connection *config.EMRSer
 	}
 	m.EMRSeverless[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
 
 func (m *Manager) AddGenericConnectionFromConfig(connection *config.GenericConnection) error {
 	m.mutex.Lock()
+	defer m.mutex.Unlock()
 	if m.Generic == nil {
 		m.Generic = make(map[string]*config.GenericConnection)
 	}
-	m.mutex.Unlock()
 
 	m.Generic[connection.Name] = connection
 	m.availableConnections[connection.Name] = connection
+	m.AllConnectionDetails[connection.Name] = connection
 	return nil
 }
 
@@ -1772,6 +1844,7 @@ func (m *Manager) AddTableauConnectionFromConfig(connection *config.TableauConne
 	defer m.mutex.Unlock()
 	m.Tableau[connection.Name] = client
 	m.availableConnections[connection.Name] = client
+	m.AllConnectionDetails[connection.Name] = connection
 
 	return nil
 }
@@ -1822,6 +1895,7 @@ func processConnections[T config.Named](connections []T, adder func(*T) error, w
 func NewManagerFromConfig(cm *config.Config) (config.ConnectionGetter, []error) {
 	connectionManager := &Manager{}
 	connectionManager.availableConnections = make(map[string]any)
+	connectionManager.AllConnectionDetails = make(map[string]any)
 
 	var wg conc.WaitGroup
 	var errList []error
---FILE---
@@ -28,6 +28,7 @@ func TestManager_GetConnection(t *testing.T) {
 
 	existingDB := new(bigquery.Client)
 	m := Manager{
+		AllConnectionDetails: map[string]any{},
 		BigQuery: map[string]*bigquery.Client{
 			"another":  new(bigquery.Client),
 			"existing": existingDB,
@@ -75,7 +76,10 @@ func TestManager_GetConnection(t *testing.T) {
 func TestManager_AddBqConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		availableConnections: make(map[string]any),
+		AllConnectionDetails: map[string]any{},
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -102,7 +106,10 @@ func TestManager_AddBqConnectionFromConfig(t *testing.T) {
 func TestManager_AddPgConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -129,7 +136,10 @@ func TestManager_AddPgConnectionFromConfig(t *testing.T) {
 func TestManager_AddRedshiftConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res, ok := m.GetConnection("test").(postgres.PgClient)
 	assert.False(t, ok)
@@ -156,7 +166,10 @@ func TestManager_AddRedshiftConnectionFromConfig(t *testing.T) {
 func TestManager_AddMsSQLConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -182,7 +195,10 @@ func TestManager_AddMsSQLConnectionFromConfigConnectionFromConfig(t *testing.T)
 func TestManager_AddMongoConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 
@@ -209,6 +225,7 @@ func TestManager_AddMySqlConnectionFromConfigConnectionFromConfig(t *testing.T)
 	t.Parallel()
 
 	m := Manager{
+		AllConnectionDetails: map[string]any{},
 		availableConnections: make(map[string]any),
 		Mysql:                make(map[string]*mysql.Client),
 	}
@@ -236,7 +253,10 @@ func TestManager_AddMySqlConnectionFromConfigConnectionFromConfig(t *testing.T)
 func TestManager_AddNotionConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -257,7 +277,10 @@ func TestManager_AddNotionConnectionFromConfigConnectionFromConfig(t *testing.T)
 func TestManager_AddShopiyConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -279,7 +302,10 @@ func TestManager_AddShopiyConnectionFromConfigConnectionFromConfig(t *testing.T)
 func TestManager_AddGorgiasConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -302,7 +328,10 @@ func TestManager_AddGorgiasConnectionFromConfigConnectionFromConfig(t *testing.T
 func TestManager_AddHANAConnectionFromConfigConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
@@ -327,7 +356,10 @@ func TestManager_AddHANAConnectionFromConfigConnectionFromConfig(t *testing.T) {
 func Test_AddEMRServerlessConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
 
@@ -388,6 +420,23 @@ func TestNewManagerFromConfig(t *testing.T) {
 				"PERSONIO_CLIENT_SECRET": "secret2",
 			},
 			want: &Manager{
+				AllConnectionDetails: map[string]any{
+					"key1": &config.PersonioConnection{
+						Name:         "key1",
+						ClientID:     "id1",
+						ClientSecret: "secret1",
+					},
+					"key2": &config.PersonioConnection{
+						Name:         "key2",
+						ClientID:     "val1_id2_val2",
+						ClientSecret: "secret2",
+					},
+					"key3": &config.PersonioConnection{
+						Name:         "key3",
+						ClientID:     "",
+						ClientSecret: "",
+					},
+				},
 				availableConnections: map[string]any{
 					"key1": personio.NewClient(personio.Config{
 						ClientID:     "id1",
@@ -437,6 +486,7 @@ func TestManager_GetSfConnection(t *testing.T) {
 	t.Parallel()
 
 	m := Manager{
+		AllConnectionDetails: map[string]any{},
 		Snowflake: map[string]*snowflake.DB{
 			"existing": {},
 		},
@@ -481,7 +531,10 @@ func TestManager_GetSfConnection(t *testing.T) {
 func TestManager_AddGenericConnectionFromConfig(t *testing.T) {
 	t.Parallel()
 
-	m := Manager{availableConnections: make(map[string]any)}
+	m := Manager{
+		AllConnectionDetails: map[string]any{},
+		availableConnections: make(map[string]any),
+	}
 	res := m.GetConnection("test")
 	assert.Nil(t, res)
 
---FILE---
@@ -166,7 +166,14 @@ func (o *LocalOperator) RunTask(ctx context.Context, p *pipeline.Pipeline, t *pi
 			continue
 		}
 
-		res, err := json.Marshal(conn)
+		// TODO this is hacky, we should make config comply with that interface from the beginning
+		detailsGetter, ok := o.config.(config.ConnectionDetailsGetter)
+		if !ok {
+			return errors.New(fmt.Sprintf("could not get details for connection '%s'.", mapping.SecretKey))
+		}
+		details := detailsGetter.GetConnectionDetails(mapping.SecretKey)
+
+		res, err := json.Marshal(details)
 		if err != nil {
 			return errors.Wrapf(err, "failed to marshal connection")
 		}
---FILE---
@@ -207,3 +207,7 @@ func (c *Client) GetConnection(name string) any {
 
 	return conn
 }
+
+func (c *Client) GetConnectionDetails(name string) any {
+	return nil
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes adding InfluxDB connection support, but empty description omits configuration details, client implementation, and integration approach.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the title's intent of adding InfluxDB connection, but missing description fails to explain connection structure, client implementation, and documentation updates.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title correctly identifies the InfluxDB connection feature addition, but the completely empty description fails to document the implementation including connection struct, client, config handling, and documentation.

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

PR description is completely empty despite adding InfluxDB connection support including connection struct, client implementation, config management, schema updates, documentation, and integration into the connection manager across 22 files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
