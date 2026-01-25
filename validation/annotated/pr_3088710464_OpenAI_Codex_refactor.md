# PR Annotation: 3088710464

## 📊 PR Metadata

- **PR ID:** 3088710464
- **PR Number:** #13167
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13167

## 📈 Code Change Statistics

- **Files Changed:** 62
  - Source files: 51
  - Test files: 10
  - Doc files: 1
  - Config files: 0
- **Lines:** +232 / -216 (total churn: 448)
- **File types:** .js:61|.md:1

---

## 📝 PR Title

```
Various modules: remove includes polyfill
```

## 📄 PR Description (Body)

```
Retiring old polyfills
```

---

## 📁 Files Changed

AGENTS.md|modules/adhashBidAdapter.js|modules/adnowBidAdapter.js|modules/adrelevantisBidAdapter.js|modules/adxpremiumAnalyticsAdapter.js|modules/afpBidAdapter.js|modules/appnexusBidAdapter.js|modules/betweenBidAdapter.js|modules/browsiRtdProvider.js|modules/cadentApertureMXBidAdapter.js|modules/cleanmedianetBidAdapter.js|modules/connectIdSystem.js|modules/craftBidAdapter.js|modules/dchain.js|modules/dspxBidAdapter.js|modules/gamoshiBidAdapter.js|modules/gumgumBidAdapter.js|modules/imdsBidAdapter.js|modules/intersectionRtdProvider.js|modules/justIdSystem.js|modules/mediafuseBidAdapter.js|modules/medianetRtdProvider.js|modules/permutiveRtdProvider.js|modules/pixfutureBidAdapter.js|modules/prebidServerBidAdapter/index.js|modules/relevadRtdProvider.js|modules/roxotAnalyticsAdapter.js|modules/rtbhouseBidAdapter.js|modules/sirdataRtdProvider.js|modules/sizeMapping.js|modules/sizeMappingV2.js|modules/sspBCBidAdapter.js|modules/stvBidAdapter.js|modules/topicsFpdModule.js|modules/verizonMediaIdSystem.js|modules/viewdeosDXBidAdapter.js|modules/widespaceBidAdapter.js|modules/winrBidAdapter.js|modules/yieldmoBidAdapter.js|modules/yuktamediaAnalyticsAdapter.js|src/adapterManager.js|src/adapters/bidderFactory.js|src/adloader.js|src/auction.js|src/config.js|src/native.js|src/polyfill.js|src/prebid.js|src/secureCreatives.js|src/targeting.js|src/userSync.js|src/utils.js|test/spec/e2e/longform/basic_w_bidderSettings.spec.js|test/spec/e2e/longform/basic_w_custom_adserver_translation.spec.js|test/spec/e2e/longform/basic_w_priceGran.spec.js|test/spec/e2e/longform/basic_w_requireExactDuration.spec.js|test/spec/e2e/longform/basic_wo_brandCategoryExclusion.spec.js|test/spec/e2e/longform/basic_wo_requireExactDuration.spec.js|test/spec/modules/afpBidAdapter_spec.js|test/spec/modules/fintezaAnalyticsAdapter_spec.js|test/spec/modules/sizeMapping_spec.js|test/spec/modules/widespaceBidAdapter_spec.js

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,23 @@
+# Repo guidelines for Codex
+
+This file contains instructions for the Codex agent when working on tasks in this repository.
+
+## Programmatic checks
+- Before committing code changes, run `gulp lint` and `gulp test`.
+- If additional tests are added, ensure they pass in the environment.
+- `gulp review-start` can be used for manual testing; it opens coverage reports and integration examples such as `integrationExamples/gpt/hello_world.html`.
+
+## PR message guidelines
+- Summaries should describe the changes concisely and reference file lines using the citation format.
+- Document the results of `gulp lint` and `gulp test` in the PR description.
+- Title module changes as `adapter: short description`; changes to `/src` should be titled `core: short description`.
+- Keep PRs scoped to a single change type. Add release labels (`feature`, `maintenance`, `fix`, `bug`) and a SemVer label (`major`, `minor`, `patch`).
+
+## Issue template
+- Fill out every section of `.github/ISSUE_TEMPLATE.md` when filing issues, including steps to reproduce and platform details.
+
+## General guidance
+- Node.js `>=20` is required; dependencies are managed with `npm`.
+- Added or modified code must have at least 80% unit test coverage.
+- Link any required documentation PRs in the PR description.
+- Avoid modifying files in `node_modules` or generated build artifacts under `build`.
---FILE---
@@ -8,16 +8,17 @@ This file contains instructions for the Codex agent when working on tasks in thi
 - `gulp review-start` can be used for manual testing; it opens coverage reports and integration examples such as `integrationExamples/gpt/hello_world.html`.
 
 ## PR message guidelines
-- Summaries should describe the changes concisely and reference file lines using the citation format.
-- Document the results of `gulp lint` and `gulp test` in the PR description.
+- Summaries should describe the changes concisely and reference file lines using the citation format. Describe your task in the pr submission so reviewers are well aware of what you are attempting.
+- Document the results of `gulp lint` and `gulp test` in the PR description if the commands are successful.
 - Title module changes as `adapter: short description`; changes to `/src` should be titled `core: short description`.
 - Keep PRs scoped to a single change type. Add release labels (`feature`, `maintenance`, `fix`, `bug`) and a SemVer label (`major`, `minor`, `patch`).
 
 ## Issue template
-- Fill out every section of `.github/ISSUE_TEMPLATE.md` when filing issues, including steps to reproduce and platform details.
+- Fill out every section of `.github/ISSUE_TEMPLATE.md` when filing issues, including steps to reproduce and platform details. If there isn't an associated issue, include this template into any PR. 
 
 ## General guidance
 - Node.js `>=20` is required; dependencies are managed with `npm`.
 - Added or modified code must have at least 80% unit test coverage.
 - Link any required documentation PRs in the PR description.
 - Avoid modifying files in `node_modules` or generated build artifacts under `build`.
+- Do not include changes to the package_lock.json that are not relevant to the task.
---FILE---
@@ -0,0 +1,24 @@
+# Repo guidelines for Codex
+
+This file contains instructions for the Codex agent when working on tasks in this repository.
+
+## Programmatic checks
+- Before committing code changes, run `gulp lint` and `gulp test`.
+- If additional tests are added, ensure they pass in the environment.
+- `gulp review-start` can be used for manual testing; it opens coverage reports and integration examples such as `integrationExamples/gpt/hello_world.html`.
+
+## PR message guidelines
+- Summaries should describe the changes concisely and reference file lines using the citation format. Describe your task in the pr submission so reviewers are well aware of what you are attempting.
+- Document the results of `gulp lint` and `gulp test` in the PR description if the commands are successful.
+- Title module changes as `adapter: short description`; changes to `/src` should be titled `core: short description`.
+- Keep PRs scoped to a single change type. Add release labels (`feature`, `maintenance`, `fix`, `bug`) and a SemVer label (`major`, `minor`, `patch`).
+
+## Issue template
+- Fill out every section of `.github/ISSUE_TEMPLATE.md` when filing issues, including steps to reproduce and platform details. If there isn't an associated issue, include this template into any PR. 
+
+## General guidance
+- Node.js `>=20` is required; dependencies are managed with `npm`.
+- Added or modified code must have at least 80% unit test coverage.
+- Link any required documentation PRs in the PR description.
+- Avoid modifying files in `node_modules` or generated build artifacts under `build`.
+- Do not include changes to the package_lock.json that are not relevant to the task.
---FILE---
@@ -22,3 +22,4 @@ This file contains instructions for the Codex agent when working on tasks in thi
 - Link any required documentation PRs in the PR description.
 - Avoid modifying files in `node_modules` or generated build artifacts under `build`.
 - Do not include changes to the package_lock.json that are not relevant to the task.
+- Do not include any changes to this file or any other .md file in the root directory of the repo in any pr
---FILE---
@@ -22,4 +22,4 @@ This file contains instructions for the Codex agent when working on tasks in thi
 - Link any required documentation PRs in the PR description.
 - Avoid modifying files in `node_modules` or generated build artifacts under `build`.
 - Do not include changes to the package_lock.json that are not relevant to the task.
-- Do not include any changes to this file or any other .md file in the root directory of the repo in any pr
+- Do not include any changes to this file or any other .md file in the root directory of the repo in any pr.
---FILE---
@@ -4,6 +4,7 @@ This file contains instructions for the Codex agent when working on tasks in thi
 
 ## Programmatic checks
 - Before committing code changes, run `gulp lint` and `gulp test`.
+- npm test can take a very long time to run, don't time it out too soon. Wait at least 15 minutes or poll it to see if it is still generating output.
 - If additional tests are added, ensure they pass in the environment.
 - `gulp review-start` can be used for manual testing; it opens coverage reports and integration examples such as `integrationExamples/gpt/hello_world.html`.
 
---FILE---
@@ -1,26 +0,0 @@
-# Repo guidelines for Codex
-
-This file contains instructions for the Codex agent when working on tasks in this repository.
-
-## Programmatic checks
-- Before committing code changes, run `gulp lint` and `gulp test`.
-- npm test can take a very long time to run, don't time it out too soon. Wait at least 15 minutes or poll it to see if it is still generating output.
-- If additional tests are added, ensure they pass in the environment.
-- `gulp review-start` can be used for manual testing; it opens coverage reports and integration examples such as `integrationExamples/gpt/hello_world.html`.
-
-## PR message guidelines
-- Summaries should describe the changes concisely and reference file lines using the citation format. Describe your task in the pr submission so reviewers are well aware of what you are attempting.
-- Document the results of `gulp lint` and `gulp test` in the PR description if the commands are successful.
-- Title module changes as `adapter: short description`; changes to `/src` should be titled `core: short description`.
-- Keep PRs scoped to a single change type. Add release labels (`feature`, `maintenance`, `fix`, `bug`) and a SemVer label (`major`, `minor`, `patch`).
-
-## Issue template
-- Fill out every section of `.github/ISSUE_TEMPLATE.md` when filing issues, including steps to reproduce and platform details. If there isn't an associated issue, include this template into any PR. 
-
-## General guidance
-- Node.js `>=20` is required; dependencies are managed with `npm`.
-- Added or modified code must have at least 80% unit test coverage.
-- Link any required documentation PRs in the PR description.
-- Avoid modifying files in `node_modules` or generated build artifacts under `build`.
-- Do not include changes to the package_lock.json that are not relevant to the task.
-- Do not include any changes to this file or any other .md file in the root directory of the repo in any pr.
---FILE---
@@ -1,6 +1,6 @@
 import { registerBidder } from '../src/adapters/bidderFactory.js';
 import { getStorageManager } from '../src/storageManager.js';
