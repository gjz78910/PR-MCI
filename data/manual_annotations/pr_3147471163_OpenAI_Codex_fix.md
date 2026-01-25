# PR Annotation: 3147471163

## 📊 PR Metadata

- **PR ID:** 3147471163
- **PR Number:** #13387
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13387

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 4
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +126 / -458 (total churn: 584)
- **File types:** .js:4

---

## 📝 PR Title

```
Adwmg adapters: share user agent parsing
```

## 📄 PR Description (Body)

```
Solves a duplication alert 
```

---

## 📁 Files Changed

libraries/userAgentUtils/detailed.js|modules/adWMGAnalyticsAdapter.js|modules/adWMGBidAdapter.js|modules/byDataAnalyticsAdapter.js

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,99 @@
+export function detectDeviceType(ua = navigator.userAgent) {
+  const lowerUA = ua.toLowerCase();
+  if (/ipad|android 3.0|xoom|sch-i800|playbook|tablet|kindle/i.test(lowerUA)) return 5;
+  if (/iphone|ipod|android|blackberry|opera|mini|windows\\sce|palm|smartphone|iemobile/i.test(lowerUA)) return 4;
+  if (/smart[-_\s]?tv|hbbtv|appletv|googletv|hdmi|netcast|viera|nettv|roku|bdtv\b|sonydtv|inettvbrowser|\btv\b/i.test(lowerUA)) return 3;
+  return 2;
+}
+
+export function getOsBrowserInfo(ua = navigator.userAgent, platform = navigator.platform, appVersion = navigator.appVersion, vendor = navigator.vendor, opera = window.opera) {
+  const module = {
+    header: [platform, ua, appVersion, vendor, opera],
+    dataos: [
+      { name: 'Windows Phone', value: 'Windows Phone', version: 'OS' },
+      { name: 'Windows', value: 'Win', version: 'NT' },
+      { name: 'iOS', value: 'iPhone', version: 'OS' },
+      { name: 'iOS', value: 'iPad', version: 'OS' },
+      { name: 'Kindle', value: 'Silk', version: 'Silk' },
+      { name: 'Android', value: 'Android', version: 'Android' },
+      { name: 'PlayBook', value: 'PlayBook', version: 'OS' },
+      { name: 'BlackBerry', value: 'BlackBerry', version: '/' },
+      { name: 'Macintosh', value: 'Mac', version: 'OS X' },
+      { name: 'Linux', value: 'Linux', version: 'rv' },
+      { name: 'Palm', value: 'Palm', version: 'PalmOS' }
+    ],
+    databrowser: [
+      { name: 'Yandex Browser', value: 'YaBrowser', version: 'YaBrowser' },
+      { name: 'Opera Mini', value: 'Opera Mini', version: 'Opera Mini' },
+      { name: 'Amigo', value: 'Amigo', version: 'Amigo' },
+      { name: 'Atom', value: 'Atom', version: 'Atom' },
+      { name: 'Opera', value: 'OPR', version: 'OPR' },
+      { name: 'Edge', value: 'Edge', version: 'Edge' },
+      { name: 'Internet Explorer', value: 'Trident', version: 'rv' },
+      { name: 'Chrome', value: 'Chrome', version: 'Chrome' },
+      { name: 'Firefox', value: 'Firefox', version: 'Firefox' },
+      { name: 'Safari', value: 'Safari', version: 'Version' },
+      { name: 'Internet Explorer', value: 'MSIE', version: 'MSIE' },
+      { name: 'Opera', value: 'Opera', version: 'Opera' },
+      { name: 'BlackBerry', value: 'CLDC', version: 'CLDC' },
+      { name: 'Mozilla', value: 'Mozilla', version: 'Mozilla' }
+    ],
+    getVersion: function(name, version) {
+      if (name === 'Windows') {
+        switch (parseFloat(version).toFixed(1)) {
+          case '5.0': return '2000';
+          case '5.1': return 'XP';
+          case '5.2': return 'Server 2003';
+          case '6.0': return 'Vista';
+          case '6.1': return '7';
+          case '6.2': return '8';
+          case '6.3': return '8.1';
+          default: return version || 'other';
+        }
+      }
+      return version || 'other';
+    },
+    matchItem: function(string, data) {
+      let regex, regexv, match, matches, version;
+      for (let i = 0; i < data.length; i++) {
+        regex = new RegExp(data[i].value, 'i');
+        match = regex.test(string);
+        if (match) {
+          regexv = new RegExp(data[i].version + '[- /:;]([\\d._]+)', 'i');
+          matches = string.match(regexv);
+          version = '';
+          if (matches && matches[1]) {
+            matches = matches[1];
+          }
+          if (matches) {
+            matches = matches.split(/[._]+/);
+            for (let j = 0; j < matches.length; j++) {
+              version += (j === 0 ? matches[j] + '.' : matches[j]);
+            }
+          } else {
+            version = 'other';
+          }
+          return { name: data[i].name, version: this.getVersion(data[i].name, version) };
+        }
+      }
+      return { name: 'unknown', version: 'other' };
+    },
+    init: function() {
+      const agent = this.header.join(' ');
+      return { os: this.matchItem(agent, this.dataos), browser: this.matchItem(agent, this.databrowser) };
+    }
+  };
+  return module.init();
+}
+
+export function parseUserAgentDetailed(ua = navigator.userAgent) {
+  const device = detectDeviceType(ua);
+  const info = getOsBrowserInfo(ua);
+  return {
+    devicetype: device,
+    os: info.os.name,
+    osv: info.os.version,
+    browser: info.browser.name,
+    browserv: info.browser.version
+  };
+}
---FILE---
@@ -2,6 +2,7 @@ import adapter from '../libraries/analyticsAdapter/AnalyticsAdapter.js';
 import adapterManager from '../src/adapterManager.js';
 import { EVENTS } from '../src/constants.js';
 import { ajax } from '../src/ajax.js';
