# PR Annotation: 3084593338

## 📊 PR Metadata

- **PR ID:** 3084593338
- **PR Number:** #13134
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13134

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 14
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +126 / -102 (total churn: 228)
- **File types:** .js:14

---

## 📝 PR Title

```
Various modules: fix jsdoc warnings
```

## 📄 PR Description (Body)

```
#11672 partial fix
```

---

## 📁 Files Changed

modules/1plusXRtdProvider.js|modules/33acrossAnalyticsAdapter.js|modules/adhashBidAdapter.js|modules/adlooxRtdProvider.js|modules/adotBidAdapter.js|modules/adplusBidAdapter.js|modules/adpod.js|modules/adtelligentBidAdapter.js|modules/adyoulikeBidAdapter.js|modules/bliinkBidAdapter.js|modules/concertBidAdapter.js|modules/criteoIdSystem.js|modules/dailymotionBidAdapter.js|modules/datawrkzBidAdapter.js

---

## 🔧 Code Patches (Full Diffs)

@@ -74,10 +74,11 @@ export const extractConfig = (moduleConfig, reqBidsConfigObj) => {
 }
 
 /**
- * Extracts consent from the prebid consent object and translates it
- * into a 1plusX profile api query parameter parameter dict
- * @param {object} prebid gdpr object
- * @returns dictionary of papi gdpr query parameters
+ * Extracts consent from the Prebid consent object and translates it
+ * into a 1plusX profile api query parameter dict
+ * @param {object} prebid
+ * @param {object} prebid.gdpr gdpr object
+ * @returns {Object|null} dictionary of papi gdpr query parameters
  */
 export const extractConsent = ({ gdpr }) => {
   if (!gdpr) {
@@ -118,9 +119,9 @@ export const extractFpid = (fpidStorageType) => {
 }
 /**
  * Gets the URL of Profile Api from which targeting data will be fetched
- * @param {string} config.customerId
+ * @param {string} customerId
  * @param {object} consent query params as dict
- * @param {string} oneplusx first party id (nullable)
+ * @param {string} [fpid] first party id
  * @returns {string} URL to access 1plusX Profile API
  */
 export const getPapiUrl = (customerId, consent, fpid) => {
@@ -166,8 +167,8 @@ const getTargetingDataFromPapi = (papiUrl) => {
 /**
  * Prepares the update for the ORTB2 object
  * @param {Object} targetingData Targeting data fetched from Profile API
- * @param {string[]} segments Represents the audience segments of the user
- * @param {string[]} topics Represents the topics of the page
+ * @param {string[]} targetingData.segments Represents the audience segments of the user
+ * @param {string[]} targetingData.topics Represents the topics of the page
  * @returns {Object} Object describing the updates to make on bidder configs
  */
 export const buildOrtb2Updates = ({ segments = [], topics = [] }) => {
---FILE---
@@ -57,7 +57,7 @@ export const log = getLogger();
  */
 
 /**
- * @typedef {`${number}x${number}`} AdUnitSize
+ * @typedef {string} AdUnitSize
  */
 
 /**
@@ -376,7 +376,7 @@ function getCachedBid(auctionId, bidId) {
 /**
  * @param {Object} args
  * @param {Object} args.args Event data
- * @param {EVENTS[keyof EVENTS]} args.eventType
+ * @param {string} args.eventType
  */
 function analyticEventHandler({ eventType, args }) {
   if (!locals.cache) {
---FILE---
@@ -42,9 +42,9 @@ function brandSafety(badWords, maxScore) {
 
   /**
    * Calculates the scoring for each bad word with dimishing returns
-   * @param {integer} points points that this word costs
-   * @param {integer} occurrences number of occurrences
-   * @returns {float} final score
+   * @param {number} points points that this word costs
+   * @param {number} occurrences number of occurrences
+   * @returns {number} final score
    */
   const scoreCalculator = (points, occurrences) => {
     let positive = true;
---FILE---
@@ -6,7 +6,7 @@
  * @module modules/adlooxRtdProvider
  * @requires module:modules/realTimeData
  * @requires module:modules/adlooxAnalyticsAdapter
- * @optional module:modules/intersectionRtdProvider
+ * @see module:modules/intersectionRtdProvider (optional)
  */
 
 /* eslint prebid/validate-imports: "off" */
---FILE---
@@ -53,7 +53,7 @@ import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEME
 /**
  * @typedef {Object} OpenRtbBidResponse
  * @property {string} id - ID of the bid response
- * @property {Array<{bid: Array<OpenRTBBid>}>} seatbid - Array of seat bids, each containing a list of bids
+ * @property {Array<{bid: Array<OpenRtbBid>}>} seatbid - Array of seat bids, each containing a list of bids
  * @property {string} cur - Currency in which bid amounts are expressed
  */
 
@@ -358,7 +358,7 @@ function isBidRequestValid(bid) {
  * @param {BidderRequest} bidderRequest PrebidJS BidderRequest
  * @param {string} requestId Request ID
  *
- * @returns {OpenRTBBidRequest} OpenRTB bid request
+ * @returns {OpenRtbRequest} OpenRTB bid request
  */
 function buildBidRequest(adUnits, bidderRequest, requestId) {
   const data = {
---FILE---
@@ -143,7 +143,7 @@ function buildRequests(validBidRequests, bidderRequest) {
 // #region Interpreting Responses
 /**
  *
- * @param {HeaderBiddingResponse} responseData
+ * @param {Object} responseData
  * @param { object } bidParams
  * @returns
  */
---FILE---
@@ -450,7 +450,8 @@ export function callPrebidCacheAfterAuction(bids, callback) {
 
 /**
  * Compare function to be used in sorting long-form bids. This will compare bids on price per second.
- * @param {Object} bid
+ * @param {Object} a
+ * @param {Object} b
  */
 export function sortByPricePerSecond(a, b) {
   if (a.adserverTargeting[TARGETING_KEYS.PRICE_BUCKET] / a.video.durationBucket < b.adserverTargeting[TARGETING_KEYS.PRICE_BUCKET] / b.video.durationBucket) {
---FILE---
@@ -83,8 +83,9 @@ export const spec = {
 
   /**
    * Unpack the response from the server into a list of bids
-   * @param serverResponse
-   * @param adapterRequest
+   * @param {*} serverResponse
+   * @param {Object} responseArgs
+   * @param {*} responseArgs.adapterRequest
    * @return {Bid[]} An array of bids which were nested inside the server
    */
   interpretResponse: function (serverResponse, { adapterRequest }) {
---FILE---
@@ -9,6 +9,7 @@ import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
  * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
  * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
  * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
+ * @typedef {import('../src/adapters/bidderFactory.js').UserSync} UserSync
  */
 
 const VERSION = '1.0';
@@ -187,7 +188,7 @@ export const spec = {
    *
    * @param {*} syncOptions Publisher prebid configuration.
    * @param {*} serverResponses A successful response from the server.
-   * @return {syncs[]} An array of syncs that should be executed.
+   * @return {UserSync[]} An array of syncs that should be executed.
    */
   getUserSyncs: function (syncOptions, serverResponses, gdprConsent, uspConsent, gppConsent) {
     if (!syncOptions.iframeEnabled) {
---FILE---
@@ -309,7 +309,7 @@ const getUserSyncs = (syncOptions, serverResponses, gdprConsent, uspConsent) =>
 };
 
 /**
- * @type {{interpretResponse: interpretResponse, code: string, aliases: string[], getUserSyncs: getUserSyncs, buildRequests: buildRequests, onTimeout: onTimeout, onSetTargeting: onSetTargeting, isBidRequestValid: isBidRequestValid, onBidWon: onBidWon}}
+ * @type {{interpretResponse: typeof interpretResponse, code: string, aliases: string[], getUserSyncs: typeof getUserSyncs, buildRequests: typeof buildRequests, isBidRequestValid: typeof isBidRequestValid}}
  */
 export const spec = {
   code: BIDDER_CODE,
---FILE---
@@ -9,6 +9,7 @@ import { getBoundingClientRect } from '../libraries/boundingClientRect/boundingC
  * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
  * @typedef {import('../src/adapters/bidderFactory.js').ServerResponse} ServerResponse
  * @typedef {import('../src/adapters/bidderFactory.js').validBidRequests} validBidRequests
+ * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
  */
 
 const BIDDER_CODE = 'concert';
@@ -34,8 +35,8 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {validBidRequests[]} - an array of bids
-   * @param {bidderRequest} -
+   * @param {validBidRequests[]} validBidRequests an array of bids
+   * @param {BidderRequest} bidderRequest
    * @return ServerRequest Info describing the request to the server.
    */
   buildRequests: function(validBidRequests, bidderRequest) {
@@ -144,7 +145,7 @@ export const spec = {
 
   /**
    * Register bidder specific code, which will execute if bidder timed out after an auction
-   * @param {data} Containing timeout specific data
+   * @param {Object} data Containing timeout specific data
    */
   onTimeout: function(data) {
     logMessage('concert bidder timed out');
@@ -153,7 +154,7 @@ export const spec = {
 
   /**
    * Register bidder specific code, which will execute if a bid from this bidder won the auction
-   * @param {Bid} The bid that won the auction
+   * @param {Bid} bid The bid that won the auction
    */
   onBidWon: function(bid) {
     logMessage('concert bidder won bid');
---FILE---
@@ -224,8 +224,7 @@ export const criteoIdSubmodule = {
   /**
    * get the Criteo Id from local storages and initiate a new user sync
    * @function
-   * @param {SubmoduleConfig} [config]
-   * @param {ConsentData} [consentData]
+   * @param {SubmoduleConfig} [submoduleConfig]
    * @returns {{id: {criteoId: string} | undefined}}}
    */
   getId(submoduleConfig) {
---FILE---
@@ -5,6 +5,12 @@ import { deepAccess } from '../src/utils.js';
 import { config } from '../src/config.js';
 import { userSync } from '../src/userSync.js';
 
+/**
+ * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
+ * @typedef {import('../src/adapters/bidderFactory.js').BidderRequest} BidderRequest
+ * @typedef {import('../src/adapters/bidderFactory.js').Bid} Bid
+ */
+
 const DAILYMOTION_VENDOR_ID = 573;
 
 const dailymotionOrtbConverter = ortbConverter({
---FILE---
@@ -45,7 +45,8 @@ export const spec = {
   /**
    * Make a server request from the list of BidRequests.
    *
-   * @param {BidRequest[]} bidRequests A non-empty list of bid requests which should be sent to the Server.
+   * @param {BidRequest[]} validBidRequests A non-empty list of bid requests which should be sent to the Server.
+   * @param {*} bidderRequest
    * @return ServerRequest Info describing the request to the server.
    */
   buildRequests: function(validBidRequests, bidderRequest) {
---FILE---
@@ -1,13 +1,11 @@
-import { getCurrencyFromBidderRequest } from '../libraries/ortb2Utils/currency.js';
-import { Renderer } from '../src/Renderer.js';
-import { registerBidder } from '../src/adapters/bidderFactory.js';
-import { config } from '../src/config.js';
-import { BANNER, NATIVE, VIDEO } from '../src/mediaTypes.js';
+import {Renderer} from '../src/Renderer.js';
+import {registerBidder} from '../src/adapters/bidderFactory.js';
+import {BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
+import {isArray, isBoolean, isFn, isPlainObject, isStr, logError, replaceAuctionPrice} from '../src/utils.js';
+import {find} from '../src/polyfill.js';
+import {config} from '../src/config.js';
+import {OUTSTREAM} from '../src/video.js';
 import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
-import { find } from '../src/polyfill.js';
-import { isArray, isBoolean, isFn, isPlainObject, isStr, logError, replaceAuctionPrice } from '../src/utils.js';
-import { OUTSTREAM } from '../src/video.js';
-import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEMENTS } from '../libraries/braveUtils/nativeAssets.js';
 
 /**
  * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
@@ -24,37 +22,23 @@ import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEME
  * @typedef {import('../src/adapters/bidderFactory.js').Video} Video
  * @typedef {import('../src/adapters/bidderFactory.js').AdUnit} AdUnit
  * @typedef {import('../src/adapters/bidderFactory.js').Imp} Imp
- */
-
-/**
- * @typedef {Object} OpenRtbRequest
- * @property {string} id - Unique request ID
- * @property {Array<Imp>} imp - List of impression objects
- * @property {Site} site - Site information
- * @property {Device} device - Device information
- * @property {User} user - User information
- * @property {object} regs - Regulatory data, including GDPR and COPPA
- * @property {object} ext - Additional extensions, such as custom data for the bid request
- * @property {number} at - Auction type, typically first-price or second-price
- */
-
-/**
  * @typedef {Object} OpenRtbBid
- * @property {string} impid - ID of the impression this bid relates to
- * @property {number} price - Bid price for the impression
- * @property {string} adid - Ad ID for the bid
- * @property {number} [crid] - Creative ID, if available
- * @property {string} [dealid] - Deal ID if the bid is part of a private marketplace deal
- * @property {object} [ext] - Additional bid-specific extensions, such as media type
- * @property {string} [adm] - Ad markup if it’s directly included in the bid response
- * @property {string} [nurl] - Notification URL to be called when the bid wins
- */
-
-/**
  * @typedef {Object} OpenRtbBidResponse
- * @property {string} id - ID of the bid response
- * @property {Array<{bid: Array<OpenRtbBid>}>} seatbid - Array of seat bids, each containing a list of bids
- * @property {string} cur - Currency in which bid amounts are expressed
+ * @typedef {Object} OpenRTBBidRequest
+ * @typedef {Object} Regs
+ * @typedef {Object} Ext
+ * @typedef {Object} OpenRtbBanner
+ * @typedef {Object} OpenRtbVideo
+ * @typedef {Object} NativeMedia
+ * @typedef {Object} OpenRtbNativeAssets
+ * @typedef {Object} OpenRtbNative
+ * @typedef {Object} VideoMedia
+ * @typedef {Object} AjaxRequest
+ * @typedef {Object} NativeAssets
+ * @typedef {Object} PrebidJSResponse
+ * @typedef {Object} Format
+ * @typedef {BidRequest} PrebidBidRequest
+ * @typedef {Record<string, BidRequest>} Dictionnary
  */
 
 const BIDDER_CODE = 'adot';
@@ -65,6 +49,15 @@ const BIDDER_URL = 'https://dsp.adotmob.com/headerbidding{PUBLISHER_PATH}/bidreq
 const REQUIRED_VIDEO_PARAMS = ['mimes', 'protocols'];
 const FIRST_PRICE = 1;
 const IMP_BUILDER = { banner: buildBanner, video: buildVideo, native: buildNative };
+const NATIVE_PLACEMENTS = {
+  title: { id: 1, name: 'title' },
+  icon: { id: 2, type: 1, name: 'img' },
+  image: { id: 3, type: 3, name: 'img' },
+  sponsoredBy: { id: 4, name: 'data', type: 1 },
+  body: { id: 5, name: 'data', type: 2 },
+  cta: { id: 6, type: 12, name: 'data' }
+};
+const NATIVE_ID_MAPPING = { 1: 'title', 2: 'icon', 3: 'image', 4: 'sponsoredBy', 5: 'body', 6: 'cta' };
 const OUTSTREAM_VIDEO_PLAYER_URL = 'https://adserver.adotmob.com/video/player.min.js';
 const BID_RESPONSE_NET_REVENUE = true;
 const BID_RESPONSE_TTL = 10;
@@ -152,7 +145,6 @@ function getOpenRTBRegsObject(bidderRequest) {
 /**
  * Create and return Ext OpenRtb object
  *
- * @param {BidderRequest} bidderRequest
  * @returns {Ext|null} Formatted Ext OpenRtb object or null
  */
 function getOpenRTBExtObject() {
@@ -221,7 +213,7 @@ function buildVideo(video) {
     mimes: video.mimes,
     minduration: video.minduration,
     maxduration: video.maxduration,
-    placement: video.plcmt,
+    placement: video.placement,
     playbackmethod: video.playbackmethod,
     pos: video.position || 0,
     protocols: video.protocols,
@@ -311,7 +303,7 @@ function buildImpFromAdUnit(adUnit, bidderRequest) {
   if (!mediaType) return null;
 
   const media = IMP_BUILDER[mediaType](mediaTypes[mediaType], bidderRequest, adUnit)
-  const currency = getCurrencyFromBidderRequest(bidderRequest) || DEFAULT_CURRENCY;
+  const currency = config.getConfig('currency.adServerCurrency') || DEFAULT_CURRENCY;
   const bidfloor = getMainFloor(adUnit, media.format, mediaType, currency);
 
   return {
@@ -358,7 +350,7 @@ function isBidRequestValid(bid) {
  * @param {BidderRequest} bidderRequest PrebidJS BidderRequest
  * @param {string} requestId Request ID
  *
- * @returns {OpenRtbRequest} OpenRTB bid request
+ * @returns {OpenRTBBidRequest} OpenRTB bid request
  */
 function buildBidRequest(adUnits, bidderRequest, requestId) {
   const data = {
@@ -381,7 +373,7 @@ function buildBidRequest(adUnits, bidderRequest, requestId) {
  * @param {BidderRequest} bidderRequest PrebidJS BidderRequest
  * @param {string} bidderUrl Adot Bidder URL
  * @param {string} requestId Request ID
- * @returns
+ * @returns {AjaxRequest}
  */
 function buildAjaxRequest(adUnits, bidderRequest, bidderUrl, requestId) {
   return {
@@ -394,8 +386,8 @@ function buildAjaxRequest(adUnits, bidderRequest, bidderUrl, requestId) {
 /**
  * Split given PrebidJS Request in Dictionnary
  *
- * @param {Array<PrebidBidRequest>} validBidRequests
- * @returns {Dictionnary<PrebidBidRequest>}
+ * @param {Array<BidRequest>} validBidRequests
+ * @returns {Dictionnary}
  */
 function splitAdUnits(validBidRequests) {
   return validBidRequests.reduce((adUnits, adUnit) => {
@@ -411,7 +403,7 @@ function splitAdUnits(validBidRequests) {
 /**
  * Build Ajax request Array
  *
- * @param {Array<PrebidBidRequest>} validBidRequests
+ * @param {Array<BidRequest>} validBidRequests
  * @param {BidderRequest} bidderRequest
  * @returns {Array<AjaxRequest>}
  */
@@ -541,7 +533,7 @@ function isBidImpInvalid(bid, imp) {
  *
  * @param {OpenRtbBid} bid
  * @param {OpenRtbBidResponse} bidResponse
- * @param {OpenRtbBid} imp
+ * @param {Imp} imp
  * @returns {PrebidJSResponse}
  */
 function buildBidResponse(bid, bidResponse, imp) {
@@ -568,7 +560,7 @@ function buildBidResponse(bid, bidResponse, imp) {
  * Find OpenRtb Imp from request with same id that given bid
  *
  * @param {OpenRtbBid} bid
- * @param {OpenRtbRequest} bidRequest
+ * @param {Object} bidRequest
  * @returns {Imp} OpenRtb Imp
  */
 function getImpfromBid(bid, bidRequest) {
@@ -593,7 +585,7 @@ function isValidResponse(response) {
 /**
  * Return if given request is valid
  *
- * @param {OpenRtbRequest} request
+ * @param {Object} request
  * @returns {boolean}
  */
 function isValidRequest(request) {
@@ -606,7 +598,7 @@ function isValidRequest(request) {
  * Interpret given OpenRtb Response to build PrebidJS Response
  *
  * @param {OpenRtbBidResponse} serverResponse
- * @param {OpenRtbRequest} request
+ * @param {Object} request
  * @returns {PrebidJSResponse}
  */
 function interpretResponse(serverResponse, request) {
@@ -642,15 +634,12 @@ function getFloor(adUnit, size, mediaType, currency) {
 
   const floorResult = adUnit.getFloor({ currency, mediaType, size });
 
-  return floorResult?.currency === currency ? floorResult?.floor : 0;
+  return floorResult.currency === currency ? floorResult.floor : 0;
 }
 
 /**
  * Call getFloor for each format and return the lower floor
  * Return 0 by default
- *
- * interface Format { w: number; h: number }
- *
  * @param {AdUnit} adUnit
  * @param {Array<Format>} formats Media formats
  * @param {string} mediaType
---FILE---
@@ -41,6 +41,18 @@ import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
  * @typedef {Record<string, BidRequest>} Dictionnary
  */
 
+/**
+ * @typedef {Object} OpenRtbRequest
+ * @property {string} id - Unique request ID
+ * @property {Array<Imp>} imp - List of impression objects
+ * @property {Site} site - Site information
+ * @property {Device} device - Device information
+ * @property {User} user - User information
+ * @property {object} regs - Regulatory data, including GDPR and COPPA
+ * @property {object} ext - Additional extensions, such as custom data for the bid request
+ * @property {number} at - Auction type, typically first-price or second-price
+ */
+
 const BIDDER_CODE = 'adot';
 const ADAPTER_VERSION = 'v2.0.0';
 const GVLID = 272;
---FILE---
@@ -1,11 +1,13 @@
-import {Renderer} from '../src/Renderer.js';
-import {registerBidder} from '../src/adapters/bidderFactory.js';
-import {BANNER, NATIVE, VIDEO} from '../src/mediaTypes.js';
-import {isArray, isBoolean, isFn, isPlainObject, isStr, logError, replaceAuctionPrice} from '../src/utils.js';
-import {find} from '../src/polyfill.js';
-import {config} from '../src/config.js';
-import {OUTSTREAM} from '../src/video.js';
+import { getCurrencyFromBidderRequest } from '../libraries/ortb2Utils/currency.js';
+import { Renderer } from '../src/Renderer.js';
+import { registerBidder } from '../src/adapters/bidderFactory.js';
+import { config } from '../src/config.js';
+import { BANNER, NATIVE, VIDEO } from '../src/mediaTypes.js';
 import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
+import { find } from '../src/polyfill.js';
+import { isArray, isBoolean, isFn, isPlainObject, isStr, logError, replaceAuctionPrice } from '../src/utils.js';
+import { OUTSTREAM } from '../src/video.js';
+import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEMENTS } from '../libraries/braveUtils/nativeAssets.js';
 
 /**
  * @typedef {import('../src/adapters/bidderFactory.js').BidRequest} BidRequest
@@ -53,6 +55,25 @@ import { convertOrtbRequestToProprietaryNative } from '../src/native.js';
  * @property {number} at - Auction type, typically first-price or second-price
  */
 
+/**
+ * @typedef {Object} OpenRtbBid
+ * @property {string} impid - ID of the impression this bid relates to
+ * @property {number} price - Bid price for the impression
+ * @property {string} adid - Ad ID for the bid
+ * @property {number} [crid] - Creative ID, if available
+ * @property {string} [dealid] - Deal ID if the bid is part of a private marketplace deal
+ * @property {object} [ext] - Additional bid-specific extensions, such as media type
+ * @property {string} [adm] - Ad markup if it’s directly included in the bid response
+ * @property {string} [nurl] - Notification URL to be called when the bid wins
+ */
+
+/**
+ * @typedef {Object} OpenRtbBidResponse
+ * @property {string} id - ID of the bid response
+ * @property {Array<{bid: Array<OpenRTBBid>}>} seatbid - Array of seat bids, each containing a list of bids
+ * @property {string} cur - Currency in which bid amounts are expressed
+ */
+
 const BIDDER_CODE = 'adot';
 const ADAPTER_VERSION = 'v2.0.0';
 const GVLID = 272;
@@ -61,15 +82,6 @@ const BIDDER_URL = 'https://dsp.adotmob.com/headerbidding{PUBLISHER_PATH}/bidreq
 const REQUIRED_VIDEO_PARAMS = ['mimes', 'protocols'];
 const FIRST_PRICE = 1;
 const IMP_BUILDER = { banner: buildBanner, video: buildVideo, native: buildNative };
-const NATIVE_PLACEMENTS = {
-  title: { id: 1, name: 'title' },
-  icon: { id: 2, type: 1, name: 'img' },
-  image: { id: 3, type: 3, name: 'img' },
-  sponsoredBy: { id: 4, name: 'data', type: 1 },
-  body: { id: 5, name: 'data', type: 2 },
-  cta: { id: 6, type: 12, name: 'data' }
-};
-const NATIVE_ID_MAPPING = { 1: 'title', 2: 'icon', 3: 'image', 4: 'sponsoredBy', 5: 'body', 6: 'cta' };
 const OUTSTREAM_VIDEO_PLAYER_URL = 'https://adserver.adotmob.com/video/player.min.js';
 const BID_RESPONSE_NET_REVENUE = true;
 const BID_RESPONSE_TTL = 10;
@@ -225,7 +237,7 @@ function buildVideo(video) {
     mimes: video.mimes,
     minduration: video.minduration,
     maxduration: video.maxduration,
-    placement: video.placement,
+    placement: video.plcmt,
     playbackmethod: video.playbackmethod,
     pos: video.position || 0,
     protocols: video.protocols,
@@ -315,7 +327,7 @@ function buildImpFromAdUnit(adUnit, bidderRequest) {
   if (!mediaType) return null;
 
   const media = IMP_BUILDER[mediaType](mediaTypes[mediaType], bidderRequest, adUnit)
-  const currency = config.getConfig('currency.adServerCurrency') || DEFAULT_CURRENCY;
+  const currency = getCurrencyFromBidderRequest(bidderRequest) || DEFAULT_CURRENCY;
   const bidfloor = getMainFloor(adUnit, media.format, mediaType, currency);
 
   return {
@@ -646,7 +658,7 @@ function getFloor(adUnit, size, mediaType, currency) {
 
   const floorResult = adUnit.getFloor({ currency, mediaType, size });
 
-  return floorResult.currency === currency ? floorResult.floor : 0;
+  return floorResult?.currency === currency ? floorResult?.floor : 0;
 }
 
 /**

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes fixing JSDoc warnings, and code changes show JSDoc comment corrections across 14 modules, matching the description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is minimal but accurate, and the code patches show systematic JSDoc fixes including parameter types, return types, and typedef corrections, which aligns with the title.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** PR title states "fix jsdoc warnings" and the code changes demonstrate exactly that - corrections to JSDoc comments across multiple modules, including parameter type fixes, return type corrections, and typedef improvements, which matches the description.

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
