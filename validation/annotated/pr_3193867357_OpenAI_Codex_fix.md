# PR Annotation: 3193867357

## 📊 PR Metadata

- **PR ID:** 3193867357
- **PR Number:** #13490
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13490

## 📈 Code Change Statistics

- **Files Changed:** 302
  - Source files: 49
  - Test files: 1
  - Doc files: 3
  - Config files: 249
- **Lines:** +8173 / -7012 (total churn: 15185)
- **File types:** .json:244|.js:39|.ts:6|.yml:5|.md:3

---

## 📝 PR Title

```
UserId Module: dedupe secureSignalProviders
```

## 📄 PR Description (Body)

```
prevent dupe registrations, redo of #13467 
```

---

## 📁 Files Changed

modules/userId/index.ts|test/spec/modules/userId_spec.js|.circleci/config.yml|.github/release-drafter.yml|.github/workflows/run-unit-tests.yml|.github/workflows/test-chunk.yml|.github/workflows/test.yml|PR_REVIEW.md|README.md|RELEASE_SCHEDULE.md|babelConfig.js|eslint.config.js|features.json|gulp.precompilation.js|gulpHelpers.js|gulpfile.js|integrationExamples/gpt/id_lift_measurement.html|integrationExamples/gpt/x-domain/creative.html|integrationExamples/reviewerTools/index.html|libraries/advangUtils/index.js|libraries/analyticsAdapter/AnalyticsAdapter.ts|libraries/appnexusUtils/anKeywords.js|libraries/appnexusUtils/anUtils.js|libraries/asteriobidUtils/asteriobidUtils.js|libraries/audUtils/bidderUtils.js|libraries/blueUtils/bidderUtils.js|libraries/braveUtils/buildAndInterpret.js|libraries/braveUtils/index.js|libraries/chunk/chunk.js|libraries/consentManagement/cmUtils.ts|libraries/dspxUtils/bidderUtils.js|libraries/fpdUtils/deviceInfo.js|libraries/gptUtils/gptUtils.js|libraries/greedy/greedyPromise.js|libraries/liveIntentId/externalIdSystem.js|libraries/medianetUtils/utils.js|libraries/nexverseUtils/index.js|libraries/nexx360Utils/index.js|libraries/ortb2.5Translator/translator.js|libraries/ortbConverter/converter.ts|libraries/pbsExtensions/processors/params.js|libraries/precisoUtils/bidUtils.js|libraries/precisoUtils/bidUtilsCommon.js|libraries/riseUtils/constants.js|libraries/riseUtils/index.js|libraries/sizeUtils/sizeUtils.js|libraries/sizeUtils/tranformSize.js|libraries/storageDisclosure/summary.mjs|libraries/teqblazeUtils/bidderUtils.js|libraries/uid2IdSystemShared/uid2IdSystem_shared.js|libraries/urlUtils/urlUtils.js|libraries/urlUtils/urlUtils.ts|libraries/userSyncUtils/userSyncUtils.js|libraries/vastTrackers/vastTrackers.js|libraries/vidazooUtils/bidderUtils.js|libraries/video/constants/events.ts|libraries/viewport/viewport.js|libraries/xeUtils/bidderUtils.js|metadata/compileMetadata.mjs|metadata/modules.json|metadata/modules/33acrossBidAdapter.json|metadata/modules/33acrossIdSystem.json|metadata/modules/acuityadsBidAdapter.json|metadata/modules/adagioBidAdapter.json|metadata/modules/adagioRtdProvider.json|metadata/modules/addefendBidAdapter.json|metadata/modules/adfBidAdapter.json|metadata/modules/adfusionBidAdapter.json|metadata/modules/adheseBidAdapter.json|metadata/modules/adkernelAdnBidAdapter.json|metadata/modules/adkernelBidAdapter.json|metadata/modules/admaticBidAdapter.json|metadata/modules/admixerBidAdapter.json|metadata/modules/admixerIdSystem.json|metadata/modules/adnowBidAdapter.json|metadata/modules/adnuntiusBidAdapter.json|metadata/modules/adnuntiusRtdProvider.json|metadata/modules/adotBidAdapter.json|metadata/modules/adponeBidAdapter.json|metadata/modules/adqueryBidAdapter.json|metadata/modules/adqueryIdSystem.json|metadata/modules/adrinoBidAdapter.json|metadata/modules/ads_interactiveBidAdapter.json|metadata/modules/adtargetBidAdapter.json|metadata/modules/adtelligentBidAdapter.json|metadata/modules/adtelligentIdSystem.json|metadata/modules/aduptechBidAdapter.json|metadata/modules/adyoulikeBidAdapter.json|metadata/modules/aidemBidAdapter.json|metadata/modules/airgridRtdProvider.json|metadata/modules/alkimiBidAdapter.json|metadata/modules/ampliffyBidAdapter.json|metadata/modules/amxBidAdapter.json|metadata/modules/amxIdSystem.json|metadata/modules/aniviewBidAdapter.json|metadata/modules/anonymisedRtdProvider.json|metadata/modules/appierBidAdapter.json|metadata/modules/appnexusBidAdapter.json|metadata/modules/appushBidAdapter.json|metadata/modules/apstreamBidAdapter.json|metadata/modules/audiencerunBidAdapter.json|metadata/modules/axisBidAdapter.json|metadata/modules/azerionedgeRtdProvider.json|metadata/modules/beopBidAdapter.json|metadata/modules/betweenBidAdapter.json|metadata/modules/bidmaticBidAdapter.json|metadata/modules/bidtheatreBidAdapter.json|metadata/modules/bliinkBidAdapter.json|metadata/modules/blockthroughBidAdapter.json|metadata/modules/blueBidAdapter.json|metadata/modules/bmsBidAdapter.json|metadata/modules/boldwinBidAdapter.json|metadata/modules/bridBidAdapter.json|metadata/modules/browsiBidAdapter.json|metadata/modules/bucksenseBidAdapter.json|metadata/modules/carodaBidAdapter.json|metadata/modules/categoryTranslation.json|metadata/modules/ccxBidAdapter.json|metadata/modules/ceeIdSystem.json|metadata/modules/chromeAiRtdProvider.json|metadata/modules/compassBidAdapter.json|metadata/modules/conceptxBidAdapter.json|metadata/modules/connatixBidAdapter.json|metadata/modules/connectIdSystem.json|metadata/modules/connectadBidAdapter.json|metadata/modules/contentexchangeBidAdapter.json|metadata/modules/conversantBidAdapter.json|metadata/modules/copper6sspBidAdapter.json|metadata/modules/cpmstarBidAdapter.json|metadata/modules/criteoBidAdapter.json|metadata/modules/criteoIdSystem.json|metadata/modules/cwireBidAdapter.json|metadata/modules/czechAdIdSystem.json|metadata/modules/dailymotionBidAdapter.json|metadata/modules/debugging.json|metadata/modules/deepintentBidAdapter.json|metadata/modules/deltaprojectsBidAdapter.json|metadata/modules/dianomiBidAdapter.json|metadata/modules/digitalMatterBidAdapter.json|metadata/modules/distroscaleBidAdapter.json|metadata/modules/docereeAdManagerBidAdapter.json|metadata/modules/docereeBidAdapter.json|metadata/modules/dspxBidAdapter.json|metadata/modules/e_volutionBidAdapter.json|metadata/modules/edge226BidAdapter.json|metadata/modules/equativBidAdapter.json|metadata/modules/eskimiBidAdapter.json|metadata/modules/etargetBidAdapter.json|metadata/modules/euidIdSystem.json|metadata/modules/exadsBidAdapter.json|metadata/modules/feedadBidAdapter.json|metadata/modules/fwsspBidAdapter.json|metadata/modules/gamoshiBidAdapter.json|metadata/modules/glomexBidAdapter.json|metadata/modules/goldbachBidAdapter.json|metadata/modules/greenbidsBidAdapter.json|metadata/modules/gridBidAdapter.json|metadata/modules/gumgumBidAdapter.json|metadata/modules/hadronIdSystem.json|metadata/modules/hadronRtdProvider.json|metadata/modules/holidBidAdapter.json|metadata/modules/humansecurityMalvDefenseRtdProvider.json|metadata/modules/hybridBidAdapter.json|metadata/modules/id5IdSystem.json|metadata/modules/identityLinkIdSystem.json|metadata/modules/illuminBidAdapter.json|metadata/modules/impactifyBidAdapter.json|metadata/modules/improvedigitalBidAdapter.json|metadata/modules/inmobiBidAdapter.json|metadata/modules/innityBidAdapter.json|metadata/modules/insticatorBidAdapter.json|metadata/modules/intentIqIdSystem.json|metadata/modules/invibesBidAdapter.json|metadata/modules/ipromBidAdapter.json|metadata/modules/ixBidAdapter.json|metadata/modules/justIdSystem.json|metadata/modules/justpremiumBidAdapter.json|metadata/modules/jwplayerBidAdapter.json|metadata/modules/kargoBidAdapter.json|metadata/modules/kubientBidAdapter.json|metadata/modules/kueezRtbBidAdapter.json|metadata/modules/limelightDigitalBidAdapter.json|metadata/modules/liveIntentIdSystem.json|metadata/modules/liveIntentRtdProvider.json|metadata/modules/livewrappedBidAdapter.json|metadata/modules/loopmeBidAdapter.json|metadata/modules/lotamePanoramaIdSystem.json|metadata/modules/luceadBidAdapter.json|metadata/modules/luponmediaBidAdapter.json|metadata/modules/madvertiseBidAdapter.json|metadata/modules/marsmediaBidAdapter.json|metadata/modules/mediaConsortiumBidAdapter.json|metadata/modules/mediaforceBidAdapter.json|metadata/modules/mediafuseBidAdapter.json|metadata/modules/mediagoBidAdapter.json|metadata/modules/mediakeysBidAdapter.json|metadata/modules/medianetBidAdapter.json|metadata/modules/mediasquareBidAdapter.json|metadata/modules/mgidBidAdapter.json|metadata/modules/mgidRtdProvider.json|metadata/modules/mgidXBidAdapter.json|metadata/modules/minutemediaBidAdapter.json|metadata/modules/missenaBidAdapter.json|metadata/modules/mobianRtdProvider.json|metadata/modules/mobilefuseBidAdapter.json|metadata/modules/mobkoiBidAdapter.json|metadata/modules/mobkoiIdSystem.json|metadata/modules/nativeryBidAdapter.json|metadata/modules/nativoBidAdapter.json|metadata/modules/newspassidBidAdapter.json|metadata/modules/nextMillenniumBidAdapter.json|metadata/modules/nextrollBidAdapter.json|metadata/modules/nexx360BidAdapter.json|metadata/modules/nobidBidAdapter.json|metadata/modules/nodalsAiRtdProvider.json|metadata/modules/novatiqIdSystem.json|metadata/modules/oguryBidAdapter.json|metadata/modules/omsBidAdapter.json|metadata/modules/onetagBidAdapter.json|metadata/modules/openwebBidAdapter.json|metadata/modules/openxBidAdapter.json|metadata/modules/operaadsBidAdapter.json|metadata/modules/oprxBidAdapter.json|metadata/modules/optidigitalBidAdapter.json|metadata/modules/optoutBidAdapter.json|metadata/modules/orbidderBidAdapter.json|metadata/modules/outbrainBidAdapter.json|metadata/modules/ozoneBidAdapter.json|metadata/modules/pairIdSystem.json|metadata/modules/performaxBidAdapter.json|metadata/modules/pgamsspBidAdapter.json|metadata/modules/pixfutureBidAdapter.json|metadata/modules/playdigoBidAdapter.json|metadata/modules/prebid-core.json|metadata/modules/precisoBidAdapter.json|metadata/modules/prismaBidAdapter.json|metadata/modules/programmaticXBidAdapter.json|metadata/modules/proxistoreBidAdapter.json|metadata/modules/publinkIdSystem.json|metadata/modules/pubmaticBidAdapter.json|metadata/modules/pubmaticIdSystem.json|metadata/modules/pulsepointBidAdapter.json|metadata/modules/pwbidBidAdapter.json|metadata/modules/qtBidAdapter.json|metadata/modules/quantcastBidAdapter.json|metadata/modules/quantcastIdSystem.json|metadata/modules/r2b2BidAdapter.json|metadata/modules/raynRtdProvider.json|metadata/modules/readpeakBidAdapter.json|metadata/modules/relayBidAdapter.json|metadata/modules/relevantdigitalBidAdapter.json|metadata/modules/resetdigitalBidAdapter.json|metadata/modules/responsiveAdsBidAdapter.json|metadata/modules/retailspotBidAdapter.json|metadata/modules/revcontentBidAdapter.json|metadata/modules/rhythmoneBidAdapter.json|metadata/modules/richaudienceBidAdapter.json|metadata/modules/riseBidAdapter.json|metadata/modules/rixengineBidAdapter.json|metadata/modules/robustAppsBidAdapter.json|metadata/modules/rtbhouseBidAdapter.json|metadata/modules/rubiconBidAdapter.json|metadata/modules/scatteredBidAdapter.json|metadata/modules/seedingAllianceBidAdapter.json|metadata/modules/seedtagBidAdapter.json|metadata/modules/semantiqRtdProvider.json|metadata/modules/setupadBidAdapter.json|metadata/modules/sharedIdSystem.json|metadata/modules/sharethroughBidAdapter.json|metadata/modules/showheroes-bsBidAdapter.json|metadata/modules/silvermobBidAdapter.json|metadata/modules/sirdataRtdProvider.json|metadata/modules/slimcutBidAdapter.json|metadata/modules/smaatoBidAdapter.json|metadata/modules/smartadserverBidAdapter.json|metadata/modules/smartxBidAdapter.json|metadata/modules/smartyadsBidAdapter.json|metadata/modules/smilewantedBidAdapter.json|metadata/modules/snigelBidAdapter.json|metadata/modules/sonaradsBidAdapter.json|metadata/modules/sonobiBidAdapter.json|metadata/modules/sovrnBidAdapter.json|metadata/modules/sparteoBidAdapter.json|metadata/modules/ssmasBidAdapter.json|metadata/modules/sspBCBidAdapter.json|metadata/modules/stackadaptBidAdapter.json|metadata/modules/startioBidAdapter.json|metadata/modules/stroeerCoreBidAdapter.json|metadata/modules/stvBidAdapter.json|metadata/modules/sublimeBidAdapter.json|metadata/modules/taboolaBidAdapter.json|metadata/modules/taboolaIdSystem.json|metadata/modules/tappxBidAdapter.json|metadata/modules/targetVideoBidAdapter.json|metadata/modules/teadsBidAdapter.json|metadata/modules/teadsIdSystem.json|metadata/modules/tealBidAdapter.json|metadata/modules/themoneytizerBidAdapter.json|metadata/modules/tncIdSystem.json|metadata/modules/topicsFpdModule.json|metadata/modules/tripleliftBidAdapter.json|metadata/modules/ttdBidAdapter.json

---

## 🔧 Code Patches (Full Diffs)

