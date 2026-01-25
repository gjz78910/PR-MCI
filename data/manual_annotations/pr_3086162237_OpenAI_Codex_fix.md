# PR Annotation: 3086162237

## 📊 PR Metadata

- **PR ID:** 3086162237
- **PR Number:** #13142
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13142

## 📈 Code Change Statistics

- **Files Changed:** 36
  - Source files: 36
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +129 / -95 (total churn: 224)
- **File types:** .js:36

---

## 📝 PR Title

```
Various Modules: fix jsdoc warnings
```

## 📄 PR Description (Body)

```
fixes #12171 
```

---

## 📁 Files Changed

modules/adotBidAdapter.js|modules/medianetBidAdapter.js|modules/mwOpenLinkIdSystem.js|modules/oneKeyIdSystem.js|modules/operaadsBidAdapter.js|modules/paapi.js|modules/pilotxBidAdapter.js|modules/prebidServerBidAdapter/index.js|modules/priceFloors.js|modules/prismaBidAdapter.js|modules/pubmaticBidAdapter.js|modules/pubmaticRtdProvider.js|modules/pubwiseBidAdapter.js|modules/radsBidAdapter.js|modules/raynRtdProvider.js|modules/relevadRtdProvider.js|modules/sizeMappingV2.js|modules/slimcutBidAdapter.js|modules/sovrnBidAdapter.js|modules/sublimeBidAdapter.js|modules/teadsBidAdapter.js|modules/temedyaBidAdapter.js|modules/theAdxBidAdapter.js|modules/ucfunnelBidAdapter.js|modules/userId/index.js|modules/utiqIdSystem.js|modules/utiqMtpIdSystem.js|modules/viantOrtbBidAdapter.js|modules/vibrantmediaBidAdapter.js|modules/videobyteBidAdapter.js|modules/viewdeosDXBidAdapter.js|modules/viouslyBidAdapter.js|modules/voxBidAdapter.js|modules/welectBidAdapter.js|modules/yieldoneBidAdapter.js|modules/zeotapIdPlusIdSystem.js

---

## 🔧 Code Patches (Full Diffs)

@@ -70,7 +70,7 @@ import { NATIVE_ASSETS_IDS as NATIVE_ID_MAPPING, NATIVE_ASSETS as NATIVE_PLACEME
 /**
  * @typedef {Object} OpenRtbBidResponse
  * @property {string} id - ID of the bid response
- * @property {Array<{bid: Array<OpenRTBBid>}>} seatbid - Array of seat bids, each containing a list of bids
+ * @property {Array<{bid: Array<OpenRtbBid>}>} seatbid - Array of seat bids, each containing a list of bids
  * @property {string} cur - Currency in which bid amounts are expressed
  */
 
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

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes fixing JSDoc warnings, and all code changes are JSDoc corrections including parameter type fixes, typo corrections, and missing typedef additions.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title and description match the code changes, which consistently fix JSDoc documentation issues across 36 modules without any unrelated modifications.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR title accurately describes the changes, which are exclusively JSDoc warning fixes including parameter type corrections, typo fixes, and missing typedef additions across multiple modules.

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
