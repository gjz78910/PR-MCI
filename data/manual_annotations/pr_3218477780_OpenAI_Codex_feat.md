# PR Annotation: 3218477780

## 📊 PR Metadata

- **PR ID:** 3218477780
- **PR Number:** #7268
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/7268

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 1
  - Test files: 13
  - Doc files: 1
  - Config files: 0
- **Lines:** +85 / -61 (total churn: 146)
- **File types:** .dart:8|.out:2|.error:2|.go:1|.md:1

---

## 📝 PR Title

```
feat(dart): regenerate machine outputs and update compiler
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

compiler/x/dart/compiler.go|tests/machine/x/dart/README.md|tests/machine/x/dart/avg_builtin.dart|tests/machine/x/dart/group_by_having.dart|tests/machine/x/dart/group_by_left_join.dart|tests/machine/x/dart/group_by_left_join.error|tests/machine/x/dart/group_by_left_join.out|tests/machine/x/dart/group_by_multi_join.dart|tests/machine/x/dart/group_by_multi_join.out|tests/machine/x/dart/group_by_multi_join_sort.dart|tests/machine/x/dart/group_items_iteration.dart|tests/machine/x/dart/load_yaml.dart|tests/machine/x/dart/load_yaml.error|tests/machine/x/dart/sum_builtin.dart

---

## 🔧 Code Patches (Full Diffs)

@@ -1064,9 +1064,10 @@ func (c *Compiler) compileQueryExpr(q *parser.QueryExpr) (string, error) {
 	}
 
 	type loopInfo struct {
-		pre  []string
-		head string
-		cond string
+		pre      []string
+		head     string
+		cond     string
+		boolCond bool
 	}
 	loops := []loopInfo{{head: fmt.Sprintf("var %s in %s", q.Var, c.mustExpr(q.Source))}}
 	// mark main variable type
---FILE---
@@ -2,7 +2,7 @@
 
 This directory contains Dart code generated from Mochi programs. Successful runs have a .out file, failures a .error file.
 
-Compiled programs: 87/97
+Compiled programs: 88/97
 
 Checklist:
 
@@ -32,7 +32,7 @@ Checklist:
 - [x] group_by_conditional_sum
 - [x] group_by_having
 - [x] group_by_join
-- [ ] group_by_left_join
+- [x] group_by_left_join
 - [x] group_by_multi_join
 - [ ] group_by_multi_join_sort
 - [x] group_by_sort
---FILE---
@@ -1,7 +1,8 @@
 void main() {
   print(
-    ([1, 2, 3].isEmpty
-        ? 0
-        : [1, 2, 3].reduce((a, b) => a + b) / [1, 2, 3].length),
+    (() {
+      var _t0 = [1, 2, 3];
+      return (_t0.isEmpty ? 0 : _t0.reduce((a, b) => a + b) / _t0.length);
+    })(),
   );
 }
---FILE---
@@ -15,7 +15,7 @@ var big = (() {
   var _g1 = <dynamic, List<dynamic>>{};
   for (var p in people) {
     var _k2 = p['city'];
-    _g1.putIfAbsent(_k2, () => <dynamic>[]).add({'p': p});
+    _g1.putIfAbsent(_k2, () => <dynamic>[]).add(p);
   }
   for (var entry in _g1.entries) {
     var g = entry.value;
---FILE---
@@ -33,7 +33,7 @@ var stats = (() {
       'count': (() {
         var _q5 = <dynamic>[];
         for (var r in g) {
-          if (!(r['o'])) continue;
+          if (r['o'] == null) continue;
           _q5.add(r);
         }
         return _q5;
---FILE---
@@ -1,4 +0,0 @@
-line 36: exit status 255
-        for (var r in g) {
-          if (!(r['o'])) continue;
-          _q5.add(r);
\ No newline at end of file
---FILE---
@@ -0,0 +1,4 @@
+--- Group Left Join ---
+Alice orders: 2
+Bob orders: 1
+Charlie orders: 0
\ No newline at end of file
---FILE---
@@ -36,21 +36,24 @@ var grouped = (() {
   var _q1 = <dynamic>[];
   var _g2 = <dynamic, List<dynamic>>{};
   for (var x in filtered) {
-    var _k4 = x['part'];
-    _g2.putIfAbsent(_k4, () => <dynamic>[]).add({'x': x});
+    var _k5 = x['part'];
+    _g2.putIfAbsent(_k5, () => <dynamic>[]).add(x);
   }
   for (var entry in _g2.entries) {
     var g = entry.value;
-    var _k4 = entry.key;
+    var _k5 = entry.key;
     _q1.add({
-      'part': _k4,
+      'part': _k5,
       'total': (() {
-        var _q5 = <dynamic>[];
-        for (var r in g) {
-          _q5.add(r['value']);
-        }
-        return _q5;
-      })().reduce((a, b) => a + b),
+        var _t7 = (() {
+          var _q6 = <dynamic>[];
+          for (var r in g) {
+            _q6.add(r['value']);
+          }
+          return _q6;
+        })();
+        return _t7.reduce((a, b) => a + b);
+      })(),
     });
   }
   return _q1;
---FILE---
@@ -1 +1 @@
-[{part: 100, total: null}, {part: 200, total: null}]
\ No newline at end of file
+[{part: 100, total: 20}, {part: 200, total: 15}]
\ No newline at end of file
---FILE---
@@ -53,7 +53,7 @@ var result = (() {
                   (end_date as num) &&
               l['l_returnflag'] == 'R'))
             continue;
-          var _k3 = {
+          var _k4 = {
             'c_custkey': c['c_custkey'],
             'c_name': c['c_name'],
             'c_acctbal': c['c_acctbal'],
@@ -62,7 +62,7 @@ var result = (() {
             'c_comment': c['c_comment'],
             'n_name': n['n_name'],
           };
-          _g1.putIfAbsent(_k3, () => <dynamic>[]).add({
+          _g1.putIfAbsent(_k4, () => <dynamic>[]).add({
             'c': c,
             'o': o,
             'l': l,
@@ -74,31 +74,37 @@ var result = (() {
   }
   for (var entry in _g1.entries) {
     var g = entry.value;
-    var _k3 = entry.key;
+    var _k4 = entry.key;
     _q0.add([
       -(() {
-        var _q5 = <dynamic>[];
-        for (var x in g) {
-          _q5.add(
-            (x['l']['l_extendedprice'] as num) *
-                ((1 - (x['l']['l_discount'] as num)) as num),
-          );
-        }
-        return _q5;
-      })().reduce((a, b) => a + b),
-      {
-        'c_custkey': g['key']['c_custkey'],
-        'c_name': g['key']['c_name'],
-        'revenue': (() {
-          var _q4 = <dynamic>[];
+        var _t8 = (() {
+          var _q7 = <dynamic>[];
           for (var x in g) {
-            _q4.add(
+            _q7.add(
               (x['l']['l_extendedprice'] as num) *
                   ((1 - (x['l']['l_discount'] as num)) as num),
             );
           }
-          return _q4;
-        })().reduce((a, b) => a + b),
+          return _q7;
+        })();
+        return _t8.reduce((a, b) => a + b);
+      })(),
+      {
+        'c_custkey': g['key']['c_custkey'],
+        'c_name': g['key']['c_name'],
+        'revenue': (() {
+          var _t6 = (() {
+            var _q5 = <dynamic>[];
+            for (var x in g) {
+              _q5.add(
+                (x['l']['l_extendedprice'] as num) *
+                    ((1 - (x['l']['l_discount'] as num)) as num),
+              );
+            }
+            return _q5;
+          })();
+          return _t6.reduce((a, b) => a + b);
+        })(),
         'c_acctbal': g['key']['c_acctbal'],
         'n_name': g['key']['n_name'],
         'c_address': g['key']['c_address'],
---FILE---
@@ -11,12 +11,12 @@ var groups = (() {
   var _g1 = <dynamic, List<dynamic>>{};
   for (var d in data) {
     var _k2 = d['tag'];
-    _g1.putIfAbsent(_k2, () => <dynamic>[]).add({'d': d});
+    _g1.putIfAbsent(_k2, () => <dynamic>[]).add(d);
   }
   for (var entry in _g1.entries) {
     var g = entry.value;
     var _k2 = entry.key;
-    _q0.add(g);
+    _q0.add({'key': _k2, 'items': g});
   }
   return _q0;
 })();
---FILE---
@@ -3,7 +3,8 @@ import 'dart:convert';
 
 dynamic _load(String path, dynamic opts) {
   var fmt = 'csv';
-  if (opts is Map && opts.containsKey('format')) fmt = opts['format'].toString();
+  if (opts is Map && opts.containsKey('format'))
+    fmt = opts['format'].toString();
   if (fmt == 'yaml') {
     var text = File(path).readAsStringSync();
     var data = _parseYaml(text);
@@ -16,24 +17,25 @@ dynamic _load(String path, dynamic opts) {
   return [];
 }
 
-List<Map<String,dynamic>> _parseYaml(String text) {
-  var rows = <Map<String,dynamic>>[];
-  Map<String,dynamic>? cur;
+List<Map<String, dynamic>> _parseYaml(String text) {
+  var rows = <Map<String, dynamic>>[];
+  Map<String, dynamic>? cur;
   for (var line in LineSplitter.split(text)) {
     var t = line.trim();
     if (t.isEmpty) continue;
     if (t.startsWith('-')) {
       if (cur != null) rows.add(cur);
-      cur = <String,dynamic>{};
+      cur = <String, dynamic>{};
       t = t.substring(1).trim();
       if (t.isEmpty) continue;
     }
     var idx = t.indexOf(':');
     if (idx <= 0) continue;
     var key = t.substring(0, idx).trim();
-    var val = t.substring(idx+1).trim();
-    if ((val.startsWith("\"") && val.endsWith("\"")) || (val.startsWith("'") && val.endsWith("'"))) {
-      val = val.substring(1, val.length-1);
+    var val = t.substring(idx + 1).trim();
+    if ((val.startsWith("\"") && val.endsWith("\"")) ||
+        (val.startsWith("'") && val.endsWith("'"))) {
+      val = val.substring(1, val.length - 1);
     }
     var numVal = num.tryParse(val);
     cur?[key] = numVal ?? val;
@@ -49,7 +51,16 @@ class Person {
   Person(this.name, this.age, this.email);
 }
 
-var people = [for (var _it in (_load('tests/interpreter/valid/people.yaml', {'format': 'yaml'}))) Person((_it['name'] as String), (_it['age'] as int), (_it['email'] as String))];
+var people = [
+  for (var _it in (_load('tests/interpreter/valid/people.yaml', {
+    'format': 'yaml',
+  })))
+    Person(
+      (_it['name'] as String),
+      (_it['age'] as int),
+      (_it['email'] as String),
+    ),
+];
 
 var adults = (() {
   var _q0 = <dynamic>[];
@@ -66,4 +77,3 @@ void main() {
     print([a['name'], a['email']].join(' '));
   }
 }
-
---FILE---
@@ -1,3 +1 @@
-line 3: exit status 254
-import 'dart:convert';
-import 'package:yaml/yaml.dart';
+line 782: exit status 255
---FILE---
@@ -1,3 +1,8 @@
 void main() {
-  print([1, 2, 3].reduce((a, b) => a + b));
+  print(
+    (() {
+      var _t0 = [1, 2, 3];
+      return _t0.reduce((a, b) => a + b);
+    })(),
+  );
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes compiler updates and test regeneration, but empty PR description omits details about bug fixes in generated code (null checks, variable reuse optimizations).

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title matches the work done, but missing description fails to explain the compiler improvements and test fixes that were implemented.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title correctly indicates compiler updates and test regeneration, but the empty description omits important details about the bug fixes and optimizations made to the generated Dart code.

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

The PR description is completely empty, omitting details about compiler bug fixes (null check corrections, variable reuse optimizations, formatting improvements) and test output updates that are significant parts of the changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