+import { detectDeviceType, getOsBrowserInfo } from '../libraries/userAgentUtils/detailed.js';
 const analyticsType = 'endpoint';
 const url = 'https://analytics.wmgroup.us/analytic/collection';
 const {
@@ -47,240 +48,19 @@ function handleInitTypes(adUnits) {
 }
 
 function detectDevice() {
-  if (
-    /ipad|android 3.0|xoom|sch-i800|playbook|tablet|kindle/i.test(
-      navigator.userAgent.toLowerCase()
-    )
-  ) {
-    return 'tablet';
-  }
-  if (
-    /iphone|ipod|android|blackberry|opera|mini|windows\sce|palm|smartphone|iemobile/i.test(
-      navigator.userAgent.toLowerCase()
-    )
-  ) {
-    return 'mobile';
-  }
-  return 'desktop';
+  const type = detectDeviceType();
+  if (type === 5) return "tablet";
+  if (type === 4) return "mobile";
+  return "desktop";
 }
 
 function detectOsAndBrowser() {
-  var module = {
-    options: [],
-    header: [navigator.platform, navigator.userAgent, navigator.appVersion, navigator.vendor, window.opera],
-    dataos: [
-      {
-        name: 'Windows Phone',
-        value: 'Windows Phone',
-        version: 'OS'
-      },
-      {
-        name: 'Windows',
-        value: 'Win',
-        version: 'NT'
-      },
-      {
-        name: 'iOS',
-        value: 'iPhone',
-        version: 'OS'
-      },
-      {
-        name: 'iOS',
-        value: 'iPad',
-        version: 'OS'
-      },
-      {
-        name: 'Kindle',
-        value: 'Silk',
-        version: 'Silk'
-      },
-      {
-        name: 'Android',
-        value: 'Android',
-        version: 'Android'
-      },
-      {
-        name: 'PlayBook',
-        value: 'PlayBook',
-        version: 'OS'
-      },
-      {
-        name: 'BlackBerry',
-        value: 'BlackBerry',
-        version: '/'
-      },
-      {
-        name: 'Macintosh',
-        value: 'Mac',
-        version: 'OS X'
-      },
-      {
-        name: 'Linux',
-        value: 'Linux',
-        version: 'rv'
-      },
-      {
-        name: 'Palm',
-        value: 'Palm',
-        version: 'PalmOS'
-      }
-    ],
-    databrowser: [
-      {
-        name: 'Yandex Browser',
-        value: 'YaBrowser',
-        version: 'YaBrowser'
-      },
-      {
-        name: 'Opera Mini',
-        value: 'Opera Mini',
-        version: 'Opera Mini'
-      },
-      {
-        name: 'Amigo',
-        value: 'Amigo',
-        version: 'Amigo'
-      },
-      {
-        name: 'Atom',
-        value: 'Atom',
-        version: 'Atom'
-      },
-      {
-        name: 'Opera',
-        value: 'OPR',
-        version: 'OPR'
-      },
-      {
-        name: 'Edge',
-        value: 'Edge',
-        version: 'Edge'
-      },
-      {
-        name: 'Internet Explorer',
-        value: 'Trident',
-        version: 'rv'
-      },
-      {
-        name: 'Chrome',
-        value: 'Chrome',
-        version: 'Chrome'
-      },
-      {
-        name: 'Firefox',
-        value: 'Firefox',
-        version: 'Firefox'
-      },
-      {
-        name: 'Safari',
-        value: 'Safari',
-        version: 'Version'
-      },
-      {
-        name: 'Internet Explorer',
-        value: 'MSIE',
-        version: 'MSIE'
-      },
-      {
-        name: 'Opera',
-        value: 'Opera',
-        version: 'Opera'
-      },
-      {
-        name: 'BlackBerry',
-        value: 'CLDC',
-        version: 'CLDC'
-      },
-      {
-        name: 'Mozilla',
-        value: 'Mozilla',
-        version: 'Mozilla'
-      }
-    ],
-    init: function () {
-      var agent = this.header.join(' ');
-      var os = this.matchItem(agent, this.dataos);
-      var browser = this.matchItem(agent, this.databrowser);
-
-      return {
-        os: os,
-        browser: browser
-      };
-    },
-
-    getVersion: function (name, version) {
-      if (name === 'Windows') {
-        switch (parseFloat(version).toFixed(1)) {
-          case '5.0':
-            return '2000';
-          case '5.1':
-            return 'XP';
-          case '5.2':
-            return 'Server 2003';
-          case '6.0':
-            return 'Vista';
-          case '6.1':
-            return '7';
-          case '6.2':
-            return '8';
-          case '6.3':
-            return '8.1';
-          default:
-            return parseInt(version) || 'other';
-        }
-      } else return parseInt(version) || 'other';
-    },
-
-    matchItem: function (string, data) {
-      var i = 0;
-      var j = 0;
-      var regex, regexv, match, matches, version;
-
-      for (i = 0; i < data.length; i += 1) {
-        regex = new RegExp(data[i].value, 'i');
-        match = regex.test(string);
-        if (match) {
-          regexv = new RegExp(data[i].version + '[- /:;]([\\d._]+)', 'i');
-          matches = string.match(regexv);
-          version = '';
-          if (matches) {
-            if (matches[1]) {
-              matches = matches[1];
-            }
-          }
-          if (matches) {
-            matches = matches.split(/[._]+/);
-            for (j = 0; j < matches.length; j += 1) {
-              if (j === 0) {
-                version += matches[j] + '.';
-              } else {
-                version += matches[j];
-              }
-            }
-          } else {
-            version = 'other';
-          }
-          return {
-            name: data[i].name,
-            version: this.getVersion(data[i].name, version)
-          };
-        }
-      }
-      return {
-        name: 'unknown',
-        version: 'other'
-      };
-    }
+  const info = getOsBrowserInfo();
+  return {
+    os: info.os.name + " " + info.os.version,
+    browser: info.browser.name + " " + info.browser.version
   };
-
-  var e = module.init();
-
-  var result = {};
-  result.os = e.os.name + ' ' + e.os.version;
-  result.browser = e.browser.name + ' ' + e.browser.version;
-  return result;
 }
-
 function handleAuctionInit(eventType, args) {
   initOptions.c_timeout = args.timeout;
   initOptions.ad_unit_size = handleInitSizes(args.adUnits);
---FILE---
@@ -3,6 +3,7 @@
 import { registerBidder } from '../src/adapters/bidderFactory.js';
 import { config } from '../src/config.js';
 import { BANNER } from '../src/mediaTypes.js';
+import { parseUserAgentDetailed } from '../libraries/userAgentUtils/detailed.js';
 import {tryAppendQueryString} from '../libraries/urlUtils/urlUtils.js';
 
 const BIDDER_CODE = 'adWMG';
@@ -153,169 +154,13 @@ export const spec = {
     }
     return syncs;
   },
-  parseUserAgent: (ua) => {
-    function detectDevice() {
-      if (/ipad|android 3.0|xoom|sch-i800|playbook|tablet|kindle/i
-        .test(ua.toLowerCase())) {
-        return 5;
-      }
-      if (/iphone|ipod|android|blackberry|opera|mini|windows\sce|palm|smartphone|iemobile/i
-        .test(ua.toLowerCase())) {
-        return 4;
-      }
-      if (/smart[-_\s]?tv|hbbtv|appletv|googletv|hdmi|netcast|viera|nettv|roku|\bdtv\b|sonydtv|inettvbrowser|\btv\b/i
-        .test(ua.toLowerCase())) {
-        return 3;
-      }
-      return 2;
-    }
-
-    function detectOs() {
-      const module = {
-        options: [],
-        header: [navigator.platform, ua, navigator.appVersion, navigator.vendor, window.opera],
-        dataos: [{
-          name: 'Windows Phone',
-          value: 'Windows Phone',
-          version: 'OS'
-        },
-        {
-          name: 'Windows',
-          value: 'Win',
-          version: 'NT'
-        },
-        {
-          name: 'iOS',
-          value: 'iPhone',
-          version: 'OS'
-        },
-        {
-          name: 'iOS',
-          value: 'iPad',
-          version: 'OS'
-        },
-        {
-          name: 'Kindle',
-          value: 'Silk',
-          version: 'Silk'
-        },
-        {
-          name: 'Android',
-          value: 'Android',
-          version: 'Android'
-        },
-        {
-          name: 'PlayBook',
-          value: 'PlayBook',
-          version: 'OS'
-        },
-        {
-          name: 'BlackBerry',
-          value: 'BlackBerry',
-          version: '/'
-        },
-        {
-          name: 'Macintosh',
-          value: 'Mac',
-          version: 'OS X'
-        },
-        {
-          name: 'Linux',
-          value: 'Linux',
-          version: 'rv'
-        },
-        {
-          name: 'Palm',
-          value: 'Palm',
-          version: 'PalmOS'
-        }
-        ],
-        init: function () {
-          var agent = this.header.join(' ');
-          var os = this.matchItem(agent, this.dataos);
-          return {
-            os
-          };
-        },
-
-        getVersion: function (name, version) {
-          if (name === 'Windows') {
-            switch (parseFloat(version).toFixed(1)) {
-              case '5.0':
-                return '2000';
-              case '5.1':
-                return 'XP';
-              case '5.2':
-                return 'Server 2003';
-              case '6.0':
-                return 'Vista';
-              case '6.1':
-                return '7';
-              case '6.2':
-                return '8';
-              case '6.3':
-                return '8.1';
-              default:
-                return version || 'other';
-            }
-          } else return version || 'other';
-        },
-
-        matchItem: function (string, data) {
-          var i = 0;
-          var j = 0;
-          var regex, regexv, match, matches, version;
-
-          for (i = 0; i < data.length; i += 1) {
-            regex = new RegExp(data[i].value, 'i');
-            match = regex.test(string);
-            if (match) {
-              regexv = new RegExp(data[i].version + '[- /:;]([\\d._]+)', 'i');
-              matches = string.match(regexv);
-              version = '';
-              if (matches) {
-                if (matches[1]) {
-                  matches = matches[1];
-                }
-              }
-              if (matches) {
-                matches = matches.split(/[._]+/);
-                for (j = 0; j < matches.length; j += 1) {
-                  if (j === 0) {
-                    version += matches[j] + '.';
-                  } else {
-                    version += matches[j];
-                  }
-                }
-              } else {
-                version = 'other';
-              }
-              return {
-                name: data[i].name,
-                version: this.getVersion(data[i].name, version)
-              };
-            }
-          }
-          return {
-            name: 'unknown',
-            version: 'other'
-          };
-        }
-      };
-
-      var e = module.init();
-
+    parseUserAgent: (ua) => {
+      const info = parseUserAgentDetailed(ua);
       return {
-        os: e.os.name || '',
-        osv: e.os.version || ''
-      }
-    }
-
-    return {
-      devicetype: detectDevice(),
-      os: detectOs().os,
-      osv: detectOs().osv
+        devicetype: info.devicetype,
+        os: info.os,
+        osv: info.osv
+      };
     }
-  }
 };
 registerBidder(spec);
---FILE---
@@ -10,6 +10,7 @@ import { auctionManager } from '../src/auctionManager.js';
 import { ajax } from '../src/ajax.js';
 import {MODULE_TYPE_ANALYTICS} from '../src/activities/modules.js';
 import { getViewportSize } from '../libraries/viewport/viewport.js';
+import { getOsBrowserInfo } from '../libraries/userAgentUtils/detailed.js';
 
 const versionCode = '4.4.1'
 const secretKey = 'bydata@123456'
@@ -167,63 +168,7 @@ ascAdapter.getBidWonData = function(t) {
 
 ascAdapter.getVisitorData = function (data = {}) {
   var ua = data.uid ? data : {};
-  var module = {
-    options: [],
-    header: [window.navigator.platform, window.navigator.userAgent, window.navigator.appVersion, window.navigator.vendor, window.opera],
-    dataos: [
-      { name: 'Windows Phone', value: 'Windows Phone', version: 'OS' },
-      { name: 'Windows', value: 'Win', version: 'NT' },
-      { name: 'iPhone', value: 'iPhone', version: 'OS' },
-      { name: 'iPad', value: 'iPad', version: 'OS' },
-      { name: 'Kindle', value: 'Silk', version: 'Silk' },
-      { name: 'Android', value: 'Android', version: 'Android' },
-      { name: 'PlayBook', value: 'PlayBook', version: 'OS' },
-      { name: 'BlackBerry', value: 'BlackBerry', version: '/' },
-      { name: 'Macintosh', value: 'Mac', version: 'OS X' },
-      { name: 'Linux', value: 'Linux', version: 'rv' },
-      { name: 'Palm', value: 'Palm', version: 'PalmOS' }
-    ],
-    databrowser: [
-      { name: 'Chrome', value: 'Chrome', version: 'Chrome' },
-      { name: 'Firefox', value: 'Firefox', version: 'Firefox' },
-      { name: 'Safari', value: 'Safari', version: 'Version' },
-      { name: 'Internet Explorer', value: 'MSIE', version: 'MSIE' },
-      { name: 'Opera', value: 'Opera', version: 'Opera' },
-      { name: 'BlackBerry', value: 'CLDC', version: 'CLDC' },
-      { name: 'Mozilla', value: 'Mozilla', version: 'Mozilla' }
-    ],
-    init: function () { var agent = this.header.join(' '); var os = this.matchItem(agent, this.dataos); var browser = this.matchItem(agent, this.databrowser); return { os: os, browser: browser }; },
-    matchItem: function (string, data) {
-      var i = 0; var j = 0; var regex; var regexv; var match; var matches; var version;
-      for (i = 0; i < data.length; i += 1) {
-        regex = new RegExp(data[i].value, 'i');
-        match = regex.test(string);
-        if (match) {
-          regexv = new RegExp(data[i].version + '[- /:;]([\\d._]+)', 'i');
-          matches = string.match(regexv);
-          version = '';
-          if (matches) { if (matches[1]) { matches = matches[1]; } }
-          if (matches) {
-            matches = matches.split(/[._]+/);
-            for (j = 0; j < matches.length; j += 1) {
-              if (j === 0) {
-                version += matches[j] + '.';
-              } else {
-                version += matches[j];
-              }
-            }
-          } else {
-            version = '0';
-          }
-          return {
-            name: data[i].name,
-            version: parseFloat(version)
-          };
-        }
-      }
-      return { name: 'unknown', version: 0 };
-    }
-  };
+  const info = getOsBrowserInfo();
 
   function generateUid() {
     try {
@@ -279,15 +224,14 @@ ascAdapter.getVisitorData = function (data = {}) {
   }
   var screenSize = { width: window.screen.width, height: window.screen.height };
   var deviceType = giveDeviceTypeOnScreenSize();
-  var e = module.init();
   if (!ua['uid']) {
     ua['uid'] = userId;
     ua['cid'] = clientId;
     ua['pid'] = window.location.hostname;
-    ua['os'] = e.os.name;
-    ua['osv'] = e.os.version;
-    ua['br'] = e.browser.name;
-    ua['brv'] = e.browser.version;
+    ua["os"] = info.os.name;
+    ua["osv"] = info.os.version;
+    ua["br"] = info.browser.name;
+    ua["brv"] = info.browser.version;
     ua['ss'] = screenSize;
     ua['de'] = deviceType;
     ua['tz'] = window.Intl.DateTimeFormat().resolvedOptions().timeZone;
@@ -337,12 +281,12 @@ ascAdapter.dataProcess = function (t) {
 
   bidsReceivedData.length > 0 && bidsReceivedData.forEach(bdRecived => {
     const { requestId, bidder, width, height, cpm, currency, timeToRespond } = bdRecived;
-    payload['auctionData'].forEach(rwData => {
-      if (rwData['bid'] === requestId && rwData['aus'] === width + 'x' + height) {
-        rwData['brid'] = requestId; rwData['bradv'] = bidder; rwData['br_pb_mg'] = cpm;
-        rwData['cur'] = currency; rwData['br_tr'] = timeToRespond; rwData['brs'] = width + 'x' + height;
+    payload["auctionData"].forEach(rwData => {
+      if (rwData["bid"] === requestId && rwData["aus"] === width + "x" + height) {
+        rwData["brid"] = requestId; rwData["bradv"] = bidder; rwData["br_pb_mg"] = cpm;
+        rwData["cur"] = currency; rwData["br_tr"] = timeToRespond; rwData["brs"] = width + "x" + height;
       }
-    })
+    });
   });
 
   var prebidWinningBids = auctionManager.getBidsReceived().filter(bid => bid.status === BID_STATUS.BID_TARGETING_SET);

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately states that duplication is solved, which matches the code changes that extract shared user agent parsing functions into a common module and refactor three adapters to use them.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR eliminates code duplication by creating a shared user agent utility module and updating multiple adapters to use it, which directly addresses the duplication alert mentioned in the description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description accurately reflects the refactoring work - extracting duplicated user agent parsing logic into a shared module and updating three adapter files to use it, solving the duplication issue.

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
