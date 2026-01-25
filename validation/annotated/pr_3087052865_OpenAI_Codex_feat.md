# PR Annotation: 3087052865

## 📊 PR Metadata

- **PR ID:** 3087052865
- **PR Number:** #13151
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13151

## 📈 Code Change Statistics

- **Files Changed:** 49
  - Source files: 43
  - Test files: 5
  - Doc files: 1
  - Config files: 0
- **Lines:** +808 / -190 (total churn: 998)
- **File types:** .js:48|.md:1

---

## 📝 PR Title

```
Core: implement anchor ad support in prebid
```

## 📄 PR Description (Body)

```
fixes #7321 
```

---

## 📁 Files Changed

src/adRendering.js|src/auction.js|src/secureCreatives.js|test/spec/unit/adRendering_spec.js|test/spec/unit/secureCreatives_spec.js|modules/adotBidAdapter.js|modules/appnexusBidAdapter.js|modules/mediagoBidAdapter.js|modules/medianetBidAdapter.js|modules/mobianRtdProvider.js|modules/mwOpenLinkIdSystem.js|modules/oneKeyIdSystem.js|modules/operaadsBidAdapter.js|modules/paapi.js|modules/pilotxBidAdapter.js|modules/prebidServerBidAdapter/index.js|modules/priceFloors.js|modules/prismaBidAdapter.js|modules/programmaticXBidAdapter.js|modules/programmaticXBidAdapter.md|modules/pubmaticBidAdapter.js|modules/pubmaticRtdProvider.js|modules/pubwiseBidAdapter.js|modules/radsBidAdapter.js|modules/raynRtdProvider.js|modules/relevadRtdProvider.js|modules/sizeMappingV2.js|modules/slimcutBidAdapter.js|modules/sovrnBidAdapter.js|modules/sublimeBidAdapter.js|modules/teadsBidAdapter.js|modules/temedyaBidAdapter.js|modules/theAdxBidAdapter.js|modules/ucfunnelBidAdapter.js|modules/userId/index.js|modules/utiqIdSystem.js|modules/utiqMtpIdSystem.js|modules/viantOrtbBidAdapter.js|modules/vibrantmediaBidAdapter.js|modules/videobyteBidAdapter.js|modules/viewdeosDXBidAdapter.js|modules/viouslyBidAdapter.js|modules/voxBidAdapter.js|modules/welectBidAdapter.js|modules/yieldoneBidAdapter.js|modules/zeotapIdPlusIdSystem.js|test/spec/modules/appnexusBidAdapter_spec.js|test/spec/modules/mediagoBidAdapter_spec.js|test/spec/modules/programmaticXBidAdapter_spec.js

---

## 🔧 Code Patches (Full Diffs)

