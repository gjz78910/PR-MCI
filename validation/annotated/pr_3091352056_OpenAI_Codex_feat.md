# PR Annotation: 3091352056

## 📊 PR Metadata

- **PR ID:** 3091352056
- **PR Number:** #13172
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13172

## 📈 Code Change Statistics

- **Files Changed:** 79
  - Source files: 45
  - Test files: 27
  - Doc files: 6
  - Config files: 1
- **Lines:** +638 / -877 (total churn: 1515)
- **File types:** .js:67|.md:6|.html:5|.json:1

---

## 📝 PR Title

```
Prebid 10: Simplify bid response APIs
```

## 📄 PR Description (Body)

```
proposal number 4 in https://github.com/prebid/Prebid.js/issues/12895
```

---

## 📁 Files Changed

src/prebid.js|test/spec/unit/pbjs_api_spec.js|integrationExamples/gpt/adloox.html|integrationExamples/gpt/localCacheGam.html|integrationExamples/videoModule/jwplayer/bidsBackHandlerOverride.html|integrationExamples/videoModule/videojs/bidsBackHandlerOverride.html|libraries/gamUtils/gamUtils.js|libraries/ortbConverter/processors/default.js|libraries/vidazooUtils/bidderUtils.js|modules/.submodules.json|modules/33acrossAnalyticsAdapter.js|modules/adagioBidAdapter.js|modules/adlooxAdServerVideo.js|modules/adlooxAdServerVideo.md|modules/adlooxAnalyticsAdapter.js|modules/adlooxAnalyticsAdapter.md|modules/adlooxRtdProvider.js|modules/aidemBidAdapter.md|modules/appnexusBidAdapter.js|modules/cadentApertureMXBidAdapter.js|modules/colossussspBidAdapter.js|modules/connectadBidAdapter.js|modules/dfpAdServerVideo.js|modules/dfpAdpod.js|modules/discoveryBidAdapter.js|modules/fluctBidAdapter.js|modules/gamAdServerVideo.js|modules/gamAdpod.js|modules/gptPreAuction.js|modules/gridBidAdapter.js|modules/gumgumBidAdapter.js|modules/ixBidAdapter.md|modules/jixieBidAdapter.js|modules/kargoBidAdapter.js|modules/luponmediaBidAdapter.js|modules/mediafuseBidAdapter.js|modules/mediagoBidAdapter.js|modules/microadBidAdapter.js|modules/nextMillenniumBidAdapter.js|modules/onetagBidAdapter.js|modules/pixfutureBidAdapter.js|modules/sharethroughBidAdapter.js|modules/smartadserverBidAdapter.js|modules/snigelBidAdapter.js|modules/sonobiBidAdapter.js|modules/sonobiBidAdapter.md|modules/ssp_genieeBidAdapter.js|modules/targetVideoAdServerVideo.md|modules/undertoneBidAdapter.js|modules/videoModule/gamAdServerSubmodule.js|modules/winrBidAdapter.js|modules/yieldmoBidAdapter.js|src/config.js|test/pages/instream.html|test/spec/adserver_spec.js|test/spec/modules/adagioBidAdapter_spec.js|test/spec/modules/appnexusBidAdapter_spec.js|test/spec/modules/cadentApertureMXBidAdapter_spec.js|test/spec/modules/colossussspBidAdapter_spec.js|test/spec/modules/fluctBidAdapter_spec.js|test/spec/modules/gamAdServerVideo_spec.js|test/spec/modules/gamAdpod_spec.js|test/spec/modules/gptPreAuction_spec.js|test/spec/modules/gridBidAdapter_spec.js|test/spec/modules/gumgumBidAdapter_spec.js|test/spec/modules/ixBidAdapter_spec.js|test/spec/modules/kargoBidAdapter_spec.js|test/spec/modules/mediafuseBidAdapter_spec.js|test/spec/modules/microadBidAdapter_spec.js|test/spec/modules/nextMillenniumBidAdapter_spec.js|test/spec/modules/prebidServerBidAdapter_spec.js|test/spec/modules/sharethroughBidAdapter_spec.js|test/spec/modules/smartadserverBidAdapter_spec.js|test/spec/modules/sonobiBidAdapter_spec.js|test/spec/modules/ssp_genieeBidAdapter_spec.js|test/spec/modules/undertoneBidAdapter_spec.js|test/spec/modules/winrBidAdapter_spec.js|test/spec/modules/yieldmoBidAdapter_spec.js|test/spec/unit/adServerManager_spec.js

---

## 🔧 Code Patches (Full Diffs)

