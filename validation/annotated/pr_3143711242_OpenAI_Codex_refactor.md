# PR Annotation: 3143711242

## 📊 PR Metadata

- **PR ID:** 3143711242
- **PR Number:** #13379
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13379

## 📈 Code Change Statistics

- **Files Changed:** 41
  - Source files: 14
  - Test files: 14
  - Doc files: 11
  - Config files: 2
- **Lines:** +3086 / -22633 (total churn: 25719)
- **File types:** .js:28|.md:11|.json:2

---

## 📝 PR Title

```
Prebid 10: Various bid adapters: align filename with bidder code
```

## 📄 PR Description (Body)

```
partial fix to #13370 
```

---

## 📁 Files Changed

modules/adbutlerBidAdapter.js|modules/blockthroughBidAdapter.js|modules/blockthroughBidAdapter.md|modules/bmtmBidAdapter.js|modules/bmtmBidAdapter.md|modules/cadent_aperture_mxBidAdapter.js|modules/cadent_aperture_mxBidAdapter.md|modules/epom_dspBidAdapter.js|modules/epom_dspBidAdapter.md|modules/growadsBidAdapter.js|modules/growadsBidAdapter.md|modules/incrementxBidAdapter.js|modules/incrementxBidAdapter.md|modules/pwbidBidAdapter.js|modules/pwbidBidAdapter.md|modules/sonaradsBidAdapter.js|modules/sonaradsBidAdapter.md|modules/viantBidAdapter.js|modules/viantBidAdapter.md|modules/zeta_globalBidAdapter.js|modules/zeta_globalBidAdapter.md|test/spec/modules/blockthroughBidAdapter_spec.js|test/spec/modules/bmtmBidAdapter_spec.js|test/spec/modules/cadent_aperture_mxBidAdapter_spec.js|test/spec/modules/epom_dspBidAdapter_spec.js|test/spec/modules/growadsBidAdapter_spec.js|test/spec/modules/incrementxBidAdapter_spec.js|test/spec/modules/pwbidBidAdapter_spec.js|test/spec/modules/sonaradsBidAdapter_spec.js|test/spec/modules/viantBidAdapter_spec.js|test/spec/modules/zeta_globalBidAdapter_spec.js|modules/fanBidAdapter.js|modules/fanBidAdapter.md|modules/oguryBidAdapter.js|modules/vidoomyBidAdapter.js|package-lock.json|package.json|test/helpers/testing-utils.js|test/spec/modules/fanBidAdapter_spec.js|test/spec/modules/oguryBidAdapter_spec.js|test/spec/modules/vidoomyBidAdapter_spec.js

---

## 🔧 Code Patches (Full Diffs)

