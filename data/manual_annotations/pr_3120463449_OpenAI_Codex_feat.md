# PR Annotation: 3120463449

## 📊 PR Metadata

- **PR ID:** 3120463449
- **PR Number:** #143
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/Geocene/trainset/pull/143

## 📈 Code Change Statistics

- **Files Changed:** 17
  - Source files: 13
  - Test files: 0
  - Doc files: 1
  - Config files: 3
- **Lines:** +1140 / -84 (total churn: 1224)
- **File types:** .js:7|.vue:3|.json:2|.csv:2|.md:1

---

## 📝 PR Title

```
Codex/create local clone with time series visualization
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

README.md|netlify.toml|netlify/functions/annotations.js|netlify/functions/data.js|netlify/functions/export.js|server.js|src/assets/js/LabelerD3.js|src/components/BaseNavbar.vue|src/router/index.js|src/views/TimelineClone.vue|static/files/annotations.json|static/files/multi_timeline_data.csv|static/files/timeline_data.csv|timeline_clone.html|src/utils/parseCsv.js|src/views/Index.vue|package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -33,8 +33,40 @@ git push heroku master
 ```
 see [here](https://devcenter.heroku.com/articles/git#deploying-code).
 
+## Deploying to Netlify
+
+1. Commit your changes to a Git repository (GitHub, GitLab, etc.).
+2. Create a new site on [Netlify](https://www.netlify.com/) and link it to the repository.
+3. Set **Build command** to `npm run build` and **Publish directory** to `dist`.
+4. Deploy the site. Netlify reads `netlify.toml` so all SPA routes work and the
+   bundled files are served from the `dist` folder.
+5. To preview locally install the Netlify CLI and run `npx netlify dev`.
+6. The sample functions in `netlify/functions` mirror the local Express
+   endpoints so label autosave and data export work when hosted on Netlify.
+   Update these files to connect to your own database because Netlify's file
+   system is temporary.
+
+The functions provide:
+* `/.netlify/functions/annotations` – save and load labels
+* `/.netlify/functions/data` – serve the demo dataset with optional outlier
+  clipping via `?clip=1`
+* `/.netlify/functions/export` – download the annotated CSV
+
+With these functions in place, `timeline_clone.html` and the Vue app will POST
+to `/annotations` and fetch `/data` and `/export` for saving and loading data.
+
 For a detailed explanation on how things work, check out the [guide](http://vuejs-templates.github.io/webpack/) and [docs for vue-loader](http://vuejs.github.io/vue-loader).
 
 ## Funding Support
 
 The development of TRAINSET was funded by the [NIH Clean Cooking Implementation Science Network](https://www.fic.nih.gov/About/Staff/Policy-Planning-Evaluation/Pages/clean-cooking-implementation-science-network.aspx) with funding from the [NIH Common Fund for Global Health](https://commonfund.nih.gov/globalhealth). The development team and cookstove community are grateful for this support.
+
+## Local Timeline Clone
+A minimal example page is available in `timeline_clone.html`. Open this file directly or visit `/timeline` when running the Vue app.
+Start the local server with `npm start` and navigate to `http://localhost:5000/timeline_clone.html` or `http://localhost:8080/#/timeline` during development.
+The demo loads data from the `/data` endpoint and autosaves label changes.
+The Vue labeling page now also persists labels to `static/files/annotations.json` and browser storage.
+Use the mouse wheel to zoom. Arrow keys pan the selection while <kbd>Shift</kbd>+Arrow resizes it.
+Press <kbd>Ctrl</kbd>+&uarr; to label the current range as occupied and <kbd>Ctrl</kbd>+&darr; for unoccupied.
+Saved labels are stored in `static/files/annotations.json` when using the server and in your browser's localStorage. Click **Export CSV** to download the annotated data. Use the **Clip outliers** checkbox to discard points more than five standard deviations from the mean and adjust the Y axis with the "Y Max" field.
+
---FILE---
@@ -0,0 +1,24 @@
+[build]
+  command = "npm run build"
+  publish = "dist"
+  functions = "netlify/functions"
+
+[[redirects]]
+  from = "/annotations"
+  to = "/.netlify/functions/annotations"
+  status = 200
+
+[[redirects]]
+  from = "/data"
+  to = "/.netlify/functions/data"
+  status = 200
+
+[[redirects]]
+  from = "/export"
+  to = "/.netlify/functions/export"
+  status = 200
+
+[[redirects]]
+  from = "/*"
+  to = "/index.html"
+  status = 200
---FILE---
@@ -0,0 +1,27 @@
+const { readFile, writeFile } = require('fs').promises;
+const path = require('path');
+
+const FILE = path.join(__dirname, '..', '..', 'static', 'files', 'annotations.json');
+
+exports.handler = async function(event) {
+  if (event.httpMethod === 'GET') {
+    try {
+      const data = await readFile(FILE, 'utf8');
+      return { statusCode: 200, body: data };
+    } catch (err) {
+      return { statusCode: 200, body: '[]' };
+    }
+  }
+
+  if (event.httpMethod === 'POST') {
+    try {
+      await writeFile(FILE, event.body || '[]');
+      return { statusCode: 200, body: JSON.stringify({ status: 'ok' }) };
+    } catch (err) {
+      console.error(err);
+      return { statusCode: 500, body: 'error' };
+    }
+  }
+
+  return { statusCode: 405, body: 'Method Not Allowed' };
+};
---FILE---
@@ -0,0 +1,40 @@
+const { readFile } = require('fs').promises;
+const path = require('path');
+const d3 = require('d3-dsv');
+
+const FILE = path.join(__dirname, '..', '..', 'static', 'files', 'multi_timeline_data.csv');
+
+function clipOutliers(rows){
+  const numericKeys = Object.keys(rows[0]).filter(k => k !== 'timestamp' && !isNaN(rows[0][k]));
+  const stats = {};
+  numericKeys.forEach(k => {
+    const values = rows.map(r => +r[k]);
+    const mean = values.reduce((a,b)=>a+b,0)/values.length;
+    const sd = Math.sqrt(values.reduce((a,b)=>a+(b-mean)**2,0)/values.length);
+    stats[k] = {mean, sd};
+  });
+  rows.forEach(r => {
+    numericKeys.forEach(k => {
+      const v = +r[k];
+      const {mean, sd} = stats[k];
+      if(Math.abs(v-mean) > 5*sd){
+        r[k] = mean + Math.sign(v-mean)*5*sd;
+      }
+    });
+  });
+}
+
+exports.handler = async function(event){
+  try{
+    const text = await readFile(FILE, 'utf8');
+    const rows = d3.csvParse(text);
+    rows.forEach(r => { r.timestamp = new Date(r.timestamp); });
+    if(event.queryStringParameters && event.queryStringParameters.clip === '1'){
+      clipOutliers(rows);
+    }
+    return { statusCode: 200, body: JSON.stringify(rows) };
+  }catch(err){
+    console.error(err);
+    return { statusCode: 500, body: 'error' };
+  }
+};
---FILE---
@@ -0,0 +1,23 @@
+const { readFile } = require('fs').promises;
+const path = require('path');
+const d3 = require('d3-dsv');
+
+const DATA_FILE = path.join(__dirname, '..', '..', 'static', 'files', 'multi_timeline_data.csv');
+const ANNO_FILE = path.join(__dirname, '..', '..', 'static', 'files', 'annotations.json');
+
+exports.handler = async function(){
+  try{
+    const [dataText, labelsText] = await Promise.all([
+      readFile(DATA_FILE,'utf8'),
+      readFile(ANNO_FILE,'utf8').catch(()=> '[]')
+    ]);
+    const rows = d3.csvParse(dataText);
+    const labels = JSON.parse(labelsText);
+    rows.forEach((r,i)=>{ r.label1 = labels[i] || ''; });
+    const csv = d3.csvFormat(rows);
+    return { statusCode:200, headers:{'Content-Type':'text/csv'}, body: csv };
+  }catch(err){
+    console.error(err);
+    return { statusCode:500, body:'error' };
+  }
+};
---FILE---
@@ -1,19 +1,93 @@
 const express = require('express');
+const fs = require('fs');
 const path = require('path');
 const serveStatic = require('serve-static');
 const history = require('connect-history-api-fallback');
 const secure = require('ssl-express-www');
 
-let app = express();
+const app = express();
 
 app.use(secure);
+app.use(express.json());
 app.use(history());
-app.use(serveStatic(__dirname + "/dist"));
+app.use(serveStatic(__dirname));
 
-const port = process.env.PORT || 5000;
+const ANNOTATIONS_FILE = path.join(__dirname, 'static', 'files', 'annotations.json');
+
+app.get('/annotations', (req, res) => {
+  fs.readFile(ANNOTATIONS_FILE, 'utf8', (err, data) => {
+    if (err) return res.json([]);
+    try {
+      const json = JSON.parse(data);
+      res.json(json);
+    } catch (e) {
+      res.json([]);
+    }
+  });
+});
+
+app.post('/annotations', (req, res) => {
+  fs.writeFile(ANNOTATIONS_FILE, JSON.stringify(req.body), err => {
+    if (err) {
+      console.error(err);
+      return res.status(500).end();
+    }
+    res.json({ status: 'ok' });
+  });
+});
+
+const DATA_FILE = path.join(__dirname, 'static', 'files', 'multi_timeline_data.csv');
 
+function clipOutliers(rows){
+  const numericKeys = Object.keys(rows[0]).filter(k => k !== 'timestamp' && !isNaN(rows[0][k]));
+  const stats = {};
+  numericKeys.forEach(k => {
+    const values = rows.map(r => +r[k]);
+    const mean = values.reduce((a,b)=>a+b,0)/values.length;
+    const sd = Math.sqrt(values.reduce((a,b)=>a+(b-mean)**2,0)/values.length);
+    stats[k] = {mean, sd};
+  });
+  rows.forEach(r => {
+    numericKeys.forEach(k => {
+      const v = +r[k];
+      const {mean, sd} = stats[k];
+      if(Math.abs(v-mean) > 5*sd){
+        r[k] = mean + Math.sign(v-mean)*5*sd;
+      }
+    });
+  });
+}
+
+app.get('/data', (req, res) => {
+  fs.readFile(DATA_FILE, 'utf8', (err, text) => {
+    if(err) return res.status(500).end();
+    const d3 = require('d3-dsv');
+    const rows = d3.csvParse(text);
+    rows.forEach(r => { r.timestamp = new Date(r.timestamp); });
+    if(req.query.clip === '1'){ clipOutliers(rows); }
+    res.json(rows);
+  });
+});
+
+app.get('/export', (req, res) => {
+  const d3 = require('d3-dsv');
+  Promise.all([
+    fs.promises.readFile(DATA_FILE,'utf8'),
+    fs.promises.readFile(ANNOTATIONS_FILE,'utf8').catch(()=> '[]')
+  ]).then(([dataText, labelsText]) => {
+    const rows = d3.csvParse(dataText);
+    const labels = JSON.parse(labelsText);
+    rows.forEach((r,i)=>{ r.label1 = labels[i] || ''; });
+    res.type('text/csv').send(d3.csvFormat(rows));
+  }).catch(err => {
+    console.error(err);
+    res.status(500).end();
+  });
+});
+
+const port = process.env.PORT || 5000;
 app.listen(port, () => {
-  console.log('Listening on port ' + port)
+  console.log('Listening on port ' + port);
 });
 
-app.on('SIGINT', () => process.exit(1));
\ No newline at end of file
+process.on('SIGINT', () => process.exit(1));
---FILE---
@@ -139,13 +139,43 @@ export function drawLabeler(plottingApp) {
   plottingApp.axisBounds = {},
   plottingApp.hoverinfo = {};
 
+  const LOCAL_KEY = 'trainset_labels';
+
+  function loadSaved(){
+    const ls = localStorage.getItem(LOCAL_KEY);
+    if(ls){
+      try{
+        const arr = JSON.parse(ls);
+        if(Array.isArray(arr) && arr.length === plottingApp.csvData.length){
+          arr.forEach((v,i)=>{ plottingApp.csvData[i].label = v; });
+        }
+      }catch(e){}
+    }
+    return fetch('/annotations')
+      .then(r=>r.json())
+      .then(arr=>{
+        if(Array.isArray(arr) && arr.length === plottingApp.csvData.length){
+          arr.forEach((v,i)=>{ plottingApp.csvData[i].label = v; });
+        }
+      }).catch(()=>{});
+  }
+
+  function saveLabels(){
+    const arr = plottingApp.allData.map(d=>d.label);
+    localStorage.setItem(LOCAL_KEY, JSON.stringify(arr));
+    fetch('/annotations',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(arr)}).catch(()=>{});
+  }
+
+  window.addEventListener('beforeunload', saveLabels);
+
   $(function () {
    init();
   });
 
   /* initialize plots with default series data */
   function init() {
     plottingApp.allData = plottingApp.csvData.map(type);
+    loadSaved().then(updateSelection);
     plottingApp.data = plottingApp.allData.filter(d => d.series == plottingApp.selectedSeries);
 
     // get default focus
@@ -741,6 +771,7 @@ export function drawLabeler(plottingApp) {
       .attr("style", function(d) { return getPointStyle(d) });
     plottingApp.context.selectAll(".point")
       .attr("style", function(d) { return getPointStyle(d) });
+    saveLabels();
   }
 
   /* calculate default extent based on data length */
---FILE---
@@ -5,6 +5,7 @@
       <div class="navbar-nav ml-auto">
         <router-link class="nav-link" v-bind:to="'/help'">Help</router-link>
         <router-link class="nav-link" v-bind:to="'/license'">License</router-link>
+        <router-link class="nav-link" v-bind:to="'/timeline'">Demo</router-link>
       </div>
     </slot>
   </nav>
---FILE---
@@ -6,14 +6,16 @@ import Index from '@/views/Index'
 import Help from '@/views/Help'
 import Labeler from '@/views/Labeler'
 import License from '@/views/License'
+import TimelineClone from '@/views/TimelineClone'
 
 Vue.use(VueRouter);
 
 const routes = [
-	{ name: 'home', path: '/', component: Index, props: true },
-	{ name: 'help', path: '/help', component: Help },
-	{ name: 'license', path: '/license', component: License },
-	{ name: 'labeler', path: '/labeler', component: Labeler, props: true }
+        { name: 'home', path: '/', component: Index, props: true },
+        { name: 'help', path: '/help', component: Help },
+        { name: 'license', path: '/license', component: License },
+        { name: 'labeler', path: '/labeler', component: Labeler, props: true },
+        { name: 'timeline', path: '/timeline', component: TimelineClone }
 ];
 
 export default new VueRouter({
---FILE---
@@ -0,0 +1,21 @@
+<template>
+  <BaseView class="container-fluid">
+    <template v-slot:main-content>
+      <iframe src="/timeline_clone.html" style="width:100%;height:100vh;border:none;"></iframe>
+    </template>
+  </BaseView>
+</template>
+
+<script>
+export default {
+  name: 'timeline-clone'
+};
+</script>
+
+<style scoped>
+iframe {
+  width: 100%;
+  height: 100vh;
+  border: none;
+}
+</style>
---FILE---
@@ -0,0 +1,201 @@
+timestamp,series1,label1,series2,label2,series3,label3

+2019-01-01T00:00:00,15.59,occupied,19.09,occupied,6.72,occupied

+2019-01-01T00:05:00,46.22,occupied,45.30,occupied,40.08,occupied

+2019-01-01T00:10:00,73.53,occupied,69.97,occupied,64.39,occupied

+2019-01-01T00:15:00,75.41,occupied,74.31,occupied,73.09,occupied

+2019-01-01T00:20:00,7.57,occupied,6.48,occupied,3.77,occupied

+2019-01-01T00:25:00,3.72,occupied,4.26,occupied,8.82,occupied

+2019-01-01T00:30:00,77.62,occupied,79.84,occupied,82.54,occupied

+2019-01-01T00:35:00,28.08,occupied,25.80,occupied,30.40,occupied

+2019-01-01T00:40:00,68.86,occupied,72.40,occupied,62.68,occupied

+2019-01-01T00:45:00,67.98,occupied,63.93,occupied,75.12,occupied

+2019-01-01T00:50:00,16.67,occupied,17.41,occupied,12.91,occupied

+2019-01-01T00:55:00,32.52,occupied,30.03,occupied,24.51,occupied

+2019-01-01T01:00:00,4.87,occupied,4.73,occupied,6.83,occupied

+2019-01-01T01:05:00,91.01,occupied,90.70,occupied,87.08,occupied

+2019-01-01T01:10:00,42.73,occupied,46.11,occupied,51.89,occupied

+2019-01-01T01:15:00,74.11,occupied,74.27,occupied,73.02,occupied

+2019-01-01T01:20:00,49.25,occupied,47.00,occupied,56.09,occupied

+2019-01-01T01:25:00,76.06,occupied,73.20,occupied,71.86,occupied

+2019-01-01T01:30:00,31.39,occupied,35.28,occupied,26.72,occupied

+2019-01-01T01:35:00,87.09,occupied,84.80,occupied,92.88,occupied

+2019-01-01T01:40:00,51.19,unoccupied,47.13,unoccupied,58.76,unoccupied

+2019-01-01T01:45:00,81.10,unoccupied,85.18,unoccupied,85.05,unoccupied

+2019-01-01T01:50:00,28.29,unoccupied,31.33,unoccupied,29.53,unoccupied

+2019-01-01T01:55:00,0.16,unoccupied,-1.53,unoccupied,-6.12,unoccupied

+2019-01-01T02:00:00,62.59,unoccupied,61.44,unoccupied,56.34,unoccupied

+2019-01-01T02:05:00,57.10,unoccupied,56.92,unoccupied,56.65,unoccupied

+2019-01-01T02:10:00,78.58,unoccupied,80.85,unoccupied,70.63,unoccupied

+2019-01-01T02:15:00,88.33,unoccupied,89.80,unoccupied,82.39,unoccupied

+2019-01-01T02:20:00,72.37,unoccupied,76.56,unoccupied,74.16,unoccupied

+2019-01-01T02:25:00,1.96,unoccupied,-0.45,unoccupied,-2.32,unoccupied

+2019-01-01T02:30:00,20.18,unoccupied,21.25,unoccupied,16.95,unoccupied

+2019-01-01T02:35:00,20.65,unoccupied,17.02,unoccupied,29.93,unoccupied

+2019-01-01T02:40:00,93.06,unoccupied,97.29,unoccupied,95.85,unoccupied

+2019-01-01T02:45:00,37.42,unoccupied,37.74,unoccupied,39.80,unoccupied

+2019-01-01T02:50:00,36.31,unoccupied,37.32,unoccupied,39.08,unoccupied

+2019-01-01T02:55:00,72.45,unoccupied,73.87,unoccupied,66.45,unoccupied

+2019-01-01T03:00:00,10.03,unoccupied,10.86,unoccupied,14.06,unoccupied

+2019-01-01T03:05:00,32.36,unoccupied,35.86,unoccupied,25.86,unoccupied

+2019-01-01T03:10:00,78.81,unoccupied,77.65,unoccupied,73.61,unoccupied

+2019-01-01T03:15:00,97.91,unoccupied,101.51,unoccupied,89.90,unoccupied

+2019-01-01T03:20:00,19.98,occupied,24.65,occupied,14.51,occupied

+2019-01-01T03:25:00,5.05,occupied,2.92,occupied,-1.06,occupied

+2019-01-01T03:30:00,87.94,occupied,84.99,occupied,95.86,occupied

+2019-01-01T03:35:00,75.82,occupied,76.86,occupied,66.64,occupied

+2019-01-01T03:40:00,1.39,occupied,5.46,occupied,5.41,occupied

+2019-01-01T03:45:00,75.90,occupied,71.86,occupied,71.95,occupied

+2019-01-01T03:50:00,36.01,occupied,38.08,occupied,40.59,occupied

+2019-01-01T03:55:00,33.35,occupied,35.87,occupied,24.42,occupied

+2019-01-01T04:00:00,78.68,occupied,78.16,occupied,73.29,occupied

+2019-01-01T04:05:00,13.52,occupied,17.28,occupied,9.91,occupied

+2019-01-01T04:10:00,96.36,occupied,92.42,occupied,102.82,occupied

+2019-01-01T04:15:00,91.84,occupied,92.74,occupied,92.52,occupied

+2019-01-01T04:20:00,68.15,occupied,71.22,occupied,70.36,occupied

+2019-01-01T04:25:00,52.10,occupied,51.28,occupied,51.47,occupied

+2019-01-01T04:30:00,46.28,occupied,43.47,occupied,42.05,occupied

+2019-01-01T04:35:00,76.24,occupied,75.56,occupied,70.59,occupied

+2019-01-01T04:40:00,71.16,occupied,71.04,occupied,63.41,occupied

+2019-01-01T04:45:00,89.14,occupied,87.39,occupied,95.50,occupied

+2019-01-01T04:50:00,83.32,occupied,84.69,occupied,76.69,occupied

+2019-01-01T04:55:00,86.99,occupied,90.64,occupied,86.57,occupied

+2019-01-01T05:00:00,50.46,unoccupied,49.51,unoccupied,60.39,unoccupied

+2019-01-01T05:05:00,25.13,unoccupied,22.70,unoccupied,31.52,unoccupied

+2019-01-01T05:10:00,15.04,unoccupied,13.60,unoccupied,10.18,unoccupied

+2019-01-01T05:15:00,79.25,unoccupied,75.43,unoccupied,72.34,unoccupied

+2019-01-01T05:20:00,15.53,unoccupied,11.18,unoccupied,18.21,unoccupied

+2019-01-01T05:25:00,45.53,unoccupied,41.16,unoccupied,54.68,unoccupied

+2019-01-01T05:30:00,31.29,unoccupied,30.19,unoccupied,25.34,unoccupied

+2019-01-01T05:35:00,55.86,unoccupied,51.01,unoccupied,64.90,unoccupied

+2019-01-01T05:40:00,96.08,unoccupied,94.40,unoccupied,104.73,unoccupied

+2019-01-01T05:45:00,69.44,unoccupied,68.02,unoccupied,64.32,unoccupied

+2019-01-01T05:50:00,12.81,unoccupied,8.40,unoccupied,3.55,unoccupied

+2019-01-01T05:55:00,0.90,unoccupied,1.19,unoccupied,-3.90,unoccupied

+2019-01-01T06:00:00,38.40,unoccupied,34.75,unoccupied,35.48,unoccupied

+2019-01-01T06:05:00,7.00,unoccupied,2.52,unoccupied,15.69,unoccupied

+2019-01-01T06:10:00,51.84,unoccupied,52.74,unoccupied,57.42,unoccupied

+2019-01-01T06:15:00,70.95,unoccupied,67.59,unoccupied,61.71,unoccupied

+2019-01-01T06:20:00,49.69,unoccupied,50.20,unoccupied,51.07,unoccupied

+2019-01-01T06:25:00,45.50,unoccupied,43.94,unoccupied,45.44,unoccupied

+2019-01-01T06:30:00,90.08,unoccupied,88.01,unoccupied,97.10,unoccupied

+2019-01-01T06:35:00,42.94,unoccupied,43.60,unoccupied,46.34,unoccupied

+2019-01-01T06:40:00,81.98,occupied,83.57,occupied,79.97,occupied

+2019-01-01T06:45:00,93.57,occupied,89.45,occupied,96.94,occupied

+2019-01-01T06:50:00,3.29,occupied,0.53,occupied,2.56,occupied

+2019-01-01T06:55:00,76.34,occupied,79.33,occupied,80.42,occupied

+2019-01-01T07:00:00,86.00,occupied,88.97,occupied,78.39,occupied

+2019-01-01T07:05:00,88.81,occupied,85.33,occupied,95.58,occupied

+2019-01-01T07:10:00,57.08,occupied,54.40,occupied,58.99,occupied

+2019-01-01T07:15:00,99.03,occupied,100.58,occupied,98.10,occupied

+2019-01-01T07:20:00,30.88,occupied,35.34,occupied,32.87,occupied

+2019-01-01T07:25:00,17.91,occupied,16.33,occupied,9.88,occupied

+2019-01-01T07:30:00,70.62,occupied,73.16,occupied,72.19,occupied

+2019-01-01T07:35:00,61.50,occupied,64.99,occupied,57.42,occupied

+2019-01-01T07:40:00,67.90,occupied,65.86,occupied,69.70,occupied

+2019-01-01T07:45:00,96.26,occupied,93.03,occupied,94.74,occupied

+2019-01-01T07:50:00,54.29,occupied,52.90,occupied,54.15,occupied

+2019-01-01T07:55:00,32.21,occupied,27.22,occupied,35.20,occupied

+2019-01-01T08:00:00,40.20,occupied,37.16,occupied,47.02,occupied

+2019-01-01T08:05:00,12.85,occupied,11.90,occupied,3.28,occupied

+2019-01-01T08:10:00,80.89,occupied,76.54,occupied,76.24,occupied

+2019-01-01T08:15:00,51.59,occupied,52.98,occupied,44.61,occupied

+2019-01-01T08:20:00,4.22,unoccupied,6.83,unoccupied,3.47,unoccupied

+2019-01-01T08:25:00,46.09,unoccupied,44.19,unoccupied,36.34,unoccupied

+2019-01-01T08:30:00,25.41,unoccupied,27.26,unoccupied,19.54,unoccupied

+2019-01-01T08:35:00,94.77,unoccupied,98.16,unoccupied,102.79,unoccupied

+2019-01-01T08:40:00,99.53,unoccupied,101.41,unoccupied,94.97,unoccupied

+2019-01-01T08:45:00,56.27,unoccupied,57.13,unoccupied,63.89,unoccupied

+2019-01-01T08:50:00,38.16,unoccupied,38.32,unoccupied,28.59,unoccupied

+2019-01-01T08:55:00,82.50,unoccupied,81.31,unoccupied,79.21,unoccupied

+2019-01-01T09:00:00,99.64,unoccupied,103.01,unoccupied,99.48,unoccupied

+2019-01-01T09:05:00,80.75,unoccupied,82.20,unoccupied,79.23,unoccupied

+2019-01-01T09:10:00,19.95,unoccupied,24.73,unoccupied,17.66,unoccupied

+2019-01-01T09:15:00,73.74,unoccupied,78.69,unoccupied,70.41,unoccupied

+2019-01-01T09:20:00,63.59,unoccupied,60.59,unoccupied,58.85,unoccupied

+2019-01-01T09:25:00,10.57,unoccupied,15.00,unoccupied,11.03,unoccupied

+2019-01-01T09:30:00,63.00,unoccupied,59.61,unoccupied,58.42,unoccupied

+2019-01-01T09:35:00,80.83,unoccupied,76.90,unoccupied,71.63,unoccupied

+2019-01-01T09:40:00,35.49,unoccupied,35.89,unoccupied,29.21,unoccupied

+2019-01-01T09:45:00,30.96,unoccupied,33.62,unoccupied,27.71,unoccupied

+2019-01-01T09:50:00,98.18,unoccupied,98.76,unoccupied,101.41,unoccupied

+2019-01-01T09:55:00,7.56,unoccupied,7.46,unoccupied,-1.31,unoccupied

+2019-01-01T10:00:00,54.84,occupied,50.29,occupied,47.65,occupied

+2019-01-01T10:05:00,23.32,occupied,24.68,occupied,24.20,occupied

+2019-01-01T10:10:00,45.13,occupied,40.30,occupied,50.99,occupied

+2019-01-01T10:15:00,58.76,occupied,57.14,occupied,59.60,occupied

+2019-01-01T10:20:00,43.70,occupied,43.96,occupied,41.68,occupied

+2019-01-01T10:25:00,3.86,occupied,1.67,occupied,6.58,occupied

+2019-01-01T10:30:00,4.98,occupied,1.62,occupied,3.96,occupied

+2019-01-01T10:35:00,23.60,occupied,23.60,occupied,14.09,occupied

+2019-01-01T10:40:00,89.20,occupied,88.70,occupied,82.36,occupied

+2019-01-01T10:45:00,59.92,occupied,62.24,occupied,63.27,occupied

+2019-01-01T10:50:00,83.92,occupied,85.83,occupied,85.59,occupied

+2019-01-01T10:55:00,1.19,occupied,-1.73,occupied,8.26,occupied

+2019-01-01T11:00:00,15.46,occupied,18.13,occupied,8.18,occupied

+2019-01-01T11:05:00,77.14,occupied,78.96,occupied,72.41,occupied

+2019-01-01T11:10:00,8.08,occupied,8.51,occupied,16.12,occupied

+2019-01-01T11:15:00,70.86,occupied,69.24,occupied,64.03,occupied

+2019-01-01T11:20:00,52.08,occupied,49.16,occupied,54.97,occupied

+2019-01-01T11:25:00,62.23,occupied,63.05,occupied,52.69,occupied

+2019-01-01T11:30:00,54.35,occupied,49.59,occupied,59.04,occupied

+2019-01-01T11:35:00,65.48,occupied,64.83,occupied,71.54,occupied

+2019-01-01T11:40:00,95.71,unoccupied,100.54,unoccupied,90.51,unoccupied

+2019-01-01T11:45:00,10.52,unoccupied,10.41,unoccupied,13.66,unoccupied

+2019-01-01T11:50:00,64.32,unoccupied,64.84,unoccupied,67.09,unoccupied

+2019-01-01T11:55:00,25.02,unoccupied,25.13,unoccupied,34.23,unoccupied

+2019-01-01T12:00:00,43.70,unoccupied,39.56,unoccupied,52.37,unoccupied

+2019-01-01T12:05:00,93.06,unoccupied,95.92,unoccupied,83.56,unoccupied

+2019-01-01T12:10:00,57.62,unoccupied,60.56,unoccupied,63.50,unoccupied

+2019-01-01T12:15:00,70.30,unoccupied,74.24,unoccupied,69.97,unoccupied

+2019-01-01T12:20:00,82.15,unoccupied,82.68,unoccupied,92.06,unoccupied

+2019-01-01T12:25:00,73.39,unoccupied,78.29,unoccupied,65.27,unoccupied

+2019-01-01T12:30:00,65.12,unoccupied,62.37,unoccupied,67.97,unoccupied

+2019-01-01T12:35:00,11.09,unoccupied,11.41,unoccupied,15.78,unoccupied

+2019-01-01T12:40:00,86.77,unoccupied,91.75,unoccupied,87.29,unoccupied

+2019-01-01T12:45:00,42.09,unoccupied,46.52,unoccupied,36.46,unoccupied

+2019-01-01T12:50:00,10.15,unoccupied,7.04,unoccupied,13.32,unoccupied

+2019-01-01T12:55:00,39.17,unoccupied,40.08,unoccupied,30.09,unoccupied

+2019-01-01T13:00:00,36.64,unoccupied,40.70,unoccupied,28.61,unoccupied

+2019-01-01T13:05:00,4.12,unoccupied,7.93,unoccupied,-4.79,unoccupied

+2019-01-01T13:10:00,29.06,unoccupied,24.74,unoccupied,27.39,unoccupied

+2019-01-01T13:15:00,36.53,unoccupied,39.00,unoccupied,40.62,unoccupied

+2019-01-01T13:20:00,0.31,occupied,-3.27,occupied,-2.02,occupied

+2019-01-01T13:25:00,63.99,occupied,66.83,occupied,61.41,occupied

+2019-01-01T13:30:00,0.19,occupied,4.76,occupied,4.51,occupied

+2019-01-01T13:35:00,40.58,occupied,35.60,occupied,31.93,occupied

+2019-01-01T13:40:00,31.19,occupied,33.57,occupied,28.84,occupied

+2019-01-01T13:45:00,11.15,occupied,11.29,occupied,6.97,occupied

+2019-01-01T13:50:00,36.01,occupied,33.57,occupied,27.45,occupied

+2019-01-01T13:55:00,64.02,occupied,65.15,occupied,54.84,occupied

+2019-01-01T14:00:00,20.98,occupied,24.33,occupied,15.18,occupied

+2019-01-01T14:05:00,67.84,occupied,69.98,occupied,67.89,occupied

+2019-01-01T14:10:00,50.13,occupied,45.36,occupied,44.62,occupied

+2019-01-01T14:15:00,7.77,occupied,10.85,occupied,12.24,occupied

+2019-01-01T14:20:00,25.07,occupied,21.47,occupied,25.74,occupied

+2019-01-01T14:25:00,42.89,occupied,45.21,occupied,42.60,occupied

+2019-01-01T14:30:00,47.41,occupied,43.65,occupied,49.49,occupied

+2019-01-01T14:35:00,54.08,occupied,53.44,occupied,62.85,occupied

+2019-01-01T14:40:00,64.03,occupied,67.10,occupied,72.97,occupied

+2019-01-01T14:45:00,57.44,occupied,61.96,occupied,64.18,occupied

+2019-01-01T14:50:00,98.12,occupied,102.99,occupied,91.74,occupied

+2019-01-01T14:55:00,97.33,occupied,92.40,occupied,96.15,occupied

+2019-01-01T15:00:00,93.93,unoccupied,93.03,unoccupied,103.45,unoccupied

+2019-01-01T15:05:00,21.20,unoccupied,18.42,unoccupied,25.67,unoccupied

+2019-01-01T15:10:00,58.40,unoccupied,55.94,unoccupied,57.45,unoccupied

+2019-01-01T15:15:00,56.61,unoccupied,53.46,unoccupied,57.07,unoccupied

+2019-01-01T15:20:00,1.05,unoccupied,0.00,unoccupied,-5.26,unoccupied

+2019-01-01T15:25:00,97.74,unoccupied,97.94,unoccupied,105.06,unoccupied

+2019-01-01T15:30:00,14.13,unoccupied,17.36,unoccupied,7.82,unoccupied

+2019-01-01T15:35:00,39.41,unoccupied,38.34,unoccupied,40.30,unoccupied

+2019-01-01T15:40:00,58.18,unoccupied,59.64,unoccupied,58.88,unoccupied

+2019-01-01T15:45:00,27.47,unoccupied,24.99,unoccupied,26.91,unoccupied

+2019-01-01T15:50:00,29.46,unoccupied,31.53,unoccupied,27.22,unoccupied

+2019-01-01T15:55:00,33.18,unoccupied,29.39,unoccupied,35.77,unoccupied

+2019-01-01T16:00:00,60.10,unoccupied,60.33,unoccupied,53.04,unoccupied

+2019-01-01T16:05:00,18.69,unoccupied,21.97,unoccupied,8.89,unoccupied

+2019-01-01T16:10:00,37.21,unoccupied,35.36,unoccupied,32.48,unoccupied

+2019-01-01T16:15:00,74.67,unoccupied,78.22,unoccupied,76.79,unoccupied

+2019-01-01T16:20:00,78.72,unoccupied,74.11,unoccupied,81.15,unoccupied

+2019-01-01T16:25:00,65.85,unoccupied,65.23,unoccupied,71.96,unoccupied

+2019-01-01T16:30:00,9.14,unoccupied,8.38,unoccupied,19.12,unoccupied

+2019-01-01T16:35:00,55.19,unoccupied,50.35,unoccupied,47.47,unoccupied

---FILE---
@@ -0,0 +1,201 @@
+timestamp,value,label

+2019-01-01T00:00:00,15.59,occupied

+2019-01-01T00:05:00,46.22,occupied

+2019-01-01T00:10:00,73.53,occupied

+2019-01-01T00:15:00,75.41,occupied

+2019-01-01T00:20:00,7.57,occupied

+2019-01-01T00:25:00,3.72,occupied

+2019-01-01T00:30:00,77.62,occupied

+2019-01-01T00:35:00,28.08,occupied

+2019-01-01T00:40:00,68.86,occupied

+2019-01-01T00:45:00,67.98,occupied

+2019-01-01T00:50:00,16.67,occupied

+2019-01-01T00:55:00,32.52,occupied

+2019-01-01T01:00:00,4.87,occupied

+2019-01-01T01:05:00,91.01,occupied

+2019-01-01T01:10:00,42.73,occupied

+2019-01-01T01:15:00,74.11,occupied

+2019-01-01T01:20:00,49.25,occupied

+2019-01-01T01:25:00,76.06,occupied

+2019-01-01T01:30:00,31.39,occupied

+2019-01-01T01:35:00,87.09,occupied

+2019-01-01T01:40:00,51.19,unoccupied

+2019-01-01T01:45:00,81.10,unoccupied

+2019-01-01T01:50:00,28.29,unoccupied

+2019-01-01T01:55:00,0.16,unoccupied

+2019-01-01T02:00:00,62.59,unoccupied

+2019-01-01T02:05:00,57.10,unoccupied

+2019-01-01T02:10:00,78.58,unoccupied

+2019-01-01T02:15:00,88.33,unoccupied

+2019-01-01T02:20:00,72.37,unoccupied

+2019-01-01T02:25:00,1.96,unoccupied

+2019-01-01T02:30:00,20.18,unoccupied

+2019-01-01T02:35:00,20.65,unoccupied

+2019-01-01T02:40:00,93.06,unoccupied

+2019-01-01T02:45:00,37.42,unoccupied

+2019-01-01T02:50:00,36.31,unoccupied

+2019-01-01T02:55:00,72.45,unoccupied

+2019-01-01T03:00:00,10.03,unoccupied

+2019-01-01T03:05:00,32.36,unoccupied

+2019-01-01T03:10:00,78.81,unoccupied

+2019-01-01T03:15:00,97.91,unoccupied

+2019-01-01T03:20:00,19.98,occupied

+2019-01-01T03:25:00,5.05,occupied

+2019-01-01T03:30:00,87.94,occupied

+2019-01-01T03:35:00,75.82,occupied

+2019-01-01T03:40:00,1.39,occupied

+2019-01-01T03:45:00,75.90,occupied

+2019-01-01T03:50:00,36.01,occupied

+2019-01-01T03:55:00,33.35,occupied

+2019-01-01T04:00:00,78.68,occupied

+2019-01-01T04:05:00,13.52,occupied

+2019-01-01T04:10:00,96.36,occupied

+2019-01-01T04:15:00,91.84,occupied

+2019-01-01T04:20:00,68.15,occupied

+2019-01-01T04:25:00,52.10,occupied

+2019-01-01T04:30:00,46.28,occupied

+2019-01-01T04:35:00,76.24,occupied

+2019-01-01T04:40:00,71.16,occupied

+2019-01-01T04:45:00,89.14,occupied

+2019-01-01T04:50:00,83.32,occupied

+2019-01-01T04:55:00,86.99,occupied

+2019-01-01T05:00:00,50.46,unoccupied

+2019-01-01T05:05:00,25.13,unoccupied

+2019-01-01T05:10:00,15.04,unoccupied

+2019-01-01T05:15:00,79.25,unoccupied

+2019-01-01T05:20:00,15.53,unoccupied

+2019-01-01T05:25:00,45.53,unoccupied

+2019-01-01T05:30:00,31.29,unoccupied

+2019-01-01T05:35:00,55.86,unoccupied

+2019-01-01T05:40:00,96.08,unoccupied

+2019-01-01T05:45:00,69.44,unoccupied

+2019-01-01T05:50:00,12.81,unoccupied

+2019-01-01T05:55:00,0.90,unoccupied

+2019-01-01T06:00:00,38.40,unoccupied

+2019-01-01T06:05:00,7.00,unoccupied

+2019-01-01T06:10:00,51.84,unoccupied

+2019-01-01T06:15:00,70.95,unoccupied

+2019-01-01T06:20:00,49.69,unoccupied

+2019-01-01T06:25:00,45.50,unoccupied

+2019-01-01T06:30:00,90.08,unoccupied

+2019-01-01T06:35:00,42.94,unoccupied

+2019-01-01T06:40:00,81.98,occupied

+2019-01-01T06:45:00,93.57,occupied

+2019-01-01T06:50:00,3.29,occupied

+2019-01-01T06:55:00,76.34,occupied

+2019-01-01T07:00:00,86.00,occupied

+2019-01-01T07:05:00,88.81,occupied

+2019-01-01T07:10:00,57.08,occupied

+2019-01-01T07:15:00,99.03,occupied

+2019-01-01T07:20:00,30.88,occupied

+2019-01-01T07:25:00,17.91,occupied

+2019-01-01T07:30:00,70.62,occupied

+2019-01-01T07:35:00,61.50,occupied

+2019-01-01T07:40:00,67.90,occupied

+2019-01-01T07:45:00,96.26,occupied

+2019-01-01T07:50:00,54.29,occupied

+2019-01-01T07:55:00,32.21,occupied

+2019-01-01T08:00:00,40.20,occupied

+2019-01-01T08:05:00,12.85,occupied

+2019-01-01T08:10:00,80.89,occupied

+2019-01-01T08:15:00,51.59,occupied

+2019-01-01T08:20:00,4.22,unoccupied

+2019-01-01T08:25:00,46.09,unoccupied

+2019-01-01T08:30:00,25.41,unoccupied

+2019-01-01T08:35:00,94.77,unoccupied

+2019-01-01T08:40:00,99.53,unoccupied

+2019-01-01T08:45:00,56.27,unoccupied

+2019-01-01T08:50:00,38.16,unoccupied

+2019-01-01T08:55:00,82.50,unoccupied

+2019-01-01T09:00:00,99.64,unoccupied

+2019-01-01T09:05:00,80.75,unoccupied

+2019-01-01T09:10:00,19.95,unoccupied

+2019-01-01T09:15:00,73.74,unoccupied

+2019-01-01T09:20:00,63.59,unoccupied

+2019-01-01T09:25:00,10.57,unoccupied

+2019-01-01T09:30:00,63.00,unoccupied

+2019-01-01T09:35:00,80.83,unoccupied

+2019-01-01T09:40:00,35.49,unoccupied

+2019-01-01T09:45:00,30.96,unoccupied

+2019-01-01T09:50:00,98.18,unoccupied

+2019-01-01T09:55:00,7.56,unoccupied

+2019-01-01T10:00:00,54.84,occupied

+2019-01-01T10:05:00,23.32,occupied

+2019-01-01T10:10:00,45.13,occupied

+2019-01-01T10:15:00,58.76,occupied

+2019-01-01T10:20:00,43.70,occupied

+2019-01-01T10:25:00,3.86,occupied

+2019-01-01T10:30:00,4.98,occupied

+2019-01-01T10:35:00,23.60,occupied

+2019-01-01T10:40:00,89.20,occupied

+2019-01-01T10:45:00,59.92,occupied

+2019-01-01T10:50:00,83.92,occupied

+2019-01-01T10:55:00,1.19,occupied

+2019-01-01T11:00:00,15.46,occupied

+2019-01-01T11:05:00,77.14,occupied

+2019-01-01T11:10:00,8.08,occupied

+2019-01-01T11:15:00,70.86,occupied

+2019-01-01T11:20:00,52.08,occupied

+2019-01-01T11:25:00,62.23,occupied

+2019-01-01T11:30:00,54.35,occupied

+2019-01-01T11:35:00,65.48,occupied

+2019-01-01T11:40:00,95.71,unoccupied

+2019-01-01T11:45:00,10.52,unoccupied

+2019-01-01T11:50:00,64.32,unoccupied

+2019-01-01T11:55:00,25.02,unoccupied

+2019-01-01T12:00:00,43.70,unoccupied

+2019-01-01T12:05:00,93.06,unoccupied

+2019-01-01T12:10:00,57.62,unoccupied

+2019-01-01T12:15:00,70.30,unoccupied

+2019-01-01T12:20:00,82.15,unoccupied

+2019-01-01T12:25:00,73.39,unoccupied

+2019-01-01T12:30:00,65.12,unoccupied

+2019-01-01T12:35:00,11.09,unoccupied

+2019-01-01T12:40:00,86.77,unoccupied

+2019-01-01T12:45:00,42.09,unoccupied

+2019-01-01T12:50:00,10.15,unoccupied

+2019-01-01T12:55:00,39.17,unoccupied

+2019-01-01T13:00:00,36.64,unoccupied

+2019-01-01T13:05:00,4.12,unoccupied

+2019-01-01T13:10:00,29.06,unoccupied

+2019-01-01T13:15:00,36.53,unoccupied

+2019-01-01T13:20:00,0.31,occupied

+2019-01-01T13:25:00,63.99,occupied

+2019-01-01T13:30:00,0.19,occupied

+2019-01-01T13:35:00,40.58,occupied

+2019-01-01T13:40:00,31.19,occupied

+2019-01-01T13:45:00,11.15,occupied

+2019-01-01T13:50:00,36.01,occupied

+2019-01-01T13:55:00,64.02,occupied

+2019-01-01T14:00:00,20.98,occupied

+2019-01-01T14:05:00,67.84,occupied

+2019-01-01T14:10:00,50.13,occupied

+2019-01-01T14:15:00,7.77,occupied

+2019-01-01T14:20:00,25.07,occupied

+2019-01-01T14:25:00,42.89,occupied

+2019-01-01T14:30:00,47.41,occupied

+2019-01-01T14:35:00,54.08,occupied

+2019-01-01T14:40:00,64.03,occupied

+2019-01-01T14:45:00,57.44,occupied

+2019-01-01T14:50:00,98.12,occupied

+2019-01-01T14:55:00,97.33,occupied

+2019-01-01T15:00:00,93.93,unoccupied

+2019-01-01T15:05:00,21.20,unoccupied

+2019-01-01T15:10:00,58.40,unoccupied

+2019-01-01T15:15:00,56.61,unoccupied

+2019-01-01T15:20:00,1.05,unoccupied

+2019-01-01T15:25:00,97.74,unoccupied

+2019-01-01T15:30:00,14.13,unoccupied

+2019-01-01T15:35:00,39.41,unoccupied

+2019-01-01T15:40:00,58.18,unoccupied

+2019-01-01T15:45:00,27.47,unoccupied

+2019-01-01T15:50:00,29.46,unoccupied

+2019-01-01T15:55:00,33.18,unoccupied

+2019-01-01T16:00:00,60.10,unoccupied

+2019-01-01T16:05:00,18.69,unoccupied

+2019-01-01T16:10:00,37.21,unoccupied

+2019-01-01T16:15:00,74.67,unoccupied

+2019-01-01T16:20:00,78.72,unoccupied

+2019-01-01T16:25:00,65.85,unoccupied

+2019-01-01T16:30:00,9.14,unoccupied

+2019-01-01T16:35:00,55.19,unoccupied

---FILE---
@@ -0,0 +1,299 @@
+<!DOCTYPE html>
+<html>
+<head>
+  <meta charset="UTF-8">
+  <title>Timeline Clone</title>
+  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
+  <script src="https://d3js.org/d3.v7.min.js"></script>
+  <style>
+    .context rect.selection {
+      fill: rgba(0,0,0,0.2);
+    }
+    .annotation-band {
+      fill-opacity:0.3;
+    }
+  </style>
+</head>
+<body class="bg-[#121416] text-white font-sans">
+  <div class="p-10 space-y-4">
+    <h1 class="text-2xl font-bold">Local Timeline Clone</h1>
+    <p class="text-sm text-[#a2abb3]">
+      Use the mouse wheel to zoom. Drag in the overview bar to change the view.
+      Arrow keys pan the selection while <kbd>Shift</kbd>+Arrow resizes it.
+      Press <kbd>Ctrl</kbd>+&uarr; to label the selected region as occupied and
+      <kbd>Ctrl</kbd>+&darr; to mark it unoccupied.
+    </p>
+    <div class="flex gap-4 items-center">
+      <button id="export" class="rounded bg-[#2c3135] px-4 py-2 text-sm font-bold">Export CSV</button>
+      <label class="flex items-center gap-1"><input id="clip" type="checkbox" class="h-4 w-4" /> Clip outliers</label>
+      <label class="flex items-center gap-1">Y Max <input id="ymax" type="number" class="bg-[#2c3135] w-20 p-1 rounded" /></label>
+    </div>
+    <div class="flex gap-4" id="series-chooser"></div>
+    <div id="chart"></div>
+  </div>
+<script>
+// set dimensions
+const margin = {top:20,right:20,bottom:110,left:50},
+      margin2 = {top:260,right:20,bottom:30,left:50},
+      width = 800 - margin.left - margin.right,
+      height = 300 - margin.top - margin.bottom,
+      height2 = 300 - margin2.top - margin2.bottom;
+
+const svg = d3.select('#chart').append('svg')
+  .attr('width', width + margin.left + margin.right)
+  .attr('height', 300);
+
+const gMain = svg.append('g')
+  .attr('transform', `translate(${margin.left},${margin.top})`);
+const gContext = svg.append('g')
+  .attr('class','context')
+  .attr('transform', `translate(${margin2.left},${margin2.top})`);
+
+const x = d3.scaleTime().range([0,width]),
+      x2 = d3.scaleTime().range([0,width]),
+      y = d3.scaleLinear().range([height,0]),
+      y2 = d3.scaleLinear().range([height2,0]);
+
+const xAxis = d3.axisBottom(x),
+      xAxis2 = d3.axisBottom(x2),
+      yAxis = d3.axisLeft(y);
+
+let baseExtentY = null;
+
+const brush = d3.brushX()
+  .extent([[0,0],[width,height2]])
+  .on('brush end', brushed);
+
+function makeLine(scaleX, scaleY, key){
+  return d3.line()
+    .x(d => scaleX(d.timestamp))
+    .y(d => scaleY(d[key]));
+}
+
+function loadData(){
+  const clip = document.getElementById('clip').checked ? '1' : '0';
+  return fetch(`data?clip=${clip}`).then(r=>r.json()).then(data => {
+    data.forEach(d => { d.timestamp = new Date(d.timestamp); });
+    return data;
+  });
+}
+
+let raw = [];
+loadData().then(data => {
+  raw = data;
+  raw.sort((a,b)=>a.timestamp-b.timestamp);
+
+  const LOCAL_KEY = 'timeline_labels';
+  function loadSaved(){
+    const ls = localStorage.getItem(LOCAL_KEY);
+    if(ls){
+      try{ const arr = JSON.parse(ls); if(arr.length===raw.length) arr.forEach((v,i)=>raw[i].label1=v); }catch(e){}
+    }
+    fetch('annotations').then(r=>r.json()).then(arr=>{ if(Array.isArray(arr) && arr.length===raw.length){ arr.forEach((v,i)=>raw[i].label1=v); updateBands(); } });
+  }
+
+  function saveLabels(){
+    const arr = raw.map(d=>d.label1);
+    localStorage.setItem(LOCAL_KEY, JSON.stringify(arr));
+    fetch('annotations',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(arr)}).catch(()=>{});
+  }
+
+  const seriesKeys = ['series1','series2','series3'];
+  const colors = ['#ff7f0e','#2ca02c','#1f77b4'];
+
+  const extentY = [
+    d3.min(raw, r => d3.min(seriesKeys, k => r[k])),
+    d3.max(raw, r => d3.max(seriesKeys, k => r[k]))
+  ];
+  baseExtentY = extentY.slice();
+
+  x.domain(d3.extent(raw, d=>d.timestamp));
+  y.domain(extentY);
+  x2.domain(x.domain());
+  y2.domain(y.domain());
+
+  let annotationBands = gMain.append('g');
+  function updateBands(){
+    const annotations = buildBands(raw.map(d=>({timestamp:d.timestamp,label:d.label1})));
+    const bands = annotationBands.selectAll('rect').data(annotations);
+    bands.enter().append('rect')
+      .attr('class','annotation-band')
+      .merge(bands)
+      .attr('x', d=>x(d.start))
+      .attr('width', d=>x(d.end)-x(d.start))
+      .attr('y',0)
+      .attr('height',height)
+      .attr('fill', d=>d.label==='occupied' ? 'red' : 'green');
+    bands.exit().remove();
+  }
+  updateBands();
+  loadSaved();
+
+  const chooser = d3.select('#series-chooser');
+  const active = new Set(seriesKeys);
+
+  chooser.selectAll('label')
+    .data(seriesKeys)
+    .enter().append('label')
+    .attr('class','flex items-center gap-1')
+    .each(function(key,i){
+      d3.select(this)
+        .append('input')
+        .attr('type','checkbox')
+        .attr('checked',true)
+        .on('change',function(){
+          if(this.checked) active.add(key); else active.delete(key);
+          update();
+        });
+      d3.select(this).append('span').text(`Series ${i+1}`);
+    });
+
+  const lines = gMain.selectAll('path.series')
+    .data(seriesKeys)
+    .enter().append('path')
+    .attr('class','series')
+    .attr('fill','none')
+    .attr('stroke', (d,i)=>colors[i])
+    .attr('stroke-width',1.5);
+
+  const lines2 = gContext.selectAll('path.series')
+    .data(seriesKeys)
+    .enter().append('path')
+    .attr('class','series')
+    .attr('fill','none')
+    .attr('stroke',(d,i)=>colors[i])
+    .attr('stroke-width',1.5);
+
+  gMain.append('g').attr('class','axis x').attr('transform',`translate(0,${height})`).call(xAxis);
+  gMain.append('g').attr('class','axis y').call(yAxis);
+
+  gContext.append('g').attr('class','axis x').attr('transform',`translate(0,${height2})`).call(xAxis2);
+
+  gContext.append('g').attr('class','x brush').call(brush)
+    .call(brush.move, x.range());
+
+  const zoom = d3.zoom()
+    .scaleExtent([1,20])
+    .translateExtent([[0,0],[width,height]])
+    .extent([[0,0],[width,height]])
+    .on('zoom', zoomed);
+
+  svg.call(zoom);
+
+  d3.select('#export').on('click', () => {
+    fetch('export').then(r=>r.text()).then(csv => {
+      const blob = new Blob([csv],{type:'text/csv'});
+      const url = URL.createObjectURL(blob);
+      const a = document.createElement('a');
+      a.href = url;
+      a.download = 'annotations.csv';
+      document.body.appendChild(a);
+      a.click();
+      a.remove();
+      URL.revokeObjectURL(url);
+    });
+  });
+
+  document.getElementById('clip').addEventListener('change', () => {
+    loadData().then(data => {
+      raw = data;
+      raw.sort((a,b)=>a.timestamp-b.timestamp);
+      baseExtentY = [
+        d3.min(raw, r => d3.min(seriesKeys, k => r[k])),
+        d3.max(raw, r => d3.max(seriesKeys, k => r[k]))
+      ];
+      x.domain(d3.extent(raw,d=>d.timestamp));
+      x2.domain(x.domain());
+      update();
+      updateBands();
+    });
+  });
+
+  document.getElementById('ymax').addEventListener('input', update);
+
+  window.addEventListener('beforeunload', saveLabels);
+
+  d3.select(window).on('keydown', e => {
+    if(e.key.startsWith('Arrow')){
+      e.preventDefault();
+      const step = (x.domain()[1] - x.domain()[0]) * 0.05;
+      let [start,end] = brushSelection || x.domain();
+      if(e.ctrlKey && (e.key==='ArrowUp' || e.key==='ArrowDown')){
+        const val = e.key==='ArrowUp' ? 'occupied' : 'unoccupied';
+        raw.forEach(d=>{ if(d.timestamp>=start && d.timestamp<=end) d.label1=val; });
+        saveLabels();
+        updateBands();
+        return;
+      }
+      if(e.shiftKey){
+        if(e.key==='ArrowRight') end += step;
+        if(e.key==='ArrowLeft') start -= step;
+      }else{
+        if(e.key==='ArrowRight'){ start += step; end += step; }
+        if(e.key==='ArrowLeft'){ start -= step; end -= step; }
+      }
+      brush.move(gContext.select('.brush'), [x2(start), x2(end)]);
+    }
+  });
+
+  let brushSelection = null;
+
+  function update(){
+    const yMaxInput = document.getElementById('ymax');
+    const maxVal = parseFloat(yMaxInput.value);
+    if(!isNaN(maxVal)){
+      y.domain([baseExtentY[0], maxVal]);
+    }else{
+      y.domain(baseExtentY);
+    }
+    y2.domain(y.domain());
+    lines.each(function(key){
+      d3.select(this)
+        .style('display', active.has(key) ? null : 'none')
+        .datum(raw)
+        .attr('d', makeLine(x,y,key));
+    });
+    lines2.each(function(key){
+      d3.select(this)
+        .style('display', active.has(key) ? null : 'none')
+        .datum(raw)
+        .attr('d', makeLine(x2,y2,key));
+    });
+    updateBands();
+    gMain.select('.axis.x').call(xAxis);
+  }
+  update();
+
+  function brushed(event) {
+    if(event.selection){
+      brushSelection = event.selection.map(x2.invert);
+      x.domain(brushSelection);
+      update();
+    }
+  }
+
+  function zoomed(event){
+    const zx = event.transform.rescaleX(x2);
+    x.domain(zx.domain());
+    brushSelection = x.domain();
+    gContext.select('.brush').call(brush.move, brushSelection.map(x2));
+    update();
+  }
+
+  function buildBands(data){
+    const bands=[];
+    let current=null;
+    data.forEach(d=>{
+      if(!current || current.label!==d.label){
+        if(current){current.end=d.timestamp; bands.push(current);}
+        current={start:d.timestamp,label:d.label};
+      }
+    });
+    if(current){current.end=data[data.length-1].timestamp; bands.push(current);}
+    return bands;
+  }
+});
+</script>
+</body>
+</html>
+
---FILE---
@@ -33,6 +33,17 @@ git push heroku master
 ```
 see [here](https://devcenter.heroku.com/articles/git#deploying-code).
 
+## CSV Formats
+
+TRAINSET accepts two input layouts:
+
+1. **Wide format** – a `timestamp` column followed by one column per series.
+   Optional label columns like `series1_label` are paired with each series.
+2. **TRAINSET format** – rows contain `series,timestamp,value,label`.
+
+The provided parser detects either layout automatically and normalizes the data
+before loading.
+
 ## Deploying to Netlify
 
 1. Commit your changes to a Git repository (GitHub, GitLab, etc.).
---FILE---
@@ -1,34 +1,34 @@
 const { readFile } = require('fs').promises;
 const path = require('path');
 const d3 = require('d3-dsv');
+const parseCsv = require('../../src/utils/parseCsv');
 
 const FILE = path.join(__dirname, '..', '..', 'static', 'files', 'multi_timeline_data.csv');
 
 function clipOutliers(rows){
-  const numericKeys = Object.keys(rows[0]).filter(k => k !== 'timestamp' && !isNaN(rows[0][k]));
   const stats = {};
-  numericKeys.forEach(k => {
-    const values = rows.map(r => +r[k]);
+  rows.forEach(r => {
+    if(!stats[r.series]) stats[r.series] = [];
+    stats[r.series].push(r.value);
+  });
+  Object.keys(stats).forEach(k => {
+    const values = stats[k];
     const mean = values.reduce((a,b)=>a+b,0)/values.length;
     const sd = Math.sqrt(values.reduce((a,b)=>a+(b-mean)**2,0)/values.length);
     stats[k] = {mean, sd};
   });
   rows.forEach(r => {
-    numericKeys.forEach(k => {
-      const v = +r[k];
-      const {mean, sd} = stats[k];
-      if(Math.abs(v-mean) > 5*sd){
-        r[k] = mean + Math.sign(v-mean)*5*sd;
-      }
-    });
+    const {mean, sd} = stats[r.series];
+    if(Math.abs(r.value-mean) > 5*sd){
+      r.value = mean + Math.sign(r.value-mean)*5*sd;
+    }
   });
 }
 
 exports.handler = async function(event){
   try{
     const text = await readFile(FILE, 'utf8');
-    const rows = d3.csvParse(text);
-    rows.forEach(r => { r.timestamp = new Date(r.timestamp); });
+    const rows = parseCsv(text);
     if(event.queryStringParameters && event.queryStringParameters.clip === '1'){
       clipOutliers(rows);
     }
---FILE---
@@ -37,33 +37,32 @@ app.post('/annotations', (req, res) => {
 });
 
 const DATA_FILE = path.join(__dirname, 'static', 'files', 'multi_timeline_data.csv');
+const parseCsv = require('./src/utils/parseCsv');
 
 function clipOutliers(rows){
-  const numericKeys = Object.keys(rows[0]).filter(k => k !== 'timestamp' && !isNaN(rows[0][k]));
   const stats = {};
-  numericKeys.forEach(k => {
-    const values = rows.map(r => +r[k]);
+  rows.forEach(r => {
+    if(!stats[r.series]) stats[r.series] = [];
+    stats[r.series].push(r.value);
+  });
+  Object.keys(stats).forEach(k => {
+    const values = stats[k];
     const mean = values.reduce((a,b)=>a+b,0)/values.length;
     const sd = Math.sqrt(values.reduce((a,b)=>a+(b-mean)**2,0)/values.length);
     stats[k] = {mean, sd};
   });
   rows.forEach(r => {
-    numericKeys.forEach(k => {
-      const v = +r[k];
-      const {mean, sd} = stats[k];
-      if(Math.abs(v-mean) > 5*sd){
-        r[k] = mean + Math.sign(v-mean)*5*sd;
-      }
-    });
+    const {mean, sd} = stats[r.series];
+    if(Math.abs(r.value-mean) > 5*sd){
+      r.value = mean + Math.sign(r.value-mean)*5*sd;
+    }
   });
 }
 
 app.get('/data', (req, res) => {
   fs.readFile(DATA_FILE, 'utf8', (err, text) => {
     if(err) return res.status(500).end();
-    const d3 = require('d3-dsv');
-    const rows = d3.csvParse(text);
-    rows.forEach(r => { r.timestamp = new Date(r.timestamp); });
+    const rows = parseCsv(text);
     if(req.query.clip === '1'){ clipOutliers(rows); }
     res.json(rows);
   });
---FILE---
@@ -0,0 +1,49 @@
+const d3 = require('d3-dsv');
+
+function detectFormat(columns){
+  if(columns.length === 4 && columns[0].toLowerCase() === 'series' &&
+     columns[1].toLowerCase().startsWith('timestamp')){
+    return 2; // trainset format
+  }
+  return 1; // multi-column format
+}
+
+module.exports = function parseCsv(text){
+  const rows = d3.csvParse(text.trim());
+  const cols = rows.columns || Object.keys(rows[0] || {});
+  const format = detectFormat(cols);
+  const result = [];
+
+  if(format === 2){
+    rows.forEach(r => {
+      result.push({
+        series: r.series,
+        timestamp: new Date(r.timestamp),
+        value: parseFloat(r.value),
+        label: r.label || ''
+      });
+    });
+    return result;
+  }
+
+  const tsField = cols[0];
+  const labelCols = new Set(cols.filter(c => c.toLowerCase().includes('label')));
+
+  rows.forEach(r => {
+    const ts = new Date(r[tsField]);
+    for(let i=1;i<cols.length;i++){
+      const col = cols[i];
+      if(labelCols.has(col)) continue;
+      const labelCol = `${col}_label`;
+      const label = r[labelCol] || r[`label${i}`] || '';
+      result.push({
+        series: col,
+        timestamp: ts,
+        value: parseFloat(r[col]),
+        label
+      });
+    }
+  });
+
+  return result;
+};
---FILE---
@@ -68,54 +68,28 @@ export default {
       }
       var fileInput = document.getElementById("upload-file").files.item(0), fileText;
       var filename = fileInput.name.split('.csv')[0];
-      var id = 0;
       var reader = new FileReader();
       var seriesList = new Set(), labelList = new Set(), plotDict = [], headerStr;
-      reader.readAsBinaryString(fileInput);
+      reader.readAsText(fileInput);
       reader.onloadend = () => {
-        fileText = $.csv.toArrays(reader.result);
-        headerStr = fileText[0].toString();
-        for (var i = 1; i < fileText.length ; i++) {
-          var dateMatches = fileText[i][1].match(/^((\d{4})-(\d{2})-(\d{2})T(\d{2})\:(\d{2})\:(\d{2})(.(\d{3}))?(([+-](\d{2})\:?(\d{2}))|Z))$/)
-          var labelMatches = fileText[i][3].match(/^[a-zA-Z0-9_-]{0,16}$/)
-          var parsedValue = Number(fileText[i][2]).toString()
-          if (fileText[i].length === 4 
-            && dateMatches
-            && labelMatches
-            && parsedValue !== Number.NaN) {
-            var date = DateTime.fromISO(fileText[i][1], {setZone: true});
-            var series = fileText[i][0];
-            seriesList.add(series);
-            if (fileText[i][3]) {
-              labelList.add(fileText[i][3]);
-            }
-            plotDict.push({
-              'id': id.toString(),
-              'val': parsedValue,
-              'time': date,
-              'series': series,
-              'label': fileText[i][3]
-            });
-            id++;
-          } else {
-            if (!(fileText[i].length === 4)) {
-              console.log('line parse error in line ' + (i+1));
-            } else if (!labelMatches) {
-              console.log('label parse error in line ' + (i+1));
-            } else if (parsedValue === Number.NaN) {
-              console.log('value parse error in line ' + (i+1));
-            } else {
-              console.log('date parse error in line ' + (i+1));
-            }
-            this.error();
-            break;
-          }
-        }
-        // if there was no error parsing csv
+        headerStr = reader.result.split(/\r?\n/)[0];
+        const parseCsv = require('@/utils/parseCsv');
+        const parsed = parseCsv(reader.result);
+        parsed.forEach((row, idx) => {
+          const date = DateTime.fromJSDate(row.timestamp);
+          seriesList.add(row.series);
+          if (row.label) labelList.add(row.label);
+          plotDict.push({
+            id: idx.toString(),
+            val: row.value.toString(),
+            time: date,
+            series: row.series,
+            label: row.label
+          });
+        });
         if (!this.errorUpload) {
           seriesList = Array.from(seriesList);
           labelList = Array.from(labelList);
-
           this.$router.push({
             name: 'labeler',
             params: {
---FILE---
@@ -78,10 +78,28 @@ <h1 class="text-2xl font-bold">Local Timeline Clone</h1>
   });
 }
 
+function pivotData(arr){
+  const byTime = d3.group(arr, d=>d.timestamp.getTime());
+  const series = Array.from(new Set(arr.map(d=>d.series)));
+  const rows = [];
+  byTime.forEach((vals, t) => {
+    const row = { timestamp: new Date(+t) };
+    vals.forEach(v => {
+      row[v.series] = v.value;
+      if(!row.label1 && v.label) row.label1 = v.label;
+    });
+    rows.push(row);
+  });
+  rows.sort((a,b)=>a.timestamp-b.timestamp);
+  return { rows, series };
+}
+
 let raw = [];
+let seriesKeys = [];
 loadData().then(data => {
-  raw = data;
-  raw.sort((a,b)=>a.timestamp-b.timestamp);
+  const pivot = pivotData(data);
+  raw = pivot.rows;
+  seriesKeys = pivot.series;
 
   const LOCAL_KEY = 'timeline_labels';
   function loadSaved(){
@@ -98,8 +116,7 @@ <h1 class="text-2xl font-bold">Local Timeline Clone</h1>
     fetch('annotations',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(arr)}).catch(()=>{});
   }
 
-  const seriesKeys = ['series1','series2','series3'];
-  const colors = ['#ff7f0e','#2ca02c','#1f77b4'];
+  const colors = d3.schemeCategory10;
 
   const extentY = [
     d3.min(raw, r => d3.min(seriesKeys, k => r[k])),
@@ -196,14 +213,41 @@ <h1 class="text-2xl font-bold">Local Timeline Clone</h1>
 
   document.getElementById('clip').addEventListener('change', () => {
     loadData().then(data => {
-      raw = data;
-      raw.sort((a,b)=>a.timestamp-b.timestamp);
+      const pv = pivotData(data);
+      raw = pv.rows;
+      seriesKeys = pv.series;
+      active.clear();
+      seriesKeys.forEach(k => active.add(k));
       baseExtentY = [
         d3.min(raw, r => d3.min(seriesKeys, k => r[k])),
         d3.max(raw, r => d3.max(seriesKeys, k => r[k]))
       ];
       x.domain(d3.extent(raw,d=>d.timestamp));
       x2.domain(x.domain());
+      chooser.selectAll('*').remove();
+      chooser.selectAll('label')
+        .data(seriesKeys)
+        .enter().append('label')
+        .attr('class','flex items-center gap-1')
+        .each(function(key,i){
+          d3.select(this)
+            .append('input')
+            .attr('type','checkbox')
+            .attr('checked',true)
+            .on('change',function(){
+              if(this.checked) active.add(key); else active.delete(key); update(); });
+          d3.select(this).append('span').text(`Series ${i+1}`);
+        });
+      lines.data(seriesKeys).enter().append('path')
+        .attr('class','series')
+        .attr('fill','none')
+        .attr('stroke',(d,i)=>colors[i])
+        .attr('stroke-width',1.5);
+      lines2.data(seriesKeys).enter().append('path')
+        .attr('class','series')
+        .attr('fill','none')
+        .attr('stroke',(d,i)=>colors[i])
+        .attr('stroke-width',1.5);
       update();
       updateBands();
     });
---FILE---
@@ -11,6 +11,9 @@ If you just want to use TRAINSET and don't want to mess with deploying it, head
 
 ## Build Setup
 
+This project works with modern versions of Node.js (v10 or later). Ensure you
+have an up‑to‑date Node and npm installed before running the commands below.
+
 ``` bash
 # install dependencies
 npm install
---FILE---
@@ -80,8 +80,8 @@
     "webpack-merge": "^4.2.2"
   },
   "engines": {
-    "node": "^10.15.1",
-    "npm": "6.x"
+    "node": ">=10",
+    "npm": ">=6"
   },
   "browserslist": [
     "> 1%",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title only mentions local clone creation, but PR includes Netlify deployment setup, CSV parsing utilities, server endpoints, data files, and label persistence features; description is completely empty.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title understates scope by focusing only on timeline clone, while changes encompass deployment infrastructure, data processing utilities, and multiple backend endpoints; missing description entirely.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title describes only the local clone feature, but the PR includes comprehensive changes: Netlify deployment configuration, server API endpoints, CSV parsing utilities, data files, and label persistence mechanisms; the empty description further contributes to the misalignment.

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

PR title mentions only "create local clone with time series visualization," but the changes include Netlify deployment setup (netlify.toml, Netlify functions), server API endpoints (/annotations, /data, /export), CSV parsing utilities (parseCsv.js), data files, label persistence features, and router updates. The description is empty, failing to document any of these substantial additions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
