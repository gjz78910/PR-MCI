# PR Annotation: 3150540773

## 📊 PR Metadata

- **PR ID:** 3150540773
- **PR Number:** #251
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bruin-data/ingestr/pull/251

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 4
  - Test files: 0
  - Doc files: 4
  - Config files: 1
- **Lines:** +250 / -0 (total churn: 250)
- **File types:** .py:3|.txt:2|.mjs:1|.md:1|.in:1

---

## 📝 PR Title

```
[WIP]Add Bing Ads source
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

docs/.vitepress/config.mjs|docs/supported-sources/bing-ads.md|ingestr/src/bing_ads/__init__.py|ingestr/src/factory.py|ingestr/src/sources.py|requirements.in|requirements.txt|requirements_arm64.txt

---

## 🔧 Code Patches (Full Diffs)

@@ -126,6 +126,7 @@ export default defineConfig({
               { text: "Google Cloud Storage (GCS)", link: "/supported-sources/gcs.md" },
               { text: "Google Analytics", link: "/supported-sources/google_analytics.md" },
               { text: "Google Ads", link: "/supported-sources/google-ads.md" },
+              { text: "Bing Ads", link: "/supported-sources/bing-ads.md" },
               { text: "GitHub", link: "/supported-sources/github.md" },
               { text: "Google Sheets", link: "/supported-sources/gsheets.md" },
               { text: "Gorgias", link: "/supported-sources/gorgias.md" },
---FILE---
@@ -0,0 +1,37 @@
+# Bing Ads
+
+[Microsoft Advertising API](https://learn.microsoft.com/advertising/index?view=bingads-13) (formerly Bing Ads) allows managing and reporting on advertising campaigns.
+
+ingestr supports Bing Ads as a source.
+
+## URI format
+
+```plaintext
+bingads://<account_id>?customer_id=<customer_id>&client_id=<client_id>&client_secret=<client_secret>&refresh_token=<refresh_token>&developer_token=<developer_token>&environment=<environment>
+```
+
+URI parameters:
+
+- `account_id`: The numeric account id used as the host portion of the URI.
+- `customer_id`: The customer id that owns the account.
+- `client_id`: OAuth application client id.
+- `client_secret`: OAuth application client secret.
+- `refresh_token`: OAuth refresh token.
+- `developer_token`: Bing Ads developer token.
+- `environment`: (Optional) `production` or `sandbox`. Defaults to `production`.
+
+To obtain the required credentials see the [getting started guide](https://learn.microsoft.com/advertising/guides/get-started?view=bingads-13).
+
+## Example
+
+```sh
+ingestr ingest \
+  --source-uri 'bingads://123456?customer_id=654321&client_id=my-client&client_secret=my-secret&refresh_token=my-refresh&developer_token=my-dev-token' \
+  --source-table 'campaign_performance' \
+  --dest-uri duckdb:///bingads.duckdb \
+  --dest-table 'bingads.campaigns'
+```
+
+## Tables
+
+- `campaign_performance`: Daily campaign performance metrics.
---FILE---
@@ -0,0 +1,126 @@
+import csv
+from typing import Iterable
+
+import dlt
+import pendulum
+from bingads.authorization import (  # type: ignore
+    AuthorizationData,
+    OAuthWebAuthCodeGrant,
+)
+from bingads.v13.reporting import (  # type: ignore
+    ReportingDownloadParameters,
+    ReportingServiceManager,
+)
+from dlt.common.time import ensure_pendulum_datetime
+from dlt.common.typing import TDataItem
+from dlt.sources import DltResource
+
+
+def _create_manager(
+    client_id: str,
+    client_secret: str,
+    refresh_token: str,
+    developer_token: str,
+    customer_id: str,
+    account_id: str,
+    environment: str,
+) -> ReportingServiceManager:
+    auth = OAuthWebAuthCodeGrant(
+        client_id, client_secret, "https://login.live.com/oauth20_desktop.srf"
+    )
+    auth.request_oauth_tokens_by_refresh_token(refresh_token)
+    auth_data = AuthorizationData(
+        account_id=account_id,
+        customer_id=customer_id,
+        developer_token=developer_token,
+        authentication=auth,
+    )
+    return ReportingServiceManager(auth_data, environment=environment)
+
+
+@dlt.source(max_table_nesting=0)
+def bing_ads_source(
+    client_id: str,
+    client_secret: str,
+    refresh_token: str,
+    developer_token: str,
+    customer_id: str,
+    account_id: str,
+    start_date: pendulum.DateTime,
+    end_date: pendulum.DateTime | None = None,
+    environment: str = "production",
+) -> Iterable[DltResource]:
+    manager = _create_manager(
+        client_id,
+        client_secret,
+        refresh_token,
+        developer_token,
+        customer_id,
+        account_id,
+        environment,
+    )
+
+    @dlt.resource(
+        write_disposition="merge",
+        name="campaign_performance",
+        primary_key=["CampaignId", "Date"],
+    )
+    def campaign_performance(
+        date=dlt.sources.incremental(
+            "Date",
+            initial_value=start_date,
+            end_value=end_date,
+            range_start="closed",
+            range_end="closed",
+        ),
+    ) -> Iterable[TDataItem]:
+        request = manager.factory.create("CampaignPerformanceReportRequest")
+        request.Aggregation = "Daily"
+        request.Format = "Csv"
+        request.ReportName = "ingestr campaign report"
+        request.ReturnOnlyCompleteData = False
+        request.Language = "English"
+        request.Scope = manager.factory.create("AccountThroughCampaignReportScope")
+        request.Scope.AccountIds = {"long": [int(account_id)]}
+        request.Scope.Campaigns = None
+        request.Time = manager.factory.create("ReportTime")
+        start_dt = ensure_pendulum_datetime(date.last_value)
+        request.Time.CustomDateRangeStart = {
+            "Year": start_dt.year,
+            "Month": start_dt.month,
+            "Day": start_dt.day,
+        }
+        end_dt = (
+            ensure_pendulum_datetime(date.end_value)
+            if date.end_value
+            else pendulum.now()
+        )
+        request.Time.CustomDateRangeEnd = {
+            "Year": end_dt.year,
+            "Month": end_dt.month,
+            "Day": end_dt.day,
+        }
+        request.Columns = manager.factory.create(
+            "ArrayOfCampaignPerformanceReportColumn"
+        )
+        request.Columns.CampaignPerformanceReportColumn.append("TimePeriod")
+        request.Columns.CampaignPerformanceReportColumn.append("CampaignId")
+        request.Columns.CampaignPerformanceReportColumn.append("Impressions")
+        request.Columns.CampaignPerformanceReportColumn.append("Clicks")
+
+        params = ReportingDownloadParameters(
+            report_request=request,
+            result_file_name="campaign_report.csv",
+        )
+        file_path = manager.download_file(params)
+        with open(file_path, newline="", encoding="utf-8") as f:
+            reader = csv.DictReader(f)
+            for row in reader:
+                yield {
+                    "Date": pendulum.parse(row["TimePeriod"]),
+                    "CampaignId": int(row["CampaignId"]),
+                    "Impressions": int(row.get("Impressions", 0)),
+                    "Clicks": int(row.get("Clicks", 0)),
+                }
+
+    return campaign_performance
---FILE---
@@ -29,6 +29,7 @@
     ArrowMemoryMappedSource,
     AsanaSource,
     AttioSource,
+    BingAdsSource,
     ChessSource,
     DynamoDBSource,
     ElasticsearchSource,
@@ -157,6 +158,7 @@ class SourceDestinationFactory:
         "appstore": AppleAppStoreSource,
         "gs": GCSSource,
         "linkedinads": LinkedInAdsSource,
+        "bingads": BingAdsSource,
         "applovin": AppLovinSource,
         "applovinmax": ApplovinMaxSource,
         "salesforce": SalesforceSource,
---FILE---
@@ -2042,6 +2042,79 @@ def dlt_source(self, uri: str, table: str, **kwargs):
         ).with_resources("custom_reports")
 
 
+class BingAdsSource:
+    def handles_incrementality(self) -> bool:
+        return True
+
+    def dlt_source(self, uri: str, table: str, **kwargs):
+        parsed_uri = urlparse(uri)
+
+        account_id = parsed_uri.hostname
+        if not account_id:
+            raise MissingValueError("account_id", "Bing Ads")
+
+        params = parse_qs(parsed_uri.query)
+
+        customer_id = params.get("customer_id")
+        developer_token = params.get("developer_token")
+        client_id = params.get("client_id")
+        client_secret = params.get("client_secret")
+        refresh_token = params.get("refresh_token")
+        environment = params.get("environment", ["production"])
+
+        required = [
+            customer_id,
+            developer_token,
+            client_id,
+            client_secret,
+            refresh_token,
+        ]
+        if any(v is None for v in required):
+            raise MissingValueError(
+                "client_id, client_secret, refresh_token, developer_token, customer_id",
+                "Bing Ads",
+            )
+        assert (
+            customer_id
+            and developer_token
+            and client_id
+            and client_secret
+            and refresh_token
+        )
+        customer_id_val = customer_id[0]
+        developer_token_val = developer_token[0]
+        client_id_val = client_id[0]
+        client_secret_val = client_secret[0]
+        refresh_token_val = refresh_token[0]
+        env = environment[0]
+
+        start_date = ensure_pendulum_datetime(
+            kwargs.get("interval_start") or pendulum.now().subtract(days=30)
+        )
+        end_date = kwargs.get("interval_end")
+        if end_date is not None:
+            end_date = ensure_pendulum_datetime(end_date)
+
+        from ingestr.src.bing_ads import bing_ads_source
+
+        src = bing_ads_source(
+            client_id=client_id_val,
+            client_secret=client_secret_val,
+            refresh_token=refresh_token_val,
+            developer_token=developer_token_val,
+            customer_id=customer_id_val,
+            account_id=account_id,
+            start_date=start_date,
+            end_date=end_date,
+            environment=env,
+        )
+
+        if table not in src.resources:
+            raise UnsupportedResourceError(table, "Bing Ads")
+
+        return src.with_resources(table)
+
+
 class AppLovinSource:
     def handles_incrementality(self) -> bool:
         return True
---FILE---
@@ -56,3 +56,4 @@ google-cloud-spanner==3.54.0
 smartsheet-python-sdk==3.0.5
 paramiko==3.5.1
 python-quickbooks==0.9.2
+bingads==13.0.24.2
---FILE---
@@ -39,6 +39,8 @@ bcrypt==4.3.0
     # via paramiko
 beautifulsoup4==4.13.3
     # via redshift-connector
+bingads==13.0.24.2
+    # via -r requirements.in
 boto3==1.37.1
     # via
     #   pyathena
@@ -456,6 +458,7 @@ redshift-connector==2.1.5
 requests==2.32.3
     # via
     #   asana
+    #   bingads
     #   clickhouse-sqlalchemy
     #   curlify
     #   databricks-sql-connector
@@ -582,6 +585,8 @@ sqlparse==0.5.3
     # via google-cloud-spanner
 stripe==10.7.0
     # via -r requirements.in
+suds-community==1.2.0
+    # via bingads
 tenacity==9.0.0
     # via
     #   dlt
---FILE---
@@ -39,6 +39,8 @@ bcrypt==4.3.0
     # via paramiko
 beautifulsoup4==4.13.3
     # via redshift-connector
+bingads==13.0.24.2
+    # via -r requirements.in
 boto3==1.37.1
     # via
     #   pyathena
@@ -450,6 +452,7 @@ redshift-connector==2.1.5
 requests==2.32.3
     # via
     #   asana
+    #   bingads
     #   clickhouse-sqlalchemy
     #   curlify
     #   databricks-sql-connector
@@ -575,6 +578,8 @@ sqlparse==0.5.3
     # via google-cloud-spanner
 stripe==10.7.0
     # via -r requirements.in
+suds-community==1.2.0
+    # via bingads
 tenacity==9.0.0
     # via
     #   dlt

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes adding a Bing Ads source, but the empty description provides no information about the implementation details, authentication requirements, or functionality.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the title matches the code changes that add a complete Bing Ads source implementation, the description body is empty and omits all details about the feature, making it incomplete.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The title correctly identifies the addition of a Bing Ads source, which aligns with the code changes, but the empty description fails to document the implementation, resulting in an incomplete description that understates the scope.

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

The PR description is completely empty, providing no information about the Bing Ads source implementation that includes authentication handling, campaign performance reporting, URI parsing, integration with the factory system, documentation, and dependency updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