@@ -702,18 +702,22 @@ function registerSignalSources() {
   if (!isGptPubadsDefined()) {
     return;
   }
-  window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
+  const providers = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
+  const existingIds = new Set((providers as any[]).map((p: any) => p.id));
   const encryptedSignalSources = config.getConfig('userSync.encryptedSignalSources');
   if (encryptedSignalSources) {
     const registerDelay = encryptedSignalSources.registerDelay || 0;
     setTimeout(() => {
       encryptedSignalSources['sources'] && encryptedSignalSources['sources'].forEach(({ source, encrypt, customFunc }) => {
-        source.forEach((src) => {
-          window.googletag.secureSignalProviders.push({
-            id: src,
-            collectorFunction: () => getEncryptedEidsForSource(src, encrypt, customFunc)
+          source.forEach((src) => {
+            if (!existingIds.has(src)) {
+              providers.push({
+                id: src,
+                collectorFunction: () => getEncryptedEidsForSource(src, encrypt, customFunc)
+              });
+              existingIds.add(src);
+            }
           });
-        });
       })
     }, registerDelay)
   } else {
@@ -783,7 +787,7 @@ export function getConsentHash() {
     bytes.push(String.fromCharCode(hash & 255));
     hash = hash >>> 8;
   }
-  return btoa(bytes.join());
+  return btoa(bytes.join(''));
 }
 
 function consentChanged(submodule) {
---FILE---
@@ -2627,6 +2627,27 @@ describe('User ID', function () {
       it('pbjs.registerSignalSources should be defined', () => {
         expect(typeof (getGlobal()).registerSignalSources).to.equal('function');
       });
+
+      it('does not add duplicate secureSignalProviders', function () {
+        const clock = sinon.useFakeTimers();
+        mockGpt.reset();
+        window.googletag.secureSignalProviders = [];
+        init(config);
+        config.setConfig({
+          userSync: {
+            encryptedSignalSources: {
+              registerDelay: 0,
+              sources: [{source: ['pubcid.org'], encrypt: false}]
+            }
+          }
+        });
+        getGlobal().registerSignalSources();
+        clock.tick(0);
+        getGlobal().registerSignalSources();
+        clock.tick(0);
+        expect(window.googletag.secureSignalProviders.length).to.equal(1);
+        clock.restore();
+      });
     })
 
     describe('Call getEncryptedEidsForSource to get encrypted Eids for source', function() {
---FILE---
@@ -2,6 +2,7 @@
  * This module adds User ID support to prebid.js
  * @module modules/userId
  */
+/// <reference types="google-publisher-tag" />
 
 import {config} from '../../src/config.js';
 import * as events from '../../src/events.js';
@@ -702,7 +703,7 @@ function registerSignalSources() {
   if (!isGptPubadsDefined()) {
     return;
   }
-  const providers = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
+  const providers: googletag.secureSignals.SecureSignalProvider[] | googletag.secureSignals.SecureSignalProvidersArray = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
   const existingIds = new Set((providers as any[]).map((p: any) => p.id));
   const encryptedSignalSources = config.getConfig('userSync.encryptedSignalSources');
   if (encryptedSignalSources) {
---FILE---
@@ -2,6 +2,7 @@
  * This module adds User ID support to prebid.js
  * @module modules/userId
  */
+/// <reference types="google-publisher-tag" />
 
 import {config} from '../../src/config.js';
 import * as events from '../../src/events.js';
@@ -702,7 +703,7 @@ function registerSignalSources() {
   if (!isGptPubadsDefined()) {
     return;
   }
-  const providers = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
+  const providers: googletag.secureSignals.SecureSignalProvider[] | googletag.secureSignals.SecureSignalProvidersArray = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
   const existingIds = new Set((providers as any[]).map((p: any) => p.id));
   const encryptedSignalSources = config.getConfig('userSync.encryptedSignalSources');
   if (encryptedSignalSources) {
---FILE---
@@ -1,111 +1,12 @@
-# Javascript Node CircleCI 2.0 configuration file
-#
-# Check https://circleci.com/docs/2.0/language-javascript/ for more details
-#
-
-aliases:
-  - &environment
-      docker:
-        # specify the version you desire here
-        - image: cimg/node:20.14.0
-      resource_class: medium
-        # Specify service dependencies here if necessary
-        # CircleCI maintains a library of pre-built images
-        # documented at https://circleci.com/docs/2.0/circleci-images/
-        # - image: circleci/mongo:3.4.4
-      working_directory: ~/Prebid.js
-
-  - &restore_dep_cache
-      keys:
-        - v1-dependencies-{{ checksum "package.json" }}
-
-  - &restore_babel_cache
-      keys:
-        - v1-babel-cache-{{ checksum "package.json" }}
-
-  - &save_dep_cache
-      paths:
-        - node_modules
-      key: v1-dependencies-{{ checksum "package.json" }}
-
-  - &save_babel_cache
-      paths:
-        - .cache
-      key: v1-babel-cache-{{ checksum "package.json" }}
-
-  - &install
-      name: Install gulp cli
-      command: sudo npm install -g gulp-cli
-
-  - &run_unit_test
-      name: BrowserStack testing
-      command: gulp test --browserstack --nolintfix --nolint
-
-  - &run_endtoend_test
-      name: BrowserStack End to end testing
-      command: gulp e2e-test
-
-  - &unit_test_steps
-    - checkout
-    - restore_cache: *restore_dep_cache
-    - restore_cache: *restore_babel_cache
-    - run: npm ci
-    - save_cache: *save_dep_cache
-    - save_cache: *save_babel_cache
-    - run: *install
-    - run: *run_unit_test
-
-  - &endtoend_test_steps
-    - checkout
-    - restore_cache: *restore_dep_cache
-    - restore_cache: *restore_babel_cache
-    - run: npm install
-    - save_cache: *save_dep_cache
-    - save_cache: *save_babel_cache
-    - run: *install
-    - run: *run_endtoend_test
-
-version: 2
+version: 2.1
 jobs:
-  build:
-    <<: *environment
-    steps: *unit_test_steps
-    serial-group: "browserstack"
-
-  lint:
-    <<: *environment
+  noop:
+    docker:
+      - image: cimg/base:stable
     steps:
-      - checkout
-      - restore_cache: *restore_dep_cache
-      - run: npm ci
-      - save_cache: *save_dep_cache
-      - restore_cache:
-          keys:
-            - eslint-cache-{{ checksum "package-lock.json" }}-{{ checksum "eslint.config.js" }}-{{ checksum ".gitignore" }}
-      - run:
-          name: 'Run ESLint'
-          command: echo 'linting ...' && npx eslint --cache --cache-strategy content
-      - save_cache:
-          key: eslint-cache-{{ checksum "package-lock.json" }}-{{ checksum "eslint.config.js" }}-{{ checksum ".gitignore" }}
-          paths:
-            - .eslintcache
-
-  e2etest:
-    <<: *environment
-    steps: *endtoend_test_steps
-    serial-group: "browserstack"
-
+      - run: echo "CircleCI build skipped - using GitHub Actions. This job can be removed once 9.x is no longer supported."
 workflows:
   version: 2
-  commit:
+  default:
     jobs:
-      - lint
-      - build:
-          requires:
-            - lint
-      - e2etest:
-          requires:
-            - build
-
-experimental:
-  pipelines: true
+      - noop
---FILE---
@@ -8,13 +8,13 @@ autolabeler:
 categories:
   - title: '🚀 New Features'
     label: 'feature'
-  - title: '🛠 Maintenance'
-    label: 'maintenance'    
   - title: '🐛 Bug Fixes'
     labels:
       - 'fix'
       - 'bugfix'
-      - 'bug'      
+      - 'bug'
+  - title: '🛠 Maintenance'
+    labels: []
 change-template: '- $TITLE (#$NUMBER)'
 version-resolver:
   major:
---FILE---
@@ -0,0 +1,101 @@
+name: Run unit tests
+on:
+  workflow_call:
+    inputs:
+      build-cmd:
+        description: Build command, run once
+        required: true
+        type: string
+      test-cmd:
+        description: Test command, run once per chunk
+        required: true
+        type: string
+      serialize:
+        description: If true, allow only one concurrent chunk (see note on concurrency below)
+        required: false
+        type: boolean
+    outputs:
+      wdir:
+        description: Cache key for the working directory after running tests
+        value: ${{ jobs.chunk-4.outputs.wdir }}
+    secrets:
+      BROWSERSTACK_USER_NAME:
+        description: "Browserstack user name"
+      BROWSERSTACK_ACCESS_KEY:
+        description: "Browserstack access key"
+
+jobs:
+  build:
+    name: Build
+    runs-on: ubuntu-latest
+    timeout-minutes: 5
+    steps:
+      - name: Set up Node.js
+        uses: actions/setup-node@v4
+        with:
+          node-version: '20'
+
+      - name: Fetch source
+        uses: actions/cache/restore@v4
+        with:
+          path: .
+          key: source-${{ github.run_id }}
+          fail-on-cache-miss: true
+
+      - name: Build
+        run: ${{ inputs.build-cmd }}
+
+      - name: Cache build output
+        uses: actions/cache/save@v4
+        with:
+          path: .
+          key: build-${{ inputs.build-cmd }}-${{ github.run_id }}
+
+  chunk-1:
+    needs: build
+    name: Run tests (chunk 1 of 4)
+    uses: ./.github/workflows/test-chunk.yml
+    with:
+      chunk-no: 1
+      wdir: build-${{ inputs.build-cmd }}-${{ github.run_id }}
+      cmd: ${{ inputs.test-cmd }}
+      serialize: ${{ inputs.serialize }}
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+  chunk-2:
+    name: Run tests (chunk 2 of 4)
+    needs: chunk-1
+    uses: ./.github/workflows/test-chunk.yml
+    with:
+      chunk-no: 2
+      wdir: ${{ needs.chunk-1.outputs.wdir }}
+      cmd: ${{ inputs.test-cmd }}
+      serialize: ${{ inputs.serialize }}
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+  chunk-3:
+    name: Run tests (chunk 3 of 4)
+    needs: chunk-2
+    uses: ./.github/workflows/test-chunk.yml
+    with:
+      chunk-no: 3
+      wdir: ${{ needs.chunk-2.outputs.wdir }}
+      cmd: ${{ inputs.test-cmd }}
+      serialize: ${{ inputs.serialize }}
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+  chunk-4:
+    name: Run tests (chunk 4 of 4)
+    needs: chunk-3
+    uses: ./.github/workflows/test-chunk.yml
+    with:
+      chunk-no: 4
+      wdir: ${{ needs.chunk-3.outputs.wdir }}
+      cmd: ${{ inputs.test-cmd }}
+      serialize: ${{ inputs.serialize }}
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
---FILE---
@@ -0,0 +1,70 @@
+name: Test chunk
+on:
+  workflow_call:
+    inputs:
+      serialize:
+        required: false
+        type: boolean
+      cmd:
+        required: true
+        type: string
+      chunk-no:
+        required: true
+        type: number
+      wdir:
+        required: true
+        type: string
+    outputs:
+      wdir:
+        description: "Cache key for the working directory after running tests"
+        value: test-${{ inputs.cmd }}-${{ inputs.chunk-no }}-${{ github.run_id }}
+    secrets:
+      BROWSERSTACK_USER_NAME:
+        description: "Browserstack user name"
+      BROWSERSTACK_ACCESS_KEY:
+        description: "Browserstack access key"
+
+concurrency:
+  # The following generates 'browserstack-<run_id>' when inputs.serialize is true, and a hopefully unique ID otherwise
+  # Ideally we'd like to serialize browserstack access across all workflows, but github's max queue length is only 1
+  # (cfr. https://github.com/orgs/community/discussions/12835)
+  # so we add the run_id to serialize only within one push / pull request (which has the effect of queueing e2e and unit tests)
+  group: ${{ inputs.serialize && 'browser' || github.run_id }}${{ inputs.serialize && 'stack' || inputs.cmd }}-${{ github.run_id }}
+  cancel-in-progress: false
+
+jobs:
+  test:
+    name: "Test chunk ${{ inputs.chunk-no }}"
+    env:
+      BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+      TEST_CHUNKS: 4
+      TEST_CHUNK: ${{ inputs.chunk-no }}
+    runs-on: ubuntu-latest
+    steps:
+      - name: Set up Node.js
+        uses: actions/setup-node@v4
+        with:
+          node-version: '20'
+
+      - name: Restore working directory
+        id: restore-dir
+        uses: actions/cache/restore@v4
+        with:
+          path: .
+          key: ${{ inputs.wdir }}
+          fail-on-cache-miss: true
+
+      - name: Run tests
+        uses: nick-fields/retry@v3
+        with:
+          timeout_minutes: 8
+          max_attempts: 3
+          command: ${{ inputs.cmd }}
+
+      - name: Save working directory
+        uses: actions/cache/save@v4
+        with:
+          path: .
+          key: test-${{ inputs.cmd }}-${{ inputs.chunk-no }}-${{ github.run_id }}
+
---FILE---
@@ -0,0 +1,151 @@
+name: Run tests
+
+on:
+  push:
+    branches:
+      - master
+      - '*-legacy'
+  pull_request_target:
+    types: [opened, synchronize, reopened]
+
+concurrency:
+  group: test-${{ github.head_ref || github.ref }}
+  cancel-in-progress: true
+
+jobs:
+  checkout:
+    name: "Check out source and install dependencies"
+    timeout-minutes: 2
+    runs-on: ubuntu-latest
+    outputs:
+      ref: ${{ steps.info.outputs.ref }}
+      commit: ${{ steps.info.outputs.commit }}
+      branch: ${{ steps.info.outputs.branch }}
+      fork: ${{ steps.info.outputs.fork }}
+      base-branch: ${{ steps.info.outputs.base-branch }}
+      base-commit: ${{ steps.info.outputs.base-commit }}
+    steps:
+      - name: Set up Node.js
+        uses: actions/setup-node@v4
+        with:
+          node-version: '20'
+
+      - name: Checkout code (PR)
+        id: checkout-pr
+        if: ${{ github.event_name == 'pull_request_target' }}
+        uses: actions/checkout@v4
+        with:
+          ref: refs/pull/${{ github.event.pull_request.number }}/head
+
+      - name: Checkout code (push)
+        id: checkout-push
+        if: ${{ github.event_name == 'push' }}
+        uses: actions/checkout@v4
+
+      - name: Commit info
+        id: info
+        run: |
+          echo ref="${{ steps.checkout-pr.outputs.ref || steps.checkout-push.outputs.ref }}" >> $GITHUB_OUTPUT
+          echo commit="${{ steps.checkout-pr.outputs.commit || steps.checkout-push.outputs.commit }}" >> $GITHUB_OUTPUT
+          echo branch="${{ github.head_ref || github.ref }}" >> $GITHUB_OUTPUT
+          echo fork="${{ (github.event.pull_request && github.event.pull_request.head.repo.owner.login != github.repository_owner) && github.event.pull_request.head.repo.owner.login || null }}" >> $GITHUB_OUTPUT
+          echo base-branch="${{ github.event.pull_request.base.ref || github.ref }}" >> $GITHUB_OUTPUT
+          echo base-commit="${{ github.event.pull_request.base.sha || github.event.before }}" >> $GITHUB_OUTPUT
+
+      - name: Install dependencies
+        run: npm ci
+
+      - name: Cache source
+        uses: actions/cache/save@v4
+        with:
+          path: .
+          key: source-${{ github.run_id }}
+
+  lint:
+    name: "Run linter"
+    needs: checkout
+    runs-on: ubuntu-latest
+    steps:
+      - name: Set up Node.js
+        uses: actions/setup-node@v4
+        with:
+          node-version: '20'
+      - name: Restore source
+        uses: actions/cache/restore@v4
+        with:
+          path: .
+          key: source-${{ github.run_id }}
+          fail-on-cache-miss: true
+      - name: lint
+        run: |
+          npx eslint
+      
+  test-no-features:
+    name: "Unit tests (all features disabled)"
+    needs: checkout
+    uses: ./.github/workflows/run-unit-tests.yml
+    with:
+      build-cmd: npx gulp precompile-all-features-disabled
+      test-cmd: npx gulp test-all-features-disabled-nobuild
+      serialize: false
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+  test:
+    name: "Unit tests (all features enabled + coverage)"
+    needs: checkout
+    uses: ./.github/workflows/run-unit-tests.yml
+    with:
+      build-cmd: npx gulp precompile
+      test-cmd: npx gulp test-only-nobuild --browserstack
+      serialize: true
+    secrets:
+      BROWSERSTACK_USER_NAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+  test-e2e:
+    name: "End-to-end tests"
+    needs: checkout
+    runs-on: ubuntu-latest
+    concurrency:
+      # see test-chunk.yml for notes on concurrency groups
+      group: browserstack-${{ github.run_id }}
+      cancel-in-progress: false
+    env:
+      BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USER_NAME }}
+      BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}
+    steps:
+      - name: Set up Node.js
+        uses: actions/setup-node@v4
+        with:
+          node-version: '20'
+      - name: Restore source
+        uses: actions/cache/restore@v4
+        with:
+          path: .
+          key: source-${{ github.run_id }}
+          fail-on-cache-miss: true
+      - name: Run tests
+        uses: nick-fields/retry@v3
+        with:
+          timeout_minutes: 10
+          max_attempts: 3
+          command: npx gulp e2e-test
+
+  coveralls:
+    name: Update coveralls
+    needs: [checkout, test]
+    runs-on: ubuntu-latest
+    steps:
+      - name: Restore working directory
+        uses: actions/cache/restore@v4
+        with:
+          path: .
+          key: ${{ needs.test.outputs.wdir }}
+          fail-on-cache-miss: true
+      - name: Coveralls
+        uses: coverallsapp/github-action@v2
+        with:
+          git-branch: ${{ needs.checkout.outputs.fork && format('{0}:{1}', needs.checkout.outputs.fork, needs.checkout.outputs.branch) || needs.checkout.outputs.branch }}
+          git-commit: ${{ needs.checkout.outputs.commit }}
+          compare-ref: ${{ needs.checkout.outputs.base-branch }}
+          compare-sha: ${{ needs.checkout.outputs.base-commit }}
---FILE---
@@ -23,7 +23,7 @@ General gulp commands include separate commands for serving the codebase on a bu
 - Checkout the branch (these instructions are available on the GitHub PR page as well).
 - Verify PR is a single change type. Example, refactor OR bugfix. If more than 1 type, ask submitter to break out requests.
 - Verify code under review has at least 80% unit test coverage. If legacy code doesn't have enough unit test coverage, require that additional unit tests to be included in the PR.
-- Verify tests are green in circle-ci + local build by running `gulp serve` | `gulp test`
+- Verify tests are green in Github Actions + local build by running `gulp serve` | `gulp test`
 - Verify no code quality violations are present from linting (should be reported in terminal)
 - Make sure the code is not setting cookies or localstorage directly -- it must use the `StorageManager`.
 - Review for obvious errors or bad coding practice / use best judgement here.
---FILE---
@@ -1,6 +1,5 @@
-[![Build Status](https://circleci.com/gh/prebid/Prebid.js.svg?style=svg)](https://circleci.com/gh/prebid/Prebid.js)
 [![Percentage of issues still open](http://isitmaintained.com/badge/open/prebid/Prebid.js.svg)](https://isitmaintained.com/project/prebid/Prebid.js "Percentage of issues still open")
-[![Coverage Status](https://coveralls.io/repos/github/prebid/Prebid.js/badge.svg)](https://coveralls.io/github/prebid/Prebid.js)
+[![Coverage Status](https://coveralls.io/repos/github/prebid/Prebid.js/badge.svg?branch=master)](https://coveralls.io/github/prebid/Prebid.js?branch=master)
 
 # Prebid.js
 
@@ -185,10 +184,14 @@ Features that can be disabled this way are:
  - `VIDEO` - support for video bids;
  - `NATIVE` - support for native bids;
 - `UID2_CSTG` - support for UID2 client side token generation (see [Unified ID 2.0](https://docs.prebid.org/dev-docs/modules/userid-submodules/unified2.html))
-- `GREEDY` - disables the use blocking, "greedy" promises within Prebid (see below).
+- `GREEDY` - disables the use blocking, "greedy" promises within Prebid (see [note](#greedy-promise)).
+- `LOG_NON_ERROR` - support for non-error console messages. (see [note](#log-features))
+- `LOG_ERROR` - support for error console messages (see [note](#log-features))
 
 `GREEDY` is disabled and all other features are enabled when no features are explicitly chosen. Use `--enable GREEDY` on the `gulp build` command or remove it from `disableFeatures` to restore the original behavior. If you disable any feature, you must explicitly also disable `GREEDY` to get the default behavior on promises.
 
+<a id="greedy-promise"></a>
+
 #### Greedy promises
 
 When `GREEDY` is enabled, Prebid attempts to hold control of the main thread when possible, using a [custom implementation of `Promise`](https://github.com/prebid/Prebid.js/blob/master/libraries/greedy/greedyPromise.js) that does not submit callbacks to the scheduler once the promise is resolved (running them immediately instead).
@@ -201,6 +204,16 @@ var pbjs = pbjs || {};
 pbjs.Promise = myCustomPromiseConstructor;
 ```
 
+<a id="log-features"></a>
+
+#### Logging
+
+Disabling `LOG_NON_ERROR` and `LOG_ERROR` removes most logging statements from source, which can save on bundle size. Beware, however, that there is no test coverage with either of these disabled. Turn them off at your own risk.
+
+Disabling logging — especially `LOG_ERROR` — also makes debugging more difficult. Consider building a separate version with logging enabled for debugging purposes.
+
+We suggest running the build with logging off only if you are able to confirm a real world metric improvement via a testing framework. Using this build without such a framework may result in unexpectedly worse performance.
+
 ## Unminified code
 
 You can get a version of the code that's unminified for debugging with `build-bundle-dev`:
---FILE---
@@ -26,7 +26,7 @@ Announcements regarding releases will be made to the #prebid-js channel in prebi
 
 ### 2. Make sure all browserstack tests are passing
 
-   On PR merge to master, CircleCI will run unit tests on browserstack. Checking the last CircleCI build [here](https://circleci.com/gh/prebid/Prebid.js) for master branch will show you detailed results.**
+   On PR merge to master, Github Actions will run unit tests on browserstack. Checking the last build for master branch will show you detailed results.**
 
    In case of failure do following,
      - Try to fix the failing tests.
---FILE---
@@ -1,6 +1,4 @@
-
-let path = require('path');
-var argv = require('yargs').argv;
+const path = require('path');
 
 function useLocal(module) {
   return require.resolve(module, {
@@ -12,7 +10,7 @@ function useLocal(module) {
 
 module.exports = function (options = {}) {
 
-  const isES5Mode = argv.ES5 || options.ES5;
+  const isES5Mode = options.ES5;
 
   return {
     'presets': [
---FILE---
@@ -100,6 +100,17 @@ module.exports = [
       semi: 'off',
       'space-before-function-paren': 'off',
       'import/extensions': ['error', 'ignorePackages'],
+      'no-restricted-syntax': [
+        'error',
+        {
+          selector: "FunctionDeclaration[id.name=/^log(Message|Info|Warn|Error|Result)$/]",
+          message: "Defining a function named 'logResult, 'logMessage', 'logInfo', 'logWarn', or 'logError' is not allowed."
+        },
+        {
+          selector: "VariableDeclarator[id.name=/^log(Message|Info|Warn|Error|Result)$/][init.type=/FunctionExpression|ArrowFunctionExpression/]",
+          message: "Assigning a function to 'logResult, 'logMessage', 'logInfo', 'logWarn', or 'logError' is not allowed."
+        },
+      ],
 
       // Exceptions below this line are temporary (TM), so that eslint can be added into the CI process.
       // Violations of these styles should be fixed, and the exceptions removed over time.
@@ -136,7 +147,6 @@ module.exports = [
       'no-empty': 'off',
       'no-void': 'off',
       'array-callback-return': 'off',
-      'import-x/no-named-default': 'off',
       'prefer-const': 'off',
       'no-prototype-builtins': 'off',
       'object-shorthand': 'off',
@@ -152,7 +162,6 @@ module.exports = [
       '@stylistic/multiline-ternary': 'off',
       '@stylistic/computed-property-spacing': 'off',
       '@stylistic/lines-between-class-members': 'off',
-      '@stylistic/indent': 'off',
       '@stylistic/comma-dangle': 'off',
       '@stylistic/object-curly-newline': 'off',
       '@stylistic/object-property-newline': 'off',
@@ -232,19 +241,10 @@ module.exports = [
       // tests were not subject to many rules and they are now a nightmare
       'no-template-curly-in-string': 'off',
       'no-unused-expressions': 'off',
-      'one-var': 'off',
       'no-undef': 'off',
       'no-unused-vars': 'off',
-      'import/extensions': 'off',
       'camelcase': 'off',
-      'import-x/no-duplicates': 'off',
-      'no-loss-of-precision': 'off',
-      'no-redeclare': 'off',
-      'no-global-assign': 'off',
-      'default-case-last': 'off',
-      '@stylistic/no-mixed-spaces-and-tabs': 'off',
-      '@stylistic/no-tabs': 'off',
-      '@stylistic/no-trailing-spaces': 'error',
+      'no-global-assign': 'off'
     }
   },
   {
---FILE---
@@ -2,5 +2,7 @@
   "NATIVE",
   "VIDEO",
   "UID2_CSTG",
-  "GREEDY"
+  "GREEDY",
+  "LOG_NON_ERROR",
+  "LOG_ERROR"
 ]
---FILE---
@@ -31,7 +31,9 @@ function babelPrecomp({distUrlBase = null, disableFeatures = null, dev = false}
       return gulp.src(helpers.getSourcePatterns(), {base: '.', since: gulp.lastRun(precompile)})
         .pipe(sourcemaps.init())
         .pipe(babel(babelConfig))
-        .pipe(sourcemaps.write('.'))
+        .pipe(sourcemaps.write('.', {
+          sourceRoot: path.relative(helpers.getPrecompiledPath(), path.resolve('.'))
+        }))
         .pipe(gulp.dest(helpers.getPrecompiledPath()));
     }
     PRECOMP_TASKS.set(key, precompile)
@@ -184,6 +186,7 @@ gulp.task('ts', helpers.execaTask('tsc'));
 gulp.task('transpile', babelPrecomp());
 gulp.task('precompile-dev', precompile({dev: true}));
 gulp.task('precompile', precompile());
+gulp.task('precompile-all-features-disabled', precompile({disableFeatures: helpers.getTestDisableFeatures()}));
 gulp.task('verbatim', copyVerbatim)
 
 
---FILE---
@@ -220,6 +220,10 @@ module.exports = {
     }
     return disabled.filter(feature => !enabled.includes(feature));
   },
+  getTestDisableFeatures() {
+    // test with all features disabled with exceptions for logging, as tests often assert logs
+    return require('./features.json').filter(f => f !== 'LOG_ERROR' && f !== 'LOG_NON_ERROR')
+  },
   execaTask(cmd) {
     return () => execaCmd.shell(cmd, {stdio: 'inherit'});
   }
---FILE---
@@ -98,36 +98,6 @@ function lint(done) {
   });
 };
 
-// View the code coverage report in the browser.
-function viewCoverage(done) {
-  var coveragePort = 1999;
-  var mylocalhost = (argv.host) ? argv.host : 'localhost';
-
-  connect.server({
-    port: coveragePort,
-    root: 'build/coverage/lcov-report',
-    livereload: false,
-    debug: true
-  });
-  opens('http://' + mylocalhost + ':' + coveragePort);
-  done();
-};
-
-viewCoverage.displayName = 'view-coverage';
-
-// View the reviewer tools page
-function viewReview(done) {
-  var mylocalhost = (argv.host) ? argv.host : 'localhost';
-  var reviewUrl = 'http://' + mylocalhost + ':' + port + '/integrationExamples/reviewerTools/index.html'; // reuse the main port from 9999
-
-  // console.log(`stdout: opening` + reviewUrl);
-
-  opens(reviewUrl);
-  done();
-};
-
-viewReview.displayName = 'view-review';
-
 function makeVerbose(config = webpackConfig) {
   return _.merge({}, config, {
     optimization: {
@@ -473,10 +443,6 @@ function testCoverage(done) {
   }, done);
 }
 
-function mergeCoverage() {
-  return execaTask(`npx lcov-result-merger 'build/coverage/chunks/*/*.info' build/coverage/lcov.info`)();
-}
-
 function coveralls() { // 2nd arg is a dependency: 'test' must be finished
   // first send results of istanbul's test coverage to coveralls.io.
   return execaTask('cat build/coverage/lcov.info | node_modules/coveralls-next/bin/coveralls.js')();
@@ -573,19 +539,22 @@ gulp.task('build-bundle-verbose', gulp.series(precompile(), 'build-creative-dev'
 
 // public tasks (dependencies are needed for each task since they can be ran on their own)
 gulp.task('update-browserslist', execaTask('npx update-browserslist-db@latest'));
-gulp.task('test-only', gulp.series(precompile(), test));
-gulp.task('test-all-features-disabled', gulp.series(precompile({disableFeatures: require('./features.json')}), testTaskMaker({disableFeatures: require('./features.json'), oneBrowser: 'chrome', watch: false})));
+gulp.task('test-only-nobuild', testTaskMaker({coverage: true}))
+gulp.task('test-only', gulp.series('precompile', test));
+
+gulp.task('test-all-features-disabled-nobuild', testTaskMaker({disableFeatures: helpers.getTestDisableFeatures(), oneBrowser: 'chrome', watch: false}));
+gulp.task('test-all-features-disabled', gulp.series('precompile-all-features-disabled', 'test-all-features-disabled-nobuild'));
+
 gulp.task('test', gulp.series(clean, lint, 'test-all-features-disabled', 'test-only'));
 
-gulp.task('test-coverage', gulp.series(clean, precompile(), testCoverage, mergeCoverage));
-gulp.task(viewCoverage);
+gulp.task('test-coverage', gulp.series(clean, precompile(), testCoverage));
 
 gulp.task('coveralls', gulp.series('test-coverage', coveralls));
 
 // npm will by default use .gitignore, so create an .npmignore that is a copy of it except it includes "dist"
 gulp.task('setup-npmignore', execaTask("sed 's/^\\/\\?dist\\/\\?$//g;w .npmignore' .gitignore", {quiet: true}));
-gulp.task('build', gulp.series(clean, 'update-browserslist', 'build-bundle-prod', updateCreativeExample, setupDist));
-gulp.task('build-release', gulp.series('build', 'setup-npmignore'));
+gulp.task('build', gulp.series(clean, 'build-bundle-prod', updateCreativeExample, setupDist));
+gulp.task('build-release', gulp.series('build', 'update-browserslist', 'setup-npmignore'));
 gulp.task('build-postbid', gulp.series(escapePostbidConfig, buildPostbid));
 
 gulp.task('serve', gulp.series(clean, lint, precompile(), gulp.parallel('build-bundle-dev-no-precomp', watch, test)));
@@ -604,9 +573,6 @@ gulp.task('e2e-test', gulp.series(requireNodeVersion(16), clean, 'build-bundle-p
 gulp.task(bundleToStdout);
 gulp.task('bundle', gulpBundle.bind(null, false)); // used for just concatenating pre-built files with no build step
 
-// build task for reviewers, runs test-coverage, serves, without watching
-gulp.task(viewReview);
-gulp.task('review-start', gulp.series(clean, lint, gulp.parallel('build-bundle-dev', watch, testCoverage), viewReview));
 
 gulp.task('extract-metadata', function (done) {
   /**
---FILE---
@@ -144,7 +144,7 @@ <h4>Generated EIDs:</h4>
     <!-- Instructions Section -->
     <h3>Instructions</h3>
     <ol>
-        <li>Ensure that the `abg` key is definied in GAM targeting with all possible keys. Each value will be a combination of the following six possible key-value pairs:
+        <li>Ensure that the `abg` key is defined in GAM targeting with all possible keys. Each value will be a combination of the following six possible key-value pairs:
             <ul>
                 <li><code>id1:t0</code></li>
                 <li><code>id1:t1</code></li>
---FILE---
@@ -2,7 +2,7 @@
 // creative will be rendered, e.g. GAM delivering a SafeFrame
 
 // this code is autogenerated, also available in 'build/creative/creative.js'
-<script>(()=>{"use strict";const e="Prebid Event",n=(()=>{const e={frameBorder:0,scrolling:"no",marginHeight:0,marginWidth:0,topMargin:0,leftMargin:0,allowTransparency:"true"};return(n,t)=>{const r=n.createElement("iframe");return Object.entries(Object.assign({},t,e)).forEach((e=>{let[n,t]=e;return r.setAttribute(n,t)})),r}})();function t(e){return!!e.frames.__pb_locator__}window.pbRender=function(r){let o=r.parent;try{for(;o!==r.top&&!t(o);)o=o.parent;t(o)||(o=r.parent)}catch(e){}return function(t){let{adId:s,pubUrl:i,clickUrl:a}=t;const c=new URL(i,window.location).origin;function d(e,n,t){const r=new MessageChannel;r.port1.onmessage=u(t),o.postMessage(JSON.stringify(Object.assign({message:e,adId:s},n)),c,[r.port2])}function l(n){d(e,{event:"adRenderFailed",info:{reason:n?.reason||"exception",message:n?.message}}),n?.stack&&console.error(n)}function u(e){return function(){try{return e.apply(this,arguments)}catch(e){l(e)}}}d("Prebid Request",{options:{clickUrl:a}},(function(t){let o;try{o=JSON.parse(t.data)}catch(e){return}if("Prebid Response"===o.message&&o.adId===s){const t=n(r.document,{width:0,height:0,style:"display: none",srcdoc:`<script>${o.renderer}<\/script>`});t.onload=u((function(){const s=t.contentWindow;s.Promise.resolve(s.render(o,{sendMessage:d,mkFrame:n},r)).then((()=>d(e,{event:"adRenderSucceeded"})),l)})),r.document.body.appendChild(t)}}))}}(window)})();</script>
+<script>(()=>{"use strict";const e="Prebid Event",n=(()=>{const e={frameBorder:0,scrolling:"no",marginHeight:0,marginWidth:0,topMargin:0,leftMargin:0,allowTransparency:"true"};return(n,t)=>{const r=n.createElement("iframe");return Object.entries(Object.assign({},t,e)).forEach((e=>{let[n,t]=e;return r.setAttribute(n,t)})),r}})();function t(e){return!!e.frames.__pb_locator__}window.pbRender=function(r){let o=r.parent;try{for(;o!==r.top&&!t(o);)o=o.parent;t(o)||(o=r.parent)}catch(e){}return function(t){let{adId:s,pubUrl:i,clickUrl:a}=t;const c=new URL(i,window.location).origin;function d(e,n,t){const r=new MessageChannel;r.port1.onmessage=u(t),o.postMessage(JSON.stringify(Object.assign({message:e,adId:s},n)),c,[r.port2])}function l(n){d(e,{event:"adRenderFailed",info:{reason:n?.reason||"exception",message:n?.message}}),n?.stack&&console.error(n)}function u(e){return function(){try{return e.apply(this,arguments)}catch(e){l(e)}}}d("Prebid Request",{options:{clickUrl:a}},(function(t){let o;try{o=JSON.parse(t.data)}catch(e){return}if("Prebid Response"===o.message&&o.adId===s){const t=n(r.document,{width:0,height:0,style:"display: none"});t.onload=u((function(){const s=t.contentWindow;s.Promise.resolve(s.render(o,{sendMessage:d,mkFrame:n},r)).then((()=>d(e,{event:"adRenderSucceeded"})),l)})),t.srcdoc=`<script>${o.renderer}<\/script>`,r.document.body.appendChild(t)}}))}}(window)})();</script>
 
 <script>
     pbRender({
---FILE---
@@ -1,40 +0,0 @@
-<html lang="en">
-<head>
-    <!--
-        This page provides links to common reviewer tools, tips and tricks.
-    -->
-    <meta charset="utf-8">
-    <meta name="viewport" content="width=device-width, initial-scale=1">
-
-    <title>Prebid Reviewer Tools</title>
-    <style>
-        .section{padding-top:40px;}
-        .container{max-width:600px;margin:0 auto;}
-    </style>
-</head>
-
-<body>
-    <div class="section">
-        <div class="container">            
-            <div class="row">
-                <h1>Reviewer Tools</h1>
-                <p>Below are links to the most common tool used by Prebid reviewers. For more info on PR review processes check out the <a href="https://github.com/prebid/Prebid.js/blob/master/PR_REVIEW.md">General PR Review Process</a> page on Github.</p>
-                <h2>Common</h2>
-                <ul>
-                    <li><a href="/build/coverage/lcov-report">Code Coverage</a></li>
-                    <li><a href="/integrationExamples/gpt/hello_world.html">Hello World</a></li>        
-                </ul>
-                <h2>Other Tools</h2>
-                <ul>
-                    <li><a href="/integrationExamples/">Other Integration Examples</a></li>
-                </ul>
-                <h2>Documentation & Training Material</h2>
-                <ul>
-                    <li><a href="https://github.com/prebid/Prebid.js/blob/master/PR_REVIEW.md">General PR Review Process</a></li>
-                    <li><a href="https://youtu.be/aNCJ_Ct6Q8Y">Reviewer Video</a></li>
-                </ul>
-            </div>
-        </div>
-    </div>
-</body>
-</html>
\ No newline at end of file
---FILE---
@@ -12,12 +12,12 @@ export function isVideoBid(bid) {
 }
 
 export function getBannerBidFloor(bid) {
-  let floorInfo = isFn(bid.getFloor) ? bid.getFloor({ currency: 'USD', mediaType: 'banner', size: '*' }) : {};
+  const floorInfo = isFn(bid.getFloor) ? bid.getFloor({ currency: 'USD', mediaType: 'banner', size: '*' }) : {};
   return floorInfo?.floor || getBannerBidParam(bid, 'bidfloor');
 }
 
 export function getVideoBidFloor(bid) {
-  let floorInfo = isFn(bid.getFloor) ? bid.getFloor({ currency: 'USD', mediaType: 'video', size: '*' }) : {};
+  const floorInfo = isFn(bid.getFloor) ? bid.getFloor({ currency: 'USD', mediaType: 'video', size: '*' }) : {};
   return floorInfo.floor || getVideoBidParam(bid, 'bidfloor');
 }
 
@@ -60,7 +60,7 @@ export function findAndFillParam(o, key, value) {
 }
 
 export function getOsVersion() {
-  let clientStrings = [
+  const clientStrings = [
     { s: 'Android', r: /Android/ },
     { s: 'iOS', r: /(iPhone|iPad|iPod)/ },
     { s: 'Mac OS X', r: /Mac OS X/ },
@@ -76,7 +76,7 @@ export function getOsVersion() {
     { s: 'UNIX', r: /UNIX/ },
     { s: 'Search Bot', r: /(nuhk|Googlebot|Yammybot|Openbot|Slurp|MSNBot|Ask Jeeves\/Teoma|ia_archiver)/ }
   ];
-  let cs = clientStrings.find(cs => cs.r.test(navigator.userAgent));
+  const cs = clientStrings.find(cs => cs.r.test(navigator.userAgent));
   return cs ? cs.s : 'unknown';
 }
 
@@ -86,7 +86,7 @@ export function getFirstSize(sizes) {
 
 export function parseSizes(sizes) {
   return parseSizesInput(sizes).map(size => {
-    let [ width, height ] = size.split('x');
+    const [ width, height ] = size.split('x');
     return {
       w: parseInt(width, 10) || undefined,
       h: parseInt(height, 10) || undefined
@@ -127,11 +127,11 @@ export function getVideoTargetingParams(bid, VIDEO_TARGETING) {
 }
 
 export function createRequestData(bid, bidderRequest, isVideo, getBidParam, getSizes, getBidFloor, BIDDER_CODE, ADAPTER_VERSION) {
-  let topLocation = getTopWindowLocation(bidderRequest);
-  let topReferrer = getTopWindowReferrer(bidderRequest);
-  let paramSize = getBidParam(bid, 'size');
+  const topLocation = getTopWindowLocation(bidderRequest);
+  const topReferrer = getTopWindowReferrer(bidderRequest);
+  const paramSize = getBidParam(bid, 'size');
   let sizes = [];
-  let coppa = config.getConfig('coppa');
+  const coppa = config.getConfig('coppa');
 
   if (typeof paramSize !== 'undefined' && paramSize != '') {
     sizes = parseSizes(paramSize);
@@ -140,7 +140,7 @@ export function createRequestData(bid, bidderRequest, isVideo, getBidParam, getS
   }
 
   const firstSize = getFirstSize(sizes);
-  let floor = getBidFloor(bid) || (isVideo ? 0.5 : 0.1);
+  const floor = getBidFloor(bid) || (isVideo ? 0.5 : 0.1);
   const o = {
     'device': {
       'langauge': (global.navigator.language).split('-')[0],
@@ -182,8 +182,8 @@ export function createRequestData(bid, bidderRequest, isVideo, getBidParam, getS
     return global.screen.width;
   });
 
-  let placement = getBidParam(bid, 'placement');
-  let impType = isVideo ? {
+  const placement = getBidParam(bid, 'placement');
+  const impType = isVideo ? {
     'video': Object.assign({
       'id': generateUUID(),
       'pos': 0,
@@ -218,7 +218,7 @@ export function createRequestData(bid, bidderRequest, isVideo, getBidParam, getS
   }
 
   if (bidderRequest && bidderRequest.gdprConsent) {
-    let { gdprApplies, consentString } = bidderRequest.gdprConsent;
+    const { gdprApplies, consentString } = bidderRequest.gdprConsent;
     o.regs.ext = {'gdpr': gdprApplies ? 1 : 0};
     o.user.ext = {'consent': consentString};
   }
---FILE---
@@ -45,17 +45,17 @@ export type AnalyticsProvider = string;
 
 // eslint-disable-next-line @typescript-eslint/no-empty-object-type
 export interface AnalyticsProviderConfig {
-    /**
-     * Adapter-specific config types - to be extended in the adapters
-     */
+  /**
+   * Adapter-specific config types - to be extended in the adapters
+   */
 }
 
 export type DefaultOptions = {
-    /**
-     * Sampling rate, expressed as a number between 0 and 1. Data is collected only on this ratio of browser sessions.
-     * Defaults to 1
-     */
-    sampling?: number;
+  /**
+   * Sampling rate, expressed as a number between 0 and 1. Data is collected only on this ratio of browser sessions.
+   * Defaults to 1
+   */
+  sampling?: number;
 }
 
 export type AnalyticsConfig<P extends AnalyticsProvider> = (
@@ -64,26 +64,26 @@ export type AnalyticsConfig<P extends AnalyticsProvider> = (
     /**
      * Analytics adapter code
      */
-    provider: P;
-    /**
-     * Event whitelist; if provided, only these events will be forwarded to the adapter
-     */
-    includeEvents?: (keyof events.Events)[];
-    /**
-     * Event blacklist; if provided, these events will not be forwarded to the adapter
-     */
-    excludeEvents?: (keyof events.Events)[];
-    /**
-     * Adapter specific options
-     */
-    options?: P extends keyof AnalyticsProviderConfig ? AnalyticsProviderConfig[P] : Record<string, unknown>
-}
+      provider: P;
+      /**
+       * Event whitelist; if provided, only these events will be forwarded to the adapter
+       */
+      includeEvents?: (keyof events.Events)[];
+      /**
+       * Event blacklist; if provided, these events will not be forwarded to the adapter
+       */
+      excludeEvents?: (keyof events.Events)[];
+      /**
+       * Adapter specific options
+       */
+      options?: P extends keyof AnalyticsProviderConfig ? AnalyticsProviderConfig[P] : Record<string, unknown>
+    }
 
 export default function AnalyticsAdapter<PROVIDER extends AnalyticsProvider>({ url, analyticsType, global, handler }: {
-    analyticsType?: AnalyticsType;
-    url?: string;
-    global?: string;
-    handler?: any;
+  analyticsType?: AnalyticsType;
+  url?: string;
+  global?: string;
+  handler?: any;
 }) {
   const queue = [];
   let handlers;
@@ -146,9 +146,9 @@ export default function AnalyticsAdapter<PROVIDER extends AnalyticsProvider>({ u
   });
 
   function _track(arg) {
-      const {eventType, args} = arg;
+    const {eventType, args} = arg;
     if (this.getAdapterType() === BUNDLE) {
-        (window[global] as any)(handler, eventType, args);
+      (window[global] as any)(handler, eventType, args);
     }
 
     if (this.getAdapterType() === ENDPOINT) {
---FILE---
@@ -39,7 +39,7 @@ export function transformBidderParamKeywords(keywords, paramName = 'keywords') {
 
   _each(keywords, (v, k) => {
     if (isArray(v)) {
-      let values = [];
+      const values = [];
       _each(v, (val) => {
         val = getValueString(paramName + '.' + k, val);
         if (val || val === '') {
@@ -86,9 +86,9 @@ function convertKeywordsToANMap(kwarray) {
   kwarray.forEach(kw => {
     // if = exists, then split
     if (kw.indexOf('=') !== -1) {
-      let kwPair = kw.split('=');
-      let key = kwPair[0];
-      let val = kwPair[1];
+      const kwPair = kw.split('=');
+      const key = kwPair[0];
+      const val = kwPair[1];
 
       // then check for existing key in result > if so add value to the array > if not, add new key and create value array
       if (result.hasOwnProperty(key)) {
@@ -122,18 +122,29 @@ export function getANKewyordParamFromMaps(...anKeywordMaps) {
   )
 }
 
+export function getANMapFromOrtbIASKeywords(ortb2) {
+  const iasBrandSafety = ortb2?.site?.ext?.data?.['ias-brand-safety'];
+  if (iasBrandSafety && typeof iasBrandSafety === 'object' && Object.keys(iasBrandSafety).length > 0) {
+    // Convert IAS object to array of key=value strings
+    const iasArray = Object.entries(iasBrandSafety).map(([key, value]) => `${key}=${value}`);
+    return convertKeywordsToANMap(iasArray);
+  }
+  return {};
+}
+
 export function getANKeywordParam(ortb2, ...anKeywordsMaps) {
   return getANKewyordParamFromMaps(
     getANMapFromOrtbKeywords(ortb2),
+    getANMapFromOrtbIASKeywords(ortb2), // <-- include IAS
     getANMapFromOrtbSegments(ortb2),
     ...anKeywordsMaps
   )
 }
 
 export function getANMapFromOrtbSegments(ortb2) {
-  let ortbSegData = {};
+  const ortbSegData = {};
   ORTB_SEG_PATHS.forEach(path => {
-    let ortbSegsArrObj = deepAccess(ortb2, path) || [];
+    const ortbSegsArrObj = deepAccess(ortb2, path) || [];
     ortbSegsArrObj.forEach(segObj => {
       // only read segment data from known sources
       const segtax = ORTB_SEGTAX_KEY_MAP[segObj?.ext?.segtax];
---FILE---
@@ -30,10 +30,10 @@ export const appnexusAliases = [
  * Creates an array of n length and fills each item with the given value
  */
 export function fill(value, length) {
-  let newArray = [];
+  const newArray = [];
 
   for (let i = 0; i < length; i++) {
-    let valueToPush = isPlainObject(value) ? deepClone(value) : value;
+    const valueToPush = isPlainObject(value) ? deepClone(value) : value;
     newArray.push(valueToPush);
   }
 
---FILE---
@@ -2,18 +2,18 @@ const utmTags = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_co
 
 export function collectUtmTagData(storage, getParameterByName, logError, analyticsName) {
   let newUtm = false;
-  let pmUtmTags = {};
+  const pmUtmTags = {};
   try {
     utmTags.forEach(function (utmKey) {
-      let utmValue = getParameterByName(utmKey);
+      const utmValue = getParameterByName(utmKey);
       if (utmValue !== '') {
         newUtm = true;
       }
       pmUtmTags[utmKey] = utmValue;
     });
     if (newUtm === false) {
       utmTags.forEach(function (utmKey) {
-        let itemValue = storage.getDataFromLocalStorage(`pm_${utmKey}`);
+        const itemValue = storage.getDataFromLocalStorage(`pm_${utmKey}`);
         if (itemValue && itemValue.length !== 0) {
           pmUtmTags[utmKey] = itemValue;
         }
---FILE---
@@ -15,10 +15,10 @@ const NATIVE_ASSETS = [
 ];
 // Function to get Request
 export const getBannerRequest = (bidRequests, bidderRequest, ENDPOINT) => {
-  let request = [];
+  const request = [];
   // Loop for each bid request
   bidRequests.forEach(bidReq => {
-    let guid = generateUUID();
+    const guid = generateUUID();
     const req = {
       id: guid,
       imp: [getImpDetails(bidReq)],
@@ -70,13 +70,13 @@ export const getNativeResponse = (bidResponse, bidRequest, mediaType) => {
 }
 // Function to format response
 const formatResponse = (bidResponse, mediaType, assets) => {
-  let responseArray = [];
+  const responseArray = [];
   if (bidResponse) {
     try {
-      let bidResp = bidResponse?.body?.seatbid ?? [];
+      const bidResp = bidResponse?.body?.seatbid ?? [];
       if (bidResp && bidResp[0] && bidResp[0].bid) {
         bidResp[0].bid.forEach(bidReq => {
-          let response = {};
+          const response = {};
           response.requestId = bidReq.impid;
           response.cpm = bidReq.price;
           response.width = bidReq.w;
@@ -94,13 +94,13 @@ const formatResponse = (bidResponse, mediaType, assets) => {
           response.dealId = bidReq.dealId;
           response.mediaType = mediaType;
           if (mediaType == 'native') {
-            let nativeResp = JSON.parse(bidReq.adm).native;
-            let nativeData = {
+            const nativeResp = JSON.parse(bidReq.adm).native;
+            const nativeData = {
               clickUrl: nativeResp.link.url,
               impressionTrackers: nativeResp.imptrackers
             };
             nativeResp.assets.forEach(asst => {
-              let data = getNativeAssestData(asst, assets);
+              const data = getNativeAssestData(asst, assets);
               nativeData[data.key] = data.value;
             });
             response.native = nativeData;
@@ -116,12 +116,12 @@ const formatResponse = (bidResponse, mediaType, assets) => {
 }
 // Function to get imp based on Media Type
 const getImpDetails = (bidReq) => {
-  let imp = {};
+  const imp = {};
   if (bidReq) {
     imp.id = bidReq.bidId;
     imp.bidfloor = getFloorPrice(bidReq);
     if (bidReq.mediaTypes.native) {
-      let assets = { assets: NATIVE_ASSETS };
+      const assets = { assets: NATIVE_ASSETS };
       imp.native = { request: JSON.stringify(assets) };
     } else if (bidReq.mediaTypes.banner) {
       imp.banner = getBannerDetails(bidReq);
@@ -131,11 +131,11 @@ const getImpDetails = (bidReq) => {
 }
 // Function to get banner object
 const getBannerDetails = (bidReq) => {
-  let response = {};
+  const response = {};
   if (bidReq.mediaTypes.banner) {
     // Fetch width and height from MediaTypes object, if not provided in bidReq params
     if (bidReq.mediaTypes.banner.sizes && !bidReq.params.height && !bidReq.params.width) {
-      let sizes = bidReq.mediaTypes.banner.sizes;
+      const sizes = bidReq.mediaTypes.banner.sizes;
       if (sizes.length > 0) {
         response.h = sizes[0][1];
         response.w = sizes[0][0];
@@ -149,7 +149,7 @@ const getBannerDetails = (bidReq) => {
 }
 // Function to get floor price
 const getFloorPrice = (bidReq) => {
-  let bidfloor = bidReq?.params?.bid_floor ?? 0;
+  const bidfloor = bidReq?.params?.bid_floor ?? 0;
   return bidfloor;
 }
 // Function to get site object
@@ -164,7 +164,7 @@ const getSiteDetails = (bidderRequest) => {
 }
 // Function to build the user object
 const getUserDetails = (bidReq) => {
-  let user = {};
+  const user = {};
   if (bidReq && bidReq.ortb2 && bidReq.ortb2.user) {
     user.id = bidReq.ortb2.user.id ? bidReq.ortb2.user.id : '';
     user.buyeruid = bidReq.ortb2.user.buyeruid ? bidReq.ortb2.user.buyeruid : '';
@@ -182,7 +182,7 @@ const getUserDetails = (bidReq) => {
 }
 // Function to get asset data for response
 const getNativeAssestData = (params, assets) => {
-  let response = {};
+  const response = {};
   if (params.title) {
     response.key = 'title';
     response.value = params.title.text;
---FILE---
@@ -2,7 +2,7 @@ import { isFn, isPlainObject, deepSetValue, replaceAuctionPrice, triggerPixel }
 
 export function getBidFloor(bid, mediaType, defaultCurrency) {
   if (isFn(bid.getFloor)) {
-    let floor = bid.getFloor({
+    const floor = bid.getFloor({
       currency: defaultCurrency,
       mediaType: mediaType,
       size: '*',
@@ -26,13 +26,13 @@ export function buildOrtbRequest(bidRequests, bidderRequest, context, gvlid, ort
 }
 
 export function ortbConverterRequest(buildRequest, imps, bidderRequest, context) {
-  let request = buildRequest(imps, bidderRequest, context);
+  const request = buildRequest(imps, bidderRequest, context);
   deepSetValue(request, 'site.publisher.id', context.publisherId);
   return request;
 }
 
 export function ortbConverterImp(buildImp, bidRequest, context) {
-  let imp = buildImp(bidRequest, context);
+  const imp = buildImp(bidRequest, context);
   // context.mediaTypes is expected to be set by the adapter calling this function
   const floor = getBidFloor(bidRequest, context.mediaTypes.banner, context.mediaTypes.defaultCurrency);
   imp.tagid = bidRequest.params.placementId;
---FILE---
@@ -38,7 +38,7 @@ export const buildRequests = (validBidRequests, bidderRequest, endpointURL, defa
 export const interpretResponse = (serverResponse, defaultCur, parseNative) => {
   if (!serverResponse || isEmpty(serverResponse.body)) return [];
 
-  let bids = [];
+  const bids = [];
   serverResponse.body.seatbid.forEach(response => {
     response.bid.forEach(bid => {
       const mediaType = bid.ext?.mediaType || 'banner';
---FILE---
@@ -7,7 +7,7 @@ import { isPlainObject, isArray, isArrayOfNums, parseUrl, isFn } from '../../src
  * @returns {object} The native request object
  */
 export function createNativeRequest(br) {
-  let impObject = {
+  const impObject = {
     ver: '1.2',
     assets: []
   };
@@ -66,7 +66,7 @@ export function createBannerRequest(br) {
  * @returns {object} The video request object
  */
 export function createVideoRequest(br) {
-  let videoObj = {...br.mediaTypes.video, id: br.transactionId};
+  const videoObj = {...br.mediaTypes.video, id: br.transactionId};
 
   if (videoObj.playerSize) {
     const size = Array.isArray(videoObj.playerSize[0]) ? videoObj.playerSize[0] : videoObj.playerSize;
@@ -85,7 +85,7 @@ export function createVideoRequest(br) {
  * @returns {object} Parsed native ad object
  */
 export function parseNative(adm) {
-  let bid = {
+  const bid = {
     clickUrl: adm.native.link?.url,
     impressionTrackers: adm.native.imptrackers || [],
     clickTrackers: adm.native.link?.clicktrackers || [],
@@ -116,7 +116,7 @@ export function getFloor(br, mediaType, defaultCur) {
     return floor;
   }
 
-  let floorObj = br.getFloor({
+  const floorObj = br.getFloor({
     currency: defaultCur,
     mediaType,
     size: '*'
@@ -136,7 +136,7 @@ export function getFloor(br, mediaType, defaultCur) {
  * @returns {object} The site request object
  */
 export function prepareSite(br, request) {
-  let siteObj = {};
+  const siteObj = {};
 
   siteObj.publisher = {
     id: br.params.placementId.toString()
---FILE---
@@ -7,11 +7,11 @@
  * [['a', 'b'], ['c', 'd'], ['e']]
  */
 export function chunk(array, size) {
-  let newArray = [];
+  const newArray = [];
 
   for (let i = 0; i < Math.ceil(array.length / size); i++) {
-    let start = i * size;
-    let end = start + size;
+    const start = i * size;
+    const end = start + size;
     newArray.push(array.slice(start, end));
   }
 
---FILE---
@@ -101,29 +101,29 @@ export function lookupConsentData(
 }
 
 export interface BaseCMConfig {
-    /**
-     * Length of time (in milliseconds) to delay auctions while waiting for consent data from the CMP.
-     * Default is 10,000.
-     */
-    timeout?: number;
-    /**
-     * Length of time (in milliseconds) to delay auctions while waiting for the user to interact with the CMP.
-     * When set, auctions will wait up to `timeout` for the CMP to load, and once loaded up to `actionTimeout`
-     * for the user to interact with the CMP.
-     */
-    actionTimeout?: number;
+  /**
+   * Length of time (in milliseconds) to delay auctions while waiting for consent data from the CMP.
+   * Default is 10,000.
+   */
+  timeout?: number;
+  /**
+   * Length of time (in milliseconds) to delay auctions while waiting for the user to interact with the CMP.
+   * When set, auctions will wait up to `timeout` for the CMP to load, and once loaded up to `actionTimeout`
+   * for the user to interact with the CMP.
+   */
+  actionTimeout?: number;
 }
 
 export interface IABCMConfig {
-    cmpApi?: 'iab';
-    consentData?: undefined;
+  cmpApi?: 'iab';
+  consentData?: undefined;
 }
 export interface StaticCMConfig<T> {
-    cmpApi: 'static';
-    /**
-     * Consent data as would be returned by a CMP.
-     */
-    consentData: T;
+  cmpApi: 'static';
+  /**
+   * Consent data as would be returned by a CMP.
+   */
+  consentData: T;
 }
 
 export type CMConfig<T> = BaseCMConfig & (IABCMConfig | StaticCMConfig<T>);
---FILE---
@@ -14,7 +14,7 @@ import {deepAccess, isArray, isEmptyStr, isFn} from '../../src/utils.js';
  */
 export function fillUsersIds(bidRequest, payload) {
   if (bidRequest.hasOwnProperty('userIdAsEids')) {
-    let didMapping = {
+    const didMapping = {
       did_netid: 'netid.de',
       did_uid2: 'uidapi.com',
       did_sharedid: 'sharedid.org',
@@ -40,7 +40,7 @@ export function fillUsersIds(bidRequest, payload) {
       }],
     };
     bidRequest.userIdAsEids?.forEach(eid => {
-      for (let paramName in didMapping) {
+      for (const paramName in didMapping) {
         let targetSource = didMapping[paramName];
 
         // func support
@@ -58,14 +58,14 @@ export function fillUsersIds(bidRequest, payload) {
         }
 
         // fill payload
-        let isMatches = targetSourceType === 'eq' ? eid.source === targetSource : eid.source.match(targetSource);
+        const isMatches = targetSourceType === 'eq' ? eid.source === targetSource : eid.source.match(targetSource);
         if (isMatches) {
           if (func == null) {
             if (eid.uids?.[0]?.id) {
               payload[paramName] = eid.uids[0].id;
             }
           } else {
-             payload[paramName] = func(eid);
+            payload[paramName] = func(eid);
           }
         }
       }
@@ -82,12 +82,12 @@ export function appendToUrl(url, what) {
 }
 
 export function objectToQueryString(obj, prefix) {
-  let str = [];
+  const str = [];
   let p;
   for (p in obj) {
     if (obj.hasOwnProperty(p)) {
-      let k = prefix ? prefix + '[' + p + ']' : p;
-      let v = obj[p];
+      const k = prefix ? prefix + '[' + p + ']' : p;
+      const v = obj[p];
       if (v === null || v === undefined) continue;
       str.push((typeof v === 'object')
         ? objectToQueryString(v, k)
@@ -153,7 +153,7 @@ export function getBannerSizes(bid) {
  * @returns {object} sizeObj
  */
 export function parseSize(size) {
-  let sizeObj = {}
+  const sizeObj = {}
   sizeObj.width = parseInt(size[0], 10);
   sizeObj.height = parseInt(size[1], 10);
   return sizeObj;
@@ -178,7 +178,7 @@ export function parseSizes(sizes) {
  * @returns {*}
  */
 export function convertMediaInfoForRequest(mediaTypesInfo) {
-  let requestData = {};
+  const requestData = {};
   Object.keys(mediaTypesInfo).forEach(mediaType => {
     requestData[mediaType] = mediaTypesInfo[mediaType].map(size => {
       return size.width + 'x' + size.height;
@@ -193,7 +193,7 @@ export function convertMediaInfoForRequest(mediaTypesInfo) {
  * @param bid
  */
 export function getMediaTypesInfo(bid) {
-  let mediaTypesInfo = {};
+  const mediaTypesInfo = {};
 
   if (bid.mediaTypes) {
     Object.keys(bid.mediaTypes).forEach(mediaType => {
@@ -240,24 +240,24 @@ export function siteContentToString(content) {
   if (!content) {
     return '';
   }
-  let stringKeys = ['id', 'title', 'series', 'season', 'artist', 'genre', 'isrc', 'url', 'keywords'];
-  let intKeys = ['episode', 'context', 'livestream'];
-  let arrKeys = ['cat'];
-  let retArr = [];
+  const stringKeys = ['id', 'title', 'series', 'season', 'artist', 'genre', 'isrc', 'url', 'keywords'];
+  const intKeys = ['episode', 'context', 'livestream'];
+  const arrKeys = ['cat'];
+  const retArr = [];
   arrKeys.forEach(k => {
-    let val = deepAccess(content, k);
+    const val = deepAccess(content, k);
     if (val && Array.isArray(val)) {
       retArr.push(k + ':' + val.join('|'));
     }
   });
   intKeys.forEach(k => {
-    let val = deepAccess(content, k);
+    const val = deepAccess(content, k);
     if (val && typeof val === 'number') {
       retArr.push(k + ':' + val);
     }
   });
   stringKeys.forEach(k => {
-    let val = deepAccess(content, k);
+    const val = deepAccess(content, k);
     if (val && typeof val === 'string') {
       retArr.push(k + ':' + encodeURIComponent(val));
     }
---FILE---
@@ -7,7 +7,7 @@ import * as utils from '../../src/utils.js';
 export function getDevice() {
   let check = false;
   (function (a) {
-    let reg1 = new RegExp(
+    const reg1 = new RegExp(
       [
         '(android|bbd+|meego)',
         '.+mobile|avantgo|bada/|blackberry|blazer|compal|elaine|fennec|hiptop|iemobile|ip(hone|od)',
@@ -17,7 +17,7 @@ export function getDevice() {
       ].join(''),
       'i'
     );
-    let reg2 = new RegExp(
+    const reg2 = new RegExp(
       [
         '1207|6310|6590|3gso|4thp|50[1-6]i|770s|802s|a wa|abac|ac(er|oo|s-)',
         '|ai(ko|rn)|al(av|ca|co)|amoi|an(ex|ny|yw)|aptu|ar(ch|go)|as(te|us)|attw|au(di|-m|r |s )',
---FILE---
@@ -1,6 +1,12 @@
 import { CLIENT_SECTIONS } from '../../src/fpd/oneClient.js';
 import {compareCodeAndSlot, deepAccess, isGptPubadsDefined, uniques} from '../../src/utils.js';
 
+const slotInfoCache = new Map();
+
+export function clearSlotInfoCache() {
+  slotInfoCache.clear();
+}
+
 /**
  * Returns filter function to match adUnitCode in slot
  * @param {string} adUnitCode AdUnit code
@@ -38,14 +44,19 @@ export function getGptSlotForAdUnitCode(adUnitCode) {
  * @summary Uses the adUnit's code in order to find a matching gptSlot on the page
  */
 export function getGptSlotInfoForAdUnitCode(adUnitCode) {
+  if (slotInfoCache.has(adUnitCode)) {
+    return slotInfoCache.get(adUnitCode);
+  }
   const matchingSlot = getGptSlotForAdUnitCode(adUnitCode);
+  let info = {};
   if (matchingSlot) {
-    return {
+    info = {
       gptSlot: matchingSlot.getAdUnitPath(),
       divId: matchingSlot.getSlotElementId()
     };
   }
-  return {};
+  slotInfoCache.set(adUnitCode, info);
+  return info;
 }
 
 export const taxonomies = ['IAB_AUDIENCE_1_1', 'IAB_CONTENT_2_2'];
---FILE---
@@ -14,7 +14,7 @@ export class GreedyPromise {
     }
     const result = [];
     const callbacks = [];
-    let [resolve, reject] = [SUCCESS, FAIL].map((type) => {
+    const [resolve, reject] = [SUCCESS, FAIL].map((type) => {
       return function (value) {
         if (type === SUCCESS && typeof value?.then === 'function') {
           value.then(resolve, reject);
@@ -86,14 +86,14 @@ export class GreedyPromise {
 
   static all(promises) {
     return new this((resolve, reject) => {
-      let res = [];
+      const res = [];
       this.#collect(promises, (success, val, i) => success ? res[i] = val : reject(val), () => resolve(res));
     })
   }
 
   static allSettled(promises) {
     return new this((resolve) => {
-      let res = [];
+      const res = [];
       this.#collect(promises, (success, val, i) => res[i] = success ? {status: 'fulfilled', value: val} : {status: 'rejected', reason: val}, () => resolve(res))
     })
   }
---FILE---
@@ -82,7 +82,7 @@ function initializeClient(configParams) {
     resolveSettings
   })
 
-  let sourceEvent = makeSourceEventToSend(configParams)
+  const sourceEvent = makeSourceEventToSend(configParams)
   if (sourceEvent != null) {
     window.liQHub.push({ type: 'collect', clientRef, sourceEvent })
   }
---FILE---
@@ -15,7 +15,7 @@ export function filterBidsListByFilters(list = [], filters) {
 }
 
 export function flattenObj(obj, parent, res = {}) {
-  for (let key in obj) {
+  for (const key in obj) {
     if (Array.isArray(obj[key])) {
       continue;
     }
@@ -43,8 +43,8 @@ export function formatQS(data) {
 
 export function getWindowSize() {
   const { width, height } = getViewportSize();
-  let w = width || -1;
-  let h = height || -1;
+  const w = width || -1;
+  const h = height || -1;
   return `${w}x${h}`;
 }
 
---FILE---
@@ -1,10 +1,31 @@
-import { logError, logInfo, logWarn, generateUUID } from '../../src/utils.js';
+import { logError, logInfo, logWarn, generateUUID, isEmpty, isArray, isPlainObject, isFn } from '../../src/utils.js';
 
 const LOG_WARN_PREFIX = '[Nexverse warn]: ';
 const LOG_ERROR_PREFIX = '[Nexverse error]: ';
 const LOG_INFO_PREFIX = '[Nexverse info]: ';
 const NEXVERSE_USER_COOKIE_KEY = 'user_nexverse';
 
+export const NV_ORTB_NATIVE_TYPE_MAPPING = {
+  img: {
+    '3': 'image',
+    '1': 'icon'
+  },
+  data: {
+    '1': 'sponsoredBy',
+    '2': 'body',
+    '3': 'rating',
+    '4': 'likes',
+    '5': 'downloads',
+    '6': 'price',
+    '7': 'salePrice',
+    '8': 'phone',
+    '9': 'address',
+    '10': 'body2',
+    '11': 'displayUrl',
+    '12': 'cta'
+  }
+}
+
 /**
  * Determines the device model (if possible).
  * @returns {string} The device model or a fallback message if not identifiable.
@@ -73,7 +94,32 @@ export function isBidRequestValid(bid) {
 export function parseNativeResponse(adm) {
   try {
     const admObj = JSON.parse(adm);
-    return admObj.native;
+    if (!admObj || !admObj.native) {
+      return {};
+    }
+    const { assets, link, imptrackers, jstracker } = admObj.native;
+    const result = {
+      clickUrl: (link && link.url) ? link.url : '',
+      clickTrackers: (link && link.clicktrackers && isArray(link.clicktrackers)) ? link.clicktrackers : [],
+      impressionTrackers: (imptrackers && isArray(imptrackers)) ? imptrackers : [],
+      javascriptTrackers: (jstracker && isArray(jstracker)) ? jstracker : [],
+    };
+    if (isArray(assets)) {
+      assets.forEach(asset => {
+        if (!isEmpty(asset.title) && !isEmpty(asset.title.text)) {
+          result.title = asset.title.text
+        } else if (!isEmpty(asset.img)) {
+          result[NV_ORTB_NATIVE_TYPE_MAPPING.img[asset.img.type]] = {
+            url: asset.img.url,
+            height: asset.img.h,
+            width: asset.img.w
+          }
+        } else if (!isEmpty(asset.data)) {
+          result[NV_ORTB_NATIVE_TYPE_MAPPING.data[asset.data.type]] = asset.data.value
+        }
+      });
+    }
+    return result;
   } catch (e) {
     printLog('error', `Error parsing native response: `, e)
     logError(`${LOG_ERROR_PREFIX} Error parsing native response: `, e);
@@ -119,7 +165,7 @@ export const getUid = (storage) => {
     nexverseUid = generateUUID();
   }
   try {
-    const expirationInMs = 60 * 60 * 24 * 1000; // 1 day in milliseconds
+    const expirationInMs = 60 * 60 * 24 * 365 * 1000; // 1 year in milliseconds
     const expirationTime = new Date(Date.now() + expirationInMs); // Set expiration time
     // Set the cookie with the expiration date
     storage.setCookie(NEXVERSE_USER_COOKIE_KEY, nexverseUid, expirationTime.toUTCString());
@@ -128,3 +174,11 @@ export const getUid = (storage) => {
   }
   return nexverseUid;
 };
+
+export const getBidFloor = (bid, creative) => {
+  let floorInfo = isFn(bid.getFloor) ? bid.getFloor({ currency: 'USD', mediaType: creative, size: '*' }) : {};
+  if (isPlainObject(floorInfo) && !isNaN(floorInfo.floor)) {
+    return floorInfo.floor
+  }
+  return (bid.params.bidFloor ? bid.params.bidFloor : 0.0);
+}
---FILE---
@@ -19,13 +19,13 @@ const OUTSTREAM_RENDERER_URL = 'https://acdn.adnxs.com/video/outstream/ANOutstre
  *
  */
 
- /**
-  * Register the user sync pixels which should be dropped after the auction.
-  *
-  * @param {SyncOptions} syncOptions Which user syncs are allowed?
-  * @param {ServerResponse[]} serverResponses List of server's responses.
-  * @return {UserSync[]} The user syncs which should be dropped.
-  */
+/**
+ * Register the user sync pixels which should be dropped after the auction.
+ *
+ * @param {SyncOptions} syncOptions Which user syncs are allowed?
+ * @param {ServerResponse[]} serverResponses List of server's responses.
+ * @return {UserSync[]} The user syncs which should be dropped.
+ */
 export function getUserSyncs(syncOptions, serverResponses, gdprConsent, uspConsent) {
   if (typeof serverResponses === 'object' &&
   serverResponses != null &&
@@ -135,7 +135,7 @@ export function createResponse(bid, respBody) {
 
   if (bid.ext.mediaType === NATIVE) {
     try {
-        response.native = { ortb: JSON.parse(bid.adm) }
+      response.native = { ortb: JSON.parse(bid.adm) }
     } catch (e) {}
   }
   return response;
---FILE---
@@ -42,7 +42,7 @@ function kwarrayRule(section) {
   return (ortb2) => {
     const kwarray = ortb2[section]?.kwarray;
     if (kwarray != null) {
-      let kw = (ortb2[section].keywords || '').split(',');
+      const kw = (ortb2[section].keywords || '').split(',');
       if (Array.isArray(kwarray)) kw.push(...kwarray);
       ortb2[section].keywords = kw.join(',');
       return () => delete ortb2[section].kwarray;
---FILE---
@@ -13,98 +13,98 @@ import type {AdapterResponse} from "../../src/adapters/bidderFactory.ts";
 import type {ORTBResponse} from "../../src/types/ortb/response";
 
 type Context = {
-    [key: string]: unknown;
-    /**
-     * A currency string (e.g. `'EUR'`). If specified, overrides the currency to use for computing price floors and `request.cur`.
-     * If omitted, both default to `getConfig('currency.adServerCurrency')`.
-     */
-    currency?: Currency;
-    /**
-     * A bid mediaType (`'banner'`, `'video'`, or `'native'`). If specified:
-     *  - disables `imp` generation for other media types (i.e., if `context.mediaType === 'banner'`, only `imp.banner` will be populated; `imp.video` and `imp.native` will not, even if the bid request specifies them);
-     *  - is passed as the `mediaType` option to `bidRequest.getFloor` when computing price floors;
-     *  - sets `bidResponse.mediaType`.
-     */
-    mediaType?: MediaType;
-    /**
-     * A plain object that serves as the base value for `imp.native.request` (and is relevant only for native bid requests).
-     * If not specified, the only property that is guaranteed to be populated is `assets`, since Prebid does not
-     * require anything else to define a native adUnit. You can use `context.nativeRequest` to provide other properties;
-     * for example, you may want to signal support for native impression trackers by setting it to `{eventtrackers: [{event: 1, methods: [1, 2]}]}` (see also the [ORTB Native spec](https://www.iab.com/wp-content/uploads/2018/03/OpenRTB-Native-Ads-Specification-Final-1.2.pdf)).
-     */
-    nativeRequest?: Partial<NativeRequest>;
-    /**
-     * The value to set as `bidResponse.netRevenue`. This is a required property of bid responses that does not have a clear ORTB counterpart.
-     */
-    netRevenue?: boolean;
-    /**
-     * the default value to use for `bidResponse.ttl` (if the ORTB response does not provide one in `seatbid[].bid[].exp`).
-     */
-    ttl?: number;
+  [key: string]: unknown;
+  /**
+   * A currency string (e.g. `'EUR'`). If specified, overrides the currency to use for computing price floors and `request.cur`.
+   * If omitted, both default to `getConfig('currency.adServerCurrency')`.
+   */
+  currency?: Currency;
+  /**
+   * A bid mediaType (`'banner'`, `'video'`, or `'native'`). If specified:
+   *  - disables `imp` generation for other media types (i.e., if `context.mediaType === 'banner'`, only `imp.banner` will be populated; `imp.video` and `imp.native` will not, even if the bid request specifies them);
+   *  - is passed as the `mediaType` option to `bidRequest.getFloor` when computing price floors;
+   *  - sets `bidResponse.mediaType`.
+   */
+  mediaType?: MediaType;
+  /**
+   * A plain object that serves as the base value for `imp.native.request` (and is relevant only for native bid requests).
+   * If not specified, the only property that is guaranteed to be populated is `assets`, since Prebid does not
+   * require anything else to define a native adUnit. You can use `context.nativeRequest` to provide other properties;
+   * for example, you may want to signal support for native impression trackers by setting it to `{eventtrackers: [{event: 1, methods: [1, 2]}]}` (see also the [ORTB Native spec](https://www.iab.com/wp-content/uploads/2018/03/OpenRTB-Native-Ads-Specification-Final-1.2.pdf)).
+   */
+  nativeRequest?: Partial<NativeRequest>;
+  /**
+   * The value to set as `bidResponse.netRevenue`. This is a required property of bid responses that does not have a clear ORTB counterpart.
+   */
+  netRevenue?: boolean;
+  /**
+   * the default value to use for `bidResponse.ttl` (if the ORTB response does not provide one in `seatbid[].bid[].exp`).
+   */
+  ttl?: number;
 }
 
 type RequestContext = Context & {
-    /**
-     * Map from imp id to the context object used to generate that imp.
-     */
-    impContext: { [impId: string]: Context };
+  /**
+   * Map from imp id to the context object used to generate that imp.
+   */
+  impContext: { [impId: string]: Context };
 }
 
 type Params<B extends BidderCode> = {
-    [IMP]: (
-        bidRequest: BidRequest<B>,
-        context: Context & {
-            bidderRequest: BidderRequest<B>
-        }
-    ) => ORTBImp;
-    [REQUEST]: (
-        imps: ORTBImp[],
-        bidderRequest: BidderRequest<B>,
-        context: RequestContext & {
-            bidRequests: BidRequest<B>[]
-        }
-    ) => ORTBRequest;
-    [BID_RESPONSE]: (
-        bid: ORTBResponse['seatbid'][number]['bid'][number],
-        context: Context & {
-            seatbid: ORTBResponse['seatbid'][number];
-            imp: ORTBImp;
-            bidRequest: BidRequest<B>;
-            ortbRequest: ORTBRequest;
-            ortbResponse: ORTBResponse;
-        }
-    ) => BidResponse;
-    [RESPONSE]: (
-        bidResponses: BidResponse[],
-        ortbResponse: ORTBResponse,
-        context: RequestContext & {
-            ortbRequest: ORTBRequest;
-            bidderRequest: BidderRequest<B>;
-            bidRequests: BidRequest<B>[];
-        }
-    ) => AdapterResponse
+  [IMP]: (
+    bidRequest: BidRequest<B>,
+    context: Context & {
+      bidderRequest: BidderRequest<B>
+    }
+  ) => ORTBImp;
+  [REQUEST]: (
+    imps: ORTBImp[],
+    bidderRequest: BidderRequest<B>,
+    context: RequestContext & {
+      bidRequests: BidRequest<B>[]
+    }
+  ) => ORTBRequest;
+  [BID_RESPONSE]: (
+    bid: ORTBResponse['seatbid'][number]['bid'][number],
+    context: Context & {
+      seatbid: ORTBResponse['seatbid'][number];
+      imp: ORTBImp;
+      bidRequest: BidRequest<B>;
+      ortbRequest: ORTBRequest;
+      ortbResponse: ORTBResponse;
+    }
+  ) => BidResponse;
+  [RESPONSE]: (
+    bidResponses: BidResponse[],
+    ortbResponse: ORTBResponse,
+    context: RequestContext & {
+      ortbRequest: ORTBRequest;
+      bidderRequest: BidderRequest<B>;
+      bidRequests: BidRequest<B>[];
+    }
+  ) => AdapterResponse
 }
 
 type Processors<B extends BidderCode> = {
-    [M in keyof Params<B>]?: {
-        [name: string]: (...args: [Partial<ReturnType<Params<B>[M]>>, ...Parameters<Params<B>[M]>]) => void;
-    }
+  [M in keyof Params<B>]?: {
+    [name: string]: (...args: [Partial<ReturnType<Params<B>[M]>>, ...Parameters<Params<B>[M]>]) => void;
+  }
 }
 
 type Customizers<B extends BidderCode> = {
-    [M in keyof Params<B>]?: (buildObject: Params<B>[M], ...args: Parameters<Params<B>[M]>) => ReturnType<Params<B>[M]>;
+  [M in keyof Params<B>]?: (buildObject: Params<B>[M], ...args: Parameters<Params<B>[M]>) => ReturnType<Params<B>[M]>;
 }
 
 type Overrides<B extends BidderCode> = {
-    [M in keyof Params<B>]?: {
-        [name: string]: (orig: Processors<B>[M][string], ...args: Parameters<Processors<B>[M][string]>) => void;
-    }
+  [M in keyof Params<B>]?: {
+    [name: string]: (orig: Processors<B>[M][string], ...args: Parameters<Processors<B>[M][string]>) => void;
+  }
 }
 
 type ConverterConfig<B extends BidderCode> = Customizers<B> & {
-    context?: Context;
-    processors?: () => Processors<B>;
-    overrides?: Overrides<B>;
+  context?: Context;
+  processors?: () => Processors<B>;
+  overrides?: Overrides<B>;
 }
 
 export function ortbConverter<B extends BidderCode>({
@@ -188,9 +188,9 @@ export function ortbConverter<B extends BidderCode>({
 
   return {
     toORTB({bidderRequest, bidRequests, context = {}}: {
-        bidderRequest: BidderRequest<B>,
-        bidRequests: BidRequest<B>[],
-        context?: Context
+      bidderRequest: BidderRequest<B>,
+      bidRequests?: BidRequest<B>[],
+      context?: Context
     }): ORTBRequest {
       bidRequests = bidRequests || bidderRequest.bids;
       const ctx = {
@@ -219,8 +219,8 @@ export function ortbConverter<B extends BidderCode>({
       return request;
     },
     fromORTB({request, response}: {
-        request: ORTBRequest;
-        response: ORTBResponse;
+      request: ORTBRequest;
+      response: ORTBResponse | null;
     }): AdapterResponse {
       const ctx = REQ_CTX.get(request);
       if (ctx == null) {
@@ -230,7 +230,7 @@ export function ortbConverter<B extends BidderCode>({
         return Object.assign(ctx, {ortbRequest: request}, extraParams);
       }
       const impsById = Object.fromEntries((request.imp || []).map(imp => [imp.id, imp]));
-      const bidResponses = (response.seatbid || []).flatMap(seatbid =>
+      const bidResponses = (response?.seatbid || []).flatMap(seatbid =>
         (seatbid.bid || []).map((bid) => {
           if (impsById.hasOwnProperty(bid.impid) && ctx.imp.hasOwnProperty(bid.impid)) {
             return buildBidResponse(bid, augmentContext(ctx.imp[bid.impid], {imp: impsById[bid.impid], seatbid, ortbResponse: response}));
---FILE---
@@ -1,7 +1,7 @@
 import {deepSetValue} from '../../../src/utils.js';
 
 export function setImpBidParams(imp, bidRequest) {
-  let params = bidRequest.params;
+  const params = bidRequest.params;
   if (params) {
     deepSetValue(
       imp,
---FILE---
@@ -8,7 +8,7 @@ import { interpretNativeBid } from './bidNativeUtils.js';
 export const buildRequests = (endpoint) => (validBidRequests = [], bidderRequest) => {
   validBidRequests = convertOrtbRequestToProprietaryNative(validBidRequests);
   var city = Intl.DateTimeFormat().resolvedOptions().timeZone;
-  let req = {
+  const req = {
     id: validBidRequests[0].auctionId,
     imp: validBidRequests.map(slot => mapImpression(slot, bidderRequest)),
     user: {
@@ -79,7 +79,7 @@ export function onBidWon(bid) {
 }
 
 export function macroReplace(adm, cpm) {
-  let replacedadm = replaceAuctionPrice(adm, cpm);
+  const replacedadm = replaceAuctionPrice(adm, cpm);
   return replacedadm;
 }
 
@@ -99,7 +99,7 @@ function mapImpression(slot, bidderRequest) {
 
 function mapNative(slot) {
   if (slot.mediaType === 'native' || slot?.mediaTypes?.native) {
-    let request = {
+    const request = {
       assets: slot.nativeOrtbRequest.assets || slot.nativeParams.ortb.assets,
       ver: '1.2'
     };
@@ -111,7 +111,7 @@ function mapNative(slot) {
 
 function mapBanner(slot) {
   if (slot.mediaTypes.banner) {
-    let format = (slot.mediaTypes.banner.sizes || slot.sizes).map(size => {
+    const format = (slot.mediaTypes.banner.sizes || slot.sizes).map(size => {
       return { w: size[0], h: size[1] }
     });
 
@@ -130,7 +130,7 @@ export function buildBidResponse(serverResponse) {
         return;
       }
       if (serverBid.adm.indexOf('{') === 0) {
-        let interpretedBid = interpretNativeBid(serverBid);
+        const interpretedBid = interpretNativeBid(serverBid);
         bids.push(interpretedBid
         );
       } else {
---FILE---
@@ -92,9 +92,9 @@ export const buildBidRequests = (adurl) => (validBidRequests = [], bidderRequest
 }
 
 export function interpretResponse(serverResponse) {
-  let response = [];
+  const response = [];
   for (let i = 0; i < serverResponse.body.length; i++) {
-    let resItem = serverResponse.body[i];
+    const resItem = serverResponse.body[i];
     if (isBidResponseValid(resItem)) {
       const advertiserDomains = resItem.adomain && resItem.adomain.length ? resItem.adomain : [];
       resItem.meta = { ...resItem.meta, advertiserDomains };
@@ -120,7 +120,7 @@ export function consentCheck(bidderRequest, req) {
 }
 
 export const buildUserSyncs = (syncOptions, serverResponses, gdprConsent, uspConsent, syncEndpoint) => {
-  let syncType = syncOptions.iframeEnabled ? 'iframe' : 'image';
+  const syncType = syncOptions.iframeEnabled ? 'iframe' : 'image';
   const isCk2trk = syncEndpoint.includes('ck.2trk.info');
 
   let syncUrl = isCk2trk ? syncEndpoint : `${syncEndpoint}/${syncType}?pbjs=1`;
---FILE---
@@ -2,7 +2,7 @@ import {BANNER, NATIVE, VIDEO} from '../../src/mediaTypes.js';
 
 const OW_GVLID = 280
 export const SUPPORTED_AD_TYPES = [BANNER, VIDEO, NATIVE];
-export const ADAPTER_VERSION = '7.0.0';
+export const ADAPTER_VERSION = '8.0.0';
 export const DEFAULT_TTL = 360;
 export const DEFAULT_CURRENCY = 'USD';
 export const BASE_URL = 'https://hb.yellowblue.io/';
---FILE---
@@ -26,7 +26,7 @@ export const makeBaseSpec = (baseUrl, modes) => {
       const testMode = generalObject.params.testMode;
       const rtbDomain = generalObject.params.rtbDomain || baseUrl;
 
-      combinedRequestsObject.params = generateGeneralParams(generalObject, bidderRequest);
+      combinedRequestsObject.params = generateGeneralParams(generalObject, bidderRequest, ADAPTER_VERSION);
       combinedRequestsObject.bids = generateBidsParams(validBidRequests, bidderRequest);
 
       return {
@@ -113,7 +113,7 @@ export function getFloor(bid) {
   const mediaTypes = getBidRequestMediaTypes(bid)
   const firstMediaType = mediaTypes[0];
 
-  let floorResult = bid.getFloor({
+  const floorResult = bid.getFloor({
     currency: 'USD',
     mediaType: mediaTypes.length === 1 ? firstMediaType : '*',
     size: '*'
@@ -399,6 +399,11 @@ export function generateGeneralParams(generalObject, bidderRequest, adapterVersi
     generalParams.device = ortb2Metadata.device;
   }
 
+  const previousAuctionInfo = deepAccess(bidderRequest, 'ortb2.ext.prebid.previousauctioninfo')
+  if (previousAuctionInfo) {
+    generalParams.prev_auction_info = JSON.stringify(previousAuctionInfo);
+  }
+
   if (syncEnabled) {
     const allowedSyncMethod = getAllowedSyncMethod(filterSettings, bidderCode);
     if (allowedSyncMethod) {
---FILE---
@@ -11,7 +11,7 @@ export function getAdUnitSizes(adUnit) {
 
   let sizes = [];
   if (adUnit.mediaTypes && adUnit.mediaTypes.banner && Array.isArray(adUnit.mediaTypes.banner.sizes)) {
-    let bannerSizes = adUnit.mediaTypes.banner.sizes;
+    const bannerSizes = adUnit.mediaTypes.banner.sizes;
     if (Array.isArray(bannerSizes[0])) {
       sizes = bannerSizes;
     } else {
@@ -36,7 +36,7 @@ export function getAdUnitSizes(adUnit) {
  */
 
 export function normalizeBannerSizes(bidSizes) {
-  let sizes = [];
+  const sizes = [];
   if (Array.isArray(bidSizes) && bidSizes.length === 2 && !Array.isArray(bidSizes[0])) {
     sizes.push({
       width: parseInt(bidSizes[0], 10),
---FILE---
@@ -6,7 +6,7 @@ import * as utils from '../../src/utils.js';
  * @return {Object}
  */
 export function transformSizes(requestSizes) {
-  let sizes = [];
+  const sizes = [];
   let sizeObj = {};
 
   if (
@@ -19,7 +19,7 @@ export function transformSizes(requestSizes) {
     sizes.push(sizeObj);
   } else if (typeof requestSizes === 'object') {
     for (let i = 0; i < requestSizes.length; i++) {
-      let size = requestSizes[i];
+      const size = requestSizes[i];
       sizeObj = {};
       sizeObj.width = parseInt(size[0], 10);
       sizeObj.height = parseInt(size[1], 10);
---FILE---
@@ -6,7 +6,7 @@ export function getStorageDisclosureSummary(moduleNames, getModuleMetadata) {
   moduleNames.forEach(moduleName => {
     const disclosure = getModuleMetadata(moduleName)?.disclosures;
     if (!disclosure) return;
-    Object.entries(disclosure).forEach(([url, identifiers]) => {
+    Object.entries(disclosure).forEach(([url, {disclosures: identifiers}]) => {
       if (summary.hasOwnProperty(url)) {
         summary[url].forEach(({disclosedBy}) => disclosedBy.push(moduleName));
       } else if (identifiers?.length > 0) {
---FILE---
@@ -198,9 +198,9 @@ export const buildRequests = (adUrl) => (validBidRequests = [], bidderRequest =
 
 export function interpretResponseBuilder({addtlBidValidation = (bid) => true} = {}) {
   return function (serverResponse) {
-    let response = [];
+    const response = [];
     for (let i = 0; i < serverResponse.body.length; i++) {
-      let resItem = serverResponse.body[i];
+      const resItem = serverResponse.body[i];
       if (isBidResponseValid(resItem) && addtlBidValidation(resItem)) {
         const advertiserDomains = resItem.adomain && resItem.adomain.length ? resItem.adomain : [];
         resItem.meta = { ...resItem.meta, advertiserDomains };
---FILE---
@@ -182,7 +182,7 @@ function refreshTokenAndStore(baseUrl, token, clientId, storageManager, _logInfo
       originalToken: token,
       latestToken: response.identity,
     };
-    let storedTokens = storageManager.getStoredValueWithFallback();
+    const storedTokens = storageManager.getStoredValueWithFallback();
     if (storedTokens?.originalIdentity) tokens.originalIdentity = storedTokens.originalIdentity;
     storageManager.storeValue(tokens);
     return tokens;
@@ -688,6 +688,7 @@ if (FEATURES.UID2_CSTG) {
 }
 
 export function Uid2GetId(config, prebidStorageManager, _logInfo, _logWarn) {
+  // eslint-disable-next-line no-restricted-syntax
   const logInfo = (...args) => logInfoWrapper(_logInfo, ...args);
 
   let suppliedToken = null;
@@ -789,7 +790,7 @@ export function Uid2GetId(config, prebidStorageManager, _logInfo, _logWarn) {
 export function extractIdentityFromParams(params) {
   const keysToCheck = ['emailHash', 'phoneHash', 'email', 'phone'];
 
-  for (let key of keysToCheck) {
+  for (const key of keysToCheck) {
     if (params.hasOwnProperty(key)) {
       return { [key]: params[key] };
     }
---FILE---
@@ -1,7 +0,0 @@
-export function tryAppendQueryString(existingUrl, key, value) {
-  if (value) {
-    return existingUrl + key + '=' + encodeURIComponent(value) + '&';
-  }
-
-  return existingUrl;
-}
---FILE---
@@ -0,0 +1,7 @@
+export function tryAppendQueryString(existingUrl: string, key: string, value: string): string {
+  if (value) {
+    return `${existingUrl}${key}=${encodeURIComponent(value)}&`;
+  }
+
+  return existingUrl;
+}
---FILE---
@@ -1,5 +1,5 @@
 export function getUserSyncParams(gdprConsent, uspConsent, gppConsent) {
-  let params = {};
+  const params = {};
 
   if (gdprConsent) {
     if (typeof gdprConsent.gdprApplies === 'boolean') {
---FILE---
@@ -75,7 +75,7 @@ export function insertVastTrackers(trackers, vastXml) {
 }
 
 export function getVastTrackers(bid, {index = auctionManager.index}) {
-  let trackers = [];
+  const trackers = [];
   vastTrackers.filter(
     ({
       moduleType,
@@ -85,7 +85,7 @@ export function getVastTrackers(bid, {index = auctionManager.index}) {
   ).forEach(({trackerFn}) => {
     const auction = index.getAuction(bid).getProperties();
     const bidRequest = index.getBidRequest(bid);
-    let trackersToAdd = trackerFn(bid, {auction, bidRequest});
+    const trackersToAdd = trackerFn(bid, {auction, bidRequest});
     trackersToAdd.forEach(trackerToAdd => {
       if (isValidVastTracker(trackers, trackerToAdd)) {
         trackers.push(trackerToAdd);
---FILE---
@@ -260,7 +260,7 @@ export function buildRequestData(bid, topWindowUrl, sizes, bidderRequest, bidder
     }
   }
 
-  let data = {
+  const data = {
     url: encodeURIComponent(topWindowUrl),
     uqs: getTopWindowQueryParams(),
     cb: Date.now(),
@@ -362,7 +362,7 @@ export function createInterpretResponseFn(bidderCode, allowSingleRequest) {
     const reqBidId = request?.data?.bidId;
     const {results} = serverResponse.body;
 
-    let output = [];
+    const output = [];
 
     try {
       results.forEach((result, i) => {
---FILE---
@@ -98,11 +98,11 @@ export const videoEvents = {
 } as const;
 
 export const additionalEvents = [
-    AUCTION_AD_LOAD_ATTEMPT,
-    AUCTION_AD_LOAD_QUEUED,
-    AUCTION_AD_LOAD_ABORT,
-    BID_IMPRESSION,
-    BID_ERROR
+  AUCTION_AD_LOAD_ATTEMPT,
+  AUCTION_AD_LOAD_QUEUED,
+  AUCTION_AD_LOAD_ABORT,
+  BID_IMPRESSION,
+  BID_ERROR
 ] as const;
 
 type Event = { [K in keyof typeof videoEvents]: (typeof videoEvents)[K] }[keyof typeof videoEvents] | typeof additionalEvents[number];
---FILE---
@@ -3,7 +3,7 @@ import {getWinDimensions, getWindowTop} from '../../src/utils.js';
 export function getViewportCoordinates() {
   try {
     const win = getWindowTop();
-    let { scrollY: top, scrollX: left } = win;
+    const { scrollY: top, scrollX: left } = win;
     const { height: innerHeight, width: innerWidth } = getViewportSize();
     return { top, right: left + innerWidth, bottom: top + innerHeight, left };
   } catch (e) {
---FILE---
@@ -6,7 +6,7 @@ export function getBidFloor(bid, currency = 'USD') {
     return null;
   }
 
-  let floor = bid.getFloor({
+  const floor = bid.getFloor({
     currency,
     mediaType: '*',
     size: '*'
@@ -19,15 +19,17 @@ export function getBidFloor(bid, currency = 'USD') {
   return null;
 }
 
-export function isBidRequestValid(bid) {
+export function isBidRequestValid(bid, requiredParams = ['pid', 'env']) {
   if (bid && typeof bid.params !== 'object') {
     logError('Params is not defined or is incorrect in the bidder settings');
     return false;
   }
 
-  if (!getBidIdParameter('env', bid.params) || !getBidIdParameter('pid', bid.params)) {
-    logError('Env or pid is not present in bidder params');
-    return false;
+  for (const param of requiredParams) {
+    if (!getBidIdParameter(param, bid.params)) {
+      logError(`Required param "${param}" is missing in bidder params`);
+      return false;
+    }
   }
 
   if (deepAccess(bid, 'mediaTypes.video') && !isArray(deepAccess(bid, 'mediaTypes.video.playerSize'))) {
---FILE---
@@ -5,7 +5,9 @@ import moduleMetadata from './modules.json' with {type: 'json'};
 import coreMetadata from './core.json' with {type: 'json'};
 
 import overrides from './overrides.mjs';
-import {fetchDisclosure, getDisclosureUrl} from './storageDisclosure.mjs';
+import {fetchDisclosure, getDisclosureUrl, logErrorSummary} from './storageDisclosure.mjs';
+
+const MAX_DISCLOSURE_AGE_DAYS = 14;
 
 function matches(moduleName, moduleSuffix) {
   moduleSuffix = moduleSuffix.toLowerCase();
@@ -23,14 +25,54 @@ const modules = {
   RtdProvider: 'rtd'
 };
 
-async function metadataFor(metas) {
+function previousDisclosure(moduleName, {componentType, componentName, disclosureURL}) {
+  return new Promise((resolve, reject) => {
+    function noPreviousDisclosure() {
+      console.info(`No previously fetched disclosure available for "${componentType}.${componentName}" (url: ${disclosureURL})`);
+      resolve(null);
+    }
+    fs.readFile(moduleMetadataPath(moduleName), (err, data) => {
+      if (err) {
+        err.code === 'ENOENT' ? noPreviousDisclosure() : reject(err);
+      } else {
+        try {
+          const disclosure = JSON.parse(data.toString()).disclosures?.[disclosureURL];
+          if (disclosure == null || disclosure.disclosures == null) {
+            noPreviousDisclosure();
+          } else {
+            const disclosureAgeDays = ((new Date()).getTime() - new Date(disclosure.timestamp).getTime()) /
+              (1000 * 60  * 60 * 24);
+            if (disclosureAgeDays <= MAX_DISCLOSURE_AGE_DAYS) {
+              console.info(`Using previously fetched disclosure for ${componentType}.${componentName}" (url: ${disclosureURL}, disclosure is ${Math.floor(disclosureAgeDays)} days old)`);
+              resolve(disclosure)
+            } else {
+              console.warn(`Previously fetched disclosure for ${componentType}.${componentName}" (url: ${disclosureURL}) is too old (${Math.floor(disclosureAgeDays)} days) and won't be reused`);
+              resolve(null);
+            }
+          }
+        } catch (e) {
+          reject(e);
+        }
+      }
+    })
+  })
+
+}
+
+async function metadataFor(moduleName, metas) {
   const disclosures = {};
   for (const meta of metas) {
     if (meta.disclosureURL == null && meta.gvlid != null) {
       meta.disclosureURL = await getDisclosureUrl(meta.gvlid);
     }
     if (meta.disclosureURL) {
-      const disclosure = await fetchDisclosure(meta);
+      const disclosure = {
+        timestamp: new Date().toISOString(),
+        disclosures: await fetchDisclosure(meta)
+      };
+      if (disclosure.disclosures == null) {
+        Object.assign(disclosure, await previousDisclosure(moduleName, meta));
+      }
       disclosures[meta.disclosureURL] = disclosure;
     }
   }
@@ -56,10 +98,14 @@ async function compileCoreMetadata() {
   return Object.keys(modules);
 }
 
+function moduleMetadataPath(moduleName) {
+  return path.resolve(`./metadata/modules/${moduleName}.json`);
+}
+
 async function updateModuleMetadata(moduleName, metadata) {
   fs.writeFileSync(
-    path.resolve(`./metadata/modules/${moduleName}.json`),
-    JSON.stringify(await metadataFor(metadata), null, 2)
+    moduleMetadataPath(moduleName),
+    JSON.stringify(await metadataFor(moduleName, metadata), null, 2)
   );
 }
 
@@ -111,6 +157,7 @@ async function compileModuleMetadata() {
 export default async function compileMetadata() {
   const allModules = new Set((await compileCoreMetadata())
     .concat(await compileModuleMetadata()));
+  logErrorSummary();
   fs.readdirSync('./metadata/modules')
     .map(name => path.parse(name))
     .filter(({name}) => !allModules.has(name))
---FILE---
@@ -3228,6 +3228,13 @@
       "gvlid": null,
       "disclosureURL": null
     },
+    {
+      "componentType": "bidder",
+      "componentName": "oprx",
+      "aliasOf": null,
+      "gvlid": null,
+      "disclosureURL": null
+    },
     {
       "componentType": "bidder",
       "componentName": "opsco",
@@ -3725,6 +3732,13 @@
       "gvlid": 1176,
       "disclosureURL": null
     },
+    {
+      "componentType": "bidder",
+      "componentName": "robustApps",
+      "aliasOf": null,
+      "gvlid": null,
+      "disclosureURL": null
+    },
     {
       "componentType": "bidder",
       "componentName": "robusta",
@@ -4766,6 +4780,12 @@
       "gvlid": null,
       "disclosureURL": "local://modules/chromeAiRtdProvider.json"
     },
+    {
+      "componentType": "rtd",
+      "componentName": "humansecurityMalvDefense",
+      "gvlid": null,
+      "disclosureURL": null
+    },
     {
       "componentType": "rtd",
       "componentName": "clean.io",
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://platform.33across.com/disclosures.json": []
+    "https://platform.33across.com/disclosures.json": {
+      "timestamp": "2025-07-14T20:27:49.548Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://platform.33across.com/disclosures.json": []
+    "https://platform.33across.com/disclosures.json": {
+      "timestamp": "2025-07-14T20:27:49.628Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://privacy.acuityads.com/deviceStorageDisclosure.json": []
+    "https://privacy.acuityads.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:27:49.631Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adagio.io/deviceStorageDisclosure.json": []
+    "https://adagio.io/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:27:49.667Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adagio.io/deviceStorageDisclosure.json": []
+    "https://adagio.io/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:27:49.707Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.addefend.com/deviceStorage.json": []
+    "https://www.addefend.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:49.707Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://site.adform.com/assets/devicestorage.json": []
+    "https://site.adform.com/assets/devicestorage.json": {
+      "timestamp": "2025-07-14T20:27:50.428Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://spicyrtb.com/static/iab-disclosure.json": []
+    "https://spicyrtb.com/static/iab-disclosure.json": {
+      "timestamp": "2025-07-14T20:27:50.428Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adhese.com/deviceStorage.json": []
+    "https://adhese.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:50.781Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,18 +1,21 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.adkernel.com/deviceStorage.json": [
-      {
-        "identifier": "adk_rtb_conv_id",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7
-        ]
-      }
-    ]
+    "https://static.adkernel.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:51.050Z",
+      "disclosures": [
+        {
+          "identifier": "adk_rtb_conv_id",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,21 +1,33 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.adkernel.com/deviceStorage.json": [
-      {
-        "identifier": "adk_rtb_conv_id",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7
-        ]
-      }
-    ],
-    "https://data.converge-digital.com/deviceStorage.json": [],
-    "https://spinx.biz/tcf-spinx.json": [],
-    "https://gdpr.memob.com/deviceStorage.json": []
+    "https://static.adkernel.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:51.082Z",
+      "disclosures": [
+        {
+          "identifier": "adk_rtb_conv_id",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7
+          ]
+        }
+      ]
+    },
+    "https://data.converge-digital.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:51.082Z",
+      "disclosures": []
+    },
+    "https://spinx.biz/tcf-spinx.json": {
+      "timestamp": "2025-07-14T20:27:52.488Z",
+      "disclosures": []
+    },
+    "https://gdpr.memob.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:53.226Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,15 +1,21 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.admatic.de/iab-europe/tcfv2/disclosure.json": [
-      {
-        "identifier": "px_pbjs",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": []
-      }
-    ],
-    "https://adtarget.com.tr/.well-known/deviceStorage.json": []
+    "https://static.admatic.de/iab-europe/tcfv2/disclosure.json": {
+      "timestamp": "2025-07-14T20:27:53.827Z",
+      "disclosures": [
+        {
+          "identifier": "px_pbjs",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": []
+        }
+      ]
+    },
+    "https://adtarget.com.tr/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:53.351Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://admixer.com/tcf.json": []
+    "https://admixer.com/tcf.json": {
+      "timestamp": "2025-07-14T20:27:53.827Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://admixer.com/tcf.json": []
+    "https://admixer.com/tcf.json": {
+      "timestamp": "2025-07-14T20:27:54.207Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,80 +1,70 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adnow.com/vdsod.json": [
-      {
-        "identifier": "SC_unique_*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          4,
-          6
-        ]
-      },
-      {
-        "identifier": "SC_showNum_*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4,
-          6
-        ]
-      },
-      {
-        "identifier": "SC_showNumExpires_*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4,
-          6
-        ]
-      },
-      {
-        "identifier": "SC_showNumV_*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4,
-          6
-        ]
-      },
-      {
-        "identifier": "SC_showNumVExpires_*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4,
-          6
-        ]
-      },
-      {
-        "identifier": "SC_dsp_uuid_v3_*",
-        "type": "cookie",
-        "maxAgeSeconds": 1209600,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          6
-        ]
-      }
-    ]
+    "https://adnow.com/vdsod.json": {
+      "timestamp": "2025-07-14T20:27:54.207Z",
+      "disclosures": [
+        {
+          "identifier": "SC_unique_*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SC_showNum_*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SC_showNumExpires_*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SC_showNumV_*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SC_showNumVExpires_*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SC_dsp_uuid_v3_*",
+          "type": "cookie",
+          "maxAgeSeconds": 1209600,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,19 +1,22 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://delivery.adnuntius.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "adn.metaData",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          4,
-          7
-        ]
-      }
-    ]
+    "https://delivery.adnuntius.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:54.422Z",
+      "disclosures": [
+        {
+          "identifier": "adn.metaData",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            4,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,19 +1,22 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://delivery.adnuntius.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "adn.metaData",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          4,
-          7
-        ]
-      }
-    ]
+    "https://delivery.adnuntius.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:54.740Z",
+      "disclosures": [
+        {
+          "identifier": "adn.metaData",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            4,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://assets.adotmob.com/tcf/tcf.json": []
+    "https://assets.adotmob.com/tcf/tcf.json": {
+      "timestamp": "2025-07-14T20:27:54.741Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adserver.adpone.com/deviceStorage.json": []
+    "https://adserver.adpone.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:54.773Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://api.adquery.io/tcf/adQuery.json": []
+    "https://api.adquery.io/tcf/adQuery.json": {
+      "timestamp": "2025-07-14T20:27:54.802Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://api.adquery.io/tcf/adQuery.json": []
+    "https://api.adquery.io/tcf/adQuery.json": {
+      "timestamp": "2025-07-14T20:27:55.231Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.adrino.cloud/iab/device-storage.json": []
+    "https://cdn.adrino.cloud/iab/device-storage.json": {
+      "timestamp": "2025-07-14T20:27:55.231Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adsinteractive.com/vendor.json": []
+    "https://adsinteractive.com/vendor.json": {
+      "timestamp": "2025-07-14T20:27:55.293Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adtarget.com.tr/.well-known/deviceStorage.json": []
+    "https://adtarget.com.tr/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:55.584Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,80 +1,89 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adtelligent.com/.well-known/deviceStorage.json": [],
-    "https://www.selectmedia.asia/gdpr/devicestorage.json": [
-      {
-        "identifier": "waterFallCacheAnsKey_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "waterFallCacheAnsAllKey",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "adSourceKey",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "SESSION_USER",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "DAILY_USER",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "NEW_USER",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "test",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      }
-    ],
-    "https://orangeclickmedia.com/device_storage_disclosure.json": []
+    "https://adtelligent.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:55.584Z",
+      "disclosures": []
+    },
+    "https://www.selectmedia.asia/gdpr/devicestorage.json": {
+      "timestamp": "2025-07-14T20:27:55.596Z",
+      "disclosures": [
+        {
+          "identifier": "waterFallCacheAnsKey_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "waterFallCacheAnsAllKey",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "adSourceKey",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "SESSION_USER",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "DAILY_USER",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "NEW_USER",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "test",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        }
+      ]
+    },
+    "https://orangeclickmedia.com/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:27:55.740Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adtelligent.com/.well-known/deviceStorage.json": []
+    "https://adtelligent.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:55.803Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s.d.adup-tech.com/gdpr/deviceStorage.json": []
+    "https://s.d.adup-tech.com/gdpr/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:55.806Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adyoulike.com/deviceStorageDisclosureURL.json": []
+    "https://adyoulike.com/deviceStorageDisclosureURL.json": {
+      "timestamp": "2025-07-14T20:27:55.826Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.aidem.com/tcf.json": []
+    "https://www.aidem.com/tcf.json": {
+      "timestamp": "2025-07-14T20:27:56.267Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.wearemiq.com/privacy-and-compliance/devicestoragedisclosures.json": []
+    "https://www.wearemiq.com/privacy-and-compliance/devicestoragedisclosures.json": {
+      "timestamp": "2025-07-14T20:27:56.469Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://d1xjh92lb8fey3.cloudfront.net/tcf/alkimi_exchange_tcf.json": []
+    "https://d1xjh92lb8fey3.cloudfront.net/tcf/alkimi_exchange_tcf.json": {
+      "timestamp": "2025-07-14T20:27:56.499Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ads-static.ampliffy.com/iab/device-storage-disclosures.json": null
+    "https://ads-static.ampliffy.com/iab/device-storage-disclosures.json": {
+      "timestamp": "2025-07-14T20:27:56.781Z",
+      "disclosures": null
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://assets.a-mo.net/tcf/device-storage.json": []
+    "https://assets.a-mo.net/tcf/device-storage.json": {
+      "timestamp": "2025-07-14T20:27:59.307Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://assets.a-mo.net/tcf/device-storage.json": []
+    "https://assets.a-mo.net/tcf/device-storage.json": {
+      "timestamp": "2025-07-14T20:27:59.338Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,19 +1,22 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://player.aniview.com/gdpr/gdpr.json": [
-      {
-        "identifier": "av_*",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7
-        ]
-      }
-    ]
+    "https://player.aniview.com/gdpr/gdpr.json": {
+      "timestamp": "2025-07-14T20:27:59.339Z",
+      "disclosures": [
+        {
+          "identifier": "av_*",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,45 +1,48 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.anonymised.io/deviceStorage.json": [
-      {
-        "identifier": "oidc.user*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "cohort_ids",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          4
-        ]
-      },
-      {
-        "identifier": "idw-fe-id",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://static.anonymised.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:27:59.699Z",
+      "disclosures": [
+        {
+          "identifier": "oidc.user*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "cohort_ids",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            4
+          ]
+        },
+        {
+          "identifier": "idw-fe-id",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,261 +1,264 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.appier.com/deviceStorage.json": [
-      {
-        "identifier": "_atrk_ssid",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_atrk_sessidx",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "appier_tp",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_atrk_uid",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "_atrk_xuid",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "_atrk_siteuid",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "panoramald",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "panoramald_expiry",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "lotame_domain_check",
-        "type": "cookie",
-        "maxAgeSeconds": 10,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "appier_is_LCCV",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_page_isView_${action_id}",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_pv_counter${action_id}",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_random_unique_id_$(action_id)",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_track_3",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_utmz",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_cm_mmc",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_cm_cc",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_fbc",
-        "type": "cookie",
-        "maxAgeSeconds": 7800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_fbp",
-        "type": "cookie",
-        "maxAgeSeconds": 7800,
-        "cookieRefresh": "TRUE",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_track_atrk_cm:*",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": "",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "appier_track_fg_freq_count",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": "",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_track_fq_start_time",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": "",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_track_fq_update_time",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": "",
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "appier_track_prod_*",
-        "type": "web",
-        "maxAgeSeconds": 3024000,
-        "cookieRefresh": "",
-        "purposes": [
-          7,
-          8
-        ]
-      }
-    ]
+    "https://tcf.appier.com/deviceStorage2025.json": {
+      "timestamp": "2025-07-14T20:27:59.822Z",
+      "disclosures": [
+        {
+          "identifier": "_atrk_ssid",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_atrk_sessidx",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "appier_tp",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_atrk_uid",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "_atrk_xuid",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "_atrk_siteuid",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "panoramald",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "panoramald_expiry",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "lotame_domain_check",
+          "type": "cookie",
+          "maxAgeSeconds": 10,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "appier_is_LCCV",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_page_isView_${action_id}",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_pv_counter${action_id}",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_random_unique_id_$(action_id)",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_track_3",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_utmz",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_cm_mmc",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_cm_cc",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_fbc",
+          "type": "cookie",
+          "maxAgeSeconds": 7800,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_fbp",
+          "type": "cookie",
+          "maxAgeSeconds": 7800,
+          "cookieRefresh": true,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_track_atrk_cm:*",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "appier_track_fg_freq_count",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": null,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_track_fq_start_time",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": null,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_track_fq_update_time",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": null,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "appier_track_prod_*",
+          "type": "web",
+          "maxAgeSeconds": 3024000,
+          "cookieRefresh": null,
+          "purposes": [
+            7,
+            8
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
       "componentType": "bidder",
       "componentName": "appier",
       "aliasOf": null,
       "gvlid": 728,
-      "disclosureURL": "https://tcf.appier.com/deviceStorage.json"
+      "disclosureURL": "https://tcf.appier.com/deviceStorage2025.json"
     },
     {
       "componentType": "bidder",
---FILE---
@@ -1,11 +1,26 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://acdn.adnxs.com/gvl/1d/xandrdevicestoragedisclosures.json": [],
-    "https://tcf.emetriq.de/deviceStorageDisclosure.json": [],
-    "https://beintoo-support.b-cdn.net/deviceStorage.json": [],
-    "https://projectagora.net/1032_deviceStorageDisclosure.json": [],
-    "https://adzymic.com/tcf.json": []
+    "https://acdn.adnxs.com/gvl/1d/xandrdevicestoragedisclosures.json": {
+      "timestamp": "2025-07-14T20:28:00.478Z",
+      "disclosures": []
+    },
+    "https://tcf.emetriq.de/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:27:59.955Z",
+      "disclosures": []
+    },
+    "https://beintoo-support.b-cdn.net/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:00.000Z",
+      "disclosures": []
+    },
+    "https://projectagora.net/1032_deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:00.101Z",
+      "disclosures": []
+    },
+    "https://adzymic.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:00.478Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.thebiding.com/disclosures.json": []
+    "https://www.thebiding.com/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:00.512Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,82 +1,85 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://sak.userreport.com/tcf.json": [
-      {
-        "identifier": "apr_dsu",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "apr_tsys",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_usrp_lq",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_usrp_lq",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_usrp_ref",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          8
-        ]
-      },
-      {
-        "identifier": "_usrp_tracker",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "apr_tdc",
-        "type": "web",
-        "purposes": [
-          1,
-          4
-        ]
-      },
-      {
-        "identifier": "sak_cxense",
-        "type": "web",
-        "purposes": [
-          1,
-          4
-        ]
-      },
-      {
-        "identifier": "apr_lotame",
-        "type": "web",
-        "purposes": [
-          1,
-          4
-        ]
-      }
-    ]
+    "https://sak.userreport.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:00.570Z",
+      "disclosures": [
+        {
+          "identifier": "apr_dsu",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "apr_tsys",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_usrp_lq",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_usrp_lq",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_usrp_ref",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            8
+          ]
+        },
+        {
+          "identifier": "_usrp_tracker",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "apr_tdc",
+          "type": "web",
+          "purposes": [
+            1,
+            4
+          ]
+        },
+        {
+          "identifier": "sak_cxense",
+          "type": "web",
+          "purposes": [
+            1,
+            4
+          ]
+        },
+        {
+          "identifier": "apr_lotame",
+          "type": "web",
+          "purposes": [
+            1,
+            4
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.audiencerun.com/tcf.json": []
+    "https://www.audiencerun.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:00.587Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://axis-marketplace.com/tcf.json": []
+    "https://axis-marketplace.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:00.625Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,134 +1,137 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://sellers.improvedigital.com/tcf-cookies.json": [
-      {
-        "identifier": "tuuid",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "tuuid_lu",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "pct",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "pvt",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "ih",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "fh",
-        "type": "cookie",
-        "maxAgeSeconds": 86399,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "pxl",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "um",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "umeh",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sh",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "ad",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "uids",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      }
-    ]
+    "https://sellers.improvedigital.com/tcf-cookies.json": {
+      "timestamp": "2025-07-14T20:28:00.666Z",
+      "disclosures": [
+        {
+          "identifier": "tuuid",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "tuuid_lu",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "pct",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "pvt",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "ih",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "fh",
+          "type": "cookie",
+          "maxAgeSeconds": 86399,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "pxl",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "um",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "umeh",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sh",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "ad",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "uids",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://beop.io/deviceStorage.json": []
+    "https://beop.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:00.685Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://en.betweenx.com/deviceStorage.json": []
+    "https://en.betweenx.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:00.822Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://bidmatic.io/.well-known/deviceStorage.json": []
+    "https://bidmatic.io/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:00.850Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://privacy.bidtheatre.com/deviceStorage.json": []
+    "https://privacy.bidtheatre.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:00.863Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://bliink.io/disclosures.json": []
+    "https://bliink.io/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:01.143Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,323 +1,326 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://blockthrough.com/tcf_disclosures.json": [
-      {
-        "identifier": "BT_AA_DETECTION",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "btUserCountry",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "btUserCountryExpiry",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "btUserIsFromRestrictedCountry",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_BUNDLE_VERSION",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_DIGEST_VERSION",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_sid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_traceID",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "uids",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_pvSent",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_WHITELISTING_IFRAME_ACCESS",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_BLOCKLISTED_CREATIVES",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SOFTWALL_RENDERED",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SOFTWALL_DISMISSED",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SOFTWALL_RECOVERED",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SOFTWALL_RENDER_COUNT",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SOFTWALL_ABTEST",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_ATTRIBUTION_EXPIRY",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_PREMIUM_ADBLOCK_USER_DETECTED",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_PREMIUM_ADBLOCK_USER_DETECTION_DATE",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "BT_AM_SCA_SUCCEED",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://blockthrough.com/tcf_disclosures.json": {
+      "timestamp": "2025-07-14T20:28:01.490Z",
+      "disclosures": [
+        {
+          "identifier": "BT_AA_DETECTION",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "btUserCountry",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "btUserCountryExpiry",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "btUserIsFromRestrictedCountry",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_BUNDLE_VERSION",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_DIGEST_VERSION",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_sid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_traceID",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "uids",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_pvSent",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_WHITELISTING_IFRAME_ACCESS",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_BLOCKLISTED_CREATIVES",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SOFTWALL_RENDERED",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SOFTWALL_DISMISSED",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SOFTWALL_RECOVERED",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SOFTWALL_RENDER_COUNT",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SOFTWALL_ABTEST",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_ATTRIBUTION_EXPIRY",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_PREMIUM_ADBLOCK_USER_DETECTED",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_PREMIUM_ADBLOCK_USER_DETECTION_DATE",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "BT_AM_SCA_SUCCEED",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://getblue.io/iab/iab.json": []
+    "https://getblue.io/iab/iab.json": {
+      "timestamp": "2025-07-14T20:28:01.586Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.bluems.com/iab.json": []
+    "https://www.bluems.com/iab.json": {
+      "timestamp": "2025-07-14T20:28:01.932Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://magav.videowalldirect.com/iab/videowalldirectiab.json": []
+    "https://magav.videowalldirect.com/iab/videowalldirectiab.json": {
+      "timestamp": "2025-07-14T20:28:02.026Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,113 +1,116 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://target-video.com/vendors-device-storage-and-operational-disclosures.json": [
-      {
-        "identifier": "brid_location",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "bridBirthDate",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "bridPlayer_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "*_captions",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "*_cap",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "*_videos_played",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "*_volume",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "*_muted",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_everliked",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_likedvideos",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_shortcuts",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "Brid_schain_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      }
-    ]
+    "https://target-video.com/vendors-device-storage-and-operational-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:02.049Z",
+      "disclosures": [
+        {
+          "identifier": "brid_location",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "bridBirthDate",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "bridPlayer_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "*_captions",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "*_cap",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "*_videos_played",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "*_volume",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "*_muted",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_everliked",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_likedvideos",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_shortcuts",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "Brid_schain_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.browsiprod.com/ads/tcf.json": []
+    "https://cdn.browsiprod.com/ads/tcf.json": {
+      "timestamp": "2025-07-14T20:28:02.262Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://j.bksnimages.com/iab/devsto02.json": []
+    "https://j.bksnimages.com/iab/devsto02.json": {
+      "timestamp": "2025-07-14T20:28:02.278Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn2.caroda.io/tcfvds/2022-05-17/deviceStorage.json": []
+    "https://cdn2.caroda.io/tcfvds/2022-05-17/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:02.371Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,22 +1,25 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/categoryTranslation.json": [
-      {
-        "identifier": "iabToFwMappingkey",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "iabToFwMappingkeyPub",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/categoryTranslation.json": {
+      "timestamp": "2025-07-14T20:27:49.447Z",
+      "disclosures": [
+        {
+          "identifier": "iabToFwMappingkey",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "iabToFwMappingkeyPub",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://delivery.clickonometrics.pl/deviceStorage.json": []
+    "https://delivery.clickonometrics.pl/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:02.816Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ssp.wp.pl/deviceStorage.json": []
+    "https://ssp.wp.pl/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:03.223Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,18 +1,21 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/modules/chromeAiRtdProvider.json": [
-      {
-        "identifier": "chromeAi_detected_data",
-        "type": "web",
-        "purposes": [
-          2,
-          3,
-          4,
-          7
-        ]
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/modules/chromeAiRtdProvider.json": {
+      "timestamp": "2025-07-14T20:28:03.584Z",
+      "disclosures": [
+        {
+          "identifier": "chromeAi_detected_data",
+          "type": "web",
+          "purposes": [
+            2,
+            3,
+            4,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.marphezis.com/tcf-vendor-disclosures.json": []
+    "https://cdn.marphezis.com/tcf-vendor-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:03.586Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cncptx.com/device_storage_disclosure.json": []
+    "https://cncptx.com/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:03.601Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,34 +1,37 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://connatix.com/iab-tcf-disclosure.json": [
-      {
-        "identifier": "cnx_userId",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "cnx_player_reload",
-        "type": "cookie",
-        "maxAgeSeconds": 60,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          4,
-          7,
-          8
-        ]
-      }
-    ]
+    "https://connatix.com/iab-tcf-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:03.681Z",
+      "disclosures": [
+        {
+          "identifier": "cnx_userId",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            4,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "cnx_player_reload",
+          "type": "cookie",
+          "maxAgeSeconds": 60,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            4,
+            7,
+            8
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,58 +1,61 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://meta.legal.yahoo.com/iab-tcf/v2/device-storage-disclosure.json": [
-      {
-        "identifier": "vmcid",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "vmuuid",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tblci",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://meta.legal.yahoo.com/iab-tcf/v2/device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:03.758Z",
+      "disclosures": [
+        {
+          "identifier": "vmcid",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "vmuuid",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tblci",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.connectad.io/tcf_storage_info.json": []
+    "https://cdn.connectad.io/tcf_storage_info.json": {
+      "timestamp": "2025-07-14T20:28:03.779Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,15 +1,18 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://hb.contentexchange.me/template/deviceStorage.json": []
+    "https://hb.contentexchange.me/template/device_storage.json": {
+      "timestamp": "2025-07-14T20:28:04.209Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
       "componentType": "bidder",
       "componentName": "contentexchange",
       "aliasOf": null,
       "gvlid": 864,
-      "disclosureURL": "https://hb.contentexchange.me/template/deviceStorage.json"
+      "disclosureURL": "https://hb.contentexchange.me/template/device_storage.json"
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -1,464 +1,467 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s-usweb.dotomi.com/assets/js/taggy-js/2.16.13/device_storage_disclosure.json": [
-      {
-        "identifier": "dtm_status",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_sync",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_sync_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_tcdata",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_tcdata_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_pubcid",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_publink",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_gpc_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rl_aud",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rl_sg",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rltcdata",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rltcdata_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      }
-    ]
+    "https://s-usweb.dotomi.com/assets/js/taggy-js/2.16.13/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:04.383Z",
+      "disclosures": [
+        {
+          "identifier": "dtm_status",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_sync",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_sync_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_tcdata",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_tcdata_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_pubcid",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_publink",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_gpc_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rl_aud",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rl_sg",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rltcdata",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rltcdata_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ssp.copper6.com/deviceStorage.json": []
+    "https://ssp.copper6.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:04.404Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.aditude.com/storageaccess.json": []
+    "https://www.aditude.com/storageaccess.json": {
+      "timestamp": "2025-07-14T20:28:04.436Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,62 +1,65 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://privacy.criteo.com/iab-europe/tcfv2/disclosure": [
-      {
-        "identifier": "criteo_fast_bid",
-        "type": "web",
-        "maxAgeSeconds": 604800,
-        "purposes": []
-      },
-      {
-        "identifier": "criteo_fast_bid_expires",
-        "type": "web",
-        "maxAgeSeconds": 604800,
-        "purposes": []
-      },
-      {
-        "identifier": "cto_bundle",
-        "type": "cookie",
-        "maxAgeSeconds": 33696000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "cto_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 33696000,
-        "cookieRefresh": false,
-        "purposes": []
-      },
-      {
-        "identifier": "cto_bundle",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "cto_optout",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": []
-      }
-    ]
+    "https://privacy.criteo.com/iab-europe/tcfv2/disclosure": {
+      "timestamp": "2025-07-14T20:28:04.474Z",
+      "disclosures": [
+        {
+          "identifier": "criteo_fast_bid",
+          "type": "web",
+          "maxAgeSeconds": 604800,
+          "purposes": []
+        },
+        {
+          "identifier": "criteo_fast_bid_expires",
+          "type": "web",
+          "maxAgeSeconds": 604800,
+          "purposes": []
+        },
+        {
+          "identifier": "cto_bundle",
+          "type": "cookie",
+          "maxAgeSeconds": 33696000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "cto_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 33696000,
+          "cookieRefresh": false,
+          "purposes": []
+        },
+        {
+          "identifier": "cto_bundle",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "cto_optout",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": []
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,62 +1,65 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://privacy.criteo.com/iab-europe/tcfv2/disclosure": [
-      {
-        "identifier": "criteo_fast_bid",
-        "type": "web",
-        "maxAgeSeconds": 604800,
-        "purposes": []
-      },
-      {
-        "identifier": "criteo_fast_bid_expires",
-        "type": "web",
-        "maxAgeSeconds": 604800,
-        "purposes": []
-      },
-      {
-        "identifier": "cto_bundle",
-        "type": "cookie",
-        "maxAgeSeconds": 33696000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "cto_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 33696000,
-        "cookieRefresh": false,
-        "purposes": []
-      },
-      {
-        "identifier": "cto_bundle",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "cto_optout",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": []
-      }
-    ]
+    "https://privacy.criteo.com/iab-europe/tcfv2/disclosure": {
+      "timestamp": "2025-07-14T20:28:04.487Z",
+      "disclosures": [
+        {
+          "identifier": "criteo_fast_bid",
+          "type": "web",
+          "maxAgeSeconds": 604800,
+          "purposes": []
+        },
+        {
+          "identifier": "criteo_fast_bid_expires",
+          "type": "web",
+          "maxAgeSeconds": 604800,
+          "purposes": []
+        },
+        {
+          "identifier": "cto_bundle",
+          "type": "cookie",
+          "maxAgeSeconds": 33696000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "cto_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 33696000,
+          "cookieRefresh": false,
+          "purposes": []
+        },
+        {
+          "identifier": "cto_bundle",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "cto_optout",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": []
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.cwi.re/artifacts/iab/iab.json": []
+    "https://cdn.cwi.re/artifacts/iab/iab.json": {
+      "timestamp": "2025-07-14T20:28:04.488Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cpex.cz/storagedisclosure.json": []
+    "https://cpex.cz/storagedisclosure.json": {
+      "timestamp": "2025-07-14T20:28:04.912Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,29 +1,32 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://statics.dmcdn.net/a/vds.json": [
-      {
-        "identifier": "uid_dm",
-        "type": "cookie",
-        "maxAgeSeconds": 33696000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "v1st_dm",
-        "type": "cookie",
-        "maxAgeSeconds": 34128000,
-        "cookieRefresh": false,
-        "purposes": []
-      }
-    ]
+    "https://statics.dmcdn.net/a/vds.json": {
+      "timestamp": "2025-07-14T20:28:05.323Z",
+      "disclosures": [
+        {
+          "identifier": "uid_dm",
+          "type": "cookie",
+          "maxAgeSeconds": 33696000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "v1st_dm",
+          "type": "cookie",
+          "maxAgeSeconds": 34128000,
+          "cookieRefresh": false,
+          "purposes": []
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,15 +1,18 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/debugging.json": [
-      {
-        "identifier": "__*_debugging__",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/debugging.json": {
+      "timestamp": "2025-07-14T20:27:49.446Z",
+      "disclosures": [
+        {
+          "identifier": "__*_debugging__",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.deepintent.com/iabeurope_vendor_disclosures.json": []
+    "https://www.deepintent.com/iabeurope_vendor_disclosures.json": {
+      "timestamp": "2025-07-14T20:28:05.428Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.de17a.com/policy/deviceStorage.json": []
+    "https://cdn.de17a.com/policy/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:05.567Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.dianomi.com/device_storage.json": []
+    "https://www.dianomi.com/device_storage.json": {
+      "timestamp": "2025-07-14T20:28:05.988Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://digitalmatter.ai/disclosures.json": []
+    "https://digitalmatter.ai/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:05.990Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://a.jsrdn.com/tcf/tcf-vendor-disclosure.json": []
+    "https://a.jsrdn.com/tcf/tcf-vendor-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:06.400Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://doceree.com/.well-known/deviceStorage.json": []
+    "https://doceree.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:06.432Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://doceree.com/.well-known/deviceStorage.json": []
+    "https://doceree.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:07.310Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.adtech.app/gen/deviceStorageDisclosure/os.json": []
+    "https://tcf.adtech.app/gen/deviceStorageDisclosure/os.json": {
+      "timestamp": "2025-07-14T20:28:07.325Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://e-volution.ai/file.json": []
+    "https://e-volution.ai/file.json": {
+      "timestamp": "2025-07-14T20:28:07.963Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.serveteck.com/cdn_storage/tcf/tcf.json?a=1": []
+    "https://cdn.serveteck.com/cdn_storage/tcf/tcf.json?a=1": {
+      "timestamp": "2025-07-14T20:28:08.001Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://apps.smartadserver.com/device-storage-disclosures/equativDeviceStorageDisclosures.json": []
+    "https://apps.smartadserver.com/device-storage-disclosures/equativDeviceStorageDisclosures.json": {
+      "timestamp": "2025-07-14T20:28:08.072Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://dsp-media.eskimi.com/deviceStorage.json": []
+    "https://dsp-media.eskimi.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:08.199Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,15 +1,18 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.etarget.sk/cookies2.json": []
+    "https://www.etarget.sk/cookies3.json": {
+      "timestamp": "2025-07-14T20:28:08.349Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
       "componentType": "bidder",
       "componentName": "etarget",
       "aliasOf": null,
       "gvlid": 29,
-      "disclosureURL": "https://www.etarget.sk/cookies2.json"
+      "disclosureURL": "https://www.etarget.sk/cookies3.json"
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ttd-misc-public-assets.s3.us-west-2.amazonaws.com/deviceStorageDisclosureURL.json": []
+    "https://ttd-misc-public-assets.s3.us-west-2.amazonaws.com/deviceStorageDisclosureURL.json": {
+      "timestamp": "2025-07-14T20:28:08.892Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,41 +1,44 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://a.native7.com/tcf/deviceStorage.php": [
-      {
-        "identifier": "pn-zone-*",
-        "type": "cookie",
-        "maxAgeSeconds": 3888000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          4
-        ]
-      },
-      {
-        "identifier": "zone-cap-*",
-        "type": "cookie",
-        "maxAgeSeconds": 21600,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          4
-        ]
-      },
-      {
-        "identifier": "zone-closed-*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          4
-        ]
-      }
-    ]
+    "https://a.native7.com/tcf/deviceStorage.php": {
+      "timestamp": "2025-07-14T20:28:09.130Z",
+      "disclosures": [
+        {
+          "identifier": "pn-zone-*",
+          "type": "cookie",
+          "maxAgeSeconds": 3888000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            4
+          ]
+        },
+        {
+          "identifier": "zone-cap-*",
+          "type": "cookie",
+          "maxAgeSeconds": 21600,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            4
+          ]
+        },
+        {
+          "identifier": "zone-closed-*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            4
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,37 +1,40 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://api.feedad.com/tcf-device-disclosures.json": [
-      {
-        "identifier": "__fad_data",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__fad_data",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://api.feedad.com/tcf-device-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:09.324Z",
+      "disclosures": [
+        {
+          "identifier": "__fad_data",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__fad_data",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://iab.fwmrm.net/g/devicedisclosure.json": []
+    "https://iab.fwmrm.net/g/devicedisclosure.json": {
+      "timestamp": "2025-07-14T20:28:09.449Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.gamoshi.com/disclosures-client-storage.json": []
+    "https://www.gamoshi.com/disclosures-client-storage.json": {
+      "timestamp": "2025-07-14T20:28:09.534Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,35 +1,38 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://player.glomex.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "glomexUser",
-        "type": "web",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ET_EventCollector_SessionInstallationId",
-        "type": "web",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      }
-    ]
+    "https://player.glomex.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:09.619Z",
+      "disclosures": [
+        {
+          "identifier": "glomexUser",
+          "type": "web",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ET_EventCollector_SessionInstallationId",
+          "type": "web",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
@@ -40,4 +43,4 @@
       "disclosureURL": "https://player.glomex.com/.well-known/deviceStorage.json"
     }
   ]
-}
+}
\ No newline at end of file
---FILE---
@@ -1,74 +1,77 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://gb-next.ch/TcfGoldbachDeviceStorage.json": [
-      {
-        "identifier": "dakt_2_session_id",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "dakt_2_uuid_ts",
-        "type": "cookie",
-        "maxAgeSeconds": 94670856,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "dakt_2_version",
-        "type": "cookie",
-        "maxAgeSeconds": 94670856,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "dakt_2_uuid",
-        "type": "cookie",
-        "maxAgeSeconds": 94670856,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "dakt_2_dnt",
-        "type": "cookie",
-        "maxAgeSeconds": 31556952,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://gb-next.ch/TcfGoldbachDeviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:09.638Z",
+      "disclosures": [
+        {
+          "identifier": "dakt_2_session_id",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "dakt_2_uuid_ts",
+          "type": "cookie",
+          "maxAgeSeconds": 94670856,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "dakt_2_version",
+          "type": "cookie",
+          "maxAgeSeconds": 94670856,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "dakt_2_uuid",
+          "type": "cookie",
+          "maxAgeSeconds": 94670856,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "dakt_2_dnt",
+          "type": "cookie",
+          "maxAgeSeconds": 31556952,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://swipette.fr/vendorjson.json": []
+    "https://swipette.fr/vendorjson.json": {
+      "timestamp": "2025-07-14T20:28:09.657Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.themediagrid.com/devicestorage.json": []
+    "https://www.themediagrid.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:10.087Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://marketing.gumgum.com/devicestoragedisclosures.json": []
+    "https://marketing.gumgum.com/devicestoragedisclosures.json": {
+      "timestamp": "2025-07-14T20:28:10.283Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,49 +1,52 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://p.ad.gt/static/iab_tcf.json": [
-      {
-        "identifier": "au/sid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_au_1d",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_au_last_seen*",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://p.ad.gt/static/iab_tcf.json": {
+      "timestamp": "2025-07-14T20:28:10.486Z",
+      "disclosures": [
+        {
+          "identifier": "au/sid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_au_1d",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_au_last_seen*",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,49 +1,52 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://p.ad.gt/static/iab_tcf.json": [
-      {
-        "identifier": "au/sid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_au_1d",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_au_last_seen*",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://p.ad.gt/static/iab_tcf.json": {
+      "timestamp": "2025-07-14T20:28:10.652Z",
+      "disclosures": [
+        {
+          "identifier": "au/sid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_au_1d",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_au_last_seen*",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,20 +1,23 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ads.holid.io/devicestorage.json": [
-      {
-        "identifier": "uids",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4
-        ]
-      }
-    ]
+    "https://ads.holid.io/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:10.655Z",
+      "disclosures": [
+        {
+          "identifier": "uids",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -0,0 +1,12 @@
+{
+  "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
+  "disclosures": {},
+  "components": [
+    {
+      "componentType": "rtd",
+      "componentName": "humansecurityMalvDefense",
+      "gvlid": null,
+      "disclosureURL": null
+    }
+  ]
+}
\ No newline at end of file
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://st.hybrid.ai/policy/deviceStorage.json": []
+    "https://st.hybrid.ai/policy/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:10.893Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://id5-sync.com/tcf/disclosures.json": []
+    "https://id5-sync.com/tcf/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:11.331Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,116 +1,119 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.ats.rlcdn.com/device-storage-disclosure.json": [
-      {
-        "identifier": "_lr_retry_request",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lr_geo_location",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lr_drop_match_pixel",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lr_env_src_ats",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lr_env",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "idl_env",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://tcf.ats.rlcdn.com/device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:11.602Z",
+      "disclosures": [
+        {
+          "identifier": "_lr_retry_request",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lr_geo_location",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lr_drop_match_pixel",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lr_env_src_ats",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lr_env",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "idl_env",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://admanmedia.com/deviceStorage.json": []
+    "https://admanmedia.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:11.624Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,18 +1,21 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ad.impactify.io/tcfvendors.json": [
-      {
-        "identifier": "_im*",
-        "type": "web",
-        "purposes": [
-          3,
-          4,
-          7,
-          10
-        ]
-      }
-    ]
+    "https://ad.impactify.io/tcfvendors.json": {
+      "timestamp": "2025-07-14T20:28:11.903Z",
+      "disclosures": [
+        {
+          "identifier": "_im*",
+          "type": "web",
+          "purposes": [
+            3,
+            4,
+            7,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,134 +1,137 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://sellers.improvedigital.com/tcf-cookies.json": [
-      {
-        "identifier": "tuuid",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "tuuid_lu",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "pct",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "pvt",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "ih",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "fh",
-        "type": "cookie",
-        "maxAgeSeconds": 86399,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "pxl",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "um",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "umeh",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sh",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "ad",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "uids",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      }
-    ]
+    "https://sellers.improvedigital.com/tcf-cookies.json": {
+      "timestamp": "2025-07-14T20:28:12.186Z",
+      "disclosures": [
+        {
+          "identifier": "tuuid",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "tuuid_lu",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "pct",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "pvt",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "ih",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "fh",
+          "type": "cookie",
+          "maxAgeSeconds": 86399,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "pxl",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "um",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "umeh",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sh",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "ad",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "uids",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://publisher.inmobi.com/public/disclosure": []
+    "https://publisher.inmobi.com/public/disclosure": {
+      "timestamp": "2025-07-14T20:28:12.186Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.advenueplatform.com/tcf": []
+    "https://www.advenueplatform.com/tcf": {
+      "timestamp": "2025-07-14T20:28:12.221Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,69 +1,72 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.insticator.com/iab/device-storage-disclosure.json": [
-      {
-        "identifier": "visitorGeo",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "visitorCity",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "visitorIp",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "heCooldown",
-        "type": "cookie",
-        "maxAgeSeconds": 10800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "AMZN-Token",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://cdn.insticator.com/iab/device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:13.162Z",
+      "disclosures": [
+        {
+          "identifier": "visitorGeo",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "visitorCity",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "visitorIp",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "heCooldown",
+          "type": "cookie",
+          "maxAgeSeconds": 10800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "AMZN-Token",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://agent.intentiq.com/GDPR/gdpr.json": []
+    "https://agent.intentiq.com/GDPR/gdpr.json": {
+      "timestamp": "2025-07-14T20:28:13.190Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,137 +1,136 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.invibes.com/deviceStorage.json": [
-      {
-        "identifier": "ivvcap",
-        "type": "web",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "ivbss",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "IvbsCampIdsLocal",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "IvbsCampIdsLocal",
-        "type": "web",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "ivNotCD",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "VSVASuspended",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "ivBlk",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "ivbsdid",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ivbsdid",
-        "type": "web",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ivdtbrk",
-        "type": "cookie",
-        "maxAgeSeconds": 1296000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "ivbspd",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "ivSkipLoad",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://tcf.invibes.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:13.294Z",
+      "disclosures": [
+        {
+          "identifier": "ivvcap",
+          "type": "web",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "ivbss",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "IvbsCampIdsLocal",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "IvbsCampIdsLocal",
+          "type": "web",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "ivNotCD",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "VSVASuspended",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "ivBlk",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "ivbsdid",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ivbsdid",
+          "type": "web",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ivdtbrk",
+          "type": "cookie",
+          "maxAgeSeconds": 1296000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "ivbspd",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "ivSkipLoad",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://core.iprom.net/info/deviceStorage.json": []
+    "https://core.iprom.net/info/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:13.774Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,50 +1,53 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.indexexchange.com/device_storage_disclosure.json": [
-      {
-        "identifier": "ix_features",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "IXWRAPPERLiveRampIp",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "IXWRAPPERMerkleIp",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "IXWRAPPERAdserverOrgIp",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "IXWRAPPERlib_mem",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      }
-    ]
+    "https://cdn.indexexchange.com/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:14.232Z",
+      "disclosures": [
+        {
+          "identifier": "ix_features",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "IXWRAPPERLiveRampIp",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "IXWRAPPERMerkleIp",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "IXWRAPPERAdserverOrgIp",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "IXWRAPPERlib_mem",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,26 +1,29 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://audience-solutions.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "__jtuid",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://audience-solutions.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:14.473Z",
+      "disclosures": [
+        {
+          "identifier": "__jtuid",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.justpremium.com/devicestoragedisclosures.json": []
+    "https://cdn.justpremium.com/devicestoragedisclosures.json": {
+      "timestamp": "2025-07-14T20:28:14.937Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.jwplayer.com/devicestorage.json": []
+    "https://www.jwplayer.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:14.956Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,37 +1,40 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://storage.cloud.kargo.com/device_storage_disclosure.json": [
-      {
-        "identifier": "krg_crb",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "krg_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://storage.cloud.kargo.com/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:15.157Z",
+      "disclosures": [
+        {
+          "identifier": "krg_crb",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "krg_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://kubient.com/wp-content/uploads/2022/08/TCFv2.json": null
+    "https://kubient.com/wp-content/uploads/2022/08/TCFv2.json": {
+      "timestamp": "2025-07-14T20:28:15.171Z",
+      "disclosures": null
+    }
   },
   "components": [
     {
---FILE---
@@ -1,68 +1,81 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://en.kueez.com/tcf.json": [
-      {
-        "identifier": "ck48wz12sqj7",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "bah383vlj1",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "vdzj1_{id}",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "vdzh5_{id}",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "vdzsync",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      }
-    ]
+    "https://en.kueez.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:16.726Z",
+      "disclosures": [
+        {
+          "identifier": "ck48wz12sqj7",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            10
+          ]
+        },
+        {
+          "identifier": "bah383vlj1",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            10
+          ]
+        },
+        {
+          "identifier": "vdzj1_{id}",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            10
+          ]
+        },
+        {
+          "identifier": "vdzh5_{id}",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            10
+          ]
+        },
+        {
+          "identifier": "vdzsync",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,8 +1,14 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://policy.iion.io/deviceStorage.json": [],
-    "https://orangeclickmedia.com/device_storage_disclosure.json": []
+    "https://policy.iion.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:16.839Z",
+      "disclosures": []
+    },
+    "https://orangeclickmedia.com/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:16.895Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,174 +1,177 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://b-code.liadm.com/deviceStorage.json": [
-      {
-        "identifier": "_lc2_fpi",
-        "type": "cookie",
-        "maxAgeSeconds": 63072000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_lc2_fpi",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_lc2_fpi_exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_dcdm_c",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_duid",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci",
-        "type": "cookie",
-        "maxAgeSeconds": 300,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_liChk",
-        "type": "cookie",
-        "maxAgeSeconds": 10,
-        "cookieRefresh": false,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_liChk",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      }
-    ]
+    "https://b-code.liadm.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:16.895Z",
+      "disclosures": [
+        {
+          "identifier": "_lc2_fpi",
+          "type": "cookie",
+          "maxAgeSeconds": 63072000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_lc2_fpi",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_lc2_fpi_exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_dcdm_c",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_duid",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci",
+          "type": "cookie",
+          "maxAgeSeconds": 300,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_liChk",
+          "type": "cookie",
+          "maxAgeSeconds": 10,
+          "cookieRefresh": false,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_liChk",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,174 +1,177 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://b-code.liadm.com/deviceStorage.json": [
-      {
-        "identifier": "_lc2_fpi",
-        "type": "cookie",
-        "maxAgeSeconds": 63072000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_lc2_fpi",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_lc2_fpi_exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_dcdm_c",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_duid",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ss__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci",
-        "type": "cookie",
-        "maxAgeSeconds": 300,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ci__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_cim__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_li_ld__exp",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_liChk",
-        "type": "cookie",
-        "maxAgeSeconds": 10,
-        "cookieRefresh": false,
-        "purposes": [
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "_liChk",
-        "type": "web",
-        "purposes": [
-          2,
-          7
-        ]
-      }
-    ]
+    "https://b-code.liadm.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:16.908Z",
+      "disclosures": [
+        {
+          "identifier": "_lc2_fpi",
+          "type": "cookie",
+          "maxAgeSeconds": 63072000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_lc2_fpi",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_lc2_fpi_exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_dcdm_c",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_duid",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ss__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci",
+          "type": "cookie",
+          "maxAgeSeconds": 300,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ci__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_cim__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_li_ld__exp",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_liChk",
+          "type": "cookie",
+          "maxAgeSeconds": 10,
+          "cookieRefresh": false,
+          "purposes": [
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "_liChk",
+          "type": "web",
+          "purposes": [
+            2,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,36 +1,39 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://content.lwadm.com/deviceStorageDisclosure.json": [
-      {
-        "identifier": "uid",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "uidum",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "um",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          10
-        ]
-      }
-    ]
+    "https://content.lwadm.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:16.908Z",
+      "disclosures": [
+        {
+          "identifier": "uid",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "uidum",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "um",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://co.loopme.com/deviceStorageDisclosure.json": []
+    "https://co.loopme.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:16.924Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,86 +1,89 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tags.crwdcntrl.net/privacy/tcf-purposes.json": [
-      {
-        "identifier": "panoramaId",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "lotame_*_consent",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "panoramaId_expiry",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "panoramaId_expiry_exp",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "panoramaId_exp",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_cc_id",
-        "type": "web",
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://tags.crwdcntrl.net/privacy/tcf-purposes.json": {
+      "timestamp": "2025-07-14T20:28:16.954Z",
+      "disclosures": [
+        {
+          "identifier": "panoramaId",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "lotame_*_consent",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "panoramaId_expiry",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "panoramaId_expiry_exp",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "panoramaId_exp",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_cc_id",
+          "type": "web",
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://lucead.com/devicestorage.json": []
+    "https://lucead.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:16.969Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://luponmedia.com/vendor_device_storage.json": []
+    "https://luponmedia.com/vendor_device_storage.json": {
+      "timestamp": "2025-07-14T20:28:17.194Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://mobile.mng-ads.com/deviceStorage.json": []
+    "https://mobile.mng-ads.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:17.619Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://mars.media/apis/tcf-v2.json": []
+    "https://mars.media/apis/tcf-v2.json": {
+      "timestamp": "2025-07-14T20:28:17.888Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,53 +1,56 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.hubvisor.io/assets/deviceStorage.json": [
-      {
-        "identifier": "hbv:turbo-cmp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "hbv:remote-configuration",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "hbv:dynamic-timeout",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "hbv:ttdid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "hbv:client-context",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://cdn.hubvisor.io/assets/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:18.039Z",
+      "disclosures": [
+        {
+          "identifier": "hbv:turbo-cmp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "hbv:remote-configuration",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "hbv:dynamic-timeout",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "hbv:ttdid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "hbv:client-context",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://comparisons.org/privacy.json": []
+    "https://comparisons.org/privacy.json": {
+      "timestamp": "2025-07-14T20:28:18.178Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://acdn.adnxs.com/gvl/1d/xandrdevicestoragedisclosures.json": []
+    "https://acdn.adnxs.com/gvl/1d/xandrdevicestoragedisclosures.json": {
+      "timestamp": "2025-07-14T20:28:18.222Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.mediago.io/js/tcf.json": []
+    "https://cdn.mediago.io/js/tcf.json": {
+      "timestamp": "2025-07-14T20:28:18.222Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,15 +1,18 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://resourcekeys.com/deviceStorageDisclosure.json": []
+    "https://s3.eu-west-3.amazonaws.com/adserving.resourcekeys.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:18.241Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
       "componentType": "bidder",
       "componentName": "mediakeys",
       "aliasOf": null,
       "gvlid": 498,
-      "disclosureURL": "https://resourcekeys.com/deviceStorageDisclosure.json"
+      "disclosureURL": "https://s3.eu-west-3.amazonaws.com/adserving.resourcekeys.com/deviceStorageDisclosure.json"
     }
   ]
 }
\ No newline at end of file
---FILE---
@@ -1,273 +1,279 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.media.net/tcfv2/gvl/deviceStorage.json": [
-      {
-        "identifier": "_mNExInsl",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNInsl",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNInsChk",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "ra_depth_tracking",
-        "type": "cookie",
-        "maxAgeSeconds": 900,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNOvl",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNIntDock",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNOvlShown",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "_mNIDShownPrev",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "session_depth",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "mnet_ad_pref_close",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "usprivacy",
-        "type": "cookie",
-        "maxAgeSeconds": 31560000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "usp_status",
-        "type": "cookie",
-        "maxAgeSeconds": 15984000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "gdpr_oli",
-        "type": "cookie",
-        "maxAgeSeconds": 31556952,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "euconsent-v2",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "addtl_consent",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "x-msedge-clientid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "mnsbucketName",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "mnsbucketExpiryTime",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "mnstestVersion",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "eclstest",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          10
-        ]
-      },
-      {
-        "identifier": "bids_map_v2",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "mnet_session_depth",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      },
-      {
-        "identifier": "crtkn",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          4
-        ]
-      },
-      {
-        "identifier": "covkn",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          4
-        ]
-      }
-    ],
-    "https://trustedstack.com/tcf/gvl/deviceStorage.json": [
-      {
-        "identifier": "usp_status",
-        "type": "cookie",
-        "maxAgeSeconds": 15984000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          7
-        ]
-      }
-    ]
+    "https://www.media.net/tcfv2/gvl/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:18.536Z",
+      "disclosures": [
+        {
+          "identifier": "_mNExInsl",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNInsl",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNInsChk",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "ra_depth_tracking",
+          "type": "cookie",
+          "maxAgeSeconds": 900,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNOvl",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNIntDock",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNOvlShown",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "_mNIDShownPrev",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "session_depth",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "mnet_ad_pref_close",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "usprivacy",
+          "type": "cookie",
+          "maxAgeSeconds": 31560000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "usp_status",
+          "type": "cookie",
+          "maxAgeSeconds": 15984000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "gdpr_oli",
+          "type": "cookie",
+          "maxAgeSeconds": 31556952,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "euconsent-v2",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "addtl_consent",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "x-msedge-clientid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "mnsbucketName",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "mnsbucketExpiryTime",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "mnstestVersion",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "eclstest",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            10
+          ]
+        },
+        {
+          "identifier": "bids_map_v2",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "mnet_session_depth",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        },
+        {
+          "identifier": "crtkn",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            4
+          ]
+        },
+        {
+          "identifier": "covkn",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            4
+          ]
+        }
+      ]
+    },
+    "https://trustedstack.com/tcf/gvl/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:18.581Z",
+      "disclosures": [
+        {
+          "identifier": "usp_status",
+          "type": "cookie",
+          "maxAgeSeconds": 15984000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://mediasquare.fr/deviceStorage.json": []
+    "https://mediasquare.fr/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:18.626Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.mgid.com/assets/devicestorage.json": []
+    "https://www.mgid.com/assets/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:19.157Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.mgid.com/assets/devicestorage.json": []
+    "https://www.mgid.com/assets/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:20.157Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.mgid.com/assets/devicestorage.json": []
+    "https://www.mgid.com/assets/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:20.157Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://disclosures.mmctsvc.com/device-storage.json": []
+    "https://disclosures.mmctsvc.com/device-storage.json": {
+      "timestamp": "2025-07-14T20:28:20.158Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ad.missena.io/iab.json": []
+    "https://ad.missena.io/iab.json": {
+      "timestamp": "2025-07-14T20:28:20.187Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://js.outcomes.net/tcf.json": []
+    "https://js.outcomes.net/tcf.json": {
+      "timestamp": "2025-07-14T20:28:20.242Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://mobilefuse.com/storage-disclosures.json": []
+    "https://mobilefuse.com/storage-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:20.314Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.maximus.mobkoi.com/tcf/deviceStorageDisclosure.json": []
+    "https://cdn.maximus.mobkoi.com/tcf/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:20.406Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.maximus.mobkoi.com/tcf/deviceStorageDisclosure.json": []
+    "https://cdn.maximus.mobkoi.com/tcf/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:20.657Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdnimg.nativery.com/widget/js/deviceStorageDisclosure.json": []
+    "https://cdnimg.nativery.com/widget/js/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:20.658Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://iab.nativo.com/tcf-disclosures.json": []
+    "https://iab.nativo.com/tcf-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:21.019Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.aditude.com/storageaccess.json": []
+    "https://www.aditude.com/storageaccess.json": {
+      "timestamp": "2025-07-14T20:28:21.040Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://nextmillennium.io/deviceStorage.json": []
+    "https://nextmillennium.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:21.040Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,93 +1,96 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s.adroll.com/shares/device_storage.json": [
-      {
-        "identifier": "__adroll_fpc",
-        "type": "cookie",
-        "maxAgeSeconds": 31557600,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__adroll_bounced3",
-        "type": "cookie",
-        "maxAgeSeconds": 157680000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__adroll_bounce_closed",
-        "type": "cookie",
-        "maxAgeSeconds": 157680000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__adroll_load_stats",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__adroll_consent_params",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://s.adroll.com/shares/device_storage.json": {
+      "timestamp": "2025-07-14T20:28:21.120Z",
+      "disclosures": [
+        {
+          "identifier": "__adroll_fpc",
+          "type": "cookie",
+          "maxAgeSeconds": 31557600,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__adroll_bounced3",
+          "type": "cookie",
+          "maxAgeSeconds": 157680000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__adroll_bounce_closed",
+          "type": "cookie",
+          "maxAgeSeconds": 157680000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__adroll_load_stats",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__adroll_consent_params",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,38 +1,54 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://fast.nexx360.io/deviceStorage.json": [],
-    "https://static.first-id.fr/tcf/cookie.json": [],
-    "https://i.plug.it/banners/js/deviceStorage.json": [],
-    "https://player.glomex.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "glomexUser",
-        "type": "web",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ET_EventCollector_SessionInstallationId",
-        "type": "web",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      }
-    ]
+    "https://fast.nexx360.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:21.553Z",
+      "disclosures": []
+    },
+    "https://static.first-id.fr/tcf/cookie.json": {
+      "timestamp": "2025-07-14T20:28:21.414Z",
+      "disclosures": []
+    },
+    "https://i.plug.it/banners/js/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:21.431Z",
+      "disclosures": []
+    },
+    "https://cdn.codesour.com/codesour/movingup/sellers.json": {
+      "timestamp": "2025-07-14T20:28:21.553Z",
+      "disclosures": null
+    },
+    "https://player.glomex.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:21.723Z",
+      "disclosures": [
+        {
+          "identifier": "glomexUser",
+          "type": "web",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ET_EventCollector_SessionInstallationId",
+          "type": "web",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,8 +1,14 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://public.servenobid.com/gdpr_tcf/vendor_device_storage_operational_disclosures.json": [],
-    "https://duration-media.s3.amazonaws.com/dm-vendor-device-storage-and-operational-disclosures.json": []
+    "https://public.servenobid.com/gdpr_tcf/vendor_device_storage_operational_disclosures.json": {
+      "timestamp": "2025-07-14T20:28:21.724Z",
+      "disclosures": []
+    },
+    "https://duration-media.s3.amazonaws.com/dm-vendor-device-storage-and-operational-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:21.736Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.nodals.ai/vendor.json": []
+    "https://static.nodals.ai/vendor.json": {
+      "timestamp": "2025-07-14T20:28:21.790Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,19 +1,22 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://novatiq.com/privacy/iab/novatiq.json": [
-      {
-        "identifier": "novatiq",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7,
-          10
-        ]
-      }
-    ]
+    "https://novatiq.com/privacy/iab/novatiq.json": {
+      "timestamp": "2025-07-14T20:28:21.821Z",
+      "disclosures": [
+        {
+          "identifier": "novatiq",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://privacy.ogury.co/disclosure.json": []
+    "https://privacy.ogury.co/disclosure.json": {
+      "timestamp": "2025-07-14T20:28:22.203Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.marphezis.com/tcf-vendor-disclosures.json": []
+    "https://cdn.marphezis.com/tcf-vendor-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:22.264Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,21 +1,24 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://onetag-cdn.com/privacy/tcf_storage.json": [
-      {
-        "identifier": "onetag_sid",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://onetag-cdn.com/privacy/tcf_storage.json": {
+      "timestamp": "2025-07-14T20:28:22.264Z",
+      "disclosures": [
+        {
+          "identifier": "onetag_sid",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://spotim-prd-static-assets.s3.amazonaws.com/iab/device-storage.json": []
+    "https://spotim-prd-static-assets.s3.amazonaws.com/iab/device-storage.json": {
+      "timestamp": "2025-07-14T20:28:22.527Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.openx.com/device-storage.json": []
+    "https://www.openx.com/device-storage.json": {
+      "timestamp": "2025-07-14T20:28:22.591Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,6 +1,11 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
-  "disclosures": {},
+  "disclosures": {
+    "https://res.adx.opera.com/sellers.json": {
+      "timestamp": "2025-07-14T20:28:22.896Z",
+      "disclosures": null
+    }
+  },
   "components": [
     {
       "componentType": "bidder",
---FILE---
@@ -0,0 +1,13 @@
+{
+  "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
+  "disclosures": {},
+  "components": [
+    {
+      "componentType": "bidder",
+      "componentName": "oprx",
+      "aliasOf": null,
+      "gvlid": null,
+      "disclosureURL": null
+    }
+  ]
+}
\ No newline at end of file
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://scripts.opti-digital.com/deviceStorageDisclosure.json": []
+    "https://scripts.opti-digital.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:22.946Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://adserving.optoutadvertising.com/dsd": []
+    "https://adserving.optoutadvertising.com/dsd": {
+      "timestamp": "2025-07-14T20:28:22.974Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://orbidder.otto.de/disclosure/dsd.json": []
+    "https://orbidder.otto.de/disclosure/dsd.json": {
+      "timestamp": "2025-07-14T20:28:23.226Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,20 +1,23 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.outbrain.com/privacy/wp-json/privacy/v2/devicestorage.json": [
-      {
-        "identifier": "dicbo_id",
-        "type": "cookie",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://www.outbrain.com/privacy/wp-json/privacy/v2/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:23.548Z",
+      "disclosures": [
+        {
+          "identifier": "dicbo_id",
+          "type": "cookie",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://prebid.the-ozone-project.com/deviceStorage.json": []
+    "https://prebid.the-ozone-project.com/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:23.815Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,302 +1,305 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.gstatic.com/iabtcf/deviceStorageDisclosure.json": [
-      {
-        "identifier": "__gads",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "purposes": [
-          1,
-          2,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_dc",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_au",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gac_<wpid>",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_aw",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "FCNEC",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "purposes": [
-          1,
-          7,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_gf",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_ha",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "FPGCLDC",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "__gsas",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "FPAU",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "FPGCLAW",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "FPGCLGB",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_gb",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gac_gb_<wpid>",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_ag",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "_gcl_gs",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "GED_PLAYLIST_ACTIVITY",
-        "type": "cookie",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "__gpi",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      },
-      {
-        "identifier": "__gpi_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ],
-        "cookieRefresh": false
-      }
-    ]
+    "https://www.gstatic.com/iabtcf/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:24.001Z",
+      "disclosures": [
+        {
+          "identifier": "__gads",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "purposes": [
+            1,
+            2,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_dc",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_au",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gac_<wpid>",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_aw",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "FCNEC",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "purposes": [
+            1,
+            7,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_gf",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_ha",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "FPGCLDC",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "__gsas",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "FPAU",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "FPGCLAW",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "FPGCLGB",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_gb",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gac_gb_<wpid>",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_ag",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "_gcl_gs",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "GED_PLAYLIST_ACTIVITY",
+          "type": "cookie",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "__gpi",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        },
+        {
+          "identifier": "__gpi_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ],
+          "cookieRefresh": false
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,17 +1,20 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://dale.performax.cz/device-storage": [
-      {
-        "identifier": "px2uid",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          3
-        ],
-        "__comment": "px2"
-      }
-    ]
+    "https://dale.performax.cz/device-storage": {
+      "timestamp": "2025-07-14T20:28:24.021Z",
+      "disclosures": [
+        {
+          "identifier": "px2uid",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            3
+          ],
+          "__comment": "px2"
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://pgammedia.com/devicestorage.json": []
+    "https://pgammedia.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:24.321Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://pixfuture.com/vendor-disclosures.json": []
+    "https://pixfuture.com/vendor-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:24.348Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://playdigo.com/file.json": []
+    "https://playdigo.com/file.json": {
+      "timestamp": "2025-07-14T20:28:24.392Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,33 +1,39 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/probes.json": [
-      {
-        "identifier": "_rdc*",
-        "type": "cookie",
-        "maxAgeSeconds": 10,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "prebid.cookieTest",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      }
-    ],
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/debugging.json": [
-      {
-        "identifier": "__*_debugging__",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/probes.json": {
+      "timestamp": "2025-07-14T20:27:49.445Z",
+      "disclosures": [
+        {
+          "identifier": "_rdc*",
+          "type": "cookie",
+          "maxAgeSeconds": 10,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "prebid.cookieTest",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    },
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/debugging.json": {
+      "timestamp": "2025-07-14T20:27:49.446Z",
+      "disclosures": [
+        {
+          "identifier": "__*_debugging__",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,111 +1,114 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://preciso.net/deviceStorage.json": [
-      {
-        "identifier": "XXXXX_viewnew",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "XXXXX_conversionnew",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "XXXXX_productnew_",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "fingerprint",
-        "type": "cookie",
-        "maxAgeSeconds": 31104000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "_lgc|XXXXX_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lgc|XXXXX_conversion",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_lgc|XXXXX_fingerprint",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://preciso.net/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:24.566Z",
+      "disclosures": [
+        {
+          "identifier": "XXXXX_viewnew",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "XXXXX_conversionnew",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "XXXXX_productnew_",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "fingerprint",
+          "type": "cookie",
+          "maxAgeSeconds": 31104000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "_lgc|XXXXX_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lgc|XXXXX_conversion",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_lgc|XXXXX_fingerprint",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://fast.nexx360.io/deviceStorage.json": []
+    "https://fast.nexx360.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:24.788Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://progrtb.com/tcf-vendor-disclosures.json": []
+    "https://progrtb.com/tcf-vendor-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:24.788Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://abs.proxistore.com/assets/json/proxistore_device_storage_disclosure.json": []
+    "https://abs.proxistore.com/assets/json/proxistore_device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:24.846Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,464 +1,467 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s-usweb.dotomi.com/assets/js/taggy-js/2.16.13/device_storage_disclosure.json": [
-      {
-        "identifier": "dtm_status",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_token_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_sync",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_sync_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_tcdata",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_tcdata_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_persisted_em_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id_sc",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_user_id_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_pubcid",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_publink",
-        "type": "cookie",
-        "maxAgeSeconds": 34190000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "dtm_gpc_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rl_aud",
-        "type": "cookie",
-        "maxAgeSeconds": 15552000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rl_sg",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rltcdata",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      },
-      {
-        "identifier": "_rltcdata_exp",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10,
-          11
-        ]
-      }
-    ]
+    "https://s-usweb.dotomi.com/assets/js/taggy-js/2.16.13/device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:25.223Z",
+      "disclosures": [
+        {
+          "identifier": "dtm_status",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_token_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_sync",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_sync_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_tcdata",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_tcdata_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_persisted_em_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id_sc",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_user_id_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_pubcid",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_publink",
+          "type": "cookie",
+          "maxAgeSeconds": 34190000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "dtm_gpc_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rl_aud",
+          "type": "cookie",
+          "maxAgeSeconds": 15552000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rl_sg",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rltcdata",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        },
+        {
+          "identifier": "_rltcdata_exp",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10,
+            11
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.pubmatic.com/devicestorage.json": []
+    "https://cdn.pubmatic.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:25.224Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.pubmatic.com/devicestorage.json": []
+    "https://cdn.pubmatic.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:25.241Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://bh.contextweb.com/tcf/vendorInfo.json": []
+    "https://bh.contextweb.com/tcf/vendorInfo.json": {
+      "timestamp": "2025-07-14T20:28:25.243Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://admin.pubwise.io/publisher/device-disclosure.json": []
+    "https://admin.pubwise.io/publisher/device-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:25.258Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://qt.io/deviceStorage.json": []
+    "https://qt.io/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:25.446Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,40 +1,43 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.quantcast.com/.well-known/devicestorage.json": [
-      {
-        "identifier": "__qca",
-        "type": "cookie",
-        "maxAgeSeconds": 33868800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__dlt",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://www.quantcast.com/.well-known/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:25.768Z",
+      "disclosures": [
+        {
+          "identifier": "__qca",
+          "type": "cookie",
+          "maxAgeSeconds": 33868800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__dlt",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,40 +1,43 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.quantcast.com/.well-known/devicestorage.json": [
-      {
-        "identifier": "__qca",
-        "type": "cookie",
-        "maxAgeSeconds": 33868800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "__dlt",
-        "type": "cookie",
-        "maxAgeSeconds": 0,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          8,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://www.quantcast.com/.well-known/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:25.975Z",
+      "disclosures": [
+        {
+          "identifier": "__qca",
+          "type": "cookie",
+          "maxAgeSeconds": 33868800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "__dlt",
+          "type": "cookie",
+          "maxAgeSeconds": 0,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            8,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,230 +1,233 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://delivery.r2b2.io/cookie_disclosure": [
-      {
-        "identifier": "AdTrack-hide-*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "AdTrack-imp-*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "AdTrack-cookies",
-        "type": "cookie",
-        "maxAgeSeconds": 1,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "AdTrack-sz-imp-*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "AdTrack-sz-capped-*",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "ckpb_*",
-        "type": "cookie",
-        "maxAgeSeconds": 7200,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "atpb_*",
-        "type": "cookie",
-        "maxAgeSeconds": 7200,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "hbbtv-uuid",
-        "type": "cookie",
-        "maxAgeSeconds": 2678400,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "receive-cookie-deprecation",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "r2b2_eqt_pid",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "r2b2_ls_test",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "AT-euconsent-v2",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "AT-usprivacy",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "r2b2__amuidpb",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "__amuidpb",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "adtrack-lib-criteo",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "adtrack-lib-criteo-expire",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "cto_bundle",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "cto_optout",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "r2b2-pwt-cache",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "r2b2-pwt-cache-exp",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "r2b2-userid-*",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "storage_test",
-        "type": "web",
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "mgMuidn",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": " r2b2-adagio",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "pbvi_*",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      },
-      {
-        "identifier": "pbsr_*",
-        "type": "web",
-        "purposes": [
-          1,
-          2
-        ]
-      }
-    ]
+    "https://delivery.r2b2.io/cookie_disclosure": {
+      "timestamp": "2025-07-14T20:28:25.975Z",
+      "disclosures": [
+        {
+          "identifier": "AdTrack-hide-*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "AdTrack-imp-*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "AdTrack-cookies",
+          "type": "cookie",
+          "maxAgeSeconds": 1,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "AdTrack-sz-imp-*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "AdTrack-sz-capped-*",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "ckpb_*",
+          "type": "cookie",
+          "maxAgeSeconds": 7200,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "atpb_*",
+          "type": "cookie",
+          "maxAgeSeconds": 7200,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "hbbtv-uuid",
+          "type": "cookie",
+          "maxAgeSeconds": 2678400,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "receive-cookie-deprecation",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "r2b2_eqt_pid",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "r2b2_ls_test",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "AT-euconsent-v2",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "AT-usprivacy",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "r2b2__amuidpb",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "__amuidpb",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "adtrack-lib-criteo",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "adtrack-lib-criteo-expire",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "cto_bundle",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "cto_optout",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "r2b2-pwt-cache",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "r2b2-pwt-cache-exp",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "r2b2-userid-*",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "storage_test",
+          "type": "web",
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "mgMuidn",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": " r2b2-adagio",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "pbvi_*",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        },
+        {
+          "identifier": "pbsr_*",
+          "type": "web",
+          "purposes": [
+            1,
+            2
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,94 +1,97 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.raynmachine.io/devicestoragedisclosure.json": [
-      {
-        "identifier": "rayn-user-id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "rayn-cohort-string",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "rayn-page-info",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "rayn-no-pages-visited",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "rayn-survey-submitted",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "rayn",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      },
-      {
-        "identifier": "rayn-segtax",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          5,
-          7,
-          8,
-          9
-        ]
-      }
-    ]
+    "https://cdn.raynmachine.io/devicestoragedisclosure.json": {
+      "timestamp": "2025-07-14T20:28:26.397Z",
+      "disclosures": [
+        {
+          "identifier": "rayn-user-id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "rayn-cohort-string",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "rayn-page-info",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "rayn-no-pages-visited",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "rayn-survey-submitted",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "rayn",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        },
+        {
+          "identifier": "rayn-segtax",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            5,
+            7,
+            8,
+            9
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.readpeak.com/tcf/deviceStorage.json": []
+    "https://static.readpeak.com/tcf/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:26.422Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://relay42.com/hubfs/raw_assets/public/IAB.json": []
+    "https://relay42.com/hubfs/raw_assets/public/IAB.json": {
+      "timestamp": "2025-07-14T20:28:26.448Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.relevant-digital.com/resources/deviceStorage.json": []
+    "https://cdn.relevant-digital.com/resources/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:26.534Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://resetdigital.co/GDPR-TCF.json": []
+    "https://resetdigital.co/GDPR-TCF.json": {
+      "timestamp": "2025-07-14T20:28:26.688Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://publish.responsiveads.com/tcf/tcf-v2.json": []
+    "https://publish.responsiveads.com/tcf/tcf-v2.json": {
+      "timestamp": "2025-07-14T20:28:26.725Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.retailspotads.com/tcf_disclosures.json": []
+    "https://static.retailspotads.com/tcf_disclosures.json": {
+      "timestamp": "2025-07-14T20:28:26.740Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,137 +1,140 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://sothebys.revcontent.com/static/device_storage.json": [
-      {
-        "identifier": "_lr_retry_request",
-        "type": "cookie",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "_lr_env_src_ats",
-        "type": "cookie",
-        "maxAgeSeconds": 2505600,
-        "cookieRefresh": false,
-        "purposes": [
-          3,
-          4,
-          5,
-          6
-        ]
-      },
-      {
-        "identifier": "pbjs-unifiedid",
-        "type": "cookie",
-        "maxAgeSeconds": 5184000,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_pbjs_userid_consent_data",
-        "type": "cookie",
-        "maxAgeSeconds": 2505600,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "panoramaId_expiry",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "panoramaId_expiry_exp",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "_cc_id",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          3
-        ]
-      },
-      {
-        "identifier": "_uetvid",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_uetvid_exp",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_uetsid",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "_uetsid_exp",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "elementor",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "__hmpl",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "HUBLYTICS_EVENTS_53",
-        "type": "web",
-        "cookieRefresh": false,
-        "purposes": [
-          7,
-          8
-        ]
-      }
-    ]
+    "https://sothebys.revcontent.com/static/device_storage.json": {
+      "timestamp": "2025-07-14T20:28:26.775Z",
+      "disclosures": [
+        {
+          "identifier": "_lr_retry_request",
+          "type": "cookie",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "_lr_env_src_ats",
+          "type": "cookie",
+          "maxAgeSeconds": 2505600,
+          "cookieRefresh": false,
+          "purposes": [
+            3,
+            4,
+            5,
+            6
+          ]
+        },
+        {
+          "identifier": "pbjs-unifiedid",
+          "type": "cookie",
+          "maxAgeSeconds": 5184000,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_pbjs_userid_consent_data",
+          "type": "cookie",
+          "maxAgeSeconds": 2505600,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "panoramaId_expiry",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "panoramaId_expiry_exp",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "_cc_id",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            3
+          ]
+        },
+        {
+          "identifier": "_uetvid",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_uetvid_exp",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_uetsid",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "_uetsid_exp",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "elementor",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "__hmpl",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "HUBLYTICS_EVENTS_53",
+          "type": "web",
+          "cookieRefresh": false,
+          "purposes": [
+            7,
+            8
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://video.unrulymedia.com/deviceStorageDisclosure.json": []
+    "https://video.unrulymedia.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:26.804Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdnj.richaudience.com/52a26ab9400b2a9f5aabfa20acf3196g.json": []
+    "https://cdnj.richaudience.com/52a26ab9400b2a9f5aabfa20acf3196g.json": {
+      "timestamp": "2025-07-14T20:28:27.035Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,8 +1,14 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://d2pm7iglz0b6eq.cloudfront.net/RiseDeviceStorage.json": [],
-    "https://spotim-prd-static-assets.s3.amazonaws.com/iab/device-storage.json": []
+    "https://d2pm7iglz0b6eq.cloudfront.net/RiseDeviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:27.121Z",
+      "disclosures": []
+    },
+    "https://spotim-prd-static-assets.s3.amazonaws.com/iab/device-storage.json": {
+      "timestamp": "2025-07-14T20:28:27.121Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.algorix.co/gdpr-disclosure.json": []
+    "https://www.algorix.co/gdpr-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:27.122Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -0,0 +1,13 @@
+{
+  "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
+  "disclosures": {},
+  "components": [
+    {
+      "componentType": "bidder",
+      "componentName": "robustApps",
+      "aliasOf": null,
+      "gvlid": null,
+      "disclosureURL": null
+    }
+  ]
+}
\ No newline at end of file
---FILE---
@@ -1,21 +1,24 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://rtbhouse.com/DeviceStorage.json": [
-      {
-        "identifier": "_rtbh.*",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://rtbhouse.com/DeviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:27.160Z",
+      "disclosures": [
+        {
+          "identifier": "_rtbh.*",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://gdpr.rubiconproject.com/dvplus/devicestoragedisclosure.json": []
+    "https://gdpr.rubiconproject.com/dvplus/devicestoragedisclosure.json": {
+      "timestamp": "2025-07-14T20:28:27.534Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static.scattered.eu/tcf-disclosure.json": []
+    "https://static.scattered.eu/tcf-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:27.785Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s.nativendo.de/cdn/asset/tcf/purpose-specific-storage-and-access-information.json": []
+    "https://s.nativendo.de/cdn/asset/tcf/purpose-specific-storage-and-access-information.json": {
+      "timestamp": "2025-07-14T20:28:27.830Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.seedtag.com/vendor.json": []
+    "https://tcf.seedtag.com/vendor.json": {
+      "timestamp": "2025-07-14T20:28:27.881Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://audienzz.com/device_storage_disclosure_vendor_783.json": []
+    "https://audienzz.com/device_storage_disclosure_vendor_783.json": {
+      "timestamp": "2025-07-14T20:28:28.009Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cookies.stpd.cloud/disclosures.json": []
+    "https://cookies.stpd.cloud/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:28.077Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,25 +1,28 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/sharedId-optout.json": [
-      {
-        "identifier": "_pubcid_optout",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": []
-      },
-      {
-        "identifier": "_pubcid_optout",
-        "type": "web",
-        "purposes": []
-      },
-      {
-        "identifier": "_pubcid_optout_exp",
-        "type": "web",
-        "purposes": []
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/sharedId-optout.json": {
+      "timestamp": "2025-07-14T20:28:28.167Z",
+      "disclosures": [
+        {
+          "identifier": "_pubcid_optout",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": []
+        },
+        {
+          "identifier": "_pubcid_optout",
+          "type": "web",
+          "purposes": []
+        },
+        {
+          "identifier": "_pubcid_optout_exp",
+          "type": "web",
+          "purposes": []
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://assets.sharethrough.com/gvl.json": []
+    "https://assets.sharethrough.com/gvl.json": {
+      "timestamp": "2025-07-14T20:28:28.168Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://static-origin.showheroes.com/gvl_storage_disclosure.json": []
+    "https://static-origin.showheroes.com/gvl_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:28.186Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://silvermob.com/deviceStorageDisclosure.json": []
+    "https://silvermob.com/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:28.630Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.sirdata.eu/sirdata_device_storage_disclosure.json": []
+    "https://cdn.sirdata.eu/sirdata_device_storage_disclosure.json": {
+      "timestamp": "2025-07-14T20:28:28.649Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://gdpr.rubiconproject.com/slimcut/devicestoragedisclosure.json": []
+    "https://gdpr.rubiconproject.com/slimcut/devicestoragedisclosure.json": {
+      "timestamp": "2025-07-14T20:28:29.139Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://resources.smaato.com/hubfs/Smaato/IAB/deviceStorage.json": []
+    "https://resources.smaato.com/hubfs/Smaato/IAB/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:29.140Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://apps.smartadserver.com/device-storage-disclosures/equativDeviceStorageDisclosures.json": []
+    "https://apps.smartadserver.com/device-storage-disclosures/equativDeviceStorageDisclosures.json": {
+      "timestamp": "2025-07-14T20:28:29.199Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.smartclip.net/iab/deviceStorageDisclosure.json": []
+    "https://cdn.smartclip.net/iab/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:29.200Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://smartyads.com/tcf.json": []
+    "https://smartyads.com/tcf.json": {
+      "timestamp": "2025-07-14T20:28:29.230Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://smilewanted.com/vendor-device-storage-disclosures.json": []
+    "https://smilewanted.com/vendor-device-storage-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:29.270Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.snigelweb.com/gvl/deviceStorageDisclosure.json": []
+    "https://cdn.snigelweb.com/gvl/deviceStorageDisclosure.json": {
+      "timestamp": "2025-07-14T20:28:29.738Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://bridgeupp.com/device-storage-disclosure.json": []
+    "https://bridgeupp.com/device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:29.940Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://sonobi.com/tcf2-device-storage-disclosure.json": []
+    "https://sonobi.com/tcf2-device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:30.160Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,6 +1,11 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
-  "disclosures": {},
+  "disclosures": {
+    "https://vendor-list.consensu.org/v3/vendor-list.json": {
+      "timestamp": "2025-07-14T20:28:30.419Z",
+      "disclosures": null
+    }
+  },
   "components": [
     {
       "componentType": "bidder",
---FILE---
@@ -1,29 +1,32 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://bid.bricks-co.com/.well-known/deviceStorage.json": [
-      {
-        "identifier": "fastCMP-addtlConsent",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": []
-      },
-      {
-        "identifier": "fastCMP-customConsent",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": []
-      },
-      {
-        "identifier": "fastCMP-tcString",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": []
-      }
-    ]
+    "https://bid.bricks-co.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:30.484Z",
+      "disclosures": [
+        {
+          "identifier": "fastCMP-addtlConsent",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": []
+        },
+        {
+          "identifier": "fastCMP-customConsent",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": []
+        },
+        {
+          "identifier": "fastCMP-tcString",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": []
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,6 +1,11 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
-  "disclosures": {},
+  "disclosures": {
+    "https://semseoymas.com/iab.json": {
+      "timestamp": "2025-07-14T20:28:30.767Z",
+      "disclosures": null
+    }
+  },
   "components": [
     {
       "componentType": "bidder",
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ssp.wp.pl/deviceStorage.json": []
+    "https://ssp.wp.pl/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:31.261Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,97 +1,100 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://s3.amazonaws.com/stackadapt_public/disclosures.json": [
-      {
-        "identifier": "sa-camp-*",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "sa_aid_pv",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "sa_*_sid",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "sa_*_adurl",
-        "type": "cookie",
-        "maxAgeSeconds": 3600,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "sa-user-id",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sa-user-id-v2",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sa-user-id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sa-user-id-v2",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          3,
-          4
-        ]
-      },
-      {
-        "identifier": "sa-camp-*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "cookieRefresh": false,
-        "purposes": [
-          1
-        ]
-      }
-    ]
+    "https://s3.amazonaws.com/stackadapt_public/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:31.261Z",
+      "disclosures": [
+        {
+          "identifier": "sa-camp-*",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "sa_aid_pv",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "sa_*_sid",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "sa_*_adurl",
+          "type": "cookie",
+          "maxAgeSeconds": 3600,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "sa-user-id",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sa-user-id-v2",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sa-user-id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sa-user-id-v2",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            3,
+            4
+          ]
+        },
+        {
+          "identifier": "sa-camp-*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "cookieRefresh": false,
+          "purposes": [
+            1
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,6 +1,11 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
-  "disclosures": {},
+  "disclosures": {
+    "https://info.startappservice.com/tcf/start.io_domains.json": {
+      "timestamp": "2025-07-14T20:28:31.298Z",
+      "disclosures": null
+    }
+  },
   "components": [
     {
       "componentType": "bidder",
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.stroeer.de/StroeerSSP_deviceStorage.json": []
+    "https://www.stroeer.de/StroeerSSP_deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:31.310Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tcf.adtech.app/gen/deviceStorageDisclosure/stv.json": []
+    "https://tcf.adtech.app/gen/deviceStorageDisclosure/stv.json": {
+      "timestamp": "2025-07-14T20:28:31.686Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,83 +1,86 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://gdpr.ayads.co/cookiepolicy.json": [
-      {
-        "identifier": "dnt",
-        "type": "cookie",
-        "maxAgeSeconds": 7776000,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ayads-dnt",
-        "type": "web",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ayads-capping.ad*",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "ayads-capping.zone*",
-        "type": "web",
-        "maxAgeSeconds": 86400,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "is_eea",
-        "type": "web",
-        "maxAgeSeconds": 604800,
-        "cookieRefresh": false,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7,
-          9,
-          10
-        ]
-      }
-    ]
+    "https://gdpr.ayads.co/cookiepolicy.json": {
+      "timestamp": "2025-07-14T20:28:33.394Z",
+      "disclosures": [
+        {
+          "identifier": "dnt",
+          "type": "cookie",
+          "maxAgeSeconds": 7776000,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ayads-dnt",
+          "type": "web",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ayads-capping.ad*",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "ayads-capping.zone*",
+          "type": "web",
+          "maxAgeSeconds": 86400,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "is_eea",
+          "type": "web",
+          "maxAgeSeconds": 604800,
+          "cookieRefresh": false,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7,
+            9,
+            10
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,476 +1,479 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://accessrequest.taboola.com/iab-tcf-v2-disclosure.json": [
-      {
-        "identifier": "trc_cookie_storage",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_tb_sess_r",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "_tb_t_ppg",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "tb_click_param",
-        "type": "cookie",
-        "maxAgeSeconds": 50,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          8,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:local-storage-keys",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "taboola global:user-id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:last-external-referrer",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "*:session-data",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:tblci",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-exm-history",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-exm-apperance",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "trc_cache",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          10
-        ]
-      },
-      {
-        "identifier": "trc_cache_by_placement",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-session-referrer",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:lspb",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl_rtus_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:test",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:enable_debug_logging",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:pixel_allow_checkout_start",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:page_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:add_to_cart",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:product_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:collection_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:search_submitted",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "pixel_allow_checkout_start",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tb_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.crossSessionsData.SessionsHistory",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.numOfTimesMetricsSent",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.scrollDepth",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.sessionDepth",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.sessionStartTime",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.timeOnSite",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.ver",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "cnx_roi",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          7,
-          8,
-          10
-        ]
-      },
-      {
-        "identifier": "__tbwt",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          4,
-          5,
-          6
-        ]
-      }
-    ]
+    "https://accessrequest.taboola.com/iab-tcf-v2-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:33.669Z",
+      "disclosures": [
+        {
+          "identifier": "trc_cookie_storage",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_tb_sess_r",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "_tb_t_ppg",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "tb_click_param",
+          "type": "cookie",
+          "maxAgeSeconds": 50,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            8,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:local-storage-keys",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "taboola global:user-id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:last-external-referrer",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "*:session-data",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:tblci",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-exm-history",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-exm-apperance",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "trc_cache",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            10
+          ]
+        },
+        {
+          "identifier": "trc_cache_by_placement",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-session-referrer",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:lspb",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl_rtus_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:test",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:enable_debug_logging",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:pixel_allow_checkout_start",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:page_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:add_to_cart",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:product_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:collection_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:search_submitted",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "pixel_allow_checkout_start",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tb_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.crossSessionsData.SessionsHistory",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.numOfTimesMetricsSent",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.scrollDepth",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.sessionDepth",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.sessionStartTime",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.timeOnSite",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.ver",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "cnx_roi",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            7,
+            8,
+            10
+          ]
+        },
+        {
+          "identifier": "__tbwt",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            4,
+            5,
+            6
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,476 +1,479 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://accessrequest.taboola.com/iab-tcf-v2-disclosure.json": [
-      {
-        "identifier": "trc_cookie_storage",
-        "type": "cookie",
-        "maxAgeSeconds": 31536000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "_tb_sess_r",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "_tb_t_ppg",
-        "type": "cookie",
-        "maxAgeSeconds": 1800,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "tb_click_param",
-        "type": "cookie",
-        "maxAgeSeconds": 50,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          8,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:local-storage-keys",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "taboola global:user-id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:last-external-referrer",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "*:session-data",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:tblci",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-exm-history",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-exm-apperance",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "trc_cache",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          10
-        ]
-      },
-      {
-        "identifier": "trc_cache_by_placement",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl-session-referrer",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola global:lspb",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tbl_rtus_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:test",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:enable_debug_logging",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:pixel_allow_checkout_start",
-        "type": "web",
-        "maxAgeSeconds": null
-      },
-      {
-        "identifier": "taboola:shopify:page_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:add_to_cart",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:product_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:collection_view",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "taboola:shopify:search_submitted",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "pixel_allow_checkout_start",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "tb_id",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          5,
-          6,
-          7,
-          8,
-          9,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.crossSessionsData.SessionsHistory",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.numOfTimesMetricsSent",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.scrollDepth",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.sessionDepth",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.sessionStartTime",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.timeOnSite",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "eng_mt.ver",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          5,
-          6,
-          10
-        ]
-      },
-      {
-        "identifier": "cnx_roi",
-        "type": "cookie",
-        "maxAgeSeconds": 2592000,
-        "cookieRefresh": true,
-        "purposes": [
-          1,
-          7,
-          8,
-          10
-        ]
-      },
-      {
-        "identifier": "__tbwt",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          2,
-          4,
-          5,
-          6
-        ]
-      }
-    ]
+    "https://accessrequest.taboola.com/iab-tcf-v2-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:34.297Z",
+      "disclosures": [
+        {
+          "identifier": "trc_cookie_storage",
+          "type": "cookie",
+          "maxAgeSeconds": 31536000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "_tb_sess_r",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "_tb_t_ppg",
+          "type": "cookie",
+          "maxAgeSeconds": 1800,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "tb_click_param",
+          "type": "cookie",
+          "maxAgeSeconds": 50,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            8,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:local-storage-keys",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "taboola global:user-id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:last-external-referrer",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "*:session-data",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:tblci",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-exm-history",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-exm-apperance",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "trc_cache",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            10
+          ]
+        },
+        {
+          "identifier": "trc_cache_by_placement",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl-session-referrer",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola global:lspb",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tbl_rtus_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:test",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:enable_debug_logging",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:pixel_allow_checkout_start",
+          "type": "web",
+          "maxAgeSeconds": null
+        },
+        {
+          "identifier": "taboola:shopify:page_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:add_to_cart",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:product_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:collection_view",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "taboola:shopify:search_submitted",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "pixel_allow_checkout_start",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "tb_id",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            5,
+            6,
+            7,
+            8,
+            9,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.crossSessionsData.SessionsHistory",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.numOfTimesMetricsSent",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.scrollDepth",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.sessionDepth",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.sessionStartTime",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.timeOnSite",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "eng_mt.ver",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            5,
+            6,
+            10
+          ]
+        },
+        {
+          "identifier": "cnx_roi",
+          "type": "cookie",
+          "maxAgeSeconds": 2592000,
+          "cookieRefresh": true,
+          "purposes": [
+            1,
+            7,
+            8,
+            10
+          ]
+        },
+        {
+          "identifier": "__tbwt",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            2,
+            4,
+            5,
+            6
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://tappx.com/devicestorage.json": []
+    "https://tappx.com/devicestorage.json": {
+      "timestamp": "2025-07-14T20:28:34.298Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,113 +1,116 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://target-video.com/vendors-device-storage-and-operational-disclosures.json": [
-      {
-        "identifier": "brid_location",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "bridBirthDate",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "bridPlayer_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "*_captions",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "*_cap",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "*_videos_played",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      },
-      {
-        "identifier": "*_volume",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "*_muted",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_everliked",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_likedvideos",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          8
-        ]
-      },
-      {
-        "identifier": "Brid_shortcuts",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1
-        ]
-      },
-      {
-        "identifier": "Brid_schain_*",
-        "type": "web",
-        "maxAgeSeconds": null,
-        "purposes": [
-          1,
-          7
-        ]
-      }
-    ]
+    "https://target-video.com/vendors-device-storage-and-operational-disclosures.json": {
+      "timestamp": "2025-07-14T20:28:34.325Z",
+      "disclosures": [
+        {
+          "identifier": "brid_location",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "bridBirthDate",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "bridPlayer_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "*_captions",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "*_cap",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "*_videos_played",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        },
+        {
+          "identifier": "*_volume",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "*_muted",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_everliked",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_likedvideos",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            8
+          ]
+        },
+        {
+          "identifier": "Brid_shortcuts",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1
+          ]
+        },
+        {
+          "identifier": "Brid_schain_*",
+          "type": "web",
+          "maxAgeSeconds": null,
+          "purposes": [
+            1,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://iab-cookie-disclosure.teads.tv/deviceStorage.json": []
+    "https://iab-cookie-disclosure.teads.tv/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:34.326Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://iab-cookie-disclosure.teads.tv/deviceStorage.json": []
+    "https://iab-cookie-disclosure.teads.tv/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:34.343Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://c.bids.ws/iab/disclosures.json": []
+    "https://c.bids.ws/iab/disclosures.json": {
+      "timestamp": "2025-07-14T20:28:34.343Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://www.themoneytizer.com/deviceStorage.php": null
+    "https://www.themoneytizer.com/deviceStorage.php": {
+      "timestamp": "2025-07-14T20:28:34.544Z",
+      "disclosures": null
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://js.tncid.app/iab-tcf-device-storage-disclosure.json": []
+    "https://js.tncid.app/iab-tcf-device-storage-disclosure.json": {
+      "timestamp": "2025-07-14T20:28:34.826Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,19 +1,22 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/topicsFpdModule.json": [
-      {
-        "identifier": "prebid:topics",
-        "type": "web",
-        "purposes": [
-          1,
-          2,
-          3,
-          4,
-          7
-        ]
-      }
-    ]
+    "https://cdn.jsdelivr.net/gh/prebid/Prebid.js/metadata/disclosures/prebid/topicsFpdModule.json": {
+      "timestamp": "2025-07-14T20:27:49.447Z",
+      "disclosures": [
+        {
+          "identifier": "prebid:topics",
+          "type": "web",
+          "purposes": [
+            1,
+            2,
+            3,
+            4,
+            7
+          ]
+        }
+      ]
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://triplelift.com/.well-known/deviceStorage.json": []
+    "https://triplelift.com/.well-known/deviceStorage.json": {
+      "timestamp": "2025-07-14T20:28:34.844Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -1,7 +1,10 @@
 {
   "NOTICE": "do not edit - this file is autogenerated by `gulp update-metadata`",
   "disclosures": {
-    "https://ttd-misc-public-assets.s3.us-west-2.amazonaws.com/deviceStorageDisclosureURL.json": []
+    "https://ttd-misc-public-assets.s3.us-west-2.amazonaws.com/deviceStorageDisclosureURL.json": {
+      "timestamp": "2025-07-14T20:28:34.883Z",
+      "disclosures": []
+    }
   },
   "components": [
     {
---FILE---
@@ -703,8 +703,8 @@ function registerSignalSources() {
   if (!isGptPubadsDefined()) {
     return;
   }
-  const providers: googletag.secureSignals.SecureSignalProvider[] | googletag.secureSignals.SecureSignalProvidersArray = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
-  const existingIds = new Set((providers as any[]).map((p: any) => p.id));
+  const providers: googletag.secureSignals.SecureSignalProvider[] = window.googletag.secureSignalProviders = (window.googletag.secureSignalProviders || []) as googletag.secureSignals.SecureSignalProvider[];
+  const existingIds = new Set(providers.map(p => 'id' in p ? p.id : p.networkCode));
   const encryptedSignalSources = config.getConfig('userSync.encryptedSignalSources');
   if (encryptedSignalSources) {
     const registerDelay = encryptedSignalSources.registerDelay || 0;
---FILE---
@@ -696,8 +696,8 @@ function registerSignalSources() {
   if (!isGptPubadsDefined()) {
     return;
   }
-  const providers: googletag.secureSignals.SecureSignalProvider[] | googletag.secureSignals.SecureSignalProvidersArray = window.googletag.secureSignalProviders = window.googletag.secureSignalProviders || [];
-  const existingIds = new Set((providers as any[]).map((p: any) => p.id));
+  const providers: googletag.secureSignals.SecureSignalProvider[] = window.googletag.secureSignalProviders = (window.googletag.secureSignalProviders || []) as googletag.secureSignals.SecureSignalProvider[];
+  const existingIds = new Set(providers.map(p => 'id' in p ? p.id : p.networkCode));
   const encryptedSignalSources = config.getConfig('userSync.encryptedSignalSources');
   if (encryptedSignalSources) {
     const registerDelay = encryptedSignalSources.registerDelay || 0;
---FILE---
@@ -703,15 +703,15 @@ function registerSignalSources() {
     const registerDelay = encryptedSignalSources.registerDelay || 0;
     setTimeout(() => {
       encryptedSignalSources['sources'] && encryptedSignalSources['sources'].forEach(({ source, encrypt, customFunc }) => {
-          source.forEach((src) => {
-            if (!existingIds.has(src)) {
-              providers.push({
-                id: src,
-                collectorFunction: () => getEncryptedEidsForSource(src, encrypt, customFunc)
-              });
-              existingIds.add(src);
-            }
-          });
+        source.forEach((src) => {
+          if (!existingIds.has(src)) {
+            providers.push({
+              id: src,
+              collectorFunction: () => getEncryptedEidsForSource(src, encrypt, customFunc)
+            });
+            existingIds.add(src);
+          }
+        });
       })
     }, registerDelay)
   } else {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description is extremely minimal and omits implementation details, test additions, type annotations, and the 249 config file changes that are part of the PR.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Brief description only mentions preventing duplicate registrations but doesn't explain the deduplication implementation using Set tracking, the added test case, or the extensive config file modifications.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Description is too minimal, only stating "prevent dupe registrations" without explaining the deduplication implementation using Set-based ID tracking, the test case added, type annotations, or the 249 config/metadata file changes included in the PR.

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

Description only states "prevent dupe registrations" but omits the deduplication implementation using Set-based ID tracking, the test case verifying duplicate prevention, TypeScript type annotations added, and the 249 config/metadata file changes that are part of the PR scope.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
