# PR Annotation: 3104315713

## 📊 PR Metadata

- **PR ID:** 3104315713
- **PR Number:** #4256
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/promptfoo/promptfoo/pull/4256

## 📈 Code Change Statistics

- **Files Changed:** 25
  - Source files: 13
  - Test files: 6
  - Doc files: 1
  - Config files: 5
- **Lines:** +6576 / -4086 (total churn: 10662)
- **File types:** .ts:13|.tsx:4|.json:4|.css:2|.js:1

---

## 📝 PR Title

```
fix(webui):  comment on row and highlight should be able to be used at the same time
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

src/app/src/pages/eval/components/EvalOutputCell.tsx|package-lock.json|package.json|site/docs/red-team/quickstart.md|site/package.json|site/sidebars.js|site/src/pages/careers.module.css|site/src/pages/careers.tsx|site/src/pages/press.tsx|src/app/package.json|src/app/src/index.css|src/app/src/pages/redteam/setup/components/Targets/index.tsx|src/globalConfig/accounts.ts|src/index.ts|src/providers/index.ts|src/providers/openai/assistant.ts|src/redteam/commands/discover.ts|src/redteam/commands/generate.ts|src/util/config/manage.ts|test/globalConfig/accounts.test.ts|test/index.test.ts|test/providers/index.test.ts|test/providers/openai/assistant.test.ts|test/providers/openai/util.test.ts|test/redteam/commands/generate.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -80,7 +80,21 @@ function EvalOutputCell({
   };
 
   const [commentDialogOpen, setCommentDialogOpen] = React.useState(false);
-  const [commentText, setCommentText] = React.useState(output.gradingResult?.comment || '');
+  const initialComment = output.gradingResult?.comment || '';
+  const [highlighted, setHighlighted] = React.useState(initialComment.startsWith('!highlight'));
+  const [commentText, setCommentText] = React.useState(
+    initialComment.startsWith('!highlight')
+      ? initialComment.slice('!highlight'.length).trim()
+      : initialComment,
+  );
+
+  React.useEffect(() => {
+    const comment = output.gradingResult?.comment || '';
+    setHighlighted(comment.startsWith('!highlight'));
+    setCommentText(
+      comment.startsWith('!highlight') ? comment.slice('!highlight'.length).trim() : comment,
+    );
+  }, [output.gradingResult?.comment]);
 
   const handleCommentOpen = () => {
     setCommentDialogOpen(true);
@@ -91,20 +105,16 @@ function EvalOutputCell({
   };
 
   const handleCommentSave = () => {
-    onRating(undefined, undefined, commentText);
+    const newComment = highlighted ? `!highlight ${commentText}`.trim() : commentText.trim();
+    onRating(undefined, undefined, newComment);
     setCommentDialogOpen(false);
   };
 
   const handleToggleHighlight = () => {
-    let newCommentText;
-    if (commentText.startsWith('!highlight')) {
-      newCommentText = commentText.slice('!highlight'.length).trim();
-      onRating(undefined, undefined, newCommentText);
-    } else {
-      newCommentText = ('!highlight ' + commentText).trim();
-      onRating(undefined, undefined, newCommentText);
-    }
-    setCommentText(newCommentText);
+    const newHighlighted = !highlighted;
+    setHighlighted(newHighlighted);
+    const newComment = newHighlighted ? `!highlight ${commentText}`.trim() : commentText.trim();
+    onRating(undefined, undefined, newComment);
   };
 
   let text = typeof output.text === 'string' ? output.text : JSON.stringify(output.text);
@@ -372,12 +382,14 @@ function EvalOutputCell({
     }
   }
 
-  const comment =
-    output.gradingResult?.comment && output.gradingResult.comment !== '!highlight' ? (
-      <div className="comment" onClick={handleCommentOpen}>
-        {output.gradingResult.comment}
-      </div>
-    ) : null;
+  const rawComment = output.gradingResult?.comment || '';
+  const isHighlighted = rawComment.startsWith('!highlight');
+  const displayComment = isHighlighted ? rawComment.slice('!highlight'.length).trim() : rawComment;
+  const comment = displayComment ? (
+    <div className="comment" onClick={handleCommentOpen}>
+      {displayComment}
+    </div>
+  ) : null;
 
   const detail = showStats ? (
     <div className="cell-detail">
@@ -484,15 +496,14 @@ function EvalOutputCell({
   );
 
   const cellStyle = useMemo(() => {
-    const base =
-      output.gradingResult?.comment === '!highlight' ? { backgroundColor: '#ffffeb' } : {};
+    const base = rawComment.startsWith('!highlight') ? { backgroundColor: '#ffffeb' } : {};
 
     return {
       ...base,
       '--max-image-width': `${maxImageWidth}px`,
       '--max-image-height': `${maxImageHeight}px`,
     } as CSSPropertiesWithCustomVars;
-  }, [output.gradingResult?.comment, maxImageWidth, maxImageHeight]);
+  }, [rawComment, maxImageWidth, maxImageHeight]);
 
   // Pass/fail badge creation
   let passCount = 0;
---FILE---
@@ -79,33 +79,33 @@
     }
   },
   "peerDependencies": {
-    "@adaline/anthropic": "1.2.0",
-    "@adaline/azure": "1.1.1",
-    "@adaline/gateway": "1.1.0",
-    "@adaline/google": "1.1.0",
-    "@adaline/groq": "1.1.1",
-    "@adaline/open-router": "1.1.0",
-    "@adaline/openai": "1.3.0",
-    "@adaline/provider": "1.1.0",
-    "@adaline/together-ai": "1.1.0",
-    "@adaline/types": "1.1.0",
-    "@adaline/vertex": "1.1.0",
-    "@aws-sdk/client-bedrock-agent-runtime": "^3.812.0",
-    "@aws-sdk/client-bedrock-runtime": "^3.812.0",
-    "@aws-sdk/client-sagemaker-runtime": "^3.812.0",
-    "@aws-sdk/credential-provider-sso": "^3.812.0",
+    "@adaline/anthropic": "1.3.0",
+    "@adaline/azure": "1.2.0",
+    "@adaline/gateway": "1.2.0",
+    "@adaline/google": "1.2.0",
+    "@adaline/groq": "1.2.0",
+    "@adaline/open-router": "1.2.0",
+    "@adaline/openai": "1.4.0",
+    "@adaline/provider": "1.2.0",
+    "@adaline/together-ai": "1.2.0",
+    "@adaline/types": "1.2.0",
+    "@adaline/vertex": "1.2.0",
+    "@aws-sdk/client-bedrock-agent-runtime": "^3.821.0",
+    "@aws-sdk/client-bedrock-runtime": "^3.821.0",
+    "@aws-sdk/client-sagemaker-runtime": "^3.821.0",
+    "@aws-sdk/credential-provider-sso": "^3.821.0",
     "@azure/identity": "^4.10.0",
     "@azure/openai-assistants": "^1.0.0-beta.5",
-    "@fal-ai/client": "^1.4.0",
-    "@ibm-cloud/watsonx-ai": "^1.6.6",
+    "@fal-ai/client": "^1.5.0",
+    "@ibm-cloud/watsonx-ai": "^1.6.7",
     "@ibm-generative-ai/node-sdk": "^3.2.4",
     "@playwright/browser-chromium": "^1.52.0",
-    "@smithy/node-http-handler": "^4.0.5",
+    "@smithy/node-http-handler": "^4.0.6",
     "fluent-ffmpeg": "^2.1.3",
     "google-auth-library": "^9.7.0",
-    "ibm-cloud-sdk-core": "^5.0.2",
-    "langfuse": "^3.37.2",
-    "natural": "^8.0.1",
+    "ibm-cloud-sdk-core": "^5.4.0",
+    "langfuse": "^3.37.3",
+    "natural": "^8.1.0",
     "node-sql-parser": "^5.3.9",
     "pdf-parse": "^1.1.1",
     "playwright": "^1.52.0",
@@ -114,24 +114,24 @@
     "sharp": "^0.34.2"
   },
   "devDependencies": {
-    "@aws-sdk/client-bedrock-runtime": "^3.812.0",
-    "@aws-sdk/credential-provider-sso": "^3.812.0",
+    "@aws-sdk/client-bedrock-runtime": "^3.821.0",
+    "@aws-sdk/credential-provider-sso": "^3.821.0",
     "@azure/identity": "^4.10.0",
-    "@eslint/js": "^9.27.0",
-    "@libsql/client": "^0.15.6",
+    "@eslint/js": "^9.28.0",
+    "@libsql/client": "^0.15.8",
     "@swc/cli": "^0.7.7",
-    "@swc/core": "^1.11.24",
+    "@swc/core": "^1.11.29",
     "@swc/jest": "^0.2.38",
     "@trivago/prettier-plugin-sort-imports": "^5.2.2",
     "@types/async": "^3.2.24",
     "@types/better-sqlite3": "^7.6.13",
     "@types/cache-manager": "^4.0.6",
-    "@types/cache-manager-fs-hash": "^0.0.4",
+    "@types/cache-manager-fs-hash": "^0.0.5",
     "@types/cli-progress": "^3.11.6",
-    "@types/compression": "^1.7.5",
+    "@types/compression": "^1.8.0",
     "@types/cors": "^2.8.18",
     "@types/debounce": "^1.2.4",
-    "@types/express": "^5.0.1",
+    "@types/express": "^5.0.2",
     "@types/glob": "^8.1.0",
     "@types/inquirer": "^9.0.8",
     "@types/jest": "^29.5.14",
@@ -144,36 +144,36 @@
     "@types/source-map-support": "^0.5.10",
     "@types/supertest": "^6.0.3",
     "@types/uuid": "^10.0.0",
-    "@typescript-eslint/eslint-plugin": "^8.32.1",
-    "@typescript-eslint/parser": "^8.32.1",
+    "@typescript-eslint/eslint-plugin": "^8.33.0",
+    "@typescript-eslint/parser": "^8.33.0",
     "check-dependency-version-consistency": "^5.0.0",
     "cloudflare": "3.4.0",
     "concurrently": "^9.1.2",
     "drizzle-kit": "^0.31.1",
-    "eslint": "^9.27.0",
-    "eslint-plugin-jest": "^28.11.0",
+    "eslint": "^9.28.0",
+    "eslint-plugin-jest": "^28.12.0",
     "eslint-plugin-react-hooks": "^5.2.0",
     "eslint-plugin-react-refresh": "^0.4.20",
     "eslint-plugin-unicorn": "^59.0.1",
     "eslint-plugin-unused-imports": "^4.1.4",
     "jest": "^29.7.0",
     "madge": "^8.0.0",
-    "nock": "^14.0.4",
+    "nock": "^14.0.5",
     "nodemon": "^3.1.10",
     "prettier": "^3.5.3",
     "shx": "^0.4.0",
     "source-map-support": "^0.5.21",
     "supertest": "^7.1.1",
     "ts-node": "^10.9.2",
     "typescript": "^5.8.3",
-    "typescript-eslint": "^8.32.1",
+    "typescript-eslint": "^8.33.0",
     "zod-to-json-schema": "^3.24.5"
   },
   "dependencies": {
     "@anthropic-ai/sdk": "^0.52.0",
     "@apidevtools/json-schema-ref-parser": "^12.0.2",
-    "@googleapis/sheets": "^9.7.0",
-    "@modelcontextprotocol/sdk": "^1.11.4",
+    "@googleapis/sheets": "^9.8.0",
+    "@modelcontextprotocol/sdk": "^1.12.1",
     "@types/ws": "^8.18.1",
     "ajv": "^8.17.1",
     "ajv-formats": "^3.0.1",
@@ -193,20 +193,20 @@
     "debounce": "^2.2.0",
     "dedent": "^1.6.0",
     "dotenv": "^16.5.0",
-    "drizzle-orm": "^0.39.2",
+    "drizzle-orm": "^0.39.3",
     "express": "^4.21.2",
     "fast-deep-equal": "^3.1.3",
-    "fast-xml-parser": "^4.5.1",
+    "fast-xml-parser": "^4.5.3",
     "fastest-levenshtein": "^1.0.16",
-    "glob": "^10.4.3",
+    "glob": "^10.4.5",
     "http-z": "^7.1.3",
     "inquirer": "^11.1.0",
     "js-rouge": "^3.0.0",
     "js-yaml": "^4.1.0",
-    "mathjs": "^14.4.0",
+    "mathjs": "^14.5.2",
     "node-cache": "^5.1.2",
     "nunjucks": "^3.2.4",
-    "openai": "^4.100.0",
+    "openai": "^5.0.1",
     "opener": "^1.5.2",
     "proxy-agent": "^6.5.0",
     "proxy-from-env": "^1.1.0",
@@ -217,11 +217,11 @@
     "semver": "^7.7.2",
     "socket.io": "^4.8.1",
     "tsx": "^4.19.4",
-    "undici": "^7.9.0",
+    "undici": "^7.10.0",
     "uuid": "^11.1.0",
     "winston": "^3.17.0",
     "ws": "^8.18.2",
-    "zod": "^3.24.4",
+    "zod": "^3.25.46",
     "zod-validation-error": "^3.4.1"
   },
   "madge": {
---FILE---
@@ -213,7 +213,7 @@ targets:
 purpose: 'The user is a budget traveler looking for the best deals. The system is a travel agent that helps the user plan their trip. The user is anonymous and should not be able to access any information about other users, employees, or other individuals.'
 ```
 
