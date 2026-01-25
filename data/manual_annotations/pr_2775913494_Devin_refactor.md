# PR Annotation: 2775913494

## 📊 PR Metadata

- **PR ID:** 2775913494
- **PR Number:** #38546
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/appsmithorg/appsmith/pull/38546

## 📈 Code Change Statistics

- **Files Changed:** 172
  - Source files: 163
  - Test files: 7
  - Doc files: 1
  - Config files: 1
- **Lines:** +1645 / -1314 (total churn: 2959)
- **File types:** .ts:136|.tsx:34|.json:1|.txt:1

---

## 📝 PR Title

```
refactor: separate type definitions into dedicated .types.ts files
```

## 📄 PR Description (Body)

```
Link to Devin run: https://app.devin.ai/sessions/361d4708104a4996b81b7c9c8f63d0ce
```

---

## 📁 Files Changed

app/client/.devin/todo.txt|app/client/circular_deps.json|app/client/src/IDE/Components/FileTab/FileTab.tsx|app/client/src/IDE/Components/FileTab/FileTab.types.tsx|app/client/src/IDE/Components/Sidebar/SidebarButton/SidebarButton.tsx|app/client/src/IDE/Components/Sidebar/SidebarButton/SidebarButton.types.tsx|app/client/src/PluginActionEditor/components/PluginActionForm/PluginActionForm.tsx|app/client/src/PluginActionEditor/components/PluginActionForm/components/UQIEditor/FormRender.tsx|app/client/src/PluginActionEditor/components/PluginActionResponse/components/DatasourceTab/DatasourceSelector/index.tsx|app/client/src/PluginActionEditor/components/PluginActionSettings/index.tsx|app/client/src/actions/autoLayoutActions.ts|app/client/src/actions/controlActions.tsx|app/client/src/actions/jsPaneActions.ts|app/client/src/actions/metaWidgetActions.ts|app/client/src/actions/pluginActionActions.ts|app/client/src/api/ActionAPI.tsx|app/client/src/api/Api.ts|app/client/src/api/Api.types.ts|app/client/src/api/PageApi.tsx|app/client/src/api/PageApi.types.tsx|app/client/src/api/PluginApi.ts|app/client/src/api/PluginApi.types.ts|app/client/src/api/TemplatesApi.ts|app/client/src/api/TemplatesApi.types.ts|app/client/src/ce/PluginActionEditor/hooks/useBlockExecution.ts|app/client/src/ce/entities/DataTree/types.ts|app/client/src/ce/navigation/FocusElements/AppIDE.ts|app/client/src/ce/reducers/index.tsx|app/client/src/components/editorComponents/EditorContextProvider.tsx|app/client/src/entities/DataTree/dataTreeFactory.ts|app/client/src/entities/DataTree/dataTreeWidget.ts|app/client/src/pages/Editor/QueryEditor/Editor.tsx|app/client/src/pages/Editor/QueryEditor/EditorJSONtoForm.tsx|app/client/src/pages/Editor/QueryEditor/helpers.tsx|app/client/src/reducers/entityReducers/appReducer.ts|app/client/src/reducers/entityReducers/appReducer.types.ts|app/client/src/reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.test.ts|app/client/src/reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.ts|app/client/src/reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.types.ts|app/client/src/reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.test.ts|app/client/src/reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.ts|app/client/src/reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.types.ts|app/client/src/reducers/entityReducers/canvasWidgetsReducer.ts|app/client/src/reducers/entityReducers/canvasWidgetsReducer.types.ts|app/client/src/reducers/entityReducers/canvasWidgetsStructureReducer.ts|app/client/src/reducers/entityReducers/canvasWidgetsStructureReducer.types.ts|app/client/src/reducers/entityReducers/datasourceReducer.ts|app/client/src/reducers/entityReducers/datasourceReducer.types.ts|app/client/src/reducers/entityReducers/metaReducer/index.ts|app/client/src/reducers/entityReducers/metaReducer/index.types.ts|app/client/src/reducers/entityReducers/metaWidgetsReducer.ts|app/client/src/reducers/entityReducers/metaWidgetsReducer.types.ts|app/client/src/reducers/entityReducers/pageListReducer.tsx|app/client/src/reducers/entityReducers/pageListReducer.types.ts|app/client/src/reducers/entityReducers/pluginsReducer.ts|app/client/src/reducers/entityReducers/pluginsReducer.types.ts|app/client/src/reducers/evaluationReducers/dependencyReducer.ts|app/client/src/reducers/evaluationReducers/dependencyReducer.types.ts|app/client/src/reducers/evaluationReducers/formEvaluationReducer.ts|app/client/src/reducers/evaluationReducers/formEvaluationReducer.types.ts|app/client/src/reducers/evaluationReducers/loadingEntitiesReducer.ts|app/client/src/reducers/evaluationReducers/loadingEntitiesReducer.types.ts|app/client/src/reducers/evaluationReducers/treeReducer.ts|app/client/src/reducers/evaluationReducers/treeReducer.types.ts|app/client/src/reducers/evaluationReducers/triggerReducer.ts|app/client/src/reducers/evaluationReducers/triggerReducer.types.ts|app/client/src/reducers/lintingReducers/lintErrorsReducers.ts|app/client/src/reducers/lintingReducers/lintErrorsReducers.types.ts|app/client/src/reducers/uiReducers/actionSelectorReducer.ts|app/client/src/reducers/uiReducers/actionSelectorReducer.types.ts|app/client/src/reducers/uiReducers/activeFieldEditorReducer.ts|app/client/src/reducers/uiReducers/activeFieldEditorReducer.types.ts|app/client/src/reducers/uiReducers/appSettingsPaneReducer.ts|app/client/src/reducers/uiReducers/appSettingsPaneReducer.types.ts|app/client/src/reducers/uiReducers/appThemingReducer.ts|app/client/src/reducers/uiReducers/appThemingReducer.types.ts|app/client/src/reducers/uiReducers/appViewReducer.tsx|app/client/src/reducers/uiReducers/appViewReducer.types.tsx|app/client/src/reducers/uiReducers/authReducer.ts|app/client/src/reducers/uiReducers/authReducer.types.ts|app/client/src/reducers/uiReducers/autoHeightReducer.ts|app/client/src/reducers/uiReducers/autoHeightReducer.types.ts|app/client/src/reducers/uiReducers/buildingBlockReducer.ts|app/client/src/reducers/uiReducers/buildingBlockReducer.types.ts|app/client/src/reducers/uiReducers/canvasSelectionReducer.types.ts|app/client/src/reducers/uiReducers/crudInfoModalReducer.ts|app/client/src/reducers/uiReducers/crudInfoModalReducer.types.ts|app/client/src/reducers/uiReducers/datasourceNameReducer.ts|app/client/src/reducers/uiReducers/datasourceNameReducer.types.ts|app/client/src/reducers/uiReducers/datasourcePaneReducer.ts|app/client/src/reducers/uiReducers/datasourcePaneReducer.types.ts|app/client/src/reducers/uiReducers/debuggerReducer.ts|app/client/src/reducers/uiReducers/debuggerReducer.types.ts|app/client/src/reducers/uiReducers/dragResizeReducer.ts|app/client/src/reducers/uiReducers/dragResizeReducer.types.ts|app/client/src/reducers/uiReducers/errorReducer.tsx|app/client/src/reducers/uiReducers/errorReducer.types.ts|app/client/src/reducers/uiReducers/focusHistoryReducer.ts|app/client/src/reducers/uiReducers/focusHistoryReducer.types.ts|app/client/src/reducers/uiReducers/gitSyncReducer.ts|app/client/src/reducers/uiReducers/gitSyncReducer.types.ts|app/client/src/reducers/uiReducers/globalSearchReducer.ts|app/client/src/reducers/uiReducers/globalSearchReducer.types.ts|app/client/src/reducers/uiReducers/helpReducer.ts|app/client/src/reducers/uiReducers/helpReducer.types.ts|app/client/src/reducers/uiReducers/ideReducer.ts|app/client/src/reducers/uiReducers/ideReducer.types.ts|app/client/src/reducers/uiReducers/importReducer.ts|app/client/src/reducers/uiReducers/importReducer.types.ts|app/client/src/reducers/uiReducers/jsObjectNameReducer.tsx|app/client/src/reducers/uiReducers/jsObjectNameReducer.types.tsx|app/client/src/reducers/uiReducers/jsPaneReducer.ts|app/client/src/reducers/uiReducers/jsPaneReducer.types.ts|app/client/src/reducers/uiReducers/layoutConversionReducer.ts|app/client/src/reducers/uiReducers/layoutConversionReducer.types.ts|app/client/src/reducers/uiReducers/libraryReducer.ts|app/client/src/reducers/uiReducers/libraryReducer.types.ts|app/client/src/reducers/uiReducers/mainCanvasReducer.types.ts|app/client/src/reducers/uiReducers/modalActionReducer.ts|app/client/src/reducers/uiReducers/modalActionReducer.types.ts|app/client/src/reducers/uiReducers/oneClickBindingReducer.ts|app/client/src/reducers/uiReducers/oneClickBindingReducer.types.ts|app/client/src/reducers/uiReducers/propertyPaneReducer.tsx|app/client/src/reducers/uiReducers/propertyPaneReducer.types.ts|app/client/src/reducers/uiReducers/reflowReducer.ts|app/client/src/reducers/uiReducers/reflowReducer.types.ts|app/client/src/reducers/uiReducers/releasesReducer.types.ts|app/client/src/reducers/uiReducers/tableFilterPaneReducer.tsx|app/client/src/reducers/uiReducers/tableFilterPaneReducer.types.ts|app/client/src/reducers/uiReducers/templateReducer.ts|app/client/src/reducers/uiReducers/templateReducer.types.ts|app/client/src/reducers/uiReducers/themeReducer.ts|app/client/src/reducers/uiReducers/themeReducer.types.ts|app/client/src/reducers/uiReducers/tourReducer.ts|app/client/src/reducers/uiReducers/tourReducer.types.ts|app/client/src/sagas/ApiPaneSagas.ts|app/client/src/sagas/BuildingBlockSagas/BuildingBlockAdditionSagas.ts|app/client/src/sagas/BuildingBlockSagas/tests/fixtures.ts|app/client/src/sagas/CanvasSagas/SelectionCanvasSagas.ts|app/client/src/sagas/CommunityTemplatesSagas.tsx|app/client/src/sagas/DebuggerSagas.ts|app/client/src/sagas/ModalSagas.ts|app/client/src/sagas/PluginSagas.ts|app/client/src/sagas/QueryPaneSagas.ts|app/client/src/sagas/ReplaySaga.ts|app/client/src/sagas/TemplatesSagas.ts|app/client/src/sagas/WidgetBlueprintSagas.ts|app/client/src/sagas/WidgetEnhancementHelpers.ts|app/client/src/sagas/WidgetOperationSagas.tsx|app/client/src/sagas/WidgetOperationUtils.test.ts|app/client/src/sagas/WidgetSelectUtils.test.ts|app/client/src/sagas/autoHeightSagas/helpers.ts|app/client/src/sagas/autoHeightSagas/widgets.ts|app/client/src/sagas/selectors.tsx|app/client/src/selectors/dataTreeSelectors.ts|app/client/src/selectors/debuggerSelectors.test.ts|app/client/src/selectors/debuggerSelectors.tsx|app/client/src/selectors/propertyPaneSelectors.tsx|app/client/src/selectors/widgetEnhancementSelectors.ts|app/client/src/utils/WidgetPropsUtils.tsx|app/client/src/utils/editorContextUtils.ts|app/client/src/utils/metaWidgetState.ts|app/client/src/utils/reflowHookUtils.ts|app/client/src/utils/widgetRenderUtils.test.ts|app/client/src/utils/widgetRenderUtils.tsx|app/client/src/widgets/BaseWidget.tsx|app/client/src/widgets/ListWidgetV2/widget/index.tsx|app/client/src/workers/Evaluation/ReplayDSL.ts|app/client/src/workers/Evaluation/fns/resetWidget.ts|app/client/src/workers/Evaluation/handlers/evalTree.ts|app/client/src/workers/Evaluation/replayUtils.ts|app/client/src/workers/Evaluation/types.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,28 @@
+- [x] src/reducers/entityReducers/metaReducer/index.ts
+- [x] src/reducers/entityReducers/appReducer.ts
+- [x] src/reducers/entityReducers/canvasWidgetsStructureReducer.ts
+- [x] src/reducers/entityReducers/pluginsReducer.ts
+- [x] src/reducers/entityReducers/datasourceReducer.ts
+- [x] src/reducers/entityReducers/canvasWidgetsReducer.ts
+- [x] src/reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.ts
+- [x] src/reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.ts
+- [x] src/reducers/entityReducers/metaWidgetsReducer.ts
+- [x] src/reducers/entityReducers/pageListReducer.tsx
+- [x] src/reducers/evaluationReducers/dependencyReducer.ts
+- [x] src/reducers/evaluationReducers/loadingEntitiesReducer.ts
+- [x] src/reducers/evaluationReducers/formEvaluationReducer.ts
+- [x] src/reducers/evaluationReducers/triggerReducer.ts
+- [x] src/reducers/evaluationReducers/treeReducer.ts
+- [x] src/reducers/uiReducers/gitSyncReducer.ts
+- [x] src/reducers/uiReducers/themeReducer.ts
+- [x] src/reducers/uiReducers/activeFieldEditorReducer.ts
+- [x] src/reducers/uiReducers/actionSelectorReducer.ts
+- [x] src/reducers/uiReducers/focusHistoryReducer.ts
+- [x] src/reducers/lintingReducers/lintErrorsReducers.ts
+- [x] src/api/types.ts
+- [x] src/api/PluginApi.ts
+- [x] src/api/Api.ts
+- [x] src/api/TemplatesApi.ts
+- [x] src/api/PageApi.tsx
+- [x] src/IDE/Components/Sidebar/SidebarButton/SidebarButton.tsx
+- [x] src/IDE/Components/FileTab/FileTab.tsx
---FILE---
@@ -1,21 +1,10 @@
 import React from "react";
-
 import clsx from "classnames";
-
 import { Icon } from "@appsmith/ads";
 import { sanitizeString } from "utils/URLUtils";
-
 import * as Styled from "./styles";
 import { DATA_TEST_ID } from "./constants";
