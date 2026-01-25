# PR Annotation: 3258477445

## 📊 PR Metadata

- **PR ID:** 3258477445
- **PR Number:** #35
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/oriondesign2015/n8n-nodes-evolution-api/pull/35

## 📈 Code Change Statistics

- **Files Changed:** 85
  - Source files: 84
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +771 / -608 (total churn: 1379)
- **File types:** .ts:85

---

## 📝 PR Title

```
Codex/translate codebase to technical english
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

credentials/EvolutionApi.credentials.ts|nodes/EvolutionApi/EvolutionApi.node.ts|nodes/EvolutionApi/execute/chat/blockContact.ts|nodes/EvolutionApi/execute/chat/checkNumber.ts|nodes/EvolutionApi/execute/chat/deleteMessage.ts|nodes/EvolutionApi/execute/chat/fetchProfilePicture.ts|nodes/EvolutionApi/execute/chat/findChats.ts|nodes/EvolutionApi/execute/chat/findContacts.ts|nodes/EvolutionApi/execute/chat/findMessages.ts|nodes/EvolutionApi/execute/chat/findStatusMessages.ts|nodes/EvolutionApi/execute/chat/getMediaBase64.ts|nodes/EvolutionApi/execute/chat/manageArchive.ts|nodes/EvolutionApi/execute/chat/markChatUnread.ts|nodes/EvolutionApi/execute/chat/readMessages.ts|nodes/EvolutionApi/execute/chat/sendPresence.ts|nodes/EvolutionApi/execute/chat/updateMessage.ts|nodes/EvolutionApi/execute/events/setProxy.ts|nodes/EvolutionApi/execute/events/setRabbitMQ.ts|nodes/EvolutionApi/execute/events/setWebhook.ts|nodes/EvolutionApi/execute/evolutionRequest.ts|nodes/EvolutionApi/execute/groups/createGroup.ts|nodes/EvolutionApi/execute/groups/fetchGroups.ts|nodes/EvolutionApi/execute/groups/fetchInviteCode.ts|nodes/EvolutionApi/execute/groups/findParticipants.ts|nodes/EvolutionApi/execute/groups/joinGroup.ts|nodes/EvolutionApi/execute/groups/leaveGroup.ts|nodes/EvolutionApi/execute/groups/revokeInviteCode.ts|nodes/EvolutionApi/execute/groups/sendInviteLink.ts|nodes/EvolutionApi/execute/groups/toggleEphemeral.ts|nodes/EvolutionApi/execute/groups/updateGroupDescription.ts|nodes/EvolutionApi/execute/groups/updateGroupName.ts|nodes/EvolutionApi/execute/groups/updateGroupPicture.ts|nodes/EvolutionApi/execute/groups/updateParticipants.ts|nodes/EvolutionApi/execute/groups/updateSettings.ts|nodes/EvolutionApi/execute/index.ts|nodes/EvolutionApi/execute/instance/createInstanceBasic.ts|nodes/EvolutionApi/execute/instance/deleteInstance.ts|nodes/EvolutionApi/execute/instance/fetchInstances.ts|nodes/EvolutionApi/execute/instance/instanceConnect.ts|nodes/EvolutionApi/execute/instance/instanceSettings.ts|nodes/EvolutionApi/execute/instance/logoutInstance.ts|nodes/EvolutionApi/execute/instance/restartInstance.ts|nodes/EvolutionApi/execute/instance/setPresence.ts|nodes/EvolutionApi/execute/instance/setProxy.ts|nodes/EvolutionApi/execute/integrations/setChatwoot.ts|nodes/EvolutionApi/execute/integrations/setDifyBot.ts|nodes/EvolutionApi/execute/integrations/setEvolutionBot.ts|nodes/EvolutionApi/execute/integrations/setFlowiseBot.ts|nodes/EvolutionApi/execute/integrations/setTypebot.ts|nodes/EvolutionApi/execute/messages/sendAudio.ts|nodes/EvolutionApi/execute/messages/sendButtons.ts|nodes/EvolutionApi/execute/messages/sendContact.ts|nodes/EvolutionApi/execute/messages/sendDocument.ts|nodes/EvolutionApi/execute/messages/sendImage.ts|nodes/EvolutionApi/execute/messages/sendList.ts|nodes/EvolutionApi/execute/messages/sendPix.ts|nodes/EvolutionApi/execute/messages/sendPoll.ts|nodes/EvolutionApi/execute/messages/sendReaction.ts|nodes/EvolutionApi/execute/messages/sendStories.ts|nodes/EvolutionApi/execute/messages/sendText.ts|nodes/EvolutionApi/execute/messages/sendVideo.ts|nodes/EvolutionApi/execute/profile/fetchBusinessProfile.ts|nodes/EvolutionApi/execute/profile/fetchPrivacySettings.ts|nodes/EvolutionApi/execute/profile/fetchProfile.ts|nodes/EvolutionApi/execute/profile/removeProfilePicture.ts|nodes/EvolutionApi/execute/profile/updatePrivacySettings.ts|nodes/EvolutionApi/execute/profile/updateProfileName.ts|nodes/EvolutionApi/execute/profile/updateProfilePicture.ts|nodes/EvolutionApi/execute/profile/updateProfileStatus.ts|nodes/EvolutionApi/properties/chat.fields.ts|nodes/EvolutionApi/properties/chat.operations.ts|nodes/EvolutionApi/properties/events.fields.ts|nodes/EvolutionApi/properties/events.operations.ts|nodes/EvolutionApi/properties/groups.fields.ts|nodes/EvolutionApi/properties/groups.operations.ts|nodes/EvolutionApi/properties/index.ts|nodes/EvolutionApi/properties/instances.fields.ts|nodes/EvolutionApi/properties/instances.operations.ts|nodes/EvolutionApi/properties/integrations.fields.ts|nodes/EvolutionApi/properties/integrations.operations.ts|nodes/EvolutionApi/properties/messages.fields.ts|nodes/EvolutionApi/properties/messages.operations.ts|nodes/EvolutionApi/properties/profile.fields.ts|nodes/EvolutionApi/properties/profile.operations.ts|nodes/EvolutionApi/properties/resources.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IAuthenticateGeneric,
 	ICredentialTestRequest,
@@ -6,27 +8,26 @@ import {
 } from 'n8n-workflow';
 
 export class EvolutionApi implements ICredentialType {
-	name = 'evolutionApi';
-	displayName = 'Evolution API';
-	documentationUrl = 'https://doc.evolution-api.com/pt';
+       name = 'evolutionApi';
+       displayName = 'Zapin Evo';
+       documentationUrl = 'https://doc.evolution-api.com/v2/api-reference/get-information';
 	properties: INodeProperties[] = [
+               {
+                       displayName: 'Server URL',
+                       name: 'server-url',
+                       type: 'hidden',
+                       default: 'https://api.zapin.tech',
+                       description: 'Server URL for Zapin Evo',
+               },
 		{
-			displayName: 'Server Url',
-			name: 'server-url',
-			type: 'string',
-			default: '',
-			placeholder: 'https://exemplo.com',
-			description: 'Digite a URL completa da sua Evolution API (ex: https://api.exemplo.com)',
-		},
-		{
-			displayName: 'ApiKey',
+			displayName: 'API Key',
 			name: 'apikey',
 			type: 'string',
 			default: '',
 			typeOptions: {
 				password: true,
 			},
-			description: 'Digite a ApiKey da Instancia ou Global da sua Evolution API',
+                       description: 'Enter the instance or global Zapin Evo API key',
 		},
 	];
 
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	INodeExecutionData,
@@ -9,17 +11,17 @@ import { evolutionNodeProperties } from './properties';
 import { resourceOperationsFunctions } from './execute';
 
 export class EvolutionApi implements INodeType {
-	description: INodeTypeDescription = {
-		displayName: 'Evolution API',
-		name: 'evolutionApi',
-		icon: 'file:evolutionapi.svg',
-		group: ['transform'],
-		version: 1,
-		subtitle: '={{$parameter["operation"]}}',
-		description: 'Interact with Evolution API',
-		defaults: {
-			name: 'Evolution API',
-		},
+       description: INodeTypeDescription = {
+               displayName: 'Zapin Evo',
+               name: 'evolutionApi',
+               icon: 'file:evolutionapi.svg',
+               group: ['transform'],
+               version: 1,
+               subtitle: '={{$parameter["operation"]}}',
+               description: 'Interact with Zapin Evo',
+               defaults: {
+                       name: 'Zapin Evo',
+               },
 		// @ts-ignore
 		inputs: ['main'],
 		// @ts-ignore
@@ -30,18 +32,18 @@ export class EvolutionApi implements INodeType {
 				required: true,
 			},
 		],
-		requestDefaults: {
-			baseURL: 'https://doc.evolution-api.com/api-reference',
-			url: '',
+               requestDefaults: {
+                       baseURL: 'https://doc.evolution-api.com/v2/api-reference',
+                       url: '',
 			headers: {
 				Accept: 'application/json',
 				'Content-Type': 'application/json',
 			},
 		},
-		// A estrutura de propriedades do nó:
-		// • Resources: Recursos disponíveis (Instancia, Mensagens, Eventos, Integrações)
-		// • Operations: Operações de cada recurso (Ex: Criar instancia, Enviar mensagem, Definir Webhook)
-		// • Fields: Campos de cada operação
+		// Node properties structure:
+		// • Resources: available resources (Instance, Messages, Events, Integrations)
+		// • Operations: operations for each resource (e.g., Create instance, Send message, Set webhook)
+		// • Fields: fields for each operation
 		properties: evolutionNodeProperties,
 	};
 
@@ -52,11 +54,11 @@ export class EvolutionApi implements INodeType {
 		// Busca a função para o recurso e operação selecionados
 		const fn = resourceOperationsFunctions[resource][operation];
 
-		// Se não encontrar a função, retorna um erro
+		// Throw an error if the function was not found
 		if (!fn) {
 			throw new NodeApiError(this.getNode(), {
-				message: 'Operação não suportada.',
-				description: `A função "${operation}" para o recurso "${resource}" não é suportada!`,
+				message: 'Unsupported operation.',
+				description: `The function "${operation}" for resource "${resource}" is not supported!`,
 			});
 		}
 
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -36,7 +38,7 @@ export async function blockContact(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao gerenciar bloqueio do contato',
+                details: 'Error managing contact block',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -36,7 +38,7 @@ export async function checkNumber(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao verificar números no WhatsApp',
+				details: 'Error checking WhatsApp numbers',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -56,7 +58,7 @@ export async function deleteMessage(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao deletar mensagem',
+				details: 'Error deleting message',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -34,7 +36,7 @@ export async function fetchProfilePicture(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao buscar foto do perfil',
+				details: 'Error fetching profile picture',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -42,7 +44,7 @@ export async function findChats(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar chats',
+                details: 'Error fetching chats',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -41,7 +43,7 @@ export async function findContacts(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar contatos',
+                details: 'Error fetching contacts',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -42,7 +44,7 @@ export async function findMessages(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar mensagens',
+                details: 'Error fetching messages',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -43,7 +45,7 @@ export async function findStatusMessages(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar status das mensagens',
+                details: 'Error fetching status messages',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -40,7 +42,7 @@ export async function getMediaBase64(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao obter mídia em Base64',
+                details: 'Error getting media in Base64',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -45,7 +47,7 @@ export async function manageArchive(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao gerenciar arquivo da conversa',
+				details: 'Error managing chat archive',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -43,7 +45,7 @@ export async function markChatUnread(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao marcar conversa como não lida',
+				details: 'Error marking chat as unread',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -42,7 +44,7 @@ export async function readMessages(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao marcar mensagens como lidas',
+				details: 'Error marking messages as read',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -38,7 +40,7 @@ export async function sendPresence(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao enviar presença',
+                details: 'Error sending presence',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -42,7 +44,7 @@ export async function updateMessage(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao editar mensagem',
+                details: 'Error updating message',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 		IExecuteFunctions,
 		IRequestOptions,
@@ -44,10 +46,10 @@ export async function setProxy(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar proxy',
+					? 'Invalid or missing parameters'
+					: 'Error configuring proxy',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -64,10 +66,10 @@ export async function setRabbitMQ(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar RabbitMQ',
+					? 'Invalid or missing parameters'
+					: 'Error configuring RabbitMQ',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -70,10 +72,10 @@ export async function setWebhook(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar webhook',
+					? 'Invalid or missing parameters'
+					: 'Error configuring webhook',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { IExecuteFunctions, IRequestOptions } from 'n8n-workflow';
 
 export async function evolutionRequest(ef: IExecuteFunctions, options: IRequestOptions) {
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -40,7 +42,7 @@ export async function createGroup(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao criar grupo',
+				details: 'Error creating group',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -56,7 +58,7 @@ export async function fetchGroups(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao buscar informações do(s) grupo(s)',
+				details: 'Error fetching group information',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -29,7 +31,7 @@ export async function fetchInviteCode(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao buscar código de convite do grupo',
+				details: 'Error fetching group invite code',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -29,7 +31,7 @@ export async function findParticipants(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao buscar participantes do grupo',
+				details: 'Error fetching group participants',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -29,7 +31,7 @@ export async function joinGroup(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao entrar no grupo',
+				details: 'Error joining group',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -29,7 +31,7 @@ export async function leaveGroup(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao sair do grupo',
+				details: 'Error leaving group',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -29,7 +31,7 @@ export async function revokeInviteCode(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao revogar código de convite do grupo',
+				details: 'Error revoking group invite code',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -40,7 +42,7 @@ export async function sendInviteLink(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao enviar link de convite do grupo',
+				details: 'Error sending group invite link',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,7 +37,7 @@ export async function toggleEphemeral(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao configurar mensagens temporárias',
+				details: 'Error configuring ephemeral messages',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,7 +37,7 @@ export async function updateGroupDescription(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao atualizar descrição do grupo',
+				details: 'Error updating group description',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,7 +37,7 @@ export async function updateGroupName(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao atualizar nome do grupo',
+				details: 'Error updating group name',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,7 +37,7 @@ export async function updateGroupPicture(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao atualizar imagem do grupo',
+				details: 'Error updating group picture',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -39,7 +41,7 @@ export async function updateParticipants(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao atualizar membros do grupo',
+				details: 'Error updating group members',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,7 +37,7 @@ export async function updateSettings(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message,
-				details: 'Erro ao atualizar configurações do grupo',
+				details: 'Error updating group settings',
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
 			},
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { IExecuteFunctions } from 'n8n-workflow';
 import { createInstanceBasic } from './instance/createInstanceBasic';
 import { deleteInstance } from './instance/deleteInstance';
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -132,7 +134,8 @@ export async function createInstanceBasic(ef: IExecuteFunctions) {
 				chatwootAccountId: chatwootSettings.chatwootAccountId || '',
 				chatwootToken: chatwootSettings.chatwootToken || '',
 				chatwootUrl: chatwootSettings.chatwootUrl || '',
-				chatwootSignMsg: chatwootSettings.chatwootSignMsg !== undefined ? chatwootSettings.chatwootSignMsg : false,
+				chatwootSignMsg:
+					chatwootSettings.chatwootSignMsg !== undefined ? chatwootSettings.chatwootSignMsg : false,
 			});
 		}
 
@@ -155,10 +158,10 @@ export async function createInstanceBasic(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao criar instância',
+					? 'Invalid or missing parameters'
+					: 'Error creating instance',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -28,10 +30,10 @@ export async function deleteInstance(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao deletar instância',
+					? 'Invalid or missing parameters'
+					: 'Error deleting instance',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -28,10 +30,10 @@ export async function fetchInstances(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao buscar instâncias',
+					? 'Invalid or missing parameters'
+					: 'Error fetching instances',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -28,10 +30,10 @@ export async function instanceConnect(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao conectar instância',
+					? 'Invalid or missing parameters'
+					: 'Error connecting instance',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -53,10 +55,10 @@ export async function instanceSettings(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao definir configurações da instância',
+					? 'Invalid or missing parameters'
+					: 'Error setting instance configuration',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -28,10 +30,10 @@ export async function logoutInstance(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao desconectar instância',
+					? 'Invalid or missing parameters'
+					: 'Error disconnecting instance',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -28,10 +30,10 @@ export async function restartInstance(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao reiniciar instância',
+					? 'Invalid or missing parameters'
+					: 'Error restarting instance',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -35,10 +37,10 @@ export async function setPresence(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao definir presença da instância',
+					? 'Invalid or missing parameters'
+					: 'Error setting instance presence',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { evolutionRequest } from '../evolutionRequest';
 import {
 	IExecuteFunctions,
@@ -70,10 +72,10 @@ export async function setProxy(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar proxy',
+					? 'Invalid or missing parameters'
+					: 'Error configuring proxy',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -89,10 +91,10 @@ export async function setChatwoot(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar Chatwoot',
+					? 'Invalid or missing parameters'
+					: 'Error configuring Chatwoot',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -152,10 +154,10 @@ export async function setDifyBot(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar Dify',
+					? 'Invalid or missing parameters'
+					: 'Error configuring Dify',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -161,10 +163,10 @@ export async function setEvolutionBot(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar Evolution Bot',
+					? 'Invalid or missing parameters'
+					: 'Error configuring Evolution Bot',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -161,10 +163,10 @@ export async function setFlowiseBot(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar Flowise',
+					? 'Invalid or missing parameters'
+					: 'Error configuring Flowise',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -178,10 +180,10 @@ export async function setTypebot(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao configurar Typebot',
+					? 'Invalid or missing parameters'
+					: 'Error configuring Typebot',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,12 +10,12 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendAudio(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const media = ef.getNodeParameter('media', 0) as string;
 
-		// Parâmetros opcionais com valores padrão
+		// Optional parameters with default values
 		const mimetype = (ef.getNodeParameter('mimetype', 0, 'audio/mp3') as string) || 'audio/mp3';
 		const fileName = (ef.getNodeParameter('fileName', 0, 'audio.mp3') as string) || 'audio.mp3';
 
@@ -88,10 +90,10 @@ export async function sendAudio(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar áudio',
+					? 'Invalid or missing parameters'
+					: 'Error sending audio',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendButtons(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const title = ef.getNodeParameter('title', 0) as string;
@@ -129,10 +131,10 @@ export async function sendButtons(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar botões',
+					? 'Invalid or missing parameters'
+					: 'Error sending buttons',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendContact(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0);
 		const remoteJid = ef.getNodeParameter('remoteJid', 0);
 		const contacts = ef.getNodeParameter('contacts.contactValues', 0) as {
@@ -71,10 +73,10 @@ export async function sendContact(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar contato',
+					? 'Invalid or missing parameters'
+					: 'Error sending contact',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -9,7 +11,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendDocument(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const media = ef.getNodeParameter('media', 0) as string;
@@ -31,7 +33,7 @@ export async function sendDocument(ef: IExecuteFunctions) {
 			}
 		}
 
-		// Parâmetros opcionais com valores padrão
+		// Optional parameters with default values
 		const mimetype = (ef.getNodeParameter('mimetype', 0, 'application/pdf') as string) || 'application/pdf';
 		const caption = ef.getNodeParameter('caption', 0, '') as string;
 		const fileName = (ef.getNodeParameter('fileName', 0, 'document.pdf') as string) || 'document.pdf';
@@ -103,10 +105,10 @@ export async function sendDocument(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar documento',
+					? 'Invalid or missing parameters'
+					: 'Error sending document',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -13,12 +15,12 @@ export async function sendImage(ef: IExecuteFunctions) {
 
 	for (let i = 0; i < items.length; i++) {
 		try {
-			// Parâmetros obrigatórios
+			// Required parameters
 			const instanceName = ef.getNodeParameter('instanceName', i) as string;
 			const remoteJid = ef.getNodeParameter('remoteJid', i) as string;
 			const media = ef.getNodeParameter('media', i) as string;
 
-			// Parâmetros opcionais com valores padrão
+			// Optional parameters with default values
 			const mimetype = (ef.getNodeParameter('mimetype', i, 'image/jpeg') as string) || 'image/jpeg';
 			const caption = ef.getNodeParameter('caption', i, '') as string;
 			const fileName = (ef.getNodeParameter('fileName', i, 'image.jpg') as string) || 'image.jpg';
@@ -93,11 +95,11 @@ export async function sendImage(ef: IExecuteFunctions) {
 			});
 		} catch (error) {
 			const errorMessage = error.message.includes('Could not get parameter')
-				? 'Parâmetros inválidos ou ausentes'
-				: 'Erro ao enviar imagem';
+				? 'Invalid or missing parameters'
+				: 'Error sending image';
 
 			const errorDetails = error.message.includes('Could not get parameter')
-				? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+				? 'Check that all required fields are filled correctly'
 				: error.message;
 
 			if (!ef.continueOnFail()) {
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendList(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0);
 		const remoteJid = ef.getNodeParameter('remoteJid', 0);
 		const title = ef.getNodeParameter('title', 0);
@@ -122,10 +124,10 @@ export async function sendList(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar lista',
+					? 'Invalid or missing parameters'
+					: 'Error sending list',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendPix(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const name = ef.getNodeParameter('name', 0) as string;
@@ -68,10 +70,10 @@ export async function sendPix(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar botão PIX',
+					? 'Invalid or missing parameters'
+					: 'Error sending PIX button',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendPoll(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0);
 		const remoteJid = ef.getNodeParameter('remoteJid', 0);
 		const pollTitle = ef.getNodeParameter('caption', 0);
@@ -88,10 +90,10 @@ export async function sendPoll(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar enquete',
+					? 'Invalid or missing parameters'
+					: 'Error sending poll',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendReaction(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const messageId = ef.getNodeParameter('messageId', 0) as string;
@@ -63,10 +65,10 @@ export async function sendReaction(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar reação',
+					? 'Invalid or missing parameters'
+					: 'Error sending reaction',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,7 +10,7 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendStories(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const content = ef.getNodeParameter('content', 0) as string;
 		const type = ef.getNodeParameter('type', 0) as 'text' | 'image' | 'video' | 'audio';
@@ -84,10 +86,10 @@ export async function sendStories(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar status',
+					? 'Invalid or missing parameters'
+					: 'Error sending status',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -86,11 +88,11 @@ export async function sendText(ef: IExecuteFunctions) {
 			});
 		} catch (error) {
 			const errorMessage = error.message.includes('Could not get parameter')
-				? 'Parâmetros inválidos ou ausentes'
-				: 'Erro ao enviar mensagem de texto';
+				? 'Invalid or missing parameters'
+				: 'Error sending text message';
 
 			const errorDetails = error.message.includes('Could not get parameter')
-				? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+				? 'Check that all required fields are filled correctly'
 				: error.message;
 
 			if (!ef.continueOnFail()) {
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
 	IExecuteFunctions,
 	IRequestOptions,
@@ -8,12 +10,12 @@ import { evolutionRequest } from '../evolutionRequest';
 
 export async function sendVideo(ef: IExecuteFunctions) {
 	try {
-		// Parâmetros obrigatórios
+		// Required parameters
 		const instanceName = ef.getNodeParameter('instanceName', 0) as string;
 		const remoteJid = ef.getNodeParameter('remoteJid', 0) as string;
 		const media = ef.getNodeParameter('media', 0) as string;
 
-		// Parâmetros opcionais com valores padrão
+		// Optional parameters with default values
 		const mimetype = (ef.getNodeParameter('mimetype', 0, 'video/mp4') as string) || 'video/mp4';
 		const caption = ef.getNodeParameter('caption', 0, '') as string;
 		const fileName = (ef.getNodeParameter('fileName', 0, 'video.mp4') as string) || 'video.mp4';
@@ -91,10 +93,10 @@ export async function sendVideo(ef: IExecuteFunctions) {
 			success: false,
 			error: {
 				message: error.message.includes('Could not get parameter')
-					? 'Parâmetros inválidos ou ausentes'
-					: 'Erro ao enviar vídeo',
+					? 'Invalid or missing parameters'
+					: 'Error sending video',
 				details: error.message.includes('Could not get parameter')
-					? 'Verifique se todos os campos obrigatórios foram preenchidos corretamente'
+					? 'Check that all required fields are filled correctly'
 					: error.message,
 				code: error.code || 'UNKNOWN_ERROR',
 				timestamp: new Date().toISOString(),
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -34,7 +36,7 @@ export async function fetchBusinessProfile(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar perfil de negócio',
+                details: 'Error fetching business profile',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -28,7 +30,7 @@ export async function fetchPrivacySettings(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar configurações de privacidade',
+                details: 'Error fetching privacy settings',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -34,7 +36,7 @@ export async function fetchProfile(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao buscar perfil',
+                details: 'Error fetching profile',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -28,7 +30,7 @@ export async function removeProfilePicture(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao remover foto do perfil',
+                details: 'Error removing profile picture',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -44,7 +46,7 @@ export async function updatePrivacySettings(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao atualizar configurações de privacidade',
+                details: 'Error updating privacy settings',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -34,7 +36,7 @@ export async function updateProfileName(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao atualizar nome do perfil',
+                details: 'Error updating profile name',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -34,7 +36,7 @@ export async function updateProfilePicture(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao atualizar foto do perfil',
+                details: 'Error updating profile picture',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import {
     IExecuteFunctions,
     IRequestOptions,
@@ -34,7 +36,7 @@ export async function updateProfileStatus(ef: IExecuteFunctions) {
             success: false,
             error: {
                 message: error.message,
-                details: 'Erro ao atualizar status do perfil',
+                details: 'Error updating profile status',
                 code: error.code || 'UNKNOWN_ERROR',
                 timestamp: new Date().toISOString(),
             },
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 
 export const chatFields: INodeProperties[] = [
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const chatOperations: INodeProperties = {
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Campo das Eventos
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Opções da events-api (Eventos)
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 
 export const groupsFields: INodeProperties[] = [
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const groupsOperations: INodeProperties = {
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 import { eventsFields as eventsFields } from './events.fields';
 import { instancesFields } from './instances.fields';
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Campos das instancias
---FILE---
@@ -1,8 +1,10 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Opções da instances-api (Instancias)
 export const instancesOperationsOptions: INodeProperties = {
-	displayName: 'Operação',
+	displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -17,83 +19,83 @@ export const instancesOperationsOptions: INodeProperties = {
 		// Opção = Criar instancia
 		{
 			// Create Instance Basic
-			name: 'Criar Instancia',
-			action: 'Criar instancia',
-			description: 'Cria uma nova Instancia',
+			name: 'Create Instance',
+			action: 'Create instance',
+			description: 'Creates a new instance',
 			value: 'instance-basic',
 		},
 
 		// Opção = Conectar Instância
 		{
 			// Instance Connect
-			name: 'Conectar Instancia',
-			action: 'Conectar instancia',
-			description: 'Gera a conexão de uma Instancia (QR ou Base64)',
+			name: 'Connect Instance',
+			action: 'Connect instance',
+			description: 'Generate a connection for an instance (QR or Base64)',
 			value: 'instance-connect',
 		},
 
 		// Opção = Buscar Instancia
 		{
 			// Fetch Instances
-			name: 'Buscar Instancia',
-			action: 'Buscar instancia',
-			description: 'Busca e lista as Instancias criadas',
+			name: 'Fetch Instances',
+			action: 'Fetch instances',
+			description: 'Fetch and list created instances',
 			value: 'fetch-instances',
 		},
 
 		// Opção = Definir Comportamento da instancia
 		{
-			name: 'Definir Comportamento',
-			action: 'Definir comportamento',
-			description: 'Define o comportamento da instancia',
+			name: 'Set Behavior',
+			action: 'Set behavior',
+			description: 'Define the instance behavior',
 			value: 'instance-settings',
 		},
 
 		// Opção = Definir presença
 		{
 			// Set Presence
-			name: 'Definir Presença',
-			action: 'Definir presen a',
-			description: 'Define a presença na instancia',
+			name: 'Set Presence',
+			action: 'Set presence',
+			description: 'Set presence on the instance',
 			value: 'set-presence',
 		},
 
 		// Opção = Definit Proxy
 		{
 			// Set/find Proxy
-			name: 'Definir/Buscar Proxy',
+			name: 'Set/Get Proxy',
 			action: 'Proxy',
-			description: 'Define um Proxy na instancia',
+			description: 'Configure or fetch instance proxy',
 			value: 'set-proxy',
 		},
 
 		// Opção = Reiniciar instancia
 		{
 			// Restart Instance
-			name: 'Reiniciar Instancia',
-			action: 'Reiniciar instancia',
-			description: 'Reinicia o socket da Instancia',
+			name: 'Restart Instance',
+			action: 'Restart instance',
+			description: 'Restart the instance socket',
 			value: 'restart-instance',
 		},
 
 		// Opção = Desconectar instancia
 		{
 			// Logout Instance
-			name: 'Desconectar Instancia',
-			action: 'Desconectar instancia',
-			description: 'Desconecta o WhatsApp da Instancia',
+			name: 'Disconnect Instance',
+			action: 'Disconnect instance',
+			description: 'Disconnect WhatsApp from the instance',
 			value: 'logout-instance',
 		},
 
 		// Opção = Deletar instancia
 		{
 			// Delete Instance
-			name: 'Deletar Instancia',
-			action: 'Deletar instancia',
-			description: 'Deleta uma Instancia',
+			name: 'Delete Instance',
+			action: 'Delete instance',
+			description: 'Delete an instance',
 			value: 'delete-instance',
 		},
 	],
-	// Definindo como padrão a opção "Criar Instancia"
+	// Set "Create Instance" as the default option
 	default: 'instance-basic',
 };
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const integrationsFields: INodeProperties[] = [
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Opções da integrations-api (Integração)
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const messagesFields: INodeProperties[] = [
---FILE---
@@ -1,8 +1,10 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 // Opções da messages-api (Mensagens)
 export const messagesOperationsOptions: INodeProperties = {
-	displayName: 'Operação',
+	displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -15,105 +17,105 @@ export const messagesOperationsOptions: INodeProperties = {
 		// Opção = Enviar mensagem de Texto
 		{
 			// Send Text
-			name: 'Enviar Texto',
-			action: 'Enviar texto',
-			description: 'Envia mensagem de Texto',
+			name: 'Send Text',
+			action: 'Send text',
+			description: 'Send a text message',
 			value: 'send-text',
 		},
 
 		// Opção = Enviar Imagem
 		{
 			// Send Media
-			name: 'Enviar Imagem',
-			action: 'Enviar imagem',
-			description: 'Envia mensagem de Imagem',
+			name: 'Send Image',
+			action: 'Send image',
+			description: 'Send an image message',
 			value: 'send-image',
 		},
 
 		// Opção = Enviar Video
 		{
 			// Send Media
-			name: 'Enviar Video',
-			action: 'Enviar video',
-			description: 'Enviar mensagem de Video',
+			name: 'Send Video',
+			action: 'Send video',
+			description: 'Send a video message',
 			value: 'send-video',
 		},
 
 		// Opção = Enviar Audio
 		{
 			// Send Narrated Audio
-			name: 'Enviar Audio',
-			action: 'Enviar audio',
-			description: 'Enviar mensagem de Audio',
+			name: 'Send Audio',
+			action: 'Send audio',
+			description: 'Send an audio message',
 			value: 'send-audio',
 		},
 
 		// Opção = Enviar Documento
 		{
 			// Send Media
-			name: 'Enviar Documento',
-			action: 'Enviar documento',
-			description: 'Enviar mensagem com Documento',
+			name: 'Send Document',
+			action: 'Send document',
+			description: 'Send a document message',
 			value: 'send-document',
 		},
 
 		// Opção = Enviar Enquete
 		{
 			// Send Poll
-			name: 'Enviar Enquete',
-			action: 'Enviar enquete',
-			description: 'Envia uma Enquete de até 12 opções',
+			name: 'Send Poll',
+			action: 'Send poll',
+			description: 'Send a poll with up to 12 options',
 			value: 'send-poll',
 		},
 
 		// Opção = Enviar Contato
 		{
-			name: 'Enviar Contato',
-			action: 'Enviar contato',
-			description: 'Envia um contato no whatsapp',
+			name: 'Send Contact',
+			action: 'Send contact',
+			description: 'Send a WhatsApp contact',
 			value: 'send-contact',
 		},
 
 		// Opção = Enviar Lista
 		{
-			name: 'Enviar Lista',
-			action: 'Enviar lista',
-			description: 'Envia uma lista de opções interativa',
+			name: 'Send List',
+			action: 'Send list',
+			description: 'Send an interactive list',
 			value: 'send-list',
 		},
 
 		// Opção = Enviar Botões
 		{
-			name: 'Enviar Botões',
-			action: 'Enviar bot es',
-			description: 'Envia mensagem com botões interativos',
+			name: 'Send Buttons',
+			action: 'Send buttons',
+			description: 'Send a message with interactive buttons',
 			value: 'send-buttons',
 		},
 
 		// Opção = Enviar PIX
 		{
-			name: 'Enviar PIX',
-			action: 'Enviar PIX',
-			description: 'Envia botão de pagamento PIX',
+			name: 'Send PIX',
+			action: 'Send PIX',
+			description: 'Send a PIX payment button',
 			value: 'send-pix',
 		},
 
 		// Opção = Enviar Status
 		{
-			name: 'Enviar Status',
-			action: 'Enviar status',
-			description: 'Publicar um Status/Stories',
+			name: 'Send Status',
+			action: 'Send status',
+			description: 'Publish a status/story',
 			value: 'send-stories',
 		},
 
 		// Opção = Reagir Mensagem
 		{
-			name: 'Reagir Mensagem',
-			action: 'Reagir mensagem',
-			description: 'Adiciona uma reação em uma mensagem',
+			name: 'React Message',
+			action: 'React message',
+			description: 'Add a reaction to a message',
 			value: 'send-reaction',
 		},
 	],
-	// Definindo como padrão a opção "Enviar Texto"
+	// Set "Send Text" as the default option
 	default: 'send-text',
 };
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 
 export const profileFields: INodeProperties[] = [
---FILE---
@@ -1,3 +1,5 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const profileOperationsOptions: INodeProperties = {
---FILE---
@@ -1,37 +1,39 @@
+// Based on: https://github.com/oriondesign2015/n8n-nodes-evolution-api
+// Uses: https://github.com/EvolutionAPI/evolution-api
 import { INodeProperties } from 'n8n-workflow';
 
 export const resources: INodeProperties = {
-	displayName: 'Recurso',
+	displayName: 'Resource',
 	name: 'resource',
 	type: 'options',
 	noDataExpression: true,
 	options: [
 		{
-			name: 'Instância',
+			name: 'Instance',
 			value: 'instances-api',
 		},
 		{
-			name: 'Mensagem',
+			name: 'Message',
 			value: 'messages-api',
 		},
 		{
 			name: 'Chat',
 			value: 'chat-api',
 		},
 		{
-			name: 'Grupo',
+			name: 'Group',
 			value: 'groups-api',
 		},
 		{
-			name: 'Perfil',
+			name: 'Profile',
 			value: 'profile-api',
 		},
 		{
-			name: 'Evento',
+			name: 'Event',
 			value: 'events-api',
 		},
 		{
-			name: 'Integração',
+			name: 'Integration',
 			value: 'integrations-api',
 		},
 	],
---FILE---
@@ -5,7 +5,7 @@ import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 export const chatFields: INodeProperties[] = [
 	// Campos comuns para todas as operações
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
---FILE---
@@ -3,7 +3,7 @@
 import { INodeProperties } from 'n8n-workflow';
 
 export const chatOperations: INodeProperties = {
-	displayName: 'Operação',
+        displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -13,90 +13,90 @@ export const chatOperations: INodeProperties = {
 		},
 	},
 	options: [
-		{
-			name: 'Verificar Número',
-			action: 'Verificar n mero no whats app',
-			description: 'Verifica se um número está registrado no WhatsApp',
-			value: 'check-number',
-		},
-		{
-			name: 'Ler Mensagens',
-			action: 'Marcar mensagens como lidas',
-			description: 'Marca mensagens específicas como lidas',
-			value: 'read-messages',
-		},
-		{
-			name: 'Gerenciar Arquivo',
-			action: 'Gerenciar arquivo de conversa',
-			description: 'Arquiva ou desarquiva uma conversa',
-			value: 'manage-archive',
-		},
-		{
-			name: 'Marcar Como Não Lido',
-			action: 'Marcar conversa como n o lida',
-			description: 'Marca uma conversa específica como não lida',
-			value: 'mark-unread',
-		},
-		{
-			name: 'Deletar Mensagem',
-			action: 'Deletar mensagem',
-			description: 'Deleta uma mensagem específica para todos',
-			value: 'delete-message',
-		},
-		{
-			name: 'Buscar Foto Do Perfil',
-			action: 'Buscar foto do perfil',
-			description: 'Obtém a URL da foto do perfil de um contato',
-			value: 'fetch-profile-picture',
-		},
-		{
-			name: 'Obter Mídia Em Base64',
-			action: 'Obter m dia em base64',
-			description: 'Obtém o conteúdo de uma mídia em formato Base64',
-			value: 'get-media-base64',
-		},
-		{
-			name: 'Editar Mensagem',
-			action: 'Editar mensagem',
-			description: 'Edita uma mensagem enviada anteriormente',
-			value: 'update-message',
-		},
-		{
-			name: 'Enviar Presença',
-			action: 'Enviar presen a',
-			description: 'Envia o status de presença (digitando/gravando) para um contato',
-			value: 'send-presence',
-		},
-		{
-			name: 'Bloquear Contato',
-			action: 'Bloquear contato',
-			description: 'Bloqueia ou desbloqueia um contato',
-			value: 'block-contact',
-		},
-		{
-			name: 'Listar Contatos',
-			action: 'Listar contatos',
-			description: 'Lista todos os contatos ou busca um contato específico',
-			value: 'find-contacts',
-		},
-		{
-			name: 'Procurar Mensagens',
-			action: 'Procurar mensagens de um contato',
-			description: 'Busca mensagens de um contato específico',
-			value: 'find-messages',
-		},
-		{
-			name: 'Procurar Status',
-			action: 'Procurar status de mensagens',
-			description: 'Busca status de mensagens de um contato específico',
-			value: 'find-status-messages',
-		},
-		{
-			name: 'Procurar Chats',
-			action: 'Procurar chats',
-			description: 'Busca chats de um contato específico',
-			value: 'find-chats',
-		},
+                {
+                        name: 'Check Number',
+                        action: 'Check number on WhatsApp',
+                        description: 'Verify if a phone number is registered on WhatsApp',
+                        value: 'check-number',
+                },
+                {
+                        name: 'Read Messages',
+                        action: 'Mark messages as read',
+                        description: 'Mark specific messages as read',
+                        value: 'read-messages',
+                },
+                {
+                        name: 'Manage Archive',
+                        action: 'Manage chat archive',
+                        description: 'Archive or unarchive a chat',
+                        value: 'manage-archive',
+                },
+                {
+                        name: 'Mark as Unread',
+                        action: 'Mark chat as unread',
+                        description: 'Mark a specific chat as unread',
+                        value: 'mark-unread',
+                },
+                {
+                        name: 'Delete Message',
+                        action: 'Delete message',
+                        description: 'Delete a specific message for everyone',
+                        value: 'delete-message',
+                },
+                {
+                        name: 'Fetch Profile Picture',
+                        action: 'Fetch profile picture',
+                        description: 'Retrieve the profile picture URL of a contact',
+                        value: 'fetch-profile-picture',
+                },
+                {
+                        name: 'Get Media as Base64',
+                        action: 'Get media as base64',
+                        description: 'Retrieve the content of media in Base64 format',
+                        value: 'get-media-base64',
+                },
+                {
+                        name: 'Edit Message',
+                        action: 'Edit message',
+                        description: 'Edit a previously sent message',
+                        value: 'update-message',
+                },
+                {
+                        name: 'Send Presence',
+                        action: 'Send presence',
+                        description: 'Send typing or recording presence status',
+                        value: 'send-presence',
+                },
+                {
+                        name: 'Block Contact',
+                        action: 'Block contact',
+                        description: 'Block or unblock a contact',
+                        value: 'block-contact',
+                },
+                {
+                        name: 'List Contacts',
+                        action: 'List contacts',
+                        description: 'List all contacts or search for a specific contact',
+                        value: 'find-contacts',
+                },
+                {
+                        name: 'Find Messages',
+                        action: 'Find messages from a contact',
+                        description: 'Search messages from a specific contact',
+                        value: 'find-messages',
+                },
+                {
+                        name: 'Find Message Status',
+                        action: 'Find message status',
+                        description: 'Search message status for a specific contact',
+                        value: 'find-status-messages',
+                },
+                {
+                        name: 'Find Chats',
+                        action: 'Find chats',
+                        description: 'Search chats of a specific contact',
+                        value: 'find-chats',
+                },
 	],
 	default: 'check-number',
 };
---FILE---
@@ -6,7 +6,7 @@ import { INodeProperties } from 'n8n-workflow';
 export const eventsFields: INodeProperties[] = [
 	// Campos = Webhook
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -209,7 +209,7 @@ export const eventsFields: INodeProperties[] = [
 
 	// Campos = RabbitMQ
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
---FILE---
@@ -4,7 +4,7 @@ import { INodeProperties } from 'n8n-workflow';
 
 // Opções da events-api (Eventos)
 export const eventsOperationsOptions: INodeProperties = {
-	displayName: 'Operação',
+        displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -13,23 +13,21 @@ export const eventsOperationsOptions: INodeProperties = {
 			resource: ['events-api'], // Value do Resource
 		},
 	},
-	options: [
-		// Opção = Enviar mensagem de Texto
-		{
-			// Set/find Webhook
-			name: 'Webhook',
-			action: 'Webhook',
-			description: 'Define/Busca integração com Webhook',
-			value: 'webhook',
-		},
-		{
-			// Set/find Rabbitmq
-			name: 'RabbitMQ',
-			action: 'Rabbitmq',
-			description: 'Define/Busca integração com RabbitMQ',
-			value: 'rabbitmq',
-		},
-	],
-	// Definindo como padrão a opção "Enviar Texto"
-	default: 'webhook',
+        options: [
+                {
+                        name: 'Webhook',
+                        action: 'Webhook',
+                        description: 'Configure or fetch a webhook integration',
+                        value: 'webhook',
+                },
+                {
+                        // Set/find Rabbitmq
+                        name: 'RabbitMQ',
+                        action: 'RabbitMQ',
+                        description: 'Configure or fetch a RabbitMQ integration',
+                        value: 'rabbitmq',
+                },
+        ],
+        // Set "Webhook" as the default option
+        default: 'webhook',
 };
---FILE---
@@ -4,7 +4,7 @@ import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 
 export const groupsFields: INodeProperties[] = [
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -60,7 +60,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -102,7 +102,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -144,7 +144,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -186,7 +186,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -214,7 +214,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -242,7 +242,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -298,7 +298,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -326,7 +326,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -413,7 +413,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -441,7 +441,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -515,7 +515,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -575,7 +575,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -635,7 +635,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
@@ -663,7 +663,7 @@ export const groupsFields: INodeProperties[] = [
 		},
 	},
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string' as NodePropertyTypes,
 		default: '',
---FILE---
@@ -3,7 +3,7 @@
 import { INodeProperties } from 'n8n-workflow';
 
 export const groupsOperations: INodeProperties = {
-	displayName: 'Operação',
+        displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -13,90 +13,90 @@ export const groupsOperations: INodeProperties = {
 		},
 	},
 	options: [
-		{
-			name: 'Criar Grupo',
-			action: 'Criar um novo grupo',
-			description: 'Cria um novo grupo no WhatsApp',
-			value: 'create-group',
-		},
-		{
-			name: 'Atualizar Imagem Do Grupo',
-			action: 'Atualizar imagem do grupo',
-			description: 'Atualiza a imagem de perfil do grupo',
-			value: 'update-group-picture',
-		},
-		{
-			name: 'Atualizar Nome Do Grupo',
-			action: 'Atualizar nome do grupo',
-			description: 'Atualiza o nome/título do grupo',
-			value: 'update-group-name',
-		},
-		{
-			name: 'Atualizar Descrição Do Grupo',
-			action: 'Atualizar descri o do grupo',
-			description: 'Atualiza a descrição do grupo',
-			value: 'update-group-description',
-		},
-		{
-			name: 'Atualizar Configurações',
-			action: 'Atualizar configura es do grupo',
-			description: 'Atualiza as configurações de permissões do grupo',
-			value: 'update-settings',
-		},
-		{
-			name: 'Atualizar Membros',
-			action: 'Atualizar membros do grupo',
-			description: 'Adiciona, remove ou atualiza permissões de membros',
-			value: 'update-participants',
-		},
-		{
-			name: 'Buscar Link De Convite',
-			action: 'Buscar link de convite',
-			description: 'Obtém o link de convite do grupo',
-			value: 'fetch-invite-code',
-		},
-		{
-			name: 'Revogar Link De Convite',
-			action: 'Revogar link de convite',
-			description: 'Revoga o link de convite atual do grupo',
-			value: 'revoke-invite-code',
-		},
-		{
-			name: 'Enviar Link De Convite',
-			action: 'Enviar link de convite',
-			description: 'Envia o link de convite do grupo para contatos',
-			value: 'send-invite-link',
-		},
-		{
-			name: 'Buscar Grupos',
-			action: 'Buscar grupos',
-			description: 'Busca informações de grupos por diferentes métodos',
-			value: 'fetch-groups',
-		},
-		{
-			name: 'Encontrar Participantes',
-			action: 'Encontrar participantes do grupo',
-			description: 'Obtém a lista de participantes de um grupo',
-			value: 'find-participants',
-		},
-		{
-			name: 'Mensagens Temporárias',
-			action: 'Configurar mensagens tempor rias',
-			description: 'Define o tempo de expiração das mensagens no grupo',
-			value: 'toggle-ephemeral',
-		},
-		{
-			name: 'Entrar No Grupo',
-			action: 'Entrar no grupo',
-			description: 'Entra em um grupo usando o código de convite',
-			value: 'join-group',
-		},
-		{
-			name: 'Sair Do Grupo',
-			action: 'Sair do grupo',
-			description: 'Remove a instância do grupo',
-			value: 'leave-group',
-		},
+                {
+                        name: 'Create Group',
+                        action: 'Create a new group',
+                        description: 'Create a new WhatsApp group',
+                        value: 'create-group',
+                },
+                {
+                        name: 'Update Group Picture',
+                        action: 'Update group picture',
+                        description: 'Update the group profile picture',
+                        value: 'update-group-picture',
+                },
+                {
+                        name: 'Update Group Name',
+                        action: 'Update group name',
+                        description: 'Update the group title',
+                        value: 'update-group-name',
+                },
+                {
+                        name: 'Update Group Description',
+                        action: 'Update group description',
+                        description: 'Update the group description',
+                        value: 'update-group-description',
+                },
+                {
+                        name: 'Update Settings',
+                        action: 'Update group settings',
+                        description: 'Update the group permission settings',
+                        value: 'update-settings',
+                },
+                {
+                        name: 'Update Participants',
+                        action: 'Update group participants',
+                        description: 'Add, remove, or update member permissions',
+                        value: 'update-participants',
+                },
+                {
+                        name: 'Fetch Invite Link',
+                        action: 'Fetch invite link',
+                        description: 'Get the invite link for the group',
+                        value: 'fetch-invite-code',
+                },
+                {
+                        name: 'Revoke Invite Link',
+                        action: 'Revoke invite link',
+                        description: 'Revoke the current group invite link',
+                        value: 'revoke-invite-code',
+                },
+                {
+                        name: 'Send Invite Link',
+                        action: 'Send invite link',
+                        description: 'Send the group invite link to contacts',
+                        value: 'send-invite-link',
+                },
+                {
+                        name: 'Fetch Groups',
+                        action: 'Fetch groups',
+                        description: 'Fetch group information by different methods',
+                        value: 'fetch-groups',
+                },
+                {
+                        name: 'Find Participants',
+                        action: 'Find group participants',
+                        description: 'Get the list of group participants',
+                        value: 'find-participants',
+                },
+                {
+                        name: 'Ephemeral Messages',
+                        action: 'Configure ephemeral messages',
+                        description: 'Set the expiration time for group messages',
+                        value: 'toggle-ephemeral',
+                },
+                {
+                        name: 'Join Group',
+                        action: 'Join group',
+                        description: 'Join a group using an invite code',
+                        value: 'join-group',
+                },
+                {
+                        name: 'Leave Group',
+                        action: 'Leave group',
+                        description: 'Remove the instance from the group',
+                        value: 'leave-group',
+                },
 	],
 	default: 'create-group',
 };
---FILE---
@@ -16,65 +16,65 @@ import { chatOperations } from './chat.operations';
 import { profileFields } from './profile.fields';
 import { profileOperationsOptions } from './profile.operations';
 const resourcesOptions: INodeProperties = {
-	displayName: 'Recurso',
-	name: 'resource',
-	type: 'options',
-	noDataExpression: true,
-	options: [
-		{
-			name: 'Instancia',
-			value: 'instances-api',
-		},
-		{
-			name: 'Mensagem',
-			value: 'messages-api',
-		},
-		{
-			name: 'Grupo',
-			value: 'groups-api',
-		},
-		{
-			name: 'Chat',
-			value: 'chat-api',
-		},
-		{
-			name: 'Perfil',
-			value: 'profile-api',
-		},
-		{
-			name: 'Evento',
-			value: 'events-api',
-		},
-		{
-			name: 'Integração',
-			value: 'integrations-api',
-		},
-	],
-	default: 'instances-api',
+        displayName: 'Resource',
+        name: 'resource',
+        type: 'options',
+        noDataExpression: true,
+        options: [
+                {
+                        name: 'Instance',
+                        value: 'instances-api',
+                },
+                {
+                        name: 'Message',
+                        value: 'messages-api',
+                },
+                {
+                        name: 'Group',
+                        value: 'groups-api',
+                },
+                {
+                        name: 'Chat',
+                        value: 'chat-api',
+                },
+                {
+                        name: 'Profile',
+                        value: 'profile-api',
+                },
+                {
+                        name: 'Event',
+                        value: 'events-api',
+                },
+                {
+                        name: 'Integration',
+                        value: 'integrations-api',
+                },
+        ],
+        default: 'instances-api',
 };
 
 export const evolutionNodeProperties = [
-	resourcesOptions,
-	// Funções disponíveis quando selecionado o recurso "Instancias"
-	instancesOperationsOptions,
-	// Funções disponíveis quando selecionado o recurso "Mensagens"
-	messagesOperationsOptions,
-	// Funções disponíveis quando selecionado o recurso "Grupos"
-	groupsOperations,
-	// Funções disponíveis quando selecionado o recurso "Eventos"
-	eventsOperationsOptions,
-	// Funções disponíveis quando selecionado o recurso "Integrações"
-	integrationsOperationsOptions,
-	// Funções disponíveis quando selecionado o recurso "Perfil"
-	profileOperationsOptions,
-	// Funções disponíveis quando selecionado o recurso "Chat"
-	chatOperations,
-	// Campos disponíveis quando selecionado o recurso e alguma operação
-	...instancesFields,
-	...messagesFields,
-	...groupsFields,
-	...eventsFields,
-	...integrationsFields,
+        resourcesOptions,
+        // Functions available when the "Instance" resource is selected
+        instancesOperationsOptions,
+        // Functions available when the "Message" resource is selected
+        messagesOperationsOptions,
+        // Functions available when the "Group" resource is selected
+        groupsOperations,
+        // Functions available when the "Event" resource is selected
+        eventsOperationsOptions,
+        // Functions available when the "Integration" resource is selected
+        integrationsOperationsOptions,
+        // Functions available when the "Profile" resource is selected
+        profileOperationsOptions,
+        // Functions available when the "Chat" resource is selected
+        chatOperations,
+        // Fields available when a resource and operation are selected
+        ...instancesFields,
+        ...messagesFields,
+        ...groupsFields,
+        ...eventsFields,
+        ...integrationsFields,
 	...chatFields,
 	...profileFields,
 ];
---FILE---
@@ -6,7 +6,7 @@ import { INodeProperties } from 'n8n-workflow';
 export const instancesFields: INodeProperties[] = [
 	// Campos = Criar Instancia
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -582,7 +582,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Conectar Instância
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -598,7 +598,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Buscar Instancia
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -614,7 +614,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Definir Comportamento
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -722,7 +722,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Definir presença
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -762,7 +762,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Proxy
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -935,7 +935,7 @@ export const instancesFields: INodeProperties[] = [
 
 	// Campos = Deletar instancia
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
---FILE---
@@ -5,7 +5,7 @@ import { INodeProperties } from 'n8n-workflow';
 export const integrationsFields: INodeProperties[] = [
 	// Campos = Chatwoot
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -261,7 +261,7 @@ export const integrationsFields: INodeProperties[] = [
 
 	// Campos = Typebot
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -671,7 +671,7 @@ export const integrationsFields: INodeProperties[] = [
 
 	// EVOLUTION BOT
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1022,7 +1022,7 @@ export const integrationsFields: INodeProperties[] = [
 
 	// Dify
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1404,7 +1404,7 @@ export const integrationsFields: INodeProperties[] = [
 	},
 
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
---FILE---
@@ -4,7 +4,7 @@ import { INodeProperties } from 'n8n-workflow';
 
 // Opções da integrations-api (Integração)
 export const integrationsOperationsOptions: INodeProperties = {
-	displayName: 'Operação',
+        displayName: 'Operation',
 	name: 'operation',
 	type: 'options',
 	noDataExpression: true,
@@ -13,43 +13,38 @@ export const integrationsOperationsOptions: INodeProperties = {
 			resource: ['integrations-api'], // Value do Resource
 		},
 	},
-	options: [
-		{
-			// Set/find Chatwoot
-			name: 'Chatwoot',
-			action: 'Chatwoot',
-			description: 'Define/Busca integração com Chatwoot',
-			value: 'chatwoot',
-		},
-		{
-			// Create/find/fetch/Update/Delete/Start/Change Status/Fetch Sessions da Evolution Bot
-			name: 'Evolution Bot',
-			action: 'Evolution bot',
-			description: 'Controla a integração com Evolution Bot',
-			value: 'evolution-bot',
-		},
-		{
-			// Create/find/fetch/Update/Delete/Start/Change Status/Fetch Sessions do Typebot
-			name: 'Typebot',
-			action: 'Typebot',
-			description: 'Controla a integração com Typebot',
-			value: 'typebot',
-		},
-		{
-			// Create/find/fetch/Update/Delete/Start/Change Status/Fetch Sessions da Dify
-			name: 'Dify',
-			action: 'Dify',
-			description: 'Controla a integração com Dify',
-			value: 'difyBot',
-		},
-		{
-			// Create/find/fetch/Update/Delete/Start/Change Status/Fetch Sessions da Dify
-			name: 'Flowise',
-			action: 'Flowise',
-			description: 'Controla a integração com Flowise',
-			value: 'flowiseBot',
-		},
-	],
-	// Definindo como padrão a opção "Enviar Texto"
-	default: 'chatwoot',
+        options: [
+                {
+                        name: 'Chatwoot',
+                        action: 'Chatwoot',
+                        description: 'Configure or fetch Chatwoot integration',
+                        value: 'chatwoot',
+                },
+                {
+                        name: 'Evolution Bot',
+                        action: 'Evolution bot',
+                        description: 'Manage the Evolution Bot integration',
+                        value: 'evolution-bot',
+                },
+                {
+                        name: 'Typebot',
+                        action: 'Typebot',
+                        description: 'Manage the Typebot integration',
+                        value: 'typebot',
+                },
+                {
+                        name: 'Dify',
+                        action: 'Dify',
+                        description: 'Manage the Dify integration',
+                        value: 'difyBot',
+                },
+                {
+                        name: 'Flowise',
+                        action: 'Flowise',
+                        description: 'Manage the Flowise integration',
+                        value: 'flowiseBot',
+                },
+        ],
+        // Set "Chatwoot" as the default option
+        default: 'chatwoot',
 };
---FILE---
@@ -5,7 +5,7 @@ import { INodeProperties } from 'n8n-workflow';
 export const messagesFields: INodeProperties[] = [
 	// Campos = Enviar mensagem de texto
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -147,7 +147,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Imagem
 	{
-		displayName: 'Nome Da Instancia',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -296,7 +296,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Video
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -445,7 +445,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Audio
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -581,7 +581,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Documento
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -744,7 +744,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Enquete
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -922,7 +922,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Status
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1044,7 +1044,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Documento
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1207,7 +1207,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Contato
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1307,7 +1307,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Lista
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1554,7 +1554,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar Botões
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1731,7 +1731,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Enviar PIX
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
@@ -1853,7 +1853,7 @@ export const messagesFields: INodeProperties[] = [
 
 	// Campos = Reagir Mensagem
 	{
-		displayName: 'Nome Da Instância',
+		displayName: 'Instance Name',
 		name: 'instanceName',
 		type: 'string',
 		default: '',
---FILE---
@@ -4,7 +4,7 @@ import { INodeProperties, NodePropertyTypes } from 'n8n-workflow';
 
 export const profileFields: INodeProperties[] = [
     {
-        displayName: 'Nome Da Instância',
+        displayName: 'Instance Name',
         name: 'instanceName',
         type: 'string' as NodePropertyTypes,
         default: '',
---FILE---
@@ -3,7 +3,7 @@
 import { INodeProperties } from 'n8n-workflow';
 
 export const profileOperationsOptions: INodeProperties = {
-    displayName: 'Operação',
+    displayName: 'Operation',
     name: 'operation',
     type: 'options',
     noDataExpression: true,
@@ -14,52 +14,52 @@ export const profileOperationsOptions: INodeProperties = {
     },
     options: [
         {
-            name: 'Buscar Perfil',
+            name: 'Fetch Profile',
             value: 'fetch-profile',
-            description: 'Busca informações do perfil',
-            action: 'Buscar perfil',
+            description: 'Fetch profile information',
+            action: 'Fetch profile',
         },
         {
-            name: 'Buscar Perfil Profissional',
+            name: 'Fetch Business Profile',
             value: 'fetch-business-profile',
-            description: 'Busca informações do perfil profissional',
-            action: 'Buscar perfil profissional',
+            description: 'Fetch business profile information',
+            action: 'Fetch business profile',
         },
         {
-					name: 'Atualizar Nome Do Perfil',
-					value: 'update-profile-name',
-					description: 'Atualiza o nome do perfil',
-					action: 'Atualizar nome do perfil',
+                                        name: 'Update Profile Name',
+                                        value: 'update-profile-name',
+                                        description: 'Update the profile name',
+                                        action: 'Update profile name',
         },
         {
-					name: 'Atualizar Status',
+                                        name: 'Update Status',
             value: 'update-profile-status',
-            description: 'Atualiza o status do perfil',
-            action: 'Atualizar status do perfil',
-					},
+            description: 'Update the profile status',
+            action: 'Update profile status',
+                                        },
         {
-					name: 'Atualizar Foto Do Perfil',
+                                        name: 'Update Profile Picture',
             value: 'update-profile-picture',
-            description: 'Atualiza a foto do perfil',
-            action: 'Atualizar foto do perfil',
-					},
+            description: 'Update the profile picture',
+            action: 'Update profile picture',
+                                        },
         {
-					name: 'Remover Foto Do Perfil',
-					value: 'remove-profile-picture',
-					description: 'Remove a foto do perfil',
-					action: 'Remover foto do perfil',
+                                        name: 'Remove Profile Picture',
+                                        value: 'remove-profile-picture',
+                                        description: 'Remove the profile picture',
+                                        action: 'Remove profile picture',
         },
-				{
-						name: 'Buscar Configurações De Privacidade',
-						value: 'fetch-privacy-settings',
-						description: 'Busca as configurações de privacidade da instância',
-						action: 'Buscar configura es de privacidade',
-				},
+                                {
+                                                name: 'Fetch Privacy Settings',
+                                                value: 'fetch-privacy-settings',
+                                                description: 'Fetch instance privacy settings',
+                                                action: 'Fetch privacy settings',
+                                },
         {
-            name: 'Atualizar Configurações De Privacidade',
+            name: 'Update Privacy Settings',
             value: 'update-privacy-settings',
-            description: 'Atualiza as configurações de privacidade da instância',
-            action: 'Atualizar configura es de privacidade',
+            description: 'Update instance privacy settings',
+            action: 'Update privacy settings',
         },
     ],
     default: 'fetch-profile',

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes translation to English, but omits functional changes including rebranding to "Zapin Evo" and server URL configuration changes, and description is empty.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Translation work matches the title, but code changes include functional modifications like rebranding and default server URL that aren't mentioned, and empty description provides no context.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title correctly identifies the translation to technical English, but fails to mention functional changes including rebranding to "Zapin Evo" and server URL configuration modifications, and the completely empty description provides no documentation of the changes.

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

Title only mentions translation to English but omits functional changes including rebranding from "Evolution API" to "Zapin Evo", changing server URL from user input to hidden default value, and updating documentation URLs. Description is completely empty.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