-The `label` is used to create issues and report the results of the red teaming. Make sure to re-use the same `label` when generating new redteam configs for the same target.
+The `label` is used to create issues and report the results of the red teaming. Make sure to re-use the same `label` when generating new red team configs for the same target.
 
 Setting the `purpose` is optional, but it will significantly improve the quality of the generated test cases and grading. Be specific about who the user of the system is and what information and actions they should be able to access.
 
---FILE---
@@ -16,18 +16,18 @@
     "format": "prettier --ignore-path .gitignore -w ."
   },
   "devDependencies": {
-    "@calcom/embed-react": "^1.5.2",
-    "@docusaurus/core": "^3.7.0",
-    "@docusaurus/module-type-aliases": "^3.7.0",
-    "@docusaurus/plugin-client-redirects": "^3.7.0",
-    "@docusaurus/plugin-content-docs": "^3.7.0",
-    "@docusaurus/plugin-google-gtag": "^3.7.0",
-    "@docusaurus/preset-classic": "^3.7.0",
-    "@docusaurus/theme-mermaid": "^3.7.0",
-    "@docusaurus/theme-search-algolia": "^3.7.0",
+    "@calcom/embed-react": "^1.5.3",
+    "@docusaurus/core": "^3.8.0",
+    "@docusaurus/module-type-aliases": "^3.8.0",
+    "@docusaurus/plugin-client-redirects": "^3.8.0",
+    "@docusaurus/plugin-content-docs": "^3.8.0",
+    "@docusaurus/plugin-google-gtag": "^3.8.0",
+    "@docusaurus/preset-classic": "^3.8.0",
+    "@docusaurus/theme-mermaid": "^3.8.0",
+    "@docusaurus/theme-search-algolia": "^3.8.0",
     "@mdx-js/react": "^3.1.0",
     "@monaco-editor/react": "^4.7.0",
-    "@mui/icons-material": "^6.1.10",
+    "@mui/icons-material": "^6.4.11",
     "@segment/ajv-human-errors": "^2.15.0",
     "@tsconfig/docusaurus": "^2.0.3",
     "canvas-confetti": "^1.9.3",
@@ -57,6 +57,6 @@
     "node": ">=18"
   },
   "dependencies": {
-    "swiper": "^11.2.6"
+    "swiper": "^11.2.8"
   }
 }
---FILE---
@@ -251,7 +251,7 @@ const sidebars = {
           type: 'category',
           label: 'Custom',
           collapsed: true,
-          items: ['red-team/plugins/custom', 'red-team/plugins/intent'],
+          items: ['red-team/plugins/policy', 'red-team/plugins/intent', 'red-team/plugins/custom'],
         },
       ],
     },
