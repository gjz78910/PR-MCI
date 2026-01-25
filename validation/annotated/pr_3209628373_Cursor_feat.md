# PR Annotation: 3209628373

## 📊 PR Metadata

- **PR ID:** 3209628373
- **PR Number:** #16832
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/getsentry/sentry-javascript/pull/16832

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 10
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +160 / -68 (total churn: 228)
- **File types:** .ts:10

---

## 📝 PR Title

```
feat(node): Deprecate ANR integration
```

## 📄 PR Description (Body)

```
resolves https://github.com/getsentry/sentry-javascript/issues/16808
```

---

## 📁 Files Changed

packages/node/src/integrations/anr/common.ts|packages/node/src/integrations/anr/index.ts|packages/node/src/index.ts|packages/astro/src/index.server.ts|packages/aws-serverless/src/index.ts|packages/bun/src/index.ts|packages/google-cloud-serverless/src/index.ts|packages/remix/src/server/index.ts|packages/solidstart/src/server/index.ts|packages/sveltekit/src/server/index.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,8 @@
 import type { Contexts, DsnComponents, Primitive, SdkMetadata } from '@sentry/core';
 
+/**
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ */
 export interface AnrIntegrationOptions {
   /**
    * Interval to send heartbeat messages to the ANR worker.
@@ -39,6 +42,9 @@ export interface AnrIntegrationOptions {
   appRootPath: string | undefined;
 }
 
+/**
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ */
 export interface WorkerStartData extends AnrIntegrationOptions {
   debug: boolean;
   sdkMetadata: SdkMetadata;
---FILE---
@@ -19,6 +19,9 @@ import type { AnrIntegrationOptions, WorkerStartData } from './common';
 
 const { isPromise } = types;
 
+/**
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ */
 // This string is a placeholder that gets overwritten with the worker code.
 export const base64WorkerScript = '###AnrWorkerScript###';
 
@@ -116,6 +119,9 @@ const _anrIntegration = ((options: Partial<AnrIntegrationOptions> = {}) => {
 
 type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & AnrInternal;
 
+/**
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ */
 export const anrIntegration = defineIntegration(_anrIntegration) as AnrReturn;
 
 /**
@@ -230,6 +236,7 @@ export function disableAnrDetectionForCallback<T>(callback: () => T): T;
 export function disableAnrDetectionForCallback<T>(callback: () => Promise<T>): Promise<T>;
 /**
  * Disables ANR detection for the duration of the callback
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
  */
 export function disableAnrDetectionForCallback<T>(callback: () => T | Promise<T>): T | Promise<T> {
   const integration = getClient()?.getIntegrationByName(INTEGRATION_NAME) as AnrInternal | undefined;
---FILE---
@@ -42,9 +42,6 @@ export interface AnrIntegrationOptions {
   appRootPath: string | undefined;
 }
 
-/**
- * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
- */
 export interface WorkerStartData extends AnrIntegrationOptions {
   debug: boolean;
   sdkMetadata: SdkMetadata;
---FILE---
@@ -19,9 +19,6 @@ import type { AnrIntegrationOptions, WorkerStartData } from './common';
 
 const { isPromise } = types;
 
-/**
- * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
- */
 // This string is a placeholder that gets overwritten with the worker code.
 export const base64WorkerScript = '###AnrWorkerScript###';
 
---FILE---
@@ -1,43 +1,73 @@
 import type { Contexts, DsnComponents, Primitive, SdkMetadata } from '@sentry/core';
 
 /**
+ * Configuration options for the ANR (Application Not Responding) integration.
+ *
+ * These options control how the ANR detection system monitors the Node.js event loop
+ * and reports blocking events.
+ *
  * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export interface AnrIntegrationOptions {
   /**
-   * Interval to send heartbeat messages to the ANR worker.
+   * Interval to send heartbeat messages to the ANR worker thread.
    *
-   * Defaults to 50ms.
+   * The main thread sends heartbeat messages to the worker thread at this interval
+   * to indicate that the event loop is still responsive. Lower values provide more
+   * precise detection but may increase overhead.
+   *
+   * @default 50 (milliseconds)
    */
   pollInterval: number;
+
   /**
    * Threshold in milliseconds to trigger an ANR event.
    *
-   * Defaults to 5000ms.
+   * When the worker thread doesn't receive a heartbeat message for this duration,
+   * it considers the main thread to be blocked and triggers an ANR event.
+   *
+   * @default 5000 (milliseconds)
    */
   anrThreshold: number;
+
   /**
    * Whether to capture a stack trace when the ANR event is triggered.
    *
-   * Defaults to `false`.
+   * When enabled, uses the Node.js inspector API to capture the stack trace
+   * of the blocking code. This provides more detailed information about what
+   * caused the ANR but requires the debugger to be enabled.
+   *
+   * **Note:** This opens the inspector API and required ports.
    *
-   * This uses the node debugger which enables the inspector API and opens the required ports.
+   * @default false
    */
   captureStackTrace: boolean;
+
   /**
-   * Maximum number of ANR events to send.
+   * Maximum number of ANR events to send per application session.
+   *
+   * Once this limit is reached, the ANR worker thread will exit to prevent
+   * sending duplicate events. This helps avoid spamming Sentry with repeated
+   * ANR events from the same blocking issue.
    *
-   * Defaults to 1.
+   * @default 1
    */
   maxAnrEvents: number;
+
   /**
-   * Tags to include with ANR events.
+   * Static tags to include with all ANR events.
+   *
+   * These tags will be attached to every ANR event sent by this integration,
+   * useful for categorizing or filtering ANR events in Sentry.
    */
   staticTags: { [key: string]: Primitive };
+
   /**
    * @ignore Internal use only.
    *
    * If this is supplied, stack frame filenames will be rewritten to be relative to this path.
+   * This is used internally for better stack trace readability.
    */
   appRootPath: string | undefined;
 }
---FILE---
@@ -117,7 +117,55 @@ const _anrIntegration = ((options: Partial<AnrIntegrationOptions> = {}) => {
 type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & AnrInternal;
 
 /**
+ * Application Not Responding (ANR) integration for Node.js applications.
+ *
+ * Detects when the Node.js main thread event loop is blocked for more than the configured
+ * threshold (5 seconds by default) and reports these as Sentry events.
+ *
+ * ## How it works
+ *
+ * ANR detection uses a worker thread to monitor the event loop in the main app thread.
+ * The main app thread sends a heartbeat message to the ANR worker thread every 50ms by default.
+ * If the ANR worker does not receive a heartbeat message for the configured threshold duration,
+ * it triggers an ANR event.
+ *
+ * ## Requirements
+ *
+ * - Node.js 16.17.0 or higher
+ * - Only supported in the Node.js runtime (not browsers)
+ * - Not supported for Node.js clusters
+ *
+ * ## Performance Impact
+ *
+ * Overhead should be minimal:
+ * - Main thread: Only polling the ANR worker over IPC every 50ms
+ * - Worker thread: Consumes around 10-20 MB of RAM
+ * - When ANR detected: Brief pause in debugger to capture stack trace (negligible compared to the blocking)
+ *
+ * ## Configuration Options
+ *
+ * - `pollInterval`: Interval to send heartbeat messages (default: 50ms)
+ * - `anrThreshold`: Threshold in milliseconds to trigger an ANR event (default: 5000ms)
+ * - `captureStackTrace`: Whether to capture stack traces using the Node.js inspector API (default: false)
+ * - `maxAnrEvents`: Maximum number of ANR events to send (default: 1)
+ * - `staticTags`: Tags to include with ANR events
+ *
+ * @example
+ * ```javascript
+ * Sentry.init({
+ *   dsn: "https://examplePublicKey@o0.ingest.sentry.io/0",
+ *   integrations: [
+ *     Sentry.anrIntegration({
+ *       anrThreshold: 5000,
+ *       captureStackTrace: true,
+ *       pollInterval: 50,
+ *     }),
+ *   ],
+ * });
+ * ```
+ *
  * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export const anrIntegration = defineIntegration(_anrIntegration) as AnrReturn;
 
@@ -232,8 +280,48 @@ async function _startWorker(
 export function disableAnrDetectionForCallback<T>(callback: () => T): T;
 export function disableAnrDetectionForCallback<T>(callback: () => Promise<T>): Promise<T>;
 /**
- * Disables ANR detection for the duration of the callback
+ * Temporarily disables ANR detection for the duration of a callback function.
+ *
+ * This utility function allows you to disable ANR detection during operations that
+ * are expected to block the event loop, such as intensive computational tasks or
+ * synchronous I/O operations.
+ *
+ * ## Use Cases
+ *
+ * - CPU-intensive operations that legitimately block the event loop
+ * - Synchronous file operations or database queries
+ * - Intentional blocking operations during application startup
+ * - Long-running computations that should not trigger ANR events
+ *
+ * ## Behavior
+ *
+ * - **Synchronous callbacks**: ANR detection is disabled before the callback runs
+ *   and re-enabled immediately after it completes
+ * - **Asynchronous callbacks**: ANR detection is disabled before the callback runs
+ *   and re-enabled after the Promise resolves or rejects
+ * - **No ANR integration**: If the ANR integration is not active, the callback
+ *   runs normally without any modifications
+ *
+ * @example
+ * ```javascript
+ * // For synchronous operations
+ * const result = disableAnrDetectionForCallback(() => {
+ *   // Perform CPU-intensive work that might block for several seconds
+ *   return performHeavyComputation();
+ * });
+ *
+ * // For asynchronous operations
+ * const result = await disableAnrDetectionForCallback(async () => {
+ *   // Perform async work without ANR detection
+ *   return await heavyAsyncOperation();
+ * });
+ * ```
+ *
+ * @param callback - The function to execute with ANR detection disabled
+ * @returns The result of the callback function
+ *
  * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export function disableAnrDetectionForCallback<T>(callback: () => T | Promise<T>): T | Promise<T> {
   const integration = getClient()?.getIntegrationByName(INTEGRATION_NAME) as AnrInternal | undefined;
---FILE---
@@ -7,7 +7,6 @@ import type { Contexts, DsnComponents, Primitive, SdkMetadata } from '@sentry/co
  * and reports blocking events.
  *
  * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
- * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export interface AnrIntegrationOptions {
   /**
---FILE---
@@ -119,6 +119,8 @@ type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & Anr
 /**
  * Application Not Responding (ANR) integration for Node.js applications.
  *
+ * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
+ *
  * Detects when the Node.js main thread event loop is blocked for more than the configured
  * threshold (5 seconds by default) and reports these as Sentry events.
  *
@@ -163,9 +165,6 @@ type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & Anr
  *   ],
  * });
  * ```
- *
- * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
- * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export const anrIntegration = defineIntegration(_anrIntegration) as AnrReturn;
 
@@ -286,42 +285,7 @@ export function disableAnrDetectionForCallback<T>(callback: () => Promise<T>): P
  * are expected to block the event loop, such as intensive computational tasks or
  * synchronous I/O operations.
  *
- * ## Use Cases
- *
- * - CPU-intensive operations that legitimately block the event loop
- * - Synchronous file operations or database queries
- * - Intentional blocking operations during application startup
- * - Long-running computations that should not trigger ANR events
- *
- * ## Behavior
- *
- * - **Synchronous callbacks**: ANR detection is disabled before the callback runs
- *   and re-enabled immediately after it completes
- * - **Asynchronous callbacks**: ANR detection is disabled before the callback runs
- *   and re-enabled after the Promise resolves or rejects
- * - **No ANR integration**: If the ANR integration is not active, the callback
- *   runs normally without any modifications
- *
- * @example
- * ```javascript
- * // For synchronous operations
- * const result = disableAnrDetectionForCallback(() => {
- *   // Perform CPU-intensive work that might block for several seconds
- *   return performHeavyComputation();
- * });
- *
- * // For asynchronous operations
- * const result = await disableAnrDetectionForCallback(async () => {
- *   // Perform async work without ANR detection
- *   return await heavyAsyncOperation();
- * });
- * ```
- *
- * @param callback - The function to execute with ANR detection disabled
- * @returns The result of the callback function
- *
  * @deprecated The ANR integration has been deprecated. Use `eventLoopBlockIntegration` from `@sentry/node-native` instead.
- * @see {@link https://docs.sentry.io/platforms/javascript/guides/nextjs/configuration/application-not-responding/}
  */
 export function disableAnrDetectionForCallback<T>(callback: () => T | Promise<T>): T | Promise<T> {
   const integration = getClient()?.getIntegrationByName(INTEGRATION_NAME) as AnrInternal | undefined;
---FILE---
@@ -10,6 +10,7 @@ export { localVariablesIntegration } from './integrations/local-variables';
 export { modulesIntegration } from './integrations/modules';
 export { onUncaughtExceptionIntegration } from './integrations/onuncaughtexception';
 export { onUnhandledRejectionIntegration } from './integrations/onunhandledrejection';
+// eslint-disable-next-line deprecation/deprecation
 export { anrIntegration, disableAnrDetectionForCallback } from './integrations/anr';
 
 export { expressIntegration, expressErrorHandler, setupExpressErrorHandler } from './integrations/tracing/express';
---FILE---
@@ -71,6 +71,7 @@ export interface AnrIntegrationOptions {
   appRootPath: string | undefined;
 }
 
+// eslint-disable-next-line deprecation/deprecation
 export interface WorkerStartData extends AnrIntegrationOptions {
   debug: boolean;
   sdkMetadata: SdkMetadata;
---FILE---
@@ -66,6 +66,7 @@ const INTEGRATION_NAME = 'Anr';
 
 type AnrInternal = { startWorker: () => void; stopWorker: () => void };
 
+// eslint-disable-next-line deprecation/deprecation
 const _anrIntegration = ((options: Partial<AnrIntegrationOptions> = {}) => {
   if (NODE_VERSION.major < 16 || (NODE_VERSION.major === 16 && NODE_VERSION.minor < 17)) {
     throw new Error('ANR detection requires Node 16.17.0 or later');
@@ -114,6 +115,7 @@ const _anrIntegration = ((options: Partial<AnrIntegrationOptions> = {}) => {
   } as Integration & AnrInternal;
 }) satisfies IntegrationFn;
 
+// eslint-disable-next-line deprecation/deprecation
 type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & AnrInternal;
 
 /**
@@ -175,6 +177,7 @@ export const anrIntegration = defineIntegration(_anrIntegration) as AnrReturn;
  */
 async function _startWorker(
   client: NodeClient,
+  // eslint-disable-next-line deprecation/deprecation
   integrationOptions: Partial<AnrIntegrationOptions>,
 ): Promise<() => void> {
   const dsn = client.getDsn();
---FILE---
@@ -12,7 +12,9 @@ export {
   addEventProcessor,
   addIntegration,
   amqplibIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   captureCheckIn,
   captureConsoleIntegration,
---FILE---
@@ -42,7 +42,9 @@ export {
   close,
   getSentryRelease,
   createGetModuleFromFilename,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   consoleIntegration,
   httpIntegration,
---FILE---
@@ -62,7 +62,9 @@ export {
   close,
   getSentryRelease,
   createGetModuleFromFilename,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   consoleIntegration,
   httpIntegration,
---FILE---
@@ -42,7 +42,9 @@ export {
   close,
   getSentryRelease,
   createGetModuleFromFilename,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   consoleIntegration,
   httpIntegration,
---FILE---
@@ -126,34 +126,20 @@ type AnrReturn = (options?: Partial<AnrIntegrationOptions>) => Integration & Anr
  * Detects when the Node.js main thread event loop is blocked for more than the configured
  * threshold (5 seconds by default) and reports these as Sentry events.
  *
- * ## How it works
- *
  * ANR detection uses a worker thread to monitor the event loop in the main app thread.
  * The main app thread sends a heartbeat message to the ANR worker thread every 50ms by default.
  * If the ANR worker does not receive a heartbeat message for the configured threshold duration,
  * it triggers an ANR event.
  *
- * ## Requirements
- *
  * - Node.js 16.17.0 or higher
  * - Only supported in the Node.js runtime (not browsers)
  * - Not supported for Node.js clusters
  *
- * ## Performance Impact
- *
  * Overhead should be minimal:
  * - Main thread: Only polling the ANR worker over IPC every 50ms
  * - Worker thread: Consumes around 10-20 MB of RAM
  * - When ANR detected: Brief pause in debugger to capture stack trace (negligible compared to the blocking)
  *
- * ## Configuration Options
- *
- * - `pollInterval`: Interval to send heartbeat messages (default: 50ms)
- * - `anrThreshold`: Threshold in milliseconds to trigger an ANR event (default: 5000ms)
- * - `captureStackTrace`: Whether to capture stack traces using the Node.js inspector API (default: false)
- * - `maxAnrEvents`: Maximum number of ANR events to send (default: 1)
- * - `staticTags`: Tags to include with ANR events
- *
  * @example
  * ```javascript
  * Sentry.init({
---FILE---
@@ -5,6 +5,7 @@ export {
   addEventProcessor,
   addIntegration,
   amqplibIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
   disableAnrDetectionForCallback,
   captureCheckIn,
---FILE---
@@ -8,7 +8,9 @@ export {
   addEventProcessor,
   addIntegration,
   amqplibIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   captureCheckIn,
   captureConsoleIntegration,
---FILE---
@@ -8,7 +8,9 @@ export {
   addEventProcessor,
   addIntegration,
   amqplibIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   anrIntegration,
+  // eslint-disable-next-line deprecation/deprecation
   disableAnrDetectionForCallback,
   captureCheckIn,
   captureConsoleIntegration,

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title accurately describes deprecating the ANR integration, and the code adds @deprecated JSDoc comments to all ANR-related interfaces and functions, matching the stated goal.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title correctly states the deprecation of ANR integration, and the code implements this by adding deprecation markers across all ANR-related exports with guidance to use the replacement integration.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned. The title accurately describes deprecating the ANR integration, and the code implements this by adding @deprecated JSDoc comments to all ANR-related interfaces, functions, and exports, directing users to the replacement integration.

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