-import { includes } from '../src/polyfill.js';
+
 import { BANNER, VIDEO } from '../src/mediaTypes.js';
 
 const VERSION = '3.6';
@@ -159,7 +159,7 @@ export const spec = {
     try {
       const { publisherId, platformURL, bidderURL } = bid.params;
       return (
-        (includes(Object.keys(bid.mediaTypes), BANNER) || includes(Object.keys(bid.mediaTypes), VIDEO)) &&
+        (Object.keys(bid.mediaTypes).includes(BANNER) || Object.keys(bid.mediaTypes).includes(VIDEO)) &&
         typeof publisherId === 'string' &&
         publisherId.length === 42 &&
         typeof platformURL === 'string' &&
@@ -190,7 +190,7 @@ export const spec = {
       const url = `${bidderURL}/rtb?version=${VERSION}&prebid=true`;
       const index = Math.floor(Math.random() * validBidRequests[i].sizes.length);
       const size = validBidRequests[i].sizes[index].join('x');
-      const creativeData = includes(Object.keys(validBidRequests[i].mediaTypes), VIDEO) ? {
+      const creativeData = Object.keys(validBidRequests[i].mediaTypes).includes(VIDEO) ? {
         size: 'preroll',
         position: validBidRequests[i].adUnitCode,
         playerSize: size
@@ -298,14 +298,14 @@ export const spec = {
         advertiserDomains: responseBody.advertiserDomains ? [responseBody.advertiserDomains] : []
       }
     };
-    if (typeof request == 'object' && typeof request.bidRequest == 'object' && typeof request.bidRequest.mediaTypes == 'object' && includes(Object.keys(request.bidRequest.mediaTypes), BANNER)) {
+    if (typeof request == 'object' && typeof request.bidRequest == 'object' && typeof request.bidRequest.mediaTypes == 'object' && Object.keys(request.bidRequest.mediaTypes).includes(BANNER)) {
       response = Object.assign({
         ad:
         `<div id="${oneTimeId}"></div>
         <script src="${bidderURL}/static/scripts/creative.min.js"></script>
         <script>callAdvertiser(${bidderResponse},['${oneTimeId}'],${requestData},${publisherURL})</script>`
       }, response);
-    } else if (includes(Object.keys(request.bidRequest.mediaTypes), VIDEO)) {
+    } else if (Object.keys(request.bidRequest.mediaTypes).includes(VIDEO)) {
       response = Object.assign({
         vastUrl: responseBody.creatives[0].vastURL,
         mediaType: VIDEO
---FILE---
@@ -1,7 +1,7 @@
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, NATIVE} from '../src/mediaTypes.js';
 import {deepAccess, parseQueryStringParameters, parseSizesInput} from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
 
 const BIDDER_CODE = 'adnow';
@@ -44,7 +44,7 @@ export const spec = {
 
     const mediaType = bid.params.mediaType || NATIVE;
 
-    return includes(this.supportedMediaTypes, mediaType);
+    return this.supportedMediaTypes.includes(mediaType);
   },
 
   /**
@@ -113,7 +113,7 @@ export const spec = {
     }
 
     const mediaType = bid.meta.mediaType || NATIVE;
-    if (!includes(this.supportedMediaTypes, mediaType)) {
+    if (!this.supportedMediaTypes.includes(mediaType)) {
       return [];
     }
 
---FILE---
@@ -15,7 +15,7 @@ import {
 import {config} from '../src/config.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {INSTREAM, OUTSTREAM} from '../src/video.js';
 import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
 import {getANKeywordParam} from '../libraries/appnexusUtils/anKeywords.js';
@@ -87,7 +87,7 @@ export const spec = {
     if (userObjBid) {
       userObj = {};
       Object.keys(userObjBid.params.user)
-        .filter(param => includes(USER_PARAMS, param))
+        .filter(param => USER_PARAMS.includes(param))
         .forEach(param => userObj[param] = userObjBid.params.user[param]);
     }
 
@@ -96,7 +96,7 @@ export const spec = {
     if (appDeviceObjBid && appDeviceObjBid.params && appDeviceObjBid.params.app) {
       appDeviceObj = {};
       Object.keys(appDeviceObjBid.params.app)
-        .filter(param => includes(APP_DEVICE_PARAMS, param))
+        .filter(param => APP_DEVICE_PARAMS.includes(param))
         .forEach(param => appDeviceObj[param] = appDeviceObjBid.params.app[param]);
     }
 
@@ -175,7 +175,7 @@ export const spec = {
       serverResponse.tags.forEach(serverBid => {
         const rtbBid = getRtbBid(serverBid);
         if (rtbBid) {
-          if (rtbBid.cpm !== 0 && includes(this.supportedMediaTypes, rtbBid.ad_type)) {
+          if (rtbBid.cpm !== 0 && this.supportedMediaTypes.includes(rtbBid.ad_type)) {
             const bid = newBid(serverBid, rtbBid, bidderRequest);
             bid.mediaType = parseMediaType(rtbBid);
             bids.push(bid);
@@ -476,7 +476,7 @@ function bidToTag(bid) {
     tag.video = {};
     // place any valid video params on the tag
     Object.keys(bid.params.video)
-      .filter(param => includes(VIDEO_TARGETING, param))
+      .filter(param => VIDEO_TARGETING.includes(param))
       .forEach(param => tag.video[param] = bid.params.video[param]);
   }
 
---FILE---
@@ -3,7 +3,7 @@ import {ajax} from '../src/ajax.js';
 import adapter from '../libraries/analyticsAdapter/AnalyticsAdapter.js';
 import adapterManager from '../src/adapterManager.js';
 import { EVENTS } from '../src/constants.js';
-import {includes} from '../src/polyfill.js';
+
 
 const analyticsType = 'endpoint';
 const defaultUrl = 'https://adxpremium.services/graphql';
@@ -211,7 +211,7 @@ function deviceType() {
 }
 
 function clearSlot(elementId) {
-  if (includes(elementIds, elementId)) { elementIds.splice(elementIds.indexOf(elementId), 1); logInfo('AdxPremium Analytics - Done with: ' + elementId); }
+  if (elementIds.includes(elementId)) { elementIds.splice(elementIds.indexOf(elementId), 1); logInfo('AdxPremium Analytics - Done with: ' + elementId); }
   if (elementIds.length == 0 && !requestSent && !timeoutBased) {
     requestSent = true;
     sendEvent(completeObject);
---FILE---
@@ -1,4 +1,4 @@
-import {includes} from '../src/polyfill.js';
+
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {Renderer} from '../src/Renderer.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
@@ -85,7 +85,7 @@ export const spec = {
           return false
         }
       }
-      if (includes([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE], placeType)) {
+      if ([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE].includes(placeType)) {
         if (imageUrl && imageWidth && imageHeight) {
           return true
         }
@@ -110,7 +110,7 @@ export const spec = {
           sizes,
           placeId,
         }
-        if (includes([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE], placeType)) {
+        if ([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE].includes(placeType)) {
           Object.assign(bidRequest, {
             imageUrl,
             imageWidth: Math.floor(imageWidth),
---FILE---
@@ -22,7 +22,7 @@ import {Renderer} from '../src/Renderer.js';
 import {config} from '../src/config.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {ADPOD, BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {INSTREAM, OUTSTREAM} from '../src/video.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {bidderSettings} from '../src/bidderSettings.js';
@@ -163,7 +163,7 @@ export const spec = {
     }
     if (userObjBid) {
       Object.keys(userObjBid.params.user)
-        .filter(param => includes(USER_PARAMS, param))
+        .filter(param => USER_PARAMS.includes(param))
         .forEach((param) => {
           let uparam = convertCamelToUnderscore(param);
           if (param === 'segments' && isArray(userObjBid.params.user[param])) {
@@ -187,7 +187,7 @@ export const spec = {
     if (appDeviceObjBid && appDeviceObjBid.params && appDeviceObjBid.params.app) {
       appDeviceObj = {};
       Object.keys(appDeviceObjBid.params.app)
-        .filter(param => includes(APP_DEVICE_PARAMS, param))
+        .filter(param => APP_DEVICE_PARAMS.includes(param))
         .forEach(param => appDeviceObj[param] = appDeviceObjBid.params.app[param]);
     }
 
@@ -231,7 +231,7 @@ export const spec = {
 
     if (debugObj && debugObj.enabled) {
       Object.keys(debugObj)
-        .filter(param => includes(DEBUG_PARAMS, param))
+        .filter(param => DEBUG_PARAMS.includes(param))
         .forEach(param => {
           debugObjParams[param] = debugObj[param];
         });
@@ -425,7 +425,7 @@ export const spec = {
         const rtbBid = getRtbBid(serverBid);
         if (rtbBid) {
           const cpmCheck = (bidderSettings.get(bidderRequest.bidderCode, 'allowZeroCpmBids') === true) ? rtbBid.cpm >= 0 : rtbBid.cpm > 0;
-          if (cpmCheck && includes(this.supportedMediaTypes, rtbBid.ad_type)) {
+          if (cpmCheck && this.supportedMediaTypes.includes(rtbBid.ad_type)) {
             const bid = newBid(serverBid, rtbBid, bidderRequest);
             bid.mediaType = parseMediaType(rtbBid);
             bids.push(bid);
@@ -950,7 +950,7 @@ function bidToTag(bid) {
       tag.video = {};
       // place any valid video params on the tag
       Object.keys(bid.params.video)
-        .filter(param => includes(VIDEO_TARGETING, param))
+        .filter(param => VIDEO_TARGETING.includes(param))
         .forEach(param => {
           switch (param) {
             case 'context':
@@ -976,7 +976,7 @@ function bidToTag(bid) {
     if (videoMediaType) {
       tag.video = tag.video || {};
       Object.keys(videoMediaType)
-        .filter(param => includes(VIDEO_RTB_TARGETING, param))
+        .filter(param => VIDEO_RTB_TARGETING.includes(param))
         .forEach(param => {
           switch (param) {
             case 'minduration':
@@ -1164,10 +1164,10 @@ function hasOmidSupport(bid) {
   const bidderParams = bid.params;
   const videoParams = bid.params.video;
   if (bidderParams.frameworks && isArray(bidderParams.frameworks)) {
-    hasOmid = includes(bid.params.frameworks, 6);
+    hasOmid = bid.params.frameworks.includes(6);
   }
   if (!hasOmid && videoParams && videoParams.frameworks && isArray(videoParams.frameworks)) {
-    hasOmid = includes(bid.params.video.frameworks, 6);
+    hasOmid = bid.params.video.frameworks.includes(6);
   }
   return hasOmid;
 }
---FILE---
@@ -1,6 +1,6 @@
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {parseSizesInput} from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 import {getAdUnitSizes} from '../libraries/sizeUtils/sizeUtils.js';
 
 /**
@@ -64,7 +64,7 @@ export const spec = {
         params.mind = video.mind;
         params.pos = 'atf';
         params.jst = 'pvc';
-        params.codeType = includes(CODE_TYPES, video.codeType) ? video.codeType : 'inpage';
+        params.codeType = CODE_TYPES.includes(video.codeType) ? video.codeType : 'inpage';
       }
 
       if (i.params.itu !== undefined) {
---FILE---
@@ -21,7 +21,7 @@ import { submodule } from '../src/hook.js';
 import { ajaxBuilder } from '../src/ajax.js';
 import { loadExternalScript } from '../src/adloader.js';
 import { getStorageManager } from '../src/storageManager.js';
-import { includes } from '../src/polyfill.js';
+
 import { getGlobal } from '../src/prebidGlobal.js';
 import * as events from '../src/events.js';
 import { EVENTS } from '../src/constants.js';
@@ -313,7 +313,7 @@ function getAdUnitCodes(bidObj) {
   let adUnitCodes = bidObj.adUnitCodes;
   let adUnits = bidObj.adUnits || getGlobal().adUnits || [];
   if (adUnitCodes) {
-    adUnits = adUnits.filter(au => includes(adUnitCodes, au.code));
+    adUnits = adUnits.filter(au => adUnitCodes.includes(au.code));
   } else {
     adUnitCodes = adUnits.map(au => au.code);
   }
---FILE---
@@ -11,7 +11,7 @@ import {
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
 import {Renderer} from '../src/Renderer.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {parseDomain} from '../src/refererDetection.js';
 
 const BIDDER_CODE = 'cadent_aperture_mx';
@@ -89,7 +89,7 @@ export const cadentAdapter = {
     };
   },
   cleanProtocols: (video) => {
-    if (video.protocols && includes(video.protocols, 7)) {
+    if (video.protocols && video.protocols.includes(7)) {
       // not supporting VAST protocol 7 (VAST 4.0);
       logWarn(BIDDER_CODE + ': VAST 4.0 is currently not supported. This protocol has been filtered out of the request.');
       video.protocols = video.protocols.filter(protocol => protocol !== 7);
---FILE---
@@ -14,7 +14,7 @@ import {
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {Renderer} from '../src/Renderer.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
-import {includes} from '../src/polyfill.js';
+
 
 const ENDPOINTS = {
   'cleanmedianet': 'https://bidder.cleanmediaads.com'
@@ -127,7 +127,7 @@ export const spec = {
       };
 
       const hasFavoredMediaType =
-        params.favoredMediaType && includes(this.supportedMediaTypes, params.favoredMediaType);
+        params.favoredMediaType && this.supportedMediaTypes.includes(params.favoredMediaType);
 
       if (!mediaTypes || mediaTypes.banner) {
         if (!hasFavoredMediaType || params.favoredMediaType === BANNER) {
---FILE---
@@ -7,7 +7,7 @@
 
 import {ajax} from '../src/ajax.js';
 import {submodule} from '../src/hook.js';
-import {includes} from '../src/polyfill.js';
+
 import {getRefererInfo} from '../src/refererDetection.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {formatQS, isNumber, isPlainObject, logError, parseUrl} from '../src/utils.js';
@@ -221,7 +221,7 @@ export const connectIdSubmodule = {
     const uspString = consentData.usp || '';
     const data = {
       v: '1',
-      '1p': includes([1, '1', true], params['1p']) ? '1' : '0',
+      '1p': [1, '1', true].includes(params['1p']) ? '1' : '0',
       gdpr: connectIdSubmodule.isEUConsentRequired(consentData?.gdpr) ? '1' : '0',
       gdpr_consent: connectIdSubmodule.isEUConsentRequired(consentData?.gdpr) ? consentData.gdpr.consentString : '',
       us_privacy: uspString
---FILE---
@@ -1,7 +1,7 @@
 import {getBidRequest} from '../src/utils.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {ajax} from '../src/ajax.js';
 import {hasPurpose1Consent} from '../src/utils/gdpr.js';
@@ -71,7 +71,7 @@ export const spec = {
     try {
       const bids = interpretResponseUtil(serverResponse, {bidderRequest}, serverBid => {
         const rtbBid = getRtbBid(serverBid);
-        if (rtbBid && rtbBid.cpm !== 0 && includes(this.supportedMediaTypes, rtbBid.ad_type)) {
+        if (rtbBid && rtbBid.cpm !== 0 && this.supportedMediaTypes.includes(rtbBid.ad_type)) {
           const bid = newBid(serverBid, rtbBid, bidderRequest);
           bid.mediaType = parseMediaType(rtbBid);
           return bid;
---FILE---
@@ -1,4 +1,4 @@
-import {includes} from '../src/polyfill.js';
+
 import {config} from '../src/config.js';
 import {getHook} from '../src/hook.js';
 import {_each, deepAccess, deepClone, isArray, isPlainObject, isStr, logError, logWarn} from '../src/utils.js';
@@ -36,7 +36,7 @@ export function checkDchainSyntax(bid, mode) {
 
   let dchainProps = Object.keys(dchainObj);
   dchainProps.forEach(prop => {
-    if (!includes(dchainPropList, prop)) {
+    if (!dchainPropList.includes(prop)) {
       appendFailMsg(`dchain.${prop}` + shouldBeValid);
     }
   });
@@ -67,7 +67,7 @@ export function checkDchainSyntax(bid, mode) {
       } else {
         let nodeProps = Object.keys(node);
         nodeProps.forEach(prop => {
-          if (!includes(nodesPropList, prop)) {
+          if (!nodesPropList.includes(prop)) {
             appendFailMsg(`dchain.nodes[${index}].${prop}` + shouldBeValid);
           }
 
---FILE---
@@ -1,7 +1,7 @@
 import {deepAccess, logMessage, getBidIdParameter, logError, logWarn} from '../src/utils.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
-import {includes} from '../src/polyfill.js';
+
 import {
   fillUsersIds,
   handleSyncUrls,
@@ -125,7 +125,7 @@ export const spec = {
         payload.vpl = {};
         let videoParams = deepAccess(bidRequest, 'mediaTypes.video');
         Object.keys(videoParams)
-          .filter(key => includes(VIDEO_ORTB_PARAMS, key))
+          .filter(key => VIDEO_ORTB_PARAMS.includes(key))
           .forEach(key => payload.vpl[key] = videoParams[key]);
       }
 
---FILE---
@@ -14,7 +14,7 @@ import {
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {Renderer} from '../src/Renderer.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
-import {includes} from '../src/polyfill.js';
+
 
 const ENDPOINTS = {
   'gamoshi': 'https://rtb.gamoshi.io',
@@ -130,7 +130,7 @@ export const spec = {
       };
 
       const hasFavoredMediaType =
-        params.favoredMediaType && includes(this.supportedMediaTypes, params.favoredMediaType);
+        params.favoredMediaType && this.supportedMediaTypes.includes(params.favoredMediaType);
 
       if (!mediaTypes || mediaTypes.banner) {
         if (!hasFavoredMediaType || params.favoredMediaType === BANNER) {
---FILE---
@@ -3,7 +3,7 @@ import {_each, deepAccess, getWinDimensions, logError, logWarn, parseSizesInput}
 
 import {config} from '../src/config.js';
 import {getStorageManager} from '../src/storageManager.js';
-import {includes} from '../src/polyfill.js';
+
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 
 /**
@@ -642,10 +642,10 @@ function interpretResponse(serverResponse, bidRequest) {
   let sizes = parseSizesInput(bidRequest.sizes);
   if (maxw && maxh) {
     sizes = [`${maxw}x${maxh}`];
-  } else if (product === 5 && includes(sizes, '1x1')) {
+  } else if (product === 5 && sizes.includes('1x1')) {
     sizes = ['1x1'];
   // added logic for in-slot multi-szie
-  } else if ((product === 2 && includes(sizes, '1x1')) || product === 3) {
+  } else if ((product === 2 && sizes.includes('1x1')) || product === 3) {
     const requestSizesThatMatchResponse = (bidRequest.sizes && bidRequest.sizes.reduce((result, current) => {
       const [ width, height ] = current;
       if (responseWidth === width && responseHeight === height) result.push(current.join('x'));
---FILE---
@@ -3,7 +3,7 @@
 import {deepAccess, deepSetValue, isFn, isPlainObject, logWarn, mergeDeep} from '../src/utils.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
-import {includes} from '../src/polyfill.js';
+
 import {config} from '../src/config.js';
 import {getAdUnitSizes} from '../libraries/sizeUtils/sizeUtils.js';
 
@@ -215,7 +215,7 @@ export const spec = {
 
   setValidVideoParams: function (sourceObj, destObj) {
     Object.keys(sourceObj)
-      .filter(param => includes(VIDEO_PARAMS, param) && sourceObj[param] !== null && (!isNaN(parseInt(sourceObj[param], 10)) || !(sourceObj[param].length < 1)))
+      .filter(param => VIDEO_PARAMS.includes(param) && sourceObj[param] !== null && (!isNaN(parseInt(sourceObj[param], 10)) || !(sourceObj[param].length < 1)))
       .forEach(param => destObj[param] = Array.isArray(sourceObj[param]) ? sourceObj[param] : parseInt(sourceObj[param], 10));
   },
   interpretResponse: function(serverResponse, bidRequest) {
---FILE---
@@ -2,7 +2,7 @@ import {submodule} from '../src/hook.js';
 import {isFn, logError} from '../src/utils.js';
 import {config} from '../src/config.js';
 import {getGlobal} from '../src/prebidGlobal.js';
-import {includes} from '../src/polyfill.js';
+
 import '../src/adapterManager.js';
 
 let observerAvailable = true;
@@ -17,7 +17,7 @@ function getIntersectionData(requestBidsObject, onDone, providerConfig, userCons
   const waitForIt = providerConfig.waitForIt;
   let adUnits = requestBidsObject.adUnits || getGlobal().adUnits || [];
   if (adUnitCodes.length) {
-    adUnits = adUnits.filter(unit => includes(adUnitCodes, unit.code));
+    adUnits = adUnits.filter(unit => adUnitCodes.includes(unit.code));
   }
   let checkTimeoutId;
   findAndObservePlaceholders();
---FILE---
@@ -8,7 +8,7 @@
 import * as utils from '../src/utils.js'
 import { submodule } from '../src/hook.js'
 import { loadExternalScript } from '../src/adloader.js'
-import {includes} from '../src/polyfill.js';
+
 import { MODULE_TYPE_UID } from '../src/activities/modules.js';
 
 /**
@@ -141,7 +141,7 @@ export const ConfigWrapper = function(config) {
   }
 
   // validation
-  if (!includes([MODE_BASIC, MODE_COMBINED], this.getMode())) {
+  if (![MODE_BASIC, MODE_COMBINED].includes(this.getMode())) {
     throw EX_INVALID_MODE;
   }
 
---FILE---
@@ -20,7 +20,7 @@ import {Renderer} from '../src/Renderer.js';
 import {config} from '../src/config.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {ADPOD, BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {INSTREAM, OUTSTREAM} from '../src/video.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {bidderSettings} from '../src/bidderSettings.js';
@@ -123,7 +123,7 @@ export const spec = {
     }
     if (userObjBid) {
       Object.keys(userObjBid.params.user)
-        .filter(param => includes(USER_PARAMS, param))
+        .filter(param => USER_PARAMS.includes(param))
         .forEach((param) => {
           let uparam = convertCamelToUnderscore(param);
           if (param === 'segments' && isArray(userObjBid.params.user[param])) {
@@ -147,7 +147,7 @@ export const spec = {
     if (appDeviceObjBid && appDeviceObjBid.params && appDeviceObjBid.params.app) {
       appDeviceObj = {};
       Object.keys(appDeviceObjBid.params.app)
-        .filter(param => includes(APP_DEVICE_PARAMS, param))
+        .filter(param => APP_DEVICE_PARAMS.includes(param))
         .forEach(param => appDeviceObj[param] = appDeviceObjBid.params.app[param]);
     }
 
@@ -179,7 +179,7 @@ export const spec = {
 
     if (debugObj && debugObj.enabled) {
       Object.keys(debugObj)
-        .filter(param => includes(DEBUG_PARAMS, param))
+        .filter(param => DEBUG_PARAMS.includes(param))
         .forEach(param => {
           debugObjParams[param] = debugObj[param];
         });
@@ -313,7 +313,7 @@ export const spec = {
         const rtbBid = getRtbBid(serverBid);
         if (rtbBid) {
           const cpmCheck = (bidderSettings.get(bidderRequest.bidderCode, 'allowZeroCpmBids') === true) ? rtbBid.cpm >= 0 : rtbBid.cpm > 0;
-          if (cpmCheck && includes(this.supportedMediaTypes, rtbBid.ad_type)) {
+          if (cpmCheck && this.supportedMediaTypes.includes(rtbBid.ad_type)) {
             const bid = newBid(serverBid, rtbBid, bidderRequest);
             bid.mediaType = parseMediaType(rtbBid);
             bids.push(bid);
@@ -767,7 +767,7 @@ function bidToTag(bid) {
     tag.video = {};
     // place any valid video params on the tag
     Object.keys(bid.params.video)
-      .filter(param => includes(VIDEO_TARGETING, param))
+      .filter(param => VIDEO_TARGETING.includes(param))
       .forEach(param => {
         switch (param) {
           case 'context':
@@ -793,7 +793,7 @@ function bidToTag(bid) {
   if (videoMediaType) {
     tag.video = tag.video || {};
     Object.keys(videoMediaType)
-      .filter(param => includes(VIDEO_RTB_TARGETING, param))
+      .filter(param => VIDEO_RTB_TARGETING.includes(param))
       .forEach(param => {
         switch (param) {
           case 'minduration':
@@ -914,10 +914,10 @@ function hasOmidSupport(bid) {
   const bidderParams = bid.params;
   const videoParams = bid.params.video;
   if (bidderParams.frameworks && isArray(bidderParams.frameworks)) {
-    hasOmid = includes(bid.params.frameworks, 6);
+    hasOmid = bid.params.frameworks.includes(6);
   }
   if (!hasOmid && videoParams && videoParams.frameworks && isArray(videoParams.frameworks)) {
-    hasOmid = includes(bid.params.video.frameworks, 6);
+    hasOmid = bid.params.video.frameworks.includes(6);
   }
   return hasOmid;
 }
---FILE---
@@ -2,7 +2,7 @@ import {isEmptyStr, isFn, isStr, logError, mergeDeep} from '../src/utils.js';
 import {loadExternalScript} from '../src/adloader.js';
 import {submodule} from '../src/hook.js';
 import {getGlobal} from '../src/prebidGlobal.js';
-import {includes} from '../src/polyfill.js';
+
 import { MODULE_TYPE_RTD } from '../src/activities/modules.js';
 
 const MODULE_NAME = 'medianet';
@@ -91,7 +91,7 @@ function loadRtdScript(customerId) {
 function getAdUnits(adUnits, adUnitCodes) {
   adUnits = adUnits || getGlobal().adUnits || [];
   if (adUnitCodes && adUnitCodes.length) {
-    adUnits = adUnits.filter(unit => includes(adUnitCodes, unit.code));
+    adUnits = adUnits.filter(unit => adUnitCodes.includes(unit.code));
   }
   return adUnits;
 }
---FILE---
@@ -9,7 +9,7 @@ import {getGlobal} from '../src/prebidGlobal.js';
 import {submodule} from '../src/hook.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {deepAccess, deepSetValue, isFn, logError, mergeDeep, isPlainObject, safeJSONParse, prefixLog} from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 import {MODULE_TYPE_RTD} from '../src/activities/modules.js';
 
 /**
@@ -295,7 +295,7 @@ function getCustomBidderFn (moduleConfig, bidder) {
  */
 export function isAcEnabled (moduleConfig, bidder) {
   const acBidders = deepAccess(moduleConfig, 'params.acBidders') || []
-  return includes(acBidders, bidder)
+  return acBidders.includes(bidder)
 }
 
 /**
---FILE---
@@ -2,7 +2,7 @@ import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {BANNER} from '../src/mediaTypes.js';
 import {config} from '../src/config.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {deepAccess, isArray, isFn, isNumber, isPlainObject} from '../src/utils.js';
 import {auctionManager} from '../src/auctionManager.js';
 import {getANKeywordParam} from '../libraries/appnexusUtils/anKeywords.js';
@@ -54,7 +54,7 @@ export const spec = {
 
       if (userObjBid) {
         Object.keys(userObjBid.params.user)
-          .filter(param => includes(USER_PARAMS, param))
+          .filter(param => USER_PARAMS.includes(param))
           .forEach((param) => {
             let uparam = convertCamelToUnderscore(param);
             if (param === 'segments' && isArray(userObjBid.params.user[param])) {
---FILE---
@@ -19,7 +19,7 @@ import adapterManager, {s2sActivityParams} from '../../src/adapterManager.js';
 import {config} from '../../src/config.js';
 import {addPaapiConfig, isValid} from '../../src/adapters/bidderFactory.js';
 import * as events from '../../src/events.js';
-import {includes} from '../../src/polyfill.js';
+
 import {S2S_VENDORS} from './config.js';
 import {ajax} from '../../src/ajax.js';
 import {hook} from '../../src/hook.js';
@@ -116,7 +116,7 @@ function updateConfigDefaults(s2sConfig) {
       // vendor keys will be set if either: the key was not specified by user
       // or if the user did not set their own distinct value (ie using the system default) to override the vendor
       Object.keys(S2S_VENDORS[vendor]).forEach((vendorKey) => {
-        if (s2sDefaultConfig[vendorKey] === s2sConfig[vendorKey] || !includes(optionKeys, vendorKey)) {
+        if (s2sDefaultConfig[vendorKey] === s2sConfig[vendorKey] || !optionKeys.includes(vendorKey)) {
           s2sConfig[vendorKey] = S2S_VENDORS[vendor][vendorKey];
         }
       });
@@ -528,7 +528,7 @@ export const processPBSRequest = hook('async', function (s2sBidRequest, bidReque
           } catch (error) {
             logError(error);
           }
-          if (!result || (result.status && includes(result.status, 'Error'))) {
+          if (!result || (result.status && result.status.includes('Error'))) {
             logError('error parsing response: ', result ? result.status : 'not valid JSON');
             onResponse(false, requestedBidders);
           } else {
---FILE---
@@ -9,7 +9,7 @@
 import {deepSetValue, isEmpty, logError, mergeDeep} from '../src/utils.js';
 import {submodule} from '../src/hook.js';
 import {ajax} from '../src/ajax.js';
-import {findIndex} from '../src/polyfill.js';
+
 import {getRefererInfo} from '../src/refererDetection.js';
 import {config} from '../src/config.js';
 
@@ -247,7 +247,7 @@ export function addRtdData(reqBids, data, moduleConfig) {
     noWhitelists && deepSetValue(adUnit, 'ortb2Imp.ext.data.relevad_rtd', relevadList);
 
     adUnit.hasOwnProperty('bids') && adUnit.bids.forEach(bid => {
-      let bidderIndex = (moduleConfig.params.hasOwnProperty('bidders') ? findIndex(moduleConfig.params.bidders, function (i) {
+      let bidderIndex = (moduleConfig.params.hasOwnProperty('bidders') ? moduleConfig.params.bidders.findIndex(function (i) {
         return i.bidder === bid.bidder;
       }) : false);
       const indexFound = !!(typeof bidderIndex == 'number' && bidderIndex >= 0);
---FILE---
@@ -2,7 +2,7 @@ import {deepClone, getParameterByName, logError, logInfo} from '../src/utils.js'
 import adapter from '../libraries/analyticsAdapter/AnalyticsAdapter.js';
 import { EVENTS } from '../src/constants.js';
 import adapterManager from '../src/adapterManager.js';
-import {includes} from '../src/polyfill.js';
+
 import {ajaxBuilder} from '../src/ajax.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {MODULE_TYPE_ANALYTICS} from '../src/activities/modules.js';
@@ -95,7 +95,7 @@ function isSupportedAdUnit(adUnit) {
     return true;
   }
 
-  return includes(initOptions.adUnits, adUnit);
+  return initOptions.adUnits.includes(adUnit);
 }
 
 function deleteOldAuctions() {
---FILE---
@@ -2,7 +2,7 @@ import {deepAccess, deepClone, isArray, logError, logInfo, mergeDeep, isEmpty, i
 import {getOrigin} from '../libraries/getOrigin/index.js';
 import {BANNER, NATIVE} from '../src/mediaTypes.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
-import {includes} from '../src/polyfill.js';
+
 import {convertOrtbRequestToProprietaryNative} from '../src/native.js';
 import {config} from '../src/config.js';
 import { interpretNativeBid, OPENRTB } from '../libraries/precisoUtils/bidNativeUtils.js';
@@ -31,7 +31,7 @@ export const spec = {
   gvlid: GVLID,
 
   isBidRequestValid: function (bid) {
-    return !!(includes(REGIONS, bid.params.region) && bid.params.publisherId);
+    return !!(REGIONS.includes(bid.params.region) && bid.params.publisherId);
   },
   buildRequests: function (validBidRequests, bidderRequest) {
     // convert Native ORTB definition to old-style prebid native definition
@@ -214,7 +214,7 @@ function applyFloor(slot) {
   const floors = [];
   if (typeof slot.getFloor === 'function') {
     Object.keys(slot.mediaTypes).forEach(type => {
-      if (includes(SUPPORTED_MEDIA_TYPES, type)) {
+      if (SUPPORTED_MEDIA_TYPES.includes(type)) {
         floors.push(slot.getFloor({ currency: DEFAULT_CURRENCY_ARR[0], mediaType: type, size: slot.sizes || '*' })?.floor);
       }
     });
---FILE---
@@ -13,7 +13,7 @@ import {
   deepAccess, checkCookieSupport, deepSetValue, hasDeviceAccess, inIframe, isEmpty,
   logError, logInfo, mergeDeep
 } from '../src/utils.js';
-import { findIndex } from '../src/polyfill.js';
+
 import { getGlobal } from '../src/prebidGlobal.js';
 import { getRefererInfo } from '../src/refererDetection.js';
 import { getStorageManager } from '../src/storageManager.js';
@@ -160,7 +160,7 @@ export function mergeEuidsArrays(euids1, euids2) {
   const processArray = (array) => {
     array.forEach(item => {
       if (item.uids) {
-        const foundIndex = findIndex(mergedArray, function (x) {
+        const foundIndex = mergedArray.findIndex(function (x) {
           return x.source === item.source;
         });
         if (foundIndex !== -1) {
@@ -686,7 +686,7 @@ export function addSegmentData(reqBids, data, adUnits, onDone) {
 
   adUnits.forEach(adUnit => {
     return adUnit.bids?.forEach(bid => {
-      const bidderIndex = findIndex(params.bidders, function (i) { return i.bidder === bid.bidder; });
+      const bidderIndex = params.bidders.findIndex(function (i) { return i.bidder === bid.bidder; });
       try {
         const aliasActualBidder = bidderAliasRegistry[bid.bidder] || bid.bidder;
         if (aliasActualBidder === 'appnexus') {
---FILE---
@@ -1,6 +1,6 @@
 import {config} from '../src/config.js';
 import {deepAccess, deepClone, deepSetValue, getWindowTop, logInfo, logWarn} from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
 import {setupAdUnitMediaTypes} from '../src/adapterManager.js';
 
@@ -112,11 +112,11 @@ export function resolveStatus({labels = [], labelAll = false, activeLabels = []}
         labels.length === 0 || (
           (!labelAll && (
             labels.some(label => maps.labels[label]) ||
-            labels.some(label => includes(activeLabels, label))
+            labels.some(label => activeLabels.includes(label))
           )) ||
           (labelAll && (
             labels.reduce((result, label) => !result ? result : (
-              maps.labels[label] || includes(activeLabels, label)
+              maps.labels[label] || activeLabels.includes(label)
             ), true)
           ))
         )
---FILE---
@@ -14,7 +14,7 @@ import {
   logInfo,
   logWarn
 } from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 import {getHook} from '../src/hook.js';
 import {adUnitSetupChecks} from '../src/prebid.js';
 
@@ -90,7 +90,7 @@ export function checkAdUnitSetupHook(adUnits) {
           Verify that all config objects include 'minViewPort' and 'sizes' property.
           If they do not, return 'false'.
         */
-        if (!(includes(keys, 'minViewPort') && includes(keys, propertyName))) {
+        if (!(keys.includes('minViewPort') && keys.includes(propertyName))) {
           logError(`Ad unit ${adUnitCode}: Missing required property 'minViewPort' or 'sizes' from 'mediaTypes.${mediaType}.sizeConfig[${index}]'. ${conditionalLogMessages[mediaType]}`);
           isValid = false;
           return;
@@ -248,12 +248,12 @@ export function checkBidderSizeConfigFormat(sizeConfig) {
   if (Array.isArray(sizeConfig) && sizeConfig.length > 0) {
     sizeConfig.forEach(config => {
       const keys = Object.keys(config);
-      if ((includes(keys, 'minViewPort') &&
-        includes(keys, 'relevantMediaTypes')) &&
+      if ((keys.includes('minViewPort') &&
+        keys.includes('relevantMediaTypes')) &&
         isArrayOfNums(config.minViewPort, 2) &&
         Array.isArray(config.relevantMediaTypes) &&
         config.relevantMediaTypes.length > 0 &&
-        (config.relevantMediaTypes.length > 1 ? (config.relevantMediaTypes.every(mt => (includes(['banner', 'video', 'native'], mt))))
+        (config.relevantMediaTypes.length > 1 ? (config.relevantMediaTypes.every(mt => (['banner', 'video', 'native'].includes(mt))))
           : (['none', 'banner', 'video', 'native'].indexOf(config.relevantMediaTypes[0]) > -1))) {
         didCheckPass = didCheckPass && true;
       } else {
@@ -304,13 +304,13 @@ export function isLabelActivated(bidOrAdUnit, activeLabels, adUnitCode, adUnitIn
       logWarn(`Size Mapping V2:: Ad Unit: ${bidOrAdUnit.code}(${adUnitInstance}) => Ad unit has declared property 'labelAll' with an empty array.`);
       return true;
     }
-    return bidOrAdUnit.labelAll.every(label => includes(activeLabels, label));
+    return bidOrAdUnit.labelAll.every(label => activeLabels.includes(label));
   } else if (labelOperator === 'labelAny' && Array.isArray(bidOrAdUnit[labelOperator])) {
     if (bidOrAdUnit.labelAny.length === 0) {
       logWarn(`Size Mapping V2:: Ad Unit: ${bidOrAdUnit.code}(${adUnitInstance}) => Ad unit has declared property 'labelAny' with an empty array.`);
       return true;
     }
-    return bidOrAdUnit.labelAny.some(label => includes(activeLabels, label));
+    return bidOrAdUnit.labelAny.some(label => activeLabels.includes(label));
   }
   return true;
 }
---FILE---
@@ -2,7 +2,7 @@ import { deepAccess, getWinDimensions, getWindowTop, isArray, logInfo, logWarn }
 import { ajax } from '../src/ajax.js';
 import { registerBidder } from '../src/adapters/bidderFactory.js';
 import { BANNER, NATIVE, VIDEO } from '../src/mediaTypes.js';
-import { includes as strIncludes } from '../src/polyfill.js';
+
 import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
 import { getCurrencyFromBidderRequest } from '../libraries/ortb2Utils/currency.js';
 
@@ -713,7 +713,7 @@ const spec = {
             }
           };
 
-          if (bidRequest && site.id && !strIncludes(site.id, 'bidid')) {
+          if (bidRequest && site.id && !site.id.includes('bidid')) {
             // found a matching request; add this bid
             const { adUnitCode } = bidRequest;
 
---FILE---
@@ -1,7 +1,7 @@
 import {deepAccess, logMessage} from '../src/utils.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
-import {includes} from '../src/polyfill.js';
+
 import {
   handleSyncUrls,
   isBannerRequest,
@@ -101,7 +101,7 @@ export const spec = {
       if (mediaTypesInfo[VIDEO] !== undefined) {
         let videoParams = deepAccess(bidRequest, 'mediaTypes.video');
         Object.keys(videoParams)
-          .filter(key => includes(Object.keys(VIDEO_ORTB_PARAMS), key) && params[VIDEO_ORTB_PARAMS[key]] === undefined)
+          .filter(key => Object.keys(VIDEO_ORTB_PARAMS).includes(key) && params[VIDEO_ORTB_PARAMS[key]] === undefined)
           .forEach(key => payload.pfilter[VIDEO_ORTB_PARAMS[key]] = videoParams[key]);
       }
       if (Object.keys(payload.pfilter).length == 0) { delete payload.pfilter }
---FILE---
@@ -4,7 +4,7 @@ import {submodule} from '../src/hook.js';
 import {PbPromise} from '../src/utils/promise.js';
 import {config} from '../src/config.js';
 import {getCoreStorageManager} from '../src/storageManager.js';
-import {includes} from '../src/polyfill.js';
+
 import {isActivityAllowed} from '../src/activities/rules.js';
 import {ACTIVITY_ENRICH_UFPD} from '../src/activities/activities.js';
 import {activityParams} from '../src/activities/activityParams.js';
@@ -158,7 +158,7 @@ export function receiveMessage(evt) {
   if (evt && evt.data) {
     try {
       let data = safeJSONParse(evt.data);
-      if (includes(getLoadedIframeURL(), evt.origin) && data && data.segment && !isEmpty(data.segment.topics)) {
+      if (getLoadedIframeURL().includes(evt.origin) && data && data.segment && !isEmpty(data.segment.topics)) {
         const {domain, topics, bidder} = data.segment;
         const iframeTopicsData = getTopicsData(domain, topics);
         iframeTopicsData && storeInLocalStorage(bidder, iframeTopicsData);
---FILE---
@@ -8,7 +8,7 @@
 import {ajax} from '../src/ajax.js';
 import {submodule} from '../src/hook.js';
 import {formatQS, logError} from '../src/utils.js';
-import {includes} from '../src/polyfill.js';
+
 
 /**
  * @typedef {import('../modules/userId/index.js').Submodule} Submodule
@@ -63,7 +63,7 @@ export const verizonMediaIdSubmodule = {
     }
 
     const data = {
-      '1p': includes([1, '1', true], params['1p']) ? '1' : '0',
+      '1p': [1, '1', true].includes(params['1p']) ? '1' : '0',
       he: params.he,
       gdpr: isEUConsentRequired(consentData) ? '1' : '0',
       gdpr_consent: isEUConsentRequired(consentData) ? consentData.gdpr.consentString : '',
---FILE---
@@ -2,7 +2,7 @@ import {deepAccess, flatten, isArray, logError, parseSizesInput} from '../src/ut
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {VIDEO} from '../src/mediaTypes.js';
 import {Renderer} from '../src/Renderer.js';
-import {findIndex} from '../src/polyfill.js';
+
 import {
   getUserSyncsFn,
   isBidRequestValid,
@@ -81,7 +81,7 @@ function parseRTBResponse(serverResponse, bidderRequest) {
   }
 
   serverResponse.bids.forEach(serverBid => {
-    const requestId = findIndex(bidderRequest.bids, (bidRequest) => {
+    const requestId = bidderRequest.bids.findIndex((bidRequest) => {
       return bidRequest.bidId === serverBid.requestId;
     });
 
---FILE---
@@ -1,7 +1,7 @@
 import {config} from '../src/config.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {deepClone, parseQueryStringParameters, parseSizesInput} from '../src/utils.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {getStorageManager} from '../src/storageManager.js';
 import { getBoundingClientRect } from '../libraries/boundingClientRect/boundingClientRect.js';
 
@@ -92,7 +92,7 @@ export const spec = {
       // Include debug data when available
       if (!isInHostileIframe) {
         data.forceAdId = (find(window.top.location.hash.split('&'),
-          val => includes(val, 'WS_DEBUG_FORCEADID')
+          val => val.includes('WS_DEBUG_FORCEADID')
         ) || '').split('=')[1];
       }
 
---FILE---
@@ -11,7 +11,7 @@ import {
 import {config} from '../src/config.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {BANNER} from '../src/mediaTypes.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {hasPurpose1Consent} from '../src/utils/gdpr.js';
 import {getANKeywordParam} from '../libraries/appnexusUtils/anKeywords.js';
@@ -154,7 +154,7 @@ export const spec = {
 
     if (userObjBid) {
       Object.keys(userObjBid.params.user)
-        .filter((param) => includes(USER_PARAMS, param))
+        .filter((param) => USER_PARAMS.includes(param))
         .forEach((param) => {
           let uparam = convertCamelToUnderscore(param);
           if (
@@ -181,7 +181,7 @@ export const spec = {
     if (appDeviceObjBid && appDeviceObjBid.params && appDeviceObjBid.params.app) {
       appDeviceObj = {};
       Object.keys(appDeviceObjBid.params.app)
-        .filter(param => includes(APP_DEVICE_PARAMS, param))
+        .filter(param => APP_DEVICE_PARAMS.includes(param))
         .forEach(param => appDeviceObj[param] = appDeviceObjBid.params.app[param]);
     }
 
@@ -289,7 +289,7 @@ export const spec = {
         if (rtbBid) {
           if (
             rtbBid.cpm !== 0 &&
-            includes(this.supportedMediaTypes, rtbBid.ad_type)
+            this.supportedMediaTypes.includes(rtbBid.ad_type)
           ) {
             const bid = newBid(serverBid, rtbBid, bidderRequest);
             bid.mediaType = parseMediaType(rtbBid);
---FILE---
@@ -17,7 +17,7 @@ import {
 import {BANNER, VIDEO} from '../src/mediaTypes.js';
 import {registerBidder} from '../src/adapters/bidderFactory.js';
 import {Renderer} from '../src/Renderer.js';
-import {find, includes} from '../src/polyfill.js';
+import {find} from '../src/polyfill.js';
 
 /**
  * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
@@ -500,12 +500,12 @@ function openRtbImpression(bidRequest) {
 
   const mediaTypesParams = deepAccess(bidRequest, 'mediaTypes.video', {});
   Object.keys(mediaTypesParams)
-    .filter(param => includes(OPENRTB_VIDEO_BIDPARAMS, param))
+    .filter(param => OPENRTB_VIDEO_BIDPARAMS.includes(param))
     .forEach(param => imp.video[param] = mediaTypesParams[param]);
 
   const videoParams = deepAccess(bidRequest, 'params.video', {});
   Object.keys(videoParams)
-    .filter(param => includes(OPENRTB_VIDEO_BIDPARAMS, param))
+    .filter(param => OPENRTB_VIDEO_BIDPARAMS.includes(param))
     .forEach(param => imp.video[param] = videoParams[param]);
 
   if (imp.video.skippable) {
@@ -577,7 +577,7 @@ function openRtbSite(bidRequest, bidderRequest) {
   const siteParams = deepAccess(bidRequest, 'params.site');
   if (siteParams) {
     Object.keys(siteParams)
-      .filter(param => includes(OPENRTB_VIDEO_SITEPARAMS, param))
+      .filter(param => OPENRTB_VIDEO_SITEPARAMS.includes(param))
       .forEach(param => result[param] = siteParams[param]);
   }
   return result;
---FILE---
@@ -5,7 +5,7 @@ import adapterManager from '../src/adapterManager.js';
 import { EVENTS, STATUS } from '../src/constants.js';
 import {getStorageManager} from '../src/storageManager.js';
 import {getRefererInfo} from '../src/refererDetection.js';
-import {includes as strIncludes} from '../src/polyfill.js';
+
 import {MODULE_TYPE_ANALYTICS} from '../src/activities/modules.js';
 
 const MODULE_CODE = 'yuktamedia';
@@ -155,7 +155,7 @@ var yuktamediaAnalyticsAdapter = Object.assign(adapter({ analyticsType: 'endpoin
               bidResponse.responseTimestamp = args.responseTimestamp;
               bidResponse.bidForSize = args.size;
               for (const [adserverTargetingKey, adserverTargetingValue] of Object.entries(args.adserverTargeting)) {
-                if (['body', 'icon', 'image', 'linkurl', 'host', 'path'].every((ele) => !strIncludes(adserverTargetingKey, ele))) {
+                if (['body', 'icon', 'image', 'linkurl', 'host', 'path'].every((ele) => !adserverTargetingKey.includes(ele))) {
                   bidResponse['adserverTargeting-' + adserverTargetingKey] = adserverTargetingValue;
                 }
               }
---FILE---
@@ -27,7 +27,7 @@ import {newBidder} from './adapters/bidderFactory.js';
 import {ajaxBuilder} from './ajax.js';
 import {config, RANDOM} from './config.js';
 import {hook} from './hook.js';
-import {find, includes} from './polyfill.js';
+import {find} from './polyfill.js';
 import {
   getAuctionsCounter,
   getBidderRequestsCounter,
@@ -523,8 +523,8 @@ adapterManager.callBids = (adUnits, bidRequests, addBidResponse, doneCb, request
 
 function getSupportedMediaTypes(bidderCode) {
   let supportedMediaTypes = [];
-  if (FEATURES.VIDEO && includes(adapterManager.videoAdapters, bidderCode)) supportedMediaTypes.push('video');
-  if (FEATURES.NATIVE && includes(nativeAdapters, bidderCode)) supportedMediaTypes.push('native');
+  if (FEATURES.VIDEO && adapterManager.videoAdapters.includes(bidderCode)) supportedMediaTypes.push('video');
+  if (FEATURES.NATIVE && nativeAdapters.includes(bidderCode)) supportedMediaTypes.push('native');
   return supportedMediaTypes;
 }
 
@@ -536,10 +536,10 @@ adapterManager.registerBidAdapter = function (bidAdapter, bidderCode, {supported
       _bidderRegistry[bidderCode] = bidAdapter;
       GDPR_GVLIDS.register(MODULE_TYPE_BIDDER, bidderCode, bidAdapter.getSpec?.().gvlid);
 
-      if (FEATURES.VIDEO && includes(supportedMediaTypes, 'video')) {
+      if (FEATURES.VIDEO && supportedMediaTypes.includes('video')) {
         adapterManager.videoAdapters.push(bidderCode);
       }
-      if (FEATURES.NATIVE && includes(supportedMediaTypes, 'native')) {
+      if (FEATURES.NATIVE && supportedMediaTypes.includes('native')) {
         nativeAdapters.push(bidderCode);
       }
     } else {
@@ -561,7 +561,7 @@ adapterManager.aliasBidAdapter = function (bidderCode, alias, options) {
       _s2sConfigs.forEach(s2sConfig => {
         if (s2sConfig.bidders && s2sConfig.bidders.length) {
           const s2sBidders = s2sConfig && s2sConfig.bidders;
-          if (!(s2sConfig && includes(s2sBidders, alias))) {
+          if (!(s2sConfig && s2sBidders.includes(alias))) {
             nonS2SAlias.push(bidderCode);
           } else {
             _aliasRegistry[alias] = bidderCode;
---FILE---
@@ -7,7 +7,7 @@ import {nativeBidIsValid} from '../native.js';
 import {isValidVideoBid} from '../video.js';
 import {EVENTS, REJECTION_REASON, STATUS, DEBUG_MODE} from '../constants.js';
 import * as events from '../events.js';
-import {includes} from '../polyfill.js';
+
 import {
   delayExecution,
   isArray,
@@ -605,7 +605,7 @@ function validBidSize(adUnitCode, bid, {index = auctionManager.index} = {}) {
 export function isValid(adUnitCode, bid, {index = auctionManager.index} = {}) {
   function hasValidKeys() {
     let bidKeys = Object.keys(bid);
-    return COMMON_BID_RESPONSE_KEYS.every(key => includes(bidKeys, key) && !includes([undefined, null], bid[key]));
+    return COMMON_BID_RESPONSE_KEYS.every(key => bidKeys.includes(key) && ![undefined, null].includes(bid[key]));
   }
 
   function errorMessage(msg) {
---FILE---
@@ -1,7 +1,7 @@
 import { LOAD_EXTERNAL_SCRIPT } from './activities/activities.js';
 import { activityParams } from './activities/activityParams.js';
 import { isActivityAllowed } from './activities/rules.js';
-import { includes } from './polyfill.js';
+
 import { insertElement, logError, logWarn, setScriptAttributes } from './utils.js';
 
 const _requestCache = new WeakMap();
@@ -63,7 +63,7 @@ export function loadExternalScript(url, moduleType, moduleCode, callback, doc, a
     logError('cannot load external script without url and moduleCode');
     return;
   }
-  if (!includes(_approvedLoadExternalJSList, moduleCode)) {
+  if (!_approvedLoadExternalJSList.includes(moduleCode)) {
     logError(`${moduleCode} not whitelisted for loading external JavaScript`);
     return;
   }
---FILE---
@@ -84,7 +84,7 @@ import {Renderer} from './Renderer.js';
 import {config} from './config.js';
 import {userSync} from './userSync.js';
 import {hook, ignoreCallbackArg} from './hook.js';
-import {find, includes} from './polyfill.js';
+import {find} from './polyfill.js';
 import {OUTSTREAM} from './video.js';
 import {VIDEO} from './mediaTypes.js';
 import {auctionManager} from './auctionManager.js';
@@ -509,8 +509,8 @@ export function auctionCallbacks(auctionDone, auctionInstance, {index = auctionM
 
     if (auctionOptionsConfig && !isEmpty(auctionOptionsConfig)) {
       const secondaryBidders = auctionOptionsConfig.secondaryBidders;
-      if (secondaryBidders && !bidderRequests.every(bidder => includes(secondaryBidders, bidder.bidderCode))) {
-        bidderRequests = bidderRequests.filter(request => !includes(secondaryBidders, request.bidderCode));
+      if (secondaryBidders && !bidderRequests.every(bidder => secondaryBidders.includes(bidder.bidderCode))) {
+        bidderRequests = bidderRequests.filter(request => !secondaryBidders.includes(request.bidderCode));
       }
     }
 
---FILE---
@@ -13,7 +13,7 @@
  */
 
 import {isValidPriceConfig} from './cpmBucketManager.js';
-import {find, includes} from './polyfill.js';
+import {find} from './polyfill.js';
 import {
   deepAccess,
   deepClone,
@@ -439,7 +439,7 @@ export function newConfig() {
 
     // call subscribers of a specific topic, passing only that configuration
     listeners
-      .filter(listener => includes(TOPICS, listener.topic))
+      .filter(listener => TOPICS.includes(listener.topic))
       .forEach(listener => {
         listener.callback({ [listener.topic]: options[listener.topic] });
       });
---FILE---
@@ -10,7 +10,7 @@ import {
   pick,
   triggerPixel
 } from './utils.js';
-import {includes} from './polyfill.js';
+
 import {auctionManager} from './auctionManager.js';
 import {NATIVE_ASSET_TYPES, NATIVE_IMAGE_TYPES, PREBID_NATIVE_DATA_KEYS_TO_ORTB, NATIVE_KEYS_THAT_ARE_NOT_ASSETS, NATIVE_KEYS} from './constants.js';
 import {NATIVE} from './mediaTypes.js';
@@ -184,7 +184,7 @@ function isOpenRTBAssetValid(asset) {
  * Check if the native type specified in the adUnit is supported by Prebid.
  */
 function typeIsSupported(type) {
-  if (!(type && includes(Object.keys(SUPPORTED_TYPES), type))) {
+  if (!(type && Object.keys(SUPPORTED_TYPES).includes(type))) {
     logError(`${type} nativeParam is not supported`);
     return false;
   }
@@ -202,7 +202,7 @@ export const nativeAdUnit = adUnit => {
   const mediaTypes = adUnit?.mediaTypes?.native;
   return mediaType || mediaTypes;
 }
-export const nativeBidder = bid => includes(nativeAdapters, bid.bidder);
+export const nativeBidder = bid => nativeAdapters.includes(bid.bidder);
 export const hasNonNativeBidder = adUnit =>
   adUnit.bids.filter(bid => !nativeBidder(bid)).length;
 
@@ -230,7 +230,7 @@ export function isNativeOpenRTBBidValid(bidORTB, bidRequestORTB) {
   let requiredAssetIds = bidRequestORTB.assets.filter(asset => asset.required === 1).map(a => a.id);
   let returnedAssetIds = bidORTB.assets.map(asset => asset.id);
 
-  const match = requiredAssetIds.every(assetId => includes(returnedAssetIds, assetId));
+  const match = requiredAssetIds.every(assetId => returnedAssetIds.includes(assetId));
   if (!match) {
     logError(`didn't receive a bid with all required assets. Required ids: ${requiredAssetIds}, but received ids in response: ${returnedAssetIds}`);
   }
---FILE---
@@ -1,14 +1,6 @@
 // These stubs are here to help transition away from core-js polyfills for browsers we are no longer supporting.
 // You should not need these for new code; use stock JS instead!
 
-export function includes(target, elem, start) {
-  return (target && target.includes(elem, start)) || false;
-}
-
 export function find(arr, pred, thisArg) {
   return arr && arr.find(pred, thisArg);
 }
-
-export function findIndex(arr, pred, thisArg) {
-  return arr && arr.findIndex(pred, thisArg);
-}
---FILE---
@@ -30,7 +30,7 @@ import {auctionManager} from './auctionManager.js';
 import {isBidUsable, targeting} from './targeting.js';
 import {hook, wrapHook} from './hook.js';
 import {loadSession} from './debugging.js';
-import {includes} from './polyfill.js';
+
 import {createBid} from './bidfactory.js';
 import {storageCallbacks} from './storageManager.js';
 import {default as adapterManager, getS2SBidderSet} from './adapterManager.js';
@@ -584,7 +584,7 @@ pbjsInstance.requestBids = (function() {
     }
     if (adUnitCodes && adUnitCodes.length) {
       // if specific adUnitCodes supplied filter adUnits for those codes
-      adUnits = adUnits.filter(unit => includes(adUnitCodes, unit.code));
+      adUnits = adUnits.filter(unit => adUnitCodes.includes(unit.code));
     } else {
       // otherwise derive adUnitCodes from adUnits
       adUnitCodes = adUnits && adUnits.map(unit => unit.code);
@@ -671,7 +671,7 @@ export const startAuction = hook('async', function ({ bidsBackHandler, timeout:
       const bidderMediaTypes = (spec && spec.supportedMediaTypes) || ['banner'];
 
       // check if the bidder's mediaTypes are not in the adUnit's mediaTypes
-      const bidderEligible = adUnitMediaTypes.some(type => includes(bidderMediaTypes, type));
+      const bidderEligible = adUnitMediaTypes.some(type => bidderMediaTypes.includes(type));
       if (!bidderEligible) {
         // drop the bidder from the ad unit if it's not compatible
         logWarn(unsupportedBidderMessage(adUnit, bidder));
---FILE---
@@ -6,7 +6,7 @@
 import {getAllAssetsMessage, getAssetMessage} from './native.js';
 import {BID_STATUS, MESSAGES} from './constants.js';
 import {isApnGetTagDefined, isGptPubadsDefined, logError, logWarn} from './utils.js';
-import {find, includes} from './polyfill.js';
+import {find} from './polyfill.js';
 import {
   deferRendering,
   getBidToRender,
@@ -174,7 +174,7 @@ export function resizeRemoteCreative({instl, adId, adUnitCode, width, height}) {
   function getDfpElementId(adId) {
     const slot = find(window.googletag.pubads().getSlots(), slot => {
       return find(slot.getTargetingKeys(), key => {
-        return includes(slot.getTargeting(key), adId);
+        return slot.getTargeting(key).includes(adId);
       });
     });
     return slot ? slot.getSlotElementId() : null;
---FILE---
@@ -15,7 +15,7 @@ import * as events from './events.js';
 import { hook } from './hook.js';
 import { ADPOD } from './mediaTypes.js';
 import { NATIVE_TARGETING_KEYS } from './native.js';
-import { find, includes } from './polyfill.js';
+import {find} from './polyfill.js';
 import {
   deepAccess,
   deepClone,
@@ -51,7 +51,7 @@ export const TARGETING_KEYS_ARR = Object.keys(TARGETING_KEYS).map(
 const isBidNotExpired = (bid) => (bid.responseTimestamp + getBufferedTTL(bid) * 1000) > timestamp();
 
 // return bids whose status is not set. Winning bids can only have a status of `rendered`.
-const isUnusedBid = (bid) => bid && ((bid.status && !includes([BID_STATUS.RENDERED], bid.status)) || !bid.status);
+const isUnusedBid = (bid) => bid && ((bid.status && ![BID_STATUS.RENDERED].includes(bid.status)) || !bid.status);
 
 export let filters = {
   isActualBid(bid) {
@@ -198,7 +198,7 @@ export function newTargeting(auctionManager) {
         const currentKeywords = Object.keys(astTag.keywords);
         const newKeywords = {};
         currentKeywords.forEach((key) => {
-          if (!includes(pbTargetingKeys, key.toLowerCase())) {
+          if (!pbTargetingKeys.includes(key.toLowerCase())) {
             newKeywords[key] = astTag.keywords[key];
           }
         })
@@ -361,7 +361,7 @@ export function newTargeting(auctionManager) {
     const alwaysIncludeDeals = config.getConfig('targetingControls.alwaysIncludeDeals');
 
     bidsReceived.forEach(bid => {
-      const adUnitIsEligible = includes(adUnitCodes, bid.adUnitCode);
+      const adUnitIsEligible = adUnitCodes.includes(bid.adUnitCode);
       const cpmAllowed = bidderSettings.get(bid.bidderCode, 'allowZeroCpmBids') === true ? bid.cpm >= 0 : bid.cpm > 0;
       const isPreferredDeal = alwaysIncludeDeals && bid.dealId;
 
@@ -581,7 +581,7 @@ export function newTargeting(auctionManager) {
     const adUnitCodes = getAdUnitCodes(adUnitCode);
 
     return bidsReceived
-      .filter(bid => includes(adUnitCodes, bid.adUnitCode))
+      .filter(bid => adUnitCodes.includes(bid.adUnitCode))
       .filter(bid => (bidderSettings.get(bid.bidderCode, 'allowZeroCpmBids') === true) ? bid.cpm >= 0 : bid.cpm > 0)
       .map(bid => bid.adUnitCode)
       .filter(uniques)
---FILE---
@@ -3,7 +3,7 @@ import {
   logWarn, isStr, isSafariBrowser
 } from './utils.js';
 import { config } from './config.js';
-import {includes} from './polyfill.js';
+
 import { getCoreStorageManager } from './storageManager.js';
 import {isActivityAllowed, registerActivityControl} from './activities/rules.js';
 import {ACTIVITY_SYNC_USER} from './activities/activities.js';
@@ -257,8 +257,8 @@ export function newUserSync(deps) {
 
       // return true if the bidder is either: not part of the include (ie outside the whitelist) or part of the exclude (ie inside the blacklist)
       const checkForFiltering = {
-        'include': (bidders, bidder) => !includes(bidders, bidder),
-        'exclude': (bidders, bidder) => includes(bidders, bidder)
+        'include': (bidders, bidder) => !bidders.includes(bidder),
+        'exclude': (bidders, bidder) => bidders.includes(bidder)
       }
       return checkForFiltering[filterType](biddersToFilter, bidder);
     }
---FILE---
@@ -1,6 +1,6 @@
 import {config} from './config.js';
 import {klona} from 'klona/json';
-import {includes} from './polyfill.js';
+
 import {EVENTS} from './constants.js';
 import {PbPromise} from './utils/promise.js';
 import {getGlobal} from './prebidGlobal.js';
@@ -875,12 +875,12 @@ export function isValidMediaTypes(mediaTypes) {
 
   const types = Object.keys(mediaTypes);
 
-  if (!types.every(type => includes(SUPPORTED_MEDIA_TYPES, type))) {
+  if (!types.every(type => SUPPORTED_MEDIA_TYPES.includes(type))) {
     return false;
   }
 
   if (FEATURES.VIDEO && mediaTypes.video && mediaTypes.video.context) {
-    return includes(SUPPORTED_STREAM_TYPES, mediaTypes.video.context);
+    return SUPPORTED_STREAM_TYPES.includes(mediaTypes.video.context);
   }
 
   return true;
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -35,9 +34,9 @@ describe('longform ads not using requireExactDuration field', function() {
       let cpm = listOfCpms[i].getText();
       let cat = listOfCats[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validCats, cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validCats.includes(cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -35,9 +34,9 @@ describe('longform ads using custom adserver translation file', function() {
       let cpm = listOfCpms[i].getText();
       let cat = listOfCats[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validCats, cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validCats.includes(cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -35,9 +34,9 @@ describe('longform ads not using requireExactDuration field', function() {
       let cpm = listOfCpms[i].getText();
       let cat = listOfCats[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validCats, cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validCats.includes(cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -35,9 +34,9 @@ describe('longform ads using requireExactDuration field', function() {
       let cpm = listOfCpms[i].getText();
       let cat = listOfCats[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validCats, cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validCats.includes(cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -31,8 +30,8 @@ describe('longform ads without using brandCategoryExclusion', function() {
     for (let i = 0; i < listOfCpms.length; i++) {
       let cpm = listOfCpms[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -1,4 +1,3 @@
-import {includes} from 'src/polyfill.js';
 const expect = require('chai').expect;
 const { host, protocol, waitForElement } = require('../../../helpers/testing-utils');
 
@@ -35,9 +34,9 @@ describe('longform ads not using requireExactDuration field', function() {
       let cpm = listOfCpms[i].getText();
       let cat = listOfCats[i].getText();
       let dura = listOfDuras[i].getText();
-      expect(includes(validCpms, cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
-      expect(includes(validCats, cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
-      expect(includes(validDurations, dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
+      expect(validCpms.includes(cpm), `Could not find CPM ${cpm} in accepted list`).to.equal(true);
+      expect(validCats.includes(cat), `Could not find Category ${cat} in accepted list`).to.equal(true);
+      expect(validDurations.includes(dura), `Could not find Duration ${dura} in accepted list`).to.equal(true);
     }
   });
 
---FILE---
@@ -221,7 +221,7 @@ describe('AFP Adapter', function() {
             expect(bid.sizes).to.equal(sizes)
           })
 
-          if (includes([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE], validBidRequests[index].params.placeType)) {
+          if ([IN_IMAGE_BANNER_TYPE, IN_IMAGE_MAX_BANNER_TYPE].includes(validBidRequests[index].params.placeType)) {
             it('imageUrl should be correct', function() {
               expect(bid.imageUrl).to.equal(imageUrl)
             })
---FILE---
@@ -1,5 +1,4 @@
 import fntzAnalyticsAdapter from 'modules/fintezaAnalyticsAdapter.js';
-import {includes} from 'src/polyfill.js';
 import { expect } from 'chai';
 import { parseUrl } from 'src/utils.js';
 import { server } from 'test/mocks/xhr.js';
---FILE---
@@ -1,6 +1,5 @@
 import {expect} from 'chai';
 import {resolveStatus, setSizeConfig, sizeSupported} from 'modules/sizeMapping.js';
-import {includes} from 'src/polyfill.js';
 
 let utils = require('src/utils.js');
 let deepClone = utils.deepClone;
---FILE---
@@ -1,6 +1,5 @@
 import {expect} from 'chai';
 import {spec, storage} from 'modules/widespaceBidAdapter.js';
-import {includes} from 'src/polyfill.js';
 
 describe('+widespaceAdatperTest', function () {
   // Dummy bid request
@@ -218,7 +217,7 @@ describe('+widespaceAdatperTest', function () {
       ];
       const resultKeys = Object.keys(result[0]);
       requiredKeys.forEach((key) => {
-        expect(includes(resultKeys, key)).to.equal(true);
+        expect(resultKeys.includes(key)).to.equal(true);
       });
 
       // Each value except referrer should not be empty|null|undefined
---FILE---
@@ -1,6 +1,14 @@
 // These stubs are here to help transition away from core-js polyfills for browsers we are no longer supporting.
 // You should not need these for new code; use stock JS instead!
 
+export function includes(target, elem, start) {
+  return (target && target.includes(elem, start)) || false;
+}
+
 export function find(arr, pred, thisArg) {
   return arr && arr.find(pred, thisArg);
 }
+
+export function findIndex(arr, pred, thisArg) {
+  return arr && arr.findIndex(pred, thisArg);
+}
---FILE---
@@ -1,5 +1,6 @@
 import {expect} from 'chai';
 import {resolveStatus, setSizeConfig, sizeSupported} from 'modules/sizeMapping.js';
+import {includes} from 'src/polyfill.js';
 
 let utils = require('src/utils.js');
 let deepClone = utils.deepClone;

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title and description accurately describe removing the includes polyfill, and code changes systematically replace polyfill calls with native Array.prototype.includes() across 62 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description states "Retiring old polyfills" and code changes remove includes polyfill imports and replace function calls with native JavaScript methods, matching the refactoring task type.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** PR title and description accurately describe removing the includes polyfill, and the code changes consistently replace `includes(array, item)` calls with `array.includes(item)` across multiple modules, with the polyfill function removed from the polyfill.js file, perfectly matching the stated refactoring goal.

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
