# PR Annotation: 3190006754

## 📊 PR Metadata

- **PR ID:** 3190006754
- **PR Number:** #420
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/theopenco/llmgateway/pull/420

## 📈 Code Change Statistics

- **Files Changed:** 59
  - Source files: 44
  - Test files: 2
  - Doc files: 2
  - Config files: 11
- **Lines:** +5708 / -1275 (total churn: 6983)
- **File types:** .ts:33|.json:7|.tsx:6|.yml:3|.sql:3

---

## 📝 PR Title

```
feat(telemetry): create self-hosted installation tracking table
```

## 📄 PR Description (Body)

```
Add self-hosted installation tracking via a beacon on API startup.
```

---

## 📁 Files Changed

apps/api/src/index.ts|apps/api/src/lib/beacon.ts|apps/api/src/routes/beacon.spec.ts|apps/api/src/routes/beacon.ts|apps/api/src/serve.ts|packages/db/migrations/1751320850_grey_apocalypse.sql|packages/db/migrations/meta/1751320850_snapshot.json|packages/db/migrations/meta/_journal.json|packages/db/seed.ts|packages/db/src/schema.ts|.github/workflows/images.yml|AGENTS.md|CLAUDE.md|apps/api/src/routes/subscriptions.ts|apps/gateway/src/api.spec.ts|apps/gateway/src/index.ts|apps/ui/src/lib/api/v1.d.ts|infra/split.dockerfile|infra/unified.dockerfile|package.json|.github/workflows/claude-code-review.yml|.github/workflows/run.yml|apps/api/src/routes/activity.ts|apps/api/src/routes/logs.ts|apps/api/src/routes/projects.ts|apps/gateway/src/api.e2e.ts|apps/gateway/src/chat/chat.ts|apps/gateway/src/lib/costs.ts|apps/gateway/src/lib/provider.ts|apps/ui/package.json|apps/ui/src/assets/models/deepseek.svg|apps/ui/src/assets/models/perplexity.svg|apps/ui/src/components/dashboard/log-card.tsx|apps/ui/src/components/models-supported.tsx|apps/ui/src/components/models/models-list.tsx|apps/ui/src/components/playground/model-selector.tsx|apps/ui/src/components/provider-keys/provider-logo.ts|apps/ui/src/lib/env.ts|apps/ui/src/routes/dashboard/_layout/index.tsx|apps/ui/src/routes/providers/$id.tsx|packages/auth/src/auth.ts|packages/db/migrations/1751410137_nice_micromacro.sql|packages/db/migrations/meta/1751410137_snapshot.json|packages/models/src/models.ts|packages/models/src/models/anthropic.ts|packages/models/src/models/deepseek.ts|packages/models/src/models/google.ts|packages/models/src/models/llmgateway.ts|packages/models/src/models/meta.ts|packages/models/src/models/mistral.ts|packages/models/src/models/openai.ts|packages/models/src/models/perplexity.ts|packages/models/src/models/xai.ts|packages/models/src/provider-api.ts|packages/models/src/providers.ts|pnpm-lock.yaml|turbo.json|packages/db/migrations/1751496317_far_hemingway.sql|packages/db/migrations/meta/1751496317_snapshot.json

---

## 🔧 Code Patches (Full Diffs)

@@ -8,6 +8,7 @@ import { z } from "zod";
 
 import { authHandler } from "./auth/handler";
 import { routes } from "./routes";
+import { beacon } from "./routes/beacon";
 import { stripeRoutes } from "./stripe";
 
 import type { ServerTypes } from "./vars";
@@ -118,6 +119,8 @@ app.openapi(root, async (c) => {
 
 app.route("/stripe", stripeRoutes);
 
+app.route("/", beacon);
+
 app.doc("/json", config);
 
 app.get("/docs", swaggerUI({ url: "./json" }));
---FILE---
@@ -0,0 +1,70 @@
+import { db, tables } from "@llmgateway/db";
+import { randomUUID } from "crypto";
+
+interface BeaconData {
+	uuid: string;
+	type: string;
+	timestamp: string;
+}
+
+/**
+ * Sends installation beacon data to the tracking endpoint
+ */
+async function sendBeacon(data: BeaconData): Promise<void> {
+	try {
+		const response = await fetch("https://api.llmgateway.io/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+			},
+			body: JSON.stringify(data),
+			// Add timeout to prevent hanging
+			signal: AbortSignal.timeout(5000),
+		});
+
+		if (!response.ok) {
+			console.warn(`Beacon request failed with status ${response.status}`);
+		}
+	} catch (error) {
+		// Log warning but don't throw - beacon failure should not prevent startup
+		console.warn("Failed to send beacon:", error);
+	}
+}
+
+/**
+ * Retrieves installation data and sends beacon on startup
+ */
+export async function sendInstallationBeacon(): Promise<void> {
+	try {
+		// Get or create the installation record
+		let installation = await db.query.installation.findFirst({
+			where: {
+				type: "self-host",
+			},
+		});
+
+		if (!installation) {
+			// Create the installation record if it doesn't exist
+			const [newInstallation] = await db
+				.insert(tables.installation)
+				.values({
+					id: "self-hosted-installation",
+					uuid: randomUUID(),
+					type: "self-host",
+				})
+				.returning();
+			installation = newInstallation;
+			console.log("Created new self-hosted installation record");
+		}
+
+		await sendBeacon({
+			uuid: installation.uuid,
+			type: installation.type,
+			timestamp: new Date().toISOString(),
+		});
+
+		console.log("Installation beacon sent successfully");
+	} catch (error) {
+		console.warn("Failed to send installation beacon:", error);
+	}
+}
---FILE---
@@ -0,0 +1,100 @@
+import { describe, expect, it, vi } from "vitest";
+
+import { app } from "../index";
+import { posthog } from "../posthog";
+
+// Mock PostHog
+vi.mock("../posthog", () => ({
+	posthog: {
+		capture: vi.fn(),
+	},
+}));
+
+describe("beacon endpoint", () => {
+	it("should accept valid beacon data", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+		const responseData = await response.json();
+		expect(responseData).toEqual({
+			success: true,
+			message: "Beacon received successfully",
+		});
+
+		// Verify PostHog was called with correct data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation_type: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+			},
+		});
+	});
+
+	it("should reject invalid UUID", async () => {
+		const beaconData = {
+			uuid: "invalid-uuid",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(400);
+	});
+
+	it("should reject invalid timestamp", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "invalid-timestamp",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(400);
+	});
+
+	it("should reject missing fields", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			// missing type and timestamp
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(400);
+	});
+});
---FILE---
@@ -0,0 +1,77 @@
+import { createRoute, OpenAPIHono } from "@hono/zod-openapi";
+import { z } from "zod";
+
+import { posthog } from "../posthog";
+
+import type { ServerTypes } from "../vars";
+
+export const beacon = new OpenAPIHono<ServerTypes>();
+
+const beaconDataSchema = z.object({
+	uuid: z.string().uuid("Must be a valid UUID"),
+	type: z.string().min(1, "Type is required"),
+	timestamp: z.string().datetime("Must be a valid ISO datetime"),
+});
+
+const beaconRoute = createRoute({
+	method: "post",
+	path: "/beacon",
+	request: {
+		body: {
+			content: {
+				"application/json": {
+					schema: beaconDataSchema,
+				},
+			},
+		},
+	},
+	responses: {
+		200: {
+			content: {
+				"application/json": {
+					schema: z.object({
+						success: z.boolean(),
+						message: z.string(),
+					}),
+				},
+			},
+			description: "Beacon data received successfully",
+		},
+	},
+});
+
+beacon.openapi(beaconRoute, async (c) => {
+	try {
+		const beaconData = c.req.valid("json");
+
+		// Send the installation data to PostHog for anonymous tracking
+		posthog.capture({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation_type: beaconData.type,
+				timestamp: beaconData.timestamp,
+				// Add some additional context
+				source: "self_hosted_api",
+			},
+		});
+
+		console.log(
+			`Received beacon from installation ${beaconData.uuid} (${beaconData.type})`,
+		);
+
+		return c.json({
+			success: true,
+			message: "Beacon received successfully",
+		});
+	} catch (error) {
+		console.error("Error processing beacon:", error);
+
+		// For simplicity, let's still return 200 but with an error flag
+		// This prevents the self-hosted installation from seeing errors
+		return c.json({
+			success: false,
+			message: "Failed to process beacon data",
+		});
+	}
+});
---FILE---
@@ -2,6 +2,7 @@ import { serve } from "@hono/node-server";
 import { runMigrations } from "@llmgateway/db";
 
 import { app } from "./index";
+import { sendInstallationBeacon } from "./lib/beacon";
 
 async function startServer() {
 	const port = Number(process.env.PORT) || 4002;
@@ -16,6 +17,12 @@ async function startServer() {
 		}
 	}
 