@@ -127,7 +127,7 @@ function creativeMessageHandler(deps) {
 }
 
 export const getRenderingData = hook('sync', function (bidResponse, options) {
-  const {ad, adUrl, cpm, originalCpm, width, height, instl} = bidResponse
+  const {ad, adUrl, cpm, originalCpm, width, height, instl, anchor} = bidResponse
   const repl = {
     AUCTION_PRICE: originalCpm || cpm,
     CLICKTHROUGH: options?.clickUrl || ''
@@ -137,7 +137,8 @@ export const getRenderingData = hook('sync', function (bidResponse, options) {
     adUrl: replaceMacros(adUrl, repl),
     width,
     height,
-    instl
+    instl,
+    anchor
   };
 })
 
@@ -154,9 +155,9 @@ export const doRender = hook('sync', function({renderFn, resizeFn, bidResponse,
   }
   const data = getRenderingData(bidResponse, options);
   renderFn(Object.assign({adId: bidResponse.adId}, data));
-  const {width, height} = data;
+  const {width, height, anchor} = data;
   if ((width ?? height) != null) {
-    resizeFn(width, height);
+    resizeFn(width, height, anchor);
   }
 });
 
@@ -256,10 +257,17 @@ export function renderAdDirect(doc, adId, options) {
   function fail(reason, message) {
     emitAdRenderFail(Object.assign({id: adId, bid}, {reason, message}));
   }
-  function resizeFn(width, height) {
+  function resizeFn(width, height, anchor) {
     const frame = doc.defaultView?.frameElement;
     if (frame) {
-      if (width) {
+      if (anchor) {
+        if (width) {
+          frame.width = width;
+        }
+        frame.style.width = '100%';
+        frame.style.marginLeft = 'auto';
+        frame.style.marginRight = 'auto';
+      } else if (width) {
         frame.width = width;
         frame.style.width && (frame.style.width = `${width}px`);
       }
---FILE---
@@ -638,6 +638,7 @@ function getPreparedBidForAuction(bid, {index = auctionManager.index} = {}) {
 
   const adUnit = index.getAdUnit(bid);
   bid.instl = adUnit?.ortb2Imp?.instl === 1;
+  bid.anchor = !!adUnit?.anchor;
 
   // a publisher-defined renderer can be used to render bids
   const bidRenderer = index.getBidRequest(bid)?.renderer || adUnit.renderer;
---FILE---
@@ -80,8 +80,8 @@ function getResizer(adId, bidResponse) {
   // in some situations adId !== bidResponse.adId
   // the first is the one that was requested and is tied to the element
   // the second is the one that is being rendered (sometimes different, e.g. in some paapi setups)
-  return function (width, height) {
-    resizeRemoteCreative({...bidResponse, width, height, adId});
+  return function (width, height, anchor = bidResponse.anchor) {
+    resizeRemoteCreative({...bidResponse, width, height, anchor, adId});
   }
 }
 function handleRenderRequest(reply, message, bidResponse) {
@@ -135,7 +135,7 @@ function handleEventRequest(reply, data, adObject) {
   return handleCreativeEvent(data, adObject);
 }
 
-export function resizeRemoteCreative({instl, adId, adUnitCode, width, height}) {
+export function resizeRemoteCreative({instl, anchor, adId, adUnitCode, width, height}) {
   // do not resize interstitials - the creative frame takes the full screen and sizing of the ad should
   // be handled within it.
   if (instl) return;
@@ -148,7 +148,12 @@ export function resizeRemoteCreative({instl, adId, adUnitCode, width, height}) {
     let element = getElementByAdUnit(elmType + ':not([style*="display: none"])');
     if (element) {
       let elementStyle = element.style;
-      elementStyle.width = getDimension(width)
+      if (anchor && elmType === 'div') {
+        elementStyle.width = '100%';
+        elementStyle.textAlign = 'center';
+      } else {
+        elementStyle.width = getDimension(width)
+      }
       elementStyle.height = getDimension(height);
     } else {
       logError(`Unable to locate matching page element for adUnitCode ${adUnitCode}.  Can't resize it to ad's dimensions.  Please review setup.`);
---FILE---
@@ -181,7 +181,7 @@ describe('adRendering', () => {
       it('invokes resizeFn with w/h from rendering data', () => {
         getRenderingDataStub.returns({width: 123, height: 321});
         doRender({renderFn, resizeFn, bidResponse});
-        sinon.assert.calledWith(resizeFn, 123, 321);
+        sinon.assert.calledWith(resizeFn, 123, 321, undefined);
       });
 
       it('does not invoke resizeFn if rendering data has no w/h', () => {
---FILE---
@@ -589,5 +589,23 @@ describe('secureCreatives', () => {
       });
       sinon.assert.notCalled(document.getElementById);
     })
+
+    it('should apply anchor styling', () => {
+      const div = {style: {}};
+      const iframe = {style: {}};
+      document.getElementById.returns({querySelector: sinon.stub()
+        .onFirstCall().returns(div)
+        .onSecondCall().returns(iframe)});
+      resizeRemoteCreative({
+        adId: 'adId',
+        adUnitCode: 'au1',
+        width: 320,
+        height: 50,
+        anchor: true
+      });
+      expect(div.style.textAlign).to.eql('center');
+      expect(div.style.width).to.eql('100%');
+      expect(iframe.style.width).to.eql('320px');
+    })
   })
 });
---FILE---
@@ -70,7 +70,7 @@ import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEME
 /**
  * @typedef {Object} OpenRtbBidResponse
  * @property {string} id - ID of the bid response
- * @property {Array<{bid: Array<OpenRTBBid>}>} seatbid - Array of seat bids, each containing a list of bids
+ * @property {Array<{bid: Array<OpenRtbBid>}>} seatbid - Array of seat bids, each containing a list of bids
  * @property {string} cur - Currency in which bid amounts are expressed
  */
 
---FILE---
@@ -352,25 +352,21 @@ export const spec = {
       }
     }
 
-    if (bidRequests[0].userId) {
+    if (bidRequests[0].userIdAsEids?.length > 0) {
       let eids = [];
-      const processEids = (uids) => {
-        uids.forEach(eid => {
-          if (!eid || !eid.uids || eid.uids.length < 1) { return; }
-          eid.uids.forEach(uid => {
-            let tmp = {'source': eid.source, 'id': uid.id};
-            if (eid.source == 'adserver.org') {
-              tmp.rti_partner = 'TDID';
-            } else if (eid.source == 'uidapi.com') {
-              tmp.rti_partner = 'UID2';
-            }
-            eids.push(tmp);
-          });
+      bidRequests[0].userIdAsEids.forEach(eid => {
+        if (!eid || !eid.uids || eid.uids.length < 1) { return; }
+        eid.uids.forEach(uid => {
+          let tmp = {'source': eid.source, 'id': uid.id};
+          if (eid.source == 'adserver.org') {
+            tmp.rti_partner = 'TDID';
+          } else if (eid.source == 'uidapi.com') {
+            tmp.rti_partner = 'UID2';
+          }
+          eids.push(tmp);
         });
-      }
-      if (bidRequests[0].userIdAsEids) {
-        processEids(bidRequests[0].userIdAsEids);
-      }
+      });
+
       if (eids.length) {
         payload.eids = eids;
       }
---FILE---
@@ -208,14 +208,9 @@ export function getCurrentTimeToUTCString() {
  */
 function getParam(validBidRequests, bidderRequest) {
   const pubcid = utils.deepAccess(validBidRequests[0], 'crumbs.pubcid');
-  const sharedid =
-    utils.deepAccess(validBidRequests[0], 'userId.sharedid.id') ||
-    utils.deepAccess(validBidRequests[0], 'userId.pubcid');
 
   const bidsUserIdAsEids = validBidRequests[0].userIdAsEids;
-  const bidsUserid = validBidRequests[0].userId;
-  const eids = bidsUserIdAsEids || bidsUserid;
-  const ppuid = bidsUserid && bidsUserid.pubProvidedId;
+  const eids = bidsUserIdAsEids;
   const content = utils.deepAccess(bidderRequest, 'ortb2.site.content');
   const cat = utils.deepAccess(bidderRequest, 'ortb2.site.cat');
   reqTimes += 1;
@@ -258,8 +253,6 @@ function getParam(validBidRequests, bidderRequest) {
       ext: {
         eids,
         bidsUserIdAsEids,
-        bidsUserid,
-        ppuid,
         firstPartyData,
         content,
         cat,
@@ -277,7 +270,7 @@ function getParam(validBidRequests, bidderRequest) {
       },
       user: {
         buyeruid: storage.getCookie(COOKIE_KEY_MGUID) || undefined,
-        id: sharedid || pubcid,
+        id: pubcid,
       },
       eids,
       site: {
---FILE---
@@ -526,7 +526,7 @@ export const spec = {
   },
 
   /**
-   * @param {Object} bid
+   * @param {TimedOutBid} timeoutData
    */
   onTimeout: (timeoutData) => {
     try {
@@ -540,7 +540,7 @@ export const spec = {
   },
 
   /**
-   * @param {TimedOutBid} timeoutData
+   * @param {Bid} bid
    */
   onBidWon: (bid) => {
     try {
---FILE---
@@ -36,7 +36,7 @@ import { setKeyValue } from '../libraries/gptUtils/gptUtils.js';
  */
 
 export const MOBIAN_URL = 'https://prebid.outcomes.net/api/prebid/v1/assessment/async';
-
+const MOBIAN_TCF_ID = 1348;
 export const AP_VALUES = 'apValues';
 export const CATEGORIES = 'categories';
 export const EMOTIONS = 'emotions';
@@ -220,7 +220,8 @@ function getBidRequestData(bidReqConfig, callback, rawConfig) {
 export const mobianBrandSafetySubmodule = {
   name: 'mobianBrandSafety',
   init: init,
-  getBidRequestData: getBidRequestData
+  getBidRequestData: getBidRequestData,
+  gvlid: MOBIAN_TCF_ID
 };
 
 submodule('realTimeData', mobianBrandSafetySubmodule);
---FILE---
@@ -14,6 +14,7 @@ import {MODULE_TYPE_UID} from '../src/activities/modules.js';
 /**
  * @typedef {import('../modules/userId/index.js').Submodule} Submodule
  * @typedef {import('../modules/userId/index.js').SubmoduleParams} SubmoduleParams
+ * @typedef {import('../modules/userId/index.js').SubmoduleConfig} SubmoduleConfig
  */
 
 const openLinkID = {
---FILE---
@@ -71,7 +71,6 @@ export const oneKeyIdSubmodule = {
    * performs action to obtain id and return a value in the callback's response argument
    * @function
    * @param {SubmoduleConfig} [config]
-   * @param {(Object|undefined)} cacheIdObj
    * @returns {IdResponse|undefined}
    */
   getId(config) {
---FILE---
@@ -24,6 +24,7 @@ import {convertOrtbRequestToProprietaryNative} from '../src/native.js';
  * @typedef {import('../src/adapters/bidderFactory.js').ServerResponse} ServerResponse
  * @typedef {import('../src/adapters/bidderFactory.js').SyncOptions} SyncOptions
  * @typedef {import('../src/adapters/bidderFactory.js').UserSync} UserSync
+ * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
  */
 const BIDDER_CODE = 'operaads';
 
@@ -287,10 +288,10 @@ function buildOpenRtbBidRequest(bidRequest, bidderRequest) {
 /**
  * Build bid response from openrtb bid response.
  *
- * @param {OpenRtbBid} bid
+ * @param {Object} bid
  * @param {BidRequest} bidRequest
- * @param {OpenRtbResponseBody} responseBody
- * @returns {BidResponse}
+ * @param {Object} responseBody
+ * @returns {Object} bid response
  */
 function buildBidResponse(bid, bidRequest, responseBody) {
   let mediaType = BANNER;
@@ -384,10 +385,10 @@ function buildBidResponse(bid, bidRequest, responseBody) {
 /**
  * Convert OpenRtb native response to bid native object.
  *
- * @param {OpenRtbNativeResponse} nativeResponse
+ * @param {Object} nativeResponse
  * @param {String} currency
  * @param {String} cpm
- * @returns {BidNative} native
+ * @returns {Object} native
  */
 function interpretNativeAd(nativeResponse, currency, cpm) {
   const native = {};
@@ -487,7 +488,6 @@ function interpretNativeAd(nativeResponse, currency, cpm) {
  * Create an imp array
  *
  * @param {Object} bidRequest
- * @param {string} cur
  * @returns {Array}
  */
 function createImp(bidRequest) {
@@ -564,8 +564,8 @@ function createImp(bidRequest) {
 /**
  * Convert bid sizes to size array
  *
- * @param {Size[]|Size[][]} sizes
- * @returns {Size[][]}
+ * @param {number[]|number[][]} sizes
+ * @returns {number[][]}
  */
 function canonicalizeSizesArray(sizes) {
   if (sizes.length === 2 && !isArray(sizes[0])) {
@@ -578,7 +578,7 @@ function canonicalizeSizesArray(sizes) {
  * Create Assets Object for Native request
  *
  * @param {Object} params
- * @returns {Asset[]}
+ * @returns {Object[]}
  */
 function createNativeAssets(params) {
   const assets = [];
@@ -650,7 +650,7 @@ function createNativeAssets(params) {
  *
  * @param {Object} image
  * @param {Number} type
- * @returns {NativeImage}
+ * @returns {Object}
  */
 function mapNativeImage(image, type) {
   const img = { type: type };
@@ -704,8 +704,10 @@ function getUserId(bidRequest) {
  * Get bid floor price
  *
  * @param {BidRequest} bid
- * @param {Params} params
- * @returns {Floor} floor price
+ * @param {Object} params
+ * @param {string} params.mediaType
+ * @param {*} params.size
+ * @returns {Object} floor price
  */
 function getBidFloor(bid, {mediaType = '*', size = '*'}) {
   if (isFn(bid.getFloor)) {
---FILE---
@@ -375,9 +375,10 @@ export function partitionBuyersByBidder(igbRequests) {
 /**
  * Expand PAAPI api filters into a map from ad unit code to auctionId.
  *
- * @param {string} [auctionId] when specified, the result will have this as the value for each entry.
+ * @param {Object} [options]
+ * @param {string} [options.auctionId] when specified, the result will have this as the value for each entry.
  *   when not specified, each ad unit will map to the latest auction that involved that ad unit.
- * @param {string} [adUnitCode] when specified, the result will contain only one entry (for this ad unit) or be empty (if this ad
+ * @param {string} [options.adUnitCode] when specified, the result will contain only one entry (for this ad unit) or be empty (if this ad
  * unit was never involved in an auction).
  * when not specified, the result will contain an entry for every ad unit that was involved in any auction.
  * @return {{[adUnitCode: string]: string}}
---FILE---
@@ -45,10 +45,11 @@ export const spec = {
   /**

    * Make a server request from the list of BidRequests.

    *

-   * @param {validBidRequests} - an array of bids

-   * @return ServerRequest Info describing the request to the server.

-   */

-  buildRequests: function (validBidRequests, bidderRequest) {

+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
+   */
+  buildRequests: function (validBidRequests, bidderRequest) {
     let payloadItems = {};

     validBidRequests.forEach(bidRequest => {

       let sizes = [];

---FILE---
@@ -326,7 +326,7 @@ function doPreBidderSync(type, url, bidder, done, s2sConfig) {
  * @param {string} url the url to sync
  * @param {string} bidder name of bidder doing sync for
  * @param {function} done an exit callback; to signify this pixel has either: finished rendering or something went wrong
- * @param {number} timeout: maximum time to wait for rendering in milliseconds
+ * @param {number} timeout maximum time to wait for rendering in milliseconds
  */
 function doBidderSync(type, url, bidder, done, timeout) {
   if (!url) {
---FILE---
@@ -634,7 +634,7 @@ function handleFetchError(status) {
 
 /**
  * This function handles sending and receiving the AJAX call for a floors fetch
- * @param {object} floorsConfig the floors config coming from setConfig
+ * @param {object} floorEndpoint the floors config coming from setConfig
  */
 export function generateAndHandleFetch(floorEndpoint) {
   // if a fetch url is defined and one is not already occuring, fire it!
---FILE---
@@ -38,8 +38,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function(validBidRequests, bidderRequest) {
     const adUnits = [];
---FILE---
@@ -0,0 +1,21 @@
+import { registerBidder } from '../src/adapters/bidderFactory.js';
+import { BANNER, NATIVE, VIDEO } from '../src/mediaTypes.js';
+import { isBidRequestValid, buildRequests, interpretResponse, getUserSyncs } from '../libraries/teqblazeUtils/bidderUtils.js';
+
+const BIDDER_CODE = 'programmaticX';
+const GVLID = 1344;
+const AD_URL = 'https://us-east.progrtb.com/pbjs';
+const SYNC_URL = 'https://sync.progrtb.com';
+
+export const spec = {
+  code: BIDDER_CODE,
+  gvlid: GVLID,
+  supportedMediaTypes: [BANNER, VIDEO, NATIVE],
+
+  isBidRequestValid: isBidRequestValid(),
+  buildRequests: buildRequests(AD_URL),
+  interpretResponse,
+  getUserSyncs: getUserSyncs(SYNC_URL)
+};
+
+registerBidder(spec);
---FILE---
@@ -0,0 +1,79 @@
+# Overview
+
+```
+Module Name: ProgrammaticX Bidder Adapter
+Module Type: ProgrammaticX Bidder Adapter
+Maintainer: pxteam@programmaticx.ai
+```
+
+# Description
+
+Connects to ProgrammaticX Bidder exchange for bids.
+ProgrammaticX Bidder bid adapter supports Banner, Video (instream and outstream) and Native.
+
+# Test Parameters
+```
+    var adUnits = [
+                // Will return static test banner
+                {
+                    code: 'adunit1',
+                    mediaTypes: {
+                        banner: {
+                            sizes: [ [300, 250], [320, 50] ],
+                        }
+                    },
+                    bids: [
+                        {
+                            bidder: 'programmaticX',
+                            params: {
+                                placementId: 'testBanner',
+                            }
+                        }
+                    ]
+                },
+                {
+                    code: 'addunit2',
+                    mediaTypes: {
+                        video: {
+                            playerSize: [ [640, 480] ],
+                            context: 'instream',
+                            minduration: 5,
+                            maxduration: 60,
+                        }
+                    },
+                    bids: [
+                        {
+                            bidder: 'programmaticX',
+                            params: {
+                                placementId: 'testVideo',
+                            }
+                        }
+                    ]
+                },
+                {
+                    code: 'addunit3',
+                    mediaTypes: {
+                        native: {
+                            title: {
+                                required: true
+                            },
+                            body: {
+                                required: true
+                            },
+                            icon: {
+                                required: true,
+                                size: [64, 64]
+                            }
+                        }
+                    },
+                    bids: [
+                        {
+                            bidder: 'programmaticX',
+                            params: {
+                                placementId: 'testNative',
+                            }
+                        }
+                    ]
+                }
+            ];
+```
---FILE---
@@ -688,8 +688,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: (validBidRequests, bidderRequest) => {
     const { page, ref } = bidderRequest?.refererInfo || {};
---FILE---
@@ -233,8 +233,6 @@ const init = (config, _userConsent) => {
 /**
  * @param {Object} reqBidsConfigObj
  * @param {function} callback
- * @param {Object} config
- * @param {Object} userConsent
  */
 const getBidRequestData = (reqBidsConfigObj, callback) => {
     configMergedPromise.then(() => {
---FILE---
@@ -181,8 +181,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function (validBidRequests, bidderRequest) {
     validBidRequests = convertOrtbRequestToProprietaryNative(validBidRequests);
@@ -290,7 +291,8 @@ export const spec = {
   /**
    * Unpack the response from the server into a list of bids.
    *
-   * @param {ServerResponse} serverResponse A successful response from the server.
+   * @param {ServerResponse} response A successful response from the server.
+   * @param {Object} request
    * @return {Bid[]} An array of bids which were nested inside the server.
    */
   interpretResponse: function (response, request) {
@@ -947,9 +949,9 @@ function _getEndpointURL(bid) {
 /**
  *
  * @param {object} key
- * @param {object}} value
+ * @param {object} value
  * @param {object} datatype
- * @returns
+ * @returns {*}
  */
 function _checkParamDataType(key, value, datatype) {
   var errMsg = 'Ignoring param key: ' + key + ', expects ' + datatype + ', found ' + typeof value;
---FILE---
@@ -254,8 +254,8 @@ function getBannerSizes(bid) {
 
 /**
  * Parse size
- * @param sizes
- * @returns {width: number, h: height}
+ * @param {string} size
+ * @returns {{width: number, height: number}}
  */
 function parseSize(size) {
   let sizeObj = {}
---FILE---
@@ -50,7 +50,7 @@ function init(moduleConfig, userConsent) {
 /**
  * Create and return ORTB2 object with segtax and segments
  * @param {number} segtax
- * @param {Array} segmentIds
+ * @param {Array} segment
  * @param {number} maxTier
  * @return {Array}
  */
@@ -106,7 +106,7 @@ export function generatePersonaOrtbDataObject(segtax, personaIds) {
 
 /**
  * Generates checksum
- * @param {string} url
+ * @param {string} stringValue
  * @returns {string}
  */
 export function generateChecksum(stringValue) {
---FILE---
@@ -31,10 +31,10 @@ export let serverData = {}; // Tracks data returned from Relevad RTD server
 /**
  * Provides contextual IAB categories and segments to the bidders.
  *
- * @param      {<type>}    reqBidsConfigObj  Bids request configuration
- * @param      {Function}  onDone            Ajax callbacek
- * @param      {<type>}    moduleConfig      Rtd module configuration
- * @param      {<type>}    userConsent       user GDPR consent
+ * @param      {Object}    reqBidsConfigObj  Bids request configuration
+ * @param      {Function}  onDone            Ajax callback
+ * @param      {Object}    moduleConfig      Rtd module configuration
+ * @param      {Object}    userConsent       user GDPR consent
  */
 export function getBidRequestData(reqBidsConfigObj, onDone, moduleConfig, userConsent) {
   moduleConfig.params = moduleConfig.params || {};
@@ -81,8 +81,8 @@ export function getBidRequestData(reqBidsConfigObj, onDone, moduleConfig, userCo
 /**
  * Sets global ORTB user and site data
  *
- * @param      {dictionary}  ortb2     The gloabl ORTB structure
- * @param      {dictionary}  rtdData   Rtd segments and categories
+ * @param      {Object}  ortb2     The global ORTB structure
+ * @param      {Object}  rtdData   Rtd segments and categories
  */
 export function setGlobalOrtb2(ortb2, rtdData) {
   try {
@@ -96,9 +96,9 @@ export function setGlobalOrtb2(ortb2, rtdData) {
 /**
  * Compose ORTB2 data fragment from RTD data
  *
- * @param  {dictionary}  rtdData RTD segments and categories
+ * @param  {Object}  rtdData RTD segments and categories
  * @param  {string}      prefix  Site path prefix
- * @return {dictionary} ORTB2 fragment ready to be merged into global or bidder ORTB
+ * @return {Object} ORTB2 fragment ready to be merged into global or bidder ORTB
  */
 function composeOrtb2Data(rtdData, prefix) {
   const segments = rtdData.segments;
@@ -127,9 +127,9 @@ function composeOrtb2Data(rtdData, prefix) {
 /**
  * Sets ORTB user and site data for a given bidder
  *
- * @param      {dictionary}  bidderOrtbFragment  The bidder ORTB fragment
- * @param      {object}  bidder     The bidder name
- * @param      {object}  rtdData    RTD categories and segments
+ * @param      {Object}  bidderOrtbFragment  The bidder ORTB fragment
+ * @param      {Object}  bidder     The bidder name
+ * @param      {Object}  rtdData    RTD categories and segments
  */
 function setBidderSiteAndContent(bidderOrtbFragment, bidder, rtdData) {
   try {
@@ -150,9 +150,9 @@ function setBidderSiteAndContent(bidderOrtbFragment, bidder, rtdData) {
 /**
  * Filters dictionary entries
  *
- * @param      {array of {key:value}}   dict A dictionary with numeric values
+ * @param      {Object}   dict A dictionary with numeric values
  * @param      {string}  minscore       The minimum value
- * @return     {array[names]} Array of category names with scores greater or equal to minscore
+ * @return     {Array<string>} Array of category names with scores greater or equal to minscore
  */
 function filterByScore(dict, minscore) {
   if (dict && !isEmpty(dict)) {
@@ -206,9 +206,9 @@ function getFiltered(data, minscore) {
 /**
  * Adds Rtd data to global ORTB structure and bidder requests
  *
- * @param      {<type>}  reqBids       The bid requests list
- * @param      {<type>}  data          The Rtd data
- * @param      {<type>}  moduleConfig  The Rtd module configuration
+ * @param      {Object}  reqBids       The bid requests list
+ * @param      {Object}  data          The Rtd data
+ * @param      {Object}  moduleConfig  The Rtd module configuration
  */
 export function addRtdData(reqBids, data, moduleConfig) {
   moduleConfig = moduleConfig || {};
---FILE---
@@ -18,6 +18,10 @@ import {includes} from '../src/polyfill.js';
 import {getHook} from '../src/hook.js';
 import {adUnitSetupChecks} from '../src/prebid.js';
 
+/**
+ * @typedef {import('../src/adapters/bidderFactory.js').AdUnit} AdUnit
+ */
+
 // Allows for stubbing of these functions while writing unit tests.
 export const internal = {
   checkBidderSizeConfigFormat,
@@ -61,8 +65,8 @@ export function isUsingNewSizeMapping(adUnits) {
   This hooked function executes before the function 'checkAdUnitSetup', that is defined in /src/prebid.js. It's necessary to run this funtion before
   because it applies a series of checks in order to determine the correctness of the 'sizeConfig' array, which, the original 'checkAdUnitSetup' function
   does not recognize.
-  @params {Array<AdUnits>} adUnits
-  @returns {Array<AdUnits>} validateAdUnits - Unrecognized properties are deleted.
+  @param {AdUnit[]} adUnits
+  @returns {AdUnit[]} validateAdUnits - Unrecognized properties are deleted.
  */
 export function checkAdUnitSetupHook(adUnits) {
   const validateSizeConfig = function (mediaType, sizeConfig, adUnitCode) {
@@ -272,7 +276,7 @@ getHook('setupAdUnitMediaTypes').before(function (fn, adUnits, labels) {
 
 /**
  * Given an Ad Unit or a Bid as an input, returns a boolean telling if the Ad Unit/ Bid is active based on label checks
- * @param {Object<BidOrAdUnit>} bidOrAdUnit - Either the Ad Unit object or the Bid object
+ * @param {Object} bidOrAdUnit - Either the Ad Unit object or the Bid object
  * @param {Array<string>} activeLabels - List of active labels passed as an argument to pbjs.requestBids function
  * @param {string} adUnitCode - Unique string identifier for an Ad Unit.
  * @param {number} adUnitInstance - Instance count of an 'Identical' ad unit.
@@ -314,8 +318,8 @@ export function isLabelActivated(bidOrAdUnit, activeLabels, adUnitCode, adUnitIn
 /**
  * Processes the MediaTypes object and calculates the active size buckets for each Media Type. Uses `window.innerWidth` and `window.innerHeight`
  * to calculate the width and height of the active Viewport.
- * @param {MediaTypes} mediaTypes Contains information about supported media types for an Ad Unit and size information for each of those types
- * @returns {FilteredMediaTypes} Filtered mediaTypes object with relevant media types filtered by size buckets based on activeViewPort size
+ * @param {Object} mediaTypes Contains information about supported media types for an Ad Unit and size information for each of those types
+ * @returns {Object} Filtered mediaTypes object with relevant media types filtered by size buckets based on activeViewPort size
  */
 export function getFilteredMediaTypes(mediaTypes) {
   let
@@ -388,7 +392,7 @@ export function getFilteredMediaTypes(mediaTypes) {
  * In case of a Video media type, it checks the playerSize property. If found empty, returns false, else returns true.
  * In case of a Native media type, it checks the active property. If found false, returns false, if found true, returns true.
  * @param {string} mediaType It can be 'banner', 'native' or 'video'
- * @param {Object<SizeConfig>} sizeConfig Represents the sizeConfig object which is active based on the current viewport size
+ * @param {Object} sizeConfig Represents the sizeConfig object which is active based on the current viewport size
  * @returns {boolean} Represents if the size config is active or not
  */
 export function isSizeConfigActivated(mediaType, sizeConfig) {
@@ -409,7 +413,7 @@ export function isSizeConfigActivated(mediaType, sizeConfig) {
 
 /**
  * Returns the active size bucket for a given media type
- * @param {Array<SizeConfig>} sizeConfig SizeConfig defines the characteristics of an Ad Unit categorised into multiple size buckets per media type
+ * @param {Array<Object>} sizeConfig SizeConfig defines the characteristics of an Ad Unit categorised into multiple size buckets per media type
  * @param {Array} activeViewport Viewport size of the browser in the form [w, h] (w -> width, h -> height)
  * Calculated at the time of making call to pbjs.requestBids function
  * @returns {Array} The active size bucket matching the activeViewPort, for example: [750, 0]
---FILE---
@@ -35,8 +35,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function(validBidRequests, bidderRequest) {
     const bids = validBidRequests.map(buildRequestObject);
---FILE---
@@ -215,8 +215,8 @@ export const spec = {
 
   /**
    * Format Sovrn responses as Prebid bid responses
-   * @param {id, seatbid, ext} sovrnResponse A successful response from Sovrn.
-   * @return An array of formatted bids (+ fledgeAuctionConfigs if available)
+   * @param {*} param0 A successful response from Sovrn.
+   * @return {Array} An array of formatted bids (+ fledgeAuctionConfigs if available)
    */
   interpretResponse: function({ body: {id, seatbid, ext} }) {
     if (!id || !seatbid || !Array.isArray(seatbid)) return []
---FILE---
@@ -284,7 +284,7 @@ function onBidWon(bid) {
 
 /**
  * Send debug when we timeout
- * @param {Array[{}]} timeoutData
+ * @param {Array<Object>} timeoutData
  */
 function onTimeout(timeoutData) {
   log('Timeout from adapter', timeoutData);
---FILE---
@@ -51,8 +51,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function(validBidRequests, bidderRequest) {
     const bids = validBidRequests.map(buildRequestObject);
---FILE---
@@ -31,8 +31,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function (validBidRequests, bidderRequest) {
     // convert Native ORTB definition to old-style prebid native definition
---FILE---
@@ -148,8 +148,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function (validBidRequests, bidderRequest) {
     // convert Native ORTB definition to old-style prebid native definition
---FILE---
@@ -48,7 +48,7 @@ export const spec = {
   },
 
   /**
-   * @param {BidRequest[]} bidRequests
+   * @param {BidRequest[]} bids
    * @param {*} bidderRequest
    * @return {ServerRequest}
    */
@@ -68,7 +68,8 @@ export const spec = {
 
   /**
    * Format ucfunnel responses as Prebid bid responses
-   * @param {ucfunnelResponseObj} ucfunnelResponse A successful response from ucfunnel.
+   * @param {Object} ucfunnelResponseObj A successful response from ucfunnel.
+   * @param {Object} request
    * @return {Bid[]} An array of formatted bids.
    */
   interpretResponse: function (ucfunnelResponseObj, request) {
---FILE---
@@ -36,7 +36,7 @@
  * @param {SubmoduleConfig} config
  * @param {ConsentData|undefined} consentData
  * @param {Object} storedId - existing id, if any
- * @returns {IdResponse|function(callback:function)} A response object that contains id and/or callback.
+ * @returns {IdResponse|function} A response object that contains id and/or callback.
  */
 
 /**
@@ -82,7 +82,7 @@
  * @property {(string|undefined)} pid - placement id url param value
  * @property {(string|undefined)} publisherId - the unique identifier of the publisher in question
  * @property {(string|undefined)} ajaxTimeout - the number of milliseconds a resolution request can take before automatically being terminated
- * @property {(array|undefined)} identifiersToResolve - the identifiers from either ls|cookie to be attached to the getId query
+ * @property {(Array|undefined)} identifiersToResolve - the identifiers from either ls|cookie to be attached to the getId query
  * @property {(LiveIntentCollectConfig|undefined)} liCollectConfig - the config for LiveIntent's collect requests
  * @property {(string|undefined)} pd - publisher provided data for reconciling ID5 IDs
  * @property {(string|undefined)} emailHash - if provided, the hashed email address of a user
@@ -856,8 +856,8 @@ function retryOnCancel(initParams) {
  * return a promise that resolves to the same value as `getUserIds()` when the refresh is complete.
  * If a refresh is already in progress, it will be canceled (rejecting promises returned by previous calls to `refreshUserIds`).
  *
- * @param submoduleNames? submodules to refresh. If omitted, refresh all submodules.
- * @param callback? called when the refresh is complete
+ * @param {string[]} [submoduleNames] submodules to refresh. If omitted, refresh all submodules.
+ * @param {Function} [callback] called when the refresh is complete
  */
 function refreshUserIds({submoduleNames} = {}, callback) {
   return retryOnCancel({refresh: true, submoduleNames})
---FILE---
@@ -9,6 +9,10 @@ import { submodule } from '../src/hook.js';
 import { getStorageManager } from '../src/storageManager.js';
 import { MODULE_TYPE_UID } from '../src/activities/modules.js';
 
+/**
+ * @typedef {import('../modules/userId/index.js').Submodule} Submodule
+ */
+
 const MODULE_NAME = 'utiqId';
 const LOG_PREFIX = 'Utiq module';
 
@@ -19,7 +23,6 @@ export const storage = getStorageManager({
 
 /**
  * Get the "atid" from html5 local storage to make it available to the UserId module.
- * @param config
  * @returns {{utiq: (*|string)}}
  */
 function getUtiqFromStorage() {
@@ -87,7 +90,7 @@ export const utiqIdSubmodule = {
   /**
    * Get the id from helper function and initiate a new user sync.
    * @param config
-   * @returns {{callback: result}|{id: {utiq: string}}}
+   * @returns {{callback: Function}|{id: {utiq: string}}}
    */
   getId: function (config) {
     const data = getUtiqFromStorage();
---FILE---
@@ -9,6 +9,10 @@ import { submodule } from '../src/hook.js';
 import { getStorageManager } from '../src/storageManager.js';
 import { MODULE_TYPE_UID } from '../src/activities/modules.js';
 
+/**
+ * @typedef {import('../modules/userId/index.js').Submodule} Submodule
+ */
+
 const MODULE_NAME = 'utiqMtpId';
 const LOG_PREFIX = 'Utiq MTP module';
 
@@ -19,7 +23,6 @@ export const storage = getStorageManager({
 
 /**
  * Get the "mtid" from html5 local storage to make it available to the UserId module.
- * @param config
  * @returns {{utiqMtp: (*|string)}}
  */
 function getUtiqFromStorage() {
@@ -74,7 +77,7 @@ export const utiqMtpIdSubmodule = {
   /**
    * Get the id from helper function and initiate a new user sync.
    * @param config
-   * @returns {{callback: result}|{id: {utiqMtp: string}}}
+   * @returns {{callback: Function}|{id: {utiqMtp: string}}}
    */
   getId: function (config) {
     const data = getUtiqFromStorage();
---FILE---
@@ -4,6 +4,10 @@ import * as utils from '../src/utils.js';
 import {ortbConverter} from '../libraries/ortbConverter/converter.js'
 import {deepAccess, getBidIdParameter, logError} from '../src/utils.js';
 
+/**
+ * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
+ */
+
 const BIDDER_CODE = 'viant';
 const ENDPOINT = 'https://bidders-us.adelphic.net/d/rtb/v25/prebid/bidder'
 const ADAPTER_VERSION = '2.0.0';
---FILE---
@@ -17,6 +17,7 @@ import {OUTSTREAM} from '../src/video.js';
  * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
  * @typedef {import('../src/adapters/bidderFactory.js').ServerResponse} ServerResponse
  * @typedef {import('../src/adapters/bidderFactory.js').BidderSpec} BidderSpec
+ * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
  */
 
 const BIDDER_CODE = 'vibrantmedia';
---FILE---
@@ -87,7 +87,6 @@ export const spec = {
    * Unpack the response from the server into a list of bids.
    *
    * @param {ServerResponse} serverResponse A successful response from the server.
-   * @param bidRequest
    * @return {Bid[]} An array of bids which were nested inside the server.
    */
   interpretResponse: function (serverResponse) {
---FILE---
@@ -9,6 +9,11 @@ import {
   supportedMediaTypes
 } from '../libraries/adtelligentUtils/adtelligentUtils.js';
 
+/**
+ * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
+ * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
+ */
+
 const URL = 'https://ghb.sync.viewdeos.com/auction/';
 const OUTSTREAM_SRC = 'https://player.sync.viewdeos.com/outstream-unit/2.01/outstream.min.js';
 const BIDDER_CODE = 'viewdeosDX';
@@ -41,8 +46,8 @@ export const spec = {
 
   /**
    * Unpack the response from the server into a list of bids
-   * @param serverResponse
-   * @param bidderRequest
+   * @param {Object} serverResponse
+   * @param {BidderRequest} bidderRequest
    * @return {Bid[]} An array of bids which were nested inside the server
    */
   interpretResponse: function (serverResponse, {bidderRequest}) {
---FILE---
@@ -4,6 +4,10 @@ import { config } from '../src/config.js';
 import { BANNER, VIDEO } from '../src/mediaTypes.js';
 import {find} from '../src/polyfill.js';
 
+/**
+ * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
+ */
+
 const BIDDER_CODE = 'viously';
 const GVLID = 1028;
 const CURRENCY = 'EUR';
---FILE---
@@ -208,8 +208,9 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @param {Object} bidderRequest
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests(validBidRequests, bidderRequest) {
     const payload = {
---FILE---
@@ -33,8 +33,8 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} - an array of bids
-   * @return ServerRequest Info describing the request to the server.
+   * @param {BidRequest[]} validBidRequests - an array of bids
+   * @return {Object} Info describing the request to the server.
    */
   buildRequests: function (validBidRequests) {
     return validBidRequests.map((bidRequest) => {
---FILE---
@@ -25,7 +25,7 @@ const VIEWABLE_PERCENTAGE_URL = 'https://img.ak.impact-ad.jp/ic/pone/ivt/firstvi
 
 const DEFAULT_VIDEO_SIZE = {w: 640, h: 360};
 
-/** @type BidderSpec */
+/** @type {BidderSpec} */
 export const spec = {
   code: BIDDER_CODE,
   aliases: ['y1'],
@@ -135,7 +135,7 @@ export const spec = {
   /**
    * Unpack the response from the server into a list of bids.
    * @param {ServerResponse} serverResponse - A successful response from the server.
-   * @param {BidRequest} bidRequests
+   * @param {BidRequest} bidRequest
    * @returns {Bid[]} - An array of bids which were nested inside the server.
    */
   interpretResponse: function(serverResponse, bidRequest) {
@@ -349,7 +349,7 @@ function getVideoSize(bidRequest, enabledOldFormat = true, enabled1x1 = true) {
 
 /**
  * Create render for outstream video.
- * @param {Object} serverResponse.body -
+ * @param {Object} response -
  * @returns {Renderer} - Prebid Renderer object
  */
 function newRenderer(response) {
@@ -380,7 +380,7 @@ function outstreamRender(bid) {
 
 /**
  * Create render for cmer outstream video.
- * @param {Object} serverResponse.body -
+ * @param {Object} response -
  * @returns {Renderer} - Prebid Renderer object
  */
 function newCmerRenderer(response) {
---FILE---
@@ -59,7 +59,6 @@ export const zeotapIdPlusSubmodule = {
   /**
    * performs action to obtain id and return a value in the callback's response argument
    * @function
-   * @param {SubmoduleConfig} config
    * @return {{id: string | undefined} | undefined}
    */
   getId() {
---FILE---
@@ -1632,30 +1632,6 @@ describe('AppNexusAdapter', function () {
 
     it('should populate eids when supported userIds are available', function () {
       const bidRequest = Object.assign({}, bidRequests[0], {
-        userId: {
-          tdid: 'sample-userid',
-          uid2: { id: 'sample-uid2-value' },
-          criteoId: 'sample-criteo-userid',
-          netId: 'sample-netId-userid',
-          idl_env: 'sample-idl-userid',
-          pubProvidedId: [{
-            source: 'puburl.com',
-            uids: [{
-              id: 'pubid1',
-              atype: 1,
-              ext: {
-                stype: 'ppuid'
-              }
-            }]
-          }, {
-            source: 'puburl2.com',
-            uids: [{
-              id: 'pubid2'
-            }, {
-              id: 'pubid2-123'
-            }]
-          }]
-        },
         userIdAsEids: [{
           source: 'adserver.org',
           uids: [{ id: 'sample-userid' }]
---FILE---
@@ -90,38 +90,6 @@ describe('mediago:BidAdapterTests', function () {
         }
       }
     },
-    userId: {
-      tdid: 'sample-userid',
-      uid2: { id: 'sample-uid2-value' },
-      criteoId: 'sample-criteo-userid',
-      netId: 'sample-netId-userid',
-      idl_env: 'sample-idl-userid',
-      pubProvidedId: [
-        {
-          source: 'puburl.com',
-          uids: [
-            {
-              id: 'pubid2',
-              atype: 1,
-              ext: {
-                stype: 'ppuid'
-              }
-            }
-          ]
-        },
-        {
-          source: 'puburl2.com',
-          uids: [
-            {
-              id: 'pubid2'
-            },
-            {
-              id: 'pubid2-123'
-            }
-          ]
-        }
-      ]
-    },
     userIdAsEids: [
       {
         source: 'adserver.org',
---FILE---
@@ -0,0 +1,518 @@
+import { expect } from 'chai';
+import { spec } from '../../../modules/programmaticXBidAdapter.js';
+import { BANNER, VIDEO, NATIVE } from '../../../src/mediaTypes.js';
+import { getUniqueIdentifierStr } from '../../../src/utils.js';
+
+const bidder = 'programmaticX';
+
+describe('ProgrammaticXBidAdapter', function () {
+  const userIdAsEids = [{
+    source: 'test.org',
+    uids: [{
+      id: '01**********',
+      atype: 1,
+      ext: {
+        third: '01***********'
+      }
+    }]
+  }];
+  const bids = [
+    {
+      bidId: getUniqueIdentifierStr(),
+      bidder: bidder,
+      mediaTypes: {
+        [BANNER]: {
+          sizes: [[300, 250]]
+        }
+      },
+      params: {
+        placementId: 'testBanner'
+      },
+      userIdAsEids
+    },
+    {
+      bidId: getUniqueIdentifierStr(),
+      bidder: bidder,
+      mediaTypes: {
+        [VIDEO]: {
+          playerSize: [[300, 300]],
+          minduration: 5,
+          maxduration: 60
+        }
+      },
+      params: {
+        placementId: 'testVideo'
+      },
+      userIdAsEids
+    },
+    {
+      bidId: getUniqueIdentifierStr(),
+      bidder: bidder,
+      mediaTypes: {
+        [NATIVE]: {
+          native: {
+            title: {
+              required: true
+            },
+            body: {
+              required: true
+            },
+            icon: {
+              required: true,
+              size: [64, 64]
+            }
+          }
+        }
+      },
+      params: {
+        placementId: 'testNative'
+      },
+      userIdAsEids
+    }
+  ];
+
+  const invalidBid = {
+    bidId: getUniqueIdentifierStr(),
+    bidder: bidder,
+    mediaTypes: {
+      [BANNER]: {
+        sizes: [[300, 250]]
+      }
+    },
+    params: {
+
+    }
+  }
+
+  const bidderRequest = {
+    uspConsent: '1---',
+    gdprConsent: {
+      consentString: 'COvFyGBOvFyGBAbAAAENAPCAAOAAAAAAAAAAAEEUACCKAAA.IFoEUQQgAIQwgIwQABAEAAAAOIAACAIAAAAQAIAgEAACEAAAAAgAQBAAAAAAAGBAAgAAAAAAAFAAECAAAgAAQARAEQAAAAAJAAIAAgAAAYQEAAAQmAgBC3ZAYzUw',
+      vendorData: {}
+    },
+    refererInfo: {
+      referer: 'https://test.com',
+      page: 'https://test.com'
+    },
+    ortb2: {
+      device: {
+        w: 1512,
+        h: 982,
+        language: 'en-UK'
+      }
+    },
+    timeout: 500
+  };
+
+  describe('isBidRequestValid', function () {
+    it('Should return true if there are bidId, params and key parameters present', function () {
+      expect(spec.isBidRequestValid(bids[0])).to.be.true;
+    });
+    it('Should return false if at least one of parameters is not present', function () {
+      expect(spec.isBidRequestValid(invalidBid)).to.be.false;
+    });
+  });
+
+  describe('buildRequests', function () {
+    let serverRequest = spec.buildRequests(bids, bidderRequest);
+
+    it('Creates a ServerRequest object with method, URL and data', function () {
+      expect(serverRequest).to.exist;
+      expect(serverRequest.method).to.exist;
+      expect(serverRequest.url).to.exist;
+      expect(serverRequest.data).to.exist;
+    });
+
+    it('Returns POST method', function () {
+      expect(serverRequest.method).to.equal('POST');
+    });
+
+    it('Returns valid URL', function () {
+      expect(serverRequest.url).to.equal('https://us-east.progrtb.com/pbjs');
+    });
+
+    it('Returns general data valid', function () {
+      let data = serverRequest.data;
+      expect(data).to.be.an('object');
+      expect(data).to.have.all.keys('deviceWidth',
+        'deviceHeight',
+        'device',
+        'language',
+        'secure',
+        'host',
+        'page',
+        'placements',
+        'coppa',
+        'ccpa',
+        'gdpr',
+        'tmax',
+        'bcat',
+        'badv',
+        'bapp',
+        'battr'
+      );
+      expect(data.deviceWidth).to.be.a('number');
+      expect(data.deviceHeight).to.be.a('number');
+      expect(data.language).to.be.a('string');
+      expect(data.secure).to.be.within(0, 1);
+      expect(data.host).to.be.a('string');
+      expect(data.page).to.be.a('string');
+      expect(data.coppa).to.be.a('number');
+      expect(data.gdpr).to.be.a('object');
+      expect(data.ccpa).to.be.a('string');
+      expect(data.tmax).to.be.a('number');
+      expect(data.placements).to.have.lengthOf(3);
+    });
+
+    it('Returns valid placements', function () {
+      const { placements } = serverRequest.data;
+      for (let i = 0, len = placements.length; i < len; i++) {
+        const placement = placements[i];
+        expect(placement.placementId).to.be.oneOf(['testBanner', 'testVideo', 'testNative']);
+        expect(placement.adFormat).to.be.oneOf([BANNER, VIDEO, NATIVE]);
+        expect(placement.bidId).to.be.a('string');
+        expect(placement.schain).to.be.an('object');
+        expect(placement.bidfloor).to.exist.and.to.equal(0);
+        expect(placement.type).to.exist.and.to.equal('publisher');
+        expect(placement.eids).to.exist.and.to.be.deep.equal(userIdAsEids);
+
+        if (placement.adFormat === BANNER) {
+          expect(placement.sizes).to.be.an('array');
+        }
+        switch (placement.adFormat) {
+          case BANNER:
+            expect(placement.sizes).to.be.an('array');
+            break;
+          case VIDEO:
+            expect(placement.playerSize).to.be.an('array');
+            expect(placement.minduration).to.be.an('number');
+            expect(placement.maxduration).to.be.an('number');
+            break;
+          case NATIVE:
+            expect(placement.native).to.be.an('object');
+            break;
+        }
+      }
+    });
+
+    it('Returns valid endpoints', function () {
+      const bids = [
+        {
+          bidId: getUniqueIdentifierStr(),
+          bidder: bidder,
+          mediaTypes: {
+            [BANNER]: {
+              sizes: [[300, 250]]
+            }
+          },
+          params: {
+            endpointId: 'testBanner',
+          },
+          userIdAsEids
+        }
+      ];
+
+      let serverRequest = spec.buildRequests(bids, bidderRequest);
+
+      const { placements } = serverRequest.data;
+      for (let i = 0, len = placements.length; i < len; i++) {
+        const placement = placements[i];
+        expect(placement.endpointId).to.be.oneOf(['testBanner', 'testVideo', 'testNative']);
+        expect(placement.adFormat).to.be.oneOf([BANNER, VIDEO, NATIVE]);
+        expect(placement.bidId).to.be.a('string');
+        expect(placement.schain).to.be.an('object');
+        expect(placement.bidfloor).to.exist.and.to.equal(0);
+        expect(placement.type).to.exist.and.to.equal('network');
+        expect(placement.eids).to.exist.and.to.be.deep.equal(userIdAsEids);
+
+        if (placement.adFormat === BANNER) {
+          expect(placement.sizes).to.be.an('array');
+        }
+        switch (placement.adFormat) {
+          case BANNER:
+            expect(placement.sizes).to.be.an('array');
+            break;
+          case VIDEO:
+            expect(placement.playerSize).to.be.an('array');
+            expect(placement.minduration).to.be.an('number');
+            expect(placement.maxduration).to.be.an('number');
+            break;
+          case NATIVE:
+            expect(placement.native).to.be.an('object');
+            break;
+        }
+      }
+    });
+
+    it('Returns data with gdprConsent and without uspConsent', function () {
+      delete bidderRequest.uspConsent;
+      serverRequest = spec.buildRequests(bids, bidderRequest);
+      let data = serverRequest.data;
+      expect(data.gdpr).to.exist;
+      expect(data.gdpr).to.be.a('object');
+      expect(data.gdpr).to.have.property('consentString');
+      expect(data.gdpr).to.not.have.property('vendorData');
+      expect(data.gdpr.consentString).to.equal(bidderRequest.gdprConsent.consentString);
+      expect(data.ccpa).to.not.exist;
+      delete bidderRequest.gdprConsent;
+    });
+
+    it('Returns data with uspConsent and without gdprConsent', function () {
+      bidderRequest.uspConsent = '1---';
+      delete bidderRequest.gdprConsent;
+      serverRequest = spec.buildRequests(bids, bidderRequest);
+      let data = serverRequest.data;
+      expect(data.ccpa).to.exist;
+      expect(data.ccpa).to.be.a('string');
+      expect(data.ccpa).to.equal(bidderRequest.uspConsent);
+      expect(data.gdpr).to.not.exist;
+    });
+  });
+
+  describe('gpp consent', function () {
+    it('bidderRequest.gppConsent', () => {
+      bidderRequest.gppConsent = {
+        gppString: 'abc123',
+        applicableSections: [8]
+      };
+
+      let serverRequest = spec.buildRequests(bids, bidderRequest);
+      let data = serverRequest.data;
+      expect(data).to.be.an('object');
+      expect(data).to.have.property('gpp');
+      expect(data).to.have.property('gpp_sid');
+
+      delete bidderRequest.gppConsent;
+    })
+
+    it('bidderRequest.ortb2.regs.gpp', () => {
+      bidderRequest.ortb2 = bidderRequest.ortb2 || {};
+      bidderRequest.ortb2.regs = bidderRequest.ortb2.regs || {};
+      bidderRequest.ortb2.regs.gpp = 'abc123';
+      bidderRequest.ortb2.regs.gpp_sid = [8];
+
+      let serverRequest = spec.buildRequests(bids, bidderRequest);
+      let data = serverRequest.data;
+      expect(data).to.be.an('object');
+      expect(data).to.have.property('gpp');
+      expect(data).to.have.property('gpp_sid');
+
+      bidderRequest.ortb2;
+    })
+  });
+
+  describe('interpretResponse', function () {
+    it('Should interpret banner response', function () {
+      const banner = {
+        body: [{
+          mediaType: 'banner',
+          width: 300,
+          height: 250,
+          cpm: 0.4,
+          ad: 'Test',
+          requestId: '23fhj33i987f',
+          ttl: 120,
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          dealId: '1',
+          meta: {
+            advertiserDomains: ['google.com'],
+            advertiserId: 1234
+          }
+        }]
+      };
+      let bannerResponses = spec.interpretResponse(banner);
+      expect(bannerResponses).to.be.an('array').that.is.not.empty;
+      let dataItem = bannerResponses[0];
+      expect(dataItem).to.have.all.keys('requestId', 'cpm', 'width', 'height', 'ad', 'ttl', 'creativeId',
+        'netRevenue', 'currency', 'dealId', 'mediaType', 'meta');
+      expect(dataItem.requestId).to.equal(banner.body[0].requestId);
+      expect(dataItem.cpm).to.equal(banner.body[0].cpm);
+      expect(dataItem.width).to.equal(banner.body[0].width);
+      expect(dataItem.height).to.equal(banner.body[0].height);
+      expect(dataItem.ad).to.equal(banner.body[0].ad);
+      expect(dataItem.ttl).to.equal(banner.body[0].ttl);
+      expect(dataItem.creativeId).to.equal(banner.body[0].creativeId);
+      expect(dataItem.netRevenue).to.be.true;
+      expect(dataItem.currency).to.equal(banner.body[0].currency);
+      expect(dataItem.meta).to.be.an('object').that.has.any.key('advertiserDomains');
+    });
+    it('Should interpret video response', function () {
+      const video = {
+        body: [{
+          vastUrl: 'test.com',
+          mediaType: 'video',
+          cpm: 0.5,
+          requestId: '23fhj33i987f',
+          ttl: 120,
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          dealId: '1',
+          meta: {
+            advertiserDomains: ['google.com'],
+            advertiserId: 1234
+          }
+        }]
+      };
+      let videoResponses = spec.interpretResponse(video);
+      expect(videoResponses).to.be.an('array').that.is.not.empty;
+
+      let dataItem = videoResponses[0];
+      expect(dataItem).to.have.all.keys('requestId', 'cpm', 'vastUrl', 'ttl', 'creativeId',
+        'netRevenue', 'currency', 'dealId', 'mediaType', 'meta');
+      expect(dataItem.requestId).to.equal('23fhj33i987f');
+      expect(dataItem.cpm).to.equal(0.5);
+      expect(dataItem.vastUrl).to.equal('test.com');
+      expect(dataItem.ttl).to.equal(120);
+      expect(dataItem.creativeId).to.equal('2');
+      expect(dataItem.netRevenue).to.be.true;
+      expect(dataItem.currency).to.equal('USD');
+      expect(dataItem.meta).to.be.an('object').that.has.any.key('advertiserDomains');
+    });
+    it('Should interpret native response', function () {
+      const native = {
+        body: [{
+          mediaType: 'native',
+          native: {
+            clickUrl: 'test.com',
+            title: 'Test',
+            image: 'test.com',
+            impressionTrackers: ['test.com'],
+          },
+          ttl: 120,
+          cpm: 0.4,
+          requestId: '23fhj33i987f',
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          meta: {
+            advertiserDomains: ['google.com'],
+            advertiserId: 1234
+          }
+        }]
+      };
+      let nativeResponses = spec.interpretResponse(native);
+      expect(nativeResponses).to.be.an('array').that.is.not.empty;
+
+      let dataItem = nativeResponses[0];
+      expect(dataItem).to.have.keys('requestId', 'cpm', 'ttl', 'creativeId', 'netRevenue', 'currency', 'mediaType', 'native', 'meta');
+      expect(dataItem.native).to.have.keys('clickUrl', 'impressionTrackers', 'title', 'image')
+      expect(dataItem.requestId).to.equal('23fhj33i987f');
+      expect(dataItem.cpm).to.equal(0.4);
+      expect(dataItem.native.clickUrl).to.equal('test.com');
+      expect(dataItem.native.title).to.equal('Test');
+      expect(dataItem.native.image).to.equal('test.com');
+      expect(dataItem.native.impressionTrackers).to.be.an('array').that.is.not.empty;
+      expect(dataItem.native.impressionTrackers[0]).to.equal('test.com');
+      expect(dataItem.ttl).to.equal(120);
+      expect(dataItem.creativeId).to.equal('2');
+      expect(dataItem.netRevenue).to.be.true;
+      expect(dataItem.currency).to.equal('USD');
+      expect(dataItem.meta).to.be.an('object').that.has.any.key('advertiserDomains');
+    });
+    it('Should return an empty array if invalid banner response is passed', function () {
+      const invBanner = {
+        body: [{
+          width: 300,
+          cpm: 0.4,
+          ad: 'Test',
+          requestId: '23fhj33i987f',
+          ttl: 120,
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          dealId: '1'
+        }]
+      };
+
+      let serverResponses = spec.interpretResponse(invBanner);
+      expect(serverResponses).to.be.an('array').that.is.empty;
+    });
+    it('Should return an empty array if invalid video response is passed', function () {
+      const invVideo = {
+        body: [{
+          mediaType: 'video',
+          cpm: 0.5,
+          requestId: '23fhj33i987f',
+          ttl: 120,
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          dealId: '1'
+        }]
+      };
+      let serverResponses = spec.interpretResponse(invVideo);
+      expect(serverResponses).to.be.an('array').that.is.empty;
+    });
+    it('Should return an empty array if invalid native response is passed', function () {
+      const invNative = {
+        body: [{
+          mediaType: 'native',
+          clickUrl: 'test.com',
+          title: 'Test',
+          impressionTrackers: ['test.com'],
+          ttl: 120,
+          requestId: '23fhj33i987f',
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+        }]
+      };
+      let serverResponses = spec.interpretResponse(invNative);
+      expect(serverResponses).to.be.an('array').that.is.empty;
+    });
+    it('Should return an empty array if invalid response is passed', function () {
+      const invalid = {
+        body: [{
+          ttl: 120,
+          creativeId: '2',
+          netRevenue: true,
+          currency: 'USD',
+          dealId: '1'
+        }]
+      };
+      let serverResponses = spec.interpretResponse(invalid);
+      expect(serverResponses).to.be.an('array').that.is.empty;
+    });
+  });
+
+  describe('getUserSyncs', function() {
+    it('Should return array of objects with proper sync config , include GDPR', function() {
+      const syncData = spec.getUserSyncs({}, {}, {
+        consentString: 'ALL',
+        gdprApplies: true,
+      }, {});
+      expect(syncData).to.be.an('array').which.is.not.empty;
+      expect(syncData[0]).to.be.an('object')
+      expect(syncData[0].type).to.be.a('string')
+      expect(syncData[0].type).to.equal('image')
+      expect(syncData[0].url).to.be.a('string')
+      expect(syncData[0].url).to.equal('https://sync.progrtb.com/image?pbjs=1&gdpr=1&gdpr_consent=ALL&coppa=0')
+    });
+    it('Should return array of objects with proper sync config , include CCPA', function() {
+      const syncData = spec.getUserSyncs({}, {}, {}, {
+        consentString: '1---'
+      });
+      expect(syncData).to.be.an('array').which.is.not.empty;
+      expect(syncData[0]).to.be.an('object')
+      expect(syncData[0].type).to.be.a('string')
+      expect(syncData[0].type).to.equal('image')
+      expect(syncData[0].url).to.be.a('string')
+      expect(syncData[0].url).to.equal('https://sync.progrtb.com/image?pbjs=1&ccpa_consent=1---&coppa=0')
+    });
+    it('Should return array of objects with proper sync config , include GPP', function() {
+      const syncData = spec.getUserSyncs({}, {}, {}, {}, {
+        gppString: 'abc123',
+        applicableSections: [8]
+      });
+      expect(syncData).to.be.an('array').which.is.not.empty;
+      expect(syncData[0]).to.be.an('object')
+      expect(syncData[0].type).to.be.a('string')
+      expect(syncData[0].type).to.equal('image')
+      expect(syncData[0].url).to.be.a('string')
+      expect(syncData[0].url).to.equal('https://sync.progrtb.com/image?pbjs=1&gpp=abc123&gpp_sid=8&coppa=0')
+    });
+  });
+});

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Title accurately describes anchor ad implementation, but PR also includes JSDoc warning fixes across multiple files that are not mentioned.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Main feature is correctly described, but additional JSDoc corrections in many files are not mentioned in the title or description.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR title accurately describes the main anchor ad feature, but the scope is understated as it omits JSDoc warning fixes that are present across multiple files in the same PR.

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

The PR title and description only mention implementing anchor ad support, but the code changes also include JSDoc warning fixes (parameter type corrections, typo fixes, missing typedef additions) across multiple adapter and provider modules that are not mentioned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