@@ -430,12 +430,15 @@ function getBids(type) {
 
   return responses
     .map(bid => bid.adUnitCode)
-    .filter(uniques).map(adUnitCode => responses
+    .filter(uniques)
+    .map(adUnitCode => responses
       .filter(bid => bid.auctionId === currentAuctionId && bid.adUnitCode === adUnitCode))
     .filter(bids => bids && bids[0] && bids[0].adUnitCode)
     .map(bids => {
+      const arr = bids.slice();
+      arr.bids = arr; // backwards compatibility
       return {
-        [bids[0].adUnitCode]: { bids }
+        [bids[0].adUnitCode]: arr
       };
     })
     .reduce((a, b) => Object.assign(a, b), {});
@@ -461,7 +464,9 @@ pbjsInstance.getNoBids = function () {
 
 pbjsInstance.getNoBidsForAdUnitCode = function (adUnitCode) {
   const bids = auctionManager.getNoBids().filter(bid => bid.adUnitCode === adUnitCode);
-  return { bids };
+  const arr = bids.slice();
+  arr.bids = arr;
+  return arr;
 };
 
 /**
@@ -484,7 +489,9 @@ pbjsInstance.getBidResponses = function () {
 
 pbjsInstance.getBidResponsesForAdUnitCode = function (adUnitCode) {
   const bids = auctionManager.getBidsReceived().filter(bid => bid.adUnitCode === adUnitCode);
-  return { bids };
+  const arr = bids.slice();
+  arr.bids = arr;
+  return arr;
 };
 
 /**
---FILE---
@@ -983,7 +983,11 @@ describe('Unit: Prebid Module', function () {
     it('should return expected bid responses when not passed an adunitCode', function () {
       auctionManager.getLastAuctionId = () => 654321;
       var result = $$PREBID_GLOBAL$$.getBidResponses();
-      var compare = getBidResponsesFromAPI();
+      var compare = Object.fromEntries(Object.entries(getBidResponsesFromAPI()).map(([code, {bids}]) => {
+        const arr = bids.slice();
+        arr.bids = arr;
+        return [code, arr];
+      }));
       assert.deepEqual(result, compare, 'expected bid responses are returned');
     });
 
@@ -998,7 +1002,7 @@ describe('Unit: Prebid Module', function () {
       const adUnitCode = '/19968336/header-bid-tag-0';
       const result = $$PREBID_GLOBAL$$.getBidResponsesForAdUnitCode(adUnitCode);
       const bids = getBidResponses().filter(bid => bid.adUnitCode === adUnitCode);
-      const compare = { bids: bids };
+      const compare = (() => { const arr = bids.slice(); arr.bids = arr; return arr; })();
       assert.deepEqual(result, compare, 'expected id responses for ad unit code are returned');
     });
   });
---FILE---
@@ -117,7 +117,7 @@
                 if (videoBids) {
 // DEMO NOTES: your environment likely will use the commented section ////
                     var videoUrl = videoBids.bids[0].vastUrl;
-//                    var videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+//                    var videoUrl = pbjs.adServers.gam.buildVideoUrl({
 //                        adUnit: videoAdUnit,
 //                        params: {
 //                            iu: '/19968336/prebid_cache_video_adunit',
---FILE---
@@ -95,7 +95,7 @@
 
             const bid = bidResponse.bids[0];
 
-            const vastXml = await pbjs.adServers.dfp.getVastXml({
+            const vastXml = await pbjs.adServers.gam.getVastXml({
               bid,
               adUnit: 'div-gpt-ad-51545-0',
               params: {
---FILE---
@@ -112,7 +112,7 @@
             }
 
             bidResponse.bids.forEach(bid => {
-              const videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+              const videoUrl = pbjs.adServers.gam.buildVideoUrl({
                 adUnit: videoAdUnit,
                 url: bid.vastUrl,
                 params: {
---FILE---
@@ -135,7 +135,7 @@
             }
 
             bidResponse.bids.forEach(bid => {
-              const videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+              const videoUrl = pbjs.adServers.gam.buildVideoUrl({
                 adUnit: videoAdUnit,
                 url: bid.vastUrl,
                 params: {
---FILE---
@@ -0,0 +1 @@
+export {DEFAULT_DFP_PARAMS as DEFAULT_GAM_PARAMS, DFP_ENDPOINT as GAM_ENDPOINT, gdprParams} from '../dfpUtils/dfpUtils.js';
---FILE---
@@ -52,16 +52,6 @@ export const DEFAULT_PROCESSORS = {
       // populates imp.banner
       fn: fillBannerImp
     },
-    pbadslot: {
-      // removes imp.ext.data.pbaslot if it's not a string
-      // TODO: is this needed?
-      fn(imp) {
-        const pbadslot = imp.ext?.data?.pbadslot;
-        if (!pbadslot || typeof pbadslot !== 'string') {
-          delete imp.ext?.data?.pbadslot;
-        }
-      }
-    },
     secure: {
       // should set imp.secure to 1 unless publisher has set it
       fn(imp, bidRequest) {
---FILE---
@@ -240,7 +240,7 @@ export function buildRequestData(bid, topWindowUrl, sizes, bidderRequest, bidder
   const pId = extractPID(params);
   const isStorageAllowed = bidderSettings.get(bidderCode, 'storageAllowed');
 
-  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot', '');
+  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || '';
   const cat = deepAccess(bidderRequest, 'ortb2.site.cat', []);
   const pagecat = deepAccess(bidderRequest, 'ortb2.site.pagecat', []);
   const contentData = deepAccess(bidderRequest, 'ortb2.site.content.data', []);
---FILE---
@@ -59,7 +59,7 @@
     ],
     "adpod": [
       "freeWheelAdserverVideo",
-      "dfpAdpod"
+      "gamAdpod"
     ],
     "rtdModule": [
       "1plusXRtdProvider",
---FILE---
@@ -444,7 +444,7 @@ function onAuctionInit({ adUnits, auctionId, bidderRequests }) {
         // Note: GPID supports adUnits that have matching `code` values by appending a `#UNIQUIFIER`.
         // The value of the UNIQUIFIER is likely to be the div-id,
         // but, if div-id is randomized / unavailable, may be something else like the media size)
-        slotId: deepAccess(au, 'ortb2Imp.ext.gpid') || deepAccess(au, 'ortb2Imp.ext.data.pbadslot', au.code),
+        slotId: deepAccess(au, 'ortb2Imp.ext.gpid') || au.code,
         mediaTypes: Object.keys(au.mediaTypes),
         sizes: au.sizes.map(size => size.join('x')),
         bids: [],
---FILE---
@@ -638,7 +638,7 @@ export const spec = {
         _buildVideoBidRequest(bidRequest);
       }
 
-      const gpid = deepAccess(bidRequest, 'ortb2Imp.ext.gpid') || deepAccess(bidRequest, 'ortb2Imp.ext.data.pbadslot');
+      const gpid = deepAccess(bidRequest, 'ortb2Imp.ext.gpid');
       if (gpid) {
         bidRequest.gpid = gpid;
       }
---FILE---
@@ -49,7 +49,7 @@ export function buildVideoUrl(options, callback) {
     return false;
   }
 
-  // same logic used in modules/dfpAdServerVideo.js
+  // same logic used in modules/gamAdServerVideo.js
   options.bid = options.bid || targeting.getWinningBids(options.adUnit.code)[0];
 
   deepSetValue(options.bid, 'ext.adloox.video.adserver', true);
---FILE---
@@ -50,7 +50,7 @@ To use this, you *must* also integrate the [Adloox Analytics Adapter](./adlooxAn
       // handle the bids on the video adUnit
       var videoBids = bids[videoAdUnit.code];
       if (videoBids) {
-        var videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+        var videoUrl = pbjs.adServers.gam.buildVideoUrl({
           adUnit: videoAdUnit,
           params: {
             iu: '/19968336/prebid_cache_video_adunit',
@@ -76,8 +76,8 @@ Where:
 
  * **`options`:** configuration object:
      * **`adUnit`:** ad unit that is being filled
-     * **`bid` [optional]:** if you override the hardcoded `pbjs.adServers.dfp.buildVideoUrl(...)` logic that picks the first bid you *must* pass in the `bid` object you select
-     * **`url`:** VAST tag URL, typically the value returned by `pbjs.adServers.dfp.buildVideoUrl(...)`
+    * **`bid` [optional]:** if you override the hardcoded `pbjs.adServers.gam.buildVideoUrl(...)` logic that picks the first bid you *must* pass in the `bid` object you select
+    * **`url`:** VAST tag URL, typically the value returned by `pbjs.adServers.gam.buildVideoUrl(...)`
      * **`wrap`:**
          * **`true` [default]:** VAST tag is be converted to an Adloox VAST wrapped tag
          * **`false`:** VAST tag URL is returned as is
---FILE---
@@ -66,7 +66,7 @@ MACRO['pageurl'] = function(b, c) {
 };
 MACRO['gpid'] = function(b, c) {
   const adUnit = find(auctionManager.getAdUnits(), a => b.adUnitCode === a.code);
-  return deepAccess(adUnit, 'ortb2Imp.ext.gpid') || deepAccess(adUnit, 'ortb2Imp.ext.data.pbadslot') || getGptSlotInfoForAdUnitCode(b.adUnitCode).gptSlot || b.adUnitCode;
+  return deepAccess(adUnit, 'ortb2Imp.ext.gpid') || getGptSlotInfoForAdUnitCode(b.adUnitCode).gptSlot || b.adUnitCode;
 };
 MACRO['pbAdSlot'] = MACRO['pbadslot'] = MACRO['gpid']; // legacy
 
---FILE---
@@ -34,9 +34,9 @@ When tracking video you have two options:
 
 To view an [example of an Adloox integration](../integrationExamples/gpt/adloox.html):
 
-    gulp serve --nolint --notest --modules=gptPreAuction,categoryTranslation,dfpAdServerVideo,intersectionRtdProvider,rtdModule,instreamTracking,rubiconBidAdapter,spotxBidAdapter,adlooxAnalyticsAdapter,adlooxAdServerVideo,adlooxRtdProvider
+    gulp serve --nolint --notest --modules=gptPreAuction,categoryTranslation,gamAdServerVideo,intersectionRtdProvider,rtdModule,instreamTracking,rubiconBidAdapter,spotxBidAdapter,adlooxAnalyticsAdapter,adlooxAdServerVideo,adlooxRtdProvider
 
-**N.B.** `categoryTranslation` is required by `dfpAdServerVideo` that otherwise causes a JavaScript console warning
+**N.B.** `categoryTranslation` is required by `gamAdServerVideo` that otherwise causes a JavaScript console warning
 
 **N.B.** `intersectionRtdProvider` is used by `adlooxRtdProvider` to provide (above-the-fold) ATF measurement, if not enabled the `atf` segment will not be available
 
---FILE---
@@ -116,7 +116,6 @@ function getBidRequestData(reqBidsConfigObj, callback, config, userConsent) {
     's': _map(adUnits, function(unit) {
       // gptPreAuction runs *after* RTD so pbadslot may not be populated... (╯°□°)╯ ┻━┻
       const gpid = deepAccess(unit, 'ortb2Imp.ext.gpid') ||
-                   deepAccess(unit, 'ortb2Imp.ext.data.pbadslot') ||
                    getGptSlotInfoForAdUnitCode(unit.code).gptSlot ||
                    unit.code;
       const ref = [ gpid ];
---FILE---
@@ -183,7 +183,7 @@ gulp test --file "test/spec/modules/aidemBidAdapter_spec.js"
 ```
 
 
-For video: gulp serve --modules=aidemBidAdapter,dfpAdServerVideo
+For video: gulp serve --modules=aidemBidAdapter,gamAdServerVideo
 
 # FAQs
 ### How do I view AIDEM bid request?
---FILE---
@@ -915,7 +915,7 @@ function bidToTag(bid) {
     tag.keywords = auKeywords;
   }
 
-  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
   if (gpid) {
     tag.gpid = gpid;
   }
---FILE---
@@ -280,8 +280,7 @@ export const spec = {
       // adding gpid support
       let gpid =
         deepAccess(bid, 'ortb2Imp.ext.gpid') ||
-        deepAccess(bid, 'ortb2Imp.ext.data.adserver.adslot') ||
-        deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+        deepAccess(bid, 'ortb2Imp.ext.data.adserver.adslot')
 
       if (gpid) {
         data.ext = { gpid: gpid.toString() };
---FILE---
@@ -147,7 +147,7 @@ export const spec = {
       if (bid.schain) {
         placement.schain = bid.schain;
       }
-      let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+      let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
       if (gpid) {
         placement.gpid = gpid;
       }
---FILE---
@@ -124,7 +124,7 @@ export const spec = {
         tid: bid.ortb2Imp?.ext?.tid
       });
 
-      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
       if (gpid) {
         placement.gpid = gpid;
       }
---FILE---
@@ -1,324 +1,9 @@
-/**
- * This module adds [DFP support]{@link https://www.doubleclickbygoogle.com/} for Video to Prebid.
- */
+/* eslint prebid/validate-imports: "off" */
+import {registerVideoSupport} from '../src/adServerManager.js';
+import {buildGamVideoUrl, getVastXml, notifyTranslationModule, dep, VAST_TAG_URI_TAGNAME, getBase64BlobContent} from './gamAdServerVideo.js';
 
-import { getSignals } from '../libraries/gptUtils/gptUtils.js';
-import { registerVideoSupport } from '../src/adServerManager.js';
-import { getPPID } from '../src/adserver.js';
-import { auctionManager } from '../src/auctionManager.js';
-import { config } from '../src/config.js';
-import { EVENTS } from '../src/constants.js';
-import * as events from '../src/events.js';
-import { getHook } from '../src/hook.js';
-import { getRefererInfo } from '../src/refererDetection.js';
-import { targeting } from '../src/targeting.js';
-import {
-  buildUrl,
-  formatQS,
-  isEmpty,
-  isNumber,
-  logError,
-  logWarn,
-  parseSizesInput,
-  parseUrl
-} from '../src/utils.js';
-import {DEFAULT_DFP_PARAMS, DFP_ENDPOINT, gdprParams} from '../libraries/dfpUtils/dfpUtils.js';
-import { vastLocalCache } from '../src/videoCache.js';
-import { fetch } from '../src/ajax.js';
-import XMLUtil from '../libraries/xmlUtils/xmlUtils.js';
-/**
- * @typedef {Object} DfpVideoParams
- *
- * This object contains the params needed to form a URL which hits the
- * [DFP API]{@link https://support.google.com/dfp_premium/answer/1068325?hl=en}.
- *
- * All params (except iu, mentioned below) should be considered optional. This module will choose reasonable
- * defaults for all of the other required params.
- *
- * The cust_params property, if present, must be an object. It will be merged with the rest of the
- * standard Prebid targeting params (hb_adid, hb_bidder, etc).
- *
- * @param {string} iu This param *must* be included, in order for us to create a valid request.
- * @param [string] description_url This field is required if you want Ad Exchange to bid on our ad unit...
- *   but otherwise optional
- */
-
-/**
- * @typedef {Object} DfpVideoOptions
- *
- * @param {Object} adUnit The adUnit which this bid is supposed to help fill.
- * @param [Object] bid The bid which should be considered alongside the rest of the adserver's demand.
- *   If this isn't defined, then we'll use the winning bid for the adUnit.
- *
- * @param {DfpVideoParams} [params] Query params which should be set on the DFP request.
- *   These will override this module's defaults whenever they conflict.
- * @param {string} [url] video adserver url
- */
-
-export const dep = {
-  ri: getRefererInfo
-}
-
-export const VAST_TAG_URI_TAGNAME = 'VASTAdTagURI';
-
-/**
- * Merge all the bid data and publisher-supplied options into a single URL, and then return it.
- *
- * @see [The DFP API]{@link https://support.google.com/dfp_premium/answer/1068325?hl=en#env} for details.
- *
- * @param {DfpVideoOptions} options Options which should be used to construct the URL.
- *
- * @return {string} A URL which calls DFP, letting options.bid
- *   (or the auction's winning bid for this adUnit, if undefined) compete alongside the rest of the
- *   demand in DFP.
- */
-export function buildDfpVideoUrl(options) {
-  if (!options.params && !options.url) {
-    logError(`A params object or a url is required to use $$PREBID_GLOBAL$$.adServers.dfp.buildVideoUrl`);
-    return;
-  }
-
-  const adUnit = options.adUnit;
-  const bid = options.bid || targeting.getWinningBids(adUnit.code)[0];
-
-  let urlComponents = {};
-
-  if (options.url) {
-    // when both `url` and `params` are given, parsed url will be overwriten
-    // with any matching param components
-    urlComponents = parseUrl(options.url, {noDecodeWholeURL: true});
-
-    if (isEmpty(options.params)) {
-      return buildUrlFromAdserverUrlComponents(urlComponents, bid, options);
-    }
-  }
-
-  const derivedParams = {
-    correlator: Date.now(),
-    sz: parseSizesInput(adUnit?.mediaTypes?.video?.playerSize).join('|'),
-    url: encodeURIComponent(location.href),
-  };
-
-  const urlSearchComponent = urlComponents.search;
-  const urlSzParam = urlSearchComponent && urlSearchComponent.sz;
-  if (urlSzParam) {
-    derivedParams.sz = urlSzParam + '|' + derivedParams.sz;
-  }
-
-  let encodedCustomParams = getCustParams(bid, options, urlSearchComponent && urlSearchComponent.cust_params);
-
-  const queryParams = Object.assign({},
-    DEFAULT_DFP_PARAMS,
-    urlComponents.search,
-    derivedParams,
-    options.params,
-    { cust_params: encodedCustomParams },
-    gdprParams()
-  );
-
-  const descriptionUrl = getDescriptionUrl(bid, options, 'params');
-  if (descriptionUrl) { queryParams.description_url = descriptionUrl; }
-
-  if (!queryParams.ppid) {
-    const ppid = getPPID();
-    if (ppid != null) {
-      queryParams.ppid = ppid;
-    }
-  }
-
-  const video = options.adUnit?.mediaTypes?.video;
-  Object.entries({
-    plcmt: () => video?.plcmt,
-    min_ad_duration: () => isNumber(video?.minduration) ? video.minduration * 1000 : null,
-    max_ad_duration: () => isNumber(video?.maxduration) ? video.maxduration * 1000 : null,
-    vpos() {
-      const startdelay = video?.startdelay;
-      if (isNumber(startdelay)) {
-        if (startdelay === -2) return 'postroll';
-        if (startdelay === -1 || startdelay > 0) return 'midroll';
-        return 'preroll';
-      }
-    },
-    vconp: () => Array.isArray(video?.playbackmethod) && video.playbackmethod.some(m => m === 7) ? '2' : undefined,
-    vpa() {
-      // playbackmethod = 3 is play on click; 1, 2, 4, 5, 6 are autoplay
-      if (Array.isArray(video?.playbackmethod)) {
-        const click = video.playbackmethod.some(m => m === 3);
-        const auto = video.playbackmethod.some(m => [1, 2, 4, 5, 6].includes(m));
-        if (click && !auto) return 'click';
-        if (auto && !click) return 'auto';
-      }
-    },
-    vpmute() {
-      // playbackmethod = 2, 6 are muted; 1, 3, 4, 5 are not
-      if (Array.isArray(video?.playbackmethod)) {
-        const muted = video.playbackmethod.some(m => [2, 6].includes(m));
-        const talkie = video.playbackmethod.some(m => [1, 3, 4, 5].includes(m));
-        if (muted && !talkie) return '1';
-        if (talkie && !muted) return '0';
-      }
-    }
-  }).forEach(([param, getter]) => {
-    if (!queryParams.hasOwnProperty(param)) {
-      const val = getter();
-      if (val != null) {
-        queryParams[param] = val;
-      }
-    }
-  });
-  const fpd = auctionManager.index.getBidRequest(options.bid || {})?.ortb2 ??
-    auctionManager.index.getAuction(options.bid || {})?.getFPD()?.global;
-
-  const signals = getSignals(fpd);
-
-  if (signals.length) {
-    queryParams.ppsj = btoa(JSON.stringify({
-      PublisherProvidedTaxonomySignals: signals
-    }))
-  }
-
-  return buildUrl(Object.assign({}, DFP_ENDPOINT, urlComponents, { search: queryParams }));
-}
-
-export function notifyTranslationModule(fn) {
-  fn.call(this, 'dfp');
-}
-
-if (config.getConfig('brandCategoryTranslation.translationFile')) { getHook('registerAdserver').before(notifyTranslationModule); }
-
-/**
- * Builds a video url from a base dfp video url and a winning bid, appending
- * Prebid-specific key-values.
- * @param {Object} components base video adserver url parsed into components object
- * @param {Object} bid winning bid object to append parameters from
- * @param {Object} options Options which should be used to construct the URL (used for custom params).
- * @return {string} video url
- */
-function buildUrlFromAdserverUrlComponents(components, bid, options) {
-  const descriptionUrl = getDescriptionUrl(bid, components, 'search');
-  if (descriptionUrl) {
-    components.search.description_url = descriptionUrl;
-  }
-
-  components.search.cust_params = getCustParams(bid, options, components.search.cust_params);
-  return buildUrl(components);
-}
-
-/**
- * Returns the encoded vast url if it exists on a bid object, only if prebid-cache
- * is disabled, and description_url is not already set on a given input
- * @param {Object} bid object to check for vast url
- * @param {Object} components the object to check that description_url is NOT set on
- * @param {string} prop the property of components that would contain description_url
- * @return {string | undefined} The encoded vast url if it exists, or undefined
- */
-function getDescriptionUrl(bid, components, prop) {
-  return components?.[prop]?.description_url || encodeURIComponent(dep.ri().page);
-}
-
-/**
- * Returns the encoded `cust_params` from the bid.adserverTargeting and adds the `hb_uuid`, and `hb_cache_id`. Optionally the options.params.cust_params
- * @param {Object} bid
- * @param {Object} options this is the options passed in from the `buildDfpVideoUrl` function
- * @return {Object} Encoded key value pairs for cust_params
- */
-function getCustParams(bid, options, urlCustParams) {
-  const adserverTargeting = (bid && bid.adserverTargeting) || {};
-
-  let allTargetingData = {};
-  const adUnit = options && options.adUnit;
-  if (adUnit) {
-    let allTargeting = targeting.getAllTargeting(adUnit.code);
-    allTargetingData = (allTargeting) ? allTargeting[adUnit.code] : {};
-  }
-
-  const prebidTargetingSet = Object.assign({},
-    // Why are we adding standard keys here ? Refer https://github.com/prebid/Prebid.js/issues/3664
-    { hb_uuid: bid && bid.videoCacheKey },
-    // hb_cache_id became optional in prebid 5.0 after 4.x enabled the concept of optional keys. Discussion led to reversing the prior expectation of deprecating hb_uuid
-    { hb_cache_id: bid && bid.videoCacheKey },
-    allTargetingData,
-    adserverTargeting,
-  );
-
-  // TODO: WTF is this? just firing random events, guessing at the argument, hoping noone notices?
-  events.emit(EVENTS.SET_TARGETING, {[adUnit.code]: prebidTargetingSet});
-
-  // merge the prebid + publisher targeting sets
-  const publisherTargetingSet = options?.params?.cust_params;
-  const targetingSet = Object.assign({}, prebidTargetingSet, publisherTargetingSet);
-  let encodedParams = encodeURIComponent(formatQS(targetingSet));
-  if (urlCustParams) {
-    encodedParams = urlCustParams + '%26' + encodedParams;
-  }
-
-  return encodedParams;
-}
-
-async function getVastForLocallyCachedBids(gamVastWrapper, localCacheMap) {
-  try {
-    const xmlUtil = XMLUtil();
-    const xmlDoc = xmlUtil.parse(gamVastWrapper);
-    const vastAdTagUriElement = xmlDoc.querySelectorAll(VAST_TAG_URI_TAGNAME)[0];
-
-    if (!vastAdTagUriElement || !vastAdTagUriElement.textContent) {
-      return gamVastWrapper;
-    }
-
-    const uuidExp = new RegExp(`[A-Fa-f0-9]{8}-(?:[A-Fa-f0-9]{4}-){3}[A-Fa-f0-9]{12}`, 'gi');
-    const matchResult = Array.from(vastAdTagUriElement.textContent.matchAll(uuidExp));
-    const uuidCandidates = matchResult
-      .map(([uuid]) => uuid)
-      .filter(uuid => localCacheMap.has(uuid));
-
-    if (uuidCandidates.length != 1) {
-      logWarn(`Unable to determine unique uuid in ${VAST_TAG_URI_TAGNAME}`);
-      return gamVastWrapper;
-    }
-    const uuid = uuidCandidates[0];
-
-    const blobUrl = localCacheMap.get(uuid);
-    const base64BlobContent = await getBase64BlobContent(blobUrl);
-    const cdata = xmlDoc.createCDATASection(base64BlobContent);
-    vastAdTagUriElement.textContent = '';
-    vastAdTagUriElement.appendChild(cdata);
-    return xmlUtil.serialize(xmlDoc);
-  } catch (error) {
-    logWarn('Unable to process xml', error);
-    return gamVastWrapper;
-  }
-};
-
-export async function getVastXml(options, localCacheMap = vastLocalCache) {
-  const vastUrl = buildDfpVideoUrl(options);
-  const response = await fetch(vastUrl);
-  if (!response.ok) {
-    throw new Error('Unable to fetch GAM VAST wrapper');
-  }
-
-  const gamVastWrapper = await response.text();
-
-  if (config.getConfig('cache.useLocal')) {
-    const vastXml = await getVastForLocallyCachedBids(gamVastWrapper, localCacheMap);
-    return vastXml;
-  }
-
-  return gamVastWrapper;
-}
-
-export async function getBase64BlobContent(blobUrl) {
-  const response = await fetch(blobUrl);
-  if (!response.ok) {
-    logError('Unable to fetch blob');
-    throw new Error('Blob not found');
-  }
-  // Mechanism to handle cases where VAST tags are fetched
-  // from a context where the blob resource is not accessible.
-  // like IMA SDK iframe
-  const blobContent = await response.text();
-  const dataUrl = `data://text/xml;base64,${btoa(blobContent)}`;
-  return dataUrl;
-}
+export const buildDfpVideoUrl = buildGamVideoUrl;
+export { getVastXml, notifyTranslationModule, dep, VAST_TAG_URI_TAGNAME, getBase64BlobContent };
 
 registerVideoSupport('dfp', {
   buildVideoUrl: buildDfpVideoUrl,
---FILE---
@@ -1,95 +1,10 @@
-import {submodule} from '../src/hook.js';
-import {buildUrl, deepAccess, formatQS, logError, parseSizesInput} from '../src/utils.js';
-import {auctionManager} from '../src/auctionManager.js';
-import {DEFAULT_DFP_PARAMS, DFP_ENDPOINT, gdprParams} from '../libraries/dfpUtils/dfpUtils.js';
+/* eslint prebid/validate-imports: "off" */
 import {registerVideoSupport} from '../src/adServerManager.js';
+import {buildAdpodVideoUrl, adpodUtils} from './gamAdpod.js';
 
-export const adpodUtils = {};
-
-/**
- * @typedef {Object} DfpAdpodOptions
- *
- * @param {string} code Ad Unit code
- * @param {Object} params Query params which should be set on the DFP request.
- * These will override this module's defaults whenever they conflict.
- * @param {function} callback Callback function to execute when master tag is ready
- */
-
-/**
- * Creates master tag url for long-form
- * @param {DfpAdpodOptions} options
- * @returns {string} A URL which calls DFP with custom adpod targeting key values to compete with rest of the demand in DFP
- */
-export function buildAdpodVideoUrl({code, params, callback} = {}) {
-  // TODO: the public API for this does not take in enough info to fill all DFP params (adUnit/bid),
-  // and is marked "alpha": https://docs.prebid.org/dev-docs/publisher-api-reference/adServers.dfp.buildAdpodVideoUrl.html
-  if (!params || !callback) {
-    logError(`A params object and a callback is required to use pbjs.adServers.dfp.buildAdpodVideoUrl`);
-    return;
-  }
-
-  const derivedParams = {
-    correlator: Date.now(),
-    sz: getSizeForAdUnit(code),
-    url: encodeURIComponent(location.href),
-  };
-
-  function getSizeForAdUnit(code) {
-    let adUnit = auctionManager.getAdUnits()
-      .filter((adUnit) => adUnit.code === code)
-    let sizes = deepAccess(adUnit[0], 'mediaTypes.video.playerSize');
-    return parseSizesInput(sizes).join('|');
-  }
-
-  adpodUtils.getTargeting({
-    'codes': [code],
-    'callback': createMasterTag
-  });
-
-  function createMasterTag(err, targeting) {
-    if (err) {
-      callback(err, null);
-      return;
-    }
-
-    let initialValue = {
-      [adpodUtils.TARGETING_KEY_PB_CAT_DUR]: undefined,
-      [adpodUtils.TARGETING_KEY_CACHE_ID]: undefined
-    };
-    let customParams = {};
-    if (targeting[code]) {
-      customParams = targeting[code].reduce((acc, curValue) => {
-        if (Object.keys(curValue)[0] === adpodUtils.TARGETING_KEY_PB_CAT_DUR) {
-          acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] = (typeof acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] !== 'undefined') ? acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] + ',' + curValue[adpodUtils.TARGETING_KEY_PB_CAT_DUR] : curValue[adpodUtils.TARGETING_KEY_PB_CAT_DUR];
-        } else if (Object.keys(curValue)[0] === adpodUtils.TARGETING_KEY_CACHE_ID) {
-          acc[adpodUtils.TARGETING_KEY_CACHE_ID] = curValue[adpodUtils.TARGETING_KEY_CACHE_ID]
-        }
-        return acc;
-      }, initialValue);
-    }
-
-    let encodedCustomParams = encodeURIComponent(formatQS(customParams));
-
-    const queryParams = Object.assign({},
-      DEFAULT_DFP_PARAMS,
-      derivedParams,
-      params,
-      { cust_params: encodedCustomParams },
-      gdprParams(),
-    );
-
-    const masterTag = buildUrl({
-      ...DFP_ENDPOINT,
-      search: queryParams
-    });
-
-    callback(null, masterTag);
-  }
-}
+export { buildAdpodVideoUrl, adpodUtils };
 
 registerVideoSupport('dfp', {
-  buildAdpodVideoUrl: buildAdpodVideoUrl,
+  buildAdpodVideoUrl,
   getAdpodTargeting: (args) => adpodUtils.getTargeting(args)
 });
-
-submodule('adpod', adpodUtils);
---FILE---
@@ -158,7 +158,6 @@ function addImpExtParams(bidRequest = {}, bidderRequest = {}) {
     adslot: deepAccess(bidRequest, 'ortb2Imp.ext.data.adserver.adslot', '', ''),
     keywords: deepAccess(bidRequest, 'ortb2Imp.ext.data.keywords', '', ''),
     gpid: deepAccess(bidRequest, 'ortb2Imp.ext.gpid', '', ''),
-    pbadslot: deepAccess(bidRequest, 'ortb2Imp.ext.data.pbadslot', '', ''),
   };
   return ext;
 }
---FILE---
@@ -56,7 +56,7 @@ export const spec = {
 
       if (impExt) {
         data.transactionId = impExt.tid;
-        data.gpid = impExt.gpid ?? impExt.data?.pbadslot ?? impExt.data?.adserver?.adslot;
+        data.gpid = impExt.gpid ?? impExt.data?.adserver?.adslot;
       }
       if (bidderRequest.gdprConsent) {
         deepSetValue(data, 'regs.gdpr', {
---FILE---
@@ -0,0 +1,328 @@
+/**
+ * This module adds [GAM support]{@link https://www.doubleclickbygoogle.com/} for Video to Prebid.
+ */
+
+import { getSignals } from '../libraries/gptUtils/gptUtils.js';
+import { registerVideoSupport } from '../src/adServerManager.js';
+import { getPPID } from '../src/adserver.js';
+import { auctionManager } from '../src/auctionManager.js';
+import { config } from '../src/config.js';
+import { EVENTS } from '../src/constants.js';
+import * as events from '../src/events.js';
+import { getHook } from '../src/hook.js';
+import { getRefererInfo } from '../src/refererDetection.js';
+import { targeting } from '../src/targeting.js';
+import {
+  buildUrl,
+  formatQS,
+  isEmpty,
+  isNumber,
+  logError,
+  logWarn,
+  parseSizesInput,
+  parseUrl
+} from '../src/utils.js';
+import {DEFAULT_GAM_PARAMS, GAM_ENDPOINT, gdprParams} from '../libraries/gamUtils/gamUtils.js';
+import { vastLocalCache } from '../src/videoCache.js';
+import { fetch } from '../src/ajax.js';
+import XMLUtil from '../libraries/xmlUtils/xmlUtils.js';
+/**
+ * @typedef {Object} DfpVideoParams
+ *
+ * This object contains the params needed to form a URL which hits the
+ * [DFP API]{@link https://support.google.com/dfp_premium/answer/1068325?hl=en}.
+ *
+ * All params (except iu, mentioned below) should be considered optional. This module will choose reasonable
+ * defaults for all of the other required params.
+ *
+ * The cust_params property, if present, must be an object. It will be merged with the rest of the
+ * standard Prebid targeting params (hb_adid, hb_bidder, etc).
+ *
+ * @param {string} iu This param *must* be included, in order for us to create a valid request.
+ * @param [string] description_url This field is required if you want Ad Exchange to bid on our ad unit...
+ *   but otherwise optional
+ */
+
+/**
+ * @typedef {Object} DfpVideoOptions
+ *
+ * @param {Object} adUnit The adUnit which this bid is supposed to help fill.
+ * @param [Object] bid The bid which should be considered alongside the rest of the adserver's demand.
+ *   If this isn't defined, then we'll use the winning bid for the adUnit.
+ *
+ * @param {DfpVideoParams} [params] Query params which should be set on the DFP request.
+ *   These will override this module's defaults whenever they conflict.
+ * @param {string} [url] video adserver url
+ */
+
+export const dep = {
+  ri: getRefererInfo
+}
+
+export const VAST_TAG_URI_TAGNAME = 'VASTAdTagURI';
+
+/**
+ * Merge all the bid data and publisher-supplied options into a single URL, and then return it.
+ *
+ * @see [The DFP API]{@link https://support.google.com/dfp_premium/answer/1068325?hl=en#env} for details.
+ *
+ * @param {DfpVideoOptions} options Options which should be used to construct the URL.
+ *
+ * @return {string} A URL which calls DFP, letting options.bid
+ *   (or the auction's winning bid for this adUnit, if undefined) compete alongside the rest of the
+ *   demand in DFP.
+ */
+export function buildGamVideoUrl(options) {
+  if (!options.params && !options.url) {
+    logError(`A params object or a url is required to use $$PREBID_GLOBAL$$.adServers.gam.buildVideoUrl`);
+    return;
+  }
+
+  const adUnit = options.adUnit;
+  const bid = options.bid || targeting.getWinningBids(adUnit.code)[0];
+
+  let urlComponents = {};
+
+  if (options.url) {
+    // when both `url` and `params` are given, parsed url will be overwriten
+    // with any matching param components
+    urlComponents = parseUrl(options.url, {noDecodeWholeURL: true});
+
+    if (isEmpty(options.params)) {
+      return buildUrlFromAdserverUrlComponents(urlComponents, bid, options);
+    }
+  }
+
+  const derivedParams = {
+    correlator: Date.now(),
+    sz: parseSizesInput(adUnit?.mediaTypes?.video?.playerSize).join('|'),
+    url: encodeURIComponent(location.href),
+  };
+
+  const urlSearchComponent = urlComponents.search;
+  const urlSzParam = urlSearchComponent && urlSearchComponent.sz;
+  if (urlSzParam) {
+    derivedParams.sz = urlSzParam + '|' + derivedParams.sz;
+  }
+
+  let encodedCustomParams = getCustParams(bid, options, urlSearchComponent && urlSearchComponent.cust_params);
+
+  const queryParams = Object.assign({},
+    DEFAULT_GAM_PARAMS,
+    urlComponents.search,
+    derivedParams,
+    options.params,
+    { cust_params: encodedCustomParams },
+    gdprParams()
+  );
+
+  const descriptionUrl = getDescriptionUrl(bid, options, 'params');
+  if (descriptionUrl) { queryParams.description_url = descriptionUrl; }
+
+  if (!queryParams.ppid) {
+    const ppid = getPPID();
+    if (ppid != null) {
+      queryParams.ppid = ppid;
+    }
+  }
+
+  const video = options.adUnit?.mediaTypes?.video;
+  Object.entries({
+    plcmt: () => video?.plcmt,
+    min_ad_duration: () => isNumber(video?.minduration) ? video.minduration * 1000 : null,
+    max_ad_duration: () => isNumber(video?.maxduration) ? video.maxduration * 1000 : null,
+    vpos() {
+      const startdelay = video?.startdelay;
+      if (isNumber(startdelay)) {
+        if (startdelay === -2) return 'postroll';
+        if (startdelay === -1 || startdelay > 0) return 'midroll';
+        return 'preroll';
+      }
+    },
+    vconp: () => Array.isArray(video?.playbackmethod) && video.playbackmethod.some(m => m === 7) ? '2' : undefined,
+    vpa() {
+      // playbackmethod = 3 is play on click; 1, 2, 4, 5, 6 are autoplay
+      if (Array.isArray(video?.playbackmethod)) {
+        const click = video.playbackmethod.some(m => m === 3);
+        const auto = video.playbackmethod.some(m => [1, 2, 4, 5, 6].includes(m));
+        if (click && !auto) return 'click';
+        if (auto && !click) return 'auto';
+      }
+    },
+    vpmute() {
+      // playbackmethod = 2, 6 are muted; 1, 3, 4, 5 are not
+      if (Array.isArray(video?.playbackmethod)) {
+        const muted = video.playbackmethod.some(m => [2, 6].includes(m));
+        const talkie = video.playbackmethod.some(m => [1, 3, 4, 5].includes(m));
+        if (muted && !talkie) return '1';
+        if (talkie && !muted) return '0';
+      }
+    }
+  }).forEach(([param, getter]) => {
+    if (!queryParams.hasOwnProperty(param)) {
+      const val = getter();
+      if (val != null) {
+        queryParams[param] = val;
+      }
+    }
+  });
+  const fpd = auctionManager.index.getBidRequest(options.bid || {})?.ortb2 ??
+    auctionManager.index.getAuction(options.bid || {})?.getFPD()?.global;
+
+  const signals = getSignals(fpd);
+
+  if (signals.length) {
+    queryParams.ppsj = btoa(JSON.stringify({
+      PublisherProvidedTaxonomySignals: signals
+    }))
+  }
+
+  return buildUrl(Object.assign({}, GAM_ENDPOINT, urlComponents, { search: queryParams }));
+}
+
+export function notifyTranslationModule(fn) {
+  fn.call(this, 'dfp');
+}
+
+if (config.getConfig('brandCategoryTranslation.translationFile')) { getHook('registerAdserver').before(notifyTranslationModule); }
+
+/**
+ * Builds a video url from a base dfp video url and a winning bid, appending
+ * Prebid-specific key-values.
+ * @param {Object} components base video adserver url parsed into components object
+ * @param {Object} bid winning bid object to append parameters from
+ * @param {Object} options Options which should be used to construct the URL (used for custom params).
+ * @return {string} video url
+ */
+function buildUrlFromAdserverUrlComponents(components, bid, options) {
+  const descriptionUrl = getDescriptionUrl(bid, components, 'search');
+  if (descriptionUrl) {
+    components.search.description_url = descriptionUrl;
+  }
+
+  components.search.cust_params = getCustParams(bid, options, components.search.cust_params);
+  return buildUrl(components);
+}
+
+/**
+ * Returns the encoded vast url if it exists on a bid object, only if prebid-cache
+ * is disabled, and description_url is not already set on a given input
+ * @param {Object} bid object to check for vast url
+ * @param {Object} components the object to check that description_url is NOT set on
+ * @param {string} prop the property of components that would contain description_url
+ * @return {string | undefined} The encoded vast url if it exists, or undefined
+ */
+function getDescriptionUrl(bid, components, prop) {
+  return components?.[prop]?.description_url || encodeURIComponent(dep.ri().page);
+}
+
+/**
+ * Returns the encoded `cust_params` from the bid.adserverTargeting and adds the `hb_uuid`, and `hb_cache_id`. Optionally the options.params.cust_params
+ * @param {Object} bid
+ * @param {Object} options this is the options passed in from the `buildGamVideoUrl` function
+ * @return {Object} Encoded key value pairs for cust_params
+ */
+function getCustParams(bid, options, urlCustParams) {
+  const adserverTargeting = (bid && bid.adserverTargeting) || {};
+
+  let allTargetingData = {};
+  const adUnit = options && options.adUnit;
+  if (adUnit) {
+    let allTargeting = targeting.getAllTargeting(adUnit.code);
+    allTargetingData = (allTargeting) ? allTargeting[adUnit.code] : {};
+  }
+
+  const prebidTargetingSet = Object.assign({},
+    // Why are we adding standard keys here ? Refer https://github.com/prebid/Prebid.js/issues/3664
+    { hb_uuid: bid && bid.videoCacheKey },
+    // hb_cache_id became optional in prebid 5.0 after 4.x enabled the concept of optional keys. Discussion led to reversing the prior expectation of deprecating hb_uuid
+    { hb_cache_id: bid && bid.videoCacheKey },
+    allTargetingData,
+    adserverTargeting,
+  );
+
+  // TODO: WTF is this? just firing random events, guessing at the argument, hoping noone notices?
+  events.emit(EVENTS.SET_TARGETING, {[adUnit.code]: prebidTargetingSet});
+
+  // merge the prebid + publisher targeting sets
+  const publisherTargetingSet = options?.params?.cust_params;
+  const targetingSet = Object.assign({}, prebidTargetingSet, publisherTargetingSet);
+  let encodedParams = encodeURIComponent(formatQS(targetingSet));
+  if (urlCustParams) {
+    encodedParams = urlCustParams + '%26' + encodedParams;
+  }
+
+  return encodedParams;
+}
+
+async function getVastForLocallyCachedBids(gamVastWrapper, localCacheMap) {
+  try {
+    const xmlUtil = XMLUtil();
+    const xmlDoc = xmlUtil.parse(gamVastWrapper);
+    const vastAdTagUriElement = xmlDoc.querySelectorAll(VAST_TAG_URI_TAGNAME)[0];
+
+    if (!vastAdTagUriElement || !vastAdTagUriElement.textContent) {
+      return gamVastWrapper;
+    }
+
+    const uuidExp = new RegExp(`[A-Fa-f0-9]{8}-(?:[A-Fa-f0-9]{4}-){3}[A-Fa-f0-9]{12}`, 'gi');
+    const matchResult = Array.from(vastAdTagUriElement.textContent.matchAll(uuidExp));
+    const uuidCandidates = matchResult
+      .map(([uuid]) => uuid)
+      .filter(uuid => localCacheMap.has(uuid));
+
+    if (uuidCandidates.length != 1) {
+      logWarn(`Unable to determine unique uuid in ${VAST_TAG_URI_TAGNAME}`);
+      return gamVastWrapper;
+    }
+    const uuid = uuidCandidates[0];
+
+    const blobUrl = localCacheMap.get(uuid);
+    const base64BlobContent = await getBase64BlobContent(blobUrl);
+    const cdata = xmlDoc.createCDATASection(base64BlobContent);
+    vastAdTagUriElement.textContent = '';
+    vastAdTagUriElement.appendChild(cdata);
+    return xmlUtil.serialize(xmlDoc);
+  } catch (error) {
+    logWarn('Unable to process xml', error);
+    return gamVastWrapper;
+  }
+};
+
+export async function getVastXml(options, localCacheMap = vastLocalCache) {
+  const vastUrl = buildGamVideoUrl(options);
+  const response = await fetch(vastUrl);
+  if (!response.ok) {
+    throw new Error('Unable to fetch GAM VAST wrapper');
+  }
+
+  const gamVastWrapper = await response.text();
+
+  if (config.getConfig('cache.useLocal')) {
+    const vastXml = await getVastForLocallyCachedBids(gamVastWrapper, localCacheMap);
+    return vastXml;
+  }
+
+  return gamVastWrapper;
+}
+
+export async function getBase64BlobContent(blobUrl) {
+  const response = await fetch(blobUrl);
+  if (!response.ok) {
+    logError('Unable to fetch blob');
+    throw new Error('Blob not found');
+  }
+  // Mechanism to handle cases where VAST tags are fetched
+  // from a context where the blob resource is not accessible.
+  // like IMA SDK iframe
+  const blobContent = await response.text();
+  const dataUrl = `data://text/xml;base64,${btoa(blobContent)}`;
+  return dataUrl;
+}
+
+export { buildGamVideoUrl as buildDfpVideoUrl };
+
+registerVideoSupport('gam', {
+  buildVideoUrl: buildGamVideoUrl,
+  getVastXml
+});
---FILE---
@@ -0,0 +1,95 @@
+import {submodule} from '../src/hook.js';
+import {buildUrl, deepAccess, formatQS, logError, parseSizesInput} from '../src/utils.js';
+import {auctionManager} from '../src/auctionManager.js';
+import {DEFAULT_GAM_PARAMS, GAM_ENDPOINT, gdprParams} from '../libraries/gamUtils/gamUtils.js';
+import {registerVideoSupport} from '../src/adServerManager.js';
+
+export const adpodUtils = {};
+
+/**
+ * @typedef {Object} DfpAdpodOptions
+ *
+ * @param {string} code Ad Unit code
+ * @param {Object} params Query params which should be set on the DFP request.
+ * These will override this module's defaults whenever they conflict.
+ * @param {function} callback Callback function to execute when master tag is ready
+ */
+
+/**
+ * Creates master tag url for long-form
+ * @param {DfpAdpodOptions} options
+ * @returns {string} A URL which calls DFP with custom adpod targeting key values to compete with rest of the demand in DFP
+ */
+export function buildAdpodVideoUrl({code, params, callback} = {}) {
+  // TODO: the public API for this does not take in enough info to fill all DFP params (adUnit/bid),
+  // and is marked "alpha": https://docs.prebid.org/dev-docs/publisher-api-reference/adServers.gam.buildAdpodVideoUrl.html
+  if (!params || !callback) {
+    logError(`A params object and a callback is required to use pbjs.adServers.gam.buildAdpodVideoUrl`);
+    return;
+  }
+
+  const derivedParams = {
+    correlator: Date.now(),
+    sz: getSizeForAdUnit(code),
+    url: encodeURIComponent(location.href),
+  };
+
+  function getSizeForAdUnit(code) {
+    let adUnit = auctionManager.getAdUnits()
+      .filter((adUnit) => adUnit.code === code)
+    let sizes = deepAccess(adUnit[0], 'mediaTypes.video.playerSize');
+    return parseSizesInput(sizes).join('|');
+  }
+
+  adpodUtils.getTargeting({
+    'codes': [code],
+    'callback': createMasterTag
+  });
+
+  function createMasterTag(err, targeting) {
+    if (err) {
+      callback(err, null);
+      return;
+    }
+
+    let initialValue = {
+      [adpodUtils.TARGETING_KEY_PB_CAT_DUR]: undefined,
+      [adpodUtils.TARGETING_KEY_CACHE_ID]: undefined
+    };
+    let customParams = {};
+    if (targeting[code]) {
+      customParams = targeting[code].reduce((acc, curValue) => {
+        if (Object.keys(curValue)[0] === adpodUtils.TARGETING_KEY_PB_CAT_DUR) {
+          acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] = (typeof acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] !== 'undefined') ? acc[adpodUtils.TARGETING_KEY_PB_CAT_DUR] + ',' + curValue[adpodUtils.TARGETING_KEY_PB_CAT_DUR] : curValue[adpodUtils.TARGETING_KEY_PB_CAT_DUR];
+        } else if (Object.keys(curValue)[0] === adpodUtils.TARGETING_KEY_CACHE_ID) {
+          acc[adpodUtils.TARGETING_KEY_CACHE_ID] = curValue[adpodUtils.TARGETING_KEY_CACHE_ID]
+        }
+        return acc;
+      }, initialValue);
+    }
+
+    let encodedCustomParams = encodeURIComponent(formatQS(customParams));
+
+    const queryParams = Object.assign({},
+      DEFAULT_GAM_PARAMS,
+      derivedParams,
+      params,
+      { cust_params: encodedCustomParams },
+      gdprParams(),
+    );
+
+    const masterTag = buildUrl({
+      ...GAM_ENDPOINT,
+      search: queryParams
+    });
+
+    callback(null, masterTag);
+  }
+}
+
+registerVideoSupport('gam', {
+  buildAdpodVideoUrl: buildAdpodVideoUrl,
+  getAdpodTargeting: (args) => adpodUtils.getTargeting(args)
+});
+
+submodule('adpod', adpodUtils);
---FILE---
@@ -108,13 +108,6 @@ const sanitizeSlotPath = (path) => {
 }
 
 const defaultPreAuction = (adUnit, adServerAdSlot, adUnitPath) => {
-  const context = adUnit.ortb2Imp.ext.data;
-
-  // use pbadslot if supplied
-  if (context.pbadslot) {
-    return context.pbadslot;
-  }
-
   // confirm that GPT is set up
   if (!isGptPubadsDefined()) {
     return;
@@ -135,41 +128,6 @@ const defaultPreAuction = (adUnit, adServerAdSlot, adUnitPath) => {
   return `${adServerAdSlot}#${adUnit.code}`;
 }
 
-export const appendPbAdSlot = adUnit => {
-  const context = adUnit.ortb2Imp.ext.data;
-  const { customPbAdSlot } = _currentConfig;
-
-  // use context.pbAdSlot if set (if someone set it already, it will take precedence over others)
-  if (context.pbadslot) {
-    return;
-  }
-
-  if (customPbAdSlot) {
-    context.pbadslot = customPbAdSlot(adUnit.code, deepAccess(context, 'adserver.adslot'));
-    return;
-  }
-
-  // use data attribute 'data-adslotid' if set
-  try {
-    const adUnitCodeDiv = document.getElementById(adUnit.code);
-    if (adUnitCodeDiv.dataset.adslotid) {
-      context.pbadslot = adUnitCodeDiv.dataset.adslotid;
-      return;
-    }
-  } catch (e) {}
-  // banner adUnit, use GPT adunit if defined
-  if (deepAccess(context, 'adserver.adslot')) {
-    context.pbadslot = context.adserver.adslot;
-    return;
-  }
-  context.pbadslot = adUnit.code;
-  return true;
-};
-
-function warnDeprecation(adUnit) {
-  logWarn(`pbadslot is deprecated and will soon be removed, use gpid instead`, adUnit)
-}
-
 export const makeBidRequestsHook = (fn, adUnits, ...args) => {
   const adUnitPaths = appendGptSlots(adUnits);
   const { useDefaultPreAuction, customPreAuction } = _currentConfig;
@@ -179,28 +137,22 @@ export const makeBidRequestsHook = (fn, adUnits, ...args) => {
     adUnit.ortb2Imp.ext = adUnit.ortb2Imp.ext || {};
     adUnit.ortb2Imp.ext.data = adUnit.ortb2Imp.ext.data || {};
     const context = adUnit.ortb2Imp.ext;
-    // if neither new confs set do old stuff
-    if (!customPreAuction && !useDefaultPreAuction) {
-      warnDeprecation(adUnit);
-      const usedAdUnitCode = appendPbAdSlot(adUnit);
-      // gpid should be set to itself if already set, or to what pbadslot was (as long as it was not adUnit code)
-      if (!context.gpid && !usedAdUnitCode) {
-        context.gpid = context.data.pbadslot;
-      }
+
+    let adserverSlot = deepAccess(context, 'data.adserver.adslot');
+
+    // @todo: check if should have precedence over customPreAuction and defaultPreAuction
+    if (context.gpid) return;
+
+    let result;
+    if (customPreAuction) {
+      result = customPreAuction(adUnit, adserverSlot, adUnitPaths?.[adUnit.code]);
+    } else if (useDefaultPreAuction) {
+      result = defaultPreAuction(adUnit, adserverSlot, adUnitPaths?.[adUnit.code]);
     } else {
-      if (context.data?.pbadslot) {
-        warnDeprecation(adUnit);
-      }
-      let adserverSlot = deepAccess(context, 'data.adserver.adslot');
-      let result;
-      if (customPreAuction) {
-        result = customPreAuction(adUnit, adserverSlot, adUnitPaths?.[adUnit.code]);
-      } else if (useDefaultPreAuction) {
-        result = defaultPreAuction(adUnit, adserverSlot, adUnitPaths?.[adUnit.code]);
-      }
-      if (result) {
-        context.gpid = context.data.pbadslot = result;
-      }
+      logWarn('Neither customPreAuction, defaultPreAuction and gpid were specified')
+    }
+    if (result) {
+      context.gpid = result;
     }
   });
   return fn.call(this, adUnits, ...args);
@@ -219,7 +171,6 @@ const handleSetGptConfig = moduleConfig => {
     'enabled', enabled => enabled !== false,
     'customGptSlotMatching', customGptSlotMatching =>
       typeof customGptSlotMatching === 'function' && customGptSlotMatching,
-    'customPbAdSlot', customPbAdSlot => typeof customPbAdSlot === 'function' && customPbAdSlot,
     'customPreAuction', customPreAuction => typeof customPreAuction === 'function' && customPreAuction,
     'useDefaultPreAuction', useDefaultPreAuction => useDefaultPreAuction ?? true,
   ]);
---FILE---
@@ -145,7 +145,7 @@ export const spec = {
         }
 
         if (ortb2Imp.ext) {
-          impObj.ext.gpid = ortb2Imp.ext.gpid?.toString() || ortb2Imp.ext.data?.pbadslot?.toString() || ortb2Imp.ext.data?.adserver?.adslot?.toString();
+          impObj.ext.gpid = ortb2Imp.ext.gpid?.toString() || ortb2Imp.ext.data?.adserver?.adslot?.toString();
           if (ortb2Imp.ext.data) {
             impObj.ext.data = ortb2Imp.ext.data;
           }
---FILE---
@@ -372,7 +372,7 @@ function buildRequests(validBidRequests, bidderRequest) {
     } = bidRequest;
     const { currency, floor } = _getFloor(mediaTypes, params.bidfloor, bidRequest);
     const eids = getEids(userId);
-    const gpid = deepAccess(ortb2Imp, 'ext.gpid') || deepAccess(ortb2Imp, 'ext.data.pbadslot');
+    const gpid = deepAccess(ortb2Imp, 'ext.gpid');
     const paapiEligible = deepAccess(ortb2Imp, 'ext.ae') === 1
     let sizes = [1, 1];
     let data = {};
---FILE---
@@ -393,10 +393,10 @@ var adUnits = [{
 
 ### 2. Include `ixBidAdapter` in your build process
 
-When running the build command, include `ixBidAdapter` as a module, as well as `dfpAdServerVideo` if you require video support.
+When running the build command, include `ixBidAdapter` as a module, as well as `gamAdServerVideo` if you require video support.
 
 ```
-gulp build --modules=ixBidAdapter,dfpAdServerVideo,fooBidAdapter,bazBidAdapter
+gulp build --modules=ixBidAdapter,gamAdServerVideo,fooBidAdapter,bazBidAdapter
 ```
 
 If a JSON file is being used to specify the bidder modules, add `"ixBidAdapter"`
@@ -405,7 +405,7 @@ to the top-level array in that file.
 ```json
 [
     "ixBidAdapter",
-    "dfpAdServerVideo",
+    "gamAdServerVideo",
     "fooBidAdapter",
     "bazBidAdapter"
 ]
---FILE---
@@ -189,7 +189,7 @@ export const spec = {
 
     let bids = [];
     validBidRequests.forEach(function(one) {
-      let gpid = deepAccess(one, 'ortb2Imp.ext.gpid', deepAccess(one, 'ortb2Imp.ext.data.pbadslot', ''));
+      let gpid = deepAccess(one, 'ortb2Imp.ext.gpid', '');
       let tmp = {
         bidId: one.bidId,
         adUnitCode: one.adUnitCode,
---FILE---
@@ -488,7 +488,7 @@ function getImpression(bid) {
     imp.bidderWinCount = bid.bidderWinsCount;
   }
 
-  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
   if (gpid) {
     imp.fpd = {
       gpid: gpid
---FILE---
@@ -454,9 +454,9 @@ function newOrtbBidRequest(bidRequest, bidderRequest, currentImps) {
     deepSetValue(data, 'ext.prebid.bidderconfig.0', bidderData);
   }
 
-  const pbAdSlot = deepAccess(bidRequest, 'ortb2Imp.ext.data.pbadslot');
-  if (typeof pbAdSlot === 'string' && pbAdSlot) {
-    deepSetValue(data.imp[0].ext, 'context.data.adslot', pbAdSlot);
+  const gpid = deepAccess(bidRequest, 'ortb2Imp.ext.gpid');
+  if (typeof gpid === 'string' && gpid) {
+    deepSetValue(data.imp[0].ext, 'context.data.adslot', gpid);
   }
 
   return data;
---FILE---
@@ -729,7 +729,7 @@ function bidToTag(bid) {
   if (!isEmpty(bid.params.keywords)) {
     tag.keywords = getANKewyordParamFromMaps(bid.params.keywords);
   }
-  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
   if (gpid) {
     tag.gpid = gpid;
   }
---FILE---
@@ -139,7 +139,6 @@ function getItems(validBidRequests, bidderRequest) {
     const bidFloor = getBidFloor(req);
     const gpid =
       utils.deepAccess(req, 'ortb2Imp.ext.gpid') ||
-      utils.deepAccess(req, 'ortb2Imp.ext.data.pbadslot') ||
       utils.deepAccess(req, 'params.placementId', 0);
 
     const gdprConsent = {};
---FILE---
@@ -115,7 +115,7 @@ export const spec = {
       }
 
       const pbadslot = deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
-      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || pbadslot;
+      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
       if (gpid) {
         params['gpid'] = gpid;
       }
---FILE---
@@ -294,9 +294,7 @@ export function getImp(bid, id, mediaTypes) {
   };
 
   const gpid = bid?.ortb2Imp?.ext?.gpid;
-  const pbadslot = bid?.ortb2Imp?.ext?.data?.pbadslot;
   if (gpid) imp.ext.gpid = gpid;
-  if (pbadslot) imp.ext.data = { pbadslot };
 
   getImpBanner(imp, banner);
   getImpVideo(imp, video);
---FILE---
@@ -361,7 +361,7 @@ function setGeneralInfo(bidRequest) {
   this['bidderRequestId'] = bidRequest.bidderRequestId;
   this['auctionId'] = deepAccess(bidRequest, 'ortb2.source.tid');
   this['transactionId'] = deepAccess(bidRequest, 'ortb2Imp.ext.tid');
-  this['gpid'] = deepAccess(bidRequest, 'ortb2Imp.ext.gpid') || deepAccess(bidRequest, 'ortb2Imp.ext.data.pbadslot');
+  this['gpid'] = deepAccess(bidRequest, 'ortb2Imp.ext.gpid');
   this['pubId'] = params.pubId;
   this['ext'] = params.ext;
   this['ortb2Imp'] = deepAccess(bidRequest, 'ortb2Imp');
---FILE---
@@ -276,7 +276,7 @@ function bidToTag(bid) {
   }
   tag.keywords = getANKeywordParam(bid.ortb2, bid.params.keywords)
 
-  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
   if (gpid) {
     tag.gpid = gpid;
   }
---FILE---
@@ -109,7 +109,7 @@ export const sharethroughAdapterSpec = {
         // mergeDeep(impression, bidReq.ortb2Imp); // leaving this out for now as we may want to leave stuff out on purpose
         const tid = deepAccess(bidReq, 'ortb2Imp.ext.tid');
         if (tid) impression.ext.tid = tid;
-        const gpid = deepAccess(bidReq, 'ortb2Imp.ext.gpid') || deepAccess(bidReq, 'ortb2Imp.ext.data.pbadslot');
+        const gpid = deepAccess(bidReq, 'ortb2Imp.ext.gpid');
         if (gpid) impression.ext.gpid = gpid;
 
         const videoRequest = deepAccess(bidReq, 'mediaTypes.video');
---FILE---
@@ -209,7 +209,7 @@ export const spec = {
         sdc: sellerDefinedContext
       };
 
-      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+      const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
       if (gpid) {
         payload.gpid = gpid;
       }
---FILE---
@@ -72,7 +72,6 @@ export const spec = {
             id: r.adUnitCode,
             tid: r.transactionId,
             gpid: deepAccess(r, 'ortb2Imp.ext.gpid'),
-            pbadslot: deepAccess(r, 'ortb2Imp.ext.data.pbadslot') || deepAccess(r, 'ortb2Imp.ext.gpid'),
             name: r.params.placement,
             counter: getPlacementCounter(r.params.placement),
             sizes: r.sizes,
---FILE---
@@ -332,7 +332,7 @@ function _validateFloor(bid) {
 }
 
 function _validateGPID(bid) {
-  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot') || deepAccess(getGptSlotInfoForAdUnitCode(bid.adUnitCode), 'gptSlot') || bid.params.ad_unit;
+  const gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(getGptSlotInfoForAdUnitCode(bid.adUnitCode), 'gptSlot') || bid.params.ad_unit;
 
   if (gpid) {
     return `gpid=${gpid},`
---FILE---
@@ -55,7 +55,7 @@ Example bidsBackHandler for video bids
 pbjs.requestBids({
           timeout : 700,
           bidsBackHandler : function(bids) {
-            var videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+            var videoUrl = pbjs.adServers.gam.buildVideoUrl({
                 adUnit: videoAdUnit,
                 params: {
                     cust_params: {
---FILE---
@@ -140,7 +140,7 @@ export const buildExtuidQuery = ({id5, imuId}) => {
  * @see https://docs.prebid.org/dev-docs/bidder-adaptor.html#location-and-referrers
  */
 function makeCommonRequestData(bid, geparameter, refererInfo) {
-  const gpid = utils.deepAccess(bid, 'ortb2Imp.ext.gpid') || utils.deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  const gpid = utils.deepAccess(bid, 'ortb2Imp.ext.gpid');
 
   const data = {
     zoneid: bid.params.zoneId,
---FILE---
@@ -22,5 +22,5 @@ Where:
     * **`params`:**
         * **`iu`:** required property used to construct valid VAST tag URL
     * **`adUnit`:** ad unit that is being filled
-    * **`bid` [optional]:** if you override the hardcoded `pbjs.adServers.dfp.buildVideoUrl(...)` logic that picks the first bid you *must* pass in the `bid` object you select
-    * **`url`:** VAST tag URL, similar to the value returned by `pbjs.adServers.dfp.buildVideoUrl(...)`
+    * **`bid` [optional]:** if you override the hardcoded `pbjs.adServers.gam.buildVideoUrl(...)` logic that picks the first bid you *must* pass in the `bid` object you select
+    * **`url`:** VAST tag URL, similar to the value returned by `pbjs.adServers.gam.buildVideoUrl(...)`
---FILE---
@@ -122,7 +122,7 @@ export const spec = {
         domain: domain,
         placementId: bidReq.params.placementId != undefined ? bidReq.params.placementId : null,
         publisherId: bidReq.params.publisherId,
-        gpid: deepAccess(bidReq, 'ortb2Imp.ext.gpid', deepAccess(bidReq, 'ortb2Imp.ext.data.pbadslot', '')),
+        gpid: deepAccess(bidReq, 'ortb2Imp.ext.gpid', ''),
         sizes: bidReq.sizes,
         params: bidReq.params
       };
---FILE---
@@ -3,10 +3,10 @@ import { getGlobal } from '../../src/prebidGlobal.js';
 
 /**
  * @class
- * @param {Object} dfpModule_ - the DFP ad server module
+ * @param {Object} gamModule_ - the GAM ad server module
  */
-function GamAdServerProvider(dfpModule_) {
-  const dfp = dfpModule_;
+function GamAdServerProvider(gamModule_) {
+  const dfp = gamModule_;
 
   function getAdTagUrl(adUnit, baseAdTag, params, bid) {
     return dfp.buildVideoUrl({ adUnit: adUnit, url: baseAdTag, params, bid });
@@ -23,7 +23,7 @@ function GamAdServerProvider(dfpModule_) {
 }
 
 export function gamSubmoduleFactory() {
-  const dfp = getGlobal().adServers.dfp;
+  const dfp = getGlobal().adServers.gam;
   const gamProvider = GamAdServerProvider(dfp);
   return gamProvider;
 }
---FILE---
@@ -457,7 +457,7 @@ function bidToTag(bid) {
   }
   tag.keywords = getANKeywordParam(bid.ortb2, bid.params.keywords)
 
-  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid') || deepAccess(bid, 'ortb2Imp.ext.data.pbadslot');
+  let gpid = deepAccess(bid, 'ortb2Imp.ext.gpid');
   if (gpid) {
     tag.gpid = gpid;
   }
---FILE---
@@ -258,7 +258,7 @@ function hasVideoMediaType(bidRequest) {
  * @param request bid request
  */
 function addPlacement(request) {
-  const gpid = deepAccess(request, 'ortb2Imp.ext.gpid') || deepAccess(request, 'ortb2Imp.ext.data.pbadslot');
+  const gpid = deepAccess(request, 'ortb2Imp.ext.gpid');
   const tagid = deepAccess(request, 'ortb2Imp.ext.tagid');
   const divid = deepAccess(request, 'ortb2Imp.ext.divid');
   const placementInfo = {
@@ -479,7 +479,7 @@ function getTopics(bidderRequest) {
  * @return Object OpenRTB's 'imp' (impression) object
  */
 function openRtbImpression(bidRequest) {
-  const gpid = deepAccess(bidRequest, 'ortb2Imp.ext.gpid') || deepAccess(bidRequest, 'ortb2Imp.ext.data.pbadslot');
+  const gpid = deepAccess(bidRequest, 'ortb2Imp.ext.gpid');
   const tagid = deepAccess(bidRequest, 'ortb2Imp.ext.tagid');
   const divid = deepAccess(bidRequest, 'ortb2Imp.ext.divid');
   const size = extractPlayerSize(bidRequest);
---FILE---
@@ -555,6 +555,6 @@ export function newConfig() {
 
 /**
  * Set a `cache.url` if we should use prebid-cache to store video bids before adding bids to the auction.
- * This must be set if you want to use the dfpAdServerVideo module.
+ * This must be set if you want to use the gamAdServerVideo module.
  */
 export const config = newConfig();
---FILE---
@@ -385,6 +385,7 @@ pbjsInstance.getAdserverTargetingForAdUnitCodeStr = function (adunitCode) {
  * @returns {Object|null}  returnObj return bid or null if no suitable bid exists
  */
 pbjsInstance.getHighestUnusedBidResponseForAdUnitCode = function (adunitCode) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getHighestUnusedBidResponseForAdUnitCode', arguments);
   if (adunitCode) {
     const bid = auctionManager.getAllBidsForAdUnitCode(adunitCode)
       .filter(isBidUsable)
@@ -402,6 +403,7 @@ pbjsInstance.getHighestUnusedBidResponseForAdUnitCode = function (adunitCode) {
  * @returns {Object}  returnObj return bids
  */
 pbjsInstance.getAdserverTargetingForAdUnitCode = function (adUnitCode) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getAdserverTargetingForAdUnitCode', arguments);
   return pbjsInstance.getAdserverTargeting(adUnitCode)[adUnitCode];
 };
 
@@ -463,6 +465,7 @@ pbjsInstance.getNoBids = function () {
  */
 
 pbjsInstance.getNoBidsForAdUnitCode = function (adUnitCode) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getNoBidsForAdUnitCode', arguments);
   const bids = auctionManager.getNoBids().filter(bid => bid.adUnitCode === adUnitCode);
   const arr = bids.slice();
   arr.bids = arr;
@@ -488,6 +491,7 @@ pbjsInstance.getBidResponses = function () {
  */
 
 pbjsInstance.getBidResponsesForAdUnitCode = function (adUnitCode) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getBidResponsesForAdUnitCode', arguments);
   const bids = auctionManager.getBidsReceived().filter(bid => bid.adUnitCode === adUnitCode);
   const arr = bids.slice();
   arr.bids = arr;
@@ -515,7 +519,7 @@ pbjsInstance.setTargetingForGPTAsync = function (adUnit, customSlotMatching) {
  * @alias module:pbjs.setTargetingForAst
  */
 pbjsInstance.setTargetingForAst = function (adUnitCodes) {
-  logInfo('Invoking $$PREBID_GLOBAL$$.setTargetingForAn', arguments);
+  logInfo('Invoking $$PREBID_GLOBAL$$.setTargetingForAst', arguments);
   if (!targeting.isApntagDefined()) {
     logError('window.apntag is not defined on the page');
     return;
@@ -862,6 +866,7 @@ const enableAnalyticsCb = hook('async', function (config) {
 }, 'enableAnalyticsCb');
 
 pbjsInstance.enableAnalytics = function (config) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.enableAnalytics', arguments);
   enableAnalyticsCallbacks.push(enableAnalyticsCb.bind(this, config));
 };
 
@@ -925,6 +930,7 @@ config.getConfig('aliasRegistry', config => {
  * @return {Array<AdapterBidResponse>} A list of bids that have been rendered.
  */
 pbjsInstance.getAllWinningBids = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getAllWinningBids', arguments);
   return auctionManager.getAllWinningBids();
 };
 
@@ -933,6 +939,7 @@ pbjsInstance.getAllWinningBids = function () {
  * @return {Array<AdapterBidResponse>} A list of bids that have won their respective auctions.
  */
 pbjsInstance.getAllPrebidWinningBids = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getAllPrebidWinningBids', arguments);
   return auctionManager.getBidsReceived()
     .filter(bid => bid.status === BID_STATUS.BID_TARGETING_SET);
 };
@@ -945,10 +952,12 @@ pbjsInstance.getAllPrebidWinningBids = function () {
  * @return {Array} array containing highest cpm bid object(s)
  */
 pbjsInstance.getHighestCpmBids = function (adUnitCode) {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getHighestCpmBids', arguments);
   return targeting.getWinningBids(adUnitCode);
 };
 
 pbjsInstance.clearAllAuctions = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.clearAllAuctions', arguments);
   auctionManager.clearAllAuctions();
 };
 
@@ -964,6 +973,7 @@ if (FEATURES.VIDEO) {
    * @alias module:pbjs.markWinningBidAsUsed
    */
   pbjsInstance.markWinningBidAsUsed = function ({adId, adUnitCode, analytics = false, events = false}) {
+    logInfo('Invoking $$PREBID_GLOBAL$$.markWinningBidAsUsed', arguments);
     let bids;
     if (adUnitCode && adId == null) {
       bids = targeting.getWinningBids(adUnitCode);
@@ -988,19 +998,37 @@ if (FEATURES.VIDEO) {
  * @param {Object} options
  * @alias module:pbjs.getConfig
  */
-pbjsInstance.getConfig = config.getAnyConfig;
-pbjsInstance.readConfig = config.readAnyConfig;
-pbjsInstance.mergeConfig = config.mergeConfig;
-pbjsInstance.mergeBidderConfig = config.mergeBidderConfig;
+pbjsInstance.getConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.getConfig', arguments);
+  return config.getAnyConfig.apply(config, arguments);
+};
+pbjsInstance.readConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.readConfig', arguments);
+  return config.readAnyConfig.apply(config, arguments);
+};
+pbjsInstance.mergeConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.mergeConfig', arguments);
+  return config.mergeConfig.apply(config, arguments);
+};
+pbjsInstance.mergeBidderConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.mergeBidderConfig', arguments);
+  return config.mergeBidderConfig.apply(config, arguments);
+};
 
 /**
  * Set Prebid config options.
  * See https://docs.prebid.org/dev-docs/publisher-api-reference/setConfig.html
  *
  * @param {Object} options Global Prebid configuration object. Must be JSON - no JavaScript functions are allowed.
  */
-pbjsInstance.setConfig = config.setConfig;
-pbjsInstance.setBidderConfig = config.setBidderConfig;
+pbjsInstance.setConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.setConfig', arguments);
+  return config.setConfig.apply(config, arguments);
+};
+pbjsInstance.setBidderConfig = function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.setBidderConfig', arguments);
+  return config.setBidderConfig.apply(config, arguments);
+};
 
 pbjsInstance.que.push(() => listenMessagesFromCreative());
 
@@ -1053,6 +1081,7 @@ function processQueue(queue) {
  * @alias module:pbjs.processQueue
  */
 pbjsInstance.processQueue = delayIfPrerendering(() => getGlobal().delayPrerendering, function () {
+  logInfo('Invoking $$PREBID_GLOBAL$$.processQueue', arguments);
   pbjsInstance.que.push = pbjsInstance.cmd.push = quePush;
   insertLocatorFrame();
   hook.ready();
@@ -1064,6 +1093,7 @@ pbjsInstance.processQueue = delayIfPrerendering(() => getGlobal().delayPrerender
  * @alias module:pbjs.triggerBilling
  */
 pbjsInstance.triggerBilling = ({adId, adUnitCode}) => {
+  logInfo('Invoking $$PREBID_GLOBAL$$.triggerBilling', {adId, adUnitCode});
   auctionManager.getAllWinningBids()
     .filter((bid) => bid.adId === adId || (adId == null && bid.adUnitCode === adUnitCode))
     .forEach((bid) => {
---FILE---
@@ -16,7 +16,7 @@
     <script src="https://cdnjs.cloudflare.com/ajax/libs/videojs-vast-vpaid/2.0.2/videojs_5.vast.vpaid.min.js"></script>
 
     <!-- prebid.js -->
-    <script src="http://localhost:4444/bundle?modules=appnexusBidAdapter&modules=dfpAdServerVideo" async=true></script>
+    <script src="http://localhost:4444/bundle?modules=appnexusBidAdapter&modules=gamAdServerVideo" async=true></script>
 
 
     <script>
@@ -69,7 +69,7 @@
         pbjs.requestBids({
           timeout: 10000,
           bidsBackHandler : function(bids) {
-            var videoUrl = pbjs.adServers.dfp.buildVideoUrl({
+            var videoUrl = pbjs.adServers.gam.buildVideoUrl({
               adUnit: videoAdUnit,
               params: {
                 iu: '/19968336/prebid_cache_video_adunit'
---FILE---
@@ -0,0 +1,25 @@
+import { expect } from 'chai';
+import { hook } from 'src/hook.js';
+import { getPPID } from 'src/adserver.js';
+
+describe('adserver', function() {
+  before(function() {
+    hook.ready();
+  });
+
+  it('returns undefined by default', function() {
+    expect(getPPID()).to.be.undefined;
+  });
+
+  it('returns hooked value when hook provided', function() {
+    function hookFn(next) {
+      next.bail('hooked');
+    }
+    getPPID.before(hookFn);
+    try {
+      expect(getPPID()).to.equal('hooked');
+    } finally {
+      getPPID.getHooks({hook: hookFn}).remove();
+    }
+  });
+});
---FILE---
@@ -999,7 +999,8 @@ describe('Adagio bid adapter', () => {
         const bid01 = new BidRequestBuilder().withParams().build();
         bid01.ortb2Imp = {
           ext: {
-            data: { pbadslot: gpid }
+            data: {},
+            gpid,
           }
         };
         const bidderRequest = new BidderRequestBuilder().build();
---FILE---
@@ -1224,7 +1224,7 @@ describe('AppNexusAdapter', function () {
     it('should add backup gpid to the request', function () {
       let testGpid = '/12345/my-gpt-tag-0';
       let bidRequest = deepClone(bidRequests[0]);
-      bidRequest.ortb2Imp = { ext: { data: { pbadslot: testGpid } } };
+      bidRequest.ortb2Imp = { ext: { data: {}, gpid: testGpid } };
 
       const request = spec.buildRequests([bidRequest]);
       const payload = JSON.parse(request.data);
---FILE---
@@ -434,7 +434,7 @@ describe('cadent_aperture_mx Adapter', function () {
       it('should add gpid to request if present in ext.data.pbadslot', () => {
         const gpid = '/12345/my-gpt-tag-0';
         let bid = utils.deepClone(bidderRequest.bids[0]);
-        bid.ortb2Imp = { ext: { data: { pbadslot: gpid } } };
+        bid.ortb2Imp = { ext: { data: {}, gpid } };
         let requestWithGPID = spec.buildRequests([bid], bidderRequest);
         requestWithGPID = JSON.parse(requestWithGPID.data);
         expect(requestWithGPID.imp[0].ext.gpid).to.exist.and.equal(gpid);
---FILE---
@@ -20,9 +20,8 @@ describe('ColossussspAdapter', function () {
     ortb2Imp: {
       ext: {
         tid: '3bb2f6da-87a6-4029-aeb0-bfe951372e62',
-        data: {
-          pbadslot: '/19968336/prebid_cache_video_adunit'
-        }
+        gpid: '/19968336/prebid_cache_video_adunit',
+        data: {}
       }
     },
     schain: {
---FILE---
@@ -139,13 +139,13 @@ describe('fluctAdapter', function () {
       expect(request.data.gpid).to.eql('gpid');
     });
 
-    it('sends ortb2Imp.ext.data.pbadslot as gpid', function () {
+    it('sends ortb2Imp.ext.gpid as gpid', function () {
       const request = spec.buildRequests(bidRequests.map((req) => ({
         ...req,
         ortb2Imp: {
           ext: {
+            gpid: 'data-pbadslot',
             data: {
-              pbadslot: 'data-pbadslot',
               adserver: {
                 adslot: 'data-adserver-adslot',
               },
---FILE---
@@ -1,7 +1,7 @@
 import {expect} from 'chai';
 
 import parse from 'url-parse';
-import {buildDfpVideoUrl, dep} from 'modules/dfpAdServerVideo.js';
+import {buildGamVideoUrl as buildDfpVideoUrl, dep} from 'modules/gamAdServerVideo.js';
 import AD_UNIT from 'test/fixtures/video/adUnit.json';
 import * as utils from 'src/utils.js';
 import {deepClone} from 'src/utils.js';
@@ -14,7 +14,7 @@ import * as adServer from 'src/adserver.js';
 import {hook} from '../../../src/hook.js';
 import {stubAuctionIndex} from '../../helpers/indexStub.js';
 import {AuctionIndex} from '../../../src/auctionIndex.js';
-import { getVastXml } from '../../../modules/dfpAdServerVideo.js';
+import { getVastXml } from '../../../modules/gamAdServerVideo.js';
 import { server } from '../../mocks/xhr.js';
 import { generateUUID } from '../../../src/utils.js';
 
---FILE---
@@ -2,13 +2,13 @@ import {auctionManager} from '../../../src/auctionManager.js';
 import {config} from '../../../src/config.js';
 import {gdprDataHandler, uspDataHandler} from '../../../src/consentHandler.js';
 import parse from 'url-parse';
-import {buildAdpodVideoUrl} from '../../../modules/dfpAdpod.js';
+import {buildAdpodVideoUrl} from '../../../modules/gamAdpod.js';
 import {expect} from 'chai/index.js';
 import * as utils from '../../../src/utils.js';
 import {server} from '../../mocks/xhr.js';
 import * as adpod from 'modules/adpod.js';
 
-describe('dfpAdpod', function () {
+describe('gamAdpod', function () {
   let amStub;
   let amGetAdUnitsStub;
 
---FILE---
@@ -1,6 +1,5 @@
 import {
   appendGptSlots,
-  appendPbAdSlot,
   _currentConfig,
   makeBidRequestsHook,
   getAuctionsIdsFromTargeting,
@@ -112,56 +111,6 @@ describe('GPT pre-auction module', () => {
     },
   ]
 
-  describe('appendPbAdSlot', () => {
-    // sets up our document body to test the pbAdSlot dom actions against
-    document.body.innerHTML = '<div id="foo1" data-adslotid="bar1">test1</div>' +
-          '<div id="foo2" data-adslotid="bar2">test2</div>' +
-          '<div id="foo3">test2</div>';
-
-    it('should be unchanged if already defined on adUnit', () => {
-      const adUnit = { ortb2Imp: { ext: { data: { pbadslot: '12345' } } } };
-      appendPbAdSlot(adUnit);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('12345');
-    });
-
-    it('should use adUnit.code if matching id exists', () => {
-      const adUnit = { code: 'foo1', ortb2Imp: { ext: { data: {} } } };
-      appendPbAdSlot(adUnit);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('bar1');
-    });
-
-    it('should use the gptSlot.adUnitPath if the adUnit.code matches a div id but does not have a data-adslotid', () => {
-      const adUnit = { code: 'foo3', mediaTypes: { banner: { sizes: [[250, 250]] } }, ortb2Imp: { ext: { data: { adserver: { name: 'gam', adslot: '/baz' } } } } };
-      appendPbAdSlot(adUnit);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('/baz');
-    });
-
-    it('should use the video adUnit.code (which *should* match the configured "adSlotName", but is not being tested) if there is no matching div with "data-adslotid" defined', () => {
-      const adUnit = { code: 'foo4', mediaTypes: { video: { sizes: [[250, 250]] } }, ortb2Imp: { ext: { data: {} } } };
-      adUnit.code = 'foo5';
-      appendPbAdSlot(adUnit, undefined);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('foo5');
-    });
-
-    it('should use the adUnit.code if all other sources failed', () => {
-      const adUnit = { code: 'foo4', ortb2Imp: { ext: { data: {} } } };
-      appendPbAdSlot(adUnit, undefined);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('foo4');
-    });
-
-    it('should use the customPbAdSlot function if one is given', () => {
-      config.setConfig({
-        gptPreAuction: {
-          customPbAdSlot: () => 'customPbAdSlotName'
-        }
-      });
-
-      const adUnit = { code: 'foo1', ortb2Imp: { ext: { data: {} } } };
-      appendPbAdSlot(adUnit);
-      expect(adUnit.ortb2Imp.ext.data.pbadslot).to.equal('customPbAdSlotName');
-    });
-  });
-
   describe('appendGptSlots', () => {
     it('should not add adServer object to context if no slots defined', () => {
       const adUnit = { code: 'adUnitCode', ortb2Imp: { ext: { data: {} } } };
@@ -263,28 +212,23 @@ describe('GPT pre-auction module', () => {
       config.setConfig({
         gptPreAuction: {
           customGptSlotMatching: () => 'customGptSlot',
-          customPbAdSlot: () => 'customPbAdSlot'
         }
       });
 
       expect(_currentConfig.enabled).to.equal(true);
       expect(_currentConfig.customGptSlotMatching).to.a('function');
-      expect(_currentConfig.customPbAdSlot).to.a('function');
       expect(_currentConfig.customGptSlotMatching()).to.equal('customGptSlot');
-      expect(_currentConfig.customPbAdSlot()).to.equal('customPbAdSlot');
     });
 
     it('should check that custom functions in config are type function', () => {
       config.setConfig({
         gptPreAuction: {
           customGptSlotMatching: 12345,
-          customPbAdSlot: 'test'
         }
       });
       expect(_currentConfig).to.deep.equal({
         enabled: true,
         customGptSlotMatching: false,
-        customPbAdSlot: false,
         customPreAuction: false,
         useDefaultPreAuction: true
       });
@@ -300,87 +244,6 @@ describe('GPT pre-auction module', () => {
       makeBidRequestsHook(next, adUnits);
     };
 
-    it('should append PB Ad Slot and GPT Slot info to first-party data in each ad unit', () => {
-      const testAdUnits = [{
-        code: 'adUnit1',
-        ortb2Imp: { ext: { data: { pbadslot: '12345' } } }
-      }, {
-        code: 'slotCode1',
-        ortb2Imp: { ext: { data: { pbadslot: '67890' } } }
-      }, {
-        code: 'slotCode3',
-      }];
-
-      // first two adUnits directly pass in pbadslot => gpid is same
-      const expectedAdUnits = [{
-        code: 'adUnit1',
-        ortb2Imp: {
-          ext: {
-            data: {
-              pbadslot: '12345'
-            },
-            gpid: '12345'
-          }
-        }
-      },
-      // second adunit
-      {
-        code: 'slotCode1',
-        ortb2Imp: {
-          ext: {
-            data: {
-              pbadslot: '67890',
-              adserver: {
-                name: 'gam',
-                adslot: 'slotCode1'
-              }
-            },
-            gpid: '67890'
-          }
-        }
-      }, {
-        code: 'slotCode3',
-        ortb2Imp: {
-          ext: {
-            data: {
-              pbadslot: 'slotCode3',
-              adserver: {
-                name: 'gam',
-                adslot: 'slotCode3'
-              }
-            },
-            gpid: 'slotCode3'
-          }
-        }
-      }];
-
-      window.googletag.pubads().setSlots(testSlots);
-      runMakeBidRequests(testAdUnits);
-      expect(returnedAdUnits).to.deep.equal(expectedAdUnits);
-    });
-
-    it('should not apply gpid if pbadslot was set by adUnitCode', () => {
-      const testAdUnits = [{
-        code: 'noMatchCode',
-      }];
-
-      // first two adUnits directly pass in pbadslot => gpid is same
-      const expectedAdUnits = [{
-        code: 'noMatchCode',
-        ortb2Imp: {
-          ext: {
-            data: {
-              pbadslot: 'noMatchCode'
-            },
-          }
-        }
-      }];
-
-      window.googletag.pubads().setSlots(testSlots);
-      runMakeBidRequests(testAdUnits);
-      expect(returnedAdUnits).to.deep.equal(expectedAdUnits);
-    });
-
     it('should use the passed customPreAuction logic', () => {
       let counter = 0;
       config.setConfig({
@@ -395,7 +258,7 @@ describe('GPT pre-auction module', () => {
       const testAdUnits = [
         {
           code: 'adUnit1',
-          ortb2Imp: { ext: { data: { pbadslot: '12345' } } }
+          ortb2Imp: { ext: { data: {} } }
         },
         {
           code: 'adUnit2',
@@ -414,9 +277,7 @@ describe('GPT pre-auction module', () => {
         ortb2Imp: {
           ext: {
             // no slotname match so uses adUnit.code-counter
-            data: {
-              pbadslot: 'adUnit1-1'
-            },
+            data: {},
             gpid: 'adUnit1-1'
           }
         }
@@ -427,9 +288,7 @@ describe('GPT pre-auction module', () => {
         ortb2Imp: {
           ext: {
             // no slotname match so uses adUnit.code-counter
-            data: {
-              pbadslot: 'adUnit2-2'
-            },
+            data: {},
             gpid: 'adUnit2-2'
           }
         }
@@ -439,7 +298,6 @@ describe('GPT pre-auction module', () => {
           ext: {
             // slotname found, so uses code + slotname (which is same)
             data: {
-              pbadslot: 'slotCode3-slotCode3',
               adserver: {
                 name: 'gam',
                 adslot: 'slotCode3'
@@ -454,7 +312,6 @@ describe('GPT pre-auction module', () => {
           ext: {
             // slotname found, so uses code + slotname
             data: {
-              pbadslot: 'div4-slotCode4',
               adserver: {
                 name: 'gam',
                 adslot: 'slotCode4'
@@ -508,7 +365,7 @@ describe('GPT pre-auction module', () => {
         // First adUnit should use the preset pbadslot
         {
           code: 'adUnit1',
-          ortb2Imp: { ext: { data: { pbadslot: '12345' } } }
+          ortb2Imp: { ext: { data: {} } }
         },
         // Second adUnit should not match a gam slot, so no slot set
         {
@@ -528,10 +385,7 @@ describe('GPT pre-auction module', () => {
         code: 'adUnit1',
         ortb2Imp: {
           ext: {
-            data: {
-              pbadslot: '12345'
-            },
-            gpid: '12345'
+            data: {},
           }
         }
       },
@@ -549,7 +403,6 @@ describe('GPT pre-auction module', () => {
         ortb2Imp: {
           ext: {
             data: {
-              pbadslot: 'slotCode3',
               adserver: {
                 name: 'gam',
                 adslot: 'slotCode3'
@@ -563,7 +416,6 @@ describe('GPT pre-auction module', () => {
         ortb2Imp: {
           ext: {
             data: {
-              pbadslot: 'slotCode4#div4',
               adserver: {
                 name: 'gam',
                 adslot: 'slotCode4'
---FILE---
@@ -786,7 +786,7 @@ describe('TheMediaGrid Adapter', function () {
       });
     });
 
-    it('should prioritize pbadslot over adslot', function() {
+    it('should prioritize gpid over adslot', function() {
       const ortb2Imp = [{
         ext: {
           data: {
@@ -801,8 +801,8 @@ describe('TheMediaGrid Adapter', function () {
             adserver: {
               adslot: 'adslot'
             },
-            pbadslot: 'pbadslot'
-          }
+          },
+          gpid: 'pbadslot'
         }
       }];
       const bidRequestsWithOrtb2Imp = bidRequests.slice(0, 2).map((bid, ind) => {
@@ -812,7 +812,7 @@ describe('TheMediaGrid Adapter', function () {
       expect(request.data).to.be.an('string');
       const payload = parseRequest(request.data);
       expect(payload.imp[0].ext.gpid).to.equal(ortb2Imp[0].ext.data.adserver.adslot);
-      expect(payload.imp[1].ext.gpid).to.equal(ortb2Imp[1].ext.data.pbadslot);
+      expect(payload.imp[1].ext.gpid).to.equal(ortb2Imp[1].ext.gpid);
     });
 
     it('should prioritize gpid over pbadslot and adslot', function() {
---FILE---
@@ -344,20 +344,20 @@ describe('gumgumAdapter', function () {
       expect(bidRequest.data.ae).to.equal(true);
     });
 
-    it('should set the global placement id (gpid) if in pbadslot property', function () {
-      const pbadslot = 'abc123'
-      const req = { ...bidRequests[0], ortb2Imp: { ext: { data: { pbadslot } } } }
+    it('should set the global placement id (gpid) if in gpid property', function () {
+      const gpid = 'abc123'
+      const req = { ...bidRequests[0], ortb2Imp: { ext: { data: {}, gpid } } }
       const bidRequest = spec.buildRequests([req])[0];
       expect(bidRequest.data).to.have.property('gpid');
-      expect(bidRequest.data.gpid).to.equal(pbadslot);
+      expect(bidRequest.data.gpid).to.equal(gpid);
     });
 
     it('should set the global placement id (gpid) if media type is video', function () {
-      const pbadslot = 'cde456'
-      const req = { ...bidRequests[0], ortb2Imp: { ext: { data: { pbadslot } } }, params: zoneParam, mediaTypes: vidMediaTypes }
+      const gpid = 'cde456'
+      const req = { ...bidRequests[0], ortb2Imp: { ext: { data: {}, gpid } }, params: zoneParam, mediaTypes: vidMediaTypes }
       const bidRequest = spec.buildRequests([req])[0];
       expect(bidRequest.data).to.have.property('gpid');
-      expect(bidRequest.data.gpid).to.equal(pbadslot);
+      expect(bidRequest.data.gpid).to.equal(gpid);
     });
 
     it('should set the bid floor if getFloor module is not present but static bid floor is defined', function () {
---FILE---
@@ -3391,7 +3391,6 @@ describe('IndexexchangeAdapter', function () {
         expect(diagObj.allu).to.equal(2);
         expect(diagObj.version).to.equal('$prebid.version$');
         expect(diagObj.url).to.equal('http://localhost:9876/context.html')
-        expect(diagObj.pbadslot).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].ortb2Imp.ext.data.pbadslot)
         expect(diagObj.tagid).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].params.tagId)
         expect(diagObj.adunitcode).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].adUnitCode)
       });
@@ -4811,7 +4810,6 @@ describe('IndexexchangeAdapter', function () {
         expect(diagObj.allu).to.equal(2);
         expect(diagObj.version).to.equal('$prebid.version$');
         expect(diagObj.url).to.equal('http://localhost:9876/context.html')
-        expect(diagObj.pbadslot).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].ortb2Imp.ext.data.pbadslot)
         expect(diagObj.tagid).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].params.tagId)
         expect(diagObj.adunitcode).to.equal(DEFAULT_MULTIFORMAT_VIDEO_VALID_BID[0].adUnitCode)
       });
---FILE---
@@ -784,18 +784,15 @@ describe('kargo adapter tests', function() {
         expect(payload.imp[3].native).to.deep.equal(nativeImp);
       });
 
-      it('pulls gpid from ortb2Imp.ext.gpid then ortb2Imp.ext.data.pbadslot', function () {
+      it('pulls gpid from ortb2Imp.ext.gpid', function () {
         const gpidGpid = 'ortb2Imp.ext.gpid-gpid';
-        const gpidPbadslot = 'ortb2Imp.ext.data.pbadslot-gpid'
         const testBids = [
           {
             ...minimumBidParams,
             ortb2Imp: {
               ext: {
                 gpid: gpidGpid,
-                data: {
-                  pbadslot: gpidPbadslot
-                }
+                data: {}
               }
             }
           },
@@ -812,9 +809,7 @@ describe('kargo adapter tests', function() {
             ...minimumBidParams,
             ortb2Imp: {
               ext: {
-                data: {
-                  pbadslot: gpidPbadslot
-                }
+                data: {}
               }
             }
           },
@@ -838,8 +833,6 @@ describe('kargo adapter tests', function() {
         expect(payload.imp[0].fpd).to.deep.equal({ gpid: gpidGpid });
         // Only ext.gpid
         expect(payload.imp[1].fpd).to.deep.equal({ gpid: gpidGpid });
-        // Only ext.data.pbadslot
-        expect(payload.imp[2].fpd).to.deep.equal({ gpid: gpidPbadslot });
         // Neither present
         expect(payload.imp[3].fpd).to.be.undefined;
         expect(payload.imp[4].fpd).to.be.undefined;
---FILE---
@@ -723,7 +723,7 @@ describe('MediaFuseAdapter', function () {
     it('should add gpid to the request', function () {
       let testGpid = '/12345/my-gpt-tag-0';
       let bidRequest = deepClone(bidRequests[0]);
-      bidRequest.ortb2Imp = { ext: { data: { pbadslot: testGpid } } };
+      bidRequest.ortb2Imp = { ext: { data: {}, gpid: testGpid } };
 
       const request = spec.buildRequests([bidRequest]);
       const payload = JSON.parse(request.data);
---FILE---
@@ -409,9 +409,8 @@ describe('microadBidAdapter', () => {
           ortb2Imp: {
             ext: {
               tid: 'transaction-id',
-              data: {
-                pbadslot: '3333/4444'
-              }
+              gpid: '3333/4444',
+              data: {}
             }
           }
         });
@@ -421,7 +420,6 @@ describe('microadBidAdapter', () => {
             Object.assign({}, expectedResultTemplate, {
               cbt: request.data.cbt,
               gpid: '3333/4444',
-              pbadslot: '3333/4444'
             })
           );
         })
---FILE---
@@ -168,9 +168,6 @@ describe('nextMillenniumBidAdapterTests', () => {
           id: 'e36ea395f67a',
           ext: {
             prebid: {storedrequest: {id: '123'}},
-            data: {
-              pbadslot: 'slot-123'
-            }
           },
           banner: {w: 300, h: 250, format: [{w: 300, h: 250}, {w: 320, h: 250}]},
         },
---FILE---
@@ -2839,76 +2839,6 @@ describe('S2S Adapter', function () {
       expect(parsedRequestBody.bcat).to.deep.equal(bcat);
     });
 
-    describe('pbAdSlot config', function () {
-      it('should not send \"imp.ext.data.pbadslot\" if \"ortb2Imp.ext\" is undefined', function () {
-        const consentConfig = { s2sConfig: CONFIG };
-        config.setConfig(consentConfig);
-        const bidRequest = utils.deepClone(REQUEST);
-
-        adapter.callBids(bidRequest, BID_REQUESTS, addBidResponse, done, ajax);
-        const parsedRequestBody = JSON.parse(server.requests[0].requestBody);
-
-        expect(parsedRequestBody.imp).to.be.a('array');
-        expect(parsedRequestBody.imp[0]).to.be.a('object');
-        expect(parsedRequestBody.imp[0]).to.not.have.deep.nested.property('ext.data.pbadslot');
-      });
-
-      it('should not send \"imp.ext.data.pbadslot\" if \"ortb2Imp.ext.data.pbadslot\" is undefined', function () {
-        const consentConfig = { s2sConfig: CONFIG };
-        config.setConfig(consentConfig);
-        const bidRequest = utils.deepClone(REQUEST);
-        bidRequest.ad_units[0].ortb2Imp = {};
-
-        adapter.callBids(bidRequest, BID_REQUESTS, addBidResponse, done, ajax);
-        const parsedRequestBody = JSON.parse(server.requests[0].requestBody);
-
-        expect(parsedRequestBody.imp).to.be.a('array');
-        expect(parsedRequestBody.imp[0]).to.be.a('object');
-        expect(parsedRequestBody.imp[0]).to.not.have.deep.nested.property('ext.data.pbadslot');
-      });
-
-      it('should not send \"imp.ext.data.pbadslot\" if \"ortb2Imp.ext.data.pbadslot\" is empty string', function () {
-        const consentConfig = { s2sConfig: CONFIG };
-        config.setConfig(consentConfig);
-        const bidRequest = utils.deepClone(REQUEST);
-        bidRequest.ad_units[0].ortb2Imp = {
-          ext: {
-            data: {
-              pbadslot: ''
-            }
-          }
-        };
-
-        adapter.callBids(bidRequest, BID_REQUESTS, addBidResponse, done, ajax);
-        const parsedRequestBody = JSON.parse(server.requests[0].requestBody);
-
-        expect(parsedRequestBody.imp).to.be.a('array');
-        expect(parsedRequestBody.imp[0]).to.be.a('object');
-        expect(parsedRequestBody.imp[0]).to.not.have.deep.nested.property('ext.data.pbadslot');
-      });
-
-      it('should send \"imp.ext.data.pbadslot\" if \"ortb2Imp.ext.data.pbadslot\" value is a non-empty string', function () {
-        const consentConfig = { s2sConfig: CONFIG };
-        config.setConfig(consentConfig);
-        const bidRequest = utils.deepClone(REQUEST);
-        bidRequest.ad_units[0].ortb2Imp = {
-          ext: {
-            data: {
-              pbadslot: '/a/b/c'
-            }
-          }
-        };
-
-        adapter.callBids(bidRequest, BID_REQUESTS, addBidResponse, done, ajax);
-        const parsedRequestBody = JSON.parse(server.requests[0].requestBody);
-
-        expect(parsedRequestBody.imp).to.be.a('array');
-        expect(parsedRequestBody.imp[0]).to.be.a('object');
-        expect(parsedRequestBody.imp[0]).to.have.deep.nested.property('ext.data.pbadslot');
-        expect(parsedRequestBody.imp[0].ext.data.pbadslot).to.equal('/a/b/c');
-      });
-    });
-
     describe('GAM ad unit config', function () {
       it('should not send \"imp.ext.data.adserver.adslot\" if \"ortb2Imp.ext\" is undefined', function () {
         const consentConfig = { s2sConfig: CONFIG };
---FILE---
@@ -505,13 +505,6 @@ describe('sharethrough adapter spec', function () {
           expect(requests[0].data.imp[0].ext.gpid).to.equal('universal-id');
           expect(requests[1].data.imp[0].ext).to.be.empty;
         });
-
-        it('should include gpid when pbadslot is provided without universal id', () => {
-          delete bidRequests[0].ortb2Imp.ext.gpid;
-          const requests = spec.buildRequests(bidRequests, bidderRequest);
-
-          expect(requests[0].data.imp[0].ext.gpid).to.equal('pbadslot-id');
-        });
       });
 
       describe('secure flag', () => {
---FILE---
@@ -1596,9 +1596,8 @@ describe('Smart bid adapter tests', function () {
 
       bidRequests[0].ortb2Imp = {
         ext: {
-          data: {
-            pbadslot: gpid
-          }
+          data: {},
+          gpid
         }
       };
 
---FILE---
@@ -296,9 +296,8 @@ describe('SonobiBidAdapter', function () {
       'bidId': '30b31c1838de1f',
       ortb2Imp: {
         ext: {
-          data: {
-            pbadslot: '/123123/gpt_publisher/adunit-code-1'
-          }
+          data: {},
+          gpid: '/123123/gpt_publisher/adunit-code-1'
         }
       },
       mediaTypes: {
---FILE---
@@ -408,37 +408,17 @@ describe('ssp_genieeBidAdapter', function () {
         expect(String(request[0].data.gpid)).to.have.string(gpid);
       });
 
-      it('should include gpid when ortb2Imp.ext.data.pbadslot exists', function () {
-        const pbadslot = '/123/abc';
+      it('should include gpid when ortb2Imp.ext.gpid exists', function () {
+        const gpid = '/123/abc';
         const bidWithPbadslot = {
           ...BANNER_BID,
           ortb2Imp: {
             ext: {
-              data: {
-                pbadslot: pbadslot
-              }
+              gpid
             }
           }
         };
         const request = spec.buildRequests([bidWithPbadslot]);
-        expect(String(request[0].data.gpid)).to.have.string(pbadslot);
-      });
-
-      it('should prioritize ortb2Imp.ext.gpid over ortb2Imp.ext.data.pbadslot', function () {
-        const gpid = '/123/abc';
-        const pbadslot = '/456/def';
-        const bidWithBoth = {
-          ...BANNER_BID,
-          ortb2Imp: {
-            ext: {
-              gpid: gpid,
-              data: {
-                pbadslot: pbadslot
-              }
-            }
-          }
-        };
-        const request = spec.buildRequests([bidWithBoth]);
         expect(String(request[0].data.gpid)).to.have.string(gpid);
       });
 
@@ -462,19 +442,18 @@ describe('ssp_genieeBidAdapter', function () {
       });
 
       it('should include gpid when ortb2Imp.ext.data.pbadslot exists', function () {
-        const pbadslot = '/123/abc';
+        const gpid = '/123/abc';
         const bidWithPbadslot = {
           ...BANNER_BID,
           ortb2Imp: {
             ext: {
-              data: {
-                pbadslot: pbadslot
-              }
+              data: {},
+              gpid
             }
           }
         };
         const request = spec.buildRequests([bidWithPbadslot]);
-        expect(String(request[0].data.gpid)).to.have.string(pbadslot);
+        expect(String(request[0].data.gpid)).to.have.string(gpid);
       });
 
       it('should prioritize ortb2Imp.ext.gpid over ortb2Imp.ext.data.pbadslot', function () {
---FILE---
@@ -65,9 +65,8 @@ const videoBidReq = [{
   },
   ortb2Imp: {
     ext: {
-      data: {
-        pbadslot: '/1111/pbadslot#728x90'
-      }
+      data: {},
+      gpid: '/1111/pbadslot#728x90'
     }
   },
   mediaTypes: {
---FILE---
@@ -337,7 +337,7 @@ describe('WinrAdapter', function () {
     it('should add gpid to the request', function () {
       let testGpid = '/12345/my-gpt-tag-0';
       let bidRequest = deepClone(bidRequests[0]);
-      bidRequest.ortb2Imp = { ext: { data: { pbadslot: testGpid } } };
+      bidRequest.ortb2Imp = { ext: { data: {}, gpid: testGpid } };
 
       const request = spec.buildRequests([bidRequest]);
       const payload = JSON.parse(request.data);
---FILE---
@@ -388,7 +388,7 @@ describe('YieldmoAdapter', function () {
       it('should add gpid to the banner bid request', function () {
         let bidArray = [mockBannerBid({
           ortb2Imp: {
-            ext: { data: { pbadslot: '/6355419/Travel/Europe/France/Paris' } },
+            ext: { gpid: '/6355419/Travel/Europe/France/Paris' },
           }
         })];
         let placementInfo = buildAndGetPlacementInfo(bidArray);
@@ -636,9 +636,9 @@ describe('YieldmoAdapter', function () {
 
       it('should add gpid to the video request', function () {
         const ortb2Imp = {
-          ext: { data: { pbadslot: '/6355419/Travel/Europe/France/Paris' } },
+          ext: { gpid: '/6355419/Travel/Europe/France/Paris' },
         };
-        expect(buildAndGetData([mockVideoBid({ortb2Imp})]).imp[0].ext.gpid).to.be.equal(ortb2Imp.ext.data.pbadslot);
+        expect(buildAndGetData([mockVideoBid({ortb2Imp})]).imp[0].ext.gpid).to.be.equal(ortb2Imp.ext.gpid);
       });
 
       it('should pass consent in video bid along with eids', () => {
---FILE---
@@ -15,21 +15,21 @@ describe('The ad server manager', function () {
 
   it('should register video support to the proper place on the API', function () {
     function videoSupport() { }
-    registerVideoSupport('dfp', { buildVideoUrl: videoSupport });
+    registerVideoSupport('gam', { buildVideoUrl: videoSupport });
 
     expect(prebid).to.have.property('adServers');
-    expect(prebid.adServers).to.have.property('dfp');
-    expect(prebid.adServers.dfp).to.have.property('buildVideoUrl', videoSupport);
+    expect(prebid.adServers).to.have.property('gam');
+    expect(prebid.adServers.gam).to.have.property('buildVideoUrl', videoSupport);
   });
 
   it('should keep the first function when we try to add a second', function () {
     function videoSupport() { }
-    registerVideoSupport('dfp', { buildVideoUrl: videoSupport });
-    registerVideoSupport('dfp', { buildVideoUrl: function noop() { } });
+    registerVideoSupport('gam', { buildVideoUrl: videoSupport });
+    registerVideoSupport('gam', { buildVideoUrl: function noop() { } });
 
     expect(prebid).to.have.property('adServers');
-    expect(prebid.adServers).to.have.property('dfp');
-    expect(prebid.adServers.dfp).to.have.property('buildVideoUrl', videoSupport);
+    expect(prebid.adServers).to.have.property('gam');
+    expect(prebid.adServers.gam).to.have.property('buildVideoUrl', videoSupport);
   });
 
   it('should support any custom named property in the public API', function () {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes simplifying bid response APIs, and code changes implement exactly that by returning arrays directly instead of objects with bids property.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title clearly states the feature goal and code changes match by simplifying API responses from objects to arrays while maintaining backwards compatibility.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** PR title accurately describes simplifying bid response APIs, and code changes implement this by modifying functions to return arrays directly instead of objects with a bids property, with backwards compatibility maintained.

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