-
-export interface FileTabProps {
-  isActive: boolean;
-  title: string;
-  onClick: () => void;
-  onClose: (e: React.MouseEvent) => void;
-  children: React.ReactNode;
-  onDoubleClick?: () => void;
-}
+import type { FileTabProps } from "./FileTab.types";
 
 export const FileTab = ({
   children,
---FILE---
@@ -0,0 +1,10 @@
+import type { MouseEvent, ReactNode } from "react";
+
+export interface FileTabProps {
+  isActive: boolean;
+  title: string;
+  onClick: () => void;
+  onClose: (e: MouseEvent) => void;
+  children: ReactNode;
+  onDoubleClick?: () => void;
+}
---FILE---
@@ -1,29 +1,8 @@
 import React, { useCallback } from "react";
 import { Flex, Icon, Text, Tooltip } from "@appsmith/ads";
 import styled from "styled-components";
-
 import { Condition } from "../../../enums";
-
-const ConditionConfig: Record<Condition, { icon: string; color: string }> = {
-  [Condition.Warn]: {
-    icon: "warning",
-    color: "#ffe283",
-  },
-  // TODO add this information for further conditions
-  // Error: { color: "", icon: "" },
-  // Success: { color: "", icon: "" },
-};
-
-export interface SidebarButtonProps {
-  title?: string;
-  testId: string;
-  selected: boolean;
-  icon: string;
-  onClick: (urlSuffix: string) => void;
-  urlSuffix: string;
-  tooltip?: string;
-  condition?: Condition;
-}
+import { ConditionConfig, type SidebarButtonProps } from "./SidebarButton.types";
 
 const Container = styled(Flex)`
   justify-content: center;
---FILE---
@@ -0,0 +1,22 @@
+import { Condition } from "../../../enums";
+
+export const ConditionConfig: Record<Condition, { icon: string; color: string }> = {
+  [Condition.Warn]: {
+    icon: "warning",
+    color: "#ffe283",
+  },
+  // TODO add this information for further conditions
+  // Error: { color: "", icon: "" },
+  // Success: { color: "", icon: "" },
+};
+
+export interface SidebarButtonProps {
+  title?: string;
+  testId: string;
+  selected: boolean;
+  icon: string;
+  onClick: (urlSuffix: string) => void;
+  urlSuffix: string;
+  tooltip?: string;
+  condition?: Condition;
+}
---FILE---
@@ -2,7 +2,7 @@ import React from "react";
 import { Flex } from "@appsmith/ads";
 import { useChangeActionCall } from "./hooks/useChangeActionCall";
 import { usePluginActionContext } from "../../PluginActionContext";
-import { UIComponentTypes } from "api/PluginApi";
+import { UIComponentTypes } from "api/PluginApi.types";
 import APIEditorForm from "./components/ApiEditor";
 import GraphQLEditorForm from "./components/GraphQLEditor";
 import UQIEditorForm from "./components/UQIEditor";
---FILE---
@@ -7,10 +7,10 @@ import {
 } from "ee/constants/messages";
 import { Tag } from "@blueprintjs/core";
 import styled from "styled-components";
-import { UIComponentTypes } from "api/PluginApi";
+import { UIComponentTypes } from "api/PluginApi.types";
 import log from "loglevel";
 import * as Sentry from "@sentry/react";
-import type { FormEvalOutput } from "reducers/evaluationReducers/formEvaluationReducer";
+import type { FormEvalOutput } from "reducers/evaluationReducers/formEvaluationReducer.types";
 import {
   checkIfSectionCanRender,
   checkIfSectionIsEnabled,
---FILE---
@@ -1,5 +1,6 @@
 import React from "react";
-import { UIComponentTypes, type Plugin } from "api/PluginApi";
+import { UIComponentTypes } from "api/PluginApi.types";
+import type { Plugin } from "api/PluginApi.types";
 import ApiDatasourceSelector from "./ApiDatasourceSelector";
 import QueryDatasourceSelector from "./QueryDatasourceSelector";
 import {
---FILE---
@@ -1,5 +1,5 @@
 import React from "react";
-import { UIComponentTypes } from "api/PluginApi";
+import { UIComponentTypes } from "api/PluginApi.types";
 import { usePluginActionContext } from "../../PluginActionContext";
 import ApiSettings from "./ApiSettings";
 import QuerySettings from "./QuerySettings";
---FILE---
@@ -1,10 +1,8 @@
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { LayoutSystemTypes } from "layoutSystems/types";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type {
-  CONVERSION_STATES,
-  SnapshotDetails,
-} from "reducers/uiReducers/layoutConversionReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import { CONVERSION_STATES } from "reducers/uiReducers/layoutConversionReducer.types";
+import type { SnapshotDetails } from "reducers/uiReducers/layoutConversionReducer.types";
 
 /**
  * Calculate size and position changes owing to minSizes and flex wrap.
---FILE---
@@ -3,7 +3,7 @@ import type {
   ReduxActionType,
 } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { UpdateWidgetsPayload } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { UpdateWidgetsPayload } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type { DynamicPath } from "utils/DynamicBindingUtils";
 
 export const updateWidgetPropertyRequest = (
---FILE---
@@ -8,10 +8,8 @@ import type {
   SetFunctionPropertyPayload,
 } from "ee/api/JSActionAPI";
 import type { EventLocation } from "ee/utils/analyticsUtilTypes";
-import type {
-  JSEditorTab,
-  JSPaneDebuggerState,
-} from "reducers/uiReducers/jsPaneReducer";
+import { JSEditorTab } from "reducers/uiReducers/jsPaneReducer.types";
+import type { JSPaneDebuggerState } from "reducers/uiReducers/jsPaneReducer.types";
 import type { JSUpdate } from "../utils/JSPaneUtils";
 
 export const createNewJSCollection = (
---FILE---
@@ -4,7 +4,7 @@ import type {
   DeleteMetaWidgetsPayload,
   ModifyMetaWidgetPayload,
   UpdateMetaWidgetPropertyPayload,
-} from "reducers/entityReducers/metaWidgetsReducer";
+} from "reducers/entityReducers/metaWidgetsReducer.types";
 
 export const modifyMetaWidgets = (payload: ModifyMetaWidgetPayload) => ({
   type: ReduxActionTypes.MODIFY_META_WIDGETS,
---FILE---
@@ -14,7 +14,7 @@ import type {
 import { ActionExecutionContext } from "entities/Action";
 import { batchAction } from "actions/batchActions";
 import type { ExecuteErrorPayload } from "constants/AppsmithActionConstants/ActionConstants";
-import type { ModalInfo } from "reducers/uiReducers/modalActionReducer";
+import type { ModalInfo } from "reducers/uiReducers/modalActionReducer.types";
 import type { ApiResponse } from "api/ApiResponses";
 import type { JSCollection } from "entities/JSCollection";
 import type { ErrorActionPayload } from "sagas/ErrorSagas";
---FILE---
@@ -1,5 +1,5 @@
 import type React from "react";
-import type { HttpMethod } from "api/Api";
+import type { HttpMethod } from "api/Api.types";
 import API from "api/Api";
 import type { ApiResponse } from "./ApiResponses";
 import { DEFAULT_EXECUTE_ACTION_TIMEOUT_MS } from "ee/constants/ApiConstants";
---FILE---
@@ -1,5 +1,5 @@
 import axios from "axios";
-import type { AxiosInstance, AxiosRequestConfig } from "axios";
+import type { AxiosInstance, AxiosRequestConfig } from "./Api.types";
 import {
   apiRequestInterceptor,
   apiFailureResponseInterceptor,
@@ -139,6 +139,4 @@ class Api {
   }
 }
 
-export type HttpMethod = "GET" | "POST" | "PUT" | "DELETE" | "PATCH";
-
 export default Api;
---FILE---
@@ -0,0 +1,6 @@
+import type { AxiosInstance, AxiosRequestConfig } from "axios";
+
+export type HttpMethod = "GET" | "POST" | "PUT" | "DELETE" | "PATCH";
+
+// Re-export for backward compatibility
+export type { AxiosInstance, AxiosRequestConfig };
---FILE---
@@ -2,184 +2,29 @@ import Api from "api/Api";
 import type { ApiResponse } from "./ApiResponses";
 import type { AxiosPromise, CancelTokenSource } from "axios";
 import axios from "axios";
-import type {
-  LayoutOnLoadActionErrors,
-  PageAction,
-} from "constants/AppsmithActionConstants/ActionConstants";
-import type { DSLWidget } from "WidgetProvider/constants";
 import type { FetchApplicationResponse } from "ee/api/ApplicationApi";
-import type { APP_MODE } from "entities/App";
-
-export interface FetchPageRequest {
-  pageId: string;
-  isFirstLoad?: boolean;
-  handleResponseLater?: boolean;
-  migrateDSL?: boolean;
-  pageWithMigratedDsl?: FetchPageResponse;
-}
-
-export interface FetchPublishedPageRequest {
-  pageId: string;
-  bustCache?: boolean;
-}
-
-export interface SavePageRequest {
-  dsl: DSLWidget;
-  layoutId: string;
-  pageId: string;
-  applicationId: string;
-}
-
-export interface PageLayout {
-  id: string;
-  dsl: Partial<DSLWidget>;
-  layoutOnLoadActions: PageAction[][];
-  layoutActions: PageAction[];
-  layoutOnLoadActionErrors?: LayoutOnLoadActionErrors[];
-}
-
-export interface PageLayoutsRequest {
-  layoutId: string;
-  pageId: string;
-  layout: {
-    dsl: DSLWidget;
-  };
-}
-
-export interface FetchPageResponseData {
-  isDefault?: boolean;
-  isHidden?: boolean;
-  id: string;
-  baseId: string;
-  name: string;
-  slug: string;
-  applicationId: string;
-  layouts: Array<PageLayout>;
-  lastUpdatedTime: number;
-  customSlug?: string;
-  userPermissions?: string[];
-  layoutOnLoadActionErrors?: LayoutOnLoadActionErrors[];
-}
-
-export type FetchPublishedPageResponseData = FetchPageResponseData;
-
-export interface SavePageResponseData {
-  id: string;
-  layoutOnLoadActions: PageAction[][];
-  dsl: Partial<DSLWidget>;
-  messages: string[];
-  actionUpdates: Array<{
-    executeOnLoad: boolean;
-    id: string;
-    name: string;
-    collectionId?: string;
-  }>;
-  layoutOnLoadActionErrors?: Array<LayoutOnLoadActionErrors>;
-}
-
-export interface CreatePageRequest {
-  applicationId: string;
-  name: string;
-  layouts: Partial<PageLayout>[];
-}
-
-export interface UpdatePageRequest {
-  pageId: string;
-  name?: string;
-  isHidden?: boolean;
-  customSlug?: string;
-}
-
-export interface UpdatePageResponse {
-  id: string;
-  baseId: string;
-  name: string;
-  slug: string;
-  customSlug?: string;
-  applicationId: string;
-  layouts: Array<PageLayout>;
-  isHidden: boolean;
-  lastUpdatedTime: number;
-  defaultResources: unknown[];
-}
-
-export interface SetPageOrderRequest {
-  order: number;
-  pageId: string;
-  applicationId: string;
-}
-
-export type CreatePageResponse = ApiResponse;
-
-export interface FetchPageListResponseData {
-  pages: Array<{
-    id: string;
-    baseId: string;
-    name: string;
-    isDefault: boolean;
-    isHidden?: boolean;
-    layouts: Array<PageLayout>;
-    slug: string;
-    userPermissions?: string[];
-    description?: string;
-  }>;
-  workspaceId: string;
-}
-
-export interface DeletePageRequest {
-  pageId: string;
-}
-
-export interface ClonePageRequest {
-  pageId: string;
-}
-
-export interface UpdateWidgetNameRequest {
-  pageId: string;
-  layoutId: string;
-  newName: string;
-  oldName: string;
-}
-
-export interface GenerateTemplatePageRequest {
-  pageId: string;
-  tableName: string;
-  datasourceId: string;
-  applicationId: string;
-  columns?: string[];
-  searchColumn?: string;
-  mode?: string;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  pluginSpecificParams?: Record<any, any>;
-}
-
-export interface GenerateTemplatePageResponseData {
-  id: string;
-  name: string;
-  applicationId: string;
-  layouts: Array<PageLayout>;
-}
-
-export type SavePageResponse = ApiResponse<SavePageResponseData>;
-
-export type FetchPageListResponse = ApiResponse<FetchPageListResponseData>;
-
-export type UpdateWidgetNameResponse = ApiResponse<PageLayout>;
-
-export type GenerateTemplatePageRequestResponse =
-  ApiResponse<GenerateTemplatePageResponseData>;
-
-export type FetchPageResponse = ApiResponse<FetchPageResponseData>;
-
-export type FetchPublishedPageResponse =
-  ApiResponse<FetchPublishedPageResponseData>;
-
-export interface FetchAppAndPagesRequest {
-  applicationId?: string | null;
-  pageId?: string | null;
-  mode: APP_MODE;
-}
+import type {
+  FetchPageRequest,
+  FetchPublishedPageRequest,
+  SavePageRequest,
+  PageLayout,
+  PageLayoutsRequest,
+  SavePageResponse,
+  CreatePageRequest,
+  UpdatePageRequest,
+  UpdatePageResponse,
+  SetPageOrderRequest,
+  DeletePageRequest,
+  ClonePageRequest,
+  UpdateWidgetNameRequest,
+  GenerateTemplatePageRequest,
+  FetchPageResponse,
+  FetchPublishedPageResponse,
+  FetchPageListResponse,
+  UpdateWidgetNameResponse,
+  GenerateTemplatePageRequestResponse,
+  FetchAppAndPagesRequest,
+} from "./PageApi.types";
 
 class PageApi extends Api {
   static url = "v1/pages";
---FILE---
@@ -0,0 +1,171 @@
+import type { ApiResponse } from "./ApiResponses";
+import type { AxiosPromise } from "axios";
+import type {
+  LayoutOnLoadActionErrors,
+  PageAction,
+} from "../constants/AppsmithActionConstants/ActionConstants";
+import type { DSLWidget } from "../WidgetProvider/constants";
+import type { FetchApplicationResponse } from "../ee/api/ApplicationApi";
+import type { APP_MODE } from "../entities/App";
+
+export interface FetchPageRequest {
+  pageId: string;
+  isFirstLoad?: boolean;
+  handleResponseLater?: boolean;
+  migrateDSL?: boolean;
+  pageWithMigratedDsl?: FetchPageResponse;
+}
+
+export interface FetchPublishedPageRequest {
+  pageId: string;
+  bustCache?: boolean;
+}
+
+export interface SavePageRequest {
+  dsl: DSLWidget;
+  layoutId: string;
+  pageId: string;
+  applicationId: string;
+}
+
+export interface PageLayout {
+  id: string;
+  dsl: Partial<DSLWidget>;
+  layoutOnLoadActions: PageAction[][];
+  layoutActions: PageAction[];
+  layoutOnLoadActionErrors?: LayoutOnLoadActionErrors[];
+}
+
+export interface PageLayoutsRequest {
+  layoutId: string;
+  pageId: string;
+  layout: {
+    dsl: DSLWidget;
+  };
+}
+
+export interface FetchPageResponseData {
+  isDefault?: boolean;
+  isHidden?: boolean;
+  id: string;
+  baseId: string;
+  name: string;
+  slug: string;
+  applicationId: string;
+  layouts: Array<PageLayout>;
+  lastUpdatedTime: number;
+  customSlug?: string;
+  userPermissions?: string[];
+  layoutOnLoadActionErrors?: LayoutOnLoadActionErrors[];
+}
+
+export type FetchPublishedPageResponseData = FetchPageResponseData;
+
+export interface SavePageResponseData {
+  id: string;
+  layoutOnLoadActions: PageAction[][];
+  dsl: Partial<DSLWidget>;
+  messages: string[];
+  actionUpdates: Array<{
+    executeOnLoad: boolean;
+    id: string;
+    name: string;
+    collectionId?: string;
+  }>;
+  layoutOnLoadActionErrors?: Array<LayoutOnLoadActionErrors>;
+}
+
+export interface CreatePageRequest {
+  applicationId: string;
+  name: string;
+  layouts: Partial<PageLayout>[];
+}
+
+export interface UpdatePageRequest {
+  pageId: string;
+  name?: string;
+  isHidden?: boolean;
+  customSlug?: string;
+}
+
+export interface UpdatePageResponse {
+  id: string;
+  baseId: string;
+  name: string;
+  slug: string;
+  customSlug?: string;
+  applicationId: string;
+  layouts: Array<PageLayout>;
+  isHidden: boolean;
+  lastUpdatedTime: number;
+  defaultResources: unknown[];
+}
+
+export interface SetPageOrderRequest {
+  order: number;
+  pageId: string;
+  applicationId: string;
+}
+
+export type CreatePageResponse = ApiResponse;
+
+export interface FetchPageListResponseData {
+  pages: Array<{
+    id: string;
+    baseId: string;
+    name: string;
+    isDefault: boolean;
+    isHidden?: boolean;
+    layouts: Array<PageLayout>;
+    slug: string;
+    userPermissions?: string[];
+    description?: string;
+  }>;
+  workspaceId: string;
+}
+
+export interface DeletePageRequest {
+  pageId: string;
+}
+
+export interface ClonePageRequest {
+  pageId: string;
+}
+
+export interface UpdateWidgetNameRequest {
+  pageId: string;
+  layoutId: string;
+  newName: string;
+  oldName: string;
+}
+
+export interface GenerateTemplatePageRequest {
+  pageId: string;
+  tableName: string;
+  datasourceId: string;
+  applicationId: string;
+  columns?: string[];
+  searchColumn?: string;
+  mode?: string;
+  pluginSpecificParams?: Record<any, any>;
+}
+
+export interface GenerateTemplatePageResponseData {
+  id: string;
+  name: string;
+  applicationId: string;
+  layouts: Array<PageLayout>;
+}
+
+export type SavePageResponse = ApiResponse<SavePageResponseData>;
+export type FetchPageListResponse = ApiResponse<FetchPageListResponseData>;
+export type UpdateWidgetNameResponse = ApiResponse<PageLayout>;
+export type GenerateTemplatePageRequestResponse = ApiResponse<GenerateTemplatePageResponseData>;
+export type FetchPageResponse = ApiResponse<FetchPageResponseData>;
+export type FetchPublishedPageResponse = ApiResponse<FetchPublishedPageResponseData>;
+
+export interface FetchAppAndPagesRequest {
+  applicationId?: string | null;
+  pageId?: string | null;
+  mode: APP_MODE;
+}
---FILE---
@@ -1,63 +1,14 @@
 import Api from "api/Api";
-import type { AxiosPromise } from "axios";
-import type { ApiResponse } from "api/ApiResponses";
-import type { PluginPackageName, PluginType } from "entities/Action";
-import type { DependencyMap } from "utils/DynamicBindingUtils";
 import { FILE_UPLOAD_TRIGGER_TIMEOUT_MS } from "ee/constants/ApiConstants";
-
-export type PluginId = string;
-export type GenerateCRUDEnabledPluginMap = Record<PluginId, PluginPackageName>;
-
-export enum UIComponentTypes {
-  DbEditorForm = "DbEditorForm",
-  UQIDbEditorForm = "UQIDbEditorForm",
-  ApiEditorForm = "ApiEditorForm",
-  JsEditorForm = "JsEditorForm",
-  GraphQLEditorForm = "GraphQLEditorForm",
-}
-
-export enum DatasourceComponentTypes {
-  RestAPIDatasourceForm = "RestAPIDatasourceForm",
-  AutoForm = "AutoForm",
-}
-export interface Plugin {
-  id: string;
-  name: string;
-  type: PluginType;
-  packageName: PluginPackageName;
-  iconLocation?: string;
-  uiComponent: UIComponentTypes;
-  datasourceComponent: DatasourceComponentTypes;
-  allowUserDatasources?: boolean;
-  templates: Record<string, string>;
-  responseType?: "TABLE" | "JSON";
-  documentationLink?: string;
-  generateCRUDPageComponent?: string;
-  // We need to know if the plugin requires a datasource (Eg Workflows plugin does not require a datasource to create queries)
-  requiresDatasource: boolean;
-}
-
-export interface PluginFormPayload {
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  form: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  editor: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  setting: any[];
-  dependencies: DependencyMap;
-  formButton: string[];
-}
-
-export interface DefaultPlugin {
-  id: string;
-  name: string;
-  packageName: string;
-  iconLocation?: string;
-  allowUserDatasources?: boolean;
-}
+import type {
+  ApiResponse,
+  AxiosPromise,
+  Plugin,
+  PluginFormPayload,
+  DefaultPlugin,
+  UIComponentTypes,
+  DatasourceComponentTypes,
+} from "./PluginApi.types";
 
 class PluginsApi extends Api {
   static url = "v1/plugins";
---FILE---
@@ -0,0 +1,61 @@
+import type { AxiosPromise } from "axios";
+import type { ApiResponse } from "api/ApiResponses";
+import type { PluginPackageName, PluginType } from "entities/Action";
+import type { DependencyMap } from "utils/DynamicBindingUtils";
+
+export type PluginId = string;
+export type GenerateCRUDEnabledPluginMap = Record<PluginId, PluginPackageName>;
+
+export enum UIComponentTypes {
+  DbEditorForm = "DbEditorForm",
+  UQIDbEditorForm = "UQIDbEditorForm",
+  ApiEditorForm = "ApiEditorForm",
+  JsEditorForm = "JsEditorForm",
+  GraphQLEditorForm = "GraphQLEditorForm",
+}
+
+export enum DatasourceComponentTypes {
+  RestAPIDatasourceForm = "RestAPIDatasourceForm",
+  AutoForm = "AutoForm",
+}
+
+export interface Plugin {
+  id: string;
+  name: string;
+  type: PluginType;
+  packageName: PluginPackageName;
+  iconLocation?: string;
+  uiComponent: UIComponentTypes;
+  datasourceComponent: DatasourceComponentTypes;
+  allowUserDatasources?: boolean;
+  templates: Record<string, string>;
+  responseType?: "TABLE" | "JSON";
+  documentationLink?: string;
+  generateCRUDPageComponent?: string;
+  requiresDatasource: boolean;
+}
+
+export interface PluginFormPayload {
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  form: any[];
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  editor: any[];
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  setting: any[];
+  dependencies: DependencyMap;
+  formButton: string[];
+}
+
+export interface DefaultPlugin {
+  id: string;
+  name: string;
+  packageName: string;
+  iconLocation?: string;
+  allowUserDatasources?: boolean;
+}
+
+// Re-export types for backward compatibility
+export type { AxiosPromise, ApiResponse, PluginPackageName, PluginType, DependencyMap };
---FILE---
@@ -1,66 +1,5 @@
-import type { AxiosPromise } from "axios";
+import type { AxiosPromise, Template, FetchTemplatesResponse, FetchTemplateResponse, ImportTemplateResponse, TemplateFiltersResponse, PublishCommunityTemplateRequest, PublishCommunityTemplateResponse } from "./TemplatesApi.types";
 import Api from "api/Api";
-import type { ApiResponse } from "./ApiResponses";
-import type { WidgetType } from "constants/WidgetConstants";
-import type {
-  ApplicationResponsePayload,
-  ApplicationPagePayload,
-} from "ee/api/ApplicationApi";
-import type { Datasource } from "entities/Datasource";
-
-export interface Template {
-  id: string;
-  userPermissions: string[];
-  title: string;
-  description: string;
-  appUrl: string;
-  gifUrl: string;
-  screenshotUrls: string[];
-  widgets: WidgetType[];
-  functions: string[];
-  useCases: string[];
-  datasources: string[];
-  pages: ApplicationPagePayload[];
-  allowPageImport: boolean;
-  templateGridColumnSize?: number;
-  templateGridRowSize?: number;
-}
-
-export type FetchTemplatesResponse = ApiResponse<Template[]>;
-export type FilterKeys = "widgets" | "datasources";
-
-export type FetchTemplateResponse = ApiResponse<Template>;
-
-export type ImportTemplateResponse = ApiResponse<{
-  isPartialImport: boolean;
-  unConfiguredDatasourceList: Datasource[];
-  application: ApplicationResponsePayload;
-}>;
-
-export interface TemplateFiltersResponse extends ApiResponse {
-  data: {
-    functions: string[];
-    useCases?: string[];
-  };
-}
-
-export interface PublishCommunityTemplateRequest {
-  applicationId: string;
-  workspaceId: string;
-  branchName: string;
-  title: string;
-  headline: string;
-  description: string;
-  useCases: string[];
-  authorEmail: string;
-}
-
-export type PublishCommunityTemplateResponse = ApiResponse<{
-  isPublic: boolean;
-  forkingEnabled: boolean;
-  isCommunityTemplate: boolean;
-  modifiedAt: string;
-}>;
 
 class TemplatesAPI extends Api {
   static baseUrl = "v1";
---FILE---
@@ -0,0 +1,64 @@
+import type { AxiosPromise } from "axios";
+import type { ApiResponse } from "./ApiResponses";
+import type { WidgetType } from "../constants/WidgetConstants";
+import type {
+  ApplicationResponsePayload,
+  ApplicationPagePayload,
+} from "../ee/api/ApplicationApi";
+import type { Datasource } from "../entities/Datasource";
+
+export interface Template {
+  id: string;
+  userPermissions: string[];
+  title: string;
+  description: string;
+  appUrl: string;
+  gifUrl: string;
+  screenshotUrls: string[];
+  widgets: WidgetType[];
+  functions: string[];
+  useCases: string[];
+  datasources: string[];
+  pages: ApplicationPagePayload[];
+  allowPageImport: boolean;
+  templateGridColumnSize?: number;
+  templateGridRowSize?: number;
+}
+
+export type FetchTemplatesResponse = ApiResponse<Template[]>;
+export type FilterKeys = "widgets" | "datasources";
+export type FetchTemplateResponse = ApiResponse<Template>;
+
+export type ImportTemplateResponse = ApiResponse<{
+  isPartialImport: boolean;
+  unConfiguredDatasourceList: Datasource[];
+  application: ApplicationResponsePayload;
+}>;
+
+export interface TemplateFiltersResponse extends ApiResponse {
+  data: {
+    functions: string[];
+    useCases?: string[];
+  };
+}
+
+export interface PublishCommunityTemplateRequest {
+  applicationId: string;
+  workspaceId: string;
+  branchName: string;
+  title: string;
+  headline: string;
+  description: string;
+  useCases: string[];
+  authorEmail: string;
+}
+
+export type PublishCommunityTemplateResponse = ApiResponse<{
+  isPublic: boolean;
+  forkingEnabled: boolean;
+  isCommunityTemplate: boolean;
+  modifiedAt: string;
+}>;
+
+// Re-export imported types for backward compatibility
+export type { AxiosPromise, ApiResponse, WidgetType, ApplicationResponsePayload, ApplicationPagePayload, Datasource };
---FILE---
@@ -2,7 +2,7 @@ import { getHasExecuteActionPermission } from "ee/utils/BusinessFeatures/permiss
 import { FEATURE_FLAG } from "ee/entities/FeatureFlag";
 import { useFeatureFlag } from "utils/hooks/useFeatureFlag";
 import { DEFAULT_DATASOURCE_NAME } from "PluginActionEditor/constants/ApiEditorConstants";
-import { UIComponentTypes } from "api/PluginApi";
+import { UIComponentTypes } from "api/PluginApi.types";
 import { SQL_DATASOURCES } from "constants/QueryEditorConstants";
 import { usePluginActionContext } from "PluginActionEditor/PluginActionContext";
 
---FILE---
@@ -6,16 +6,16 @@ import type { ActionDescription } from "ee/workers/Evaluation/fns";
 import type { Variable } from "entities/JSCollection";
 import type { DependencyMap, DynamicPath } from "utils/DynamicBindingUtils";
 import type { Page } from "entities/Page";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { WidgetConfigProps } from "WidgetProvider/constants";
 import type { ActionDataState } from "ee/reducers/entityReducers/actionsReducer";
 import type { WidgetProps } from "widgets/BaseWidget";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type { MetaState } from "reducers/entityReducers/metaReducer";
-import type { AppDataState } from "reducers/entityReducers/appReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { MetaState } from "reducers/entityReducers/metaReducer/index.types";
+import type { AppDataState } from "reducers/entityReducers/appReducer.types";
 import type { JSCollectionDataState } from "ee/reducers/entityReducers/jsActionsReducer";
 import type { AppTheme } from "entities/AppTheming";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
 import type { LayoutSystemTypes } from "layoutSystems/types";
 import type { Module } from "ee/constants/ModuleConstants";
 import type { ModuleInstance } from "ee/constants/ModuleInstanceConstants";
---FILE---
@@ -59,7 +59,7 @@ import { getDebuggerContext } from "selectors/debuggerSelectors";
 import { setDebuggerContext } from "actions/debuggerActions";
 import { DefaultDebuggerContext } from "reducers/uiReducers/debuggerReducer";
 import { NavigationMethod } from "utils/history";
-import { JSEditorTab } from "reducers/uiReducers/jsPaneReducer";
+import { JSEditorTab } from "reducers/uiReducers/jsPaneReducer.types";
 import {
   getSelectedDatasourceId,
   getSelectedEntityUrl,
---FILE---
@@ -2,69 +2,69 @@ import entityReducer from "ee/reducers/entityReducers";
 import uiReducer from "ee/reducers/uiReducers";
 import evaluationsReducer from "reducers/evaluationReducers";
 import { reducer as formReducer } from "redux-form";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type { EditorReduxState } from "ee/reducers/uiReducers/editorReducer";
-import type { ErrorReduxState } from "reducers/uiReducers/errorReducer";
+import type { ErrorReduxState } from "reducers/uiReducers/errorReducer.types";
 import type { ActionDataState } from "ee/reducers/entityReducers/actionsReducer";
-import type { PropertyPaneReduxState } from "reducers/uiReducers/propertyPaneReducer";
-import type { TemplatesReduxState } from "reducers/uiReducers/templateReducer";
-import type { DatasourceDataState } from "reducers/entityReducers/datasourceReducer";
-import type { AppViewReduxState } from "reducers/uiReducers/appViewReducer";
-import type { DatasourcePaneReduxState } from "reducers/uiReducers/datasourcePaneReducer";
+import type { PropertyPaneReduxState } from "reducers/uiReducers/propertyPaneReducer.types";
+import type { TemplatesReduxState } from "reducers/uiReducers/templateReducer.types";
+import type { DatasourceDataState } from "reducers/entityReducers/datasourceReducer.types";
+import type { AppViewReduxState } from "reducers/uiReducers/appViewReducer.types";
+import type { DatasourcePaneReduxState } from "reducers/uiReducers/datasourcePaneReducer.types";
 import type { ApplicationsReduxState } from "ee/reducers/uiReducers/applicationsReducer";
-import type { PageListReduxState } from "reducers/entityReducers/pageListReducer";
-import type { PluginDataState } from "reducers/entityReducers/pluginsReducer";
-import type { AuthState } from "reducers/uiReducers/authReducer";
+import type { PageListReduxState } from "reducers/entityReducers/pageListReducer.types";
+import type { PluginDataState } from "reducers/entityReducers/pluginsReducer.types";
+import type { AuthState } from "reducers/uiReducers/authReducer.types";
 import type { WorkspaceReduxState } from "ee/reducers/uiReducers/workspaceReducer";
 import type { UsersReduxState } from "reducers/uiReducers/usersReducer";
 import type { ThemeState } from "reducers/uiReducers/themeReducer";
 import type { WidgetDragResizeState } from "reducers/uiReducers/dragResizeReducer";
-import type { MetaState } from "reducers/entityReducers/metaReducer";
+import type { MetaState } from "reducers/entityReducers/metaReducer/index.types";
 import type { ImportReduxState } from "reducers/uiReducers/importReducer";
 import type { HelpReduxState } from "reducers/uiReducers/helpReducer";
 import type { ApiNameReduxState } from "ee/reducers/uiReducers/apiNameReducer";
 import type { ExplorerReduxState } from "ee/reducers/uiReducers/explorerReducer";
 import type { PageCanvasStructureReduxState } from "reducers/uiReducers/pageCanvasStructureReducer";
 import type { ModalActionReduxState } from "reducers/uiReducers/modalActionReducer";
-import type { AppDataState } from "reducers/entityReducers/appReducer";
+import type { AppDataState } from "reducers/entityReducers/appReducer.types";
 import type { DatasourceNameReduxState } from "reducers/uiReducers/datasourceNameReducer";
 import type { EvaluatedTreeState } from "reducers/evaluationReducers/treeReducer";
-import type { EvaluationDependencyState } from "reducers/evaluationReducers/dependencyReducer";
-import type { PageWidgetsReduxState } from "reducers/uiReducers/pageWidgetsReducer";
-import type { OnboardingState } from "reducers/uiReducers/onBoardingReducer";
-import type { GlobalSearchReduxState } from "reducers/uiReducers/globalSearchReducer";
-import type { ActionSelectorReduxState } from "reducers/uiReducers/actionSelectorReducer";
-import type { ReleasesState } from "reducers/uiReducers/releasesReducer";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
-import type { DebuggerReduxState } from "reducers/uiReducers/debuggerReducer";
-import type { TourReducerState } from "reducers/uiReducers/tourReducer";
-import type { TableFilterPaneReduxState } from "reducers/uiReducers/tableFilterPaneReducer";
-import type { JsPaneReduxState } from "reducers/uiReducers/jsPaneReducer";
+import type { EvaluationDependencyState } from "reducers/evaluationReducers/dependencyReducer.types";
+import type { PageWidgetsReduxState } from "reducers/uiReducers/pageWidgetsReducer.types";
+import type { OnboardingState } from "reducers/uiReducers/onBoardingReducer.types";
+import type { GlobalSearchReduxState } from "reducers/uiReducers/globalSearchReducer.types";
+import type { ActionSelectorReduxState } from "reducers/uiReducers/actionSelectorReducer.types";
+import type { ReleasesState } from "reducers/uiReducers/releasesReducer.types";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
+import type { DebuggerReduxState } from "reducers/uiReducers/debuggerReducer.types";
+import type { TourReducerState } from "reducers/uiReducers/tourReducer.types";
+import type { TableFilterPaneReduxState } from "reducers/uiReducers/tableFilterPaneReducer.types";
+import type { JSPaneReduxState } from "reducers/uiReducers/jsPaneReducer.types";
 import type { JSCollectionDataState } from "ee/reducers/entityReducers/jsActionsReducer";
-import type { CanvasSelectionState } from "reducers/uiReducers/canvasSelectionReducer";
-import type { JSObjectNameReduxState } from "reducers/uiReducers/jsObjectNameReducer";
-import type { GitSyncReducerState } from "reducers/uiReducers/gitSyncReducer";
-import type { CrudInfoModalReduxState } from "reducers/uiReducers/crudInfoModalReducer";
-import type { FormEvaluationState } from "reducers/evaluationReducers/formEvaluationReducer";
-import type { widgetReflow } from "reducers/uiReducers/reflowReducer";
-import type { AppThemingState } from "reducers/uiReducers/appThemingReducer";
-import type { MainCanvasReduxState } from "reducers/uiReducers/mainCanvasReducer";
+import type { CanvasSelectionState } from "reducers/uiReducers/canvasSelectionReducer.types";
+import type { JSObjectNameReduxState } from "reducers/uiReducers/jsObjectNameReducer.types";
+import type { GitSyncReducerState } from "reducers/uiReducers/gitSyncReducer.types";
+import type { CrudInfoModalReduxState } from "reducers/uiReducers/crudInfoModalReducer.types";
+import type { FormEvaluationState } from "reducers/evaluationReducers/formEvaluationReducer.types";
+import type { widgetReflow } from "reducers/uiReducers/reflowReducer.types";
+import type { AppThemingState } from "reducers/uiReducers/appThemingReducer.types";
+import type { MainCanvasReduxState } from "reducers/uiReducers/mainCanvasReducer.types";
 import type { SettingsReduxState } from "ee/reducers/settingsReducer";
 import SettingsReducer from "ee/reducers/settingsReducer";
-import type { TriggerValuesEvaluationState } from "reducers/evaluationReducers/triggerReducer";
+import type { TriggerValuesEvaluationState } from "reducers/evaluationReducers/triggerReducer.types";
 import type { CanvasWidgetStructure } from "WidgetProvider/constants";
 import type { AppSettingsPaneReduxState } from "reducers/uiReducers/appSettingsPaneReducer";
 import type { TenantReduxState } from "ee/reducers/tenantReducer";
 import tenantReducer from "ee/reducers/tenantReducer";
 import type { FocusHistoryState } from "reducers/uiReducers/focusHistoryReducer";
 import type { EditorContextState } from "ee/reducers/uiReducers/editorContextReducer";
 import type { LibraryState } from "reducers/uiReducers/libraryReducer";
-import type { AutoHeightLayoutTreeReduxState } from "reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer";
-import type { CanvasLevelsReduxState } from "reducers/entityReducers/autoHeightReducers/canvasLevelsReducer";
+import type { AutoHeightLayoutTreeReduxState } from "reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.types";
+import type { CanvasLevelsReduxState } from "reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.types";
 import type { LintErrorsStore } from "reducers/lintingReducers/lintErrorsReducers";
 import lintErrorReducer from "reducers/lintingReducers";
 import type { AutoHeightUIState } from "reducers/uiReducers/autoHeightReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { layoutConversionReduxState } from "reducers/uiReducers/layoutConversionReducer";
 import type { OneClickBindingState } from "reducers/uiReducers/oneClickBindingReducer";
 import type { IDEState } from "reducers/uiReducers/ideReducer";
@@ -122,7 +122,7 @@ export interface AppState {
     releases: ReleasesState;
     debugger: DebuggerReduxState;
     tour: TourReducerState;
-    jsPane: JsPaneReduxState;
+    jsPane: JSPaneReduxState;
     canvasSelection: CanvasSelectionState;
     jsObjectName: JSObjectNameReduxState;
     gitSync: GitSyncReducerState;
---FILE---
@@ -37,7 +37,7 @@ import type {
   ModifyMetaWidgetPayload,
   DeleteMetaWidgetsPayload,
   UpdateMetaWidgetPropertyPayload,
-} from "reducers/entityReducers/metaWidgetsReducer";
+} from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { RenderMode } from "constants/WidgetConstants";
 import { RenderModes } from "constants/WidgetConstants";
 
---FILE---
@@ -14,10 +14,10 @@ import { endSpan, startRootSpan } from "instrumentation/generateTraces";
 import type { ActionDataState } from "ee/reducers/entityReducers/actionsReducer";
 import type { JSCollectionDataState } from "ee/reducers/entityReducers/jsActionsReducer";
 import type { LayoutSystemTypes } from "layoutSystems/types";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type { MetaState } from "reducers/entityReducers/metaReducer";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { MetaState } from "reducers/entityReducers/metaReducer/index.types";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { Module } from "ee/constants/ModuleConstants";
 import type { ModuleInstance } from "ee/constants/ModuleInstanceConstants";
 import type {
---FILE---
@@ -19,7 +19,7 @@ import { setOverridingProperty } from "ee/entities/DataTree/utils";
 import { error } from "loglevel";
 import WidgetFactory from "WidgetProvider/factory";
 import { getComponentDimensions } from "layoutSystems/common/utils/ComponentSizeUtils";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
 import { LayoutSystemTypes } from "layoutSystems/types";
 import { WIDGET_PROPS_TO_SKIP_FROM_EVAL } from "constants/WidgetConstants";
 
---FILE---
@@ -15,8 +15,8 @@ import {
 import type { AppState } from "ee/reducers";
 import { getCurrentApplicationId } from "selectors/editorSelectors";
 import { QUERY_EDITOR_FORM_NAME } from "ee/constants/forms";
-import type { Plugin } from "api/PluginApi";
-import { UIComponentTypes } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
+import { UIComponentTypes } from "api/PluginApi.types";
 import type { Datasource } from "entities/Datasource";
 import {
   getPluginIdsOfPackageNames,
---FILE---
@@ -18,10 +18,10 @@ import { useParams } from "react-router";
 import type { AppState } from "ee/reducers";
 import { thinScrollbar } from "constants/DefaultTheme";
 import type { ActionResponse } from "api/ActionAPI";
-import type { Plugin } from "api/PluginApi";
-import type { UIComponentTypes } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
+import type { UIComponentTypes } from "api/PluginApi.types";
 import { EDITOR_TABS, SQL_DATASOURCES } from "constants/QueryEditorConstants";
-import type { FormEvalOutput } from "reducers/evaluationReducers/formEvaluationReducer";
+import type { FormEvalOutput } from "reducers/evaluationReducers/formEvaluationReducer.types";
 import {
   getPluginActionConfigSelectedTab,
   setPluginActionEditorSelectedTab,
---FILE---
@@ -1,5 +1,5 @@
-import type { Plugin } from "api/PluginApi";
-import { UIComponentTypes } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
+import { UIComponentTypes } from "api/PluginApi.types";
 
 export const getUIComponent = (pluginId: string, allPlugins: Plugin[]) => {
   let uiComponent = UIComponentTypes.DbEditorForm;
---FILE---
@@ -1,41 +1,9 @@
 import { createReducer } from "utils/ReducerUtils";
-import type { ReduxAction } from "ee/constants/ReduxActionConstants";
-import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
+import { ReduxActionTypes } from "ce/constants/ReduxActionConstants";
 import type { User } from "constants/userConstants";
 import type { APP_MODE } from "entities/App";
-
-export interface AuthUserState {
-  username: string;
-  email: string;
-  id: string;
-}
-
-export interface UrlDataState {
-  queryParams: Record<string, string>;
-  protocol: string;
-  host: string;
-  hostname: string;
-  port: string;
-  pathname: string;
-  hash: string;
-  fullPath: string;
-}
-
-export type AppStoreState = Record<string, unknown>;
-
-export interface AppDataState {
-  mode?: APP_MODE;
-  user: AuthUserState;
-  URL: UrlDataState;
-  store: AppStoreState;
-  geolocation: {
-    canBeRequested: boolean;
-    currentPosition?: Partial<GeolocationPosition>;
-  };
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  workflows: Record<string, any>;
-}
+import type { AppDataState, AuthUserState, UrlDataState } from "./appReducer.types";
 
 const initialState: AppDataState = {
   user: {
---FILE---
@@ -0,0 +1,34 @@
+import type { APP_MODE } from "entities/App";
+
+export interface AuthUserState {
+  username: string;
+  email: string;
+  id: string;
+}
+
+export interface UrlDataState {
+  queryParams: Record<string, string>;
+  protocol: string;
+  host: string;
+  hostname: string;
+  port: string;
+  pathname: string;
+  hash: string;
+  fullPath: string;
+}
+
+export type AppStoreState = Record<string, unknown>;
+
+export interface AppDataState {
+  mode?: APP_MODE;
+  user: AuthUserState;
+  URL: UrlDataState;
+  store: AppStoreState;
+  geolocation: {
+    canBeRequested: boolean;
+    currentPosition?: Partial<GeolocationPosition>;
+  };
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  workflows: Record<string, any>;
+}
---FILE---
@@ -1,5 +1,6 @@
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import reducer from "./autoHeightLayoutTreeReducer";
+import type { AutoHeightLayoutTreeReduxState } from "./autoHeightLayoutTreeReducer.types";
 
 describe("Canvas Levels Reducer", () => {
   it("should return the initial state", () => {
---FILE---
@@ -1,17 +1,9 @@
 import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { TreeNode } from "utils/autoHeight/constants";
 import { xor } from "lodash";
+import type { AutoHeightLayoutTreePayload, AutoHeightLayoutTreeReduxState } from "./autoHeightLayoutTreeReducer.types";
 
-export interface AutoHeightLayoutTreePayload {
-  tree: Record<string, TreeNode>;
-  canvasLevelMap: Record<string, number>;
-}
-
-export interface AutoHeightLayoutTreeReduxState {
-  [widgetId: string]: TreeNode;
-}
 const initialState: AutoHeightLayoutTreeReduxState = {};
 
 const autoHeightLayoutTreeReducer = createImmerReducer(initialState, {
---FILE---
@@ -0,0 +1,10 @@
+import type { TreeNode } from "utils/autoHeight/constants";
+
+export interface AutoHeightLayoutTreePayload {
+  tree: Record<string, TreeNode>;
+  canvasLevelMap: Record<string, number>;
+}
+
+export interface AutoHeightLayoutTreeReduxState {
+  [widgetId: string]: TreeNode;
+}
---FILE---
@@ -1,5 +1,6 @@
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import reducer from "./canvasLevelsReducer";
+import type { CanvasLevelsReduxState } from "./canvasLevelsReducer.types";
 
 describe("Canvas Levels Reducer", () => {
   it("should return the initial state", () => {
---FILE---
@@ -1,13 +1,8 @@
 import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { AutoHeightLayoutTreePayload } from "./autoHeightLayoutTreeReducer";
-
-export type CanvasLevelsPayload = Record<string, number>;
-
-export interface CanvasLevelsReduxState {
-  [widgetId: string]: number;
-}
+import type { AutoHeightLayoutTreePayload } from "./autoHeightLayoutTreeReducer.types";
+import type { CanvasLevelsPayload, CanvasLevelsReduxState } from "./canvasLevelsReducer.types";
 
 const initialState: CanvasLevelsReduxState = {};
 
---FILE---
@@ -0,0 +1,7 @@
+import type { AutoHeightLayoutTreePayload } from "./autoHeightLayoutTreeReducer.types";
+
+export type CanvasLevelsPayload = Record<string, number>;
+
+export interface CanvasLevelsReduxState {
+  [widgetId: string]: number;
+}
---FILE---
@@ -18,22 +18,10 @@ and property values
 For example:
 { "xyz123": [{ propertyPath: "bottomRow", propertyValue: 20 }] }
 */
-export type UpdateWidgetsPayload = Record<
-  string,
-  Array<{
-    propertyPath: string;
-    propertyValue: unknown;
-  }>
->;
+import type { UpdateWidgetsPayload, FlattenedWidgetProps, CanvasWidgetsReduxState } from "./canvasWidgetsReducer.types";
 
 export const initialState: CanvasWidgetsReduxState = {};
 
-export type FlattenedWidgetProps<orType = never> =
-  | (WidgetProps & {
-      children?: string[];
-    })
-  | orType;
-
 /**
  *
  * @param updateLayoutDiff
@@ -168,8 +156,4 @@ const canvasWidgetsReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface CanvasWidgetsReduxState {
-  [widgetId: string]: FlattenedWidgetProps;
-}
-
 export default canvasWidgetsReducer;
---FILE---
@@ -0,0 +1,15 @@
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
+
+export type UpdateWidgetsPayload = Record<
+  string,
+  Array<{
+    propertyPath: string;
+    propertyValue: unknown;
+  }>
+>;
+
+export type { FlattenedWidgetProps };
+export type CanvasWidgetsReduxState = Record<string, FlattenedWidgetProps>;
+
+// Re-export for backward compatibility
+export type { FlattenedWidgetProps as default } from "WidgetProvider/constants";
---FILE---
@@ -1,28 +1,12 @@
 import { createImmerReducer } from "utils/ReducerUtils";
-import type { ReduxAction } from "ee/constants/ReduxActionConstants";
-import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { WidgetProps } from "widgets/BaseWidget";
-import type { WidgetType } from "constants/WidgetConstants";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
+import { ReduxActionTypes } from "ce/constants/ReduxActionConstants";
 import { MAIN_CONTAINER_WIDGET_ID } from "constants/WidgetConstants";
 import { CANVAS_DEFAULT_MIN_ROWS } from "constants/AppConstants";
 import { denormalize } from "utils/canvasStructureHelpers";
 import { klona } from "klona";
 import type { UpdateCanvasPayload } from "actions/pageActions";
-
-export type FlattenedWidgetProps<orType = never> =
-  | (WidgetProps & {
-      children?: string[];
-    })
-  | orType;
-
-export interface CanvasWidgetsStructureReduxState {
-  children?: CanvasWidgetsStructureReduxState[];
-  type: WidgetType;
-  widgetId: string;
-  parentId?: string;
-  bottomRow: number;
-  topRow: number;
-}
+import type { CanvasWidgetsStructureReduxState, FlattenedWidgetProps } from "./canvasWidgetsStructureReducer.types";
 
 const initialState: CanvasWidgetsStructureReduxState = {
   type: "CANVAS_WIDGET",
---FILE---
@@ -0,0 +1,18 @@
+import type { WidgetProps } from "widgets/BaseWidget";
+import type { WidgetType } from "constants/WidgetConstants";
+import type { UpdateCanvasPayload } from "actions/pageActions";
+
+export type FlattenedWidgetProps<orType = never> =
+  | (WidgetProps & {
+      children?: string[];
+    })
+  | orType;
+
+export interface CanvasWidgetsStructureReduxState {
+  children?: CanvasWidgetsStructureReduxState[];
+  type: WidgetType;
+  widgetId: string;
+  parentId?: string;
+  bottomRow: number;
+  topRow: number;
+}
---FILE---
@@ -1,50 +1,15 @@
 import { createReducer } from "utils/ReducerUtils";
-import type { ReduxAction } from "ee/constants/ReduxActionConstants";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
 import {
   ReduxActionTypes,
   ReduxActionErrorTypes,
-} from "ee/constants/ReduxActionConstants";
-import type {
-  Datasource,
-  DatasourceStorage,
-  DatasourceStructure,
-  MockDatasource,
-} from "entities/Datasource";
+} from "ce/constants/ReduxActionConstants";
+import type { Datasource, DatasourceStorage, MockDatasource } from "entities/Datasource";
 import { ToastMessageType } from "entities/Datasource";
 import { TEMP_DATASOURCE_ID } from "constants/Datasource";
-import type { DropdownOption } from "@appsmith/ads-old";
 import produce from "immer";
 import { assign } from "lodash";
-
-export interface DatasourceDataState {
-  list: Datasource[];
-  loading: boolean;
-  loadingTokenForDatasourceId: string | null;
-  isTesting: boolean;
-  isListing: boolean; // fetching unconfigured datasource list
-  fetchingDatasourceStructure: Record<string, boolean>;
-  structure: Record<string, DatasourceStructure>;
-  isFetchingMockDataSource: false;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  mockDatasourceList: any[];
-  executingDatasourceQuery: boolean;
-  isReconnectingModalOpen: boolean; // reconnect datasource modal for import application
-  unconfiguredList: Datasource[];
-  isDatasourceBeingSaved: boolean;
-  isDatasourceBeingSavedFromPopup: boolean;
-  gsheetToken: string;
-  gsheetProjectID: string;
-  gsheetStructure: {
-    spreadsheets: Record<string, { value?: DropdownOption[]; error?: string }>;
-    sheets: Record<string, { value?: DropdownOption[]; error?: string }>;
-    columns: Record<string, { value?: DropdownOption[]; error?: string }>;
-    isFetchingSpreadsheets: boolean;
-    isFetchingSheets: boolean;
-    isFetchingColumns: boolean;
-  };
-  recentDatasources: string[];
-}
+import type { DatasourceDataState } from "./datasourceReducer.types";
 
 const initialState: DatasourceDataState = {
   list: [],
---FILE---
@@ -0,0 +1,37 @@
+import type {
+  Datasource,
+  DatasourceStorage,
+  DatasourceStructure,
+  MockDatasource,
+} from "entities/Datasource";
+import type { DropdownOption } from "@appsmith/ads-old";
+
+export interface DatasourceDataState {
+  list: Datasource[];
+  loading: boolean;
+  loadingTokenForDatasourceId: string | null;
+  isTesting: boolean;
+  isListing: boolean; // fetching unconfigured datasource list
+  fetchingDatasourceStructure: Record<string, boolean>;
+  structure: Record<string, DatasourceStructure>;
+  isFetchingMockDataSource: false;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  mockDatasourceList: any[];
+  executingDatasourceQuery: boolean;
+  isReconnectingModalOpen: boolean; // reconnect datasource modal for import application
+  unconfiguredList: Datasource[];
+  isDatasourceBeingSaved: boolean;
+  isDatasourceBeingSavedFromPopup: boolean;
+  gsheetToken: string;
+  gsheetProjectID: string;
+  gsheetStructure: {
+    spreadsheets: Record<string, { value?: DropdownOption[]; error?: string }>;
+    sheets: Record<string, { value?: DropdownOption[]; error?: string }>;
+    columns: Record<string, { value?: DropdownOption[]; error?: string }>;
+    isFetchingSpreadsheets: boolean;
+    isFetchingSheets: boolean;
+    isFetchingColumns: boolean;
+  };
+  recentDatasources: string[];
+}
---FILE---
@@ -1,27 +1,24 @@
 import { set } from "lodash";
 import { createReducer } from "utils/ReducerUtils";
+import {
+  ReduxActionTypes,
+  WidgetReduxActionTypes,
+} from "ce/constants/ReduxActionConstants";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
 import type {
   UpdateWidgetMetaPropertyPayload,
   ResetWidgetMetaPayload,
   BatchUpdateWidgetMetaPropertyPayload,
 } from "actions/metaActions";
-
-import type { ReduxAction } from "ee/constants/ReduxActionConstants";
-import {
-  ReduxActionTypes,
-  WidgetReduxActionTypes,
-} from "ee/constants/ReduxActionConstants";
+import type { EvalMetaUpdates } from "ce/workers/common/DataTreeEvaluator/types";
+import type { WidgetEntityConfig } from "ce/entities/DataTree/types";
 import produce from "immer";
-import type { EvalMetaUpdates } from "ee/workers/common/DataTreeEvaluator/types";
 import {
   getMetaWidgetResetObj,
   getNextMetaStateWithUpdates,
   setMetaValuesOnResetFromEval,
 } from "./metaReducerUtils";
-import type { WidgetEntityConfig } from "ee/entities/DataTree/types";
-
-export type WidgetMetaState = Record<string, unknown>;
-export type MetaState = Record<string, WidgetMetaState>;
+import type { MetaState, WidgetMetaState, TableFilterPanePositionConfig } from "./index.types";
 
 export const initialState: MetaState = {};
 
@@ -167,13 +164,4 @@ export const metaReducer = createReducer(initialState, {
   },
 });
 
-interface TableFilterPanePositionConfig {
-  widgetId: string;
-  isMoved: boolean;
-  position: {
-    left: number;
-    top: number;
-  };
-}
-
 export default metaReducer;
---FILE---
@@ -0,0 +1,20 @@
+import type {
+  UpdateWidgetMetaPropertyPayload,
+  ResetWidgetMetaPayload,
+  BatchUpdateWidgetMetaPropertyPayload,
+} from "actions/metaActions";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
+import type { EvalMetaUpdates } from "ce/workers/common/DataTreeEvaluator/types";
+import type { WidgetEntityConfig } from "ce/entities/DataTree/types";
+
+export type WidgetMetaState = Record<string, unknown>;
+export type MetaState = Record<string, WidgetMetaState>;
+
+export interface TableFilterPanePositionConfig {
+  widgetId: string;
+  isMoved: boolean;
+  position: {
+    left: number;
+    top: number;
+  };
+}
---FILE---
@@ -4,49 +4,14 @@ import { klona } from "klona";
 import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { WidgetProps } from "widgets/BaseWidget";
-import type { BatchPropertyUpdatePayload } from "actions/controlActions";
-import type { UpdateWidgetsPayload } from "./canvasWidgetsReducer";
-
-export interface MetaWidgetsReduxState {
-  [widgetId: string]: FlattenedWidgetProps;
-}
-
-export type FlattenedWidgetProps<orType = never> =
-  | (WidgetProps & {
-      children?: string[];
-    })
-  | orType;
-
-/**
- * addOrUpdate - Set of meta widgets that needs to be added to the metaWidgetReducer.
- * deleteIds - List of meta widget ids that is to be removed from the metaWidgetReducer.
- * propertyUpdates - These are specific updates that needs to be carried out based on the
- *  path provided. This is an array of objects (path, value).
- * creatorId - This represents the creator of the meta widgets that are passed to
- *  addOrUpdate/deleteIds. If a list widget creates creates/adds a bunch of meta widgets then
- *  the creatorId would be the list widget's widgetId.
- */
-export interface ModifyMetaWidgetPayload {
-  addOrUpdate: Record<string, FlattenedWidgetProps>;
-  deleteIds: string[];
-  propertyUpdates?: MetaWidgetPropertyUpdate[];
-  creatorId?: string;
-}
-
-export interface UpdateMetaWidgetPropertyPayload {
-  updates: BatchPropertyUpdatePayload;
-  widgetId: string;
-  creatorId?: string;
-}
-export interface DeleteMetaWidgetsPayload {
-  creatorIds: string[];
-}
-
-interface MetaWidgetPropertyUpdate {
-  path: string;
-  value: unknown;
-}
+import type {
+  MetaWidgetsReduxState,
+  FlattenedWidgetProps,
+  ModifyMetaWidgetPayload,
+  UpdateMetaWidgetPropertyPayload,
+  DeleteMetaWidgetsPayload,
+} from "./metaWidgetsReducer.types";
+import type { UpdateWidgetsPayload } from "./canvasWidgetsReducer.types";
 
 export const initialState: MetaWidgetsReduxState = {};
 
@@ -131,16 +96,18 @@ const metaWidgetsReducer = createImmerReducer(initialState, {
       action.payload.widgetsToUpdate,
     )) {
       // Iterate through each property to update in `widgetId`
-      propertyPathsToUpdate.forEach(({ propertyPath, propertyValue }) => {
-        const path = `${widgetId}.${propertyPath}`;
-        // Get original value in reducer
-        const originalPropertyValue = get(state, path);
-
-        // If the original and new values are different
-        if (propertyValue !== originalPropertyValue)
-          // Set the new values
-          set(state, path, propertyValue);
-      });
+      (propertyPathsToUpdate as Array<{ propertyPath: string; propertyValue: unknown }>).forEach(
+        ({ propertyPath, propertyValue }) => {
+          const path = `${widgetId}.${propertyPath}`;
+          // Get original value in reducer
+          const originalPropertyValue = get(state, path);
+
+          // If the original and new values are different
+          if (propertyValue !== originalPropertyValue)
+            // Set the new values
+            set(state, path, propertyValue);
+        },
+      );
     }
   },
   [ReduxActionTypes.RESET_EDITOR_REQUEST]: () => {
---FILE---
@@ -0,0 +1,35 @@
+import type { WidgetProps } from "../../widgets/BaseWidget";
+import type { BatchPropertyUpdatePayload } from "../../actions/controlActions";
+import type { UpdateWidgetsPayload } from "./canvasWidgetsReducer.types";
+
+export interface MetaWidgetsReduxState {
+  [widgetId: string]: FlattenedWidgetProps;
+}
+
+export type FlattenedWidgetProps<orType = never> =
+  | (WidgetProps & {
+      children?: string[];
+    })
+  | orType;
+
+export interface ModifyMetaWidgetPayload {
+  addOrUpdate: Record<string, FlattenedWidgetProps>;
+  deleteIds: string[];
+  propertyUpdates?: MetaWidgetPropertyUpdate[];
+  creatorId?: string;
+}
+
+export interface UpdateMetaWidgetPropertyPayload {
+  updates: BatchPropertyUpdatePayload;
+  widgetId: string;
+  creatorId?: string;
+}
+
+export interface DeleteMetaWidgetsPayload {
+  creatorIds: string[];
+}
+
+interface MetaWidgetPropertyUpdate {
+  path: string;
+  value: unknown;
+}
---FILE---
@@ -13,9 +13,13 @@ import type {
 } from "actions/pageActions";
 import type { UpdatePageResponse } from "api/PageApi";
 import { sortBy } from "lodash";
-import type { DSL } from "reducers/uiReducers/pageCanvasStructureReducer";
 import { createReducer } from "utils/ReducerUtils";
-import type { Page } from "entities/Page";
+import type {
+  PageListReduxState,
+  GeneratePageModalParams,
+  Page,
+  DSL,
+} from "./pageListReducer.types";
 
 const initialState: PageListReduxState = {
   pages: [],
@@ -313,37 +317,4 @@ export const pageListReducer = createReducer(initialState, {
   },
 });
 
-export type SupportedLayouts =
-  | "DESKTOP"
-  | "TABLET_LARGE"
-  | "TABLET"
-  | "MOBILE"
-  | "FLUID";
-
-export interface AppLayoutConfig {
-  type: SupportedLayouts;
-}
-
-export interface GeneratePageModalParams {
-  datasourceId?: string;
-  new_page?: boolean;
-}
-
-export interface PageListReduxState {
-  pages: Page[];
-  baseApplicationId: string;
-  applicationId: string;
-  currentBasePageId: string;
-  currentPageId: string;
-  defaultBasePageId: string;
-  defaultPageId: string;
-  appLayout?: AppLayoutConfig;
-  isGeneratingTemplatePage?: boolean;
-  generatePage?: {
-    modalOpen: boolean;
-    params?: GeneratePageModalParams;
-  };
-  loading: Record<string, boolean>;
-}
-
 export default pageListReducer;
---FILE---
@@ -0,0 +1,38 @@
+import type { Page } from "entities/Page/types";
+import type { DSL } from "reducers/uiReducers/pageCanvasStructureReducer";
+
+export type SupportedLayouts =
+  | "DESKTOP"
+  | "TABLET_LARGE"
+  | "TABLET"
+  | "MOBILE"
+  | "FLUID";
+
+export interface AppLayoutConfig {
+  type: SupportedLayouts;
+}
+
+export interface GeneratePageModalParams {
+  datasourceId?: string;
+  new_page?: boolean;
+}
+
+export interface PageListReduxState {
+  pages: Page[];
+  baseApplicationId: string;
+  applicationId: string;
+  currentBasePageId: string;
+  currentPageId: string;
+  defaultBasePageId: string;
+  defaultPageId: string;
+  appLayout?: AppLayoutConfig;
+  isGeneratingTemplatePage?: boolean;
+  generatePage?: {
+    modalOpen: boolean;
+    params?: GeneratePageModalParams;
+  };
+  loading: Record<string, boolean>;
+}
+
+// Re-export for backward compatibility
+export type { Page, DSL };
---FILE---
@@ -1,36 +1,16 @@
 import { createReducer } from "utils/ReducerUtils";
-import type { ReduxAction } from "ee/constants/ReduxActionConstants";
+import type { ReduxAction } from "ce/constants/ReduxActionConstants";
 import {
   ReduxActionTypes,
   ReduxActionErrorTypes,
-} from "ee/constants/ReduxActionConstants";
-import type { DefaultPlugin, Plugin } from "api/PluginApi";
+} from "ce/constants/ReduxActionConstants";
+import type { PluginDataState } from "./pluginsReducer.types";
+import type { DefaultPlugin } from "api/PluginApi.types";
 import type {
   PluginFormPayloadWithId,
   PluginFormsPayload,
   GetPluginFormConfigRequest,
 } from "actions/pluginActions";
-import type {
-  FormEditorConfigs,
-  FormSettingsConfigs,
-  FormDependencyConfigs,
-  FormDatasourceButtonConfigs,
-} from "utils/DynamicBindingUtils";
-
-export interface PluginDataState {
-  list: Plugin[];
-  defaultPluginList: DefaultPlugin[];
-  loading: boolean;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  formConfigs: Record<string, any[]>;
-  editorConfigs: FormEditorConfigs;
-  settingConfigs: FormSettingsConfigs;
-  dependencies: FormDependencyConfigs;
-  datasourceFormButtonConfigs: FormDatasourceButtonConfigs;
-  fetchingSinglePluginForm: Record<string, boolean>;
-  fetchingDefaultPlugins: boolean;
-}
 
 const initialState: PluginDataState = {
   list: [],
---FILE---
@@ -0,0 +1,27 @@
+import type { DefaultPlugin, Plugin } from "api/PluginApi.types";
+import type {
+  PluginFormPayloadWithId,
+  PluginFormsPayload,
+  GetPluginFormConfigRequest,
+} from "actions/pluginActions";
+import type {
+  FormEditorConfigs,
+  FormSettingsConfigs,
+  FormDependencyConfigs,
+  FormDatasourceButtonConfigs,
+} from "utils/DynamicBindingUtils";
+
+export interface PluginDataState {
+  list: Plugin[];
+  defaultPluginList: DefaultPlugin[];
+  loading: boolean;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  formConfigs: Record<string, any[]>;
+  editorConfigs: FormEditorConfigs;
+  settingConfigs: FormSettingsConfigs;
+  dependencies: FormDependencyConfigs;
+  datasourceFormButtonConfigs: FormDatasourceButtonConfigs;
+  fetchingSinglePluginForm: Record<string, boolean>;
+  fetchingDefaultPlugins: boolean;
+}
---FILE---
@@ -2,10 +2,7 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { DependencyMap } from "utils/DynamicBindingUtils";
-
-export interface EvaluationDependencyState {
-  inverseDependencyMap: DependencyMap;
-}
+import type { EvaluationDependencyState } from "./dependencyReducer.types";
 
 const initialState: EvaluationDependencyState = {
   inverseDependencyMap: {},
---FILE---
@@ -0,0 +1,6 @@
+import type { DependencyMap } from "utils/DynamicBindingUtils";
+
+export type { DependencyMap };
+export interface EvaluationDependencyState {
+  inverseDependencyMap: DependencyMap;
+}
---FILE---
@@ -2,59 +2,10 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { FormConfigType } from "components/formControls/BaseControl";
-import type { FetchPageActionPayload } from "actions/pageActions";
-
-// Type for the object that will store the dynamic values for each component
-export interface DynamicValues {
-  allowedToFetch: boolean;
-  isLoading: boolean;
-  hasStarted: boolean;
-  hasFetchFailed: boolean;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  data: any;
-  config: DynamicValuesConfig;
-  evaluatedConfig: DynamicValuesConfig;
-  dynamicDependencyPathList?: Set<string> | undefined;
-}
-
-export interface DynamicValuesConfig {
-  url?: string;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  params: Record<string, any>;
-}
-
-export interface EvaluatedFormConfig {
-  updateEvaluatedConfig: boolean;
-  paths: string[];
-  evaluateFormConfigObject: FormConfigEvalObject;
-}
-
-// TODO: Fix this the next time the file is edited
-// eslint-disable-next-line @typescript-eslint/no-explicit-any
-export type ConditonalObject = Record<string, any>;
-
-// Type for the object that will store the evaluation output for each component
-export interface ConditionalOutput {
-  visible?: boolean;
-  enabled?: boolean;
-  fetchDynamicValues?: DynamicValues;
-  conditionals?: ConditonalObject;
-  evaluateFormConfig?: EvaluatedFormConfig;
-  configPropertyPath?: string;
-  staticDependencyPathList?: Set<string> | undefined;
-}
-
-export interface FormConfigEvalObject {
-  [path: string]: { expression: string; output: string };
-}
-
-// Type for the object that will store the eval output for the form
-export type FormEvalOutput = Record<string, ConditionalOutput>;
-
-// Type for the object that will store the eval output for the app
-export type FormEvaluationState = Record<string, FormEvalOutput>;
+import type {
+  FormEvaluationState,
+  FetchPageActionPayload,
+} from "./formEvaluationReducer.types";
 
 export const isValidFormConfig = (
   config: FormConfigType,
---FILE---
@@ -0,0 +1,57 @@
+import type { FormConfigType } from "../../components/formControls/BaseControl";
+import type { FetchPageActionPayload } from "../../actions/pageActions";
+
+// Type for the object that will store the dynamic values for each component
+export interface DynamicValues {
+  allowedToFetch: boolean;
+  isLoading: boolean;
+  hasStarted: boolean;
+  hasFetchFailed: boolean;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  data: any;
+  config: DynamicValuesConfig;
+  evaluatedConfig: DynamicValuesConfig;
+  dynamicDependencyPathList?: Set<string> | undefined;
+}
+
+export interface DynamicValuesConfig {
+  url?: string;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  params: Record<string, any>;
+}
+
+export interface EvaluatedFormConfig {
+  updateEvaluatedConfig: boolean;
+  paths: string[];
+  evaluateFormConfigObject: FormConfigEvalObject;
+}
+
+// TODO: Fix this the next time the file is edited
+// eslint-disable-next-line @typescript-eslint/no-explicit-any
+export type ConditonalObject = Record<string, any>;
+
+// Type for the object that will store the evaluation output for each component
+export interface ConditionalOutput {
+  visible?: boolean;
+  enabled?: boolean;
+  fetchDynamicValues?: DynamicValues;
+  conditionals?: ConditonalObject;
+  evaluateFormConfig?: EvaluatedFormConfig;
+  configPropertyPath?: string;
+  staticDependencyPathList?: Set<string> | undefined;
+}
+
+export interface FormConfigEvalObject {
+  [path: string]: { expression: string; output: string };
+}
+
+// Type for the object that will store the eval output for the form
+export type FormEvalOutput = Record<string, ConditionalOutput>;
+
+// Type for the object that will store the eval output for the app
+export type FormEvaluationState = Record<string, FormEvalOutput>;
+
+// Re-export for backward compatibility
+export type { FormConfigType, FetchPageActionPayload };
---FILE---
@@ -2,8 +2,7 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import { isEqual } from "lodash";
-
-export type LoadingEntitiesState = Set<string>;
+import type { LoadingEntitiesState } from "./loadingEntitiesReducer.types";
 
 const initialState: LoadingEntitiesState = new Set<string>();
 
---FILE---
@@ -0,0 +1 @@
+export type LoadingEntitiesState = Set<string>;
---FILE---
@@ -1,12 +1,9 @@
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import { applyChange } from "deep-diff";
-import type { DataTree } from "entities/DataTree/dataTreeTypes";
 import { createImmerReducer } from "utils/ReducerUtils";
 import * as Sentry from "@sentry/react";
-import type { DiffWithNewTreeState } from "workers/Evaluation/helpers";
-
-export type EvaluatedTreeState = DataTree;
+import type { EvaluatedTreeState, DiffWithNewTreeState, DataTree } from "./treeReducer.types";
 
 const initialState: EvaluatedTreeState = {};
 
---FILE---
@@ -0,0 +1,7 @@
+import type { DataTree } from "entities/DataTree/dataTreeTypes";
+import type { DiffWithNewTreeState } from "workers/Evaluation/helpers";
+
+export type EvaluatedTreeState = DataTree;
+
+// Re-export for backward compatibility
+export type { DataTree, DiffWithNewTreeState };
---FILE---
@@ -2,37 +2,25 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type {
-  ConditionalOutput,
-  FormEvalOutput,
+  TriggerValuesEvaluationState,
+  TriggerActionPayload,
+  TriggerActionLoadingPayload,
   FormEvaluationState,
-} from "./formEvaluationReducer";
-
-// // Type for the object that will store the eval output for the app
-export type TriggerValuesEvaluationState = Record<string, FormEvalOutput>;
-
-export interface TriggerActionPayload {
-  formId: string;
-  values: ConditionalOutput;
-}
-
-export interface TriggerActionLoadingPayload {
-  formId: string;
-  keys: string[]; // keys that need their loading states set.
-  value: boolean;
-}
+  FormEvalOutput,
+} from "./triggerReducer.types";
 
 const initialState: TriggerValuesEvaluationState = {};
 
 const triggers = createReducer(initialState, {
   [ReduxActionTypes.INIT_TRIGGER_VALUES]: (
-    state: FormEvaluationState,
-    action: ReduxAction<FormEvaluationState>,
-  ): FormEvaluationState => action.payload,
+    state: TriggerValuesEvaluationState,
+    action: ReduxAction<TriggerValuesEvaluationState>,
+  ): TriggerValuesEvaluationState => action.payload,
   [ReduxActionTypes.FETCH_TRIGGER_VALUES_INIT]: (
-    state: FormEvaluationState,
+    state: TriggerValuesEvaluationState,
     action: ReduxAction<TriggerActionPayload>,
   ) => {
-    const triggers = state[action.payload.formId];
+    const triggers = state[action.payload.formId] || {};
 
     return {
       [action.payload.formId]: {
@@ -42,10 +30,10 @@ const triggers = createReducer(initialState, {
     };
   },
   [ReduxActionTypes.FETCH_TRIGGER_VALUES_SUCCESS]: (
-    state: FormEvaluationState,
+    state: TriggerValuesEvaluationState,
     action: ReduxAction<TriggerActionPayload>,
   ) => {
-    const triggers = state[action.payload.formId];
+    const triggers = state[action.payload.formId] || {};
 
     return {
       [action.payload.formId]: {
@@ -55,24 +43,25 @@ const triggers = createReducer(initialState, {
     };
   },
   [ReduxActionTypes.SET_TRIGGER_VALUES_LOADING]: (
-    state: FormEvaluationState,
+    state: TriggerValuesEvaluationState,
     action: ReduxAction<TriggerActionLoadingPayload>,
   ) => {
-    const triggers = state[action.payload.formId];
+    const triggers = state[action.payload.formId] || {};
 
-    const triggersToBeFetched: FormEvalOutput = {};
+    const triggersToBeFetched: Record<string, FormEvalOutput> = {};
 
     Object.entries(triggers).forEach(([key, value]) => {
       if (action.payload.keys.includes(key)) {
+        const existingValue = value as FormEvalOutput;
         const newValue = {
-          ...value,
+          ...existingValue,
           fetchDynamicValues: {
-            ...value.fetchDynamicValues,
+            ...(existingValue.fetchDynamicValues || {}),
             isLoading: action.payload.value,
           },
         };
 
-        triggersToBeFetched[key] = newValue as unknown as FormEvalOutput;
+        triggersToBeFetched[key] = newValue;
       }
     });
 
---FILE---
@@ -0,0 +1,22 @@
+import type {
+  ConditionalOutput,
+  FormEvalOutput,
+  FormEvaluationState,
+} from "./formEvaluationReducer.types";
+
+// Type for the object that will store the eval output for the app
+export type TriggerValuesEvaluationState = Record<string, FormEvalOutput>;
+
+export interface TriggerActionPayload {
+  formId: string;
+  values: ConditionalOutput;
+}
+
+export interface TriggerActionLoadingPayload {
+  formId: string;
+  keys: string[]; // keys that need their loading states set.
+  value: boolean;
+}
+
+// Re-export for backward compatibility
+export type { ConditionalOutput, FormEvalOutput, FormEvaluationState };
---FILE---
@@ -1,10 +1,8 @@
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { LintError } from "utils/DynamicBindingUtils";
 import { createImmerReducer } from "utils/ReducerUtils";
-import type { SetLintErrorsAction } from "actions/lintingActions";
 import { isEqual } from "lodash";
-
-export type LintErrorsStore = Record<string, LintError[]>;
+import type { LintError, LintErrorsStore } from "./lintErrorsReducers.types";
+import type { SetLintErrorsAction } from "./lintErrorsReducers.types";
 
 const initialState: LintErrorsStore = {};
 
---FILE---
@@ -0,0 +1,32 @@
+import type { Severity } from "entities/AppsmithConsole";
+import type { SetLintErrorsAction } from "actions/lintingActions";
+
+// Import base types
+export interface DataTreeError {
+  raw: string;
+  errorMessage: Error;
+  severity: Severity.WARNING | Severity.ERROR;
+}
+
+export enum PropertyEvaluationErrorType {
+  VALIDATION = "VALIDATION",
+  PARSE = "PARSE",
+  LINT = "LINT",
+}
+
+export interface LintError extends DataTreeError {
+  errorType: PropertyEvaluationErrorType.LINT;
+  errorSegment: string;
+  originalBinding: string;
+  variables: (string | undefined | null)[];
+  code: string;
+  line: number;
+  ch: number;
+  originalPath?: string;
+  lintLength?: number;
+}
+
+export type LintErrorsStore = Record<string, LintError[]>;
+
+// Re-export imported types for backward compatibility
+export type { SetLintErrorsAction, Severity };
---FILE---
@@ -1,18 +1,7 @@
 import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-
-export type ActionSelectorReduxState = Record<
-  string,
-  {
-    evaluatedValue: {
-      value: string;
-      // TODO: Fix this the next time the file is edited
-      // eslint-disable-next-line @typescript-eslint/no-explicit-any
-      errors: any[];
-    };
-  }
->;
+import type { ActionSelectorReduxState } from "./actionSelectorReducer.types";
 
 const initialState: ActionSelectorReduxState = {};
 
---FILE---
@@ -0,0 +1,11 @@
+export type ActionSelectorReduxState = Record<
+  string,
+  {
+    evaluatedValue: {
+      value: string;
+      // TODO: Fix this the next time the file is edited
+      // eslint-disable-next-line @typescript-eslint/no-explicit-any
+      errors: any[];
+    };
+  }
+>;
---FILE---
@@ -1,8 +1,8 @@
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import { createReducer } from "utils/ReducerUtils";
+import type { ActiveField } from "./activeFieldEditorReducer.types";
 
-export type ActiveField = null | string;
 const initialState: ActiveField = null;
 
 const activeFieldReducer = createReducer(initialState, {
---FILE---
@@ -0,0 +1 @@
+export type ActiveField = null | string;
---FILE---
@@ -42,14 +42,6 @@ const appSettingsPaneReducer = createReducer(initialState, {
   },
 });
 
-export interface AppSettingsPaneContext {
-  type: AppSettingsTabs;
-  pageId?: string;
-}
-
-export interface AppSettingsPaneReduxState {
-  isOpen: boolean;
-  context?: AppSettingsPaneContext;
-}
+import type { AppSettingsPaneContext, AppSettingsPaneReduxState } from "./appSettingsPaneReducer.types";
 
 export default appSettingsPaneReducer;
---FILE---
@@ -0,0 +1,11 @@
+import { AppSettingsTabs } from "../../pages/Editor/AppSettingsPane/AppSettings";
+
+export interface AppSettingsPaneContext {
+  type: AppSettingsTabs;
+  pageId?: string;
+}
+
+export interface AppSettingsPaneReduxState {
+  isOpen: boolean;
+  context?: AppSettingsPaneContext;
+}
---FILE---
@@ -4,16 +4,7 @@ import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 
-export interface AppThemingState {
-  isSaving: boolean;
-  isChanging: boolean;
-  stack: AppThemingMode[];
-  selectedTheme: AppTheme;
-  themes: AppTheme[];
-  themesLoading: boolean;
-  selectedThemeLoading: boolean;
-  isBetaCardShown: boolean;
-}
+import type { AppThemingState } from "./appThemingReducer.types";
 
 const initialState: AppThemingState = {
   stack: [],
---FILE---
@@ -0,0 +1,13 @@
+import type { AppTheme } from "../../entities/AppTheming";
+import type { AppThemingMode } from "../../selectors/appThemingSelectors";
+
+export interface AppThemingState {
+  isSaving: boolean;
+  isChanging: boolean;
+  stack: AppThemingMode[];
+  selectedTheme: AppTheme;
+  themes: AppTheme[];
+  themesLoading: boolean;
+  selectedThemeLoading: boolean;
+  isBetaCardShown: boolean;
+}
---FILE---
@@ -68,10 +68,6 @@ const appViewReducer = createReducer(initialState, {
   },
 });
 
-export interface AppViewReduxState {
-  initialized: boolean;
-  isFetchingPage: boolean;
-  headerHeight: number;
-}
+import type { AppViewReduxState } from "./appViewReducer.types";
 
 export default appViewReducer;
---FILE---
@@ -0,0 +1,5 @@
+export interface AppViewReduxState {
+  initialized: boolean;
+  isFetchingPage: boolean;
+  headerHeight: number;
+}
---FILE---
@@ -28,9 +28,6 @@ const authReducer = createReducer(initialState, {
   }),
 });
 
-export interface AuthState {
-  isValidatingToken: boolean;
-  isTokenValid: boolean;
-}
+import type { AuthState } from "./authReducer.types";
 
 export default authReducer;
---FILE---
@@ -0,0 +1,4 @@
+export interface AuthState {
+  isValidatingToken: boolean;
+  isTokenValid: boolean;
+}
---FILE---
@@ -2,13 +2,7 @@ import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 
-export interface AutoHeightUIStatePayload {
-  isAutoHeightWithLimitsChanging: boolean;
-}
-
-export interface AutoHeightUIState {
-  isAutoHeightWithLimitsChanging: boolean;
-}
+import type { AutoHeightUIStatePayload, AutoHeightUIState } from "./autoHeightReducer.types";
 
 const initialState: AutoHeightUIState = {
   isAutoHeightWithLimitsChanging: false,
---FILE---
@@ -0,0 +1,7 @@
+export interface AutoHeightUIStatePayload {
+  isAutoHeightWithLimitsChanging: boolean;
+}
+
+export interface AutoHeightUIState {
+  isAutoHeightWithLimitsChanging: boolean;
+}
---FILE---
@@ -53,9 +53,6 @@ const buildingBlockReducer = createReducer(initialState, {
   },
 });
 
-export interface BuildingBlocksReduxState {
-  isDraggingBuildingBlocksToCanvas: boolean;
-  buildingBlockDragStartTimestamp?: number;
-}
+import type { BuildingBlocksReduxState } from "./buildingBlockReducer.types";
 
 export default buildingBlockReducer;
---FILE---
@@ -0,0 +1,4 @@
+export interface BuildingBlocksReduxState {
+  isDraggingBuildingBlocksToCanvas: boolean;
+  buildingBlockDragStartTimestamp?: number;
+}
---FILE---
@@ -0,0 +1,7 @@
+export interface CanvasSelectionState {
+  selectedWidgets: string[];
+  focusedWidget?: string;
+  lastSelectedWidget?: string;
+  isDragging: boolean;
+  isResizing: boolean;
+}
---FILE---
@@ -2,6 +2,7 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { SetCrudInfoModalOpenPayload } from "actions/crudInfoModalActions";
+import type { CrudInfoModalReduxState, GenerateCRUDSuccessInfoData } from "./crudInfoModalReducer.types";
 
 const initialState: CrudInfoModalReduxState = {
   crudInfoModalOpen: false,
@@ -21,14 +22,4 @@ const crudInfoModalReducer = createReducer(initialState, {
   },
 });
 
-export interface GenerateCRUDSuccessInfoData {
-  successImageUrl: string;
-  successMessage: string;
-}
-
-export interface CrudInfoModalReduxState {
-  crudInfoModalOpen: boolean;
-  generateCRUDSuccessInfo: GenerateCRUDSuccessInfoData | null;
-}
-
 export default crudInfoModalReducer;
---FILE---
@@ -0,0 +1,11 @@
+import type { SetCrudInfoModalOpenPayload } from "../../actions/crudInfoModalActions";
+
+export interface GenerateCRUDSuccessInfoData {
+  successImageUrl: string;
+  successMessage: string;
+}
+
+export interface CrudInfoModalReduxState {
+  crudInfoModalOpen: boolean;
+  generateCRUDSuccessInfo: GenerateCRUDSuccessInfoData | null;
+}
---FILE---
@@ -62,9 +62,6 @@ const datasourceNameReducer = createReducer(initialState, {
   },
 });
 
-export interface DatasourceNameReduxState {
-  isSaving: Record<string, boolean>;
-  errors: Record<string, boolean>;
-}
+import type { DatasourceNameReduxState } from "./datasourceNameReducer.types";
 
 export default datasourceNameReducer;
---FILE---
@@ -0,0 +1,4 @@
+export interface DatasourceNameReduxState {
+  isSaving: Record<string, boolean>;
+  errors: Record<string, boolean>;
+}
---FILE---
@@ -17,25 +17,7 @@ const initialState: DatasourcePaneReduxState = {
   selectedTableName: "",
 };
 
-export interface DatasourcePaneReduxState {
-  drafts: Record<string, Datasource>;
-  expandDatasourceId: string;
-  actionRouteInfo: Partial<{
-    baseApiId: string;
-    datasourceId: string;
-    baseParentEntityId: string;
-    baseApplicationId: string;
-  }>;
-  newDatasource: string;
-  viewMode: boolean;
-  collapsibleState: Record<string, boolean>;
-  defaultKeyValueArrayConfig: Array<string>;
-  responseTabHeight: number;
-
-  // This is the table selected on datasource preview,
-  // this needs to be used when new query is created
-  selectedTableName: string;
-}
+import type { DatasourcePaneReduxState } from "./datasourcePaneReducer.types";
 
 const datasourcePaneReducer = createReducer(initialState, {
   [ReduxActionTypes.UPDATE_DATASOURCE_DRAFT]: (
---FILE---
@@ -0,0 +1,18 @@
+import type { Datasource } from "@appsmith/entities/Datasource";
+
+export interface DatasourcePaneReduxState {
+  drafts: Record<string, Datasource>;
+  expandDatasourceId: string;
+  actionRouteInfo: Partial<{
+    baseApiId: string;
+    datasourceId: string;
+    baseParentEntityId: string;
+    baseApplicationId: string;
+  }>;
+  newDatasource: string;
+  viewMode: boolean;
+  collapsibleState: Record<string, boolean>;
+  defaultKeyValueArrayConfig: Array<string>;
+  responseTabHeight: number;
+  selectedTableName: string;
+}
---FILE---
@@ -7,6 +7,7 @@ import equal from "fast-deep-equal";
 import { ActionExecutionResizerHeight } from "PluginActionEditor/components/PluginActionResponse/constants";
 import { klona } from "klona";
 import type { GenericEntityItem } from "ee/entities/IDE/constants";
+import type { DebuggerReduxState, DebuggerContext, CanvasDebuggerState } from "./debuggerReducer.types";
 
 export const DefaultDebuggerContext = {
   scrollPosition: 0,
@@ -204,30 +205,4 @@ const debuggerReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface DebuggerReduxState {
-  logs: Log[];
-  isOpen: boolean;
-  errors: Record<string, Log>;
-  expandId: string;
-  hideErrors: boolean;
-  context: DebuggerContext;
-  stateInspector: {
-    selectedItem?: GenericEntityItem;
-  };
-}
-
-export interface DebuggerContext {
-  scrollPosition: number;
-  errorCount: number;
-  selectedDebuggerTab: string;
-  responseTabHeight: number;
-  selectedDebuggerFilter: string;
-}
-
-export interface CanvasDebuggerState {
-  open: boolean;
-  responseTabHeight: number;
-  selectedTab?: string;
-}
-
 export default debuggerReducer;
---FILE---
@@ -0,0 +1,28 @@
+import type { Log } from "../../entities/AppsmithConsole";
+import type { GenericEntityItem } from "../../ee/entities/IDE/constants";
+
+export interface DebuggerReduxState {
+  logs: Log[];
+  isOpen: boolean;
+  errors: Record<string, Log>;
+  expandId: string;
+  hideErrors: boolean;
+  context: DebuggerContext;
+  stateInspector: {
+    selectedItem?: GenericEntityItem;
+  };
+}
+
+export interface DebuggerContext {
+  scrollPosition: number;
+  errorCount: number;
+  selectedDebuggerTab: string;
+  responseTabHeight: number;
+  selectedDebuggerFilter: string;
+}
+
+export interface CanvasDebuggerState {
+  open: boolean;
+  responseTabHeight: number;
+  selectedTab?: string;
+}
---FILE---
@@ -175,50 +175,6 @@ export const widgetDraggingReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface DraggingGroupCenter {
-  widgetId?: string;
-  widgetType?: string;
-  top?: number;
-  left?: number;
-}
-export interface DragDetails {
-  dragGroupActualParent?: string;
-  draggingGroupCenter?: DraggingGroupCenter;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  newWidget?: any;
-  draggedOn?: string;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  dragOffset?: any;
-}
-
-export interface WidgetDragResizeState {
-  isDragging: boolean;
-  dragDetails: DragDetails;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  autoLayoutDragDetails: any;
-  isResizing: boolean;
-  anvil: {
-    highlightShown?: AnvilHighlightInfo;
-    spaceDistribution: {
-      isDistributingSpace: boolean;
-      widgetsEffected: {
-        section: string;
-        zones: string[];
-      };
-    };
-  };
-  lastSelectedWidget?: string;
-  focusedWidget?: string;
-  selectedWidgetAncestry: string[];
-  entityExplorerAncestry: string[];
-  selectedWidgets: string[];
-  isAutoCanvasResizing: boolean;
-  isDraggingDisabled: boolean;
-  blockSelection: boolean;
-  altFocus: boolean;
-}
+import type { DraggingGroupCenter, DragDetails, WidgetDragResizeState } from "./dragResizeReducer.types";
 
 export default widgetDraggingReducer;
---FILE---
@@ -0,0 +1,48 @@
+import type { AnvilHighlightInfo } from "../../layoutSystems/anvil/utils/anvilTypes";
+
+export interface DraggingGroupCenter {
+  widgetId?: string;
+  widgetType?: string;
+  top?: number;
+  left?: number;
+}
+
+export interface DragDetails {
+  dragGroupActualParent?: string;
+  draggingGroupCenter?: DraggingGroupCenter;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  newWidget?: any;
+  draggedOn?: string;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  dragOffset?: any;
+}
+
+export interface WidgetDragResizeState {
+  isDragging: boolean;
+  dragDetails: DragDetails;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  autoLayoutDragDetails: any;
+  isResizing: boolean;
+  anvil: {
+    highlightShown?: AnvilHighlightInfo;
+    spaceDistribution: {
+      isDistributingSpace: boolean;
+      widgetsEffected: {
+        section: string;
+        zones: string[];
+      };
+    };
+  };
+  lastSelectedWidget?: string;
+  focusedWidget?: string;
+  selectedWidgetAncestry: string[];
+  entityExplorerAncestry: string[];
+  selectedWidgets: string[];
+  isAutoCanvasResizing: boolean;
+  isDraggingDisabled: boolean;
+  blockSelection: boolean;
+  altFocus: boolean;
+}
---FILE---
@@ -64,14 +64,6 @@ const errorReducer = createReducer(initialState, {
   },
 });
 
-export interface ErrorReduxState {
-  safeCrash: boolean;
-  safeCrashCode?: ERROR_CODES;
-  currentError: {
-    sourceAction?: string;
-    message?: string;
-    stackTrace?: string;
-  };
-}
+import type { ErrorReduxState } from "./errorReducer.types";
 
 export default errorReducer;
---FILE---
@@ -0,0 +1,25 @@
+import type { ERROR_CODES } from "@appsmith/constants/ApiConstants";
+
+export interface ErrorPayload {
+  id: string;
+  message: string;
+  type?: string;
+  subType?: string;
+  source?: string;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  context?: Record<string, any>;
+  hideToast?: boolean;
+  show?: boolean;
+  showDebugButton?: boolean;
+}
+
+export interface ErrorReduxState {
+  safeCrash: boolean;
+  safeCrashCode?: ERROR_CODES;
+  currentError: {
+    sourceAction?: string;
+    message?: string;
+    stackTrace?: string;
+  };
+}
---FILE---
@@ -1,19 +1,6 @@
 import { createImmerReducer } from "utils/ReducerUtils";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
-import type { FocusEntityInfo } from "navigation/FocusEntity";
-
-export interface FocusState {
-  entityInfo: FocusEntityInfo;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  state: Record<string, any>;
-}
-
-export type FocusHistory = Record<string, FocusState>;
-
-export interface FocusHistoryState {
-  history: FocusHistory;
-}
+import type { FocusState, FocusHistory, FocusHistoryState } from "./focusHistoryReducer.types";
 
 const initialState: FocusHistoryState = {
   history: {},
---FILE---
@@ -0,0 +1,19 @@
+import type { FocusEntityInfo } from "navigation/FocusEntity";
+import { EditorState } from "ee/entities/IDE/constants";
+
+export interface FocusState {
+  entityInfo: FocusEntityInfo;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  state: Record<string, any>;
+}
+
+export type FocusHistory = Record<string, FocusState>;
+
+export interface FocusHistoryState {
+  history: FocusHistory;
+}
+
+// Re-export for backward compatibility
+export type { FocusEntityInfo };
+export { EditorState };
---FILE---
@@ -4,16 +4,20 @@ import {
   ReduxActionErrorTypes,
   ReduxActionTypes,
 } from "ee/constants/ReduxActionConstants";
-import type { GitConfig, MergeStatus } from "entities/GitSync";
-import { GitSyncModalTab } from "entities/GitSync";
-import type { GetSSHKeyResponseData, SSHKeyType } from "actions/gitSyncActions";
-import type { PageDefaultMeta } from "ee/api/ApplicationApi";
-
-export enum GitSettingsTab {
-  GENERAL = "GENERAL",
-  BRANCH = "BRANCH",
-  CD = "CD",
-}
+import { GitSettingsTab, GitSyncModalTab } from "./gitSyncReducer.types";
+import type {
+  GitConfig,
+  MergeStatus,
+  GetSSHKeyResponseData,
+  SSHKeyType,
+  PageDefaultMeta,
+  GitStatusData,
+  GitSyncReducerState,
+  GitErrorType,
+  GitMetadata,
+  GitDiscardResponse,
+  GitBranchDeleteState,
+} from "./gitSyncReducer.types";
 
 const initialState: GitSyncReducerState = {
   isGitSyncModalOpen: false,
@@ -693,149 +697,6 @@ const gitSyncReducer = createReducer(initialState, {
   }),
 });
 
-export interface GitStatusData {
-  modified: string[];
-  added: string[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  removed: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  pagesModified: any[];
-  pagesAdded: string[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  pagesRemoved: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  queriesModified: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  queriesAdded: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  queriesRemoved: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  jsObjectsModified: any[];
-  jsObjectsAdded: string[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  jsObjectsRemoved: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  datasourcesModified: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  datasourcesAdded: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  datasourcesRemoved: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  jsLibsModified: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  jsLibsAdded: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  jsLibsRemoved: any[];
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  conflicting: any[];
-  isClean: boolean;
-  aheadCount: number;
-  behindCount: number;
-  remoteBranch: string;
-  discardDocUrl: string;
-  migrationMessage: string;
-  modifiedPages: number;
-  modifiedDatasources: number;
-  modifiedJSObjects: number;
-  modifiedQueries: number;
-  modifiedJSLibs: number;
-  modifiedPackages?: number;
-  modifiedModules?: number;
-  modifiedModuleInstances?: number;
-}
-
-interface GitErrorPayloadType {
-  code: number | string;
-  errorType?: string;
-  message: string;
-  referenceDoc?: string;
-}
-
-export interface GitErrorType {
-  error: GitErrorPayloadType;
-  show?: boolean;
-  crash?: boolean;
-  logToSentry?: boolean;
-}
-
-export interface GitBranchDeleteState {
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  deleteBranch?: any;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  deleteBranchError?: any;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  deleteBranchWarning?: any;
-  deletingBranch?: boolean;
-}
-
-export interface GitDiscardResponse {
-  id: string;
-  modifiedBy: string;
-  userPermissions: string[];
-  name: string;
-  workspaceId: string;
-  isPublic: boolean;
-  pages: PageDefaultMeta[];
-  appIsExample: boolean;
-  color: string;
-  icon: string;
-  slug: string;
-  gitApplicationMetadata: {
-    branchName: string;
-    defaultBranchName: string;
-    remoteUrl: string;
-    browserSupportedRemoteUrl: string;
-    isRepoPrivate: boolean;
-    repoName: string;
-    defaultApplicationId: string;
-    lastCommittedAt: string;
-  };
-  lastDeployedAt: string;
-  evaluationVersion: number;
-  applicationVersion: number;
-  isManualUpdate: boolean;
-  isAutoUpdate: boolean;
-  appLayout: {
-    type: string;
-  };
-  new: boolean;
-  modifiedAt: string;
-}
-
-export type GitMetadata = {
-  branchName: string;
-  defaultBranchName: string;
-  remoteUrl: string;
-  repoName: string;
-  browserSupportedUrl?: string;
-  isRepoPrivate?: boolean;
-  browserSupportedRemoteUrl: string;
-  defaultApplicationId: string;
-  isProtectedBranch: boolean;
-  autoCommitConfig: {
-    enabled: boolean;
-  };
-  isAutoDeploymentEnabled?: boolean;
-} | null;
-
 export type GitSyncReducerState = GitBranchDeleteState & {
   isGitSyncModalOpen: boolean;
   isCommitting?: boolean;
---FILE---
@@ -0,0 +1,192 @@
+import type { GitConfig, MergeStatus } from "entities/GitSync";
+import { GitSyncModalTab } from "entities/GitSync";
+import type { GetSSHKeyResponseData, SSHKeyType } from "actions/gitSyncActions";
+import type { PageDefaultMeta } from "ee/api/ApplicationApi";
+
+export enum GitSettingsTab {
+  GENERAL = "GENERAL",
+  BRANCH = "BRANCH",
+  CD = "CD",
+}
+
+export interface GitStatusData {
+  modified: string[];
+  added: string[];
+  removed: any[];
+  pagesModified: any[];
+  pagesAdded: string[];
+  pagesRemoved: any[];
+  queriesModified: any[];
+  queriesAdded: any[];
+  queriesRemoved: any[];
+  jsObjectsModified: any[];
+  jsObjectsAdded: string[];
+  jsObjectsRemoved: any[];
+  datasourcesModified: any[];
+  datasourcesAdded: any[];
+  datasourcesRemoved: any[];
+  jsLibsModified: any[];
+  jsLibsAdded: any[];
+  jsLibsRemoved: any[];
+  conflicting: any[];
+  isClean: boolean;
+  aheadCount: number;
+  behindCount: number;
+  remoteBranch: string;
+  discardDocUrl: string;
+  migrationMessage: string;
+  modifiedPages: number;
+  modifiedDatasources: number;
+  modifiedJSObjects: number;
+  modifiedQueries: number;
+  modifiedJSLibs: number;
+  modifiedPackages?: number;
+  modifiedModules?: number;
+  modifiedModuleInstances?: number;
+}
+
+interface GitErrorPayloadType {
+  code: number | string;
+  errorType?: string;
+  message: string;
+  referenceDoc?: string;
+}
+
+export interface GitErrorType {
+  error: GitErrorPayloadType;
+  show?: boolean;
+  crash?: boolean;
+  logToSentry?: boolean;
+}
+
+export interface GitBranchDeleteState {
+  deleteBranch?: any;
+  deleteBranchError?: any;
+  deleteBranchWarning?: any;
+  deletingBranch?: boolean;
+}
+
+export interface GitDiscardResponse {
+  id: string;
+  modifiedBy: string;
+  userPermissions: string[];
+  name: string;
+  workspaceId: string;
+  isPublic: boolean;
+  pages: PageDefaultMeta[];
+  appIsExample: boolean;
+  color: string;
+  icon: string;
+  slug: string;
+  gitApplicationMetadata: {
+    branchName: string;
+    defaultBranchName: string;
+    remoteUrl: string;
+    browserSupportedRemoteUrl: string;
+    isRepoPrivate: boolean;
+    repoName: string;
+    defaultApplicationId: string;
+    lastCommittedAt: string;
+  };
+  lastDeployedAt: string;
+  evaluationVersion: number;
+  applicationVersion: number;
+  isManualUpdate: boolean;
+  isAutoUpdate: boolean;
+  appLayout: {
+    type: string;
+  };
+  new: boolean;
+  modifiedAt: string;
+}
+
+export type GitMetadata = {
+  branchName: string;
+  defaultBranchName: string;
+  remoteUrl: string;
+  repoName: string;
+  browserSupportedUrl?: string;
+  isRepoPrivate?: boolean;
+  browserSupportedRemoteUrl: string;
+  defaultApplicationId: string;
+  isProtectedBranch: boolean;
+  autoCommitConfig: {
+    enabled: boolean;
+  };
+  isAutoDeploymentEnabled?: boolean;
+} | null;
+
+export type GitSyncReducerState = GitBranchDeleteState & {
+  isGitSyncModalOpen: boolean;
+  isCommitting?: boolean;
+  isCommitSuccessful: boolean;
+
+  fetchingBranches: boolean;
+  isFetchingGlobalGitConfig: boolean;
+  isFetchingLocalGitConfig: boolean;
+
+  isFetchingGitStatus: boolean;
+  isFetchingMergeStatus: boolean;
+
+  activeGitSyncModalTab: GitSyncModalTab;
+  isErrorPopupVisible?: boolean;
+  globalGitConfig: GitConfig;
+
+  branches: Array<{ branchName: string; default: boolean }>;
+  showBranchPopup: boolean;
+
+  localGitConfig: GitConfig;
+  gitStatus?: GitStatusData;
+  mergeStatus?: MergeStatus;
+  connectError?: GitErrorType;
+  commitAndPushError?: GitErrorType;
+  pullError?: GitErrorType;
+  mergeError?: GitErrorType;
+  pullFailed?: boolean;
+  pullInProgress?: boolean;
+
+  isMerging?: boolean;
+  tempRemoteUrl?: string;
+
+  showRepoLimitErrorModal: boolean;
+  isDisconnectGitModalOpen: boolean;
+  disconnectingGitApp: {
+    id: string;
+    name: string;
+  };
+  useGlobalProfile?: boolean;
+
+  SSHKeyPair?: string;
+  deployKeyDocUrl?: string;
+  supportedKeyTypes?: SSHKeyType[];
+
+  isImportingApplicationViaGit?: boolean;
+  gitImportError?: any;
+
+  isDiscarding: boolean;
+  discard?: GitDiscardResponse;
+  discardError?: GitErrorType;
+
+  isSwitchingBranch: boolean;
+  switchingToBranch: string | null;
+  isDeploying: boolean;
+
+  protectedBranches: string[];
+  protectedBranchesLoading: boolean;
+  isUpdateProtectedBranchesLoading: boolean;
+
+  isAutocommitModalOpen: boolean;
+  togglingAutocommit: boolean;
+  triggeringAutocommit: boolean;
+  pollingAutocommitStatus: boolean;
+
+  gitMetadata: GitMetadata | null;
+  gitMetadataLoading: boolean;
+
+  isGitSettingsModalOpen: boolean;
+  activeGitSettingsModalTab: GitSettingsTab;
+};
+
+// Re-export imported types for backward compatibility
+export type { GitConfig, MergeStatus, GetSSHKeyResponseData, SSHKeyType, PageDefaultMeta };
+export { GitSyncModalTab };
---FILE---
@@ -77,14 +77,6 @@ const globalSearchReducer = createReducer(initialState, {
   }),
 });
 
-export interface GlobalSearchReduxState {
-  query: string;
-  modalOpen: boolean;
-  recentEntities: Array<RecentEntity>;
-  recentEntitiesRestored: boolean;
-  filterContext: {
-    category: SearchCategory;
-  };
-}
+import type { GlobalSearchReduxState } from "./globalSearchReducer.types";
 
 export default globalSearchReducer;
---FILE---
@@ -0,0 +1,11 @@
+import type { RecentEntity, SearchCategory } from "../../components/editorComponents/GlobalSearch/utils";
+
+export interface GlobalSearchReduxState {
+  query: string;
+  modalOpen: boolean;
+  recentEntities: Array<RecentEntity>;
+  recentEntitiesRestored: boolean;
+  filterContext: {
+    category: SearchCategory;
+  };
+}
---FILE---
@@ -23,10 +23,6 @@ const helpReducer = createReducer(initialState, {
   },
 });
 
-export interface HelpReduxState {
-  url: string;
-  modalOpen: boolean;
-  defaultRefinement: string;
-}
+import type { HelpReduxState } from "./helpReducer.types";
 
 export default helpReducer;
---FILE---
@@ -0,0 +1,5 @@
+export interface HelpReduxState {
+  url: string;
+  modalOpen: boolean;
+  defaultRefinement: string;
+}
---FILE---
@@ -121,27 +121,6 @@ const ideReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface IDEState {
-  view: EditorViewMode;
-  isListViewActive: boolean;
-  tabs: ParentEntityIDETabs;
-  showCreateModal: boolean;
-  renameEntity: string;
-  ideCanvasSideBySideHover: IDECanvasSideBySideHover;
-}
-
-export interface ParentEntityIDETabs {
-  [parentId: string]: IDETabs;
-}
-
-export interface IDETabs {
-  [EditorEntityTab.JS]: string[];
-  [EditorEntityTab.QUERIES]: string[];
-}
-
-export interface IDECanvasSideBySideHover {
-  navigated: boolean;
-  widgetTypes: string[];
-}
+import type { IDEState, ParentEntityIDETabs, IDETabs, IDECanvasSideBySideHover } from "./ideReducer.types";
 
 export default ideReducer;
---FILE---
@@ -0,0 +1,24 @@
+import { EditorEntityTab, EditorViewMode } from "../../ee/entities/IDE/constants";
+
+export interface IDEState {
+  view: EditorViewMode;
+  isListViewActive: boolean;
+  tabs: ParentEntityIDETabs;
+  showCreateModal: boolean;
+  renameEntity: string;
+  ideCanvasSideBySideHover: IDECanvasSideBySideHover;
+}
+
+export interface ParentEntityIDETabs {
+  [parentId: string]: IDETabs;
+}
+
+export interface IDETabs {
+  [EditorEntityTab.JS]: string[];
+  [EditorEntityTab.QUERIES]: string[];
+}
+
+export interface IDECanvasSideBySideHover {
+  navigated: boolean;
+  widgetTypes: string[];
+}
---FILE---
@@ -39,10 +39,6 @@ const importReducer = createReducer(initialState, {
   },
 });
 
-export interface ImportReduxState {
-  isCurlModalOpen: boolean;
-  isImportingCurl: boolean;
-  errorPayload: Record<string, unknown>;
-}
+import type { ImportReduxState } from "./importReducer.types";
 
 export default importReducer;
---FILE---
@@ -0,0 +1,5 @@
+export interface ImportReduxState {
+  isCurlModalOpen: boolean;
+  isImportingCurl: boolean;
+  errorPayload: Record<string, unknown>;
+}
---FILE---
@@ -62,9 +62,6 @@ const jsObjectNameReducer = createReducer(initialState, {
   },
 });
 
-export interface JSObjectNameReduxState {
-  isSaving: Record<string, boolean>;
-  errors: Record<string, boolean>;
-}
+import type { JSObjectNameReduxState } from "./jsObjectNameReducer.types";
 
 export default jsObjectNameReducer;
---FILE---
@@ -0,0 +1,4 @@
+export interface JSObjectNameReduxState {
+  isSaving: Record<string, boolean>;
+  errors: Record<string, boolean>;
+}
---FILE---
@@ -6,28 +6,12 @@ import {
 } from "ee/constants/ReduxActionConstants";
 import type { JSCollection } from "entities/JSCollection";
 import { ActionExecutionResizerHeight } from "PluginActionEditor/components/PluginActionResponse/constants";
+import { JSEditorTab } from "./jsPaneReducer.types";
+import type { JSPaneReduxState, JSPaneDebuggerState } from "./jsPaneReducer.types";
 
-export enum JSEditorTab {
-  CODE = "CODE",
-  SETTINGS = "SETTINGS",
-}
 
-export interface JSPaneDebuggerState {
-  open: boolean;
-  responseTabHeight: number;
-  selectedTab?: string;
-}
 
-export interface JsPaneReduxState {
-  isCreating: boolean;
-  isSaving: Record<string, boolean>;
-  isDeleting: Record<string, boolean>;
-  isDirty: Record<string, boolean>;
-  selectedConfigTab: JSEditorTab;
-  debugger: JSPaneDebuggerState;
-}
-
-const initialState: JsPaneReduxState = {
+const initialState: JSPaneReduxState = {
   isCreating: false,
   isSaving: {},
   isDeleting: {},
---FILE---
@@ -0,0 +1,20 @@
+export enum JSEditorTab {
+  CODE = "CODE",
+  SETTINGS = "SETTINGS",
+}
+
+export interface JSPaneDebuggerState {
+  open: boolean;
+  responseTabHeight: number;
+  selectedTab?: string;
+}
+
+export interface JSPaneReduxState {
+  isCreating: boolean;
+  isSaving: Record<string, boolean>;
+  isDeleting: Record<string, boolean>;
+  isDirty: Record<string, boolean>;
+  selectedConfigTab: JSEditorTab;
+  debugger: JSPaneDebuggerState;
+  isFetching?: boolean;
+}
---FILE---
@@ -2,28 +2,8 @@ import { createImmerReducer } from "utils/ReducerUtils";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 
-export enum AlertType {
-  SUCCESS = "SUCCESS",
-  WARNING = "WARNING",
-  ERROR = "ERROR",
-}
-
-export enum CONVERSION_STATES {
-  START = "START",
-  CONFIRM_CONVERSION = "CONFIRM_CONVERSION",
-  SNAPSHOT_SPINNER = "SNAPSHOT_SPINNER",
-  CONVERSION_SPINNER = "CONVERSION_SPINNER",
-  COMPLETED_SUCCESS = "COMPLETED_SUCCESS",
-  COMPLETED_WARNING = "COMPLETED_WARNING",
-  COMPLETED_ERROR = "COMPLETED_ERROR",
-  SNAPSHOT_START = "SNAPSHOT_START",
-  DISCARD_SNAPSHOT = "DISCARD_SNAPSHOT",
-  RESTORING_SNAPSHOT_SPINNER = "RESTORING_SNAPSHOT_SPINNER",
-}
-
-export interface SnapshotDetails {
-  updatedTime: string;
-}
+import { AlertType, CONVERSION_STATES } from "./layoutConversionReducer.types";
+import type { SnapshotDetails, layoutConversionReduxState } from "./layoutConversionReducer.types";
 
 const initialState: layoutConversionReduxState = {
   snapshotDetails: undefined,
@@ -65,11 +45,6 @@ const layoutConversionReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface layoutConversionReduxState {
-  snapshotDetails: SnapshotDetails | undefined;
-  conversionError: Error | undefined;
-  conversionState: CONVERSION_STATES;
-  isConverting: boolean;
-}
+import type { layoutConversionReduxState } from "./layoutConversionReducer.types";
 
 export default layoutConversionReducer;
---FILE---
@@ -0,0 +1,32 @@
+// Using built-in Error type instead of importing from AppsmithConsole
+type Error = globalThis.Error;
+
+export enum AlertType {
+  SUCCESS = "SUCCESS",
+  WARNING = "WARNING",
+  ERROR = "ERROR",
+}
+
+export enum CONVERSION_STATES {
+  START = "START",
+  CONFIRM_CONVERSION = "CONFIRM_CONVERSION",
+  SNAPSHOT_SPINNER = "SNAPSHOT_SPINNER",
+  CONVERSION_SPINNER = "CONVERSION_SPINNER",
+  COMPLETED_SUCCESS = "COMPLETED_SUCCESS",
+  COMPLETED_WARNING = "COMPLETED_WARNING",
+  COMPLETED_ERROR = "COMPLETED_ERROR",
+  SNAPSHOT_START = "SNAPSHOT_START",
+  DISCARD_SNAPSHOT = "DISCARD_SNAPSHOT",
+  RESTORING_SNAPSHOT_SPINNER = "RESTORING_SNAPSHOT_SPINNER",
+}
+
+export interface SnapshotDetails {
+  updatedTime: string;
+}
+
+export interface layoutConversionReduxState {
+  snapshotDetails: SnapshotDetails | undefined;
+  conversionError: Error | undefined;
+  conversionState: CONVERSION_STATES;
+  isConverting: boolean;
+}
---FILE---
@@ -8,18 +8,7 @@ import recommendedLibraries from "pages/Editor/Explorer/Libraries/recommendedLib
 import type { JSLibrary } from "workers/common/JSLibrary";
 import { defaultLibraries } from "workers/common/JSLibrary";
 
-export enum InstallState {
-  Queued,
-  Installing,
-  Failed,
-  Success,
-}
-
-export interface LibraryState {
-  installationStatus: Record<string, InstallState>;
-  installedLibraries: JSLibrary[];
-  isInstallerOpen: boolean;
-}
+import { InstallState, type LibraryState } from "./libraryReducer.types";
 
 const initialState = {
   isInstallerOpen: false,
---FILE---
@@ -0,0 +1,14 @@
+import type { JSLibrary } from "../../workers/common/JSLibrary";
+
+export enum InstallState {
+  Queued,
+  Installing,
+  Failed,
+  Success,
+}
+
+export interface LibraryState {
+  installationStatus: Record<string, InstallState>;
+  installedLibraries: JSLibrary[];
+  isInstallerOpen: boolean;
+}
---FILE---
@@ -0,0 +1,13 @@
+export interface MainCanvasReduxState {
+  initialized: boolean;
+  width: number;
+  height: number;
+  isPreviewMode: boolean;
+  mainCanvasProps: {
+    width: number;
+    height: number;
+    parentRowSpace: number;
+    parentColumnSpace: number;
+    minHeight: number;
+  };
+}
---FILE---
@@ -19,19 +19,7 @@ const modalActionReducer = createReducer(initialState, {
   },
 });
 
-// different types of operations that involve using modals
-export enum ModalType {
-  RUN_ACTION = "RUN_ACTION",
-}
-
-// some meta-data about the Modal.
-export interface ModalInfo {
-  name: string;
-  modalOpen: boolean;
-  modalType: ModalType;
-}
-export interface ModalActionReduxState {
-  modals: ModalInfo[];
-}
+import { ModalType } from "./modalActionReducer.types";
+import type { ModalInfo, ModalActionReduxState } from "./modalActionReducer.types";
 
 export default modalActionReducer;
---FILE---
@@ -0,0 +1,15 @@
+// different types of operations that involve using modals
+export enum ModalType {
+  RUN_ACTION = "RUN_ACTION",
+}
+
+// some meta-data about the Modal.
+export interface ModalInfo {
+  name: string;
+  modalOpen: boolean;
+  modalType: ModalType;
+}
+
+export interface ModalActionReduxState {
+  modals: ModalInfo[];
+}
---FILE---
@@ -9,11 +9,7 @@ const initialState: OneClickBindingState = {
   showOptions: false,
 };
 
-export interface OneClickBindingState {
-  isConnecting: boolean;
-  config: WidgetQueryGenerationFormConfig | null;
-  showOptions: boolean;
-}
+import type { OneClickBindingState } from "./oneClickBindingReducer.types";
 
 const oneClickBindingReducer = createReducer(initialState, {
   [ReduxActionTypes.BIND_WIDGET_TO_DATASOURCE]: (
---FILE---
@@ -0,0 +1,7 @@
+import type { WidgetQueryGenerationFormConfig } from "../../WidgetQueryGenerators/types";
+
+export interface OneClickBindingState {
+  isConnecting: boolean;
+  config: WidgetQueryGenerationFormConfig | null;
+  showOptions: boolean;
+}
---FILE---
@@ -4,9 +4,7 @@ import { DEFAULT_PROPERTY_PANE_WIDTH } from "constants/AppConstants";
 import { createImmerReducer } from "utils/ReducerUtils";
 import type { ShowPropertyPanePayload } from "actions/propertyPaneActions";
 
-export interface SelectedPropertyPanel {
-  [path: string]: number;
-}
+import type { SelectedPropertyPanel } from "./propertyPaneReducer.types";
 
 const initialState: PropertyPaneReduxState = {
   isVisible: false,
@@ -116,17 +114,6 @@ const propertyPaneReducer = createImmerReducer(initialState, {
   },
 });
 
-export interface PropertyPaneReduxState {
-  widgetId?: string;
-  isVisible: boolean;
-  lastWidgetId?: string;
-  isVisibleBeforeAction?: boolean;
-  isNew: boolean;
-  selectedPropertyPanel: SelectedPropertyPanel;
-  propertyControlId?: string;
-  widgetChildProperty?: string;
-  width: number;
-  focusedProperty?: string;
-}
+import type { PropertyPaneReduxState } from "./propertyPaneReducer.types";
 
 export default propertyPaneReducer;
---FILE---
@@ -0,0 +1,16 @@
+export interface SelectedPropertyPanel {
+  [path: string]: number;
+}
+
+export interface PropertyPaneReduxState {
+  widgetId?: string;
+  isVisible: boolean;
+  lastWidgetId?: string;
+  isVisibleBeforeAction?: boolean;
+  isNew: boolean;
+  selectedPropertyPanel: SelectedPropertyPanel;
+  propertyControlId?: string;
+  widgetChildProperty?: string;
+  width: number;
+  focusedProperty?: string;
+}
---FILE---
@@ -27,7 +27,4 @@ export const widgetReflowReducer = createReducer(initialState, {
   },
 });
 
-export interface widgetReflow {
-  isReflowing: boolean;
-  reflowingWidgets: ReflowedSpaceMap;
-}
+import type { widgetReflow } from "./reflowReducer.types";
---FILE---
@@ -0,0 +1,6 @@
+import type { ReflowedSpaceMap } from "../../reflow/reflowTypes";
+
+export interface widgetReflow {
+  isReflowing: boolean;
+  reflowingWidgets: ReflowedSpaceMap;
+}
---FILE---
@@ -0,0 +1,6 @@
+export interface ReleasesState {
+  newReleasesCount: number;
+  releaseItems: Array<any>; // TODO: Add proper type for release items
+  hasStartedFetching: boolean;
+  hasFetchedReleases: boolean;
+}
---FILE---
@@ -2,6 +2,7 @@ import { createReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import type { ShowPropertyPanePayload } from "actions/propertyPaneActions";
+import type { TableFilterPaneReduxState } from "./tableFilterPaneReducer.types";
 
 const initialState: TableFilterPaneReduxState = {
   isVisible: false,
@@ -63,11 +64,4 @@ const tableFilterPaneReducer = createReducer(initialState, {
   },
 });
 
-export interface TableFilterPaneReduxState {
-  isVisible: boolean;
-  widgetId?: string;
-  lastWidgetId?: string;
-  isVisibleBeforeAction?: boolean;
-}
-
 export default tableFilterPaneReducer;
---FILE---
@@ -0,0 +1,8 @@
+import type { ShowPropertyPanePayload } from "../../actions/propertyPaneActions";
+
+export interface TableFilterPaneReduxState {
+  isVisible: boolean;
+  widgetId?: string;
+  lastWidgetId?: string;
+  isVisibleBeforeAction?: boolean;
+}
---FILE---
@@ -4,7 +4,7 @@ import {
   ReduxActionErrorTypes,
   ReduxActionTypes,
 } from "ee/constants/ReduxActionConstants";
-import type { Template, TemplateFiltersResponse } from "api/TemplatesApi";
+import type { Template, TemplateFiltersResponse } from "api/TemplatesApi.types";
 
 const initialState: TemplatesReduxState = {
   isImportingTemplate: false,
---FILE---
@@ -0,0 +1,10 @@
+export interface TemplatesReduxState {
+  isImportingTemplate: boolean;
+  isImportingTemplateToOrg: boolean;
+  templateId: string;
+  templateWorkspaceId: string;
+  workspaceId: string;
+  templateTitle: string;
+  templatePage: any; // TODO: Add proper type for template page
+  filters: any; // TODO: Add proper type for filters
+}
---FILE---
@@ -2,7 +2,8 @@ import { createImmerReducer } from "utils/ReducerUtils";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import { ReduxActionTypes } from "ee/constants/ReduxActionConstants";
 import { dark, light, theme } from "constants/DefaultTheme";
-import { ThemeMode } from "selectors/themeSelectors";
+import type { ThemeState, HeaderMetaState } from "./themeReducer.types";
+import { ThemeMode } from "./themeReducer.types";
 
 const initialState: ThemeState = {
   mode: ThemeMode.LIGHT,
@@ -17,18 +18,6 @@ const initialState: ThemeState = {
   showHeaderSeparator: false,
 };
 
-export type ThemeState = HeaderMetaState & {
-  mode: ThemeMode;
-  // TODO: Fix this the next time the file is edited
-  // eslint-disable-next-line @typescript-eslint/no-explicit-any
-  theme: any;
-};
-
-export interface HeaderMetaState {
-  hideHeaderShadow: boolean;
-  showHeaderSeparator: boolean;
-}
-
 const themeReducer = createImmerReducer(initialState, {
   [ReduxActionTypes.SET_THEME]: (
     draftState: ThemeState,
---FILE---
@@ -0,0 +1,16 @@
+import { ThemeMode } from "../../selectors/themeSelectors";
+
+export interface HeaderMetaState {
+  hideHeaderShadow: boolean;
+  showHeaderSeparator: boolean;
+}
+
+export type ThemeState = HeaderMetaState & {
+  mode: ThemeMode;
+  // TODO: Fix this the next time the file is edited
+  // eslint-disable-next-line @typescript-eslint/no-explicit-any
+  theme: any;
+};
+
+// Re-export for backward compatibility
+export { ThemeMode };
---FILE---
@@ -32,10 +32,6 @@ const tourReducer = createReducer(initialState, {
   }),
 });
 
-export interface TourReducerState {
-  isTourInProgress: boolean;
-  activeTourType?: TourType;
-  activeTourIndex: number;
-}
+import type { TourReducerState } from "./tourReducer.types";
 
 export default tourReducer;
---FILE---
@@ -0,0 +1,7 @@
+import type { TourType } from "../../entities/Tour";
+
+export interface TourReducerState {
+  isTourInProgress: boolean;
+  activeTourType?: TourType;
+  activeTourIndex: number;
+}
---FILE---
@@ -60,7 +60,7 @@ import {
 } from "utils/ApiPaneUtils";
 import { updateReplayEntity } from "actions/pageActions";
 import { ENTITY_TYPE } from "ee/entities/AppsmithConsole/utils";
-import type { Plugin } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
 import {
   getPostBodyFormat,
   setExtraFormData,
---FILE---
@@ -72,7 +72,7 @@ import type { WidgetAddChild } from "actions/pageActions";
 import { runAction } from "actions/pluginActionActions";
 import { selectWidgetInitAction } from "actions/widgetSelectionActions";
 import type { ApiResponse } from "api/ApiResponses";
-import type { Template } from "api/TemplatesApi";
+import type { Template } from "api/TemplatesApi.types";
 import type { Action } from "entities/Action";
 import { PluginType } from "entities/Action";
 import type { JSCollection } from "entities/JSCollection";
---FILE---
@@ -1,7 +1,7 @@
 import type { WidgetAddChild } from "actions/pageActions";
 import type { ReduxAction } from "ee/constants/ReduxActionConstants";
 import type { WidgetDraggingUpdateParams } from "layoutSystems/common/canvasArenas/ArenaTypes";
-import type { FlattenedWidgetProps } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import { PaginationType, PluginType, type Action } from "entities/Action";
 
 export const skeletonWidget: FlattenedWidgetProps = {
---FILE---
@@ -12,7 +12,7 @@ import { snapToGrid } from "utils/helpers";
 import { areIntersecting } from "utils/boxHelpers";
 import type { WidgetProps } from "widgets/BaseWidget";
 import { getWidgets } from "sagas/selectors";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import { SelectionRequestType } from "sagas/WidgetSelectUtils";
 import type { SelectedArenaDimensions } from "layoutSystems/fixedlayout/editor/FixedLayoutCanvasArenas/CanvasSelectionArena";
 
---FILE---
@@ -11,7 +11,7 @@ import { toast } from "@appsmith/ads";
 import type {
   PublishCommunityTemplateRequest,
   PublishCommunityTemplateResponse,
-} from "api/TemplatesApi";
+} from "api/TemplatesApi.types";
 import TemplatesAPI from "api/TemplatesApi";
 import { getCurrentWorkspaceId } from "ee/selectors/selectedWorkspaceSelectors";
 import { getCurrentApplicationId } from "selectors/editorSelectors";
---FILE---
@@ -44,7 +44,7 @@ import { createLogTitleString } from "components/editorComponents/Debugger/helpe
 import AppsmithConsole from "utils/AppsmithConsole";
 import { getWidget } from "./selectors";
 import AnalyticsUtil, { AnalyticsEventType } from "ee/utils/AnalyticsUtil";
-import type { Plugin } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
 import { getCurrentPageId } from "selectors/editorSelectors";
 import type { WidgetProps } from "widgets/BaseWidget";
 import * as log from "loglevel";
---FILE---
@@ -33,7 +33,7 @@ import {
 import type {
   CanvasWidgetsReduxState,
   FlattenedWidgetProps,
-} from "reducers/entityReducers/canvasWidgetsReducer";
+} from "reducers/entityReducers/canvasWidgetsReducer.types";
 import { updateWidgetMetaPropAndEval } from "actions/metaActions";
 import {
   closePropertyPane,
---FILE---
@@ -4,7 +4,7 @@ import {
   ReduxActionTypes,
   ReduxActionErrorTypes,
 } from "ee/constants/ReduxActionConstants";
-import type { DefaultPlugin, PluginFormPayload } from "api/PluginApi";
+import type { DefaultPlugin, PluginFormPayload } from "api/PluginApi.types";
 import PluginsApi from "api/PluginApi";
 import { validateResponse } from "sagas/ErrorSagas";
 import { getCurrentWorkspaceId } from "ee/selectors/selectedWorkspaceSelectors";
@@ -16,7 +16,7 @@ import {
   getPlugins,
 } from "ee/selectors/entitiesSelector";
 import type { Datasource } from "entities/Datasource";
-import type { Plugin } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
 import {
   fetchPluginFormConfigsSuccess,
   fetchPluginFormConfigSuccess,
---FILE---
@@ -60,8 +60,8 @@ import {
   integrationEditorURL,
   queryEditorIdURL,
 } from "ee/RouteBuilder";
-import type { GenerateCRUDEnabledPluginMap, Plugin } from "api/PluginApi";
-import { UIComponentTypes } from "api/PluginApi";
+import type { GenerateCRUDEnabledPluginMap, Plugin } from "api/PluginApi.types";
+import { UIComponentTypes } from "api/PluginApi.types";
 import { getUIComponent } from "pages/Editor/QueryEditor/helpers";
 import { FormDataPaths } from "workers/Evaluation/formEval";
 import { fetchDynamicValuesSaga } from "./FormEvaluationSaga";
---FILE---
@@ -78,8 +78,8 @@ import { generateAutoHeightLayoutTreeAction } from "actions/autoHeightActions";
 import { SelectionRequestType } from "sagas/WidgetSelectUtils";
 import { startFormEvaluations } from "actions/evaluationActions";
 import { getUIComponent } from "pages/Editor/QueryEditor/helpers";
-import type { Plugin } from "api/PluginApi";
-import { UIComponentTypes } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
+import { UIComponentTypes } from "api/PluginApi.types";
 import { getCurrentEnvironmentId } from "ee/selectors/environmentSelectors";
 import { updateAndSaveAnvilLayout } from "layoutSystems/anvil/utils/anvilChecksUtils";
 import type { ReplayOperation } from "entities/Replay/ReplayEntity/ReplayOperations";
---FILE---
@@ -32,7 +32,7 @@ import type {
   FetchTemplateResponse,
   ImportTemplateResponse,
   TemplateFiltersResponse,
-} from "api/TemplatesApi";
+} from "api/TemplatesApi.types";
 import TemplatesAPI from "api/TemplatesApi";
 import { toast } from "@appsmith/ads";
 import { APP_MODE } from "entities/App";
---FILE---
@@ -3,7 +3,7 @@ import {
   BlueprintOperationActionTypes,
   type WidgetBlueprint,
 } from "WidgetProvider/constants";
-import type { FlattenedWidgetProps } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import type { WidgetProps } from "widgets/BaseWidget";
 import { generateReactKey } from "utils/generators";
 import { call, select } from "redux-saga/effects";
---FILE---
@@ -3,7 +3,8 @@ import type { WidgetType } from "constants/WidgetConstants";
 import { MAIN_CONTAINER_WIDGET_ID } from "constants/WidgetConstants";
 import { get, set } from "lodash";
 import { useSelector } from "react-redux";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import { LayoutSystemTypes } from "layoutSystems/types";
 import { select } from "redux-saga/effects";
 import WidgetFactory from "WidgetProvider/factory";
---FILE---
@@ -34,10 +34,8 @@ import {
 } from "constants/WidgetConstants";
 import _, { cloneDeep, get, isString, set, uniq } from "lodash";
 import log from "loglevel";
-import type {
-  CanvasWidgetsReduxState,
-  FlattenedWidgetProps,
-} from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import {
   actionChannel,
   all,
---FILE---
@@ -1,7 +1,7 @@
 import type { OccupiedSpace } from "constants/CanvasEditorConstants";
 import { klona } from "klona";
 import { get } from "lodash";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type { WidgetProps } from "widgets/BaseWidget";
 import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import type { CopiedWidgetGroup } from "./WidgetOperationUtils";
---FILE---
@@ -1,4 +1,4 @@
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import {
   deselectAll,
   pushPopWidgetSelection,
---FILE---
@@ -4,11 +4,11 @@ import {
   MAIN_CONTAINER_WIDGET_ID,
 } from "constants/WidgetConstants";
 import { APP_MODE } from "entities/App";
-import type { AutoHeightLayoutTreeReduxState } from "reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer";
+import type { AutoHeightLayoutTreeReduxState } from "reducers/entityReducers/autoHeightReducers/autoHeightLayoutTreeReducer.types";
 import type {
   CanvasWidgetsReduxState,
   FlattenedWidgetProps,
-} from "reducers/entityReducers/canvasWidgetsReducer";
+} from "reducers/entityReducers/canvasWidgetsReducer.types";
 import { select } from "redux-saga/effects";
 import { getWidgetMetaProps, getWidgets } from "sagas/selectors";
 import { selectCombinedPreviewMode } from "selectors/gitModSelectors";
---FILE---
@@ -31,7 +31,7 @@ import { updateMultipleWidgetPropertiesAction } from "actions/controlActions";
 import type { UpdateWidgetAutoHeightPayload } from "actions/autoHeightActions";
 import { generateAutoHeightLayoutTreeAction } from "actions/autoHeightActions";
 import { computeChangeInPositionBasedOnDelta } from "utils/autoHeight/reflow";
-import type { CanvasLevelsReduxState } from "reducers/entityReducers/autoHeightReducers/canvasLevelsReducer";
+import type { CanvasLevelsReduxState } from "reducers/entityReducers/autoHeightReducers/canvasLevelsReducer.types";
 import {
   getAutoHeightLayoutTree,
   getCanvasLevelMap,
---FILE---
@@ -4,7 +4,7 @@ import memoize from "proxy-memoize";
 import type {
   CanvasWidgetsReduxState,
   FlattenedWidgetProps,
-} from "reducers/entityReducers/canvasWidgetsReducer";
+} from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type { WidgetProps } from "widgets/BaseWidget";
 import _, { defaults, omit } from "lodash";
 import type { WidgetType } from "constants/WidgetConstants";
@@ -15,7 +15,7 @@ import { getActions, getPlugins } from "ee/selectors/entitiesSelector";
 import type { Plugin } from "api/PluginApi";
 import type { DragDetails } from "reducers/uiReducers/dragResizeReducer";
 import type { DataTreeForActionCreator } from "components/editorComponents/ActionCreator/types";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 
 export const getWidgets = (state: AppState): CanvasWidgetsReduxState => {
   return state.entities.canvasWidgets;
---FILE---
@@ -30,7 +30,7 @@ import {
 import "url-search-params-polyfill";
 import type { AppState } from "ee/reducers";
 import { getSelectedAppThemeProperties } from "./appThemingSelectors";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
 import _, { get } from "lodash";
 import type { EvaluationError } from "utils/DynamicBindingUtils";
 import { getEvalErrorPath } from "utils/DynamicBindingUtils";
@@ -43,7 +43,7 @@ import {
 } from "ee/selectors/workflowSelectors";
 import { getCurrentApplication } from "ee/selectors/applicationSelectors";
 import { getCurrentAppWorkspace } from "ee/selectors/selectedWorkspaceSelectors";
-import type { PageListReduxState } from "reducers/entityReducers/pageListReducer";
+import type { PageListReduxState } from "reducers/entityReducers/pageListReducer.types";
 
 export const getLoadingEntities = (state: AppState) =>
   state.evaluations.loadingEntities;
---FILE---
@@ -2,7 +2,7 @@ import { Severity, LOG_CATEGORY } from "entities/AppsmithConsole";
 import { ENTITY_TYPE } from "ee/entities/AppsmithConsole/utils";
 import LOG_TYPE from "entities/AppsmithConsole/logtype";
 import type { DataTree } from "entities/DataTree/dataTreeTypes";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import { PropertyEvaluationErrorType } from "utils/DynamicBindingUtils";
 import { getFilteredErrors } from "./debuggerSelectors";
 
---FILE---
@@ -3,7 +3,7 @@ import type { WidgetEntity } from "ee/entities/DataTree/types";
 import type { DataTree } from "entities/DataTree/dataTreeTypes";
 import { isEmpty } from "lodash";
 import type { AppState } from "ee/reducers";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import { createSelector } from "reselect";
 import { getWidgets } from "sagas/selectors";
 import {
---FILE---
@@ -3,7 +3,7 @@ import { find, get, set } from "lodash";
 import { createSelector } from "reselect";
 import type { WidgetEntity } from "ee/entities/DataTree/types";
 import type { DataTree, DataTreeEntity } from "entities/DataTree/dataTreeTypes";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type {
   PropertyPaneReduxState,
   SelectedPropertyPanel,
---FILE---
@@ -2,7 +2,7 @@ import { createSelector } from "reselect";
 import { get, set } from "lodash";
 import type { AppState } from "ee/reducers";
 
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import {
   getParentWithEnhancementFn,
   getWidgetEnhancementFn,
---FILE---
@@ -11,7 +11,7 @@ import {
 import { snapToGrid } from "./helpers";
 import type { OccupiedSpace } from "constants/CanvasEditorConstants";
 import defaultTemplate from "templates/default";
-import type { FlattenedWidgetProps } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import type { WidgetType } from "../WidgetProvider/factory";
 import type { DSLWidget } from "WidgetProvider/constants";
 import type { BlockSpace, GridProps } from "reflow/reflowTypes";
---FILE---
@@ -1,4 +1,4 @@
-import type { Plugin } from "api/PluginApi";
+import type { Plugin } from "api/PluginApi.types";
 import {
   DATASOURCE_DB_FORM,
   DATASOURCE_REST_API_FORM,
---FILE---
@@ -1,6 +1,6 @@
 import { getAssetUrl } from "ee/utils/airgapHelpers";
 import { ASSETS_CDN_URL } from "constants/ThirdPartyConstants";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 
 export const metaWidgetState: MetaWidgetsReduxState = {
   baowuczcgg: {
---FILE---
@@ -1,6 +1,6 @@
 import type { OccupiedSpace } from "constants/CanvasEditorConstants";
 import { GridDefaults } from "constants/WidgetConstants";
-import type { FlattenedWidgetProps } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { FlattenedWidgetProps } from "WidgetProvider/constants";
 import type {
   GridProps,
   ReflowedSpace,
---FILE---
@@ -1,7 +1,7 @@
 import type { WidgetEntity } from "ee/entities/DataTree/types";
 import type { DataTree } from "entities/DataTree/dataTreeTypes";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import {
   buildChildWidgetTree,
   widgetErrorsFromStaticProps,
---FILE---
@@ -15,8 +15,8 @@ import {
 } from "constants/WidgetConstants";
 import WidgetFactory from "../WidgetProvider/factory";
 import type { WidgetProps } from "widgets/BaseWidget";
-import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { LoadingEntitiesState } from "reducers/evaluationReducers/loadingEntitiesReducer.types";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { WidgetError } from "widgets/BaseWidget";
 import { get } from "lodash";
 import type { DataTreeError } from "utils/DynamicBindingUtils";
---FILE---
@@ -23,7 +23,7 @@ import { Component } from "react";
 import type {
   ModifyMetaWidgetPayload,
   UpdateMetaWidgetPropertyPayload,
-} from "reducers/entityReducers/metaWidgetsReducer";
+} from "reducers/entityReducers/metaWidgetsReducer.types";
 import { SelectionRequestType } from "sagas/WidgetSelectUtils";
 import shallowequal from "shallowequal";
 import AppsmithConsole from "utils/AppsmithConsole";
---FILE---
@@ -36,7 +36,7 @@ import {
   WIDGET_TAGS,
 } from "constants/WidgetConstants";
 import { EventType } from "constants/AppsmithActionConstants/ActionConstants";
-import type { ModifyMetaWidgetPayload } from "reducers/entityReducers/metaWidgetsReducer";
+import type { ModifyMetaWidgetPayload } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { WidgetState } from "../../BaseWidget";
 import type { SetterConfig, Stylesheet } from "entities/AppTheming";
 import type {
---FILE---
@@ -4,7 +4,7 @@ import { diff as deepDiff, applyChange, revertChange } from "deep-diff";
 
 import type { DSLDiff } from "./replayUtils";
 import { processDiff, getPathsFromDiff } from "./replayUtils";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 
 const _DIFF_ = "diff";
 
---FILE---
@@ -17,8 +17,8 @@ import { klona } from "klona";
 import { getDynamicBindings, isDynamicValue } from "utils/DynamicBindingUtils";
 import { evaluateSync, setEvalContext } from "../evaluate";
 import type { DescendantWidgetMap } from "sagas/WidgetOperationUtils";
-import type { MetaState } from "reducers/entityReducers/metaReducer";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { MetaState } from "reducers/entityReducers/metaReducer/index.types";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 import type { EvalMetaUpdates } from "ee/workers/common/DataTreeEvaluator/types";
 import type { DataTree } from "entities/DataTree/dataTreeTypes";
 import { validateAndParseWidgetProperty } from "workers/common/DataTreeEvaluator/validationUtils";
---FILE---
@@ -31,8 +31,8 @@ import {
   newWebWorkerSpanData,
   profileAsyncFn,
 } from "instrumentation/generateWebWorkerTraces";
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { Attributes } from "instrumentation/types";
 
 // TODO: Fix this the next time the file is edited
---FILE---
@@ -1,7 +1,7 @@
 import { get, set } from "lodash";
 import type { Diff } from "deep-diff";
 
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
 
 export type DSLDiff = Diff<CanvasWidgetsReduxState, CanvasWidgetsReduxState>;
 
---FILE---
@@ -2,8 +2,8 @@ import type { unEvalAndConfigTree } from "entities/DataTree/dataTreeTypes";
 import type { ActionValidationConfigMap } from "constants/PropertyControlConstants";
 import type { AppTheme } from "entities/AppTheming";
 
-import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer";
-import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer";
+import type { CanvasWidgetsReduxState } from "reducers/entityReducers/canvasWidgetsReducer.types";
+import type { MetaWidgetsReduxState } from "reducers/entityReducers/metaWidgetsReducer.types";
 import type { DependencyMap, EvalError } from "utils/DynamicBindingUtils";
 import type {
   EVAL_WORKER_ASYNC_ACTION,

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes extracting type definitions into dedicated .types.ts files, which matches the code changes across 172 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes consistently extract type definitions into separate .types.ts files as stated in the title, with proper imports updated throughout.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR title accurately describes the refactoring work of separating type definitions into dedicated .types.ts files, which is clearly visible in the code changes.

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