@@ -13,7 +13,7 @@ function getTrackingPixelsMarkup(pixelURLs) {
 export const spec = {
   code: BIDDER_CODE,
   pageID: Math.floor(Math.random() * 10e6),
-  aliases: ['divreach', 'doceree'],
+  aliases: ['divreach'],
   supportedMediaTypes: [BANNER],
 
   isBidRequestValid(bid) {
---FILE---
@@ -193,6 +193,7 @@ function getUserSyncs(
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['bt'],
   gvlid: GVLID,
   supportedMediaTypes: [BANNER],
   isBidRequestValid,
---FILE---
@@ -22,6 +22,7 @@ const ALIASES = [
   { code: 'emx_digital', gvlid: 183 },
   { code: 'cadent', gvlid: 183 },
   { code: 'emxdigital', gvlid: 183 },
+  { code: 'cadentaperturemx', gvlid: 183 },
 ];
 
 const EIDS_SUPPORTED = [
---FILE---
@@ -13,6 +13,7 @@ const BIDDER_CODE = 'epom_dsp';
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['epomdsp'],
 
   isBidRequestValid(bid) {
     const globalSettings = config.getBidderConfig()[BIDDER_CODE]?.epomSettings || {};
---FILE---
@@ -9,6 +9,7 @@ const BIDDER_CODE = 'growads';
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['growadvertising'],
   supportedMediaTypes: [BANNER, NATIVE],
 
   isBidRequestValid: function (bid) {
---FILE---
@@ -16,6 +16,7 @@ const CREATIVE_TTL = 300;
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['incrx'],
   supportedMediaTypes: [BANNER, VIDEO],
 
   /**
---FILE---
@@ -133,6 +133,7 @@ _each(NATIVE_ASSETS, anAsset => { NATIVE_ASSET_KEY_TO_ASSET_MAP[anAsset.KEY] = a
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['pubwise'],
   gvlid: GVLID,
   supportedMediaTypes: [BANNER, VIDEO, NATIVE],
   /**
---FILE---
@@ -18,6 +18,7 @@ const DEFAULT_NET_REVENUE = true;
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['viantortb'],
   supportedMediaTypes: [BANNER, VIDEO, NATIVE],
 
   isBidRequestValid: function (bid) {
---FILE---
@@ -22,6 +22,7 @@ const NET_REV = true;
 
 export const spec = {
   code: BIDDER_CODE,
+  aliases: ['zeta'],
   supportedMediaTypes: [BANNER],
 
   /**
---FILE---
@@ -1,5 +1,5 @@
 import { expect } from 'chai';
-import { spec } from 'modules/BTBidAdapter.js';
+import { spec } from 'modules/blockthroughBidAdapter.js';
 import { BANNER } from '../../../src/mediaTypes.js';
 // load modules that register ORTB processors
 import 'src/prebid.js';
---FILE---
@@ -1,5 +1,5 @@
 import { expect } from 'chai';
-import { spec } from '../../../modules/brightMountainMediaBidAdapter.js';
+import { spec } from '../../../modules/bmtmBidAdapter.js';
 
 const BIDDER_CODE = 'bmtm';
 const PLACEMENT_ID = 329;
---FILE---
@@ -2,7 +2,7 @@ import * as utils from 'src/utils.js';
 
 import { expect } from 'chai';
 import { newBidder } from 'src/adapters/bidderFactory.js';
-import { spec } from 'modules/cadentApertureMXBidAdapter.js';
+import { spec } from 'modules/cadent_aperture_mxBidAdapter.js';
 
 describe('cadent_aperture_mx Adapter', function () {
   describe('callBids', function () {
---FILE---
@@ -1,5 +1,5 @@
 import { expect } from 'chai';
-import { spec } from '../../../modules/epomDspBidAdapter.js';
+import { spec } from '../../../modules/epom_dspBidAdapter.js';
 
 const VALID_BID_REQUEST = {
   bidder: 'epom_dsp',
---FILE---
@@ -1,5 +1,5 @@
 import { expect } from 'chai';
-import { spec } from 'modules/growadvertisingBidAdapter.js';
+import { spec } from 'modules/growadsBidAdapter.js';
 import * as utils from '../../../src/utils.js';
 import {BANNER, NATIVE} from '../../../src/mediaTypes.js';
 
---FILE---
@@ -1,5 +1,5 @@
 import { expect } from 'chai';
-import { spec } from 'modules/incrxBidAdapter.js';
+import { spec } from 'modules/incrementxBidAdapter.js';
 import { BANNER, VIDEO } from 'src/mediaTypes.js';
 import { INSTREAM, OUTSTREAM } from 'src/video.js';
 
---FILE---
@@ -1,9 +1,9 @@
 // import or require modules necessary for the test, e.g.:
 
 import {expect} from 'chai';
-import {spec} from 'modules/pubwiseBidAdapter.js';
-import {_checkVideoPlacement, _checkMediaType} from 'modules/pubwiseBidAdapter.js'; // this is exported only for testing so maintaining the JS convention of _ to indicate the intent
-import {_parseAdSlot} from 'modules/pubwiseBidAdapter.js'; // this is exported only for testing so maintaining the JS convention of _ to indicate the intent
+import {spec} from 'modules/pwbidBidAdapter.js';
+import {_checkVideoPlacement, _checkMediaType} from 'modules/pwbidBidAdapter.js'; // this is exported only for testing so maintaining the JS convention of _ to indicate the intent
+import {_parseAdSlot} from 'modules/pwbidBidAdapter.js'; // this is exported only for testing so maintaining the JS convention of _ to indicate the intent
 import * as utils from 'src/utils.js';
 
 const sampleRequestBanner = {
---FILE---
@@ -1,7 +1,7 @@
 import { expect } from 'chai';
 import {
   spec, BIDDER_CODE, SERVER_PATH_US1_SYNC, SERVER_PATH_US1_EVENTS
-} from '../../../modules/bridgeuppBidAdapter.js';
+} from '../../../modules/sonaradsBidAdapter.js';
 import * as utils from 'src/utils.js';
 import * as ajax from 'src/ajax.js';
 import { hook } from '../../../src/hook';
---FILE---
@@ -1,4 +1,4 @@
-import {spec, converter} from 'modules/viantOrtbBidAdapter.js';
+import {spec, converter} from 'modules/viantBidAdapter.js';
 import {assert, expect} from 'chai';
 import {deepClone} from '../../../src/utils';
 import {buildWindowTree} from '../../helpers/refererDetectionHelper';
---FILE---
@@ -1,4 +1,4 @@
-import { spec } from '../../../modules/zetaBidAdapter.js'
+import { spec } from '../../../modules/zeta_globalBidAdapter.js'
 
 describe('Zeta Bid Adapter', function() {
   const bannerRequest = [{
---FILE---
@@ -13,7 +13,7 @@ const DEFAULT_TIMEOUT = 1000;
 const BID_HOST = 'https://mweb-hb.presage.io/api/header-bidding-request';
 const TIMEOUT_MONITORING_HOST = 'https://ms-ads-monitoring-events.presage.io';
 const MS_COOKIE_SYNC_DOMAIN = 'https://ms-cookie-sync.presage.io';
-const ADAPTER_VERSION = '2.0.3';
+const ADAPTER_VERSION = '2.0.4';
 
 export const ortbConverterProps = {
   context: {
@@ -36,9 +36,6 @@ export const ortbConverterProps = {
     const bidWithAssetKey = bidderRequest.bids.find(bid => Boolean(deepAccess(bid, 'params.assetKey', false)));
     if (bidWithAssetKey) deepSetValue(req, 'site.id', bidWithAssetKey.params.assetKey);
 
-    const bidWithUserIds = bidderRequest.bids.find(bid => Boolean(bid.userId));
-    if (bidWithUserIds) deepSetValue(req, 'user.ext.uids', bidWithUserIds.userId);
-
     return req;
   },
 
---FILE---
@@ -167,6 +167,7 @@ const buildRequests = (validBidRequests, bidderRequest) => {
       usp: bidderRequest.uspConsent || '',
       coppa: !!config.getConfig('coppa'),
       videoContext: videoContext || '',
+      multiBidsSupport: 1,
       bcat: ortb2.bcat || bid.params.bcat || [],
       badv: ortb2.badv || bid.params.badv || [],
       bapp: ortb2.bapp || bid.params.bapp || [],
@@ -203,71 +204,75 @@ const render = (bid) => {
 
 const interpretResponse = (serverResponse, bidRequest) => {
   try {
-    let responseBody = serverResponse.body;
-    if (!responseBody) return;
-    if (responseBody.mediaType === 'video') {
-      responseBody.ad = responseBody.vastUrl || responseBody.vastXml;
-      const videoContext = bidRequest.data.videoContext;
-
-      if (videoContext === OUTSTREAM) {
-        try {
-          const renderer = Renderer.install({
-            id: bidRequest.bidId,
-            adunitcode: bidRequest.tagId,
-            loaded: false,
-            config: responseBody.mediaType,
-            url: responseBody.meta.rendererUrl
-          });
-          renderer.setRender(render);
-
-          responseBody.renderer = renderer;
-        } catch (e) {
-          responseBody.ad = responseBody.vastUrl || responseBody.vastXml;
-          logError(BIDDER_CODE + ': error while installing renderer to show outstream ad');
+    let responseBodies = serverResponse.body;
+    if (!Array.isArray(responseBodies) || responseBodies.length === 0) return;
+
+    const bids = [];
+
+    for (let responseBody of responseBodies) {
+      if (!responseBody) continue;
+      if (responseBody.mediaType === 'video') {
+        responseBody.ad = responseBody.vastUrl || responseBody.vastXml;
+        const videoContext = bidRequest.data.videoContext;
+
+        if (videoContext === OUTSTREAM) {
+          try {
+            const renderer = Renderer.install({
+              id: bidRequest.bidId,
+              adunitcode: bidRequest.tagId,
+              loaded: false,
+              config: responseBody.mediaType,
+              url: responseBody.meta.rendererUrl
+            });
+            renderer.setRender(render);
+
+            responseBody.renderer = renderer;
+          } catch (e) {
+            responseBody.ad = responseBody.vastUrl || responseBody.vastXml;
+            logError(BIDDER_CODE + ': error while installing renderer to show outstream ad');
+          }
         }
       }
-    }
-    const bid = {
-      ad: responseBody.ad,
-      renderer: responseBody.renderer,
-      mediaType: responseBody.mediaType,
-      requestId: responseBody.requestId,
-      cpm: responseBody.cpm,
-      currency: responseBody.currency,
-      width: responseBody.width,
-      height: responseBody.height,
-      creativeId: responseBody.creativeId,
-      netRevenue: responseBody.netRevenue,
-      ttl: responseBody.ttl,
-      meta: {
-        mediaType: responseBody.meta.mediaType,
-        rendererUrl: responseBody.meta.rendererUrl,
-        advertiserDomains: responseBody.meta.advertiserDomains,
-        advertiserId: responseBody.meta.advertiserId,
-        advertiserName: responseBody.meta.advertiserName,
-        agencyId: responseBody.meta.agencyId,
-        agencyName: responseBody.meta.agencyName,
-        brandId: responseBody.meta.brandId,
-        brandName: responseBody.meta.brandName,
-        dchain: responseBody.meta.dchain,
-        networkId: responseBody.meta.networkId,
-        networkName: responseBody.meta.networkName,
-        primaryCatId: responseBody.meta.primaryCatId,
-        secondaryCatIds: responseBody.meta.secondaryCatIds
+      const bid = {
+        ad: responseBody.ad,
+        renderer: responseBody.renderer,
+        mediaType: responseBody.mediaType,
+        requestId: responseBody.requestId,
+        cpm: responseBody.cpm,
+        currency: responseBody.currency,
+        width: responseBody.width,
+        height: responseBody.height,
+        creativeId: responseBody.creativeId,
+        netRevenue: responseBody.netRevenue,
+        ttl: responseBody.ttl,
+        meta: {
+          mediaType: responseBody.meta.mediaType,
+          rendererUrl: responseBody.meta.rendererUrl,
+          advertiserDomains: responseBody.meta.advertiserDomains,
+          advertiserId: responseBody.meta.advertiserId,
+          advertiserName: responseBody.meta.advertiserName,
+          agencyId: responseBody.meta.agencyId,
+          agencyName: responseBody.meta.agencyName,
+          brandId: responseBody.meta.brandId,
+          brandName: responseBody.meta.brandName,
+          dchain: responseBody.meta.dchain,
+          networkId: responseBody.meta.networkId,
+          networkName: responseBody.meta.networkName,
+          primaryCatId: responseBody.meta.primaryCatId,
+          secondaryCatIds: responseBody.meta.secondaryCatIds
+        }
+      };
+      if (responseBody.vastUrl) {
+        bid.vastUrl = responseBody.vastUrl;
+      } else if (responseBody.vastXml) {
+        bid.vastXml = responseBody.vastXml;
       }
-    };
-    if (responseBody.vastUrl) {
-      bid.vastUrl = responseBody.vastUrl;
-    } else if (responseBody.vastXml) {
-      bid.vastXml = responseBody.vastXml;
-    }
 
-    const bids = [];
-
-    if (isBidResponseValid(bid)) {
-      bids.push(bid);
-    } else {
-      logError(BIDDER_CODE + ': server returns invalid response');
+      if (isBidResponseValid(bid)) {
+        bids.push(bid);
+      } else {
+        logError(BIDDER_CODE + ': server returns invalid response');
+      }
     }
 
     return bids;
@@ -280,7 +285,7 @@ const interpretResponse = (serverResponse, bidRequest) => {
 function getUserSyncs(syncOptions, responses, gdprConsent, uspConsent) {
   if (syncOptions.iframeEnabled || syncOptions.pixelEnabled) {
     const pixelType = syncOptions.pixelEnabled ? 'image' : 'iframe';
-    const urls = deepAccess(responses, '0.body.pixels') || COOKIE_SYNC_FALLBACK_URLS;
+    const urls = deepAccess(responses, '0.body.0.pixels') || COOKIE_SYNC_FALLBACK_URLS;
 
     return [].concat(urls).map(url => ({
       type: pixelType,
---FILE---
@@ -53,10 +53,10 @@
     "@babel/register": "^7.24.6",
     "@eslint/compat": "^1.2.7",
     "@types/google-publisher-tag": "^1.20250210.0",
-    "@wdio/browserstack-service": "^9.0.5",
-    "@wdio/cli": "^9.0.5",
+    "@wdio/browserstack-service": "^9.15.0",
+    "@wdio/cli": "^9.15.0",
     "@wdio/concise-reporter": "^8.29.0",
-    "@wdio/local-runner": "^9.0.5",
+    "@wdio/local-runner": "^9.15.0",
     "@wdio/mocha-framework": "^9.12.6",
     "@wdio/spec-reporter": "^8.29.0",
     "assert": "^2.0.0",
@@ -123,6 +123,7 @@
     "videojs-contrib-ads": "^6.9.0",
     "videojs-ima": "^2.3.0",
     "videojs-playlist": "^5.0.0",
+    "webdriver": "^9.15.0",
     "webdriverio": "^9.0.9",
     "webpack": "^5.70.0",
     "webpack-bundle-analyzer": "^4.5.0",
---FILE---
@@ -12,7 +12,7 @@ const utils = {
   },
   switchFrame: async function(frameRef) {
     let iframe = await $(frameRef);
-    browser.switchToFrame(iframe);
+    browser.switchFrame(iframe);
   },
   async loadAndWaitForElement(url, selector, pause = 3000, timeout = DEFAULT_TIMEOUT, retries = 3, attempt = 1) {
     await browser.url(url);
---FILE---
@@ -1,6 +1,6 @@
 import * as ajax from 'src/ajax.js';
 import { expect } from 'chai';
-import { spec } from 'modules/fanAdapter.js';
+import { spec } from 'modules/fanBidAdapter.js';
 import { newBidder } from 'src/adapters/bidderFactory.js';
 import { BANNER, NATIVE } from 'src/mediaTypes.js';
 
---FILE---
@@ -713,14 +713,13 @@ describe('OguryBidAdapter', () => {
 
       expect(dataRequest.user).to.deep.equal({
         ext: {
-          ...ortb2.user.ext,
-          uids: bidRequests[0].userId
+          ...ortb2.user.ext
         }
       });
 
       expect(dataRequest.ext).to.deep.equal({
         prebidversion: '$prebid.version$',
-        adapterversion: '2.0.3'
+        adapterversion: '2.0.4'
       });
 
       expect(dataRequest.device).to.deep.equal({
@@ -777,15 +776,6 @@ describe('OguryBidAdapter', () => {
       expect(request.data.site.id).to.be.an('undefined');
     });
 
-    it('should not set user.ext.uids when userId is not present', () => {
-      const bidderRequest = utils.deepClone(bidderRequestBase);
-      const validBidRequests = bidderRequest.bids;
-      delete validBidRequests[0].userId;
-
-      const request = spec.buildRequests(validBidRequests, bidderRequest);
-      expect(request.data.user.ext.uids).to.be.an('undefined');
-    });
-
     it('should handle bidFloor undefined', () => {
       const bidderRequest = utils.deepClone(bidderRequestBase);
       const validBidRequests = bidderRequest.bids;
---FILE---
@@ -160,6 +160,11 @@ describe('vidoomyBidAdapter', function() {
       expect('' + request[1].data.pid).to.equal('456456');
     });
 
+    it('should send multiBidsSupport parameters', function () {
+      expect('' + request[0].data.multiBidsSupport).to.equal('1');
+      expect('' + request[1].data.multiBidsSupport).to.equal('1');
+    });
+
     it('should send schain parameter in serialized form', function () {
       const serializedForm = '1.0,1!exchange1.com,1234%21abcd,1,bid-request-1,publisher%2C%20Inc.,publisher.com!exchange2.com,abcd,1,,,!exchange2.com,abcd,1,bid-request-2,intermediary,intermediary.com'
       expect(request[0].data).to.include.any.keys('schain');
@@ -276,7 +281,7 @@ describe('vidoomyBidAdapter', function() {
 
   describe('interpretResponse', function () {
     const serverResponseVideo = {
-      body: {
+      body: [{
         'vastUrl': 'https:\/\/vpaid.vidoomy.com\/demo-ad\/tag.xml',
         'mediaType': 'video',
         'requestId': '123123',
@@ -304,11 +309,40 @@ describe('vidoomyBidAdapter', function() {
           'primaryCatId': 'IAB3-1',
           'secondaryCatIds': null
         }
-      }
+      },
+      {
+        'vastUrl': 'https:\/\/vpaid.vidoomy.com\/demo-ad-two\/tag.xml',
+        'mediaType': 'video',
+        'requestId': '102030',
+        'cpm': 5.265,
+        'currency': 'USD',
+        'width': 10,
+        'height': 400,
+        'creativeId': '112233',
+        'dealId': '23cb20aa264b72c',
+        'netRevenue': true,
+        'ttl': 80,
+        'meta': {
+          'mediaType': 'video',
+          'rendererUrl': 'https:\/\/vpaid.vidoomy.com\/outstreamplayer\/bundle.js',
+          'advertiserDomains': ['vidoomy.com'],
+          'advertiserId': 123,
+          'advertiserName': 'Vidoomy',
+          'agencyId': null,
+          'agencyName': null,
+          'brandId': null,
+          'brandName': null,
+          'dchain': null,
+          'networkId': null,
+          'networkName': null,
+          'primaryCatId': 'IAB3-1',
+          'secondaryCatIds': null
+        }
+      }]
     }
 
     const serverResponseBanner = {
-      body: {
+      body: [{
         'ad': '<iframe src=\'https:\/\/vidoomy.com\/render\/ad.html\' width=\'300\' height=\'250\' frameborder=\'0\' scrolling=\'no\' marginheight=\'0\' marginwidth=\'0\' topmargin=\'0\' leftmargin=\'0\'><\/iframe>',
         'mediaType': 'banner',
         'requestId': '123123',
@@ -336,10 +370,39 @@ describe('vidoomyBidAdapter', function() {
           'secondaryCatIds': null
         },
         'pixels': PIXELS
-      }
+      },
+      {
+        'ad': '<iframe src=\'https:\/\/vidoomy.com\/render\/ad.html\' width=\'400\' height=\'500\' frameborder=\'0\' scrolling=\'no\' marginheight=\'0\' marginwidth=\'0\' topmargin=\'0\' leftmargin=\'0\'><\/iframe>',
+        'mediaType': 'banner',
+        'requestId': '102030',
+        'cpm': 5.94,
+        'currency': 'USD',
+        'width': 350,
+        'height': 400,
+        'creativeId': '11223344',
+        'dealId': '230aa095cea76b',
+        'netRevenue': true,
+        'ttl': 60,
+        'meta': {
+          'mediaType': 'banner',
+          'advertiserDomains': ['vidoomy.com'],
+          'advertiserId': 123,
+          'advertiserName': 'Vidoomy',
+          'agencyId': null,
+          'agencyName': null,
+          'brandId': null,
+          'brandName': null,
+          'dchain': null,
+          'networkId': null,
+          'networkName': null,
+          'primaryCatId': 'IAB3-1',
+          'secondaryCatIds': null
+        },
+        'pixels': PIXELS
+      }]
     }
 
-    it('should get the correct bid response for outstream video, with renderer, an url in ad, and same requestId', function () {
+    it('should get the correct bids responses for outstream video, with renderer, an url in ad, and same requestId', function () {
       const bidRequest = {
         data: {
           videoContext: 'outstream'
@@ -349,15 +412,24 @@ describe('vidoomyBidAdapter', function() {
       let result = spec.interpretResponse(serverResponseVideo, bidRequest);
 
       expect(result[0].renderer).to.not.be.undefined;
-      expect(result[0].ad).to.equal(serverResponseVideo.body.vastUrl);
-      expect(result[0].requestId).to.equal(serverResponseVideo.body.requestId);
+      expect(result[0].ad).to.equal(serverResponseVideo.body[0].vastUrl);
+      expect(result[1].requestId).to.equal(serverResponseVideo.body[1].requestId);
+    });
+
+    it('should get the correct bids responses for banner with same requestId ', function () {
+      const bidRequest = {};
+      let result = spec.interpretResponse(serverResponseBanner, bidRequest);
+
+      expect(result[0].requestId).to.equal(serverResponseBanner.body[0].requestId);
+      expect(result[1].requestId).to.equal(serverResponseBanner.body[1].requestId);
     });
 
-    it('should get the correct bid response for banner with same requestId', function () {
+    it('should get the correct bids responses for banner with same creativeId ', function () {
       const bidRequest = {};
       let result = spec.interpretResponse(serverResponseBanner, bidRequest);
 
-      expect(result[0].requestId).to.equal(serverResponseBanner.body.requestId);
+      expect(result[0].creativeId).to.equal(serverResponseBanner.body[0].creativeId);
+      expect(result[1].creativeId).to.equal(serverResponseBanner.body[1].creativeId);
     });
 
     it('should sync user cookies', function () {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description only mentions "partial fix" without describing the extensive refactoring work across 41 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Minimal description omits details about filename alignment, alias additions, and functional changes.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Description is extremely brief and doesn't capture the scope of changes including file renaming, alias additions, test updates, and functional modifications.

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

Description only states "partial fix to #13370" but the PR contains extensive refactoring: renaming 41 files to align with bidder codes, adding aliases to multiple adapters, updating all test imports, implementing multi-bid support, and updating dependencies.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