+	// Send installation beacon for self-hosted tracking
+	// This runs in the background and won't block startup
+	sendInstallationBeacon().catch((error) => {
+		console.warn("Failed to send installation beacon:", error);
+	});
+
 	console.log("listening on port", port);
 
 	serve({
---FILE---
@@ -0,0 +1,8 @@
+CREATE TABLE "installation" (
+	"id" text PRIMARY KEY NOT NULL,
+	"created_at" timestamp DEFAULT now() NOT NULL,
+	"updated_at" timestamp DEFAULT now() NOT NULL,
+	"uuid" text NOT NULL,
+	"type" text NOT NULL,
+	CONSTRAINT "installation_uuid_unique" UNIQUE("uuid")
+);
---FILE---
@@ -0,0 +1,1639 @@
+{
+  "id": "67ed72aa-8e9c-4ac0-b7da-69b2da0e0c4c",
+  "prevId": "19b84b26-7aa0-42fc-998d-fc3e6397ada4",
+  "version": "7",
+  "dialect": "postgresql",
+  "tables": {
+    "public.account": {
+      "name": "account",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "account_id": {
+          "name": "account_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "provider_id": {
+          "name": "provider_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "access_token": {
+          "name": "access_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "refresh_token": {
+          "name": "refresh_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "id_token": {
+          "name": "id_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "access_token_expires_at": {
+          "name": "access_token_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "refresh_token_expires_at": {
+          "name": "refresh_token_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "scope": {
+          "name": "scope",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "password": {
+          "name": "password",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "account_user_id_user_id_fk": {
+          "name": "account_user_id_user_id_fk",
+          "tableFrom": "account",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.api_key": {
+      "name": "api_key",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        },
+        "project_id": {
+          "name": "project_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "api_key_project_id_project_id_fk": {
+          "name": "api_key_project_id_project_id_fk",
+          "tableFrom": "api_key",
+          "tableTo": "project",
+          "columnsFrom": [
+            "project_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "api_key_token_unique": {
+          "name": "api_key_token_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "token"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.chat": {
+      "name": "chat",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "title": {
+          "name": "title",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "model": {
+          "name": "model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "chat_user_id_user_id_fk": {
+          "name": "chat_user_id_user_id_fk",
+          "tableFrom": "chat",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.installation": {
+      "name": "installation",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "uuid": {
+          "name": "uuid",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "installation_uuid_unique": {
+          "name": "installation_uuid_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "uuid"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.lock": {
+      "name": "lock",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "key": {
+          "name": "key",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "lock_key_unique": {
+          "name": "lock_key_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "key"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.log": {
+      "name": "log",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "request_id": {
+          "name": "request_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "project_id": {
+          "name": "project_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "api_key_id": {
+          "name": "api_key_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "duration": {
+          "name": "duration",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "requested_model": {
+          "name": "requested_model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "requested_provider": {
+          "name": "requested_provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "used_model": {
+          "name": "used_model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "used_provider": {
+          "name": "used_provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "response_size": {
+          "name": "response_size",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "content": {
+          "name": "content",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "finish_reason": {
+          "name": "finish_reason",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "unified_finish_reason": {
+          "name": "unified_finish_reason",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "prompt_tokens": {
+          "name": "prompt_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "completion_tokens": {
+          "name": "completion_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "total_tokens": {
+          "name": "total_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "reasoning_tokens": {
+          "name": "reasoning_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "messages": {
+          "name": "messages",
+          "type": "json",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "temperature": {
+          "name": "temperature",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "max_tokens": {
+          "name": "max_tokens",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "top_p": {
+          "name": "top_p",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "frequency_penalty": {
+          "name": "frequency_penalty",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "presence_penalty": {
+          "name": "presence_penalty",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "has_error": {
+          "name": "has_error",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "error_details": {
+          "name": "error_details",
+          "type": "json",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "cost": {
+          "name": "cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "input_cost": {
+          "name": "input_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "output_cost": {
+          "name": "output_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "estimated_cost": {
+          "name": "estimated_cost",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "canceled": {
+          "name": "canceled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "streamed": {
+          "name": "streamed",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "cached": {
+          "name": "cached",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "mode": {
+          "name": "mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "used_mode": {
+          "name": "used_mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "log_organization_id_organization_id_fk": {
+          "name": "log_organization_id_organization_id_fk",
+          "tableFrom": "log",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "log_project_id_project_id_fk": {
+          "name": "log_project_id_project_id_fk",
+          "tableFrom": "log",
+          "tableTo": "project",
+          "columnsFrom": [
+            "project_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "log_api_key_id_api_key_id_fk": {
+          "name": "log_api_key_id_api_key_id_fk",
+          "tableFrom": "log",
+          "tableTo": "api_key",
+          "columnsFrom": [
+            "api_key_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.message": {
+      "name": "message",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "chat_id": {
+          "name": "chat_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "role": {
+          "name": "role",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "content": {
+          "name": "content",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "sequence": {
+          "name": "sequence",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "message_chat_id_chat_id_fk": {
+          "name": "message_chat_id_chat_id_fk",
+          "tableFrom": "message",
+          "tableTo": "chat",
+          "columnsFrom": [
+            "chat_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.organization": {
+      "name": "organization",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "stripe_customer_id": {
+          "name": "stripe_customer_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "stripe_subscription_id": {
+          "name": "stripe_subscription_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "credits": {
+          "name": "credits",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'0'"
+        },
+        "auto_top_up_enabled": {
+          "name": "auto_top_up_enabled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "auto_top_up_threshold": {
+          "name": "auto_top_up_threshold",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'10'"
+        },
+        "auto_top_up_amount": {
+          "name": "auto_top_up_amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'10'"
+        },
+        "plan": {
+          "name": "plan",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'free'"
+        },
+        "plan_expires_at": {
+          "name": "plan_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "subscription_cancelled": {
+          "name": "subscription_cancelled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "retention_level": {
+          "name": "retention_level",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'retain'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "organization_stripeCustomerId_unique": {
+          "name": "organization_stripeCustomerId_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "stripe_customer_id"
+          ]
+        },
+        "organization_stripeSubscriptionId_unique": {
+          "name": "organization_stripeSubscriptionId_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "stripe_subscription_id"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.organization_action": {
+      "name": "organization_action",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "amount": {
+          "name": "amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "organization_action_organization_id_organization_id_fk": {
+          "name": "organization_action_organization_id_organization_id_fk",
+          "tableFrom": "organization_action",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.passkey": {
+      "name": "passkey",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "public_key": {
+          "name": "public_key",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "credential_id": {
+          "name": "credential_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "counter": {
+          "name": "counter",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "device_type": {
+          "name": "device_type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "backed_up": {
+          "name": "backed_up",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "transports": {
+          "name": "transports",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "passkey_user_id_user_id_fk": {
+          "name": "passkey_user_id_user_id_fk",
+          "tableFrom": "passkey",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.payment_method": {
+      "name": "payment_method",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "stripe_payment_method_id": {
+          "name": "stripe_payment_method_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "is_default": {
+          "name": "is_default",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "payment_method_organization_id_organization_id_fk": {
+          "name": "payment_method_organization_id_organization_id_fk",
+          "tableFrom": "payment_method",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.project": {
+      "name": "project",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "caching_enabled": {
+          "name": "caching_enabled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "cache_duration_seconds": {
+          "name": "cache_duration_seconds",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "default": 60
+        },
+        "mode": {
+          "name": "mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'credits'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "project_organization_id_organization_id_fk": {
+          "name": "project_organization_id_organization_id_fk",
+          "tableFrom": "project",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.provider_key": {
+      "name": "provider_key",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "provider": {
+          "name": "provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "base_url": {
+          "name": "base_url",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "provider_key_organization_id_organization_id_fk": {
+          "name": "provider_key_organization_id_organization_id_fk",
+          "tableFrom": "provider_key",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.session": {
+      "name": "session",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "expires_at": {
+          "name": "expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "ip_address": {
+          "name": "ip_address",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "user_agent": {
+          "name": "user_agent",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "session_user_id_user_id_fk": {
+          "name": "session_user_id_user_id_fk",
+          "tableFrom": "session",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "session_token_unique": {
+          "name": "session_token_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "token"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.transaction": {
+      "name": "transaction",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "amount": {
+          "name": "amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "credit_amount": {
+          "name": "credit_amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "currency": {
+          "name": "currency",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'USD'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'completed'"
+        },
+        "stripe_payment_intent_id": {
+          "name": "stripe_payment_intent_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "stripe_invoice_id": {
+          "name": "stripe_invoice_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "transaction_organization_id_organization_id_fk": {
+          "name": "transaction_organization_id_organization_id_fk",
+          "tableFrom": "transaction",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.user": {
+      "name": "user",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "email": {
+          "name": "email",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "email_verified": {
+          "name": "email_verified",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "image": {
+          "name": "image",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "user_email_unique": {
+          "name": "user_email_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "email"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.user_organization": {
+      "name": "user_organization",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "user_organization_user_id_user_id_fk": {
+          "name": "user_organization_user_id_user_id_fk",
+          "tableFrom": "user_organization",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "user_organization_organization_id_organization_id_fk": {
+          "name": "user_organization_organization_id_organization_id_fk",
+          "tableFrom": "user_organization",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.verification": {
+      "name": "verification",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "identifier": {
+          "name": "identifier",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "value": {
+          "name": "value",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "expires_at": {
+          "name": "expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    }
+  },
+  "enums": {},
+  "schemas": {},
+  "sequences": {},
+  "roles": {},
+  "policies": {},
+  "views": {},
+  "_meta": {
+    "columns": {},
+    "schemas": {},
+    "tables": {}
+  }
+}
\ No newline at end of file
---FILE---
@@ -148,6 +148,13 @@
       "when": 1751034164056,
       "tag": "1751034164_brief_doctor_doom",
       "breakpoints": true
+    },
+    {
+      "idx": 21,
+      "version": "7",
+      "when": 1751320850395,
+      "tag": "1751320850_grey_apocalypse",
+      "breakpoints": true
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -1,3 +1,5 @@
+import { randomUUID } from "crypto";
+
 import { logs } from "./logs";
 import { db, tables } from "./src";
 
@@ -25,6 +27,13 @@ async function upsert<T extends Record<string, any>>(
 }
 
 async function seed() {
+	// Insert installation record for self-hosted tracking
+	await upsert(tables.installation, {
+		id: "self-hosted-installation",
+		uuid: randomUUID(),
+		type: "self-host",
+	});
+
 	// Insert user
 	await upsert(tables.user, {
 		id: "test-user-id",
---FILE---
@@ -374,3 +374,14 @@ export const message = pgTable("message", {
 	content: text().notNull(),
 	sequence: integer().notNull(), // To maintain message order
 });
+
+export const installation = pgTable("installation", {
+	id: text().primaryKey().$defaultFn(shortid),
+	createdAt: timestamp().notNull().defaultNow(),
+	updatedAt: timestamp()
+		.notNull()
+		.defaultNow()
+		.$onUpdate(() => new Date()),
+	uuid: text().notNull().unique(),
+	type: text().notNull(),
+});
---FILE---
@@ -1,6 +1,8 @@
 name: ci
 
 on:
+  release:
+    types: [published]
   push:
     branches:
       - main
@@ -10,7 +12,32 @@ concurrency:
   cancel-in-progress: true
 
 jobs:
+  setup:
+    runs-on: ubuntu-latest
+    outputs:
+      image_tag: ${{ steps.set-tag.outputs.IMAGE_TAG }}
+    steps:
+      - name: Checkout
+        uses: actions/checkout@v4
+
+      - name: Set image tag
+        id: set-tag
+        run: |
+          if [[ "${{ github.event_name }}" == "push" ]]; then
+            SHORT_SHA=$(git rev-parse --short HEAD)
+            echo "IMAGE_TAG=v0.0.0-${SHORT_SHA}" >> $GITHUB_OUTPUT
+          else
+            # Validate that the tag only contains allowed characters
+            if [[ ! "${{ github.event.release.tag_name }}" =~ ^v[0-9]+\.[0-9]+\.[0-9]+(-[a-zA-Z0-9_-]+)*$ ]]; then
+              echo "Invalid tag name for Docker: ${{ github.event.release.tag_name }}"
+              exit 1
+            fi
+            echo "IMAGE_TAG=${{ github.event.release.tag_name }}" >> $GITHUB_OUTPUT
+          fi
+
   push-split:
+    needs: setup
+    if: needs.setup.result == 'success'
     runs-on: ubuntu-latest
     strategy:
       matrix:
@@ -32,32 +59,31 @@ jobs:
           username: ${{ github.actor }}
           password: ${{ secrets.GITHUB_TOKEN }}
 
-      - name: Get short SHA
-        id: get_sha
-        run: echo "short_sha=$(git rev-parse --short HEAD)" >> $GITHUB_OUTPUT
-
       - name: Build and push split
         uses: docker/build-push-action@v6
         with:
           context: .
           file: infra/split.dockerfile
-          push: ${{ github.ref == 'refs/heads/main' }}
+          push: true
           tags: |
-            ghcr.io/${{ github.repository }}-${{ matrix.app }}:${{ steps.get_sha.outputs.short_sha }}
+            ghcr.io/${{ github.repository }}-${{ matrix.app }}:${{ needs.setup.outputs.image_tag }}
             ghcr.io/${{ github.repository }}-${{ matrix.app }}:latest
           target: ${{ matrix.app }}
           cache-from: type=gha,scope=${{ matrix.app }}
           cache-to: type=gha,mode=max,scope=${{ matrix.app }}
           build-args: |
+            APP_VERSION=${{ needs.setup.outputs.image_tag }}
             VITE_API_URL=${{ secrets.API_URL }}
             VITE_DOCS_URL=${{ secrets.DOCS_URL }}
             VITE_CRISP_ID=${{ secrets.CRISP_ID }}
-            VITE_POSTHOG_KEY=${{ secrets.POSTHOG_KEY }}
             VITE_POSTHOG_HOST=${{ secrets.POSTHOG_HOST }}
-            NEXT_PUBLIC_POSTHOG_HOST=${{ secrets.POSTHOG_KEY }}
-            NEXT_PUBLIC_POSTHOG_KEY=${{ secrets.POSTHOG_HOST }}
+            VITE_POSTHOG_KEY=${{ secrets.POSTHOG_KEY }}
+            NEXT_PUBLIC_POSTHOG_HOST=${{ secrets.POSTHOG_HOST }}
+            NEXT_PUBLIC_POSTHOG_KEY=${{ secrets.POSTHOG_KEY }}
 
   push-unified:
+    needs: setup
+    if: needs.setup.result == 'success'
     runs-on: ubuntu-latest
     permissions:
       contents: read
@@ -76,19 +102,17 @@ jobs:
           username: ${{ github.actor }}
           password: ${{ secrets.GITHUB_TOKEN }}
 
-      - name: Get short SHA
-        id: get_sha
-        run: echo "short_sha=$(git rev-parse --short HEAD)" >> $GITHUB_OUTPUT
-
       - name: Build and push unified
         uses: docker/build-push-action@v6
         with:
           context: .
           file: infra/unified.dockerfile
-          push: ${{ github.ref == 'refs/heads/main' }}
+          push: true
           platforms: linux/amd64,linux/arm64
           tags: |
-            ghcr.io/${{ github.repository }}-unified:${{ steps.get_sha.outputs.short_sha }}
+            ghcr.io/${{ github.repository }}-unified:${{ needs.setup.outputs.image_tag }}
             ghcr.io/${{ github.repository }}-unified:latest
           cache-from: type=gha,scope=unified
           cache-to: type=gha,mode=max,scope=unified
+          build-args: |
+            APP_VERSION=${{ needs.setup.outputs.image_tag }}
---FILE---
@@ -27,3 +27,15 @@
 ### apps/ui
 
 This is a tanstack router project. Always use navigate() for navigation.
+
+### apps/docs
+
+This is a NextJS project using Fumadocs.
+
+### apps/gateway
+
+This is a hono project. Always use hono+zod+openapi for validation and typesafety.
+
+### apps/api
+
+This is a hono project. Always use hono+zod+openapi for validation and typesafety.
---FILE---
@@ -44,8 +44,8 @@ Always run `pnpm format` before committing code. Run `pnpm generate` if API rout
 
 ### Core Services
 
-- **Gateway** (`apps/gateway`) - LLM request routing and provider management (Hono)
-- **API** (`apps/api`) - Backend API for user management, billing, analytics (Hono)
+- **Gateway** (`apps/gateway`) - LLM request routing and provider management (Hono + Zod + OpenAPI)
+- **API** (`apps/api`) - Backend API for user management, billing, analytics (Hono + Zod + OpenAPI)
 - **UI** (`apps/ui`) - Frontend dashboard (React + TanStack Router + Vite)
 - **Docs** (`apps/docs`) - Documentation site (Next.js + Fumadocs)
 
---FILE---
@@ -82,6 +82,7 @@ const root = createRoute({
 					schema: z
 						.object({
 							message: z.string(),
+							version: z.string(),
 							health: z.object({
 								status: z.string(),
 								database: z.object({
@@ -114,7 +115,11 @@ app.openapi(root, async (c) => {
 		console.error("Database healthcheck failed:", error);
 	}
 
-	return c.json({ message: "OK", health });
+	return c.json({
+		message: "OK",
+		version: process.env.APP_VERSION || "v0.0.0-unknown",
+		health,
+	});
 });
 
 app.route("/stripe", stripeRoutes);
---FILE---
@@ -100,6 +100,7 @@ subscriptions.openapi(createProSubscription, async (c) => {
 					quantity: 1,
 				},
 			],
+			allow_promotion_codes: true,
 			success_url: `${process.env.UI_URL || "http://localhost:3002"}/dashboard/settings/billing?success=true`,
 			cancel_url: `${process.env.UI_URL || "http://localhost:3002"}/dashboard/settings/billing?canceled=true`,
 			metadata: {
---FILE---
@@ -85,6 +85,7 @@ describe("test", () => {
 		expect(res.status).toBe(200);
 		const data = await res.json();
 		expect(data).toHaveProperty("message", "OK");
+		expect(data).toHaveProperty("version");
 		expect(data).toHaveProperty("health");
 		expect(data.health).toHaveProperty("status");
 		expect(data.health).toHaveProperty("redis");
---FILE---
@@ -103,6 +103,7 @@ const root = createRoute({
 					schema: z
 						.object({
 							message: z.string(),
+							version: z.string(),
 							health: z.object({
 								status: z.string(),
 								redis: z.object({
@@ -148,7 +149,11 @@ app.openapi(root, async (c) => {
 		console.error("Database healthcheck failed:", error);
 	}
 
-	return c.json({ message: "OK", health });
+	return c.json({
+		message: "OK",
+		version: process.env.APP_VERSION || "v0.0.0-unknown",
+		health,
+	});
 });
 
 const v1 = new OpenAPIHono<ServerTypes>();
---FILE---
@@ -28,6 +28,7 @@ export interface paths {
 					content: {
 						"application/json": {
 							message: string;
+							version: string;
 							health: {
 								status: string;
 								database: {
---FILE---
@@ -60,6 +60,8 @@ RUN apk add --no-cache tini && \
     cp /sbin/tini /tini
 
 FROM base AS runtime
+ARG APP_VERSION
+ENV APP_VERSION=$APP_VERSION
 COPY --from=init /tini /tini
 ENTRYPOINT ["/tini", "--"]
 COPY --from=builder /bin/pnpm /bin/pnpm
@@ -94,6 +96,8 @@ CMD ["pnpm", "start"]
 
 # Base static image with Nginx
 FROM nginx:alpine AS static-base
+ARG APP_VERSION
+ENV APP_VERSION=$APP_VERSION
 
 # Copy Nginx configuration
 COPY infra/nginx-static.conf /etc/nginx/nginx.conf
---FILE---
@@ -45,6 +45,8 @@ RUN pnpm build
 
 # Runtime stage with all services
 FROM alpine:3.19 AS runtime
+ARG APP_VERSION
+ENV APP_VERSION=$APP_VERSION
 
 # Install required packages
 RUN apk add --no-cache \
---FILE---
@@ -15,7 +15,7 @@
 		"postinstall": "husky && sync-editorconfig || true",
 		"lint": "eslint . && prettier --check .",
 		"migrate": "pnpm --filter db migrate",
-		"prepare-codex": "mv ~/.nvm ~/.nvm-bak && export PATH=\"${ASDF_DATA_DIR:-$HOME/.asdf}/shims:$PATH\" && source ~/.bashrc && sudo service postgresql start && sudo service redis-server start && sleep 20 && pnpm sync",
+		"prepare-codex": "mv ~/.nvm ~/.nvm-bak && export PATH=\"${ASDF_DATA_DIR:-$HOME/.asdf}/shims:$PATH\" && . ~/.bashrc && sudo service postgresql start && sudo service redis-server start && sleep 20 && pnpm sync",
 		"push-dev": "pnpm --filter db push",
 		"push-test": "cross-env-shell \"DATABASE_URL=${DATABASE_URL:-postgres://postgres:pw@localhost:5432/test}\" pnpm --filter db push",
 		"reset": "pnpm --filter db reset",
---FILE---
@@ -38,9 +38,10 @@ describe("beacon endpoint", () => {
 			distinctId: beaconData.uuid,
 			event: "self_hosted_installation_beacon",
 			properties: {
-				installation_type: beaconData.type,
+				installation: beaconData.type,
 				timestamp: beaconData.timestamp,
 				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
 			},
 		});
 	});
---FILE---
@@ -49,10 +49,11 @@ beacon.openapi(beaconRoute, async (c) => {
 			distinctId: beaconData.uuid,
 			event: "self_hosted_installation_beacon",
 			properties: {
-				installation_type: beaconData.type,
+				installation: beaconData.type,
 				timestamp: beaconData.timestamp,
 				// Add some additional context
 				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
 			},
 		});
 
---FILE---
@@ -11,23 +11,20 @@ interface BeaconData {
  * Sends installation beacon data to the tracking endpoint
  */
 async function sendBeacon(data: BeaconData): Promise<void> {
-	try {
-		const response = await fetch("https://api.llmgateway.io/beacon", {
-			method: "POST",
-			headers: {
-				"Content-Type": "application/json",
-			},
-			body: JSON.stringify(data),
-			// Add timeout to prevent hanging
-			signal: AbortSignal.timeout(5000),
-		});
+	const response = await fetch("https://api.llmgateway.io/beacon", {
+		method: "POST",
+		headers: {
+			"Content-Type": "application/json",
+		},
+		body: JSON.stringify(data),
+		// Add timeout to prevent hanging
+		signal: AbortSignal.timeout(5000),
+	});
 
-		if (!response.ok) {
-			console.warn(`Beacon request failed with status ${response.status}`);
-		}
-	} catch (error) {
-		// Log warning but don't throw - beacon failure should not prevent startup
-		console.warn("Failed to send beacon:", error);
+	if (!response.ok) {
+		throw new Error(
+			`Failed to send beacon: ${response.status} ${response.statusText}`,
+		);
 	}
 }
 
---FILE---
@@ -41,38 +41,27 @@ const beaconRoute = createRoute({
 });
 
 beacon.openapi(beaconRoute, async (c) => {
-	try {
-		const beaconData = c.req.valid("json");
+	const beaconData = c.req.valid("json");
 
-		// Send the installation data to PostHog for anonymous tracking
-		posthog.capture({
-			distinctId: beaconData.uuid,
-			event: "self_hosted_installation_beacon",
-			properties: {
-				installation: beaconData.type,
-				timestamp: beaconData.timestamp,
-				// Add some additional context
-				source: "self_hosted_api",
-				version: process.env.APP_VERSION || "v0.0.0-unknown",
-			},
-		});
-
-		console.log(
-			`Received beacon from installation ${beaconData.uuid} (${beaconData.type})`,
-		);
+	// Send the installation data to PostHog for anonymous tracking
+	posthog.capture({
+		distinctId: beaconData.uuid,
+		event: "self_hosted_installation_beacon",
+		properties: {
+			installation: beaconData.type,
+			timestamp: beaconData.timestamp,
+			// Add some additional context
+			source: "self_hosted_api",
+			version: process.env.APP_VERSION || "v0.0.0-unknown",
+		},
+	});
 
-		return c.json({
-			success: true,
-			message: "Beacon received successfully",
-		});
-	} catch (error) {
-		console.error("Error processing beacon:", error);
+	console.log(
+		`Received beacon from installation ${beaconData.uuid} (${beaconData.type})`,
+	);
 
-		// For simplicity, let's still return 200 but with an error flag
-		// This prevents the self-hosted installation from seeing errors
-		return c.json({
-			success: false,
-			message: "Failed to process beacon data",
-		});
-	}
+	return c.json({
+		success: true,
+		message: "Beacon received successfully",
+	});
 });
---FILE---
@@ -19,9 +19,7 @@ async function startServer() {
 
 	// Send installation beacon for self-hosted tracking
 	// This runs in the background and won't block startup
-	sendInstallationBeacon().catch((error) => {
-		console.warn("Failed to send installation beacon:", error);
-	});
+	void sendInstallationBeacon();
 
 	console.log("listening on port", port);
 
---FILE---
@@ -86,6 +86,54 @@ export interface paths {
 		patch?: never;
 		trace?: never;
 	};
+	"/beacon": {
+		parameters: {
+			query?: never;
+			header?: never;
+			path?: never;
+			cookie?: never;
+		};
+		get?: never;
+		put?: never;
+		post: {
+			parameters: {
+				query?: never;
+				header?: never;
+				path?: never;
+				cookie?: never;
+			};
+			requestBody?: {
+				content: {
+					"application/json": {
+						/** Format: uuid */
+						uuid: string;
+						type: string;
+						/** Format: date-time */
+						timestamp: string;
+					};
+				};
+			};
+			responses: {
+				/** @description Beacon data received successfully */
+				200: {
+					headers: {
+						[name: string]: unknown;
+					};
+					content: {
+						"application/json": {
+							success: boolean;
+							message: string;
+						};
+					};
+				};
+			};
+		};
+		delete?: never;
+		options?: never;
+		head?: never;
+		patch?: never;
+		trace?: never;
+	};
 	"/user/me": {
 		parameters: {
 			query?: never;
---FILE---
@@ -33,7 +33,7 @@ describe("beacon endpoint", () => {
 			message: "Beacon received successfully",
 		});
 
-		// Verify PostHog was called with correct data
+		// Verify PostHog was called with correct data including new tracking fields
 		expect(posthog.capture).toHaveBeenCalledWith({
 			distinctId: beaconData.uuid,
 			event: "self_hosted_installation_beacon",
@@ -42,6 +42,134 @@ describe("beacon endpoint", () => {
 				timestamp: beaconData.timestamp,
 				source: "self_hosted_api",
 				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: null, // No IP headers provided
+				country: undefined,
+				region: undefined,
+				cloud_provider: "unknown",
+				has_cf_ray: false,
+				has_gcp_trace: false,
+				user_agent: undefined,
+			},
+		});
+	});
+
+	it("should extract Cloudflare headers correctly", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"CF-Connecting-IP": "203.0.113.42",
+				"CF-IPCountry": "US",
+				"CF-Region": "California",
+				"CF-Ray": "8a1b2c3d4e5f6789-SJC",
+				"User-Agent": "test-agent/1.0",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with Cloudflare data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "203.0.113.42",
+				country: "US",
+				region: "California",
+				cloud_provider: "cloudflare",
+				has_cf_ray: true,
+				has_gcp_trace: false,
+				user_agent: "test-agent/1.0",
+			},
+		});
+	});
+
+	it("should extract GCP headers correctly", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"X-Forwarded-For": "198.51.100.25, 203.0.113.1",
+				"X-Google-Cloud-Region": "us-central1",
+				"X-Cloud-Trace-Context": "105445aa7843bc8bf206b120001000/1;o=1",
+				"User-Agent": "test-agent/2.0",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with GCP data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "198.51.100.25", // First IP from X-Forwarded-For
+				country: undefined, // GCP doesn't provide country in standard headers
+				region: "us-central1",
+				cloud_provider: "gcp",
+				has_cf_ray: false,
+				has_gcp_trace: true,
+				user_agent: "test-agent/2.0",
+			},
+		});
+	});
+
+	it("should handle X-Real-IP fallback", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"X-Real-IP": "192.0.2.123",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with X-Real-IP data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "192.0.2.123",
+				country: undefined,
+				region: undefined,
+				cloud_provider: "unknown",
+				has_cf_ray: false,
+				has_gcp_trace: false,
+				user_agent: undefined,
 			},
 		});
 	});
---FILE---
@@ -40,9 +40,76 @@ const beaconRoute = createRoute({
 	},
 });
 
+/**
+ * Extracts IP address from request headers, supporting both GCP and Cloudflare
+ */
+function extractClientIP(c: any): string | null {
+	// Cloudflare provides the connecting IP
+	const cfConnectingIP = c.req.header("CF-Connecting-IP");
+	if (cfConnectingIP) {
+		return cfConnectingIP;
+	}
+
+	// GCP and other providers use X-Forwarded-For
+	const xForwardedFor = c.req.header("X-Forwarded-For");
+	if (xForwardedFor) {
+		// X-Forwarded-For can contain multiple IPs, take the first one
+		return xForwardedFor.split(",")[0].trim();
+	}
+
+	// Fallback to X-Real-IP
+	const xRealIP = c.req.header("X-Real-IP");
+	if (xRealIP) {
+		return xRealIP;
+	}
+
+	// Last resort: direct connection IP (may be proxy/load balancer)
+	return c.req.header("Remote-Addr") || null;
+}
+
+/**
+ * Extracts region/country information from request headers
+ */
+function extractRegionInfo(c: any): { country?: string; region?: string } {
+	const result: { country?: string; region?: string } = {};
+
+	// Cloudflare provides country code
+	const cfCountry = c.req.header("CF-IPCountry");
+	if (cfCountry && cfCountry !== "XX") {
+		// XX is unknown country in Cloudflare
+		result.country = cfCountry;
+	}
+
+	// Cloudflare also provides region/state
+	const cfRegion = c.req.header("CF-Region");
+	if (cfRegion) {
+		result.region = cfRegion;
+	}
+
+	// GCP Cloud Load Balancer headers (if available)
+	const gclbRegion = c.req.header("X-Google-Cloud-Region");
+	if (gclbRegion && !result.region) {
+		result.region = gclbRegion;
+	}
+
+	return result;
+}
+
 beacon.openapi(beaconRoute, async (c) => {
 	const beaconData = c.req.valid("json");
 
+	// Extract IP and region information
+	const clientIP = extractClientIP(c);
+	const regionInfo = extractRegionInfo(c);
+
+	// Determine cloud provider based on headers
+	const cloudProvider = c.req.header("CF-Ray")
+		? "cloudflare"
+		: c.req.header("X-Google-Cloud-Region") ||
+			  c.req.header("X-Cloud-Trace-Context")
+			? "gcp"
+			: "unknown";
+
 	// Send the installation data to PostHog for anonymous tracking
 	posthog.capture({
 		distinctId: beaconData.uuid,
@@ -53,11 +120,20 @@ beacon.openapi(beaconRoute, async (c) => {
 			// Add some additional context
 			source: "self_hosted_api",
 			version: process.env.APP_VERSION || "v0.0.0-unknown",
+			// New IP/region tracking data
+			client_ip: clientIP,
+			country: regionInfo.country,
+			region: regionInfo.region,
+			cloud_provider: cloudProvider,
+			// Additional debugging headers (anonymized)
+			has_cf_ray: !!c.req.header("CF-Ray"),
+			has_gcp_trace: !!c.req.header("X-Cloud-Trace-Context"),
+			user_agent: c.req.header("User-Agent"),
 		},
 	});
 
 	console.log(
-		`Received beacon from installation ${beaconData.uuid} (${beaconData.type})`,
+		`Received beacon from installation ${beaconData.uuid} (${beaconData.type}) - IP: ${clientIP}, Country: ${regionInfo.country}, Provider: ${cloudProvider}`,
 	);
 
 	return c.json({
---FILE---
@@ -43,7 +43,7 @@ jobs:
           if [[ "$AUTHOR_EMAIL" == *"claude[bot]"* ]] || [[ "$AUTHOR_NAME" == *"claude[bot]"* ]]; then
             echo "skip=true" >> $GITHUB_OUTPUT
             echo "Skipping review - most recent commit is from Claude"
-          elif [[ "$COMMIT_TITLE" == *"WIP"* ]]; then
+          elif [[ "$COMMIT_TITLE" == *"WIP"* ]] || [[ "$COMMIT_TITLE" == "Merge"* ]]; then
             echo "skip=true" >> $GITHUB_OUTPUT
             echo "Skipping review - most recent commit title contains WIP"
           else
---FILE---
@@ -49,3 +49,4 @@ jobs:
           X_AI_API_KEY: ${{ secrets.X_AI_API_KEY }}
           GROQ_API_KEY: ${{ secrets.GROQ_API_KEY }}
           DEEPSEEK_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}
+          PERPLEXITY_API_KEY: ${{ secrets.PERPLEXITY_API_KEY }}
---FILE---
@@ -28,6 +28,7 @@ const dailyActivitySchema = z.object({
 	cost: z.number(),
 	inputCost: z.number(),
 	outputCost: z.number(),
+	requestCost: z.number(),
 	errorCount: z.number(),
 	errorRate: z.number(),
 	cacheCount: z.number(),
@@ -152,6 +153,7 @@ activity.openapi(getActivity, async (c) => {
 		const totalCost = Number(log.cost || 0);
 		const inputCost = Number(log.inputCost || 0);
 		const outputCost = Number(log.outputCost || 0);
+		const requestCost = Number(log.requestCost || 0);
 
 		const dateStr = log.createdAt.toISOString().split("T")[0];
 
@@ -166,6 +168,7 @@ activity.openapi(getActivity, async (c) => {
 				cost: 0,
 				inputCost: 0,
 				outputCost: 0,
+				requestCost: 0,
 				errorCount: 0,
 				errorRate: 0,
 				cacheCount: 0,
@@ -186,6 +189,7 @@ activity.openapi(getActivity, async (c) => {
 		dayData.cost += totalCost;
 		dayData.inputCost += inputCost;
 		dayData.outputCost += outputCost;
+		dayData.requestCost += requestCost;
 		dayData.errorCount += log.hasError ? 1 : 0;
 		dayData.cacheCount += log.cached ? 1 : 0;
 		dayData.errorRate =
---FILE---
@@ -41,6 +41,7 @@ const logSchema = z.object({
 	cost: z.number().nullable(),
 	inputCost: z.number().nullable(),
 	outputCost: z.number().nullable(),
+	requestCost: z.number().nullable(),
 	estimatedCost: z.boolean().nullable(),
 	canceled: z.boolean().nullable(),
 	streamed: z.boolean().nullable(),
---FILE---
@@ -211,7 +211,7 @@ projects.openapi(createProject, async (c) => {
 		organizationId,
 		cachingEnabled = false,
 		cacheDurationSeconds = 60,
-		mode = "api-keys",
+		mode = "credits",
 	} = body;
 
 	const userOrganization = await db.query.userOrganization.findFirst({
---FILE---
@@ -1,5 +1,9 @@
 import { db, tables, eq } from "@llmgateway/db";
-import { models, providers } from "@llmgateway/models";
+import {
+	models,
+	type ProviderModelMapping,
+	providers,
+} from "@llmgateway/models";
 import "dotenv/config";
 import { beforeEach, describe, expect, test } from "vitest";
 
@@ -12,28 +16,68 @@ import {
 
 // Helper function to get test options with retry for CI environment
 function getTestOptions() {
-	return process.env.CI ? { retry: 3 } : {};
+	return process.env.CI ? { retry: 5 } : {};
 }
 
 console.log("running with test options:", getTestOptions());
 
 const fullMode = process.env.FULL_MODE;
 
+// Filter models based on test skip/only property
+const hasOnlyModels = models.some((model) =>
+	model.providers.some(
+		(provider: ProviderModelMapping) => provider.test === "only",
+	),
+);
+
+// Log if we're using "only" mode
+if (hasOnlyModels) {
+	if (process.env.CI) {
+		throw new Error(
+			"Cannot use 'only' in test configuration when running in CI. Please remove 'only' from the test configuration and try again.",
+		);
+	}
+	console.log(
+		"Running in 'only' mode - only testing models marked with test: 'only'",
+	);
+}
+
 const testModels = models
 	.filter((model) => !["custom", "auto"].includes(model.model))
+	// If any model has test: "only", only include those models
+	.filter((model) => {
+		if (hasOnlyModels) {
+			return model.providers.some(
+				(provider: ProviderModelMapping) => provider.test === "only",
+			);
+		}
+		return true;
+	})
 	.flatMap((model) => {
 		const testCases = [];
 
 		if (fullMode) {
 			// test root model without a specific provider
 			testCases.push({
 				model: model.model,
-				providers: model.providers,
+				providers: model.providers.filter(
+					(provider: ProviderModelMapping) => provider.test !== "skip",
+				),
 			});
 		}
 
 		// Create entries for provider-specific requests using provider/model format
-		for (const provider of model.providers) {
+		for (const provider of model.providers as ProviderModelMapping[]) {
+			// Skip providers marked with test: "skip"
+			if (provider.test === "skip") {
+				continue;
+			}
+
+			// If we have any "only" providers, skip those not marked as "only"
+			if (hasOnlyModels && provider.test !== "only") {
+				continue;
+			}
+
 			testCases.push({
 				model: `${provider.providerId}/${model.model}`,
 				providers: [provider],
@@ -46,10 +90,29 @@ const testModels = models
 
 const providerModels = models
 	.filter((model) => !["custom", "auto"].includes(model.model))
+	// If any model has test: "only", only include those models
+	.filter((model) => {
+		if (hasOnlyModels) {
+			return model.providers.some(
+				(provider: ProviderModelMapping) => provider.test === "only",
+			);
+		}
+		return true;
+	})
 	.flatMap((model) => {
 		const testCases = [];
 
-		for (const provider of model.providers) {
+		for (const provider of model.providers as ProviderModelMapping[]) {
+			// Skip providers marked with test: "skip"
+			if (provider.test === "skip") {
+				continue;
+			}
+
+			// If we have any "only" providers, skip those not marked as "only"
+			if (hasOnlyModels && provider.test !== "only") {
+				continue;
+			}
+
 			testCases.push({
 				model: `${provider.providerId}/${model.model}`,
 				provider,
@@ -60,6 +123,10 @@ const providerModels = models
 		return testCases;
 	});
 
+// Log the number of test models after filtering
+console.log(`Testing ${testModels.length} model configurations`);
+console.log(`Testing ${providerModels.length} provider model configurations`);
+
 const streamingModels = testModels.filter((m) =>
 	m.providers.some((p: any) => {
 		// Check model-level streaming first, then fall back to provider-level
@@ -167,7 +234,9 @@ describe("e2e tests with real provider keys", () => {
 		const logs = await waitForLogs(1);
 		expect(logs.length).toBeGreaterThan(0);
 
-		console.log("logs", JSON.stringify(logs, null, 2));
+		if (fullMode) {
+			console.log("logs", JSON.stringify(logs, null, 2));
+		}
 
 		const log = logs[0];
 		expect(log.usedProvider).toBeTruthy();
@@ -208,7 +277,9 @@ describe("e2e tests with real provider keys", () => {
 			});
 
 			const json = await res.json();
-			console.log("response:", JSON.stringify(json, null, 2));
+			if (fullMode) {
+				console.log("response:", JSON.stringify(json, null, 2));
+			}
 
 			expect(res.status).toBe(200);
 			validateResponse(json);
@@ -268,7 +339,9 @@ describe("e2e tests with real provider keys", () => {
 			expect(res.headers.get("content-type")).toContain("text/event-stream");
 
 			const streamResult = await readAll(res.body);
-			console.log("streamResult", JSON.stringify(streamResult, null, 2));
+			if (fullMode) {
+				console.log("streamResult", JSON.stringify(streamResult, null, 2));
+			}
 
 			expect(streamResult.hasValidSSE).toBe(true);
 			expect(streamResult.eventCount).toBeGreaterThan(0);
@@ -357,7 +430,9 @@ describe("e2e tests with real provider keys", () => {
 			});
 
 			const json = await res.json();
-			console.log("reasoning response:", JSON.stringify(json, null, 2));
+			if (fullMode) {
+				console.log("reasoning response:", JSON.stringify(json, null, 2));
+			}
 
 			expect(res.status).toBe(200);
 			validateResponse(json);
@@ -417,7 +492,9 @@ describe("e2e tests with real provider keys", () => {
 			});
 
 			const json = await res.json();
-			console.log("json", JSON.stringify(json, null, 2));
+			if (fullMode) {
+				console.log("json", JSON.stringify(json, null, 2));
+			}
 			expect(res.status).toBe(200);
 			expect(json).toHaveProperty("choices.[0].message.content");
 
@@ -472,7 +549,9 @@ describe("e2e tests with real provider keys", () => {
 				});
 
 				const json = await res.json();
-				console.log("response:", JSON.stringify(json, null, 2));
+				if (fullMode) {
+					console.log("response:", JSON.stringify(json, null, 2));
+				}
 
 				expect(res.status).toBe(200);
 				validateResponse(json);
---FILE---
@@ -163,6 +163,89 @@ describe("test", () => {
 		expect(json.message).toContain("does not support reasoning");
 	});
 
+	test("Max tokens validation error when exceeding model limit", async () => {
+		await db.insert(tables.apiKey).values({
+			id: "token-id",
+			token: "real-token",
+			projectId: "project-id",
+			description: "Test API Key",
+		});
+
+		// Create provider key for OpenAI with mock server URL as baseUrl
+		await db.insert(tables.providerKey).values({
+			id: "provider-key-id",
+			token: "sk-test-key",
+			provider: "openai",
+			organizationId: "org-id",
+			baseUrl: mockServerUrl,
+		});
+
+		const res = await app.request("/v1/chat/completions", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				Authorization: `Bearer real-token`,
+			},
+			body: JSON.stringify({
+				model: "openai/gpt-4",
+				messages: [
+					{
+						role: "user",
+						content: "Hello",
+					},
+				],
+				max_tokens: 10000, // This exceeds gpt-4's maxOutput of 8192
+			}),
+		});
+
+		expect(res.status).toBe(400);
+
+		const json = await res.json();
+		expect(json.message).toContain("exceeds the maximum output tokens allowed");
+		expect(json.message).toContain("10000");
+		expect(json.message).toContain("8192");
+	});
+
+	test("Max tokens validation allows valid token count", async () => {
+		await db.insert(tables.apiKey).values({
+			id: "token-id",
+			token: "real-token",
+			projectId: "project-id",
+			description: "Test API Key",
+		});
+
+		// Create provider key for OpenAI with mock server URL as baseUrl
+		await db.insert(tables.providerKey).values({
+			id: "provider-key-id",
+			token: "sk-test-key",
+			provider: "openai",
+			organizationId: "org-id",
+			baseUrl: mockServerUrl,
+		});
+
+		const res = await app.request("/v1/chat/completions", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				Authorization: `Bearer real-token`,
+			},
+			body: JSON.stringify({
+				model: "openai/gpt-4",
+				messages: [
+					{
+						role: "user",
+						content: "Hello",
+					},
+				],
+				max_tokens: 4000, // This is within gpt-4's maxOutput of 8192
+			}),
+		});
+
+		expect(res.status).toBe(200);
+		const json = await res.json();
+		expect(json).toHaveProperty("choices.[0].message.content");
+	});
+
 	test("Error when requesting provider-specific model name without prefix", async () => {
 		// Create a fake model name that would be a provider-specific model name
 		const res = await app.request("/v1/chat/completions", {
---FILE---
@@ -158,6 +158,7 @@ function parseProviderResponse(usedProvider: Provider, json: any) {
 		case "together.ai":
 		case "groq":
 		case "deepseek":
+		case "perplexity":
 			content = json.choices?.[0]?.message?.content || null;
 			finishReason = json.choices?.[0]?.finish_reason || null;
 			promptTokens = json.usage?.prompt_tokens || null;
@@ -301,6 +302,7 @@ function extractContentFromProvider(data: any, provider: Provider): string {
 		case "together.ai":
 		case "groq":
 		case "deepseek":
+		case "perplexity":
 			return data.choices?.[0]?.delta?.content || "";
 		default: // OpenAI format
 			return data.choices?.[0]?.delta?.content || "";
@@ -338,6 +340,7 @@ function extractTokenUsage(data: any, provider: Provider) {
 		case "together.ai":
 		case "groq":
 		case "deepseek":
+		case "perplexity":
 			if (data.usage) {
 				promptTokens = data.usage.prompt_tokens || null;
 				completionTokens = data.usage.completion_tokens || null;
@@ -1377,6 +1380,7 @@ chat.openapi(completions, async (c) => {
 				errorDetails: null,
 				inputCost: 0,
 				outputCost: 0,
+				requestCost: 0,
 				cost: 0,
 				estimatedCost: false,
 				cached: true,
@@ -1386,6 +1390,26 @@ chat.openapi(completions, async (c) => {
 		}
 	}
 
+	// Validate max_tokens against model's maxOutput limit
+	if (max_tokens !== undefined && finalModelInfo) {
+		// Find the provider mapping for the used provider
+		const providerMapping = finalModelInfo.providers.find(
+			(p) => p.providerId === usedProvider && p.modelName === usedModel,
+		);
+
+		if (
+			providerMapping &&
+			"maxOutput" in providerMapping &&
+			providerMapping.maxOutput !== undefined
+		) {
+			if (max_tokens > providerMapping.maxOutput) {
+				throw new HTTPException(400, {
+					message: `The requested max_tokens (${max_tokens}) exceeds the maximum output tokens allowed for model ${usedModel} (${providerMapping.maxOutput})`,
+				});
+			}
+		}
+	}
+
 	// Check if streaming is requested and if the model/provider combination supports it
 	if (stream) {
 		if (!getModelStreamingSupport(baseModelName, usedProvider)) {
@@ -1484,6 +1508,7 @@ chat.openapi(completions, async (c) => {
 						streamed: true,
 						canceled: true,
 						errorDetails: null,
+						requestCost: null,
 						cached: false,
 					});
 
@@ -1564,6 +1589,7 @@ chat.openapi(completions, async (c) => {
 						statusText: res.statusText,
 						responseText: errorResponseText,
 					},
+					requestCost: null,
 					cached: false,
 				});
 
@@ -1889,6 +1915,7 @@ chat.openapi(completions, async (c) => {
 											case "together.ai":
 											case "groq":
 											case "deepseek":
+											case "perplexity":
 												if (data.choices && data.choices[0]?.finish_reason) {
 													finishReason = data.choices[0].finish_reason;
 												}
@@ -2105,6 +2132,7 @@ chat.openapi(completions, async (c) => {
 					canceled: canceled,
 					inputCost: costs.inputCost,
 					outputCost: costs.outputCost,
+					requestCost: costs.requestCost,
 					cost: costs.totalCost,
 					estimatedCost: costs.estimatedCost,
 					cached: false,
@@ -2183,6 +2211,7 @@ chat.openapi(completions, async (c) => {
 			streamed: false,
 			canceled: true,
 			errorDetails: null,
+			requestCost: null,
 			estimatedCost: false,
 			cached: false,
 		});
@@ -2242,6 +2271,7 @@ chat.openapi(completions, async (c) => {
 				statusText: res.statusText,
 				responseText: errorResponseText,
 			},
+			requestCost: null,
 			estimatedCost: false,
 			cached: false,
 		});
@@ -2341,6 +2371,7 @@ chat.openapi(completions, async (c) => {
 		errorDetails: null,
 		inputCost: costs.inputCost,
 		outputCost: costs.outputCost,
+		requestCost: costs.requestCost,
 		cost: costs.totalCost,
 		estimatedCost: costs.estimatedCost,
 		cached: false,
---FILE---
@@ -39,6 +39,7 @@ export function calculateCosts(
 		return {
 			inputCost: null,
 			outputCost: null,
+			requestCost: null,
 			totalCost: null,
 			promptTokens,
 			completionTokens,
@@ -95,6 +96,7 @@ export function calculateCosts(
 		return {
 			inputCost: null,
 			outputCost: null,
+			requestCost: null,
 			totalCost: null,
 			promptTokens: calculatedPromptTokens,
 			completionTokens: calculatedCompletionTokens,
@@ -111,6 +113,7 @@ export function calculateCosts(
 		return {
 			inputCost: null,
 			outputCost: null,
+			requestCost: null,
 			totalCost: null,
 			promptTokens: calculatedPromptTokens,
 			completionTokens: calculatedCompletionTokens,
@@ -120,14 +123,17 @@ export function calculateCosts(
 
 	const inputPrice = providerInfo.inputPrice || 0;
 	const outputPrice = providerInfo.outputPrice || 0;
+	const requestPrice = providerInfo.requestPrice || 0;
 
 	const inputCost = calculatedPromptTokens * inputPrice;
 	const outputCost = calculatedCompletionTokens * outputPrice;
-	const totalCost = inputCost + outputCost;
+	const requestCost = requestPrice;
+	const totalCost = inputCost + outputCost + requestCost;
 
 	return {
 		inputCost,
 		outputCost,
+		requestCost,
 		totalCost,
 		promptTokens: calculatedPromptTokens,
 		completionTokens: calculatedCompletionTokens,
---FILE---
@@ -14,6 +14,7 @@ export const providerEnvVarMap: Record<Provider, string> = {
 	xai: "X_AI_API_KEY",
 	groq: "GROQ_API_KEY",
 	deepseek: "DEEPSEEK_API_KEY",
+	perplexity: "PERPLEXITY_API_KEY",
 };
 
 export function getProviderEnvVar(
---FILE---
@@ -45,7 +45,7 @@
 		"@stripe/stripe-js": "7.4.0",
 		"@tanstack/react-query": "^5.74.7",
 		"@tanstack/react-router": "^1.117.1",
-		"@tanstack/react-router-with-query": "^1.117.1",
+		"@tanstack/react-router-with-query": "^1.123.2",
 		"@tanstack/react-start": "^1.118.0",
 		"@tanstack/react-table": "^8.21.2",
 		"@tanstack/router-core": "1.120.3",
---FILE---
@@ -0,0 +1,6 @@
+<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
+  <circle cx="12" cy="12" r="10" fill="#FF6B00" stroke="none"/>
+  <path d="M8 8h8v8H8z" fill="white" stroke="none"/>
+  <path d="M9 9h6v6H9z" fill="#FF6B00" stroke="none"/>
+  <path d="M10 10h4v4h-4z" fill="white" stroke="none"/>
+</svg>
\ No newline at end of file
---FILE---
@@ -0,0 +1,5 @@
+<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
+  <circle cx="12" cy="12" r="10" fill="#20B2AA" stroke="none"/>
+  <path d="M9 9h6v6H9z" fill="white" stroke="none"/>
+  <path d="M10 10h4v4h-4z" fill="#20B2AA" stroke="none"/>
+</svg>
\ No newline at end of file
---FILE---
@@ -223,6 +223,10 @@ export function LogCard({ log }: { log: Log }) {
 								<div>
 									{log.outputCost ? `$${log.outputCost.toFixed(6)}` : "?"}
 								</div>
+								<div className="text-muted-foreground">Request Cost</div>
+								<div>
+									{log.requestCost ? `$${log.requestCost.toFixed(6)}` : "?"}
+								</div>
 								<div className="text-muted-foreground">Total Cost</div>
 								<div className="font-medium">
 									{log.cost ? `$${log.cost.toFixed(6)}` : "?"}
@@ -239,9 +243,9 @@ export function LogCard({ log }: { log: Log }) {
 								<div className="text-muted-foreground">API Key ID</div>
 								<div className="font-mono text-xs">{log.apiKeyId}</div>
 								<div className="text-muted-foreground">Mode</div>
-								<div>{log.mode || "api-keys"}</div>
+								<div>{log.mode || "?"}</div>
 								<div className="text-muted-foreground">Used Mode</div>
-								<div>{log.mode || "api-keys"}</div>
+								<div>{log.usedMode || "?"}</div>
 							</div>
 						</div>
 					</div>
---FILE---
@@ -52,6 +52,7 @@ interface ProviderModel {
 	providerName: string;
 	inputPrice?: number;
 	outputPrice?: number;
+	requestPrice?: number;
 	contextSize?: number;
 }
 
@@ -79,6 +80,7 @@ const groupedProviders = modelDefinitions.reduce<
 			providerName: provider.name,
 			inputPrice: map.inputPrice,
 			outputPrice: map.outputPrice,
+			requestPrice: map.requestPrice,
 			contextSize: map.contextSize,
 		});
 	});
@@ -255,12 +257,16 @@ export const ModelsSupported = ({ isDashboard }: { isDashboard?: boolean }) => {
 													</p>
 												)}
 												{(model.inputPrice !== undefined ||
-													model.outputPrice !== undefined) && (
+													model.outputPrice !== undefined ||
+													model.requestPrice !== undefined) && (
 													<p className="text-xs text-muted-foreground">
 														{model.inputPrice !== undefined &&
 															`$${(model.inputPrice * 1e6).toFixed(2)} in`}
 														{model.outputPrice !== undefined &&
 															` / $${(model.outputPrice * 1e6).toFixed(2)} out`}
+														{model.requestPrice !== undefined &&
+															model.requestPrice !== 0 &&
+															` / $${(model.requestPrice * 1000).toFixed(2)} per 1K req`}
 													</p>
 												)}
 											</CardContent>
---FILE---
@@ -43,6 +43,12 @@ export function ModelsList() {
 										Image: ${provider.imageInputPrice.toFixed(5)} / input
 									</div>
 								)}
+								{provider.requestPrice !== undefined && (
+									<div>
+										Request: ${(provider.requestPrice * 1000).toFixed(2)} / 1K
+										requests
+									</div>
+								)}
 							</div>
 						))}
 					</div>
---FILE---
@@ -24,6 +24,7 @@ interface LocalModel {
 		inputPrice?: number;
 		outputPrice?: number;
 		imageInputPrice?: number;
+		requestPrice?: number;
 		contextSize?: number;
 		providerInfo?: {
 			id: string;
@@ -123,6 +124,13 @@ export function ModelSelector({
 											tokens
 										</div>
 									)}
+								{model.providers[0]?.requestPrice !== null &&
+									model.providers[0]?.requestPrice !== undefined && (
+										<div>
+											${(model.providers[0].requestPrice * 1000).toFixed(2)}/1K
+											requests
+										</div>
+									)}
 								<div className="flex gap-1 mt-1">
 									{model.jsonOutput && (
 										<Badge variant="secondary" className="text-xs px-1 py-0">
---FILE---
@@ -1,5 +1,6 @@
 import anthropicLogo from "@/assets/models/anthropic.svg?react";
 import CloudRiftLogo from "@/assets/models/cloudrift.svg?react";
+import DeepSeekLogo from "@/assets/models/deepseek.svg?react";
 import GoogleStudioAiLogo from "@/assets/models/google-studio-ai.svg?react";
 import GoogleVertexLogo from "@/assets/models/google-vertex-ai.svg?react";
 import GroqLogo from "@/assets/models/groq.svg?react";
@@ -8,6 +9,7 @@ import KlusterLogo from "@/assets/models/kluster-ai.svg?react";
 import LLMGatewayLogo from "@/assets/models/llmgateway.svg?react";
 import MistralLogo from "@/assets/models/mistral.svg?react";
 import OpenAiLogo from "@/assets/models/openai.svg?react";
+import PerplexityLogo from "@/assets/models/perplexity.svg?react";
 import TogetherAiLogo from "@/assets/models/together-ai.svg?react";
 import XaiLogo from "@/assets/models/xai.svg?react";
 
@@ -29,4 +31,6 @@ export const providerLogoComponents: Partial<
 	mistral: MistralLogo,
 	groq: GroqLogo,
 	xai: XaiLogo,
+	deepseek: DeepSeekLogo,
+	perplexity: PerplexityLogo,
 };
---FILE---
@@ -455,6 +455,7 @@ export interface paths {
 								cost: number | null;
 								inputCost: number | null;
 								outputCost: number | null;
+								requestCost: number | null;
 								estimatedCost: boolean | null;
 								canceled: boolean | null;
 								streamed: boolean | null;
@@ -521,6 +522,7 @@ export interface paths {
 								cost: number;
 								inputCost: number;
 								outputCost: number;
+								requestCost: number;
 								errorCount: number;
 								errorRate: number;
 								cacheCount: number;
---FILE---
@@ -1,6 +1,6 @@
 export const API_URL = import.meta.env.VITE_API_URL || "http://localhost:4002";
 export const GITHUB_URL =
-	import.meta.env.GITHUB_URL || "https://github.com/theopenco/llmgateway";
+	import.meta.env.VITE_GITHUB_URL || "https://github.com/theopenco/llmgateway";
 export const DOCS_URL =
 	import.meta.env.VITE_DOCS_URL || "http://localhost:3005";
 export const POSTHOG_KEY = import.meta.env.VITE_POSTHOG_KEY;
---FILE---
@@ -84,6 +84,8 @@ export default function Dashboard() {
 		activityData.reduce((sum, day) => sum + day.inputCost, 0) || 0;
 	const totalOutputCost =
 		activityData.reduce((sum, day) => sum + day.outputCost, 0) || 0;
+	const totalRequestCost =
+		activityData.reduce((sum, day) => sum + day.requestCost, 0) || 0;
 
 	// Format tokens for display (k for thousands, M for millions)
 	const formatTokens = (tokens: number) => {
@@ -221,6 +223,12 @@ export default function Dashboard() {
 											<span>${totalInputCost.toFixed(2)} input</span>
 											&nbsp;+&nbsp;
 											<span>${totalOutputCost.toFixed(2)} output</span>
+											{totalRequestCost > 0 && (
+												<>
+													&nbsp;+&nbsp;
+													<span>${totalRequestCost.toFixed(2)} requests</span>
+												</>
+											)}
 										</p>
 									</>
 								)}
---FILE---
@@ -105,6 +105,7 @@ function ProviderPage() {
 				contextSize: providerModel.contextSize,
 				inputPrice: providerModel.inputPrice,
 				outputPrice: providerModel.outputPrice,
+				requestPrice: providerModel.requestPrice,
 				status: "active",
 			};
 		});
---FILE---
@@ -80,7 +80,7 @@ export const auth: ReturnType<typeof betterAuth> = betterAuth({
 					await db.insert(tables.project).values({
 						name: "Default Project",
 						organizationId: organization.id,
-						mode: process.env.HOSTED === "true" ? "credits" : "api-keys",
+						mode: process.env.HOSTED === "true" ? "credits" : "hybrid",
 					});
 				}
 			}
---FILE---
@@ -1,8 +0,0 @@
-CREATE TABLE "installation" (
-	"id" text PRIMARY KEY NOT NULL,
-	"created_at" timestamp DEFAULT now() NOT NULL,
-	"updated_at" timestamp DEFAULT now() NOT NULL,
-	"uuid" text NOT NULL,
-	"type" text NOT NULL,
-	CONSTRAINT "installation_uuid_unique" UNIQUE("uuid")
-);
---FILE---
@@ -0,0 +1 @@
+ALTER TABLE "log" ADD COLUMN "request_cost" real;
\ No newline at end of file
---FILE---
@@ -1,5 +1,5 @@
 {
-  "id": "67ed72aa-8e9c-4ac0-b7da-69b2da0e0c4c",
+  "id": "47370bc3-28ab-427e-8f8d-94bcd8813d9c",
   "prevId": "19b84b26-7aa0-42fc-998d-fc3e6397ada4",
   "version": "7",
   "dialect": "postgresql",
@@ -263,59 +263,6 @@
       "checkConstraints": {},
       "isRLSEnabled": false
     },
-    "public.installation": {
-      "name": "installation",
-      "schema": "",
-      "columns": {
-        "id": {
-          "name": "id",
-          "type": "text",
-          "primaryKey": true,
-          "notNull": true
-        },
-        "created_at": {
-          "name": "created_at",
-          "type": "timestamp",
-          "primaryKey": false,
-          "notNull": true,
-          "default": "now()"
-        },
-        "updated_at": {
-          "name": "updated_at",
-          "type": "timestamp",
-          "primaryKey": false,
-          "notNull": true,
-          "default": "now()"
-        },
-        "uuid": {
-          "name": "uuid",
-          "type": "text",
-          "primaryKey": false,
-          "notNull": true
-        },
-        "type": {
-          "name": "type",
-          "type": "text",
-          "primaryKey": false,
-          "notNull": true
-        }
-      },
-      "indexes": {},
-      "foreignKeys": {},
-      "compositePrimaryKeys": {},
-      "uniqueConstraints": {
-        "installation_uuid_unique": {
-          "name": "installation_uuid_unique",
-          "nullsNotDistinct": false,
-          "columns": [
-            "uuid"
-          ]
-        }
-      },
-      "policies": {},
-      "checkConstraints": {},
-      "isRLSEnabled": false
-    },
     "public.lock": {
       "name": "lock",
       "schema": "",
@@ -556,6 +503,12 @@
           "primaryKey": false,
           "notNull": false
         },
+        "request_cost": {
+          "name": "request_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
         "estimated_cost": {
           "name": "estimated_cost",
           "type": "boolean",
---FILE---
@@ -152,8 +152,8 @@
     {
       "idx": 21,
       "version": "7",
-      "when": 1751320850395,
-      "tag": "1751320850_grey_apocalypse",
+      "when": 1751410137665,
+      "tag": "1751410137_nice_micromacro",
       "breakpoints": true
     }
   ]
---FILE---
@@ -271,6 +271,7 @@ export const log = pgTable("log", {
 	cost: real(),
 	inputCost: real(),
 	outputCost: real(),
+	requestCost: real(),
 	estimatedCost: boolean().default(false),
 	canceled: boolean().default(false),
 	streamed: boolean().default(false),
---FILE---
@@ -1,3 +1,13 @@
+import { anthropicModels } from "./models/anthropic";
+import { deepseekModels } from "./models/deepseek";
+import { googleModels } from "./models/google";
+import { llmgatewayModels } from "./models/llmgateway";
+import { metaModels } from "./models/meta";
+import { mistralModels } from "./models/mistral";
+import { openaiModels } from "./models/openai";
+import { perplexityModels } from "./models/perplexity";
+import { xaiModels } from "./models/xai";
+
 import type { providers } from "./providers";
 
 export type Provider = (typeof providers)[number]["id"];
@@ -19,10 +29,18 @@ export interface ProviderModelMapping {
 	 * Price per image input in USD
 	 */
 	imageInputPrice?: number;
+	/**
+	 * Price per request in USD
+	 */
+	requestPrice?: number;
 	/**
 	 * Maximum context window size in tokens
 	 */
 	contextSize?: number;
+	/**
+	 * Maximum output size in tokens
+	 */
+	maxOutput?: number;
 	/**
 	 * Whether this specific model supports streaming for this provider
 	 */
@@ -35,6 +53,10 @@ export interface ProviderModelMapping {
 	 * Whether this model supports reasoning mode
 	 */
 	reasoning?: boolean;
+	/**
+	 * Test skip/only functionality
+	 */
+	test?: "skip" | "only";
 }
 
 export interface ModelDefinition {
@@ -54,946 +76,14 @@ export interface ModelDefinition {
 	deactivatedAt?: Date;
 }
 
-export let models = [
-	{
-		model: "custom", // custom provider which expects base URL to be set
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "llmgateway",
-				modelName: "custom",
-				inputPrice: undefined,
-				outputPrice: undefined,
-				contextSize: undefined,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "auto", // native automatic routing
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "llmgateway",
-				modelName: "auto",
-				inputPrice: undefined,
-				outputPrice: undefined,
-				contextSize: undefined,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gpt-4o-mini",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4o-mini",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.6 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "gpt-4",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4",
-				inputPrice: 30.0 / 1e6,
-				outputPrice: 60.0 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: false,
-	},
-	{
-		model: "gpt-4o",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4o",
-				inputPrice: 2.5 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				imageInputPrice: 0.00553,
-				contextSize: 128000,
-				streaming: true,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "gpt-3.5-turbo",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-3.5-turbo",
-				inputPrice: 0.5 / 1e6,
-				outputPrice: 1.5 / 1e6,
-				contextSize: 16385,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "gpt-4.1",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4.1",
-				inputPrice: 2.0 / 1e6,
-				outputPrice: 8.0 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "o1",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "o1",
-				inputPrice: 15.0 / 1e6,
-				outputPrice: 60.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: true,
-				reasoning: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	// TODO this model does not support the system role in the messages array (jeez openai)
-	// {
-	// 	model: "o1-mini",
-	// 	deprecatedAt: undefined,
-	// 	deactivatedAt: undefined,
-	// 	providers: [
-	// 		{
-	// 			providerId: "openai",
-	// 			modelName: "o1-mini",
-	// 			inputPrice: 1.1 / 1e6,
-	// 			outputPrice: 4.4 / 1e6,
-	// 			contextSize: 128000,
-	// 			streaming: true,
-	// 			reasoning: true,
-	// 		},
-	// 	],
-	// 	jsonOutput: true,
-	// },
-	{
-		model: "gpt-4.1-mini",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4.1-mini",
-				inputPrice: 0.4 / 1e6,
-				outputPrice: 1.6 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "gpt-4.1-nano",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4.1-nano",
-				inputPrice: 0.1 / 1e6,
-				outputPrice: 0.4 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "o3",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "o3",
-				inputPrice: 2 / 1e6,
-				outputPrice: 8 / 1e6,
-				contextSize: 200000,
-				streaming: false,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "o3-mini",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "o3-mini",
-				inputPrice: 1.1 / 1e6,
-				outputPrice: 4.4 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "claude-3-7-sonnet-20250219",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-3-7-sonnet-20250219",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-				reasoning: true,
-			},
-		],
-	},
-	{
-		model: "claude-3-5-sonnet-20241022",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-3-5-sonnet-20241022",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemini-2.0-flash",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.0-flash",
-				inputPrice: 0.1 / 1e6,
-				outputPrice: 0.4 / 1e6,
-				contextSize: 1000000,
-				streaming: false,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gpt-4-turbo",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "openai",
-				modelName: "gpt-4-turbo",
-				inputPrice: 10.0 / 1e6,
-				outputPrice: 30.0 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: true,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "claude-2.1",
-		deprecatedAt: new Date("2025-06-15T00:00:00Z"),
-		deactivatedAt: new Date("2025-07-21T16:00:00Z"),
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-2.1",
-				inputPrice: 8.0 / 1e6,
-				outputPrice: 24.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "llama-3.1-8b-instruct",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "inference.net",
-				modelName: "meta-llama/llama-3.1-8b-instruct/fp-8",
-				inputPrice: 0.07 / 1e6,
-				outputPrice: 0.33 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-			{
-				providerId: "kluster.ai",
-				modelName: "klusterai/Meta-Llama-3.1-8B-Instruct-Turbo",
-				inputPrice: 0.07 / 1e6,
-				outputPrice: 0.33 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-			{
-				providerId: "together.ai",
-				modelName: "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
-				inputPrice: 0.88 / 1e6,
-				outputPrice: 0.88 / 1e6,
-				contextSize: 128000,
-				streaming: false,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "llama-3.1-70b-instruct",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "inference.net",
-				modelName: "meta-llama/llama-3.1-70b-instruct/fp-16",
-				inputPrice: 0.07 / 1e6,
-				outputPrice: 0.33 / 1e6,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "claude-3-7-sonnet",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-3-7-sonnet-latest",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "claude-sonnet-4-20250514",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-sonnet-4-20250514",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "claude-opus-4-20250514",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-opus-4-20250514",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "claude-3-5-sonnet",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "anthropic",
-				modelName: "claude-3-5-sonnet-latest",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 200000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-pro",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-pro",
-				inputPrice: 1.25 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-pro-preview-05-06",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-pro-preview-05-06",
-				inputPrice: 1.25 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-pro-preview-06-05",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-pro-preview-06-05",
-				inputPrice: 1.25 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-flash-preview-04-17",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-flash-preview-04-17",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.6 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-flash-preview-05-20",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-flash-preview-05-20",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.6 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-flash",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-flash",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.6 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-2.5-flash-preview-04-17-thinking",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.5-flash-preview-04-17-thinking",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.6 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: true,
-			},
-		],
-	},
-	{
-		model: "gemini-1.5-pro",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-1.5-pro",
-				inputPrice: 0.0375 / 1e6,
-				outputPrice: 0.15 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemini-1.5-flash",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-1.5-flash",
-				inputPrice: 0.0375 / 1e6,
-				outputPrice: 0.15 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemini-1.5-flash-8b",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-1.5-flash-8b",
-				inputPrice: 0.0375 / 1e6,
-				outputPrice: 0.15 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemini-2.0-flash-lite",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemini-2.0-flash-lite",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemma-3n-e2b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemma-3n-e2b-it",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemma-3n-e4b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemma-3n-e4b-it",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemma-3-1b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemma-3-1b-it",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemma-3-4b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemma-3-4b-it",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				reasoning: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "gemma-3-12b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "google-ai-studio",
-				modelName: "gemma-3-12b-it",
-				inputPrice: 0.075 / 1e6,
-				outputPrice: 0.3 / 1e6,
-				contextSize: 1000000,
-				streaming: true,
-				reasoning: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "deepseek-v3",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "cloudrift",
-				modelName: "deepseek-ai/DeepSeek-V3",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.4 / 1e6,
-				contextSize: 163840,
-				streaming: true,
-				vision: false,
-			},
-			{
-				providerId: "deepseek",
-				modelName: "deepseek-chat",
-				inputPrice: 0.27 / 1e6,
-				outputPrice: 1.1 / 1e6,
-				contextSize: 64000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: false,
-	},
-	{
-		model: "deepseek-r1",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "cloudrift",
-				modelName: "deepseek-ai/DeepSeek-R1",
-				inputPrice: 0.15 / 1e6,
-				outputPrice: 0.4 / 1e6,
-				contextSize: 163840,
-				streaming: true,
-				vision: false,
-			},
-			{
-				providerId: "deepseek",
-				modelName: "deepseek-reasoner",
-				inputPrice: 0.55 / 1e6,
-				outputPrice: 2.19 / 1e6,
-				contextSize: 64000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: false,
-	},
-	{
-		model: "deepseek-r1-0528",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "cloudrift",
-				modelName: "deepseek-ai/DeepSeek-R1-0528",
-				inputPrice: 0.25 / 1e6,
-				outputPrice: 1 / 1e6,
-				contextSize: 32770,
-				streaming: true,
-				vision: false,
-			},
-			{
-				providerId: "deepseek",
-				modelName: "deepseek-reasoner",
-				inputPrice: 0.55 / 1e6,
-				outputPrice: 2.19 / 1e6,
-				contextSize: 64000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: false,
-	},
-	{
-		model: "llama-4-maverick-17b-128e-instruct",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "cloudrift",
-				modelName: "meta-llama/Llama-4-Maverick-17B-128E-Instruct",
-				inputPrice: 0.1 / 1e6,
-				outputPrice: 0.35 / 1e6,
-				contextSize: 1_050_000,
-				streaming: true,
-				vision: false,
-			},
-		],
-	},
-	{
-		model: "mistral-large-latest",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "mistral",
-				modelName: "mistral-large-latest",
-				inputPrice: 0.000004,
-				outputPrice: 0.000012,
-				contextSize: 128000,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: false,
-	},
-	{
-		model: "grok-3",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-3",
-				inputPrice: 3.0 / 1e6,
-				outputPrice: 15.0 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "grok-3-mini",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-3-mini",
-				inputPrice: 0.3 / 1e6,
-				outputPrice: 0.5 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "grok-3-fast",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-3-fast",
-				inputPrice: 5.0 / 1e6,
-				outputPrice: 25.0 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "grok-3-mini-fast",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-3-mini-fast",
-				inputPrice: 0.6 / 1e6,
-				outputPrice: 4.0 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "grok-2-1212",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-2-1212",
-				inputPrice: 2.0 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "grok-2-vision-1212",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "xai",
-				modelName: "grok-2-vision-1212",
-				inputPrice: 2.0 / 1e6,
-				outputPrice: 10.0 / 1e6,
-				imageInputPrice: 2.0 / 1e6,
-				contextSize: 32768,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "deepseek-r1-distill-llama-70b",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "groq",
-				modelName: "deepseek-r1-distill-llama-70b",
-				inputPrice: 0.75 / 1e6,
-				outputPrice: 0.99 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "gemma2-9b-it",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "groq",
-				modelName: "gemma2-9b-it",
-				inputPrice: 0.2 / 1e6,
-				outputPrice: 0.2 / 1e6,
-				contextSize: 8129,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
-	{
-		model: "llama-guard-4-12b",
-		deprecatedAt: undefined,
-		deactivatedAt: undefined,
-		providers: [
-			{
-				providerId: "groq",
-				modelName: "meta-llama/llama-guard-4-12b",
-				inputPrice: 0.2 / 1e6,
-				outputPrice: 0.2 / 1e6,
-				contextSize: 131072,
-				streaming: true,
-				vision: false,
-			},
-		],
-		jsonOutput: true,
-	},
+export const models = [
+	...llmgatewayModels,
+	...openaiModels,
+	...anthropicModels,
+	...googleModels,
+	...perplexityModels,
+	...xaiModels,
+	...metaModels,
+	...deepseekModels,
+	...mistralModels,
 ] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,131 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const anthropicModels = [
+	{
+		model: "claude-3-7-sonnet",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-3-7-sonnet-latest",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: 8192,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "claude-3-7-sonnet-20250219",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-3-7-sonnet-20250219",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: 8192,
+				streaming: true,
+				vision: false,
+				reasoning: true,
+			},
+		],
+	},
+	{
+		model: "claude-3-5-sonnet-20241022",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-3-5-sonnet-20241022",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: 8192,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "claude-2.1",
+		deprecatedAt: new Date("2025-06-15T00:00:00Z"),
+		deactivatedAt: new Date("2025-07-21T16:00:00Z"),
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-2.1",
+				inputPrice: 8.0 / 1e6,
+				outputPrice: 24.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "claude-sonnet-4-20250514",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-sonnet-4-20250514",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "claude-opus-4-20250514",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-opus-4-20250514",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "claude-3-5-sonnet",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "anthropic",
+				modelName: "claude-3-5-sonnet-latest",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,113 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const deepseekModels = [
+	{
+		model: "deepseek-v3",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "cloudrift",
+				modelName: "deepseek-ai/DeepSeek-V3",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.4 / 1e6,
+				requestPrice: 0,
+				contextSize: 163840,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+			{
+				providerId: "deepseek",
+				modelName: "deepseek-chat",
+				inputPrice: 0.27 / 1e6,
+				outputPrice: 1.1 / 1e6,
+				requestPrice: 0,
+				contextSize: 64000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "deepseek-r1",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "cloudrift",
+				modelName: "deepseek-ai/DeepSeek-R1",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.4 / 1e6,
+				requestPrice: 0,
+				contextSize: 163840,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+			{
+				providerId: "deepseek",
+				modelName: "deepseek-reasoner",
+				inputPrice: 0.55 / 1e6,
+				outputPrice: 2.19 / 1e6,
+				requestPrice: 0,
+				contextSize: 64000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "deepseek-r1-0528",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "cloudrift",
+				modelName: "deepseek-ai/DeepSeek-R1-0528",
+				inputPrice: 0.25 / 1e6,
+				outputPrice: 1 / 1e6,
+				requestPrice: 0,
+				contextSize: 32770,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+			{
+				providerId: "deepseek",
+				modelName: "deepseek-reasoner",
+				inputPrice: 0.55 / 1e6,
+				outputPrice: 2.19 / 1e6,
+				requestPrice: 0,
+				contextSize: 64000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "deepseek-r1-distill-llama-70b",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "groq",
+				modelName: "deepseek-r1-distill-llama-70b",
+				inputPrice: 0.75 / 1e6,
+				outputPrice: 0.99 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,331 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const googleModels = [
+	{
+		model: "gemini-2.5-pro",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-pro",
+				inputPrice: 1.25 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-pro-preview-05-06",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-pro-preview-05-06",
+				inputPrice: 1.25 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-pro-preview-06-05",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-pro-preview-06-05",
+				inputPrice: 1.25 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-flash-preview-04-17",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-flash-preview-04-17",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-flash-preview-05-20",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-flash-preview-05-20",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-flash",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-flash",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-2.5-flash-preview-04-17-thinking",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.5-flash-preview-04-17-thinking",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+	},
+	{
+		model: "gemini-1.5-pro",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-1.5-pro",
+				inputPrice: 0.0375 / 1e6,
+				outputPrice: 0.15 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemini-1.5-flash",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-1.5-flash",
+				inputPrice: 0.0375 / 1e6,
+				outputPrice: 0.15 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemini-1.5-flash-8b",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-1.5-flash-8b",
+				inputPrice: 0.0375 / 1e6,
+				outputPrice: 0.15 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemini-2.0-flash-lite",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.0-flash-lite",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemini-2.0-flash",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemini-2.0-flash",
+				inputPrice: 0.1 / 1e6,
+				outputPrice: 0.4 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma-3n-e2b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemma-3n-e2b-it",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma-3n-e4b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemma-3n-e4b-it",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma-3-1b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemma-3-1b-it",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma-3-4b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemma-3-4b-it",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				reasoning: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma-3-12b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "google-ai-studio",
+				modelName: "gemma-3-12b-it",
+				inputPrice: 0.075 / 1e6,
+				outputPrice: 0.3 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				reasoning: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "gemma2-9b-it",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "groq",
+				modelName: "gemma2-9b-it",
+				inputPrice: 0.2 / 1e6,
+				outputPrice: 0.2 / 1e6,
+				requestPrice: 0,
+				contextSize: 8129,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,38 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const llmgatewayModels = [
+	{
+		model: "custom", // custom provider which expects base URL to be set
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "llmgateway",
+				modelName: "custom",
+				inputPrice: undefined,
+				outputPrice: undefined,
+				requestPrice: undefined,
+				contextSize: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "auto", // native automatic routing
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "llmgateway",
+				modelName: "auto",
+				inputPrice: undefined,
+				outputPrice: undefined,
+				requestPrice: undefined,
+				contextSize: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,98 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const metaModels = [
+	{
+		model: "llama-3.1-8b-instruct",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "inference.net",
+				modelName: "meta-llama/llama-3.1-8b-instruct/fp-8",
+				inputPrice: 0.07 / 1e6,
+				outputPrice: 0.33 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+			{
+				providerId: "kluster.ai",
+				modelName: "klusterai/Meta-Llama-3.1-8B-Instruct-Turbo",
+				inputPrice: 0.07 / 1e6,
+				outputPrice: 0.33 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+			{
+				providerId: "together.ai",
+				modelName: "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
+				inputPrice: 0.88 / 1e6,
+				outputPrice: 0.88 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "llama-3.2-11b-instruct",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "inference.net",
+				modelName: "meta-llama/llama-3.2-11b-instruct/fp-16",
+				inputPrice: 0.07 / 1e6,
+				outputPrice: 0.33 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "llama-4-maverick-17b-128e-instruct",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "cloudrift",
+				modelName: "meta-llama/Llama-4-Maverick-17B-128E-Instruct",
+				inputPrice: 0.1 / 1e6,
+				outputPrice: 0.35 / 1e6,
+				requestPrice: 0,
+				contextSize: 1_050_000,
+				streaming: true,
+				vision: false,
+			},
+		],
+	},
+	{
+		model: "llama-guard-4-12b",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "groq",
+				modelName: "meta-llama/llama-guard-4-12b",
+				inputPrice: 0.2 / 1e6,
+				outputPrice: 0.2 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,23 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const mistralModels = [
+	{
+		model: "mistral-large-latest",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "mistral",
+				modelName: "mistral-large-latest",
+				inputPrice: 0.000004,
+				outputPrice: 0.000012,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,233 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const openaiModels = [
+	{
+		model: "gpt-4o-mini",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4o-mini",
+				inputPrice: 0.15 / 1e6,
+				outputPrice: 0.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: 16384,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "gpt-4",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4",
+				inputPrice: 30.0 / 1e6,
+				outputPrice: 60.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: 8192,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "gpt-4o",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4o",
+				inputPrice: 2.5 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				imageInputPrice: 0.00553,
+				contextSize: 128000,
+				maxOutput: 16384,
+				streaming: true,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "gpt-3.5-turbo",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-3.5-turbo",
+				inputPrice: 0.5 / 1e6,
+				outputPrice: 1.5 / 1e6,
+				requestPrice: 0,
+				contextSize: 16385,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "gpt-4-turbo",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4-turbo",
+				inputPrice: 10.0 / 1e6,
+				outputPrice: 30.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "gpt-4.1",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4.1",
+				inputPrice: 2.0 / 1e6,
+				outputPrice: 8.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "o1",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "o1",
+				inputPrice: 15.0 / 1e6,
+				outputPrice: 60.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+				reasoning: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	// TODO this model does not support the system role in the messages array (jeez openai)
+	// {
+	// 	model: "o1-mini",
+	// 	deprecatedAt: undefined,
+	// 	deactivatedAt: undefined,
+	// 	providers: [
+	// 		{
+	// 			providerId: "openai",
+	// 			modelName: "o1-mini",
+	// 			inputPrice: 1.1 / 1e6,
+	// 			outputPrice: 4.4 / 1e6, requestPrice: 0,
+	// 			contextSize: 128000, maxOutput: undefined,
+	// 			streaming: true,
+	// 			reasoning: true,
+	// 		},
+	// 	],
+	// 	jsonOutput: true,
+	// },
+	{
+		model: "gpt-4.1-mini",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4.1-mini",
+				inputPrice: 0.4 / 1e6,
+				outputPrice: 1.6 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "gpt-4.1-nano",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "gpt-4.1-nano",
+				inputPrice: 0.1 / 1e6,
+				outputPrice: 0.4 / 1e6,
+				requestPrice: 0,
+				contextSize: 1000000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "o3",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "o3",
+				inputPrice: 2 / 1e6,
+				outputPrice: 8 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: true,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "o3-mini",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "openai",
+				modelName: "o3-mini",
+				inputPrice: 1.1 / 1e6,
+				outputPrice: 4.4 / 1e6,
+				requestPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,64 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const perplexityModels = [
+	{
+		model: "sonar-reasoning-pro",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "perplexity",
+				modelName: "sonar-reasoning-pro",
+				inputPrice: 0.000003,
+				outputPrice: 0.00001,
+				requestPrice: 0,
+				imageInputPrice: 0,
+				contextSize: 128000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "sonar-pro",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "perplexity",
+				modelName: "sonar-pro",
+				inputPrice: 0.000003,
+				outputPrice: 0.000015,
+				requestPrice: 0,
+				imageInputPrice: 0,
+				contextSize: 200000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+	{
+		model: "sonar",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "perplexity",
+				modelName: "sonar",
+				inputPrice: 0.000001,
+				outputPrice: 0.000001,
+				requestPrice: 5.0 / 1000,
+				imageInputPrice: 0,
+				contextSize: 130000,
+				maxOutput: undefined,
+				streaming: false,
+				vision: false,
+			},
+		],
+		jsonOutput: false,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -0,0 +1,119 @@
+import type { ModelDefinition } from "@llmgateway/models";
+
+export const xaiModels = [
+	{
+		model: "grok-3",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-3",
+				inputPrice: 3.0 / 1e6,
+				outputPrice: 15.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "grok-3-mini",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-3-mini",
+				inputPrice: 0.3 / 1e6,
+				outputPrice: 0.5 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "grok-3-fast",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-3-fast",
+				inputPrice: 5.0 / 1e6,
+				outputPrice: 25.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "grok-3-mini-fast",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-3-mini-fast",
+				inputPrice: 0.6 / 1e6,
+				outputPrice: 4.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "grok-2-1212",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-2-1212",
+				inputPrice: 2.0 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				contextSize: 131072,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+	{
+		model: "grok-2-vision-1212",
+		deprecatedAt: undefined,
+		deactivatedAt: undefined,
+		providers: [
+			{
+				providerId: "xai",
+				modelName: "grok-2-vision-1212",
+				inputPrice: 2.0 / 1e6,
+				outputPrice: 10.0 / 1e6,
+				requestPrice: 0,
+				imageInputPrice: 2.0 / 1e6,
+				contextSize: 32768,
+				maxOutput: undefined,
+				streaming: true,
+				vision: false,
+			},
+		],
+		jsonOutput: true,
+	},
+] as const satisfies ModelDefinition[];
---FILE---
@@ -24,6 +24,7 @@ export function getProviderHeaders(
 		case "xai":
 		case "groq":
 		case "deepseek":
+		case "perplexity":
 		default:
 			return {
 				Authorization: `Bearer ${token}`,
@@ -81,7 +82,8 @@ export function prepareRequestBody(
 		case "openai":
 		case "xai":
 		case "groq":
-		case "deepseek": {
+		case "deepseek":
+		case "perplexity": {
 			if (stream) {
 				requestBody.stream_options = {
 					include_usage: true,
@@ -290,6 +292,9 @@ export function getProviderEndpoint(
 			case "deepseek":
 				url = "https://api.deepseek.com";
 				break;
+			case "perplexity":
+				url = "https://api.perplexity.ai";
+				break;
 			default:
 				throw new Error(`Provider ${provider} requires a baseUrl`);
 		}
@@ -309,6 +314,8 @@ export function getProviderEndpoint(
 				: `${url}/v1beta/models/gemini-2.0-flash:generateContent`;
 			return token ? `${baseEndpoint}?key=${token}` : baseEndpoint;
 		}
+		case "perplexity":
+			return `${url}/chat/completions`;
 		case "inference.net":
 		case "kluster.ai":
 		case "openai":
---FILE---
@@ -162,6 +162,18 @@ export const providers = [
 		website: "https://deepseek.com",
 		announcement: null,
 	},
+	{
+		id: "perplexity",
+		name: "Perplexity",
+		description:
+			"Perplexity's AI models for search and conversation with real-time web access",
+		streaming: true,
+		cancellation: true,
+		jsonOutput: false,
+		color: "#20B2AA",
+		website: "https://perplexity.ai",
+		announcement: null,
+	},
 ] as const satisfies ProviderDefinition[];
 
 export type ProviderId = (typeof providers)[number]["id"];
---FILE---
@@ -110,7 +110,7 @@ importers:
         version: 0.7.1(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2))(zod@3.24.3)
       gateway:
         specifier: workspace:*
-        version: file:apps/gateway(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(openapi-types@12.1.3)
+        version: link:../gateway
       hono:
         specifier: ^4.7.6
         version: 4.7.11
@@ -343,8 +343,8 @@ importers:
         specifier: ^1.117.1
         version: 1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
       '@tanstack/react-router-with-query':
-        specifier: ^1.117.1
-        version: 1.120.13(@tanstack/react-query@5.79.0(react@19.1.0))(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(@tanstack/router-core@1.120.3)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
+        specifier: ^1.123.2
+        version: 1.123.2(@tanstack/react-query@5.79.0(react@19.1.0))(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(@tanstack/router-core@1.120.3)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
       '@tanstack/react-start':
         specifier: ^1.118.0
         version: 1.120.13(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(@types/node@24.0.3)(babel-plugin-macros@3.1.0)(db0@0.3.2(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2)))(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2))(ioredis@5.6.1)(jiti@2.4.2)(lightningcss@1.30.1)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)(terser@5.40.0)(tsx@4.19.4)(vite@6.3.5(@types/node@24.0.3)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.40.0)(tsx@4.19.4)(yaml@2.8.0))(yaml@2.8.0)
@@ -359,7 +359,7 @@ importers:
         version: 1.120.13(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(vite@6.3.5(@types/node@24.0.3)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.40.0)(tsx@4.19.4)(yaml@2.8.0))
       api:
         specifier: workspace:*
-        version: file:apps/api(@types/node@24.0.3)(@types/pg@8.15.2)(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2))(gel@2.1.0)(kysely@0.27.6)(openapi-types@12.1.3)
+        version: link:../api
       better-auth:
         specifier: 1.2.7
         version: 1.2.7
@@ -1844,22 +1844,11 @@ packages:
     peerDependencies:
       hono: ^4
 
-  '@hono/node-server@1.14.4':
-    resolution: {integrity: sha512-DnxpshhYewr2q9ZN8ez/M5mmc3sucr8CT1sIgIy1bkeUXut9XWDkqHoFHRhWIQgkYnKpVRxunyhK7WzpJeJ6qQ==}
-    engines: {node: '>=18.14.1'}
-    peerDependencies:
-      hono: ^4
-
   '@hono/swagger-ui@0.5.1':
     resolution: {integrity: sha512-XpUCfszLJ9b1rtFdzqOSHfdg9pfBiC2J5piEjuSanYpDDTIwpMz0ciiv5N3WWUaQpz9fEgH8lttQqL41vIFuDA==}
     peerDependencies:
       hono: '*'
 
-  '@hono/swagger-ui@0.5.2':
-    resolution: {integrity: sha512-7wxLKdb8h7JTdZ+K8DJNE3KXQMIpJejkBTQjrYlUWF28Z1PGOKw6kUykARe5NTfueIN37jbyG/sBYsbzXzG53A==}
-    peerDependencies:
-      hono: '*'
-
   '@hono/zod-openapi@0.19.8':
     resolution: {integrity: sha512-CHUSW0K+bDGUYXovxQSbVjZffzoPeTsGu6wevPoGSmBdPuUw5yZqDeomnvyAAAAvEjhLQPlAsUyASc1Zi35exQ==}
     engines: {node: '>=16.0.0'}
@@ -2052,9 +2041,6 @@ packages:
   '@levischuck/tiny-cbor@0.2.11':
     resolution: {integrity: sha512-llBRm4dT4Z89aRsm6u2oEZ8tfwL/2l6BwpZ7JcyieouniDECM5AqNgr/y08zalEIvW3RSK4upYyybDcmjXqAow==}
 
-  '@llmgateway/auth@file:packages/auth':
-    resolution: {directory: packages/auth, type: directory}
-
   '@llmgateway/db@file:packages/db':
     resolution: {directory: packages/db, type: directory}
 
@@ -3582,8 +3568,8 @@ packages:
       react: '>=18.0.0 || >=19.0.0'
       react-dom: '>=18.0.0 || >=19.0.0'
 
-  '@tanstack/react-router-with-query@1.120.13':
-    resolution: {integrity: sha512-Yw+N7Lg257iXixLjzfiaA0fpW/hQZI71rlZlIvcDdoH3iY2Cj2Z42n/J91CNhUg9VopxTQU1BUYI1naepddADg==}
+  '@tanstack/react-router-with-query@1.123.2':
+    resolution: {integrity: sha512-784fmQEd9vweGXlRSqAG1m9AsTAOOCG38PXM8dSQqcAaKVfGxLYg2bB2STFmi7U55qv7oY9sOWgZTHyKgvzx0w==}
     engines: {node: '>=12'}
     peerDependencies:
       '@tanstack/react-query': '>=5.49.2'
@@ -4278,9 +4264,6 @@ packages:
     resolution: {integrity: sha512-KMReFUr0B4t+D+OBkjR3KYqvocp2XaSzO55UcB6mgQMd3KbcE+mWTyvVV7D/zsdEbNnV6acZUutkiHQXvTr1Rw==}
     engines: {node: '>= 8'}
 
-  api@file:apps/api:
-    resolution: {directory: apps/api, type: directory}
-
   archiver-utils@5.0.2:
     resolution: {integrity: sha512-wuLJMmIBQYCsGZgYLTy5FIB2pF6Lfb6cXMSF8Qywwk3t20zWnAi7zLcQFdKQmIB8wyZpY5ER38x08GbwtR2cLA==}
     engines: {node: '>= 14'}
@@ -6312,10 +6295,6 @@ packages:
     resolution: {integrity: sha512-rv0JMwC0KALbbmwJDEnxvQCeJh+xbS3KEWW5PC9cMJ08Ur9xgatI0HmtgYZfOdOSOeYsp5LO2cOhdI8cLEbDEQ==}
     engines: {node: '>=16.9.0'}
 
-  hono@4.8.0:
-    resolution: {integrity: sha512-NoiHrqJxoe1MYXqW+/0/Q4NCizKj2Ivm4KmX8mOSBtw9UJ7KYaOGKkO7csIwO5UlZpfvVRdcgiMb0GGyjEjtcw==}
-    engines: {node: '>=16.9.0'}
-
   hookable@5.5.3:
     resolution: {integrity: sha512-Yc+BQe8SvoXH1643Qez1zqLRmbA5rCL+sSmk6TVos0LWVfNIB7PGncdlId77WzLGSIB5KaWgTaNTs2lNVEI6VQ==}
 
@@ -7718,8 +7697,8 @@ packages:
   pg-cloudflare@1.2.5:
     resolution: {integrity: sha512-OOX22Vt0vOSRrdoUPKJ8Wi2OpE/o/h9T8X1s4qSkCedbNah9ei2W2765be8iMVxQUsvgT7zIAT2eIa9fs5+vtg==}
 
-  pg-cloudflare@1.2.6:
-    resolution: {integrity: sha512-uxmJAnmIgmYgnSFzgOf2cqGQBzwnRYcrEgXuFjJNEkpedEIPBSEzxY7ph4uA9k1mI+l/GR0HjPNS6FKNZe8SBQ==}
+  pg-cloudflare@1.2.7:
+    resolution: {integrity: sha512-YgCtzMH0ptvZJslLM1ffsY4EuGaU0cx4XSdXLRFae8bPP4dS5xL1tNB3k2o/N64cHJpwU7dxKli/nZ2lUa5fLg==}
 
   pg-connection-string@2.9.0:
     resolution: {integrity: sha512-P2DEBKuvh5RClafLngkAuGe9OUlFV7ebu8w1kmaaOgPcpJd1RIFh7otETfI6hAR8YupOLFTY7nuvvIn7PLciUQ==}
@@ -7751,6 +7730,9 @@ packages:
   pg-protocol@1.10.2:
     resolution: {integrity: sha512-Ci7jy8PbaWxfsck2dwZdERcDG2A0MG8JoQILs+uZNjABFuBuItAZCWUNz8sXRDMoui24rJw7WlXqgpMdBSN/vQ==}
 
+  pg-protocol@1.10.3:
+    resolution: {integrity: sha512-6DIBgBQaTKDJyxnXaLiLR8wBpQQcGWuAESkRBX/t6OwA8YsqP+iVSiond2EDy6Y/dsGk8rh/jtax3js5NeV7JQ==}
+
   pg-types@2.2.0:
     resolution: {integrity: sha512-qTAAlrEsl8s4OiEQY69wDvcMIdQN6wdz5ojQiOy6YRMuynxenON0O5oCpJI6lshc6scgAY8qvJ2On/p+CXY0GA==}
     engines: {node: '>=4'}
@@ -10637,42 +10619,22 @@ snapshots:
     dependencies:
       hono: 4.7.11
 
-  '@hono/node-server@1.14.4(hono@4.8.0)':
-    dependencies:
-      hono: 4.8.0
-
   '@hono/swagger-ui@0.5.1(hono@4.7.11)':
     dependencies:
       hono: 4.7.11
 
-  '@hono/swagger-ui@0.5.2(hono@4.8.0)':
-    dependencies:
-      hono: 4.8.0
-
   '@hono/zod-openapi@0.19.8(hono@4.7.11)(zod@3.24.3)':
     dependencies:
       '@asteasolutions/zod-to-openapi': 7.3.0(zod@3.24.3)
       '@hono/zod-validator': 0.7.0(hono@4.7.11)(zod@3.24.3)
       hono: 4.7.11
       zod: 3.24.3
 
-  '@hono/zod-openapi@0.19.8(hono@4.8.0)(zod@3.24.3)':
-    dependencies:
-      '@asteasolutions/zod-to-openapi': 7.3.0(zod@3.24.3)
-      '@hono/zod-validator': 0.7.0(hono@4.8.0)(zod@3.24.3)
-      hono: 4.8.0
-      zod: 3.24.3
-
   '@hono/zod-validator@0.7.0(hono@4.7.11)(zod@3.24.3)':
     dependencies:
       hono: 4.7.11
       zod: 3.24.3
 
-  '@hono/zod-validator@0.7.0(hono@4.8.0)(zod@3.24.3)':
-    dependencies:
-      hono: 4.8.0
-      zod: 3.24.3
-
   '@hookform/resolvers@5.0.1(react-hook-form@7.56.1(react@19.1.0))':
     dependencies:
       '@standard-schema/utils': 0.3.0
@@ -10813,10 +10775,6 @@ snapshots:
 
   '@levischuck/tiny-cbor@0.2.11': {}
 
-  '@llmgateway/auth@file:packages/auth':
-    dependencies:
-      better-auth: 1.2.7
-
   '@llmgateway/db@file:packages/db(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)':
     dependencies:
       drizzle-orm: 1.0.0-beta.1-7946562(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2)
@@ -12463,7 +12421,7 @@ snapshots:
       - csstype
       - tiny-invariant
 
-  '@tanstack/react-router-with-query@1.120.13(@tanstack/react-query@5.79.0(react@19.1.0))(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(@tanstack/router-core@1.120.3)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)':
+  '@tanstack/react-router-with-query@1.123.2(@tanstack/react-query@5.79.0(react@19.1.0))(@tanstack/react-router@1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0))(@tanstack/router-core@1.120.3)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)':
     dependencies:
       '@tanstack/react-query': 5.79.0(react@19.1.0)
       '@tanstack/react-router': 1.120.13(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
@@ -13640,71 +13598,6 @@ snapshots:
       normalize-path: 3.0.0
       picomatch: 2.3.1
 
-  api@file:apps/api(@types/node@24.0.3)(@types/pg@8.15.2)(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2))(gel@2.1.0)(kysely@0.27.6)(openapi-types@12.1.3):
-    dependencies:
-      '@hono/node-server': 1.14.4(hono@4.8.0)
-      '@hono/swagger-ui': 0.5.2(hono@4.8.0)
-      '@hono/zod-openapi': 0.19.8(hono@4.8.0)(zod@3.24.3)
-      '@hono/zod-validator': 0.7.0(hono@4.8.0)(zod@3.24.3)
-      '@llmgateway/auth': file:packages/auth
-      '@llmgateway/db': file:packages/db(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)
-      bcrypt-ts: 7.0.0
-      better-auth: 1.2.7
-      drizzle-zod: 0.7.1(drizzle-orm@1.0.0-beta.1-c0277c0(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(pg@8.16.2))(zod@3.24.3)
-      gateway: file:apps/gateway(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(openapi-types@12.1.3)
-      hono: 4.8.0
-      hono-openapi: 0.4.8(@hono/zod-validator@0.7.0(hono@4.8.0)(zod@3.24.3))(hono@4.8.0)(openapi-types@12.1.3)(zod-openapi@4.2.4(zod@3.24.3))(zod@3.24.3)
-      openai: 4.104.0(zod@3.24.3)
-      posthog-node: 4.18.0
-      stripe: 18.1.1(@types/node@24.0.3)
-      zod: 3.24.3
-      zod-openapi: 4.2.4(zod@3.24.3)
-    transitivePeerDependencies:
-      - '@aws-sdk/client-rds-data'
-      - '@cloudflare/workers-types'
-      - '@electric-sql/pglite'
-      - '@hono/arktype-validator'
-      - '@hono/effect-validator'
-      - '@hono/typebox-validator'
-      - '@hono/valibot-validator'
-      - '@libsql/client'
-      - '@libsql/client-wasm'
-      - '@neondatabase/serverless'
-      - '@op-engineering/op-sqlite'
-      - '@opentelemetry/api'
-      - '@planetscale/database'
-      - '@prisma/client'
-      - '@sinclair/typebox'
-      - '@tidbcloud/serverless'
-      - '@types/better-sqlite3'
-      - '@types/node'
-      - '@types/pg'
-      - '@types/sql.js'
-      - '@valibot/to-json-schema'
-      - '@vercel/postgres'
-      - '@xata.io/client'
-      - arktype
-      - better-sqlite3
-      - bun-types
-      - debug
-      - drizzle-orm
-      - effect
-      - encoding
-      - expo-sqlite
-      - gel
-      - knex
-      - kysely
-      - mysql2
-      - openapi-types
-      - pg-native
-      - postgres
-      - prisma
-      - sql.js
-      - sqlite3
-      - supports-color
-      - valibot
-      - ws
-
   archiver-utils@5.0.2:
     dependencies:
       glob: 10.4.5
@@ -15701,15 +15594,15 @@ snapshots:
 
   gateway@file:apps/gateway(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)(openapi-types@12.1.3):
     dependencies:
-      '@hono/node-server': 1.14.4(hono@4.8.0)
-      '@hono/swagger-ui': 0.5.2(hono@4.8.0)
-      '@hono/zod-openapi': 0.19.8(hono@4.8.0)(zod@3.24.3)
-      '@hono/zod-validator': 0.7.0(hono@4.8.0)(zod@3.24.3)
+      '@hono/node-server': 1.14.3(hono@4.7.11)
+      '@hono/swagger-ui': 0.5.1(hono@4.7.11)
+      '@hono/zod-openapi': 0.19.8(hono@4.7.11)(zod@3.24.3)
+      '@hono/zod-validator': 0.7.0(hono@4.7.11)(zod@3.24.3)
       '@llmgateway/db': file:packages/db(@types/pg@8.15.2)(gel@2.1.0)(kysely@0.27.6)
       '@llmgateway/models': file:packages/models
       gpt-tokenizer: 2.9.0
-      hono: 4.8.0
-      hono-openapi: 0.4.8(@hono/zod-validator@0.7.0(hono@4.8.0)(zod@3.24.3))(hono@4.8.0)(openapi-types@12.1.3)(zod-openapi@4.2.4(zod@3.24.3))(zod@3.24.3)
+      hono: 4.7.11
+      hono-openapi: 0.4.8(@hono/zod-validator@0.7.0(hono@4.7.11)(zod@3.24.3))(hono@4.7.11)(openapi-types@12.1.3)(zod-openapi@4.2.4(zod@3.24.3))(zod@3.24.3)
       ioredis: 5.6.1
       redis: 5.5.5
       zod: 3.24.3
@@ -16098,20 +15991,8 @@ snapshots:
       zod: 3.24.3
       zod-openapi: 4.2.4(zod@3.24.3)
 
-  hono-openapi@0.4.8(@hono/zod-validator@0.7.0(hono@4.8.0)(zod@3.24.3))(hono@4.8.0)(openapi-types@12.1.3)(zod-openapi@4.2.4(zod@3.24.3))(zod@3.24.3):
-    dependencies:
-      json-schema-walker: 2.0.0
-      openapi-types: 12.1.3
-    optionalDependencies:
-      '@hono/zod-validator': 0.7.0(hono@4.8.0)(zod@3.24.3)
-      hono: 4.8.0
-      zod: 3.24.3
-      zod-openapi: 4.2.4(zod@3.24.3)
-
   hono@4.7.11: {}
 
-  hono@4.8.0: {}
-
   hookable@5.5.3: {}
 
   hosted-git-info@7.0.2:
@@ -17790,7 +17671,7 @@ snapshots:
   pg-cloudflare@1.2.5:
     optional: true
 
-  pg-cloudflare@1.2.6:
+  pg-cloudflare@1.2.7:
     optional: true
 
   pg-connection-string@2.9.0: {}
@@ -17813,6 +17694,8 @@ snapshots:
 
   pg-protocol@1.10.2: {}
 
+  pg-protocol@1.10.3: {}
+
   pg-types@2.2.0:
     dependencies:
       pg-int8: 1.0.1
@@ -17845,11 +17728,11 @@ snapshots:
     dependencies:
       pg-connection-string: 2.9.1
       pg-pool: 3.10.1(pg@8.16.2)
-      pg-protocol: 1.10.2
+      pg-protocol: 1.10.3
       pg-types: 2.2.0
       pgpass: 1.0.5
     optionalDependencies:
-      pg-cloudflare: 1.2.6
+      pg-cloudflare: 1.2.7
 
   pgpass@1.0.5:
     dependencies:
---FILE---
@@ -28,14 +28,10 @@
 				"openapi.json"
 			],
 			"env": [
-				"ORIGIN_URL",
-				"UI_URL",
-				"API_URL",
 				"VITE_POSTHOG_KEY",
 				"VITE_POSTHOG_HOST",
 				"NEXT_PUBLIC_POSTHOG_KEY",
 				"NEXT_PUBLIC_POSTHOG_HOST",
-				"GITHUB_URL",
 				"VITE_API_URL",
 				"VITE_DOCS_URL",
 				"VITE_CRISP_ID"
---FILE---
@@ -33,7 +33,7 @@ describe("beacon endpoint", () => {
 			message: "Beacon received successfully",
 		});
 
-		// Verify PostHog was called with correct data
+		// Verify PostHog was called with correct data including new tracking fields
 		expect(posthog.capture).toHaveBeenCalledWith({
 			distinctId: beaconData.uuid,
 			event: "self_hosted_installation_beacon",
@@ -42,6 +42,134 @@ describe("beacon endpoint", () => {
 				timestamp: beaconData.timestamp,
 				source: "self_hosted_api",
 				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: null, // No IP headers provided
+				country: undefined,
+				region: undefined,
+				cloud_provider: "unknown",
+				has_cf_ray: false,
+				has_gcp_trace: false,
+				user_agent: undefined,
+			},
+		});
+	});
+
+	it("should extract Cloudflare headers correctly", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"CF-Connecting-IP": "203.0.113.42",
+				"CF-IPCountry": "US",
+				"CF-Region": "California",
+				"CF-Ray": "8a1b2c3d4e5f6789-SJC",
+				"User-Agent": "test-agent/1.0",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with Cloudflare data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "203.0.113.42",
+				country: "US",
+				region: "California",
+				cloud_provider: "cloudflare",
+				has_cf_ray: true,
+				has_gcp_trace: false,
+				user_agent: "test-agent/1.0",
+			},
+		});
+	});
+
+	it("should extract GCP headers correctly", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"X-Forwarded-For": "198.51.100.25, 203.0.113.1",
+				"X-Google-Cloud-Region": "us-central1",
+				"X-Cloud-Trace-Context": "105445aa7843bc8bf206b120001000/1;o=1",
+				"User-Agent": "test-agent/2.0",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with GCP data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "198.51.100.25", // First IP from X-Forwarded-For
+				country: undefined, // GCP doesn't provide country in standard headers
+				region: "us-central1",
+				cloud_provider: "gcp",
+				has_cf_ray: false,
+				has_gcp_trace: true,
+				user_agent: "test-agent/2.0",
+			},
+		});
+	});
+
+	it("should handle X-Real-IP fallback", async () => {
+		const beaconData = {
+			uuid: "123e4567-e89b-12d3-a456-426614174000",
+			type: "self-host",
+			timestamp: "2024-01-01T00:00:00.000Z",
+		};
+
+		const response = await app.request("/beacon", {
+			method: "POST",
+			headers: {
+				"Content-Type": "application/json",
+				"X-Real-IP": "192.0.2.123",
+			},
+			body: JSON.stringify(beaconData),
+		});
+
+		expect(response.status).toBe(200);
+
+		// Verify PostHog was called with X-Real-IP data
+		expect(posthog.capture).toHaveBeenCalledWith({
+			distinctId: beaconData.uuid,
+			event: "self_hosted_installation_beacon",
+			properties: {
+				installation: beaconData.type,
+				timestamp: beaconData.timestamp,
+				source: "self_hosted_api",
+				version: process.env.APP_VERSION || "v0.0.0-unknown",
+				client_ip: "192.0.2.123",
+				country: undefined,
+				region: undefined,
+				cloud_provider: "unknown",
+				has_cf_ray: false,
+				has_gcp_trace: false,
+				user_agent: undefined,
 			},
 		});
 	});
---FILE---
@@ -40,9 +40,76 @@ const beaconRoute = createRoute({
 	},
 });
 
+/**
+ * Extracts IP address from request headers, supporting both GCP and Cloudflare
+ */
+function extractClientIP(c: any): string | null {
+	// Cloudflare provides the connecting IP
+	const cfConnectingIP = c.req.header("CF-Connecting-IP");
+	if (cfConnectingIP) {
+		return cfConnectingIP;
+	}
+
+	// GCP and other providers use X-Forwarded-For
+	const xForwardedFor = c.req.header("X-Forwarded-For");
+	if (xForwardedFor) {
+		// X-Forwarded-For can contain multiple IPs, take the first one
+		return xForwardedFor.split(",")[0].trim();
+	}
+
+	// Fallback to X-Real-IP
+	const xRealIP = c.req.header("X-Real-IP");
+	if (xRealIP) {
+		return xRealIP;
+	}
+
+	// Last resort: direct connection IP (may be proxy/load balancer)
+	return c.req.header("Remote-Addr") || null;
+}
+
+/**
+ * Extracts region/country information from request headers
+ */
+function extractRegionInfo(c: any): { country?: string; region?: string } {
+	const result: { country?: string; region?: string } = {};
+
+	// Cloudflare provides country code
+	const cfCountry = c.req.header("CF-IPCountry");
+	if (cfCountry && cfCountry !== "XX") {
+		// XX is unknown country in Cloudflare
+		result.country = cfCountry;
+	}
+
+	// Cloudflare also provides region/state
+	const cfRegion = c.req.header("CF-Region");
+	if (cfRegion) {
+		result.region = cfRegion;
+	}
+
+	// GCP Cloud Load Balancer headers (if available)
+	const gclbRegion = c.req.header("X-Google-Cloud-Region");
+	if (gclbRegion && !result.region) {
+		result.region = gclbRegion;
+	}
+
+	return result;
+}
+
 beacon.openapi(beaconRoute, async (c) => {
 	const beaconData = c.req.valid("json");
 
+	// Extract IP and region information
+	const clientIP = extractClientIP(c);
+	const regionInfo = extractRegionInfo(c);
+
+	// Determine cloud provider based on headers
+	const cloudProvider = c.req.header("CF-Ray")
+		? "cloudflare"
+		: c.req.header("X-Google-Cloud-Region") ||
+			  c.req.header("X-Cloud-Trace-Context")
+			? "gcp"
+			: "unknown";
+
 	// Send the installation data to PostHog for anonymous tracking
 	posthog.capture({
 		distinctId: beaconData.uuid,
@@ -53,11 +120,20 @@ beacon.openapi(beaconRoute, async (c) => {
 			// Add some additional context
 			source: "self_hosted_api",
 			version: process.env.APP_VERSION || "v0.0.0-unknown",
+			// New IP/region tracking data
+			client_ip: clientIP,
+			country: regionInfo.country,
+			region: regionInfo.region,
+			cloud_provider: cloudProvider,
+			// Additional debugging headers (anonymized)
+			has_cf_ray: !!c.req.header("CF-Ray"),
+			has_gcp_trace: !!c.req.header("X-Cloud-Trace-Context"),
+			user_agent: c.req.header("User-Agent"),
 		},
 	});
 
 	console.log(
-		`Received beacon from installation ${beaconData.uuid} (${beaconData.type})`,
+		`Received beacon from installation ${beaconData.uuid} (${beaconData.type}) - IP: ${clientIP}, Country: ${regionInfo.country}, Provider: ${cloudProvider}`,
 	);
 
 	return c.json({
---FILE---
@@ -117,18 +117,12 @@ beacon.openapi(beaconRoute, async (c) => {
 		properties: {
 			installation: beaconData.type,
 			timestamp: beaconData.timestamp,
-			// Add some additional context
 			source: "self_hosted_api",
 			version: process.env.APP_VERSION || "v0.0.0-unknown",
-			// New IP/region tracking data
 			client_ip: clientIP,
 			country: regionInfo.country,
 			region: regionInfo.region,
 			cloud_provider: cloudProvider,
-			// Additional debugging headers (anonymized)
-			has_cf_ray: !!c.req.header("CF-Ray"),
-			has_gcp_trace: !!c.req.header("X-Cloud-Trace-Context"),
-			user_agent: c.req.header("User-Agent"),
 		},
 	});
 
---FILE---
@@ -0,0 +1,8 @@
+CREATE TABLE "installation" (
+	"id" text PRIMARY KEY NOT NULL,
+	"created_at" timestamp DEFAULT now() NOT NULL,
+	"updated_at" timestamp DEFAULT now() NOT NULL,
+	"uuid" text NOT NULL,
+	"type" text NOT NULL,
+	CONSTRAINT "installation_uuid_unique" UNIQUE("uuid")
+);
---FILE---
@@ -0,0 +1,1645 @@
+{
+  "id": "7bdf1223-c188-457f-ac7c-b03a617b441e",
+  "prevId": "47370bc3-28ab-427e-8f8d-94bcd8813d9c",
+  "version": "7",
+  "dialect": "postgresql",
+  "tables": {
+    "public.account": {
+      "name": "account",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "account_id": {
+          "name": "account_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "provider_id": {
+          "name": "provider_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "access_token": {
+          "name": "access_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "refresh_token": {
+          "name": "refresh_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "id_token": {
+          "name": "id_token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "access_token_expires_at": {
+          "name": "access_token_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "refresh_token_expires_at": {
+          "name": "refresh_token_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "scope": {
+          "name": "scope",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "password": {
+          "name": "password",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "account_user_id_user_id_fk": {
+          "name": "account_user_id_user_id_fk",
+          "tableFrom": "account",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.api_key": {
+      "name": "api_key",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        },
+        "project_id": {
+          "name": "project_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "api_key_project_id_project_id_fk": {
+          "name": "api_key_project_id_project_id_fk",
+          "tableFrom": "api_key",
+          "tableTo": "project",
+          "columnsFrom": [
+            "project_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "api_key_token_unique": {
+          "name": "api_key_token_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "token"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.chat": {
+      "name": "chat",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "title": {
+          "name": "title",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "model": {
+          "name": "model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "chat_user_id_user_id_fk": {
+          "name": "chat_user_id_user_id_fk",
+          "tableFrom": "chat",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.installation": {
+      "name": "installation",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "uuid": {
+          "name": "uuid",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "installation_uuid_unique": {
+          "name": "installation_uuid_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "uuid"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.lock": {
+      "name": "lock",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "key": {
+          "name": "key",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "lock_key_unique": {
+          "name": "lock_key_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "key"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.log": {
+      "name": "log",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "request_id": {
+          "name": "request_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "project_id": {
+          "name": "project_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "api_key_id": {
+          "name": "api_key_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "duration": {
+          "name": "duration",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "requested_model": {
+          "name": "requested_model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "requested_provider": {
+          "name": "requested_provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "used_model": {
+          "name": "used_model",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "used_provider": {
+          "name": "used_provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "response_size": {
+          "name": "response_size",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "content": {
+          "name": "content",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "finish_reason": {
+          "name": "finish_reason",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "unified_finish_reason": {
+          "name": "unified_finish_reason",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "prompt_tokens": {
+          "name": "prompt_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "completion_tokens": {
+          "name": "completion_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "total_tokens": {
+          "name": "total_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "reasoning_tokens": {
+          "name": "reasoning_tokens",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "messages": {
+          "name": "messages",
+          "type": "json",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "temperature": {
+          "name": "temperature",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "max_tokens": {
+          "name": "max_tokens",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "top_p": {
+          "name": "top_p",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "frequency_penalty": {
+          "name": "frequency_penalty",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "presence_penalty": {
+          "name": "presence_penalty",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "has_error": {
+          "name": "has_error",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "error_details": {
+          "name": "error_details",
+          "type": "json",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "cost": {
+          "name": "cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "input_cost": {
+          "name": "input_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "output_cost": {
+          "name": "output_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "request_cost": {
+          "name": "request_cost",
+          "type": "real",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "estimated_cost": {
+          "name": "estimated_cost",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "canceled": {
+          "name": "canceled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "streamed": {
+          "name": "streamed",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "cached": {
+          "name": "cached",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false,
+          "default": false
+        },
+        "mode": {
+          "name": "mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "used_mode": {
+          "name": "used_mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "log_organization_id_organization_id_fk": {
+          "name": "log_organization_id_organization_id_fk",
+          "tableFrom": "log",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "log_project_id_project_id_fk": {
+          "name": "log_project_id_project_id_fk",
+          "tableFrom": "log",
+          "tableTo": "project",
+          "columnsFrom": [
+            "project_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "log_api_key_id_api_key_id_fk": {
+          "name": "log_api_key_id_api_key_id_fk",
+          "tableFrom": "log",
+          "tableTo": "api_key",
+          "columnsFrom": [
+            "api_key_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.message": {
+      "name": "message",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "chat_id": {
+          "name": "chat_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "role": {
+          "name": "role",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "content": {
+          "name": "content",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "sequence": {
+          "name": "sequence",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "message_chat_id_chat_id_fk": {
+          "name": "message_chat_id_chat_id_fk",
+          "tableFrom": "message",
+          "tableTo": "chat",
+          "columnsFrom": [
+            "chat_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.organization": {
+      "name": "organization",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "stripe_customer_id": {
+          "name": "stripe_customer_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "stripe_subscription_id": {
+          "name": "stripe_subscription_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "credits": {
+          "name": "credits",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'0'"
+        },
+        "auto_top_up_enabled": {
+          "name": "auto_top_up_enabled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "auto_top_up_threshold": {
+          "name": "auto_top_up_threshold",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'10'"
+        },
+        "auto_top_up_amount": {
+          "name": "auto_top_up_amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'10'"
+        },
+        "plan": {
+          "name": "plan",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'free'"
+        },
+        "plan_expires_at": {
+          "name": "plan_expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "subscription_cancelled": {
+          "name": "subscription_cancelled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "retention_level": {
+          "name": "retention_level",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'retain'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "organization_stripeCustomerId_unique": {
+          "name": "organization_stripeCustomerId_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "stripe_customer_id"
+          ]
+        },
+        "organization_stripeSubscriptionId_unique": {
+          "name": "organization_stripeSubscriptionId_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "stripe_subscription_id"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.organization_action": {
+      "name": "organization_action",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "amount": {
+          "name": "amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "organization_action_organization_id_organization_id_fk": {
+          "name": "organization_action_organization_id_organization_id_fk",
+          "tableFrom": "organization_action",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.passkey": {
+      "name": "passkey",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "public_key": {
+          "name": "public_key",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "credential_id": {
+          "name": "credential_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "counter": {
+          "name": "counter",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "device_type": {
+          "name": "device_type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "backed_up": {
+          "name": "backed_up",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "transports": {
+          "name": "transports",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "passkey_user_id_user_id_fk": {
+          "name": "passkey_user_id_user_id_fk",
+          "tableFrom": "passkey",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.payment_method": {
+      "name": "payment_method",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "stripe_payment_method_id": {
+          "name": "stripe_payment_method_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "is_default": {
+          "name": "is_default",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "payment_method_organization_id_organization_id_fk": {
+          "name": "payment_method_organization_id_organization_id_fk",
+          "tableFrom": "payment_method",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.project": {
+      "name": "project",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "caching_enabled": {
+          "name": "caching_enabled",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "cache_duration_seconds": {
+          "name": "cache_duration_seconds",
+          "type": "integer",
+          "primaryKey": false,
+          "notNull": true,
+          "default": 60
+        },
+        "mode": {
+          "name": "mode",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'credits'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "project_organization_id_organization_id_fk": {
+          "name": "project_organization_id_organization_id_fk",
+          "tableFrom": "project",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.provider_key": {
+      "name": "provider_key",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "provider": {
+          "name": "provider",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "base_url": {
+          "name": "base_url",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false,
+          "default": "'active'"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "provider_key_organization_id_organization_id_fk": {
+          "name": "provider_key_organization_id_organization_id_fk",
+          "tableFrom": "provider_key",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.session": {
+      "name": "session",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "expires_at": {
+          "name": "expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "token": {
+          "name": "token",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "ip_address": {
+          "name": "ip_address",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "user_agent": {
+          "name": "user_agent",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "session_user_id_user_id_fk": {
+          "name": "session_user_id_user_id_fk",
+          "tableFrom": "session",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "session_token_unique": {
+          "name": "session_token_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "token"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.transaction": {
+      "name": "transaction",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "type": {
+          "name": "type",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "amount": {
+          "name": "amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "credit_amount": {
+          "name": "credit_amount",
+          "type": "numeric",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "currency": {
+          "name": "currency",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'USD'"
+        },
+        "status": {
+          "name": "status",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "'completed'"
+        },
+        "stripe_payment_intent_id": {
+          "name": "stripe_payment_intent_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "stripe_invoice_id": {
+          "name": "stripe_invoice_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "description": {
+          "name": "description",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "transaction_organization_id_organization_id_fk": {
+          "name": "transaction_organization_id_organization_id_fk",
+          "tableFrom": "transaction",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.user": {
+      "name": "user",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "name": {
+          "name": "name",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "email": {
+          "name": "email",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "email_verified": {
+          "name": "email_verified",
+          "type": "boolean",
+          "primaryKey": false,
+          "notNull": true,
+          "default": false
+        },
+        "image": {
+          "name": "image",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {
+        "user_email_unique": {
+          "name": "user_email_unique",
+          "nullsNotDistinct": false,
+          "columns": [
+            "email"
+          ]
+        }
+      },
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.user_organization": {
+      "name": "user_organization",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "user_id": {
+          "name": "user_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "organization_id": {
+          "name": "organization_id",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {
+        "user_organization_user_id_user_id_fk": {
+          "name": "user_organization_user_id_user_id_fk",
+          "tableFrom": "user_organization",
+          "tableTo": "user",
+          "columnsFrom": [
+            "user_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        },
+        "user_organization_organization_id_organization_id_fk": {
+          "name": "user_organization_organization_id_organization_id_fk",
+          "tableFrom": "user_organization",
+          "tableTo": "organization",
+          "columnsFrom": [
+            "organization_id"
+          ],
+          "columnsTo": [
+            "id"
+          ],
+          "onDelete": "cascade",
+          "onUpdate": "no action"
+        }
+      },
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    },
+    "public.verification": {
+      "name": "verification",
+      "schema": "",
+      "columns": {
+        "id": {
+          "name": "id",
+          "type": "text",
+          "primaryKey": true,
+          "notNull": true
+        },
+        "identifier": {
+          "name": "identifier",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "value": {
+          "name": "value",
+          "type": "text",
+          "primaryKey": false,
+          "notNull": true
+        },
+        "expires_at": {
+          "name": "expires_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": true,
+          "default": "now()"
+        },
+        "created_at": {
+          "name": "created_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        },
+        "updated_at": {
+          "name": "updated_at",
+          "type": "timestamp",
+          "primaryKey": false,
+          "notNull": false
+        }
+      },
+      "indexes": {},
+      "foreignKeys": {},
+      "compositePrimaryKeys": {},
+      "uniqueConstraints": {},
+      "policies": {},
+      "checkConstraints": {},
+      "isRLSEnabled": false
+    }
+  },
+  "enums": {},
+  "schemas": {},
+  "sequences": {},
+  "roles": {},
+  "policies": {},
+  "views": {},
+  "_meta": {
+    "columns": {},
+    "schemas": {},
+    "tables": {}
+  }
+}
\ No newline at end of file
---FILE---
@@ -155,6 +155,13 @@
       "when": 1751410137665,
       "tag": "1751410137_nice_micromacro",
       "breakpoints": true
+    },
+    {
+      "idx": 22,
+      "version": "7",
+      "when": 1751496317414,
+      "tag": "1751496317_far_hemingway",
+      "breakpoints": true
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -1,12 +1,16 @@
 import { createRoute, OpenAPIHono } from "@hono/zod-openapi";
+import { PostHog } from "posthog-node";
 import { z } from "zod";
 
-import { posthog } from "../posthog";
-
 import type { ServerTypes } from "../vars";
 
 export const beacon = new OpenAPIHono<ServerTypes>();
 
+// use a dedicated posthog project for this
+const posthog = new PostHog("phc_C6iARGYa6inQUJbnSJUzfCUgqRd3nfJ2OkM0BbxaBWB", {
+	host: "https://us.i.posthog.com",
+});
+
 const beaconDataSchema = z.object({
 	uuid: z.string().uuid("Must be a valid UUID"),
 	type: z.string().min(1, "Type is required"),
---FILE---
@@ -32,6 +32,14 @@ async function sendBeacon(data: BeaconData): Promise<void> {
  * Retrieves installation data and sends beacon on startup
  */
 export async function sendInstallationBeacon(): Promise<void> {
+	// Check if telemetry is disabled via environment variable
+	if (process.env.DISABLE_TELEMETRY === "true") {
+		console.log(
+			"Telemetry disabled via DISABLE_TELEMETRY environment variable",
+		);
+		return;
+	}
+
 	try {
 		// Get or create the installation record
 		let installation = await db.query.installation.findFirst({
---FILE---
@@ -102,6 +102,15 @@ function extractRegionInfo(c: any): { country?: string; region?: string } {
 beacon.openapi(beaconRoute, async (c) => {
 	const beaconData = c.req.valid("json");
 
+	// Check if telemetry is disabled via environment variable
+	if (process.env.DISABLE_TELEMETRY === "true") {
+		console.log("Telemetry disabled - beacon data discarded");
+		return c.json({
+			success: true,
+			message: "Beacon received (telemetry disabled)",
+		});
+	}
+
 	// Extract IP and region information
 	const clientIP = extractClientIP(c);
 	const regionInfo = extractRegionInfo(c);
---FILE---
@@ -1,16 +1,12 @@
 import { createRoute, OpenAPIHono } from "@hono/zod-openapi";
-import { PostHog } from "posthog-node";
 import { z } from "zod";
 
+import { posthog } from "../posthog";
+
 import type { ServerTypes } from "../vars";
 
 export const beacon = new OpenAPIHono<ServerTypes>();
 
-// use a dedicated posthog project for this
-const posthog = new PostHog("phc_C6iARGYa6inQUJbnSJUzfCUgqRd3nfJ2OkM0BbxaBWB", {
-	host: "https://us.i.posthog.com",
-});
-
 const beaconDataSchema = z.object({
 	uuid: z.string().uuid("Must be a valid UUID"),
 	type: z.string().min(1, "Type is required"),
---FILE---
@@ -46,9 +46,6 @@ describe("beacon endpoint", () => {
 				country: undefined,
 				region: undefined,
 				cloud_provider: "unknown",
-				has_cf_ray: false,
-				has_gcp_trace: false,
-				user_agent: undefined,
 			},
 		});
 	});
@@ -68,7 +65,6 @@ describe("beacon endpoint", () => {
 				"CF-IPCountry": "US",
 				"CF-Region": "California",
 				"CF-Ray": "8a1b2c3d4e5f6789-SJC",
-				"User-Agent": "test-agent/1.0",
 			},
 			body: JSON.stringify(beaconData),
 		});
@@ -88,9 +84,6 @@ describe("beacon endpoint", () => {
 				country: "US",
 				region: "California",
 				cloud_provider: "cloudflare",
-				has_cf_ray: true,
-				has_gcp_trace: false,
-				user_agent: "test-agent/1.0",
 			},
 		});
 	});
@@ -109,7 +102,6 @@ describe("beacon endpoint", () => {
 				"X-Forwarded-For": "198.51.100.25, 203.0.113.1",
 				"X-Google-Cloud-Region": "us-central1",
 				"X-Cloud-Trace-Context": "105445aa7843bc8bf206b120001000/1;o=1",
-				"User-Agent": "test-agent/2.0",
 			},
 			body: JSON.stringify(beaconData),
 		});
@@ -129,9 +121,6 @@ describe("beacon endpoint", () => {
 				country: undefined, // GCP doesn't provide country in standard headers
 				region: "us-central1",
 				cloud_provider: "gcp",
-				has_cf_ray: false,
-				has_gcp_trace: true,
-				user_agent: "test-agent/2.0",
 			},
 		});
 	});
@@ -167,9 +156,6 @@ describe("beacon endpoint", () => {
 				country: undefined,
 				region: undefined,
 				cloud_provider: "unknown",
-				has_cf_ray: false,
-				has_gcp_trace: false,
-				user_agent: undefined,
 			},
 		});
 	});
---FILE---
@@ -40,6 +40,13 @@ export async function sendInstallationBeacon(): Promise<void> {
 		return;
 	}
 
+	console.log(
+		"Sending installation beacon (for anonymous tracking of self-hosted installs.",
+	);
+	console.log(
+		"To disable, set DISABLE_TRACKING=true in your environment variables.",
+	);
+
 	try {
 		// Get or create the installation record
 		let installation = await db.query.installation.findFirst({

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Description mentions only beacon on startup, but PR includes 59 files with extensive changes including database migrations, model additions, and UI updates that appear broader than just startup tracking.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Core feature described (beacon tracking) is present in code, and other changes appear to be supporting infrastructure or dependencies for the tracking feature.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Description states "Add self-hosted installation tracking via a beacon on API startup" but the PR contains 59 files changed with 5708 additions including database migrations, new model files, UI components, and workflow changes that extend beyond just a startup beacon, suggesting the scope is understated.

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

Description mentions only adding a beacon on API startup, but the PR includes 59 files changed with database migrations, new model provider files (deepseek, perplexity), UI component updates, workflow changes, and extensive code additions totaling 5708 lines, indicating a much broader scope than described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
