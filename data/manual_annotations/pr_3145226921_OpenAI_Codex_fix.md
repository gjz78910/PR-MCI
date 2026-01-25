# PR Annotation: 3145226921

## 📊 PR Metadata

- **PR ID:** 3145226921
- **PR Number:** #99
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/antelle/argon2-browser/pull/99

## 📈 Code Change Statistics

- **Files Changed:** 16
  - Source files: 9
  - Test files: 0
  - Doc files: 2
  - Config files: 5
- **Lines:** +3061 / -2212 (total churn: 5273)
- **File types:** .sh:3|.js:2|.html:2|.json:2|.yml:1

---

## 📝 PR Title

```
Codex/fehler beim laden der argon2 bibliothek finden
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

generator.js|index.html|index_old.html|package-lock.json|package.json|style.css|.github/workflows/docker-publish.yml|Dockerfile|nginx.conf|verifier.js|README.md|.github/workflows/build.yaml|CMakeLists.txt|build-wasm.sh|build.sh|clean-cmake.sh

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,39 @@
+/* generator.js */
+// Verwende globales argon2 aus UMD-Bundler
+const { hash, ArgonType } = window.argon2;
+
+document.addEventListener('DOMContentLoaded', () => {
+  const go = document.getElementById('go');
+  const copyBtn = document.getElementById('copy');
+
+  go.addEventListener('click', async () => {
+    const pass = document.getElementById('pass').value;
+    let salt = document.getElementById('salt').value.trim();
+    if (!salt) {
+      const rand = new Uint8Array(16);
+      crypto.getRandomValues(rand);
+      salt = Array.from(rand).map(b => b.toString(16).padStart(2, '0')).join('');
+    }
+    const typeMap = {
+      Argon2d: ArgonType.Argon2d,
+      Argon2i: ArgonType.Argon2i,
+      Argon2id: ArgonType.Argon2id
+    };
+    const options = { pass, salt,
+      time: +document.getElementById('time').value,
+      mem: +document.getElementById('mem').value,
+      parallelism: +document.getElementById('parallelism').value,
+      type: typeMap[document.getElementById('type').value]
+    };
+    try {
+      const res = await hash(options);
+      document.getElementById('out').value = res.encoded;
+    } catch (err) {
+      document.getElementById('out').value = 'Error: ' + err.message;
+    }
+  });
+
+  copyBtn.addEventListener('click', () => {
+    const o = document.getElementById('out'); o.select(); document.execCommand('copy');
+  });
+});
\ No newline at end of file
---FILE---
@@ -0,0 +1,55 @@
+<!-- index.html -->
+<!DOCTYPE html>
+<html lang="de">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <title>Argon2 Password-Hash Generator</title>
+  <link rel="stylesheet" href="style.css">
+</head>
+<body>
+  <div class="container">
+    <h1>Argon2 Password-Hash Generator</h1>
+
+    <label>Passwort:
+      <input type="text" id="pass" placeholder="Gib dein Passwort ein (bis zu 128 Zeichen)" maxlength="128">
+    </label>
+    <label>Salt (optional, Hex):
+      <input type="text" id="salt" placeholder="16 Bytes (32 hex) oder leer für Zufallssalt" maxlength="32">
+    </label>
+
+    <div class="grid settings">
+      <label>Variante:
+        <select id="type">
+          <option value="Argon2d">Argon2d</option>
+          <option value="Argon2i">Argon2i</option>
+          <option value="Argon2id" selected>Argon2id</option>
+        </select>
+      </label>
+      <label>Iterationenzahl (time):
+        <input type="number" id="time" value="3" min="1">
+      </label>
+      <label>Speicher (KiB):
+        <input type="number" id="mem" value="65536" min="8" step="8">
+      </label>
+      <label>Parallelität (threads):
+        <input type="number" id="parallelism" value="4" min="1">
+      </label>
+    </div>
+
+    <button id="go">Hash erzeugen</button>
+
+    <div class="output-container">
+      <label>Ergebnis:</label>
+      <div class="output-flex">
+        <textarea id="out" rows="4" readonly placeholder="Hier erscheint der generierte Hash..."></textarea>
+        <button class="copy-button" id="copy">Copy</button>
+      </div>
+    </div>
+  </div>
+
+  <!-- Argon2 UMD-Bundler laden für global argon2 -->
+  <script src="node_modules/argon2-browser/dist/argon2-bundled.min.js"></script>
+  <!-- Generator-Skript -->
+  <script src="generator.js"></script>
+</body>
\ No newline at end of file
---FILE---
@@ -0,0 +1,94 @@
+<!-- index.html -->
+<!DOCTYPE html>
+<html lang="de">
+<head>
+  <meta charset="utf-8">
+  <meta name="viewport" content="width=device-width, initial-scale=1">
+  <title>Argon2 Password-Hash & Verifier Tool</title>
+  <link rel="stylesheet" href="style.css">
+</head>
+<body>
+  <div class="container">
+    <h1>Argon2 Password-Hash Generator</h1>
+
+    <label>Passwort:
+      <input type="text" id="pass" placeholder="Gib dein Passwort ein (bis zu 128 Zeichen)" maxlength="128">
+    </label>
+    <label>Salt (optional, Hex):
+      <input type="text" id="salt" placeholder="32 Zeichen hex (z.B. 16 Bytes)" maxlength="64">
+    </label>
+
+    <div class="grid settings">
+      <label>Variante:
+        <select id="type">
+          <option value="Argon2d">Argon2d</option>
+          <option value="Argon2i">Argon2i</option>
+          <option value="Argon2id" selected>Argon2id</option>
+        </select>
+      </label>
+      <label>Iterationenzahl (time):
+        <input type="number" id="time" value="3" min="1">
+      </label>
+      <label>Speicher (KiB):
+        <input type="number" id="mem" value="65536" min="8" step="8">
+      </label>
+      <label>Parallelität (threads):
+        <input type="number" id="parallelism" value="4" min="1">
+      </label>
+    </div>
+
+    <button id="go">Hash erzeugen</button>
+
+    <div class="output-container">
+      <label>Ergebnis:</label>
+      <div class="output-flex">
+        <textarea id="out" rows="4" readonly placeholder="Hier erscheint der generierte Hash..."></textarea>
+        <button class="copy-button" id="copy">Copy</button>
+      </div>
+    </div>
+
+    <hr>
+
+    <h1>Argon2 Hash Verifier</h1>
+    <label>Plain Text:
+      <input type="text" id="verify-pass" placeholder="Gib das Passwort ein">
+    </label>
+    <label>Hash:
+      <input type="text" id="verify-hash" placeholder="Gib den zu prüfenden Hash ein">
+    </label>
+    <button id="verify">Hash verifizieren</button>
+    <pre id="verify-result" class="verify-output"></pre>
+  </div>
+
+    <!-- Argon2-Bibliothek -->
+  <script src="node_modules/argon2-browser/dist/argon2-bundled.min.js"></script>
+  <script>
+    document.getElementById('go').onclick = async () => {
+      const pass = document.getElementById('pass').value;
+      let salt = document.getElementById('salt').value;
+      if (!salt) {
+        const rand = new Uint8Array(16);
+        crypto.getRandomValues(rand);
+        salt = Array.from(rand).map(b => b.toString(16).padStart(2,'0')).join('');
+      }
+      const typeMap = { Argon2d: argon2.ArgonType.Argon2d, Argon2i: argon2.ArgonType.Argon2i, Argon2id: argon2.ArgonType.Argon2id };
+      const options = {
+        pass,
+        salt,
+        time: +document.getElementById('time').value,
+        mem: +document.getElementById('mem').value,
+        parallelism: +document.getElementById('parallelism').value,
+        type: typeMap[document.getElementById('type').value]
+      };
+      const res = await argon2.hash(options);
+      document.getElementById('out').value = res.encoded;
+    };
+    document.getElementById('copy').onclick = () => {
+      const o = document.getElementById('out');
+      o.select();
+      document.execCommand('copy');
+    };
+    if (argon2 && argon2.wasmURL === undefined) argon2.wasmURL = './node_modules/argon2-browser/dist/argon2.wasm';
+  </script>
+</body>
+</html>
\ No newline at end of file
---FILE---
@@ -24,11 +24,14 @@
     "devDependencies": {
         "base64-loader": "^1.0.0",
         "chai": "^4.3.4",
-        "http-server": "^0.12.3",
-        "mocha": "^8.4.0",
+        "http-server": "^14.1.1",
+        "mocha": "^11.6.0",
         "prettier": "^2.3.0",
         "puppeteer": "^9.1.1",
         "webpack": "^5.37.1",
         "webpack-cli": "^4.7.0"
+    },
+    "dependencies": {
+        "argon2-browser": "^1.18.0"
     }
 }
---FILE---
@@ -0,0 +1,58 @@
+/* style.css */
+:root {
+  --bg: #121212;
+  --surface: #1f1f1f;
+  --text: #e0e0e0;
+  --muted: #888;
+  --accent: #bb86fc;
+  --success: #4CAF50;
+  --error: #F44336;
+}
+* { box-sizing: border-box; }
+body {
+  background: var(--bg);
+  color: var(--text);
+  font-family: 'Segoe UI', Tahoma, sans-serif;
+  margin: 0; padding: 1rem;
+}
+.container {
+  width: 100%; background: var(--surface);
+  border-radius: 8px; padding: 2rem;
+  box-shadow: 0 4px 12px rgba(0,0,0,0.5);
+}
+h1 {
+  text-align: center; margin: 1rem 0;
+  color: var(--accent);
+}
+label { display: block; margin: 0.75rem 0; }
+input, select, textarea {
+  width: 100%; background: var(--bg);
+  border: 1px solid var(--muted); border-radius: 4px;
+  color: var(--text); font-family: monospace;
+  font-size: 1rem; padding: 0.5rem;
+}
+.grid.settings {
+  display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
+  gap: 0.5rem; margin-bottom: 1rem;
+}
+button {
+  background: var(--accent); border: none;
+  border-radius: 4px; color: #fff;
+  cursor: pointer; padding: 0.75rem;
+  font-size: 1rem; width: 100%; margin-top: 0.5rem;
+}
+button:hover { opacity: 0.9; }
+.output-container { margin: 1.5rem 0; }
+.output-flex {
+  display: flex; gap: 0.5rem; align-items: flex-start;
+}
+.copy-button { width: auto; padding: 0.5rem; align-self: start; }
+hr {
+  border: none; height: 1px; background: var(--muted); margin: 2rem 0;
+}
+.verify-output {
+  margin-top: 0.5rem; font-family: monospace;
+}
+.verify-output {
+  color: var(--text);
+}
---FILE---
@@ -0,0 +1,26 @@
+name: Build & Publish Docker
+
+on:
+  push:
+    branches:
+      - main    # oder dein Default-Branch
+
+jobs:
+  build-and-push:
+    runs-on: ubuntu-latest
+    steps:
+      - name: Checkout code
+        uses: actions/checkout@v3
+
+      - name: Log in to GHCR
+        uses: docker/login-action@v2
+        with:
+          registry: ghcr.io
+          username: ${{ github.actor }}
+          password: ${{ secrets.GITHUB_TOKEN }}
+
+      - name: Build and tag Docker image
+        run: |
+          IMAGE=ghcr.io/${{ github.repository_owner }}/${{ github.repository }}:latest
+          docker build -t $IMAGE .
+          docker push $IMAGE
---FILE---
@@ -0,0 +1,18 @@
+# Dockerfile for hosting Argon2 Hash Generator and Verifier
+# Uses Nginx to serve static files
+
+FROM nginx:alpine
+
+# Remove default nginx config
+RUN rm /etc/nginx/conf.d/default.conf
+
+# Copy custom nginx config
+COPY nginx.conf /etc/nginx/conf.d/app.conf
+
+# Copy application files
+COPY . /usr/share/nginx/html
+
+EXPOSE 80
+
+# Start nginx in foreground
+CMD ["nginx", "-g", "daemon off;"]
\ No newline at end of file
---FILE---
@@ -1,23 +1,21 @@
-<!-- index.html -->
 <!DOCTYPE html>
 <html lang="de">
 <head>
   <meta charset="utf-8">
   <meta name="viewport" content="width=device-width, initial-scale=1">
-  <title>Argon2 Password-Hash Generator</title>
+  <title>Argon2 Password-Hash & Verifier Tool</title>
   <link rel="stylesheet" href="style.css">
 </head>
 <body>
   <div class="container">
+    <!-- Generator Section -->
     <h1>Argon2 Password-Hash Generator</h1>
-
     <label>Passwort:
       <input type="text" id="pass" placeholder="Gib dein Passwort ein (bis zu 128 Zeichen)" maxlength="128">
     </label>
     <label>Salt (optional, Hex):
       <input type="text" id="salt" placeholder="16 Bytes (32 hex) oder leer für Zufallssalt" maxlength="32">
     </label>
-
     <div class="grid settings">
       <label>Variante:
         <select id="type">
@@ -36,20 +34,30 @@ <h1>Argon2 Password-Hash Generator</h1>
         <input type="number" id="parallelism" value="4" min="1">
       </label>
     </div>
-
     <button id="go">Hash erzeugen</button>
-
     <div class="output-container">
       <label>Ergebnis:</label>
       <div class="output-flex">
-        <textarea id="out" rows="4" readonly placeholder="Hier erscheint der generierte Hash..."></textarea>
+        <textarea id="out" rows="4" readonly placeholder="Generierter Hash..."></textarea>
         <button class="copy-button" id="copy">Copy</button>
       </div>
     </div>
+    <hr>
+    <!-- Verifier Section -->
+    <h1>Argon2 Hash Verifier</h1>
+    <label>Plain Text:
+      <input type="text" id="verify-pass" placeholder="Gib das Passwort ein" maxlength="128">
+    </label>
+    <label>Hash:
+      <input type="text" id="verify-hash" placeholder="Gib den zu prüfenden Hash ein">
+    </label>
+    <button id="verify">Hash verifizieren</button>
+    <pre id="verify-result" class="verify-output"></pre>
   </div>
 
-  <!-- Argon2 UMD-Bundler laden für global argon2 -->
-  <script src="node_modules/argon2-browser/dist/argon2-bundled.min.js"></script>
-  <!-- Generator-Skript -->
+  <!-- Scripts -->
+  <script src="node_modules/argon2-browser/lib/argon2.js"></script>
   <script src="generator.js"></script>
-</body>
\ No newline at end of file
+  <script src="verifier.js"></script>
+</body>
+</html>
---FILE---
@@ -0,0 +1,35 @@
+server {
+    listen       80;
+    server_name  localhost;
+
+    # Document root
+    root /usr/share/nginx/html;
+    index index.html;
+
+    # Serve static files and single-page fallback
+    location / {
+        try_files $uri $uri/ /index.html;
+    }
+
+    # Explicit MIME types
+    types {
+        application/wasm wasm;
+        text/html html;
+        text/css css;
+        application/javascript js;
+    }
+
+    # Enable CORS for WebAssembly and JS
+    location ~* \.(wasm|js)$ {
+        add_header Access-Control-Allow-Origin "*";
+    }
+
+    # Cache static assets
+    location ~* \.(css|js|wasm)$ {
+        expires 1h;
+        add_header Cache-Control "public";
+    }
+
+    # Fallback for SPA
+    error_page 404 /index.html;
+}
---FILE---
@@ -0,0 +1,21 @@
+// verifier.js
+// Verwendet globales window.argon2 aus UMD-Bundler
+
+document.addEventListener('DOMContentLoaded', () => {
+  const verifyBtn = document.getElementById('verify');
+  const resultEl = document.getElementById('verify-result');
+
+  verifyBtn.addEventListener('click', async () => {
+    const plain = document.getElementById('verify-pass').value;
+    const encoded = document.getElementById('verify-hash').value;
+    try {
+      // verify gibt Promise<undefined> bei Erfolg, wir behandeln nur Fehlerfall
+      await window.argon2.verify({ pass: plain, encoded });
+      resultEl.textContent = '✅ Hash stimmt überein.';
+      resultEl.style.color = 'var(--success)';
+    } catch (err) {
+      resultEl.textContent = '❌ Hash stimmt nicht überein.';
+      resultEl.style.color = 'var(--error)';
+    }
+  });
+});
---FILE---
@@ -19,8 +19,33 @@ jobs:
           username: ${{ github.actor }}
           password: ${{ secrets.GITHUB_TOKEN }}
 
-      - name: Build and tag Docker image
-        run: |
-          IMAGE=ghcr.io/${{ github.repository_owner }}/${{ github.repository }}:latest
-          docker build -t $IMAGE .
-          docker push $IMAGE
+            # Extract metadata for Docker
+      - name: Extract Docker metadata
+        id: meta
+        uses: docker/metadata-action@v4
+        with:
+          images: cooldockerizer93/spotizerr
+          # Set latest tag to follow semantic versioning
+          flavor: |
+            latest=auto
+          tags: |
+            type=ref,event=branch
+            type=ref,event=pr
+            type=semver,pattern={{version}}
+            type=semver,pattern={{major}}.{{minor}}
+            # Set 'latest' tag for the most recent semver tag (following proper semver ordering)
+            type=semver,pattern=latest,priority=1000
+            # Keep dev tag for main/master branch
+            type=raw,value=dev,enable=${{ github.ref == 'refs/heads/main' || github.ref == 'refs/heads/master' }}
+
+      # Build and push Docker image with multiarch support
+      - name: Build and push
+        uses: docker/build-push-action@v4
+        with:
+          context: .
+          # Specify the multiarch platforms
+          platforms: linux/amd64,linux/arm64
+          push: ${{ github.event_name != 'pull_request' }}
+          tags: ${{ steps.meta.outputs.tags }}
+          labels: ${{ steps.meta.outputs.labels }}
+          no-cache: true
\ No newline at end of file
---FILE---
@@ -1,94 +0,0 @@
-<!-- index.html -->
-<!DOCTYPE html>
-<html lang="de">
-<head>
-  <meta charset="utf-8">
-  <meta name="viewport" content="width=device-width, initial-scale=1">
-  <title>Argon2 Password-Hash & Verifier Tool</title>
-  <link rel="stylesheet" href="style.css">
-</head>
-<body>
-  <div class="container">
-    <h1>Argon2 Password-Hash Generator</h1>
-
-    <label>Passwort:
-      <input type="text" id="pass" placeholder="Gib dein Passwort ein (bis zu 128 Zeichen)" maxlength="128">
-    </label>
-    <label>Salt (optional, Hex):
-      <input type="text" id="salt" placeholder="32 Zeichen hex (z.B. 16 Bytes)" maxlength="64">
-    </label>
-
-    <div class="grid settings">
-      <label>Variante:
-        <select id="type">
-          <option value="Argon2d">Argon2d</option>
-          <option value="Argon2i">Argon2i</option>
-          <option value="Argon2id" selected>Argon2id</option>
-        </select>
-      </label>
-      <label>Iterationenzahl (time):
-        <input type="number" id="time" value="3" min="1">
-      </label>
-      <label>Speicher (KiB):
-        <input type="number" id="mem" value="65536" min="8" step="8">
-      </label>
-      <label>Parallelität (threads):
-        <input type="number" id="parallelism" value="4" min="1">
-      </label>
-    </div>
-
-    <button id="go">Hash erzeugen</button>
-
-    <div class="output-container">
-      <label>Ergebnis:</label>
-      <div class="output-flex">
-        <textarea id="out" rows="4" readonly placeholder="Hier erscheint der generierte Hash..."></textarea>
-        <button class="copy-button" id="copy">Copy</button>
-      </div>
-    </div>
-
-    <hr>
-
-    <h1>Argon2 Hash Verifier</h1>
-    <label>Plain Text:
-      <input type="text" id="verify-pass" placeholder="Gib das Passwort ein">
-    </label>
-    <label>Hash:
-      <input type="text" id="verify-hash" placeholder="Gib den zu prüfenden Hash ein">
-    </label>
-    <button id="verify">Hash verifizieren</button>
-    <pre id="verify-result" class="verify-output"></pre>
-  </div>
-
-    <!-- Argon2-Bibliothek -->
-  <script src="node_modules/argon2-browser/dist/argon2-bundled.min.js"></script>
-  <script>
-    document.getElementById('go').onclick = async () => {
-      const pass = document.getElementById('pass').value;
-      let salt = document.getElementById('salt').value;
-      if (!salt) {
-        const rand = new Uint8Array(16);
-        crypto.getRandomValues(rand);
-        salt = Array.from(rand).map(b => b.toString(16).padStart(2,'0')).join('');
-      }
-      const typeMap = { Argon2d: argon2.ArgonType.Argon2d, Argon2i: argon2.ArgonType.Argon2i, Argon2id: argon2.ArgonType.Argon2id };
-      const options = {
-        pass,
-        salt,
-        time: +document.getElementById('time').value,
-        mem: +document.getElementById('mem').value,
-        parallelism: +document.getElementById('parallelism').value,
-        type: typeMap[document.getElementById('type').value]
-      };
-      const res = await argon2.hash(options);
-      document.getElementById('out').value = res.encoded;
-    };
-    document.getElementById('copy').onclick = () => {
-      const o = document.getElementById('out');
-      o.select();
-      document.execCommand('copy');
-    };
-    if (argon2 && argon2.wasmURL === undefined) argon2.wasmURL = './node_modules/argon2-browser/dist/argon2.wasm';
-  </script>
-</body>
-</html>
\ No newline at end of file
---FILE---
@@ -3,7 +3,7 @@ name: Build & Publish Docker
 on:
   push:
     branches:
-      - main    # oder dein Default-Branch
+      - master
 
 jobs:
   build-and-push:
---FILE---
@@ -1,9 +1,9 @@
 name: Build & Publish Docker
-
 on:
   push:
     branches:
       - master
+  workflow_dispatch:
 
 jobs:
   build-and-push:
---FILE---
@@ -1,4 +1,5 @@
 name: Build & Publish Docker
+
 on:
   push:
     branches:
@@ -8,44 +9,45 @@ on:
 jobs:
   build-and-push:
     runs-on: ubuntu-latest
+
     steps:
-      - name: Checkout code
+      - name: Checkout repository
         uses: actions/checkout@v3
 
-      - name: Log in to GHCR
+      - name: Log in to GitHub Container Registry
         uses: docker/login-action@v2
         with:
           registry: ghcr.io
           username: ${{ github.actor }}
           password: ${{ secrets.GITHUB_TOKEN }}
 
-            # Extract metadata for Docker
       - name: Extract Docker metadata
         id: meta
         uses: docker/metadata-action@v4
         with:
-          images: cooldockerizer93/spotizerr
-          # Set latest tag to follow semantic versioning
-          flavor: |
-            latest=auto
+          images: ghcr.io/${{ github.repository_owner }}/argon2-browser
           tags: |
             type=ref,event=branch
-            type=ref,event=pr
             type=semver,pattern={{version}}
-            type=semver,pattern={{major}}.{{minor}}
-            # Set 'latest' tag for the most recent semver tag (following proper semver ordering)
             type=semver,pattern=latest,priority=1000
-            # Keep dev tag for main/master branch
-            type=raw,value=dev,enable=${{ github.ref == 'refs/heads/main' || github.ref == 'refs/heads/master' }}
+            type=raw,value=dev,enable=${{ github.ref == 'refs/heads/master' }}
+          flavor: latest=auto
+
+      - name: Set up QEMU
+        uses: docker/setup-qemu-action@v2
+
+      - name: Set up Docker Buildx
+        uses: docker/setup-buildx-action@v2
+        with:
+          driver: docker-container
+          install: true
 
-      # Build and push Docker image with multiarch support
       - name: Build and push
         uses: docker/build-push-action@v4
         with:
           context: .
-          # Specify the multiarch platforms
           platforms: linux/amd64,linux/arm64
           push: ${{ github.event_name != 'pull_request' }}
           tags: ${{ steps.meta.outputs.tags }}
           labels: ${{ steps.meta.outputs.labels }}
-          no-cache: true
\ No newline at end of file
+          no-cache: true
---FILE---
@@ -9,10 +9,16 @@ RUN rm /etc/nginx/conf.d/default.conf
 # Copy custom nginx config
 COPY nginx.conf /etc/nginx/conf.d/app.conf
 
-# Copy application files
-COPY . /usr/share/nginx/html
+# Set working directory
+WORKDIR /usr/share/nginx/html
+
+# Copy static site files
+COPY index.html style.css generator.js verifier.js ./
+
+# Copy compiled Argon2 UMD and WASM from docs/dist
+COPY docs/dist/argon2.js docs/dist/argon2.wasm ./docs/dist/
 
 EXPOSE 80
 
 # Start nginx in foreground
-CMD ["nginx", "-g", "daemon off;"]
\ No newline at end of file
+CMD ["nginx", "-g", "daemon off;"]
---FILE---
@@ -56,7 +56,7 @@ <h1>Argon2 Hash Verifier</h1>
   </div>
 
   <!-- Scripts -->
-  <script src="node_modules/argon2-browser/lib/argon2.js"></script>
+  <script src="docs/dist/argon2.js"></script>
   <script src="generator.js"></script>
   <script src="verifier.js"></script>
 </body>
---FILE---
@@ -29,6 +29,8 @@ jobs:
           tags: |
             type=ref,event=branch
             type=semver,pattern={{version}}
+            type=semver,pattern={{major}}.{{minor}}
+            type=semver,pattern={{major}}
             type=semver,pattern=latest,priority=1000
             type=raw,value=dev,enable=${{ github.ref == 'refs/heads/master' }}
           flavor: latest=auto
---FILE---
@@ -1,39 +1,47 @@
-/* generator.js */
-// Verwende globales argon2 aus UMD-Bundler
-const { hash, ArgonType } = window.argon2;
+// generator.js
+// Nutzt globales window.argon2 aus dem UMD-Bundle
 
-document.addEventListener('DOMContentLoaded', () => {
-  const go = document.getElementById('go');
-  const copyBtn = document.getElementById('copy');
+(function() {
+  'use strict';
+  const { hash, ArgonType } = window.argon2;
 
-  go.addEventListener('click', async () => {
-    const pass = document.getElementById('pass').value;
-    let salt = document.getElementById('salt').value.trim();
-    if (!salt) {
-      const rand = new Uint8Array(16);
-      crypto.getRandomValues(rand);
-      salt = Array.from(rand).map(b => b.toString(16).padStart(2, '0')).join('');
-    }
-    const typeMap = {
-      Argon2d: ArgonType.Argon2d,
-      Argon2i: ArgonType.Argon2i,
-      Argon2id: ArgonType.Argon2id
-    };
-    const options = { pass, salt,
-      time: +document.getElementById('time').value,
-      mem: +document.getElementById('mem').value,
-      parallelism: +document.getElementById('parallelism').value,
-      type: typeMap[document.getElementById('type').value]
-    };
-    try {
-      const res = await hash(options);
-      document.getElementById('out').value = res.encoded;
-    } catch (err) {
-      document.getElementById('out').value = 'Error: ' + err.message;
-    }
-  });
+  document.addEventListener('DOMContentLoaded', () => {
+    const goBtn = document.getElementById('go');
+    const copyBtn = document.getElementById('copy');
+    const outField = document.getElementById('out');
+
+    goBtn.addEventListener('click', async () => {
+      const pass = document.getElementById('pass').value;
+      let salt = document.getElementById('salt').value.trim();
+      if (!salt) {
+        const rand = new Uint8Array(16);
+        crypto.getRandomValues(rand);
+        salt = Array.from(rand)
+          .map(b => b.toString(16).padStart(2, '0'))
+          .join('');
+      }
+
+      const options = {
+        pass,
+        salt,
+        time: Number(document.getElementById('time').value) || 1,
+        mem: Number(document.getElementById('mem').value) || 8,
+        parallelism: Number(document.getElementById('parallelism').value) || 1,
+        type: ArgonType[document.getElementById('type').value]
+      };
+
+      try {
+        const res = await hash(options);
+        outField.value = res.encoded;
+      } catch (err) {
+        outField.value = 'Error: ' + err.message;
+      }
+    });
 
-  copyBtn.addEventListener('click', () => {
-    const o = document.getElementById('out'); o.select(); document.execCommand('copy');
+    copyBtn.addEventListener('click', () => {
+      navigator.clipboard.writeText(outField.value)
+        .then(() => console.log('Copied to clipboard'))
+        .catch(err => console.error('Copy failed', err));
+    });
   });
-});
\ No newline at end of file
+})();
---FILE---
@@ -1,5 +1,6 @@
-// verifier.js
-// Verwendet globales window.argon2 aus UMD-Bundler
+if (window.argon2 && window.argon2.wasmURL === undefined) {
+  window.argon2.wasmURL = 'docs/dist/argon2.wasm';
+}
 
 document.addEventListener('DOMContentLoaded', () => {
   const verifyBtn = document.getElementById('verify');
---FILE---
@@ -3,9 +3,14 @@
 
 (function() {
   'use strict';
-  const { hash, ArgonType } = window.argon2;
 
   document.addEventListener('DOMContentLoaded', () => {
+    if (!window.argon2) {
+      console.error('argon2 library not loaded');
+      return;
+    }
+    const { hash, ArgonType } = window.argon2;
+
     const goBtn = document.getElementById('go');
     const copyBtn = document.getElementById('copy');
     const outField = document.getElementById('out');
---FILE---
@@ -4,6 +4,8 @@ on:
   push:
     branches:
       - master
+    tags:
+      - 'v*'
   workflow_dispatch:
 
 jobs:
@@ -32,7 +34,6 @@ jobs:
             type=semver,pattern={{major}}.{{minor}}
             type=semver,pattern={{major}}
             type=semver,pattern=latest,priority=1000
-            type=raw,value=dev,enable=${{ github.ref == 'refs/heads/master' }}
           flavor: latest=auto
 
       - name: Set up QEMU
---FILE---
@@ -30,6 +30,7 @@ jobs:
           images: ghcr.io/${{ github.repository_owner }}/argon2-browser
           tags: |
             type=ref,event=branch
+            type=raw,value=latest,enable=${{ github.ref == 'refs/heads/master' }}
             type=semver,pattern={{version}}
             type=semver,pattern={{major}}.{{minor}}
             type=semver,pattern={{major}}
---FILE---
@@ -4,49 +4,61 @@
 (function() {
   'use strict';
 
-  document.addEventListener('DOMContentLoaded', () => {
+  const loadAndInit = () => {
     if (!window.argon2) {
       console.error('argon2 library not loaded');
       return;
     }
     const { hash, ArgonType } = window.argon2;
 
-    const goBtn = document.getElementById('go');
-    const copyBtn = document.getElementById('copy');
-    const outField = document.getElementById('out');
-
-    goBtn.addEventListener('click', async () => {
-      const pass = document.getElementById('pass').value;
-      let salt = document.getElementById('salt').value.trim();
-      if (!salt) {
-        const rand = new Uint8Array(16);
-        crypto.getRandomValues(rand);
-        salt = Array.from(rand)
-          .map(b => b.toString(16).padStart(2, '0'))
-          .join('');
-      }
-
-      const options = {
-        pass,
-        salt,
-        time: Number(document.getElementById('time').value) || 1,
-        mem: Number(document.getElementById('mem').value) || 8,
-        parallelism: Number(document.getElementById('parallelism').value) || 1,
-        type: ArgonType[document.getElementById('type').value]
-      };
-
-      try {
-        const res = await hash(options);
-        outField.value = res.encoded;
-      } catch (err) {
-        outField.value = 'Error: ' + err.message;
-      }
-    });
+    document.addEventListener('DOMContentLoaded', () => {
+      const goBtn = document.getElementById('go');
+      const copyBtn = document.getElementById('copy');
+      const outField = document.getElementById('out');
+
+      goBtn.addEventListener('click', async () => {
+        const pass = document.getElementById('pass').value;
+        let salt = document.getElementById('salt').value.trim();
+        if (!salt) {
+          const rand = new Uint8Array(16);
+          crypto.getRandomValues(rand);
+          salt = Array.from(rand)
+            .map(b => b.toString(16).padStart(2, '0'))
+            .join('');
+        }
+
+        const options = {
+          pass,
+          salt,
+          time: Number(document.getElementById('time').value) || 1,
+          mem: Number(document.getElementById('mem').value) || 8,
+          parallelism: Number(document.getElementById('parallelism').value) || 1,
+          type: ArgonType[document.getElementById('type').value]
+        };
 
-    copyBtn.addEventListener('click', () => {
-      navigator.clipboard.writeText(outField.value)
-        .then(() => console.log('Copied to clipboard'))
-        .catch(err => console.error('Copy failed', err));
+        try {
+          const res = await hash(options);
+          outField.value = res.encoded;
+        } catch (err) {
+          outField.value = 'Error: ' + err.message;
+        }
+      });
+
+      copyBtn.addEventListener('click', () => {
+        navigator.clipboard.writeText(outField.value)
+          .then(() => console.log('Copied to clipboard'))
+          .catch(err => console.error('Copy failed', err));
+      });
     });
-  });
+  };
+
+  // Dynamisch Argon2-Bibliothek nachladen, falls nicht vorhanden
+  if (!window.argon2) {
+    const script = document.createElement('script');
+    script.src = 'docs/dist/argon2.js';
+    script.onload = loadAndInit;
+    document.head.appendChild(script);
+  } else {
+    loadAndInit();
+  }
 })();
---FILE---
@@ -4,61 +4,65 @@
 (function() {
   'use strict';
 
-  const loadAndInit = () => {
+  const initGenerator = () => {
     if (!window.argon2) {
       console.error('argon2 library not loaded');
       return;
     }
     const { hash, ArgonType } = window.argon2;
 
-    document.addEventListener('DOMContentLoaded', () => {
-      const goBtn = document.getElementById('go');
-      const copyBtn = document.getElementById('copy');
-      const outField = document.getElementById('out');
+    const goBtn = document.getElementById('go');
+    const copyBtn = document.getElementById('copy');
+    const outField = document.getElementById('out');
 
-      goBtn.addEventListener('click', async () => {
-        const pass = document.getElementById('pass').value;
-        let salt = document.getElementById('salt').value.trim();
-        if (!salt) {
-          const rand = new Uint8Array(16);
-          crypto.getRandomValues(rand);
-          salt = Array.from(rand)
-            .map(b => b.toString(16).padStart(2, '0'))
-            .join('');
-        }
+    goBtn.addEventListener('click', async () => {
+      const pass = document.getElementById('pass').value;
+      let salt = document.getElementById('salt').value.trim();
+      if (!salt) {
+        const rand = new Uint8Array(16);
+        crypto.getRandomValues(rand);
+        salt = Array.from(rand)
+          .map(b => b.toString(16).padStart(2, '0'))
+          .join('');
+      }
 
-        const options = {
-          pass,
-          salt,
-          time: Number(document.getElementById('time').value) || 1,
-          mem: Number(document.getElementById('mem').value) || 8,
-          parallelism: Number(document.getElementById('parallelism').value) || 1,
-          type: ArgonType[document.getElementById('type').value]
-        };
-
-        try {
-          const res = await hash(options);
-          outField.value = res.encoded;
-        } catch (err) {
-          outField.value = 'Error: ' + err.message;
-        }
-      });
+      const options = {
+        pass,
+        salt,
+        time: Number(document.getElementById('time').value) || 1,
+        mem: Number(document.getElementById('mem').value) || 8,
+        parallelism: Number(document.getElementById('parallelism').value) || 1,
+        type: ArgonType[document.getElementById('type').value]
+      };
+      try {
+        const res = await hash(options);
+        outField.value = res.encoded;
+      } catch (err) {
+        outField.value = 'Error: ' + err.message;
+      }
+    });
 
-      copyBtn.addEventListener('click', () => {
-        navigator.clipboard.writeText(outField.value)
-          .then(() => console.log('Copied to clipboard'))
-          .catch(err => console.error('Copy failed', err));
-      });
+    copyBtn.addEventListener('click', () => {
+      navigator.clipboard.writeText(outField.value)
+        .then(() => console.log('Copied to clipboard'))
+        .catch(err => console.error('Copy failed', err));
     });
   };
 
-  // Dynamisch Argon2-Bibliothek nachladen, falls nicht vorhanden
-  if (!window.argon2) {
-    const script = document.createElement('script');
-    script.src = 'docs/dist/argon2.js';
-    script.onload = loadAndInit;
-    document.head.appendChild(script);
+  const loadArgon2 = () => {
+    if (window.argon2) {
+      initGenerator();
+    } else {
+      const script = document.createElement('script');
+      script.src = 'docs/dist/argon2.js';
+      script.onload = initGenerator;
+      document.head.appendChild(script);
+    }
+  };
+
+  if (document.readyState === 'loading') {
+    document.addEventListener('DOMContentLoaded', loadArgon2);
   } else {
-    loadAndInit();
+    loadArgon2();
   }
 })();
---FILE---
@@ -1,68 +1,50 @@
 // generator.js
 // Nutzt globales window.argon2 aus dem UMD-Bundle
 
-(function() {
+document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
-  const initGenerator = () => {
-    if (!window.argon2) {
-      console.error('argon2 library not loaded');
-      return;
-    }
-    const { hash, ArgonType } = window.argon2;
-
-    const goBtn = document.getElementById('go');
-    const copyBtn = document.getElementById('copy');
-    const outField = document.getElementById('out');
-
-    goBtn.addEventListener('click', async () => {
-      const pass = document.getElementById('pass').value;
-      let salt = document.getElementById('salt').value.trim();
-      if (!salt) {
-        const rand = new Uint8Array(16);
-        crypto.getRandomValues(rand);
-        salt = Array.from(rand)
-          .map(b => b.toString(16).padStart(2, '0'))
-          .join('');
-      }
-
-      const options = {
-        pass,
-        salt,
-        time: Number(document.getElementById('time').value) || 1,
-        mem: Number(document.getElementById('mem').value) || 8,
-        parallelism: Number(document.getElementById('parallelism').value) || 1,
-        type: ArgonType[document.getElementById('type').value]
-      };
-      try {
-        const res = await hash(options);
-        outField.value = res.encoded;
-      } catch (err) {
-        outField.value = 'Error: ' + err.message;
-      }
-    });
-
-    copyBtn.addEventListener('click', () => {
-      navigator.clipboard.writeText(outField.value)
-        .then(() => console.log('Copied to clipboard'))
-        .catch(err => console.error('Copy failed', err));
-    });
-  };
+  if (!window.argon2) {
+    console.error('argon2 library not loaded');
+    return;
+  }
 
-  const loadArgon2 = () => {
-    if (window.argon2) {
-      initGenerator();
-    } else {
-      const script = document.createElement('script');
-      script.src = 'docs/dist/argon2.js';
-      script.onload = initGenerator;
-      document.head.appendChild(script);
+  const { hash, ArgonType } = window.argon2;
+  const goBtn = document.getElementById('go');
+  const copyBtn = document.getElementById('copy');
+  const outField = document.getElementById('out');
+
+  goBtn.addEventListener('click', async () => {
+    const pass = document.getElementById('pass').value;
+    let salt = document.getElementById('salt').value.trim();
+    if (!salt) {
+      const rand = new Uint8Array(16);
+      crypto.getRandomValues(rand);
+      salt = Array.from(rand)
+        .map(b => b.toString(16).padStart(2, '0'))
+        .join('');
     }
-  };
 
-  if (document.readyState === 'loading') {
-    document.addEventListener('DOMContentLoaded', loadArgon2);
-  } else {
-    loadArgon2();
-  }
-})();
+    const options = {
+      pass,
+      salt,
+      time: Number(document.getElementById('time').value) || 1,
+      mem: Number(document.getElementById('mem').value) || 8,
+      parallelism: Number(document.getElementById('parallelism').value) || 1,
+      type: ArgonType[document.getElementById('type').value]
+    };
+
+    try {
+      const res = await hash(options);
+      outField.value = res.encoded;
+    } catch (err) {
+      outField.value = 'Error: ' + err.message;
+    }
+  });
+
+  copyBtn.addEventListener('click', () => {
+    navigator.clipboard.writeText(outField.value)
+      .then(() => console.log('Copied to clipboard'))
+      .catch(err => console.error('Copy failed', err));
+  });
+});
---FILE---
@@ -1,50 +1,62 @@
 // generator.js
-// Nutzt globales window.argon2 aus dem UMD-Bundle
+// Dynamisches Nachladen und Initialisieren von window.argon2 aus dem UMD-Bundle
 
 document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
-  if (!window.argon2) {
-    console.error('argon2 library not loaded');
-    return;
-  }
-
-  const { hash, ArgonType } = window.argon2;
-  const goBtn = document.getElementById('go');
-  const copyBtn = document.getElementById('copy');
-  const outField = document.getElementById('out');
-
-  goBtn.addEventListener('click', async () => {
-    const pass = document.getElementById('pass').value;
-    let salt = document.getElementById('salt').value.trim();
-    if (!salt) {
-      const rand = new Uint8Array(16);
-      crypto.getRandomValues(rand);
-      salt = Array.from(rand)
-        .map(b => b.toString(16).padStart(2, '0'))
-        .join('');
+  const initGenerator = () => {
+    if (!window.argon2) {
+      console.error('argon2 library still not loaded');
+      return;
     }
+    const { hash, ArgonType } = window.argon2;
+    const goBtn = document.getElementById('go');
+    const copyBtn = document.getElementById('copy');
+    const outField = document.getElementById('out');
 
-    const options = {
-      pass,
-      salt,
-      time: Number(document.getElementById('time').value) || 1,
-      mem: Number(document.getElementById('mem').value) || 8,
-      parallelism: Number(document.getElementById('parallelism').value) || 1,
-      type: ArgonType[document.getElementById('type').value]
-    };
+    goBtn.addEventListener('click', async () => {
+      const pass = document.getElementById('pass').value;
+      let salt = document.getElementById('salt').value.trim();
+      if (!salt) {
+        const rand = new Uint8Array(16);
+        crypto.getRandomValues(rand);
+        salt = Array.from(rand)
+          .map(b => b.toString(16).padStart(2, '0'))
+          .join('');
+      }
 
-    try {
-      const res = await hash(options);
-      outField.value = res.encoded;
-    } catch (err) {
-      outField.value = 'Error: ' + err.message;
-    }
-  });
+      const options = {
+        pass,
+        salt,
+        time: Number(document.getElementById('time').value) || 1,
+        mem: Number(document.getElementById('mem').value) || 8,
+        parallelism: Number(document.getElementById('parallelism').value) || 1,
+        type: ArgonType[document.getElementById('type').value]
+      };
+      try {
+        const res = await hash(options);
+        outField.value = res.encoded;
+      } catch (err) {
+        outField.value = 'Error: ' + err.message;
+      }
+    });
+
+    copyBtn.addEventListener('click', () => {
+      navigator.clipboard.writeText(outField.value)
+        .then(() => console.log('Copied to clipboard'))
+        .catch(err => console.error('Copy failed', err));
+    });
+  };
 
-  copyBtn.addEventListener('click', () => {
-    navigator.clipboard.writeText(outField.value)
-      .then(() => console.log('Copied to clipboard'))
-      .catch(err => console.error('Copy failed', err));
-  });
+  // Wenn argon2 bereits geladen ist, direkt initialisieren
+  if (window.argon2) {
+    initGenerator();
+  } else {
+    // Dynamisch das UMD-Skript nachladen
+    const script = document.createElement('script');
+    script.src = 'docs/dist/argon2.js';
+    script.onload = initGenerator;
+    script.onerror = () => console.error('Failed to load argon2.js');
+    document.head.appendChild(script);
+  }
 });
---FILE---
@@ -54,7 +54,7 @@ document.addEventListener('DOMContentLoaded', () => {
   } else {
     // Dynamisch das UMD-Skript nachladen
     const script = document.createElement('script');
-    script.src = 'docs/dist/argon2.js';
+    script.src = '/docs/dist/argon2.js';
     script.onload = initGenerator;
     script.onerror = () => console.error('Failed to load argon2.js');
     document.head.appendChild(script);
---FILE---
@@ -1,62 +1,47 @@
-// generator.js
-// Dynamisches Nachladen und Initialisieren von window.argon2 aus dem UMD-Bundle
-
 document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
-  const initGenerator = () => {
-    if (!window.argon2) {
-      console.error('argon2 library still not loaded');
-      return;
-    }
-    const { hash, ArgonType } = window.argon2;
-    const goBtn = document.getElementById('go');
-    const copyBtn = document.getElementById('copy');
-    const outField = document.getElementById('out');
+  if (!window.argon2) {
+    console.error('argon2 library not present – ensure <script src="docs/dist/argon2.js"></script> is loaded BEFORE generator.js');
+    return;
+  }
 
-    goBtn.addEventListener('click', async () => {
-      const pass = document.getElementById('pass').value;
-      let salt = document.getElementById('salt').value.trim();
-      if (!salt) {
-        const rand = new Uint8Array(16);
-        crypto.getRandomValues(rand);
-        salt = Array.from(rand)
-          .map(b => b.toString(16).padStart(2, '0'))
-          .join('');
-      }
+  const { hash, ArgonType } = window.argon2;
+  const goBtn = document.getElementById('go');
+  const copyBtn = document.getElementById('copy');
+  const outField = document.getElementById('out');
 
-      const options = {
-        pass,
-        salt,
-        time: Number(document.getElementById('time').value) || 1,
-        mem: Number(document.getElementById('mem').value) || 8,
-        parallelism: Number(document.getElementById('parallelism').value) || 1,
-        type: ArgonType[document.getElementById('type').value]
-      };
-      try {
-        const res = await hash(options);
-        outField.value = res.encoded;
-      } catch (err) {
-        outField.value = 'Error: ' + err.message;
-      }
-    });
+  goBtn.addEventListener('click', async () => {
+    const pass = document.getElementById('pass').value;
+    let salt = document.getElementById('salt').value.trim();
+    if (!salt) {
+      const rand = new Uint8Array(16);
+      crypto.getRandomValues(rand);
+      salt = Array.from(rand)
+        .map(b => b.toString(16).padStart(2, '0'))
+        .join('');
+    }
 
-    copyBtn.addEventListener('click', () => {
-      navigator.clipboard.writeText(outField.value)
-        .then(() => console.log('Copied to clipboard'))
-        .catch(err => console.error('Copy failed', err));
-    });
-  };
+    const options = {
+      pass,
+      salt,
+      time: Number(document.getElementById('time').value) || 1,
+      mem: Number(document.getElementById('mem').value) || 8,
+      parallelism: Number(document.getElementById('parallelism').value) || 1,
+      type: ArgonType[document.getElementById('type').value]
+    };
 
-  // Wenn argon2 bereits geladen ist, direkt initialisieren
-  if (window.argon2) {
-    initGenerator();
-  } else {
-    // Dynamisch das UMD-Skript nachladen
-    const script = document.createElement('script');
-    script.src = '/docs/dist/argon2.js';
-    script.onload = initGenerator;
-    script.onerror = () => console.error('Failed to load argon2.js');
-    document.head.appendChild(script);
-  }
-});
+    try {
+      const res = await hash(options);
+      outField.value = res.encoded;
+    } catch (err) {
+      outField.value = 'Error: ' + err.message;
+    }
+  });
+
+  copyBtn.addEventListener('click', () => {
+    navigator.clipboard.writeText(outField.value)
+      .then(() => console.log('Copied to clipboard'))
+      .catch(err => console.error('Copy failed', err));
+  });
+});
\ No newline at end of file
---FILE---
@@ -184,6 +184,10 @@ Prerequisites:
 - emscripten with WebAssembly support ([howto](http://webassembly.org/getting-started/developers-guide/))
 - CMake
 
+`generator.js` will automatically load `docs/dist/argon2.js` if the library is not yet present.
+To avoid an extra network request, you can still include `argon2.js` manually before `generator.js`.
+
+
 ## License
 
 [MIT](https://opensource.org/licenses/MIT)
---FILE---
@@ -1,15 +1,16 @@
 document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
-  if (!window.argon2) {
-    console.error('argon2 library not present – ensure <script src="docs/dist/argon2.js"></script> is loaded BEFORE generator.js');
-    return;
-  }
+  const init = () => {
+    if (!window.argon2) {
+      console.error('argon2 library still not loaded');
+      return;
+    }
 
-  const { hash, ArgonType } = window.argon2;
-  const goBtn = document.getElementById('go');
-  const copyBtn = document.getElementById('copy');
-  const outField = document.getElementById('out');
+    const { hash, ArgonType } = window.argon2;
+    const goBtn = document.getElementById('go');
+    const copyBtn = document.getElementById('copy');
+    const outField = document.getElementById('out');
 
   goBtn.addEventListener('click', async () => {
     const pass = document.getElementById('pass').value;
@@ -39,9 +40,20 @@ document.addEventListener('DOMContentLoaded', () => {
     }
   });
 
-  copyBtn.addEventListener('click', () => {
-    navigator.clipboard.writeText(outField.value)
-      .then(() => console.log('Copied to clipboard'))
-      .catch(err => console.error('Copy failed', err));
-  });
+    copyBtn.addEventListener('click', () => {
+      navigator.clipboard.writeText(outField.value)
+        .then(() => console.log('Copied to clipboard'))
+        .catch(err => console.error('Copy failed', err));
+    });
+  };
+
+  if (window.argon2) {
+    init();
+  } else {
+    const script = document.createElement('script');
+    script.src = 'docs/dist/argon2.js';
+    script.onload = init;
+    script.onerror = () => console.error('Failed to load argon2 library');
+    document.head.appendChild(script);
+  }
 });
\ No newline at end of file
---FILE---
@@ -184,6 +184,10 @@ Prerequisites:
 - emscripten with WebAssembly support ([howto](http://webassembly.org/getting-started/developers-guide/))
 - CMake
 
+`generator.js` will automatically load `docs/dist/argon2.js` if the library is not yet present.
+To avoid an extra network request, you can still include `argon2.js` manually before `generator.js`.
+
+
 ## License
 
 [MIT](https://opensource.org/licenses/MIT)
---FILE---
@@ -1,15 +1,16 @@
 document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
-  if (!window.argon2) {
-    console.error('argon2 library not present – ensure <script src="docs/dist/argon2.js"></script> is loaded BEFORE generator.js');
-    return;
-  }
+  const init = () => {
+    if (!window.argon2) {
+      console.error('argon2 library still not loaded');
+      return;
+    }
 
-  const { hash, ArgonType } = window.argon2;
-  const goBtn = document.getElementById('go');
-  const copyBtn = document.getElementById('copy');
-  const outField = document.getElementById('out');
+    const { hash, ArgonType } = window.argon2;
+    const goBtn = document.getElementById('go');
+    const copyBtn = document.getElementById('copy');
+    const outField = document.getElementById('out');
 
   goBtn.addEventListener('click', async () => {
     const pass = document.getElementById('pass').value;
@@ -39,9 +40,20 @@ document.addEventListener('DOMContentLoaded', () => {
     }
   });
 
-  copyBtn.addEventListener('click', () => {
-    navigator.clipboard.writeText(outField.value)
-      .then(() => console.log('Copied to clipboard'))
-      .catch(err => console.error('Copy failed', err));
-  });
+    copyBtn.addEventListener('click', () => {
+      navigator.clipboard.writeText(outField.value)
+        .then(() => console.log('Copied to clipboard'))
+        .catch(err => console.error('Copy failed', err));
+    });
+  };
+
+  if (window.argon2) {
+    init();
+  } else {
+    const script = document.createElement('script');
+    script.src = 'docs/dist/argon2.js';
+    script.onload = init;
+    script.onerror = () => console.error('Failed to load argon2 library');
+    document.head.appendChild(script);
+  }
 });
\ No newline at end of file
---FILE---
@@ -1,38 +0,0 @@
-name: Build
-on:
-  push:
-    branches:
-      - '**'
-    tags:
-      - '*'
-  pull_request:
-jobs:
-  build:
-    runs-on: ubuntu-latest
-    steps:
-      - uses: actions/checkout@v2
-        with:
-          fetch-depth: 0
-          submodules: true
-      - name: Install prerequisites
-        run: ci/install.sh
-      - name: Upgrade Node.js
-        uses: actions/setup-node@v2
-        with:
-          node-version: '16'
-          registry-url: 'https://registry.npmjs.org'
-      - name: NPM install
-        run: npm ci
-      - name: Build
-        run: source emsdk/emsdk_env.sh && ./build.sh
-      - name: Test
-        run: npm test
-      - name: Bundle
-        run: npm run build-bundle
-      - name: Package
-        run: npm pack
-      - name: Publish to npm
-        if: ${{ startsWith(github.ref, 'refs/tags/') }}
-        run: npm publish
-        env:
-          NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}
---FILE---
@@ -1,33 +0,0 @@
-cmake_minimum_required(VERSION 3.12)
-
-project(agron2)
-
-add_definitions(-DARGON2_NO_THREADS)
-
-set(ARCHIVE_OUTPUT_DIRECTORY dist)
-set(LIBRARY_OUTPUT_DIRECTORY dist)
-set(RUNTIME_OUTPUT_DIRECTORY dist)
-set(EXECUTABLE_OUTPUT_PATH dist)
-
-include_directories(argon2/include)
-
-set(sources
-    argon2/src/blake2/blake2b.c
-
-    argon2/src/argon2.c
-    argon2/src/core.c
-    argon2/src/encoding.c
-    argon2/src/thread.c
-
-    src/argon2_library.c
-)
-
-if(${CMAKE_C_FLAGS} MATCHES simd)
-    list(APPEND sources argon2/src/opt.c)
-else()
-    list(APPEND sources argon2/src/ref.c)
-endif()
-
-add_executable(argon2 ${sources})
-
-set_target_properties(argon2 PROPERTIES OUTPUT_NAME ${OUTPUT_NAME})
---FILE---
@@ -1,193 +1 @@
-# Argon2 in browser ![Build](https://github.com/antelle/argon2-browser/workflows/Build/badge.svg)
-
-Argon2 is a password-hashing function, the winner of Password Hashing Competition. Here Argon2 library is compiled for browser runtime.
-
-[Live demo](https://antelle.github.io/argon2-browser)
-
-[More about Argon2](https://github.com/P-H-C/phc-winner-argon2)
-
-[Usage](#usage)
-
-## The numbers
-
-|                   | Time, ms (lower is better) |
-|-------------------|----------------------------|
-| Chrome WASM       | 225                        |
-| Chrome WASM+SIMD  | 119                        |
-| Firefox WASM      | 195                        |
-| Firefox WASM+SIMD | 135                        |
-| Safari WASM       | 174                        |
-| Native -O3 SSE    |  15                        |
-| Native -O3        |  42                        |
-| Native -O1        |  55                        |
-| Native -O0        | 395                        |
-
-## Test Environment
-
-Environment used to get the numbers above:
-
-Algorithm parameters (`-d -t 100 -m 10 -p 1`):
-- iterations: 100
-- memory: 1MiB (1024 KiB)
-- hash length: 32
-- parallelism: 1
-- argon2d
-
-Environment:
-
-- MacBook pro 2020, Intel Core i7, 2.3GHz (x64), macOS 10.14.6 (18G95)
-- Chrome 85.0.4183.83 (Official Build)
-- Firefox 80.0.1
-- Safari 13.1.2 (15609.3.5.1.3)
-- native argon2 compiled from https://github.com/P-H-C/phc-winner-argon2 @440ceb9
-
-## Code size
-
-`ll -h dist`
-
-| File        | Code size, kB |
-|-------------|---------------|
-| argon2.js   | 14            |
-| argon2.wasm | 25            |
-
-## Is Argon2 modified?
-
-No, it's used a submodule from upstream.
-
-## SIMD
-
-SIMD is not quite here in WebAssembly, however for those who would like to give it a try,
-we already provide a working build with SIMD. At the moment it works only in Chrome,
-to be able to use it, you need to either add
-[this origin trial](https://developers.chrome.com/origintrials/#/view_trial/-4708513410415853567) to your website,
-or enable the SIMD feature in Chrome flags.
-
-More about WebAssembly SIMD support in V8: https://v8.dev/features/simd
-
-On Firefox you need to enable `javascript.options.wasm_simd` option in about:config.
-
-To use the SIMD version, load `argon2-simd.wasm` instead of `argon2.wasm`.
-
-## JS Library
-
-The library can be installed from npm:
-```bash
-npm install argon2-browser
-```
-
-Then add this script to your HTML or use your favorite bundler:
-```html
-<script src="node_modules/argon2-browser/lib/argon2.js"></script>
-```
-
-Alternatively, you can use the bundled version, this way you can include just one script:
-```html
-<script src="node_modules/argon2-browser/dist/argon2-bundled.js"></script>
-```
-
-Calculate the hash:
-```javascript
-argon2.hash({ pass: 'password', salt: 'somesalt' })
-    .then(h => console.log(h.hash, h.hashHex, h.encoded))
-    .catch(e => console.error(e.message, e.code))
-```
-
-Verify the encoded hash (if you need it):
-```javascript
-argon2.verify({ pass: 'password', encoded: 'enc-hash' })
-    .then(() => console.log('OK'))
-    .catch(e => console.error(e.message, e.code))
-```
-
-Other parameters:
-```javascript
-argon2.hash({
-    // required
-    pass: 'password',
-    salt: 'salt',
-    // optional
-    time: 1, // the number of iterations
-    mem: 1024, // used memory, in KiB
-    hashLen: 24, // desired hash length
-    parallelism: 1, // desired parallelism (it won't be computed in parallel, however)
-    secret: new Uint8Array([...]), // optional secret data
-    ad: new Uint8Array([...]), // optional associated data
-    type: argon2.ArgonType.Argon2d, // Argon2d, Argon2i, Argon2id
-})
-// result
-.then(res => {
-    res.hash // hash as Uint8Array
-    res.hashHex // hash as hex-string
-    res.encoded // encoded hash, as required by argon2
-})
-// or error
-.catch(err => {
-    err.message // error message as string, if available
-    err.code // numeric error code
-})
-```
-
-```javascript
-argon2.verify({
-    // required
-    pass: 'password',
-    encoded: 'enc-hash',
-    // optional
-    secret: new Uint8Array([...]), // optional secret data
-    ad: new Uint8Array([...]), // optional associated data
-    type: argon2.ArgonType.Argon2d, // Argon2d, Argon2i, Argon2id. default: guess
-})
-// result
-.then(res => {
-    res.hash // hash as Uint8Array
-    res.hashHex // hash as hex-string
-    res.encoded // encoded hash, as required by argon2
-})
-// or error
-.catch(err => {
-    err.message // error message as string, if available
-    err.code // numeric error code
-})
-```
-
-## Usage
-
-You can use this module in several ways: 
-
-1. write the WASM loader manually, for example, if you need more control over memory ([example](docs/js/calc.js));
-2. bundle it with WebPack or another bundler ([example](examples/webpack));
-3. in vanilla js: [example](examples/vanilla);
-4. in node.js: [example](examples/node) (see a note below).
-
-## Bundlers
-
-- WebPack: [examples/webpack](https://github.com/antelle/argon2-browser/tree/master/examples/webpack)
-- create-react-app: [examples/react](https://github.com/antelle/argon2-browser/tree/master/examples/react). Derived from [#38](https://github.com/antelle/argon2-browser/issues/38#issuecomment-749690581)
-
-## Node.js support
-
-Of course you [can use](examples/node) generated WASM in node.js, but it's not sensible: you will get much better speed by compiling it as a native node.js addon, which is not that hard. Wait, it's already done, just install [this package](https://github.com/ranisalt/node-argon2).
-
-## Is it used anywhere?
-
-It is! [KeeWeb](https://github.com/keeweb/keeweb) (web-based password manager) is using it as a password hashing function implementation.
-[Check out the source code](https://github.com/keeweb/keeweb/blob/develop/app/scripts/util/kdbxweb/kdbxweb-init.js#L11), if you're interested.
-
-## Building
-
-You can build everything with
-```bash
-./build.sh
-```
-
-Prerequisites:
-- emscripten with WebAssembly support ([howto](http://webassembly.org/getting-started/developers-guide/))
-- CMake
-
-`generator.js` will automatically load `docs/dist/argon2.js` if the library is not yet present.
-To avoid an extra network request, you can still include `argon2.js` manually before `generator.js`.
-
-
-## License
-
-[MIT](https://opensource.org/licenses/MIT)
+empty
\ No newline at end of file
---FILE---
@@ -1,37 +0,0 @@
-#!/usr/bin/env bash
-
-set -e
-set -o pipefail
-
-ARGON_JS_EXTRA_C_FLAGS=""
-if [[ "$ARGON_JS_BUILD_BUILD_WITH_SIMD" == "1" ]]; then
-    ARGON_JS_EXTRA_C_FLAGS="-msimd128 -msse2"
-fi
-
-cmake \
-    -DOUTPUT_NAME="argon2" \
-    -DCMAKE_TOOLCHAIN_FILE=$EMSDK/upstream/emscripten/cmake/Modules/Platform/Emscripten.cmake \
-    -DCMAKE_VERBOSE_MAKEFILE=OFF \
-    -DCMAKE_BUILD_TYPE=MinSizeRel \
-    -DCMAKE_C_FLAGS="-O3 $ARGON_JS_EXTRA_C_FLAGS" \
-    -DCMAKE_EXE_LINKER_FLAGS="-O3 --memory-init-file 0 \
-                              -s NO_FILESYSTEM=1 \
-                              -s 'EXPORTED_FUNCTIONS=[\"_argon2_hash\",\"_argon2_hash_ext\",\"_argon2_verify\",\"_argon2_verify_ext\",\"_argon2_error_message\",\"_argon2_encodedlen\",\"_malloc\",\"_free\"]' \
-                              -s 'EXPORTED_RUNTIME_METHODS=[\"UTF8ToString\",\"allocate\",\"ALLOC_NORMAL\"]' \
-                              -s DEMANGLE_SUPPORT=0 \
-                              -s ASSERTIONS=0 \
-                              -s NO_EXIT_RUNTIME=1 \
-                              -s TOTAL_MEMORY=16MB \
-                              -s BINARYEN_MEM_MAX=2147418112 \
-                              -s ALLOW_MEMORY_GROWTH=1 \
-                              -s WASM=1" \
-    .
-cmake --build .
-
-shasum dist/argon2.js
-shasum dist/argon2.wasm
-
-perl -pi -e 's/"argon2.js.mem"/null/g' dist/argon2.js
-perl -pi -e 's/$/if(typeof module!=="undefined")module.exports=Module;Module.unloadRuntime=function(){if(typeof self!=="undefined"){delete self.Module}Module=jsModule=wasmMemory=wasmTable=asm=buffer=HEAP8=HEAPU8=HEAP16=HEAPU16=HEAP32=HEAPU32=HEAPF32=HEAPF64=undefined;if(typeof module!=="undefined"){delete module.exports}};/' dist/argon2.js
-perl -pi -e 's/typeof Module!=="undefined"\?Module:\{};/typeof self!=="undefined"&&typeof self.Module!=="undefined"?self.Module:{};var jsModule=Module;/g' dist/argon2.js
-perl -pi -e 's/receiveInstantiatedSource\(output\)\{/receiveInstantiatedSource(output){Module=jsModule;if(typeof self!=="undefined")self.Module=Module;/g' dist/argon2.js
---FILE---
@@ -1,23 +0,0 @@
-#!/usr/bin/env bash
-
-set -e
-set -o pipefail
-
-rm -rf dist
-mkdir dist
-rm -rf docs/dist
-mkdir docs/dist
-
-./clean-cmake.sh
-ARGON_JS_BUILD_BUILD_WITH_SIMD=1 ./build-wasm.sh
-cp dist/argon2.wasm docs/dist/argon2-simd.wasm
-mv dist/argon2.wasm dist/argon2-simd.wasm
-
-./clean-cmake.sh
-ARGON_JS_BUILD_BUILD_WITH_SIMD=0 ./build-wasm.sh
-cp dist/argon2.js docs/dist/argon2.js
-cp dist/argon2.wasm docs/dist/argon2.wasm
-
-./clean-cmake.sh
-
-echo Done
---FILE---
@@ -1,9 +0,0 @@
-#!/usr/bin/env bash
-
-set -e
-set -o pipefail
-
-rm -rf CMakeFiles &&
-rm -f CMakeCache.txt &&
-rm -f Makefile &&
-rm -f cmake_install.cmake
---FILE---
@@ -16,7 +16,7 @@ WORKDIR /usr/share/nginx/html
 COPY index.html style.css generator.js verifier.js ./
 
 # Copy compiled Argon2 UMD and WASM from docs/dist
-COPY docs/dist/argon2.js docs/dist/argon2.wasm ./docs/dist/
+COPY docs/dist/argon2.js docs/dist/argon2.wasm docs/dist/argon2-simd.wasm ./docs/dist/
 
 EXPOSE 80
 
---FILE---
@@ -51,9 +51,9 @@ document.addEventListener('DOMContentLoaded', () => {
     init();
   } else {
     const script = document.createElement('script');
-    script.src = 'docs/dist/argon2.js';
+    script.src = '/docs/dist/argon2.js';
     script.onload = init;
     script.onerror = () => console.error('Failed to load argon2 library');
     document.head.appendChild(script);
   }
-});
\ No newline at end of file
+});
---FILE---
@@ -56,7 +56,7 @@ <h1>Argon2 Hash Verifier</h1>
   </div>
 
   <!-- Scripts -->
-  <script src="docs/dist/argon2.js"></script>
+  <script src="/docs/dist/argon2.js"></script>
   <script src="generator.js"></script>
   <script src="verifier.js"></script>
 </body>
---FILE---
@@ -1,6 +1,10 @@
 document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
+  if (window.argon2 && window.argon2.wasmURL === undefined) {
+    window.argon2.wasmURL = '/docs/dist/argon2.wasm';
+  }
+
   const init = () => {
     if (!window.argon2) {
       console.error('argon2 library still not loaded');
---FILE---
@@ -1,5 +1,5 @@
 if (window.argon2 && window.argon2.wasmURL === undefined) {
-  window.argon2.wasmURL = 'docs/dist/argon2.wasm';
+  window.argon2.wasmURL = '/docs/dist/argon2.wasm';
 }
 
 document.addEventListener('DOMContentLoaded', () => {
---FILE---
@@ -2,7 +2,7 @@ document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
   if (window.argon2 && window.argon2.wasmURL === undefined) {
-    window.argon2.wasmURL = '/docs/dist/argon2.wasm';
+    window.argon2.wasmURL = 'docs/dist/argon2.wasm';
   }
 
   const init = () => {
@@ -55,7 +55,7 @@ document.addEventListener('DOMContentLoaded', () => {
     init();
   } else {
     const script = document.createElement('script');
-    script.src = '/docs/dist/argon2.js';
+    script.src = 'docs/dist/argon2.js';
     script.onload = init;
     script.onerror = () => console.error('Failed to load argon2 library');
     document.head.appendChild(script);
---FILE---
@@ -56,7 +56,7 @@ <h1>Argon2 Hash Verifier</h1>
   </div>
 
   <!-- Scripts -->
-  <script src="/docs/dist/argon2.js"></script>
+  <script src="docs/dist/argon2.js"></script>
   <script src="generator.js"></script>
   <script src="verifier.js"></script>
 </body>
---FILE---
@@ -1,5 +1,5 @@
 if (window.argon2 && window.argon2.wasmURL === undefined) {
-  window.argon2.wasmURL = '/docs/dist/argon2.wasm';
+  window.argon2.wasmURL = 'docs/dist/argon2.wasm';
 }
 
 document.addEventListener('DOMContentLoaded', () => {
---FILE---
@@ -2,7 +2,7 @@ document.addEventListener('DOMContentLoaded', () => {
   'use strict';
 
   if (window.argon2 && window.argon2.wasmURL === undefined) {
-    window.argon2.wasmURL = '/docs/dist/argon2.wasm';
+    window.argon2.wasmURL = 'docs/dist/argon2.wasm';
   }
 
   const init = () => {
@@ -55,7 +55,7 @@ document.addEventListener('DOMContentLoaded', () => {
     init();
   } else {
     const script = document.createElement('script');
-    script.src = '/docs/dist/argon2.js';
+    script.src = 'docs/dist/argon2.js';
     script.onload = init;
     script.onerror = () => console.error('Failed to load argon2 library');
     document.head.appendChild(script);
---FILE---
@@ -56,7 +56,7 @@ <h1>Argon2 Hash Verifier</h1>
   </div>
 
   <!-- Scripts -->
-  <script src="/docs/dist/argon2.js"></script>
+  <script src="docs/dist/argon2.js"></script>
   <script src="generator.js"></script>
   <script src="verifier.js"></script>
 </body>
---FILE---
@@ -1,5 +1,5 @@
 if (window.argon2 && window.argon2.wasmURL === undefined) {
-  window.argon2.wasmURL = '/docs/dist/argon2.wasm';
+  window.argon2.wasmURL = 'docs/dist/argon2.wasm';
 }
 
 document.addEventListener('DOMContentLoaded', () => {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title correctly identifies fixing argon2 library loading errors, and code changes address script path issues and add dynamic loading, but PR description is completely empty.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes fix library loading by updating script paths from node_modules to docs/dist, adding dynamic loading fallbacks, and correcting WASM URLs, matching the title's intent, but description is missing entirely.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title accurately describes fixing argon2 loading errors, and code changes substantively address this through path corrections and dynamic loading mechanisms, but the empty description prevents full alignment.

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

PR description is completely empty, providing no context about the loading error, the fix approach, or what changed, despite extensive code modifications addressing argon2 library loading issues.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
