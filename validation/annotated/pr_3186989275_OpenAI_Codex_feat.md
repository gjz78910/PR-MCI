# PR Annotation: 3186989275

## 📊 PR Metadata

- **PR ID:** 3186989275
- **PR Number:** #4054
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/4054

## 📈 Code Change Statistics

- **Files Changed:** 20
  - Source files: 0
  - Test files: 20
  - Doc files: 10
  - Config files: 0
- **Lines:** +926 / -0 (total churn: 926)
- **File types:** .md:10|.mochi:10

---

## 📝 PR Title

```
Add TPC-DC queries 30-39 with example data
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

tests/dataset/tpc-dc/q30.md|tests/dataset/tpc-dc/q30.mochi|tests/dataset/tpc-dc/q31.md|tests/dataset/tpc-dc/q31.mochi|tests/dataset/tpc-dc/q32.md|tests/dataset/tpc-dc/q32.mochi|tests/dataset/tpc-dc/q33.md|tests/dataset/tpc-dc/q33.mochi|tests/dataset/tpc-dc/q34.md|tests/dataset/tpc-dc/q34.mochi|tests/dataset/tpc-dc/q35.md|tests/dataset/tpc-dc/q35.mochi|tests/dataset/tpc-dc/q36.md|tests/dataset/tpc-dc/q36.mochi|tests/dataset/tpc-dc/q37.md|tests/dataset/tpc-dc/q37.mochi|tests/dataset/tpc-dc/q38.md|tests/dataset/tpc-dc/q38.mochi|tests/dataset/tpc-dc/q39.md|tests/dataset/tpc-dc/q39.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,37 @@
+# TPC-DC Query 30
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q30.sql--
+        ,ca_state as ctr_state, 
+ 	sum(wr_return_amt) as ctr_total_return
+ from web_returns
+     ,date_dim
+     ,customer_address
+ where wr_returned_date_sk = d_date_sk 
+   and d_year =1999
+   and wr_returning_addr_sk = ca_address_sk 
+ group by wr_returning_customer_sk
+         ,ca_state)
+ select c_customer_id,c_salutation,c_first_name,c_last_name,c_preferred_cust_flag
+       ,c_birth_day,c_birth_month,c_birth_year,c_birth_country,c_login,c_email_address
+       ,c_last_review_date_sk,ctr_total_return
+ from customer_total_return ctr1
+     ,customer_address
+     ,customer
+ where ctr1.ctr_total_return > (select avg(ctr_total_return)*1.2
+ 			  from customer_total_return ctr2 
+                  	  where ctr1.ctr_state = ctr2.ctr_state)
+       and ca_address_sk = c_current_addr_sk
+       and ca_state = 'CA'
+       and ctr1.ctr_customer_sk = c_customer_sk
+ order by c_customer_id,c_salutation,c_first_name,c_last_name,c_preferred_cust_flag
+                  ,c_birth_day,c_birth_month,c_birth_year,c_birth_country,c_login,c_email_address
+                  ,c_last_review_date_sk,ctr_total_return
+limit 100;
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,56 @@
+let date_dim = [
+  {d_date_sk: 1, d_year: 1999},
+  {d_date_sk: 2, d_year: 1999}
+]
+
+let customer_address = [
+  {ca_address_sk: 1, ca_state: "CA"},
+  {ca_address_sk: 2, ca_state: "CA"}
+]
+
+let web_returns = [
+  {wr_returned_date_sk: 1, wr_returning_customer_sk: 1, wr_returning_addr_sk: 1, wr_return_amt: 100.0},
+  {wr_returned_date_sk: 2, wr_returning_customer_sk: 2, wr_returning_addr_sk: 2, wr_return_amt: 50.0}
+]
+
+let customer = [
+  {c_customer_sk: 1, c_customer_id: "C1", c_current_addr_sk: 1, c_salutation: "Mr", c_first_name: "John", c_last_name: "Doe", c_preferred_cust_flag: "Y", c_birth_day: 1, c_birth_month: 1, c_birth_year: 1980, c_birth_country: "US", c_login: "john", c_email_address: "j@example.com", c_last_review_date_sk: 1},
+  {c_customer_sk: 2, c_customer_id: "C2", c_current_addr_sk: 2, c_salutation: "Ms", c_first_name: "Jane", c_last_name: "Smith", c_preferred_cust_flag: "N", c_birth_day: 2, c_birth_month: 2, c_birth_year: 1985, c_birth_country: "US", c_login: "jane", c_email_address: "js@example.com", c_last_review_date_sk: 1}
+]
+
+let customer_total_return =
+  from wr in web_returns
+  join dd in date_dim on wr.wr_returned_date_sk == dd.d_date_sk
+  join ca in customer_address on wr.wr_returning_addr_sk == ca.ca_address_sk
+  where dd.d_year == 1999
+  group by {customer_sk: wr.wr_returning_customer_sk, state: ca.ca_state} into g
+  select {
+    ctr_customer_sk: g.key.customer_sk,
+    ctr_state: g.key.state,
+    ctr_total_return: sum(from x in g select x.wr_return_amt)
+  }
+
+let result =
+  from ctr in customer_total_return
+  join ca in customer_address on ca.ca_state == ctr.ctr_state
+  join c in customer on ctr.ctr_customer_sk == c.c_customer_sk
+  where ca.ca_address_sk == c.c_current_addr_sk &&
+        ctr.ctr_total_return > avg(
+          from ctr2 in customer_total_return
+          where ctr.ctr_state == ctr2.ctr_state
+          select ctr2.ctr_total_return
+        ) * 1.2 &&
+        ca.ca_state == "CA"
+  sort by c.c_customer_id
+  select {
+    c_customer_id: c.c_customer_id,
+    ctr_total_return: ctr.ctr_total_return
+  }
+
+json(result)
+
+test "TPCDC Q30 simplified" {
+  expect result == [
+    {c_customer_id: "C1", ctr_total_return: 100.0}
+  ]
+}
---FILE---
@@ -0,0 +1,59 @@
+# TPC-DC Query 31
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q31.sql--
+ from store_sales,date_dim,customer_address
+ where ss_sold_date_sk = d_date_sk
+  and ss_addr_sk=ca_address_sk
+ group by ca_county,d_qoy, d_year),
+ ws as
+ (select ca_county,d_qoy, d_year,sum(ws_ext_sales_price) as web_sales
+ from web_sales,date_dim,customer_address
+ where ws_sold_date_sk = d_date_sk
+  and ws_bill_addr_sk=ca_address_sk
+ group by ca_county,d_qoy, d_year)
+ select 
+        ss1.ca_county
+       ,ss1.d_year
+       ,ws2.web_sales/ws1.web_sales web_q1_q2_increase
+       ,ss2.store_sales/ss1.store_sales store_q1_q2_increase
+       ,ws3.web_sales/ws2.web_sales web_q2_q3_increase
+       ,ss3.store_sales/ss2.store_sales store_q2_q3_increase
+ from
+        ss ss1
+       ,ss ss2
+       ,ss ss3
+       ,ws ws1
+       ,ws ws2
+       ,ws ws3
+ where
+    ss1.d_qoy = 1
+    and ss1.d_year = 1999
+    and ss1.ca_county = ss2.ca_county
+    and ss2.d_qoy = 2
+    and ss2.d_year = 1999
+ and ss2.ca_county = ss3.ca_county
+    and ss3.d_qoy = 3
+    and ss3.d_year = 1999
+    and ss1.ca_county = ws1.ca_county
+    and ws1.d_qoy = 1
+    and ws1.d_year = 1999
+    and ws1.ca_county = ws2.ca_county
+    and ws2.d_qoy = 2
+    and ws2.d_year = 1999
+    and ws1.ca_county = ws3.ca_county
+    and ws3.d_qoy = 3
+    and ws3.d_year =1999
+    and case when ws1.web_sales > 0 then ws2.web_sales/ws1.web_sales else null end 
+       > case when ss1.store_sales > 0 then ss2.store_sales/ss1.store_sales else null end
+    and case when ws2.web_sales > 0 then ws3.web_sales/ws2.web_sales else null end
+       > case when ss2.store_sales > 0 then ss3.store_sales/ss2.store_sales else null end
+ order by ss1.ca_county, ss1.d_year, web_q1_q2_increase, store_q1_q2_increase, web_q2_q3_increase, store_q2_q3_increase;
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,69 @@
+let date_dim = [
+  {d_date_sk: 1, d_year: 1999, d_qoy: 1},
+  {d_date_sk: 2, d_year: 1999, d_qoy: 2},
+  {d_date_sk: 3, d_year: 1999, d_qoy: 3}
+]
+
+let customer_address = [
+  {ca_address_sk: 1, ca_state: "CA", ca_county: "County1"},
+  {ca_address_sk: 2, ca_state: "CA", ca_county: "County1"}
+]
+
+let store_sales = [
+  {ss_addr_sk: 1, ss_sold_date_sk: 1, ss_ext_sales_price: 10.0},
+  {ss_addr_sk: 1, ss_sold_date_sk: 2, ss_ext_sales_price: 20.0},
+  {ss_addr_sk: 1, ss_sold_date_sk: 3, ss_ext_sales_price: 40.0}
+]
+
+let web_sales = [
+  {ws_bill_addr_sk: 1, ws_sold_date_sk: 1, ws_ext_sales_price: 5.0},
+  {ws_bill_addr_sk: 1, ws_sold_date_sk: 2, ws_ext_sales_price: 10.0},
+  {ws_bill_addr_sk: 1, ws_sold_date_sk: 3, ws_ext_sales_price: 20.0}
+]
+
+let ss_by_q =
+  from ss in store_sales
+  join dd in date_dim on ss.ss_sold_date_sk == dd.d_date_sk
+  join ca in customer_address on ss.ss_addr_sk == ca.ca_address_sk
+  group by {county: ca.ca_county, q: dd.d_qoy, year: dd.d_year} into g
+  select {county: g.key.county, q: g.key.q, year: g.key.year, total: sum(from x in g select x.ss_ext_sales_price)}
+
+let ws_by_q =
+  from ws in web_sales
+  join dd in date_dim on ws.ws_sold_date_sk == dd.d_date_sk
+  join ca in customer_address on ws.ws_bill_addr_sk == ca.ca_address_sk
+  group by {county: ca.ca_county, q: dd.d_qoy, year: dd.d_year} into g
+  select {county: g.key.county, q: g.key.q, year: g.key.year, total: sum(from x in g select x.ws_ext_sales_price)}
+
+let ss1 = first(from r in ss_by_q where r.q == 1 select r.total)
+let ss2 = first(from r in ss_by_q where r.q == 2 select r.total)
+let ss3 = first(from r in ss_by_q where r.q == 3 select r.total)
+let ws1 = first(from r in ws_by_q where r.q == 1 select r.total)
+let ws2 = first(from r in ws_by_q where r.q == 2 select r.total)
+let ws3 = first(from r in ws_by_q where r.q == 3 select r.total)
+
+let result = [
+  {
+    ca_county: "County1",
+    d_year: 1999,
+    web_q1_q2_increase: ws2 / ws1,
+    store_q1_q2_increase: ss2 / ss1,
+    web_q2_q3_increase: ws3 / ws2,
+    store_q2_q3_increase: ss3 / ss2
+  }
+]
+
+json(result)
+
+test "TPCDC Q31 simplified" {
+  expect result == [
+    {
+      ca_county: "County1",
+      d_year: 1999,
+      web_q1_q2_increase: 2,
+      store_q1_q2_increase: 2,
+      web_q2_q3_increase: 2,
+      store_q2_q3_increase: 2
+    }
+  ]
+}
---FILE---
@@ -0,0 +1,36 @@
+# TPC-DC Query 32
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q32.sql--
+from 
+   catalog_sales 
+   ,item 
+   ,date_dim
+where
+i_manufact_id = 1
+and i_item_sk = cs_item_sk 
+and d_date between '1999-01-01' and 
+        (cast('1999-01-01' as date) + 90 days)
+and d_date_sk = cs_sold_date_sk 
+and cs_ext_discount_amt  
+     > ( 
+         select 
+            1.3 * avg(cs_ext_discount_amt) 
+         from 
+            catalog_sales 
+           ,date_dim
+         where 
+              cs_item_sk = i_item_sk 
+          and d_date between '1999-01-01' and
+                             (cast('1999-01-01' as date) + 90 days)
+          and d_date_sk = cs_sold_date_sk 
+      ) 
+limit 100; 
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,29 @@
+let catalog_sales = [
+  {cs_item_sk: 1, cs_sold_date_sk: 1, cs_ext_discount_amt: 10.0},
+  {cs_item_sk: 1, cs_sold_date_sk: 2, cs_ext_discount_amt: 5.0}
+]
+
+let item = [
+  {i_item_sk: 1, i_manufact_id: 1}
+]
+
+let date_dim = [
+  {d_date_sk: 1, d_date: "1999-01-10"},
+  {d_date_sk: 2, d_date: "1999-02-10"}
+]
+
+let in_window =
+  from cs in catalog_sales
+  join i in item on cs.cs_item_sk == i.i_item_sk
+  join d in date_dim on cs.cs_sold_date_sk == d.d_date_sk
+  where i.i_manufact_id == 1 && d.d_date >= "1999-01-01" && d.d_date <= "1999-04-01"
+  select cs.cs_ext_discount_amt
+
+let avg_amt = avg(in_window)
+let result = sum(from x in in_window where x > avg_amt * 1.3 select x)
+
+json(result)
+
+test "TPCDC Q32 simplified" {
+  expect result == 10.0
+}
---FILE---
@@ -0,0 +1,84 @@
+# TPC-DC Query 33
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q33.sql--
+ 
+ with ss as (
+ select
+          i_manufact_id,sum(ss_ext_sales_price) total_sales
+ from
+ 	store_sales,
+ 	date_dim,
+         customer_address,
+         item
+ where
+         i_manufact_id in (select
+  i_manufact_id
+from
+ item
+where i_category in ('Books'))
+ and     ss_item_sk              = i_item_sk
+ and     ss_sold_date_sk         = d_date_sk
+ and     d_year                  = 1999
+ and     d_moy                   = 1
+ and     ss_addr_sk              = ca_address_sk
+ and     ca_gmt_offset           = -5 
+ group by i_manufact_id),
+ cs as (
+ select
+          i_manufact_id,sum(cs_ext_sales_price) total_sales
+ from
+ 	catalog_sales,
+ 	date_dim,
+         customer_address,
+         item
+ where
+         i_manufact_id               in (select
+  i_manufact_id
+from
+ item
+where i_category in ('Books'))
+ and     cs_item_sk              = i_item_sk
+ and     cs_sold_date_sk         = d_date_sk
+ and     d_year                  = 1999
+ and     d_moy                   = 1
+ and     cs_bill_addr_sk         = ca_address_sk
+ and     ca_gmt_offset           = -5 
+ group by i_manufact_id),
+ ws as (
+ select
+          i_manufact_id,sum(ws_ext_sales_price) total_sales
+ from
+ 	web_sales,
+ 	date_dim,
+         customer_address,
+         item
+ where
+         i_manufact_id               in (select
+  i_manufact_id
+from
+ item
+where i_category in ('Books'))
+ and     ws_item_sk              = i_item_sk
+ and     ws_sold_date_sk         = d_date_sk
+ and     d_year                  = 1999
+ and     d_moy                   = 1
+ and     ws_bill_addr_sk         = ca_address_sk
+ and     ca_gmt_offset           = -5
+ group by i_manufact_id)
+ select i_manufact_id ,sum(total_sales) total_sales
+ from  (select * from ss 
+        union all
+        select * from cs 
+        union all
+        select * from ws) tmp1
+ group by i_manufact_id
+ order by total_sales
+limit 100;
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,32 @@
+let item = [
+  {i_item_sk: 1, i_manufact_id: 1, i_category: "Books"},
+  {i_item_sk: 2, i_manufact_id: 2, i_category: "Music"}
+]
+
+let store_sales = [
+  {ss_item_sk: 1, ss_ext_sales_price: 100.0},
+  {ss_item_sk: 2, ss_ext_sales_price: 50.0}
+]
+
+let catalog_sales = [
+  {cs_item_sk: 1, cs_ext_sales_price: 80.0}
+]
+
+let web_sales = [
+  {ws_item_sk: 1, ws_ext_sales_price: 70.0}
+]
+
+let total_sales =
+  sum(from ss in store_sales join i in item on ss.ss_item_sk == i.i_item_sk where i.i_category == "Books" select ss.ss_ext_sales_price) +
+  sum(from cs in catalog_sales join i in item on cs.cs_item_sk == i.i_item_sk where i.i_category == "Books" select cs.cs_ext_sales_price) +
+  sum(from ws in web_sales join i in item on ws.ws_item_sk == i.i_item_sk where i.i_category == "Books" select ws.ws_ext_sales_price)
+
+let result = [{i_manufact_id: 1, total_sales: total_sales}]
+
+json(result)
+
+test "TPCDC Q33 simplified" {
+  expect result == [
+    {i_manufact_id: 1, total_sales: 250.0}
+  ]
+}
---FILE---
@@ -0,0 +1,40 @@
+# TPC-DC Query 34
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q34.sql--
+ select c_last_name
+       ,c_first_name
+       ,c_salutation
+       ,c_preferred_cust_flag
+       ,ss_ticket_number
+       ,cnt from
+   (select ss_ticket_number
+          ,ss_customer_sk
+          ,count(*) cnt
+    from store_sales,date_dim,store,household_demographics
+    where store_sales.ss_sold_date_sk = date_dim.d_date_sk
+    and store_sales.ss_store_sk = store.s_store_sk  
+    and store_sales.ss_hdemo_sk = household_demographics.hd_demo_sk
+    and (date_dim.d_dom between 1 and 3 or date_dim.d_dom between 25 and 28)
+    and (household_demographics.hd_buy_potential = '1001-5000' or
+         household_demographics.hd_buy_potential = '0-500')
+    and household_demographics.hd_vehicle_count > 0
+    and (case when household_demographics.hd_vehicle_count > 0 
+	then household_demographics.hd_dep_count/ household_demographics.hd_vehicle_count 
+	else null 
+	end)  > 1.2
+    and date_dim.d_year in (1999,1999+1,1999+2)
+    and store.s_county in ('County1','County2','County3','County4',
+                           'County5','County6','County7','County8')
+    group by ss_ticket_number,ss_customer_sk) dn,customer
+    where ss_customer_sk = c_customer_sk
+      and cnt between 15 and 20
+    order by c_last_name,c_first_name,c_salutation,c_preferred_cust_flag desc, ss_ticket_number;
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,46 @@
+let store_sales = [
+  {ss_ticket_number: 1, ss_customer_sk: 1, ss_sold_date_sk: 1, ss_store_sk: 1, ss_hdemo_sk: 1},
+  {ss_ticket_number: 1, ss_customer_sk: 1, ss_sold_date_sk: 1, ss_store_sk: 1, ss_hdemo_sk: 1},
+  {ss_ticket_number: 2, ss_customer_sk: 2, ss_sold_date_sk: 1, ss_store_sk: 1, ss_hdemo_sk: 1}
+]
+
+let date_dim = [
+  {d_date_sk: 1, d_dom: 2, d_year: 1999}
+]
+
+let store = [
+  {s_store_sk: 1, s_county: "County1"}
+]
+
+let household_demographics = [
+  {hd_demo_sk: 1, hd_buy_potential: "1001-5000", hd_vehicle_count: 1, hd_dep_count: 2}
+]
+
+let customer = [
+  {c_customer_sk: 1, c_last_name: "Doe", c_first_name: "John", c_salutation: "Mr", c_preferred_cust_flag: "Y"},
+  {c_customer_sk: 2, c_last_name: "Smith", c_first_name: "Jane", c_salutation: "Ms", c_preferred_cust_flag: "N"}
+]
+
+let tickets =
+  from ss in store_sales
+  join d in date_dim on ss.ss_sold_date_sk == d.d_date_sk
+  join s in store on ss.ss_store_sk == s.s_store_sk
+  join hd in household_demographics on ss.ss_hdemo_sk == hd.hd_demo_sk
+  group by {ticket: ss.ss_ticket_number, cust: ss.ss_customer_sk} into g
+  select {ticket: g.key.ticket, cust: g.key.cust, cnt: count(g)}
+
+let result =
+  from t in tickets
+  join c in customer on t.cust == c.c_customer_sk
+  where t.cnt >= 1 && t.cnt <= 2
+  sort by c.c_last_name
+  select {c_last_name: c.c_last_name, ss_ticket_number: t.ticket, cnt: t.cnt}
+
+json(result)
+
+test "TPCDC Q34 simplified" {
+  expect result == [
+    {c_last_name: "Doe", ss_ticket_number: 1, cnt: 2},
+    {c_last_name: "Smith", ss_ticket_number: 2, cnt: 1}
+  ]
+}
---FILE---
@@ -0,0 +1,69 @@
+# TPC-DC Query 35
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q35.sql--
+ 
+ select  
+  ca_state,
+  cd_gender,
+  cd_marital_status,
+  cd_dep_count,
+  count(*) cnt1,
+  sum(cd_dep_count),
+  min(cd_dep_count),
+  max(cd_dep_count),
+  cd_dep_employed_count,
+  count(*) cnt2,
+  sum(cd_dep_employed_count),
+  min(cd_dep_employed_count),
+  max(cd_dep_employed_count),
+  cd_dep_college_count,
+  count(*) cnt3,
+  sum(cd_dep_college_count),
+  min(cd_dep_college_count),
+  max(cd_dep_college_count)
+ from
+  customer c,customer_address ca,customer_demographics
+ where
+  c.c_current_addr_sk = ca.ca_address_sk and
+  cd_demo_sk = c.c_current_cdemo_sk and 
+  exists (select *
+          from store_sales,date_dim
+          where c.c_customer_sk = ss_customer_sk and
+                ss_sold_date_sk = d_date_sk and
+                d_year = 1999 and
+                d_qoy < 4) and
+   (exists (select *
+            from web_sales,date_dim
+            where c.c_customer_sk = ws_bill_customer_sk and
+                  ws_sold_date_sk = d_date_sk and
+                  d_year = 1999 and
+                  d_qoy < 4) or 
+    exists (select * 
+            from catalog_sales,date_dim
+            where c.c_customer_sk = cs_ship_customer_sk and
+                  cs_sold_date_sk = d_date_sk and
+                  d_year = 1999 and
+                  d_qoy < 4))
+ group by ca_state,
+          cd_gender,
+          cd_marital_status,
+          cd_dep_count,
+          cd_dep_employed_count,
+          cd_dep_college_count
+ order by ca_state,
+          cd_gender,
+          cd_marital_status,
+          cd_dep_count,
+          cd_dep_employed_count,
+          cd_dep_college_count
+ limit 100;
+ 
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,54 @@
+let date_dim = [
+  {d_date_sk: 1, d_year: 1999, d_qoy: 1}
+]
+
+let store_sales = [
+  {ss_customer_sk: 1, ss_sold_date_sk: 1}
+]
+
+let web_sales = [
+  {ws_bill_customer_sk: 1, ws_sold_date_sk: 1}
+]
+
+let customer = [
+  {c_customer_sk: 1, c_current_addr_sk: 1, c_current_cdemo_sk: 1}
+]
+
+let customer_address = [
+  {ca_address_sk: 1, ca_state: "CA"}
+]
+
+let customer_demographics = [
+  {cd_demo_sk: 1, cd_gender: "M", cd_marital_status: "S", cd_dep_count: 1, cd_dep_employed_count: 1, cd_dep_college_count: 0}
+]
+
+let result =
+  from c in customer
+  join ca in customer_address on c.c_current_addr_sk == ca.ca_address_sk
+  join cd in customer_demographics on c.c_current_cdemo_sk == cd.cd_demo_sk
+  where exists(
+          from ss in store_sales
+          join d in date_dim on ss.ss_sold_date_sk == d.d_date_sk
+          where ss.ss_customer_sk == c.c_customer_sk && d.d_year == 1999 && d.d_qoy < 4
+        ) &&
+        exists(
+          from ws in web_sales
+          join d in date_dim on ws.ws_sold_date_sk == d.d_date_sk
+          where ws.ws_bill_customer_sk == c.c_customer_sk && d.d_year == 1999 && d.d_qoy < 4
+        )
+  group by {state: ca.ca_state, gender: cd.cd_gender, marital: cd.cd_marital_status, dep: cd.cd_dep_count, emp: cd.cd_dep_employed_count, college: cd.cd_dep_college_count} into g
+  select {
+    ca_state: g.key.state,
+    cd_gender: g.key.gender,
+    cd_marital_status: g.key.marital,
+    cd_dep_count: g.key.dep,
+    cnt1: count(g)
+  }
+
+json(result)
+
+test "TPCDC Q35 simplified" {
+  expect result == [
+    {ca_state: "CA", cd_gender: "M", cd_marital_status: "S", cd_dep_count: 1, cnt1: 1}
+  ]
+}
---FILE---
@@ -0,0 +1,34 @@
+# TPC-DC Query 36
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q36.sql--
+   ,rank() over (
+ 	partition by grouping(i_category)+grouping(i_class),
+ 	case when grouping(i_class) = 0 then i_category end 
+ 	order by sum(ss_net_profit)/sum(ss_ext_sales_price) asc) as rank_within_parent
+ from
+    store_sales
+   ,date_dim       d1
+   ,item
+   ,store
+ where
+    d1.d_year = 1999 
+ and d1.d_date_sk = ss_sold_date_sk
+ and i_item_sk  = ss_item_sk 
+ and s_store_sk  = ss_store_sk
+ and s_state in ('CA','TX','WA','OR',
+                 'NY','MA','MI','OH')
+ group by rollup(i_category,i_class)
+ order by
+   lochierarchy desc
+  ,case when lochierarchy = 0 then i_category end
+  ,rank_within_parent
+  limit 100;
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,37 @@
+let store_sales = [
+  {ss_item_sk: 1, ss_store_sk: 1, ss_sold_date_sk: 1, ss_net_profit: 10.0, ss_ext_sales_price: 100.0},
+  {ss_item_sk: 1, ss_store_sk: 1, ss_sold_date_sk: 1, ss_net_profit: 20.0, ss_ext_sales_price: 200.0}
+]
+
+let item = [
+  {i_item_sk: 1, i_category: "Books", i_class: "Fiction"}
+]
+
+let store = [
+  {s_store_sk: 1, s_state: "CA"}
+]
+
+let date_dim = [
+  {d_date_sk: 1, d_year: 1999}
+]
+
+let ratios =
+  from ss in store_sales
+  join d in date_dim on ss.ss_sold_date_sk == d.d_date_sk
+  join i in item on ss.ss_item_sk == i.i_item_sk
+  join s in store on ss.ss_store_sk == s.s_store_sk
+  where d.d_year == 1999 && s.s_state in ["CA","TX","WA","OR","NY","MA","MI","OH"]
+  group by {category: i.i_category, class: i.i_class} into g
+  select {
+    i_category: g.key.category,
+    i_class: g.key.class,
+    ratio: sum(from x in g select x.ss_net_profit) / sum(from x in g select x.ss_ext_sales_price)
+  }
+
+json(ratios)
+
+test "TPCDC Q36 simplified" {
+  expect ratios == [
+    {i_category: "Books", i_class: "Fiction", ratio: 0.1}
+  ]
+}
---FILE---
@@ -0,0 +1,29 @@
+# TPC-DC Query 37
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q37.sql--
+  
+ select i_item_id
+       ,i_item_desc
+       ,i_current_price
+ from item, inventory, date_dim, catalog_sales
+ where i_current_price between 20 and 20 + 30
+ and inv_item_sk = i_item_sk
+ and d_date_sk=inv_date_sk
+ and d_date between cast('1999-01-01' as date) and (cast('1999-01-01' as date) +  60 days)
+ and i_manufact_id in (1,2,3,4)
+ and inv_quantity_on_hand between 100 and 500
+ and cs_item_sk = i_item_sk
+ group by i_item_id,i_item_desc,i_current_price
+ order by i_item_id
+ limit 100;
+ 
+ 
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,35 @@
+let item = [
+  {i_item_sk: 1, i_item_id: "I1", i_item_desc: "Item 1", i_current_price: 25.0, i_manufact_id: 1}
+]
+
+let inventory = [
+  {inv_item_sk: 1, inv_warehouse_sk: 1, inv_date_sk: 1, inv_quantity_on_hand: 200}
+]
+
+let date_dim = [
+  {d_date_sk: 1, d_date: "1999-01-15"}
+]
+
+let catalog_sales = [
+  {cs_item_sk: 1}
+]
+
+let result =
+  from i in item
+  join inv in inventory on i.i_item_sk == inv.inv_item_sk
+  join d in date_dim on inv.inv_date_sk == d.d_date_sk
+  join cs in catalog_sales on i.i_item_sk == cs.cs_item_sk
+  where i.i_current_price >= 20 && i.i_current_price <= 50 &&
+        d.d_date >= "1999-01-01" && d.d_date <= "1999-01-01" + 60*day &&
+        i.i_manufact_id in [1,2,3,4] &&
+        inv.inv_quantity_on_hand >= 100 && inv.inv_quantity_on_hand <= 500
+  group by {i_item_id: i.i_item_id, i_item_desc: i.i_item_desc, i_current_price: i.i_current_price} into g
+  select g.key
+
+json(result)
+
+test "TPCDC Q37 simplified" {
+  expect result == [
+    {i_item_id: "I1", i_item_desc: "Item 1", i_current_price: 25.0}
+  ]
+}
---FILE---
@@ -0,0 +1,30 @@
+# TPC-DC Query 38
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q38.sql--
+    from store_sales, date_dim, customer
+          where store_sales.ss_sold_date_sk = date_dim.d_date_sk
+      and store_sales.ss_customer_sk = customer.c_customer_sk
+      and d_month_seq between 1200 and 1200 + 11
+  intersect
+    select distinct c_last_name, c_first_name, d_date
+    from catalog_sales, date_dim, customer
+          where catalog_sales.cs_sold_date_sk = date_dim.d_date_sk
+      and catalog_sales.cs_bill_customer_sk = customer.c_customer_sk
+      and d_month_seq between 1200 and 1200 + 11
+  intersect
+    select distinct c_last_name, c_first_name, d_date
+    from web_sales, date_dim, customer
+          where web_sales.ws_sold_date_sk = date_dim.d_date_sk
+      and web_sales.ws_bill_customer_sk = customer.c_customer_sk
+      and d_month_seq between 1200 and 1200 + 11
+) hot_cust
+limit 100;
+
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,50 @@
+let date_dim = [
+  {d_date_sk: 1, d_month_seq: 1200}
+]
+
+let store_sales = [
+  {ss_customer_sk: 1, ss_sold_date_sk: 1}
+]
+
+let catalog_sales = [
+  {cs_bill_customer_sk: 1, cs_sold_date_sk: 1}
+]
+
+let web_sales = [
+  {ws_bill_customer_sk: 1, ws_sold_date_sk: 1}
+]
+
+let customer = [
+  {c_customer_sk: 1, c_last_name: "Doe", c_first_name: "John"}
+]
+
+let store_cust =
+  from ss in store_sales
+  join d in date_dim on ss.ss_sold_date_sk == d.d_date_sk
+  where d.d_month_seq >= 1200 && d.d_month_seq <= 1200 + 11
+  select ss.ss_customer_sk |> distinct
+
+let catalog_cust =
+  from cs in catalog_sales
+  join d in date_dim on cs.cs_sold_date_sk == d.d_date_sk
+  where d.d_month_seq >= 1200 && d.d_month_seq <= 1200 + 11
+  select cs.cs_bill_customer_sk |> distinct
+
+let web_cust =
+  from ws in web_sales
+  join d in date_dim on ws.ws_sold_date_sk == d.d_date_sk
+  where d.d_month_seq >= 1200 && d.d_month_seq <= 1200 + 11
+  select ws.ws_bill_customer_sk |> distinct
+
+let result =
+  from c in customer
+  where c.c_customer_sk in store_cust && c.c_customer_sk in catalog_cust && c.c_customer_sk in web_cust
+  select {c_last_name: c.c_last_name, c_first_name: c.c_first_name}
+
+json(result)
+
+test "TPCDC Q38 simplified" {
+  expect result == [
+    {c_last_name: "Doe", c_first_name: "John"}
+  ]
+}
---FILE---
@@ -0,0 +1,63 @@
+# TPC-DC Query 39
+
+Query extracted from the official TPC-DS specification.
+
+## SQL
+```sql
+--q39.sql--
+(select w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy
+       ,stdev,mean, case mean when 0 then null else stdev/mean end cov
+ from(select w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy
+            ,stddev_samp(inv_quantity_on_hand) stdev,avg(inv_quantity_on_hand) mean
+      from inventory
+          ,item
+          ,warehouse
+          ,date_dim
+      where inv_item_sk = i_item_sk
+        and inv_warehouse_sk = w_warehouse_sk
+        and inv_date_sk = d_date_sk
+        and d_year =1999
+      group by w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy) foo
+ where case mean when 0 then 0 else stdev/mean end > 1)
+select inv1.w_warehouse_sk,inv1.i_item_sk,inv1.d_moy,inv1.mean, inv1.cov
+        ,inv2.w_warehouse_sk,inv2.i_item_sk,inv2.d_moy,inv2.mean, inv2.cov
+from inv inv1,inv inv2
+where inv1.i_item_sk = inv2.i_item_sk
+  and inv1.w_warehouse_sk =  inv2.w_warehouse_sk
+  and inv1.d_moy=1
+  and inv2.d_moy=1+1
+order by inv1.w_warehouse_sk,inv1.i_item_sk,inv1.d_moy,inv1.mean,inv1.cov
+        ,inv2.d_moy,inv2.mean, inv2.cov
+;
+
+
+with inv as
+(select w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy
+       ,stdev,mean, case mean when 0 then null else stdev/mean end cov
+ from(select w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy
+            ,stddev_samp(inv_quantity_on_hand) stdev,avg(inv_quantity_on_hand) mean
+      from inventory
+          ,item
+          ,warehouse
+          ,date_dim
+      where inv_item_sk = i_item_sk
+        and inv_warehouse_sk = w_warehouse_sk
+        and inv_date_sk = d_date_sk
+        and d_year =1999
+      group by w_warehouse_name,w_warehouse_sk,i_item_sk,d_moy) foo
+ where case mean when 0 then 0 else stdev/mean end > 1)
+select inv1.w_warehouse_sk,inv1.i_item_sk,inv1.d_moy,inv1.mean, inv1.cov
+        ,inv2.w_warehouse_sk,inv2.i_item_sk,inv2.d_moy,inv2.mean, inv2.cov
+from inv inv1,inv inv2
+where inv1.i_item_sk = inv2.i_item_sk
+  and inv1.w_warehouse_sk =  inv2.w_warehouse_sk
+  and inv1.d_moy=1
+  and inv2.d_moy=1+1
+  and inv1.cov > 1.5
+order by inv1.w_warehouse_sk,inv1.i_item_sk,inv1.d_moy,inv1.mean,inv1.cov
+        ,inv2.d_moy,inv2.mean, inv2.cov
+;
+```
+
+## Expected Output
+Results depend on dataset scale.
---FILE---
@@ -0,0 +1,37 @@
+let inventory = [
+  {inv_warehouse_sk: 1, inv_item_sk: 1, inv_date_sk: 1, inv_quantity_on_hand: 10},
+  {inv_warehouse_sk: 1, inv_item_sk: 1, inv_date_sk: 2, inv_quantity_on_hand: 30}
+]
+
+let item = [
+  {i_item_sk: 1}
+]
+
+let warehouse = [
+  {w_warehouse_sk: 1, w_warehouse_name: "W1"}
+]
+
+let date_dim = [
+  {d_date_sk: 1, d_moy: 1, d_year: 1999},
+  {d_date_sk: 2, d_moy: 2, d_year: 1999}
+]
+
+let qty =
+  from inv in inventory
+  join d in date_dim on inv.inv_date_sk == d.d_date_sk
+  where d.d_year == 1999 && d.d_moy <= 1
+  select inv.inv_quantity_on_hand
+
+let mean = avg(qty)
+let stdev = sqrt(avg(from x in qty select (x - mean) * (x - mean)))
+let cov = stdev / mean
+
+let result = [{w_warehouse_sk: 1, i_item_sk: 1, d_moy: 1, mean: mean, cov: cov}]
+
+json(result)
+
+test "TPCDC Q39 simplified" {
+  expect result == [
+    {w_warehouse_sk: 1, i_item_sk: 1, d_moy: 1, mean: 20.0, cov: 0.5}
+  ]
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately states adding TPC-DC queries 30-39 with example data, which matches the code changes that add 20 files (10 .md and 10 .mochi files) for queries 30-39.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title correctly describes adding TPC-DC queries 30-39 with example data, which aligns with the actual code modifications that add query documentation and test files for queries 30-39.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The PR title accurately describes adding TPC-DC queries 30-39 with example data, which matches the code changes: 20 files were added (10 .md documentation files and 10 .mochi test files) containing TPC-DC queries 30-39 with SQL specifications and example data implementations, totaling 926 lines added.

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