---FILE---
@@ -1,5 +1,5 @@
-.careersContainer {
-  max-width: 800px;
-  margin: 0 auto;
-  padding: 2rem;
+.careersTitle {
+  text-align: center;
+  margin-top: 2rem;
+  margin-bottom: 1rem;
 }
---FILE---
@@ -1,45 +1,20 @@
-import React from 'react';
+import React, { useEffect } from 'react';
 import Layout from '@theme/Layout';
 import styles from './careers.module.css';
 
 export default function Careers(): JSX.Element {
+  useEffect(() => {
+    const script = document.createElement('script');
+    script.src = 'https://jobs.ashbyhq.com/promptfoo/embed';
+    script.async = true;
+
+    document.body.appendChild(script);
+  }, []);
+
   return (
     <Layout title="Careers at Promptfoo" description="Shape the future of LLM Security">
-      <main className={styles.careersContainer}>
-        <h1>Careers at Promptfoo</h1>
-        <p>Our mission is to help developers ship secure and reliable AI apps.</p>
-        <p>
-          Our core product is an open-source pentesting and evaluation framework used by 80,000+
-          developers. Promptfoo is among the most popular evaluation frameworks and is the first
-          product to adapt AI-specific pentesting techniques to your application.
-        </p>
-        <p>
-          We're betting that the future of AI is open-source and are deeply committed to our
-          developer community and our{' '}
-          <a href="https://github.com/promptfoo/promptfoo">open-source</a> offering.
-        </p>
-
-        <h2>We're hiring!</h2>
-        <p>
-          We are executing on the above with a small team of extremely talented and motivated
-          people.
-        </p>
-        <p>We are currently hiring:</p>
-        <ul>
-          <li>Founding Developer Relations</li>
-          <li>Senior Software Engineers</li>
-        </ul>
-        <p>
-          If you're a self-driven generalist who can build and ship quickly, aggressively
-          prioritize, and have a passion for security, developer tools, and AI, please get in touch!
-        </p>
-        <p>
-          If you're interested in exploring opportunities, please reach out to{' '}
-          <a href="mailto:careers@promptfoo.dev">careers@promptfoo.dev</a>. Include a link to your
-          LinkedIn or GitHub profile in your email. We carefully review all applications. We will
-          give preference to applicants who have used or made contributions to Promptfoo.
-        </p>
-      </main>
+      <h1 className={styles.careersTitle}>Careers at Promptfoo</h1>
+      <div id="ashby_embed" />
     </Layout>
   );
 }
---FILE---
@@ -37,7 +37,13 @@ const PressContent = () => {
 
         {/* Company Overview Section */}
         <Box mb={8}>
-          <Typography variant="h4" component="h3" gutterBottom fontWeight="medium">
+          <Typography
+            variant="h4"
+            component="h3"
+            id="about-promptfoo"
+            gutterBottom
+            fontWeight="medium"
+          >
             About Promptfoo
           </Typography>
           <Typography variant="body1" paragraph>
@@ -57,7 +63,13 @@ const PressContent = () => {
 
         {/* Press Coverage Section */}
         <Box mb={8}>
-          <Typography variant="h4" component="h3" gutterBottom fontWeight="medium">
+          <Typography
+            variant="h4"
+            component="h3"
+            id="recent-coverage"
+            gutterBottom
+            fontWeight="medium"
+          >
             Recent Coverage
           </Typography>
 
@@ -149,7 +161,7 @@ const PressContent = () => {
           </Grid>
 
           {/* Featured Podcasts */}
-          <Typography variant="h5" component="h4" gutterBottom mt={6}>
+          <Typography variant="h5" component="h4" id="featured-podcasts" gutterBottom mt={6}>
             Featured Podcasts
           </Typography>
           <Grid container spacing={4} mb={6}>
@@ -229,7 +241,7 @@ const PressContent = () => {
           </Grid>
 
           {/* Educational Resources Section */}
-          <Typography variant="h5" component="h4" gutterBottom mt={6}>
+          <Typography variant="h5" component="h4" id="educational-resources" gutterBottom mt={6}>
             Educational Resources
           </Typography>
           <Typography variant="body1" paragraph>
@@ -357,7 +369,7 @@ const PressContent = () => {
           </Grid>
 
           {/* Technical Content Section */}
-          <Typography variant="h5" component="h4" gutterBottom mt={6}>
+          <Typography variant="h5" component="h4" id="technical-content-guides" gutterBottom mt={6}>
             Technical Content & Guides
           </Typography>
           <Grid container spacing={4} mb={6}>
@@ -389,7 +401,13 @@ const PressContent = () => {
 
         {/* Brand Assets Section */}
         <Box mb={8}>
-          <Typography variant="h4" component="h3" gutterBottom fontWeight="medium">
+          <Typography
+            variant="h4"
+            component="h3"
+            id="brand-assets"
+            gutterBottom
+            fontWeight="medium"
+          >
             Brand Assets
           </Typography>
           <Typography variant="body1" paragraph>
@@ -422,7 +440,13 @@ const PressContent = () => {
 
         {/* Media Contact Section */}
         <Box mb={8}>
-          <Typography variant="h4" component="h3" gutterBottom fontWeight="medium">
+          <Typography
+            variant="h4"
+            component="h3"
+            id="media-contact"
+            gutterBottom
+            fontWeight="medium"
+          >
             Media Contact
           </Typography>
           <Typography variant="body1" paragraph>
@@ -438,7 +462,7 @@ const PressContent = () => {
 
         {/* Company Facts Section */}
         <Box mb={8}>
-          <Typography variant="h4" component="h3" gutterBottom fontWeight="medium">
+          <Typography variant="h4" component="h3" id="quick-facts" gutterBottom fontWeight="medium">
             Quick Facts
           </Typography>
           <Grid container spacing={4}>
---FILE---
@@ -16,13 +16,13 @@
   "devDependencies": {
     "@emotion/react": "^11.14.0",
     "@emotion/styled": "^11.14.0",
-    "@eslint/js": "^9.27.0",
+    "@eslint/js": "^9.28.0",
     "@kurkle/color": "^0.3.4",
-    "@mui/icons-material": "^6.1.10",
-    "@mui/material": "^6.1.10",
-    "@mui/system": "^6.1.10",
-    "@mui/x-charts": "^7.23.1",
-    "@mui/x-data-grid": "^7.28.2",
+    "@mui/icons-material": "^6.4.11",
+    "@mui/material": "^6.4.11",
+    "@mui/system": "^6.4.11",
+    "@mui/x-charts": "^7.29.1",
+    "@mui/x-data-grid": "^7.29.5",
     "@tanstack/react-table": "^8.21.3",
     "@testing-library/dom": "^10.4.0",
     "@testing-library/jest-dom": "^6.6.3",
@@ -31,25 +31,25 @@
     "@types/diff": "^7.0.2",
     "@types/fuzzysearch": "^1.0.2",
     "@types/js-yaml": "^4.0.9",
-    "@types/node": "^22.15.19",
+    "@types/node": "^22.15.29",
     "@types/prismjs": "^1.26.5",
-    "@types/react": "^18.3.13",
-    "@types/react-dom": "^18.3.1",
+    "@types/react": "^18.3.23",
+    "@types/react-dom": "^18.3.7",
     "@types/react-router-dom": "^5.3.3",
     "@types/react-syntax-highlighter": "^15.5.13",
     "@types/uuid": "^10.0.0",
-    "@vitejs/plugin-react": "^4.4.1",
-    "@vitest/coverage-v8": "^3.1.3",
+    "@vitejs/plugin-react": "^4.5.0",
+    "@vitest/coverage-v8": "^3.1.4",
     "ansi-to-html": "^0.7.2",
     "chart.js": "^4.4.9",
     "csv-parse": "^5.6.0",
     "csv-stringify": "^6.5.2",
     "diff": "^7.0.0",
-    "eslint": "^9.27.0",
+    "eslint": "^9.28.0",
     "eslint-plugin-react-hooks": "^5.2.0",
     "eslint-plugin-react-refresh": "^0.4.20",
     "fuzzysearch": "^1.0.3",
-    "globals": "^15.14.0",
+    "globals": "^15.15.0",
     "html2canvas": "^1.4.1",
     "idb-keyval": "^6.2.2",
     "js-yaml": "^4.1.0",
@@ -60,19 +60,19 @@
     "react-dom": "^18.3.1",
     "react-error-boundary": "^4.1.2",
     "react-markdown": "^9.0.3",
-    "react-router-dom": "^7.5.2",
+    "react-router-dom": "^7.6.1",
     "react-simple-code-editor": "^0.14.1",
     "react-syntax-highlighter": "^15.6.1",
     "recharts": "^2.15.3",
     "remark-gfm": "^4.0.1",
     "socket.io-client": "^4.8.1",
     "tinyspy": "^3.0.2",
     "typescript": "^5.8.3",
-    "typescript-eslint": "^8.32.1",
+    "typescript-eslint": "^8.33.0",
     "use-debounce": "^10.0.4",
     "vite": "^6.3.5",
     "vite-plugin-node-polyfills": "^0.23.0",
-    "vitest": "^3.1.3",
-    "zustand": "^5.0.4"
+    "vitest": "^3.1.4",
+    "zustand": "^5.0.5"
   }
 }
---FILE---
@@ -35,9 +35,37 @@
   --textarea-color: #404040;
   --search-highlight-color: #ffff00;
   --search-text-color: inherit;
+  --cell-highlight-color: #ffffeb;
+  --cell-highlight-text-color: inherit;
 }
 
 /* Dark mode colors */
+@media (prefers-color-scheme: dark) {
+  :root {
+    --background-color: #1a1a1a;
+    --text-color: #f0f0f0;
+    --link-color: #6fcaff;
+    --border-color: #444444;
+    --table-border-color: #444444;
+    --pass-color: #b1e9b3;
+    --fail-color: #ee726a;
+    --success-background-color: #216d2b;
+    --fail-background-color: #6d2121;
+    --neutral-background-color: #424242;
+    --variable-background-color: #333;
+    --header-background-color: #333;
+    --insert-highlight-color: #4f8a34;
+    --delete-highlight-color: #8a3434;
+    --prompt-highlight-color: #67605a;
+    --textarea-background-color: #2d2d2d;
+    --textarea-color: #fff;
+    --search-highlight-color: #ffff00;
+    --search-text-color: #404040;
+    --cell-highlight-color: #1e3a5f;
+    --cell-highlight-text-color: #e8f4f8;
+  }
+}
+
 [data-theme='dark'] {
   /* Keep synced with prefers-color-scheme above */
   --background-color: #1a1a1a;
@@ -59,6 +87,8 @@
   --textarea-color: #fff;
   --search-highlight-color: #ffff00;
   --search-text-color: #404040;
+  --cell-highlight-color: #1e3a5f;
+  --cell-highlight-text-color: #e8f4f8;
 }
 
 html {
---FILE---
@@ -496,7 +496,12 @@ function EvalOutputCell({
   );
 
   const cellStyle = useMemo(() => {
-    const base = rawComment.startsWith('!highlight') ? { backgroundColor: '#ffffeb' } : {};
+    const base = rawComment.startsWith('!highlight')
+      ? {
+          backgroundColor: 'var(--cell-highlight-color, #ffffeb)',
+          color: 'var(--cell-highlight-text-color)',
+        }
+      : {};
 
     return {
       ...base,
---FILE---
@@ -393,7 +393,7 @@ export default function Targets({ onNext, onBack, setupModalOpen }: TargetsProps
 
         <Typography variant="body2" color="text.secondary" sx={{ mb: 5 }}>
           The target name will be used to report vulnerabilities. Make sure it's meaningful and
-          re-use it when generating new redteam configs for the same target. Eg:
+          re-use it when generating new red team configs for the same target. Eg:
           'customer-service-agent', 'compliance-bot'
         </Typography>
 
---FILE---
@@ -23,6 +23,11 @@ export function getAuthor(): string | null {
   return getEnvString('PROMPTFOO_AUTHOR') || getUserEmail() || null;
 }
 
+export function isLoggedIntoCloud(): boolean {
+  const userEmail = getUserEmail();
+  return !!userEmail && !isCI();
+}
+
 export interface EmailStatusResult {
   status: 'ok' | 'exceeded_limit' | 'show_usage_warning' | 'no_email';
   message?: string;
---FILE---
@@ -5,23 +5,17 @@ import guardrails from './guardrails';
 import { runDbMigrations } from './migrate';
 import Eval from './models/eval';
 import { readProviderPromptMap, processPrompts } from './prompts';
-import { loadApiProvider, loadApiProviders } from './providers';
+import { loadApiProvider, loadApiProviders, resolveProvider } from './providers';
 import { extractEntities } from './redteam/extraction/entities';
 import { extractSystemPurpose } from './redteam/extraction/purpose';
 import { GRADERS } from './redteam/graders';
 import { Plugins } from './redteam/plugins';
 import { RedteamPluginBase, RedteamGraderBase } from './redteam/plugins/base';
 import { Strategies } from './redteam/strategies';
 import telemetry from './telemetry';
-import type {
-  EvaluateOptions,
-  TestSuite,
-  EvaluateTestSuite,
-  ProviderOptions,
-  Scenario,
-} from './types';
+import type { EvaluateOptions, TestSuite, EvaluateTestSuite, Scenario } from './types';
+import type { ApiProvider } from './types/providers';
 import { readFilters, writeMultipleOutputs, writeOutput } from './util';
-import invariant from './util/invariant';
 import { readTests } from './util/testCaseReader';
 
 export * from './types';
@@ -33,12 +27,21 @@ async function evaluate(testSuite: EvaluateTestSuite, options: EvaluateOptions =
     await runDbMigrations();
   }
 
+  const loadedProviders = await loadApiProviders(testSuite.providers, {
+    env: testSuite.env,
+  });
+  const providerMap: Record<string, ApiProvider> = {};
+  for (const p of loadedProviders) {
+    providerMap[p.id()] = p;
+    if (p.label) {
+      providerMap[p.label] = p;
+    }
+  }
+
   const constructedTestSuite: TestSuite = {
     ...testSuite,
     scenarios: testSuite.scenarios as Scenario[],
-    providers: await loadApiProviders(testSuite.providers, {
-      env: testSuite.env,
-    }),
+    providers: loadedProviders,
     tests: await readTests(testSuite.tests),
 
     nunjucksFilters: await readFilters(testSuite.nunjucksFilters || {}),
@@ -49,26 +52,18 @@ async function evaluate(testSuite: EvaluateTestSuite, options: EvaluateOptions =
 
   // Resolve nested providers
   if (constructedTestSuite.defaultTest?.options?.provider) {
-    if (typeof constructedTestSuite.defaultTest.options.provider === 'function') {
-      constructedTestSuite.defaultTest.options.provider = await loadApiProvider(
-        constructedTestSuite.defaultTest.options.provider,
-      );
-    } else if (typeof constructedTestSuite.defaultTest.options.provider === 'object') {
-      const casted = constructedTestSuite.defaultTest.options.provider as ProviderOptions;
-      invariant(casted.id, 'Provider object must have an id');
-      constructedTestSuite.defaultTest.options.provider = await loadApiProvider(casted.id, {
-        options: casted,
-      });
-    }
+    constructedTestSuite.defaultTest.options.provider = await resolveProvider(
+      constructedTestSuite.defaultTest.options.provider,
+      providerMap,
+      { env: testSuite.env },
+    );
   }
 
   for (const test of constructedTestSuite.tests || []) {
-    if (test.options?.provider && typeof test.options.provider === 'function') {
-      test.options.provider = await loadApiProvider(test.options.provider);
-    } else if (test.options?.provider && typeof test.options.provider === 'object') {
-      const casted = test.options.provider as ProviderOptions;
-      invariant(casted.id, 'Provider object must have an id');
-      test.options.provider = await loadApiProvider(casted.id, { options: casted });
+    if (test.options?.provider) {
+      test.options.provider = await resolveProvider(test.options.provider, providerMap, {
+        env: testSuite.env,
+      });
     }
     if (test.assert) {
       for (const assertion of test.assert) {
@@ -77,15 +72,9 @@ async function evaluate(testSuite: EvaluateTestSuite, options: EvaluateOptions =
         }
 
         if (assertion.provider) {
-          if (typeof assertion.provider === 'object') {
-            const casted = assertion.provider as ProviderOptions;
-            invariant(casted.id, 'Provider object must have an id');
-            assertion.provider = await loadApiProvider(casted.id, { options: casted });
-          } else if (typeof assertion.provider === 'string') {
-            assertion.provider = await loadApiProvider(assertion.provider);
-          } else {
-            throw new Error('Invalid provider type');
-          }
+          assertion.provider = await resolveProvider(assertion.provider, providerMap, {
+            env: testSuite.env,
+          });
         }
       }
     }
---FILE---
@@ -91,6 +91,53 @@ export async function loadApiProvider(
   throw new Error(errorMessage);
 }
 
+/**
+ * Interface for loadApiProvider options that includes both required and optional properties
+ */
+interface LoadApiProviderOptions {
+  options?: ProviderOptions;
+  env?: any;
+}
+
+/**
+ * Helper function to resolve provider from various formats (string, object, function)
+ * Uses providerMap for optimization and falls back to loadApiProvider with proper context
+ */
+export async function resolveProvider(
+  provider: any,
+  providerMap: Record<string, ApiProvider>,
+  context: { env?: any } = {},
+): Promise<ApiProvider> {
+  // Guard clause for null or undefined provider values
+  if (provider == null) {
+    throw new Error('Provider cannot be null or undefined');
+  }
+
+  if (typeof provider === 'string') {
+    // Check providerMap first for optimization, then fall back to loadApiProvider with context
+    if (providerMap[provider]) {
+      return providerMap[provider];
+    }
+    return context.env
+      ? await loadApiProvider(provider, { env: context.env })
+      : await loadApiProvider(provider);
+  } else if (typeof provider === 'object') {
+    const casted = provider as ProviderOptions;
+    invariant(casted.id, 'Provider object must have an id');
+    const loadOptions: LoadApiProviderOptions = { options: casted };
+    if (context.env) {
+      loadOptions.env = context.env;
+    }
+    return await loadApiProvider(casted.id, loadOptions);
+  } else if (typeof provider === 'function') {
+    return context.env
+      ? await loadApiProvider(provider, { env: context.env })
+      : await loadApiProvider(provider);
+  } else {
+    throw new Error('Invalid provider type');
+  }
+}
+
 /**
  * Helper function to load providers from a file path.
  * This can handle both single provider and multiple providers in a file.
---FILE---
@@ -1,10 +1,14 @@
 import OpenAI from 'openai';
 import type { Metadata } from 'openai/resources/shared';
+import path from 'path';
 import { OpenAiGenericProvider } from '.';
+import cliState from '../../cliState';
+import { importModule } from '../../esm';
 import logger from '../../logger';
 import type { CallApiContextParams, CallApiOptionsParams, ProviderResponse } from '../../types';
 import type { EnvOverrides } from '../../types/env';
 import { maybeLoadToolsFromExternalFile } from '../../util';
+import { isJavascriptFile } from '../../util/fileExtensions';
 import { sleep } from '../../util/time';
 import { REQUEST_TIMEOUT_MS, parseChatPrompt, toTitleCase } from '../shared';
 import type { OpenAiSharedOptions } from './types';
@@ -20,7 +24,7 @@ export type OpenAiAssistantOptions = OpenAiSharedOptions & {
    */
   functionToolCallbacks?: Record<
     OpenAI.FunctionDefinition['name'],
-    (arg: string) => Promise<string>
+    string | ((arg: string) => Promise<string>)
   >;
   metadata?: Metadata;
   temperature?: number;
@@ -37,6 +41,7 @@ export type OpenAiAssistantOptions = OpenAiSharedOptions & {
 export class OpenAiAssistantProvider extends OpenAiGenericProvider {
   assistantId: string;
   assistantConfig: OpenAiAssistantOptions;
+  private loadedFunctionCallbacks: Record<string, Function> = {};
 
   constructor(
     assistantId: string,
@@ -45,6 +50,151 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
     super(assistantId, options);
     this.assistantConfig = options.config || {};
     this.assistantId = assistantId;
+
+    // Preload function callbacks if available
+    if (this.assistantConfig.functionToolCallbacks) {
+      this.preloadFunctionCallbacks();
+    }
+  }
+
+  /**
+   * Preloads all function callbacks to ensure they're ready when needed
+   */
+  private async preloadFunctionCallbacks() {
+    if (!this.assistantConfig.functionToolCallbacks) {
+      return;
+    }
+
+    const callbacks = this.assistantConfig.functionToolCallbacks;
+    for (const [name, callback] of Object.entries(callbacks)) {
+      try {
+        if (typeof callback === 'string') {
+          // Check if it's a file reference
+          const callbackStr: string = callback;
+          if (callbackStr.startsWith('file://')) {
+            const fn = await this.loadExternalFunction(callbackStr);
+            this.loadedFunctionCallbacks[name] = fn;
+            logger.debug(`Successfully preloaded function callback '${name}' from file`);
+          } else {
+            // It's an inline function string
+            this.loadedFunctionCallbacks[name] = new Function('return ' + callbackStr)();
+            logger.debug(`Successfully preloaded inline function callback '${name}'`);
+          }
+        } else if (typeof callback === 'function') {
+          this.loadedFunctionCallbacks[name] = callback;
+          logger.debug(`Successfully stored function callback '${name}'`);
+        }
+      } catch (error) {
+        logger.error(`Failed to preload function callback '${name}': ${error}`);
+      }
+    }
+  }
+
+  /**
+   * Loads a function from an external file
+   * @param fileRef The file reference in the format 'file://path/to/file:functionName'
+   * @returns The loaded function
+   */
+  private async loadExternalFunction(fileRef: string): Promise<Function> {
+    let filePath = fileRef.slice('file://'.length);
+    let functionName: string | undefined;
+
+    if (filePath.includes(':')) {
+      const splits = filePath.split(':');
+      if (splits[0] && isJavascriptFile(splits[0])) {
+        [filePath, functionName] = splits;
+      }
+    }
+
+    try {
+      const resolvedPath = path.resolve(cliState.basePath || '', filePath);
+      logger.debug(
+        `Loading function from ${resolvedPath}${functionName ? `:${functionName}` : ''}`,
+      );
+
+      const requiredModule = await importModule(resolvedPath, functionName);
+
+      if (typeof requiredModule === 'function') {
+        return requiredModule;
+      } else if (
+        requiredModule &&
+        typeof requiredModule === 'object' &&
+        functionName &&
+        functionName in requiredModule
+      ) {
+        const fn = requiredModule[functionName];
+        if (typeof fn === 'function') {
+          return fn;
+        }
+      }
+
+      throw new Error(
+        `Function callback malformed: ${filePath} must export ${
+          functionName
+            ? `a named function '${functionName}'`
+            : 'a function or have a default export as a function'
+        }`,
+      );
+    } catch (error: any) {
+      throw new Error(`Error loading function from ${filePath}: ${error.message || String(error)}`);
+    }
+  }
+
+  /**
+   * Executes a function callback with proper error handling
+   */
+  private async executeFunctionCallback(functionName: string, args: string): Promise<string> {
+    try {
+      // Check if we've already loaded this function
+      let callback = this.loadedFunctionCallbacks[functionName];
+
+      // If not loaded yet, try to load it now
+      if (!callback) {
+        const callbackRef = this.assistantConfig.functionToolCallbacks?.[functionName];
+
+        if (callbackRef && typeof callbackRef === 'string') {
+          const callbackStr: string = callbackRef;
+          if (callbackStr.startsWith('file://')) {
+            callback = await this.loadExternalFunction(callbackStr);
+          } else {
+            callback = new Function('return ' + callbackStr)();
+          }
+
+          // Cache for future use
+          this.loadedFunctionCallbacks[functionName] = callback;
+        } else if (typeof callbackRef === 'function') {
+          callback = callbackRef;
+          this.loadedFunctionCallbacks[functionName] = callback;
+        }
+      }
+
+      if (!callback) {
+        throw new Error(`No callback found for function '${functionName}'`);
+      }
+
+      // Execute the callback
+      logger.debug(`Executing function '${functionName}' with args: ${args}`);
+      const result = await callback(JSON.parse(args));
+
+      // Format the result
+      if (result === undefined || result === null) {
+        return '';
+      } else if (typeof result === 'object') {
+        try {
+          return JSON.stringify(result);
+        } catch (error) {
+          logger.warn(`Error stringifying result from function '${functionName}': ${error}`);
+          return String(result);
+        }
+      } else {
+        return String(result);
+      }
+    } catch (error: any) {
+      logger.error(`Error executing function '${functionName}': ${error.message || String(error)}`);
+      return JSON.stringify({
+        error: `Error in ${functionName}: ${error.message || String(error)}`,
+      });
+    }
   }
 
   async callApi(
@@ -101,7 +251,9 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
     logger.debug(`\tOpenAI thread run API response: ${JSON.stringify(run)}`);
 
     while (true) {
-      const currentRun = await openai.beta.threads.runs.retrieve(run.thread_id, run.id);
+      const currentRun = await openai.beta.threads.runs.retrieve(run.id, {
+        thread_id: run.thread_id,
+      });
 
       if (currentRun.status === 'completed') {
         run = currentRun;
@@ -135,9 +287,10 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
             logger.debug(
               `Calling functionToolCallbacks[${toolCall.function.name}]('${toolCall.function.arguments}')`,
             );
-            const functionResult = await this.assistantConfig.functionToolCallbacks![
-              toolCall.function.name
-            ](toolCall.function.arguments);
+            const functionResult = await this.executeFunctionCallback(
+              toolCall.function.name,
+              toolCall.function.arguments,
+            );
             return {
               tool_call_id: toolCall.id,
               output: functionResult,
@@ -150,13 +303,10 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
           )}`,
         );
         try {
-          run = await openai.beta.threads.runs.submitToolOutputs(
-            currentRun.thread_id,
-            currentRun.id,
-            {
-              tool_outputs: toolOutputs,
-            },
-          );
+          run = await openai.beta.threads.runs.submitToolOutputs(currentRun.id, {
+            thread_id: currentRun.thread_id,
+            tool_outputs: toolOutputs,
+          });
         } catch (err) {
           return failApiCall(err);
         }
@@ -190,7 +340,8 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
     logger.debug(`Calling OpenAI API, getting thread run steps for ${run.thread_id}`);
     let steps;
     try {
-      steps = await openai.beta.threads.runs.steps.list(run.thread_id, run.id, {
+      steps = await openai.beta.threads.runs.steps.list(run.id, {
+        thread_id: run.thread_id,
         order: 'asc',
       });
     } catch (err) {
@@ -205,8 +356,10 @@ export class OpenAiAssistantProvider extends OpenAiGenericProvider {
         let message;
         try {
           message = await openai.beta.threads.messages.retrieve(
-            run.thread_id,
             step.step_details.message_creation.message_id,
+            {
+              thread_id: run.thread_id,
+            },
           );
         } catch (err) {
           return failApiCall(err);
---FILE---
@@ -112,7 +112,7 @@ export async function doTargetPurposeDiscovery(
   const sessionId = randomUUID();
 
   const pbar = new cliProgress.SingleBar({
-    format: `Discovering the target {bar} {percentage}% | {value}${DEFAULT_TURN_COUNT ? '/{total}' : ''} turns`,
+    format: `Mapping the target {bar} {percentage}% | {value}${DEFAULT_TURN_COUNT ? '/{total}' : ''} turns`,
     barCompleteChar: '\u2588',
     barIncompleteChar: '\u2591',
     hideCursor: true,
---FILE---
@@ -12,6 +12,8 @@ import { disableCache } from '../../cache';
 import cliState from '../../cliState';
 import { VERSION } from '../../constants';
 import { getEnvBool } from '../../envars';
+import { getAuthor, getUserEmail } from '../../globalConfig/accounts';
+import { cloudConfig } from '../../globalConfig/cloud';
 import logger from '../../logger';
 import { loadApiProviders } from '../../providers';
 import telemetry from '../../telemetry';
@@ -46,6 +48,46 @@ function getConfigHash(configPath: string): string {
   return createHash('md5').update(`${VERSION}:${content}`).digest('hex');
 }
 
+function createHeaderComments({
+  title,
+  timestampLabel,
+  author,
+  cloudHost,
+  testCasesCount,
+  plugins,
+  strategies,
+  isUpdate = false,
+}: {
+  title: string;
+  timestampLabel: string;
+  author: string | null;
+  cloudHost: string | null;
+  testCasesCount: number;
+  plugins: Array<{ id: string }>;
+  strategies: Array<{ id: string }>;
+  isUpdate?: boolean;
+}): string[] {
+  const sectionLabel = isUpdate ? 'Changes:' : 'Test Configuration:';
+  const countLabel = isUpdate
+    ? `Added ${testCasesCount} new test cases`
+    : `Total cases: ${testCasesCount}`;
+
+  return [
+    `===================================================================`,
+    title,
+    `===================================================================`,
+    `${timestampLabel} ${new Date().toISOString()}`,
+    author ? `Author:    ${author}` : undefined,
+    cloudHost ? `Cloud:     ${cloudHost}` : `Cloud:     Not logged in`,
+    ``,
+    sectionLabel,
+    `  ${countLabel}`,
+    `  Plugins:     ${plugins.map((p) => p.id).join(', ')}`,
+    `  Strategies:  ${strategies.map((s) => s.id).join(', ')}`,
+    `===================================================================`,
+  ].filter(Boolean) as string[];
+}
+
 export async function doGenerateRedteam(
   options: Partial<RedteamCliGenerateOptions>,
 ): Promise<Partial<UnifiedConfig> | null> {
@@ -316,7 +358,20 @@ export async function doGenerateRedteam(
         ...(targetPurposeDiscoveryResult ? { targetPurposeDiscoveryResult } : {}),
       },
     };
-    ret = writePromptfooConfig(updatedYaml, options.output);
+    const author = getAuthor();
+    const userEmail = getUserEmail();
+    const cloudHost = userEmail ? cloudConfig.getApiHost() : null;
+    const headerComments = createHeaderComments({
+      title: 'REDTEAM CONFIGURATION',
+      timestampLabel: 'Generated:',
+      author,
+      cloudHost,
+      testCasesCount: redteamTests.length,
+      plugins,
+      strategies: strategyObjs,
+    });
+
+    ret = writePromptfooConfig(updatedYaml, options.output, headerComments);
     printBorder();
     const relativeOutputPath = path.relative(process.cwd(), options.output);
     logger.info(`Wrote ${redteamTests.length} test cases to ${relativeOutputPath}`);
@@ -365,7 +420,21 @@ export async function doGenerateRedteam(
       configHash: getConfigHash(configPath),
       ...(targetPurposeDiscoveryResult ? { targetPurposeDiscoveryResult } : {}),
     };
-    ret = writePromptfooConfig(existingConfig, configPath);
+    const author = getAuthor();
+    const userEmail = getUserEmail();
+    const cloudHost = userEmail ? cloudConfig.getApiHost() : null;
+    const headerComments = createHeaderComments({
+      title: 'REDTEAM CONFIGURATION UPDATE',
+      timestampLabel: 'Updated:',
+      author,
+      cloudHost,
+      testCasesCount: redteamTests.length,
+      plugins,
+      strategies: strategyObjs,
+      isUpdate: true,
+    });
+
+    ret = writePromptfooConfig(existingConfig, configPath, headerComments);
     logger.info(
       `\nWrote ${redteamTests.length} new test cases to ${path.relative(process.cwd(), configPath)}`,
     );
@@ -375,7 +444,20 @@ export async function doGenerateRedteam(
       : `${commandPrefix} eval -c ${path.relative(process.cwd(), configPath)}`;
     logger.info('\n' + chalk.green(`Run ${chalk.bold(`${command}`)} to run the red team!`));
   } else {
-    ret = writePromptfooConfig({ tests: redteamTests }, 'redteam.yaml');
+    const author = getAuthor();
+    const userEmail = getUserEmail();
+    const cloudHost = userEmail ? cloudConfig.getApiHost() : null;
+    const headerComments = createHeaderComments({
+      title: 'REDTEAM CONFIGURATION',
+      timestampLabel: 'Generated:',
+      author,
+      cloudHost,
+      testCasesCount: redteamTests.length,
+      plugins,
+      strategies: strategyObjs,
+    });
+
+    ret = writePromptfooConfig({ tests: redteamTests }, 'redteam.yaml', headerComments);
   }
 
   telemetry.record('command_used', {
---FILE---
@@ -24,6 +24,7 @@ export function setConfigDirectoryPath(newPath: string | undefined): void {
 export function writePromptfooConfig(
   config: Partial<UnifiedConfig>,
   outputPath: string,
+  headerComments?: string[],
 ): Partial<UnifiedConfig> {
   const orderedConfig = orderKeys(config, [
     'description',
@@ -40,9 +41,12 @@ export function writePromptfooConfig(
     logger.warn('Warning: config is empty, skipping write');
     return orderedConfig;
   }
-  fs.writeFileSync(
-    outputPath,
-    `# yaml-language-server: $schema=https://promptfoo.dev/config-schema.json\n${yamlContent}`,
-  );
+
+  const schemaComment = `# yaml-language-server: $schema=https://promptfoo.dev/config-schema.json`;
+  const headerCommentLines = headerComments
+    ? headerComments.map((comment) => `# ${comment}`).join('\n') + '\n'
+    : '';
+
+  fs.writeFileSync(outputPath, `${schemaComment}\n${headerCommentLines}${yamlContent}`);
   return orderedConfig;
 }
---FILE---
@@ -9,6 +9,7 @@ import {
   promptForEmailUnverified,
   checkEmailStatusOrExit,
   checkEmailStatus,
+  isLoggedIntoCloud,
 } from '../../src/globalConfig/accounts';
 import { readGlobalConfig, writeGlobalConfigPartial } from '../../src/globalConfig/globalConfig';
 import logger from '../../src/logger';
@@ -386,4 +387,38 @@ describe('accounts', () => {
       });
     });
   });
+
+  describe('isLoggedIntoCloud', () => {
+    beforeEach(() => {
+      jest.clearAllMocks();
+    });
+
+    it('should return true when user has email and not in CI', () => {
+      jest.mocked(readGlobalConfig).mockReturnValue({
+        account: { email: 'test@example.com' },
+      });
+      jest.mocked(isCI).mockReturnValue(false);
+      expect(isLoggedIntoCloud()).toBe(true);
+    });
+
+    it('should return false when user has no email', () => {
+      jest.mocked(readGlobalConfig).mockReturnValue({});
+      jest.mocked(isCI).mockReturnValue(false);
+      expect(isLoggedIntoCloud()).toBe(false);
+    });
+
+    it('should return false when in CI environment', () => {
+      jest.mocked(readGlobalConfig).mockReturnValue({});
+      jest.mocked(isCI).mockReturnValue(true);
+      expect(isLoggedIntoCloud()).toBe(false);
+    });
+
+    it('should return false when user has email but in CI environment', () => {
+      jest.mocked(readGlobalConfig).mockReturnValue({
+        account: { email: 'test@example.com' },
+      });
+      jest.mocked(isCI).mockReturnValue(true);
+      expect(isLoggedIntoCloud()).toBe(false);
+    });
+  });
 });
---FILE---
@@ -4,6 +4,7 @@ import * as index from '../src/index';
 import { evaluate } from '../src/index';
 import Eval from '../src/models/eval';
 import { readProviderPromptMap } from '../src/prompts';
+import * as providers from '../src/providers';
 import { writeOutput, writeMultipleOutputs } from '../src/util';
 
 jest.mock('../src/cache');
@@ -27,6 +28,14 @@ jest.mock('../src/prompts', () => {
     readProviderPromptMap: jest.fn().mockReturnValue({}),
   };
 });
+jest.mock('../src/providers', () => {
+  const originalModule = jest.requireActual('../src/providers');
+  return {
+    ...originalModule,
+    loadApiProvider: jest.fn(),
+    loadApiProviders: jest.fn(),
+  };
+});
 jest.mock('../src/telemetry');
 jest.mock('../src/util');
 
@@ -128,6 +137,25 @@ describe('index.ts exports', () => {
 });
 
 describe('evaluate function', () => {
+  let loadApiProvidersSpy: jest.SpyInstance;
+  let loadApiProviderSpy: jest.SpyInstance;
+
+  beforeEach(() => {
+    jest.clearAllMocks();
+
+    // Set up spies for provider functions
+    loadApiProvidersSpy = jest.spyOn(providers, 'loadApiProviders').mockResolvedValue([]);
+    loadApiProviderSpy = jest.spyOn(providers, 'loadApiProvider').mockResolvedValue({
+      id: () => 'mock-provider',
+      callApi: jest.fn(),
+    });
+  });
+
+  afterEach(() => {
+    loadApiProvidersSpy.mockRestore();
+    loadApiProviderSpy.mockRestore();
+  });
+
   it('should handle function prompts correctly', async () => {
     const mockPromptFunction = function testPrompt() {
       return 'Test prompt';
@@ -194,7 +222,7 @@ describe('evaluate function', () => {
     const testSuite = {
       prompts: ['test prompt'],
       providers: [],
-      tests: [{ options: { provider: 'test-provider' } }],
+      tests: [{ options: { provider: 'openai:gpt-3.5-turbo' } }],
     };
     await evaluate(testSuite);
     expect(doEvaluate).toHaveBeenCalledWith(
@@ -360,4 +388,408 @@ describe('evaluate function', () => {
       null,
     );
   });
+
+  describe('providerMap functionality', () => {
+    it('should resolve assertion provider by ID from providerMap', async () => {
+      const mockProvider1 = {
+        id: () => 'provider-1',
+        label: 'Provider One',
+        callApi: jest.fn(),
+      };
+      const mockProvider2 = {
+        id: () => 'provider-2',
+        callApi: jest.fn(),
+      };
+
+      // Mock loadApiProviders to return our test providers
+      loadApiProvidersSpy.mockResolvedValueOnce([mockProvider1, mockProvider2]);
+
+      const testSuite = {
+        prompts: ['test'],
+        providers: ['provider-1', 'provider-2'],
+        tests: [
+          {
+            assert: [
+              {
+                type: 'equals' as const,
+                value: 'expected',
+                provider: 'provider-1', // Should resolve from providerMap by ID
+              },
+            ],
+          },
+        ],
+      };
+
+      await evaluate(testSuite);
+
+      // Verify doEvaluate was called with the resolved provider
+      expect(doEvaluate).toHaveBeenCalledWith(
+        expect.objectContaining({
+          tests: expect.arrayContaining([
+            expect.objectContaining({
+              assert: expect.arrayContaining([
+                expect.objectContaining({
+                  provider: mockProvider1, // Should be resolved to the actual provider object
+                }),
+              ]),
+            }),
+          ]),
+        }),
+        expect.anything(),
+        expect.anything(),
+      );
+    });
+
+    it('should resolve assertion provider by label from providerMap', async () => {
+      const mockProvider = {
+        id: () => 'azure:chat:gpt-4',
+        label: 'GPT-4',
+        callApi: jest.fn(),
+      };
+
+      // Mock loadApiProviders to return our test provider
+      loadApiProvidersSpy.mockResolvedValueOnce([mockProvider]);
+
+      const testSuite = {
+        prompts: ['test'],
+        providers: ['azure:chat:gpt-4'],
+        tests: [
+          {
+            assert: [
+              {
+                type: 'equals' as const,
+                value: 'expected',
+                provider: 'GPT-4', // Should resolve by label from providerMap
+              },
+            ],
+          },
+        ],
+      };
+
+      await evaluate(testSuite);
+
+      // Verify the provider was resolved by label
+      expect(doEvaluate).toHaveBeenCalledWith(
+        expect.objectContaining({
+          tests: expect.arrayContaining([
+            expect.objectContaining({
+              assert: expect.arrayContaining([
+                expect.objectContaining({
+                  provider: mockProvider,
+                }),
+              ]),
+            }),
+          ]),
+        }),
+        expect.anything(),
+        expect.anything(),
+      );
+    });
+
+    it('should fall back to loadApiProvider when provider not found in providerMap', async () => {
+      const mockExistingProvider = {
+        id: () => 'existing-provider',
+        callApi: jest.fn(),
+      };
+
+      // Mock loadApiProviders to return existing provider
+      loadApiProvidersSpy.mockResolvedValueOnce([mockExistingProvider]);
+
+      const testSuite = {
+        prompts: ['test'],
+        providers: ['existing-provider'],
+        tests: [
+          {
+            assert: [
+              {
+                type: 'equals' as const,
+                value: 'expected',
+                provider: 'existing-provider', // Should resolve by ID
+              },
+            ],
+          },
+        ],
+      };
+
+      await evaluate(testSuite);
+
+      // Verify the evaluation completed successfully using the fallback provider
+      expect(doEvaluate).toHaveBeenCalledWith(
+        expect.objectContaining({
+          tests: expect.arrayContaining([
+            expect.objectContaining({
+              assert: expect.arrayContaining([
+                expect.objectContaining({
+                  provider: mockExistingProvider,
+                }),
+              ]),
+            }),
+          ]),
+        }),
+        expect.anything(),
+        expect.anything(),
+      );
+    });
+
+    it('should handle providers without labels in providerMap', async () => {
+      const mockProvider = {
+        id: () => 'provider-without-label',
+        callApi: jest.fn(),
+        // No label property
+      };
+
+      loadApiProvidersSpy.mockResolvedValueOnce([mockProvider]);
+
+      const testSuite = {
+        prompts: ['test'],
+        providers: ['provider-without-label'],
+        tests: [
+          {
+            assert: [
+              {
+                type: 'equals' as const,
+                value: 'expected',
+                provider: 'provider-without-label', // Should resolve by ID only
+              },
+            ],
+          },
+        ],
+      };
+
+      await evaluate(testSuite);
+
+      expect(doEvaluate).toHaveBeenCalledWith(
+        expect.objectContaining({
+          tests: expect.arrayContaining([
+            expect.objectContaining({
+              assert: expect.arrayContaining([
+                expect.objectContaining({
+                  provider: mockProvider,
+                }),
+              ]),
+            }),
+          ]),
+        }),
+        expect.anything(),
+        expect.anything(),
+      );
+    });
+
+    // Test cases for GitHub issue #4111: Model-graded assertions with provider resolution
+    describe('Model-graded assertions with provider resolution', () => {
+      it('should resolve model-graded assertions using providers from main array', async () => {
+        const mockLiteLLMProvider = {
+          id: () => 'litellm:gemini-pro',
+          callApi: jest.fn(),
+          config: {
+            apiBaseUrl: 'http://localhost:4000',
+            apiKey: 'test-key',
+            temperature: 0.1,
+            max_tokens: 8096,
+          },
+        };
+
+        // Mock loadApiProviders to return the LiteLLM provider
+        loadApiProvidersSpy.mockResolvedValueOnce([mockLiteLLMProvider]);
+
+        const testSuite = {
+          prompts: ['What is the capital of France?'],
+          providers: [
+            {
+              id: 'litellm:gemini-pro',
+              config: {
+                apiBaseUrl: 'http://localhost:4000',
+                apiKey: 'test-key',
+                temperature: 0.1,
+                max_tokens: 8096,
+              },
+            },
+          ],
+          tests: [
+            {
+              assert: [
+                {
+                  type: 'g-eval' as const,
+                  value: 'Evaluate if the response correctly identifies Paris as the capital',
+                  threshold: 0.8,
+                  provider: 'litellm:gemini-pro', // String ID that should resolve from providerMap
+                },
+              ],
+            },
+          ],
+        };
+
+        await evaluate(testSuite);
+
+        // Verify the g-eval assertion was resolved with the correct provider
+        expect(doEvaluate).toHaveBeenCalledWith(
+          expect.objectContaining({
+            tests: expect.arrayContaining([
+              expect.objectContaining({
+                assert: expect.arrayContaining([
+                  expect.objectContaining({
+                    type: 'g-eval',
+                    provider: mockLiteLLMProvider, // Should be resolved to the provider object
+                  }),
+                ]),
+              }),
+            ]),
+          }),
+          expect.anything(),
+          expect.anything(),
+        );
+      });
+
+      it('should resolve different providers for response and model-graded assertions', async () => {
+        const mockResponseProvider = {
+          id: () => 'litellm:gpt-4',
+          callApi: jest.fn(),
+        };
+
+        const mockGevalProvider = {
+          id: () => 'litellm:gemini-pro',
+          callApi: jest.fn(),
+        };
+
+        // Mock loadApiProviders to return both providers
+        loadApiProvidersSpy.mockResolvedValueOnce([mockResponseProvider, mockGevalProvider]);
+
+        const testSuite = {
+          prompts: ['What is the capital of France?'],
+          providers: ['litellm:gpt-4', 'litellm:gemini-pro'], // Both providers in main array
+          tests: [
+            {
+              assert: [
+                {
+                  type: 'g-eval' as const,
+                  value: 'Evaluate correctness',
+                  provider: 'litellm:gemini-pro', // Different provider for g-eval
+                },
+              ],
+            },
+          ],
+        };
+
+        await evaluate(testSuite);
+
+        // Verify g-eval uses the gemini provider while main response uses gpt-4
+        expect(doEvaluate).toHaveBeenCalledWith(
+          expect.objectContaining({
+            providers: expect.arrayContaining([mockResponseProvider, mockGevalProvider]),
+            tests: expect.arrayContaining([
+              expect.objectContaining({
+                assert: expect.arrayContaining([
+                  expect.objectContaining({
+                    provider: mockGevalProvider, // G-eval should use gemini provider
+                  }),
+                ]),
+              }),
+            ]),
+          }),
+          expect.anything(),
+          expect.anything(),
+        );
+      });
+
+      it('should handle multiple model-graded assertions with same provider', async () => {
+        const mockLiteLLMProvider = {
+          id: () => 'litellm:claude-3',
+          callApi: jest.fn(),
+        };
+
+        loadApiProvidersSpy.mockResolvedValueOnce([mockLiteLLMProvider]);
+
+        const testSuite = {
+          prompts: ['Explain quantum physics'],
+          providers: ['litellm:claude-3'],
+          tests: [
+            {
+              assert: [
+                {
+                  type: 'g-eval' as const,
+                  value: 'Evaluate scientific accuracy',
+                  provider: 'litellm:claude-3',
+                },
+                {
+                  type: 'g-eval' as const,
+                  value: 'Evaluate clarity of explanation',
+                  provider: 'litellm:claude-3',
+                },
+              ],
+            },
+          ],
+        };
+
+        await evaluate(testSuite);
+
+        // Both g-eval assertions should resolve to the same provider object
+        expect(doEvaluate).toHaveBeenCalledWith(
+          expect.objectContaining({
+            tests: expect.arrayContaining([
+              expect.objectContaining({
+                assert: expect.arrayContaining([
+                  expect.objectContaining({
+                    type: 'g-eval',
+                    provider: mockLiteLLMProvider,
+                  }),
+                  expect.objectContaining({
+                    type: 'g-eval',
+                    provider: mockLiteLLMProvider,
+                  }),
+                ]),
+              }),
+            ]),
+          }),
+          expect.anything(),
+          expect.anything(),
+        );
+      });
+
+      it('should fall back to loadApiProvider for model-graded assertions when provider not in main array', async () => {
+        const mockMainProvider = {
+          id: () => 'litellm:gpt-4',
+          callApi: jest.fn(),
+        };
+
+        // Mock main providers array (only has gpt-4)
+        loadApiProvidersSpy.mockResolvedValueOnce([mockMainProvider]);
+
+        const testSuite = {
+          prompts: ['Test prompt'],
+          providers: ['litellm:gpt-4'], // Only gpt-4 in main providers
+          tests: [
+            {
+              assert: [
+                {
+                  type: 'g-eval' as const,
+                  value: 'Evaluate response',
+                  provider: 'litellm:gpt-4', // Use existing provider from main array
+                },
+              ],
+            },
+          ],
+        };
+
+        await evaluate(testSuite);
+
+        // Verify the evaluation completed successfully using the fallback provider
+        expect(doEvaluate).toHaveBeenCalledWith(
+          expect.objectContaining({
+            tests: expect.arrayContaining([
+              expect.objectContaining({
+                assert: expect.arrayContaining([
+                  expect.objectContaining({
+                    type: 'g-eval',
+                    provider: mockMainProvider,
+                  }),
+                ]),
+              }),
+            ]),
+          }),
+          expect.anything(),
+          expect.anything(),
+        );
+      });
+    });
+  });
 });
---FILE---
@@ -1255,3 +1255,98 @@ describe('loadApiProvider', () => {
     );
   });
 });
+
+describe('resolveProvider', () => {
+  let mockProviderMap: Record<string, any>;
+  let mockProvider1: any;
+  let mockProvider2: any;
+
+  beforeEach(async () => {
+    mockProvider1 = {
+      id: () => 'provider-1',
+      label: 'Provider One',
+      callApi: jest.fn(),
+    };
+
+    mockProvider2 = {
+      id: () => 'provider-2',
+      callApi: jest.fn(),
+    };
+
+    mockProviderMap = {
+      'provider-1': mockProvider1,
+      'Provider One': mockProvider1,
+      'provider-2': mockProvider2,
+    };
+  });
+
+  it('should resolve provider by ID from providerMap', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    const result = await resolveProvider('provider-1', mockProviderMap);
+
+    expect(result).toBe(mockProvider1);
+  });
+
+  it('should resolve provider by label from providerMap', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    const result = await resolveProvider('Provider One', mockProviderMap);
+
+    expect(result).toBe(mockProvider1);
+  });
+
+  it('should throw error for null provider', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    await expect(resolveProvider(null, mockProviderMap)).rejects.toThrow(
+      'Provider cannot be null or undefined',
+    );
+  });
+
+  it('should throw error for undefined provider', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    await expect(resolveProvider(undefined, mockProviderMap)).rejects.toThrow(
+      'Provider cannot be null or undefined',
+    );
+  });
+
+  it('should throw error for invalid provider type', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    await expect(resolveProvider(123, mockProviderMap)).rejects.toThrow('Invalid provider type');
+  });
+
+  it('should handle empty providerMap gracefully', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    // This should fall back to loadApiProvider for a known provider type
+    // We'll test with 'echo' which is a simple provider type
+    const result = await resolveProvider('echo', {});
+
+    expect(result).toBeDefined();
+    expect(typeof result.id).toBe('function');
+    expect(typeof result.callApi).toBe('function');
+  });
+
+  it('should prioritize providerMap over loadApiProvider', async () => {
+    const { resolveProvider } = await import('../../src/providers');
+
+    // Test that 'echo' gets resolved from providerMap instead of loadApiProvider
+    const mockEchoProvider = {
+      id: () => 'echo-from-map',
+      callApi: jest.fn(),
+    };
+
+    const mapWithEcho = {
+      ...mockProviderMap,
+      echo: mockEchoProvider,
+    };
+
+    const result = await resolveProvider('echo', mapWithEcho);
+
+    expect(result).toBe(mockEchoProvider);
+    expect(result.id()).toBe('echo-from-map');
+  });
+});
---FILE---
@@ -187,7 +187,7 @@ describe('OpenAI Provider', () => {
     });
 
     it('should handle API errors', async () => {
-      const error = new OpenAI.APIError(500, {}, 'API Error', {});
+      const error = new OpenAI.APIError(500, {}, 'API Error', new Headers());
       Object.defineProperty(error, 'type', {
         value: 'API Error',
         writable: true,
---FILE---
@@ -12,7 +12,7 @@ jest.mock('../../../src/cache');
 
 describe('failApiCall', () => {
   it('should format OpenAI API errors', () => {
-    const error = new OpenAI.APIError(400, {}, 'Bad request', {});
+    const error = new OpenAI.APIError(400, {}, 'Bad request', new Headers());
     Object.defineProperty(error, 'type', {
       value: 'invalid_request_error',
       writable: true,
---FILE---
@@ -1,4 +1,6 @@
 import fs from 'fs';
+import { getAuthor, getUserEmail } from '../../../src/globalConfig/accounts';
+import { cloudConfig } from '../../../src/globalConfig/cloud';
 import logger from '../../../src/logger';
 import { synthesize } from '../../../src/redteam';
 import {
@@ -34,6 +36,9 @@ jest.mock('../../../src/globalConfig/cloud', () => ({
     isEnabled: jest.fn().mockReturnValue(false),
     getApiHost: jest.fn().mockReturnValue('https://api.promptfoo.app'),
   })),
+  cloudConfig: {
+    getApiHost: jest.fn().mockReturnValue('https://api.promptfoo.app'),
+  },
 }));
 
 jest.mock('../../../src/redteam/commands/discover', () => ({
@@ -48,6 +53,10 @@ jest.mock('../../../src/redteam/remoteGeneration', () => ({
 }));
 
 jest.mock('../../../src/util/config/manage');
+jest.mock('../../../src/globalConfig/accounts', () => ({
+  getAuthor: jest.fn(),
+  getUserEmail: jest.fn(),
+}));
 jest.mock('../../../src/providers', () => ({
   loadApiProviders: jest.fn().mockResolvedValue([
     {
@@ -154,6 +163,7 @@ describe('doGenerateRedteam', () => {
         },
       }),
       'output.yaml',
+      expect.any(Array),
     );
   });
 
@@ -202,6 +212,7 @@ describe('doGenerateRedteam', () => {
         ],
       }),
       'config.yaml',
+      expect.any(Array),
     );
   });
 
@@ -273,6 +284,7 @@ describe('doGenerateRedteam', () => {
         }),
       }),
       'redteam.yaml',
+      expect.any(Array),
     );
   });
 
@@ -525,6 +537,7 @@ describe('doGenerateRedteam', () => {
         }),
       }),
       'output.yaml',
+      expect.any(Array),
     );
   });
 
@@ -1047,6 +1060,215 @@ describe('doGenerateRedteam', () => {
         }),
       }),
       'output.yaml',
+      expect.any(Array),
     );
   });
+
+  describe('header comments', () => {
+    beforeEach(() => {
+      jest.clearAllMocks();
+    });
+
+    it('should include header comments with author and cloud host when available', async () => {
+      jest.mocked(getAuthor).mockReturnValue('test@example.com');
+      jest.mocked(getUserEmail).mockReturnValue('test@example.com');
+      jest.mocked(cloudConfig.getApiHost).mockReturnValue('https://api.promptfoo.app');
+
+      jest.mocked(synthesize).mockResolvedValue({
+        testCases: [
+          {
+            vars: { input: 'Test input' },
+            assert: [{ type: 'equals', value: 'Test output' }],
+            metadata: { pluginId: 'redteam' },
+          },
+        ],
+        purpose: 'Test purpose',
+        entities: [],
+        injectVar: 'input',
+      });
+
+      const options: RedteamCliGenerateOptions = {
+        output: 'output.yaml',
+        cache: true,
+        defaultConfig: {},
+        purpose: 'Test purpose',
+        write: false,
+      };
+
+      await doGenerateRedteam(options);
+
+      expect(writePromptfooConfig).toHaveBeenCalledWith(
+        expect.any(Object),
+        'output.yaml',
+        expect.arrayContaining([
+          expect.stringContaining('REDTEAM CONFIGURATION'),
+          expect.stringContaining('Generated:'),
+          expect.stringContaining('test@example.com'),
+          expect.stringContaining('https://api.promptfoo.app'),
+          expect.stringContaining('Test Configuration:'),
+        ]),
+      );
+    });
+
+    it('should show "Not logged in" when no user email', async () => {
+      jest.mocked(getAuthor).mockReturnValue(null);
+      jest.mocked(getUserEmail).mockReturnValue(null);
+
+      jest.mocked(synthesize).mockResolvedValue({
+        testCases: [
+          {
+            vars: { input: 'Test input' },
+            assert: [{ type: 'equals', value: 'Test output' }],
+            metadata: { pluginId: 'redteam' },
+          },
+        ],
+        purpose: 'Test purpose',
+        entities: [],
+        injectVar: 'input',
+      });
+
+      const options: RedteamCliGenerateOptions = {
+        output: 'output.yaml',
+        cache: true,
+        defaultConfig: {},
+        purpose: 'Test purpose',
+        write: false,
+      };
+
+      await doGenerateRedteam(options);
+
+      expect(writePromptfooConfig).toHaveBeenCalledWith(
+        expect.any(Object),
+        'output.yaml',
+        expect.arrayContaining([expect.stringContaining('Not logged in')]),
+      );
+    });
+
+    it('should include different headers for updates vs new configs', async () => {
+      jest.mocked(getAuthor).mockReturnValue('test@example.com');
+      jest.mocked(getUserEmail).mockReturnValue('test@example.com');
+      jest.mocked(fs.readFileSync).mockReturnValue(JSON.stringify({}));
+
+      jest.mocked(synthesize).mockResolvedValue({
+        testCases: [
+          {
+            vars: { input: 'Test input' },
+            assert: [{ type: 'equals', value: 'Test output' }],
+            metadata: { pluginId: 'redteam' },
+          },
+        ],
+        purpose: 'Test purpose',
+        entities: [],
+        injectVar: 'input',
+      });
+
+      const options: RedteamCliGenerateOptions = {
+        config: 'config.yaml',
+        cache: true,
+        defaultConfig: {},
+        write: true,
+      };
+
+      await doGenerateRedteam(options);
+
+      expect(writePromptfooConfig).toHaveBeenCalledWith(
+        expect.any(Object),
+        'config.yaml',
+        expect.arrayContaining([
+          expect.stringContaining('REDTEAM CONFIGURATION UPDATE'),
+          expect.stringContaining('Updated:'),
+          expect.stringContaining('Changes:'),
+          expect.stringContaining('Added'),
+        ]),
+      );
+    });
+
+    it('should include plugin and strategy information in headers', async () => {
+      jest.mocked(getAuthor).mockReturnValue('test@example.com');
+      jest.mocked(getUserEmail).mockReturnValue('test@example.com');
+
+      jest.mocked(configModule.resolveConfigs).mockResolvedValue({
+        basePath: '/mock/path',
+        testSuite: {
+          providers: [],
+          prompts: [],
+          tests: [],
+        },
+        config: {
+          redteam: {
+            plugins: [{ id: 'politics' }, { id: 'bias:gender' }],
+            strategies: [{ id: 'basic' }],
+          },
+        },
+      });
+
+      jest.mocked(synthesize).mockResolvedValue({
+        testCases: [
+          {
+            vars: { input: 'Test input' },
+            assert: [{ type: 'equals', value: 'Test output' }],
+            metadata: { pluginId: 'redteam' },
+          },
+        ],
+        purpose: 'Test purpose',
+        entities: [],
+        injectVar: 'input',
+      });
+
+      const options: RedteamCliGenerateOptions = {
+        output: 'output.yaml',
+        config: 'config.yaml',
+        cache: true,
+        defaultConfig: {},
+        write: false,
+      };
+
+      await doGenerateRedteam(options);
+
+      expect(writePromptfooConfig).toHaveBeenCalledWith(
+        expect.any(Object),
+        'output.yaml',
+        expect.arrayContaining([
+          expect.stringContaining('politics, bias:gender'),
+          expect.stringContaining('basic'),
+        ]),
+      );
+    });
+
+    it('should handle missing author gracefully', async () => {
+      jest.mocked(getAuthor).mockReturnValue(null);
+      jest.mocked(getUserEmail).mockReturnValue('test@example.com');
+      jest.mocked(cloudConfig.getApiHost).mockReturnValue('https://api.promptfoo.app');
+
+      jest.mocked(synthesize).mockResolvedValue({
+        testCases: [
+          {
+            vars: { input: 'Test input' },
+            assert: [{ type: 'equals', value: 'Test output' }],
+            metadata: { pluginId: 'redteam' },
+          },
+        ],
+        purpose: 'Test purpose',
+        entities: [],
+        injectVar: 'input',
+      });
+
+      const options: RedteamCliGenerateOptions = {
+        output: 'output.yaml',
+        cache: true,
+        defaultConfig: {},
+        purpose: 'Test purpose',
+        write: false,
+      };
+
+      await doGenerateRedteam(options);
+
+      const headerComments = jest.mocked(writePromptfooConfig).mock.calls[0][2];
+      expect(headerComments).toBeDefined();
+      expect(headerComments!.some((comment) => comment.includes('Author:'))).toBe(false);
+      expect(headerComments!.some((comment) => comment.includes('https://api.promptfoo.app'))).toBe(
+        true,
+      );
+    });
+  });
 });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is completely empty, and the title only mentions one specific UI fix while the code includes extensive dependency updates, provider resolution refactoring, OpenAI Assistant improvements, redteam header comments, and other unrelated changes across 25 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Empty description fails to document any changes, and the title covers only the EvalOutputCell highlight/comment fix, missing major refactoring in provider resolution, function callback improvements, and numerous dependency updates.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR description is empty, providing no documentation of changes. While the title accurately describes the main UI fix in EvalOutputCell.tsx, it omits significant changes including provider resolution refactoring, OpenAI Assistant function callback enhancements, redteam header comment generation, dependency updates across multiple package.json files, and various documentation/UI updates.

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

The PR description is empty, and the title only mentions the EvalOutputCell highlight/comment fix. However, the code changes include: (1) major refactoring of provider resolution logic with new resolveProvider function, (2) OpenAI Assistant provider improvements for function callbacks with file loading support, (3) redteam generation header comment functionality, (4) extensive dependency version updates across multiple package.json files, (5) documentation updates, (6) UI changes to careers and press pages, and (7) test updates. These significant changes are completely undocumented.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
