# PR Annotation: 3206219431

## 📊 PR Metadata

- **PR ID:** 3206219431
- **PR Number:** #5525
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5525

## 📈 Code Change Statistics

- **Files Changed:** 45
  - Source files: 2
  - Test files: 43
  - Doc files: 0
  - Config files: 0
- **Lines:** +764 / -12 (total churn: 776)
- **File types:** .mochi:42|.go:2|.error:1

---

## 📝 PR Title

```
any2mochi/scala: improve parser and conversion
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

tests/any2mochi/scala/append_builtin.scala.mochi|tests/any2mochi/scala/arithmetic.scala.mochi|tests/any2mochi/scala/avg_builtin.scala.mochi|tests/any2mochi/scala/bool_ops.scala.mochi|tests/any2mochi/scala/closure.scala.mochi|tests/any2mochi/scala/count_builtin.scala.mochi|tests/any2mochi/scala/dataset_sort_take_limit.scala.mochi|tests/any2mochi/scala/factorial.scala.mochi|tests/any2mochi/scala/fetch_builtin.scala.mochi|tests/any2mochi/scala/fetch_options.scala.mochi|tests/any2mochi/scala/for_loop.scala.mochi|tests/any2mochi/scala/if_else.scala.mochi|tests/any2mochi/scala/input_builtin.scala.mochi|tests/any2mochi/scala/join.scala.mochi|tests/any2mochi/scala/json_builtin.scala.error|tests/any2mochi/scala/json_builtin.scala.mochi|tests/any2mochi/scala/list_concat.scala.mochi|tests/any2mochi/scala/list_index.scala.mochi|tests/any2mochi/scala/list_prepend.scala.mochi|tests/any2mochi/scala/load_save_json.scala.mochi|tests/any2mochi/scala/map_any_hint.scala.mochi|tests/any2mochi/scala/map_index.scala.mochi|tests/any2mochi/scala/map_len.scala.mochi|tests/any2mochi/scala/matrix_search.scala.mochi|tests/any2mochi/scala/now_builtin.scala.mochi|tests/any2mochi/scala/reduce_builtin.scala.mochi|tests/any2mochi/scala/reserved_keyword_var.scala.mochi|tests/any2mochi/scala/set_ops.scala.mochi|tests/any2mochi/scala/str_builtin.scala.mochi|tests/any2mochi/scala/string_cmp.scala.mochi|tests/any2mochi/scala/string_concat.scala.mochi|tests/any2mochi/scala/string_for_loop.scala.mochi|tests/any2mochi/scala/string_in.scala.mochi|tests/any2mochi/scala/string_index.scala.mochi|tests/any2mochi/scala/string_negative_index.scala.mochi|tests/any2mochi/scala/string_slice.scala.mochi|tests/any2mochi/scala/to_json_builtin.scala.mochi|tests/any2mochi/scala/tpch_q1.scala.mochi|tests/any2mochi/scala/two_sum.scala.mochi|tests/any2mochi/scala/underscore_for_loop.scala.mochi|tests/any2mochi/scala/union_inorder.scala.mochi|tests/any2mochi/scala/union_match.scala.mochi|tests/any2mochi/scala/union_slice.scala.mochi|tools/any2mochi/x/scala/convert.go|tools/any2mochi/x/scala/parse.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,3 @@
+var xs = [1]
+append(xs, 2)
+print(xs)
---FILE---
@@ -0,0 +1,5 @@
+print((1 + 2))
+print((5 - 3))
+print((4 * 2))
+print((8 / 2))
+print((7 % 3))
---FILE---
@@ -0,0 +1 @@
+print((scala.collection.mutable.ArrayBuffer(1, 2, 3).sum / scala.collection.mutable.ArrayBuffer(1, 2, 3).size))
---FILE---
@@ -0,0 +1,3 @@
+print((true && false))
+print((true || false))
+print((!false))
---FILE---
@@ -0,0 +1,2 @@
+let add10 = > Int) = makeAdder(10)
+print(add10(7))
---FILE---
@@ -0,0 +1 @@
+print(len(scala.collection.mutable.ArrayBuffer(1, 2, 3)))
---FILE---
@@ -0,0 +1,80 @@
+let products = [scala.collection.mutable.Map("name" -> "Laptop", "price" -> 1500), scala.collection.mutable.Map("name" -> "Smartphone", "price" -> 900), scala.collection.mutable.Map("name" -> "Tablet", "price" -> 600), scala.collection.mutable.Map("name" -> "Monitor", "price" -> 300), scala.collection.mutable.Map("name" -> "Keyboard", "price" -> 100), scala.collection.mutable.Map("name" -> "Mouse", "price" -> 50), scala.collection.mutable.Map("name" -> "Headphones", "price" -> 200)]
+let expensive = (() => {
+let src = products
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let p = args(0)
+}), "sortKey" -> ((args: Seq[Any]) = > {
+let p = args(0)
+print("--- Top products (excluding most expensive) ---")
+let it1 = expensive.iterator
+while it1.hasNext {
+  let item = it1.next()
+  print(item("name"), "costs $", item("price"))
+}
+
+fun _query(src, joins, Any]], opts, Any]) {
+  var items = src.map(v => Seq[Any](v))
+  for j in joins {
+    let joined = scala.collection.mutable.ArrayBuffer[Seq[Any]]()
+    let jitems = j("items").asInstanceOf[Seq[Any]]
+    let on = j.get("on").map(_.asInstanceOf[Seq[Any] => Boolean])
+    let left = j.get("left").exists(_.asInstanceOf[Boolean])
+    let right = j.get("right").exists(_.asInstanceOf[Boolean])
+    if left && right {
+      let matched = Array.fill(jitems.length)(false)
+      for leftRow in items {
+        var m = false
+        for (rightRow, ri) in jitems.zipWithIndex {
+          var keep = true
+          if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+          if keep {
+          }
+          append(if (!m) joined, leftRow :+ null)
+        }
+        for (rightRow, ri) in jitems.zipWithIndex {
+          if !matched(ri) {
+            let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+            append(joined, undef :+ rightRow)
+          }
+        }
+      else if right {
+        for rightRow in jitems {
+          var m = false
+          for leftRow in items {
+            var keep = true
+            if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+            if keep {
+            }
+            if !m {
+              let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+              append(joined, undef :+ rightRow)
+            }
+          }
+        else {
+          for leftRow in items {
+            var m = false
+            for rightRow in jitems {
+              var keep = true
+              if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+              if keep {
+              }
+              append(if (left && !m) joined, leftRow :+ null)
+            }
+          }
+          items = joined.toSeq
+        }
+        var it = items
+        opts.get("where").foreach { f = >
+        let fn = f.asInstanceOf[Seq[Any] => Boolean]
+        it = it.filter(r => fn(r))
+      }
+      opts.get("sortKey").foreach { f = >
+      let fn = f.asInstanceOf[Seq[Any] => Any]
+      it = it.sortBy(r => fn(r))(_anyOrdering)
+    }
+    opts.get("skip").foreach { n = > it = it.drop(n.asInstanceOf[Int]) }
+    opts.get("take").foreach { n = > it = it.take(n.asInstanceOf[Int]) }
+    let sel = opts("select").asInstanceOf[Seq[Any] => Any]
+    it.map(r = > sel(r))
+}
---FILE---
@@ -0,0 +1,9 @@
+fun factorial(n) {
+  if (n <= 1) {
+    return 1
+  }
+  return (n * factorial((n - 1)))
+}
+print(factorial(0))
+print(factorial(1))
+print(factorial(5))
---FILE---
@@ -0,0 +1,38 @@
+let data = _cast[Msg](_fetch("file://tests/compiler/scala/fetch_builtin.json", Map[String, Any]()))
+print(data.message)
+
+fun _fetch(url, opts, Any]) {
+  var u = url
+  if opts != null && opts.contains("query") {
+    let q = opts("query").asInstanceOf[scala.collection.Map[String, Any]]
+    let qs = q.map { case (k, v) =>
+    URLEncoder.encode(k, "UTF-8") + " = " + URLEncoder.encode(String.valueOf(v), "UTF-8")
+    let sep = if (u.contains("?")) "&" else "?"
+    u = u + sep + qs
+  }
+  let conn = new URL(u).openConnection().asInstanceOf[HttpURLConnection]
+  var method = "GET"
+  if opts != null && opts.contains("method") {
+    method = opts("method").toString
+  }
+  if opts != null && opts.contains("headers") {
+    let hs = opts("headers").asInstanceOf[scala.collection.Map[String, Any]]
+    hs.foreach { case (k, v) = > conn.setRequestProperty(k, v.toString) }
+  }
+  if opts != null && opts.contains("timeout") {
+    let t = opts("timeout") match {
+    case i: Int = > i.toDouble
+    case l: Long = > l.toDouble
+    case f: Float = > f.toDouble
+    case d: Double = > d
+    case other = > other.toString.toDouble
+  }
+  let ms = (t * 1000).toInt
+}
+if opts != null && opts.contains("body") {
+  let data = _to_json(opts("body"))
+  let w = new BufferedWriter(new OutputStreamWriter(conn.getOutputStream))
+}
+let src = scala.io.Source.fromInputStream(conn.getInputStream)
+let data = src.mkString
+}
---FILE---
@@ -0,0 +1,38 @@
+let resp = _fetch("https://example.com", scala.collection.mutable.Map("method" -> "POST", "headers" -> scala.collection.mutable.Map("Content-Type" -> "application/json"), "query" -> scala.collection.mutable.Map("q" -> "test"), "body" -> scala.collection.mutable.Map("x" -> 1), "timeout" -> 5))
+print(resp)
+
+fun _fetch(url, opts, Any]) {
+  var u = url
+  if opts != null && opts.contains("query") {
+    let q = opts("query").asInstanceOf[scala.collection.Map[String, Any]]
+    let qs = q.map { case (k, v) =>
+    URLEncoder.encode(k, "UTF-8") + " = " + URLEncoder.encode(String.valueOf(v), "UTF-8")
+    let sep = if (u.contains("?")) "&" else "?"
+    u = u + sep + qs
+  }
+  let conn = new URL(u).openConnection().asInstanceOf[HttpURLConnection]
+  var method = "GET"
+  if opts != null && opts.contains("method") {
+    method = opts("method").toString
+  }
+  if opts != null && opts.contains("headers") {
+    let hs = opts("headers").asInstanceOf[scala.collection.Map[String, Any]]
+    hs.foreach { case (k, v) = > conn.setRequestProperty(k, v.toString) }
+  }
+  if opts != null && opts.contains("timeout") {
+    let t = opts("timeout") match {
+    case i: Int = > i.toDouble
+    case l: Long = > l.toDouble
+    case f: Float = > f.toDouble
+    case d: Double = > d
+    case other = > other.toString.toDouble
+  }
+  let ms = (t * 1000).toInt
+}
+if opts != null && opts.contains("body") {
+  let data = _to_json(opts("body"))
+  let w = new BufferedWriter(new OutputStreamWriter(conn.getOutputStream))
+}
+let src = scala.io.Source.fromInputStream(conn.getInputStream)
+let data = src.mkString
+}
---FILE---
@@ -0,0 +1,6 @@
+var i1 = 1
+while i1 < 4 {
+  let i = i1
+  i1 = i1 + 1
+  print(i)
+}
---FILE---
@@ -0,0 +1,12 @@
+fun foo(n) {
+  if (n < 0) {
+    return (-1)
+  else if (n == 0) {
+    return 0
+  else {
+    return 1
+  }
+}
+print(foo((-2)))
+print(foo(0))
+print(foo(3))
---FILE---
@@ -0,0 +1,5 @@
+print("Enter first input:")
+let input1 = scala.io.StdIn.readLine()
+print("Enter second input:")
+let input2 = scala.io.StdIn.readLine()
+print("You entered:", input1, ",", input2)
---FILE---
@@ -0,0 +1,85 @@
+let customers = [Customer(id = 1, name = "Alice"), Customer(id = 2, name = "Bob"), Customer(id = 3, name = "Charlie")]
+let orders = [Order(id = 100, customerId = 1, total = 250), Order(id = 101, customerId = 2, total = 125), Order(id = 102, customerId = 1, total = 300), Order(id = 103, customerId = 4, total = 80)]
+let result = (() => {
+let src = orders
+let res = _query(src, Seq(
+Map("items" -> customers, "on" -> ((args: Seq[Any]) = > {
+let o = args(0)
+let c = args(1)
+(o.customerId = = c.id)
+), Map("select" -> ((args: Seq[Any]) = > {
+let o = args(0)
+let c = args(1)
+PairInfo(orderId = o.id, customerName = c.name, total = o.total)
+print("--- Orders with customer info ---")
+let it1 = result.iterator
+while it1.hasNext {
+  let entry = it1.next()
+  print("Order", entry.orderId, "by", entry.customerName, "- $", entry.total)
+}
+
+fun _query(src, joins, Any]], opts, Any]) {
+  var items = src.map(v => Seq[Any](v))
+  for j in joins {
+    let joined = scala.collection.mutable.ArrayBuffer[Seq[Any]]()
+    let jitems = j("items").asInstanceOf[Seq[Any]]
+    let on = j.get("on").map(_.asInstanceOf[Seq[Any] => Boolean])
+    let left = j.get("left").exists(_.asInstanceOf[Boolean])
+    let right = j.get("right").exists(_.asInstanceOf[Boolean])
+    if left && right {
+      let matched = Array.fill(jitems.length)(false)
+      for leftRow in items {
+        var m = false
+        for (rightRow, ri) in jitems.zipWithIndex {
+          var keep = true
+          if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+          if keep {
+          }
+          append(if (!m) joined, leftRow :+ null)
+        }
+        for (rightRow, ri) in jitems.zipWithIndex {
+          if !matched(ri) {
+            let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+            append(joined, undef :+ rightRow)
+          }
+        }
+      else if right {
+        for rightRow in jitems {
+          var m = false
+          for leftRow in items {
+            var keep = true
+            if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+            if keep {
+            }
+            if !m {
+              let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+              append(joined, undef :+ rightRow)
+            }
+          }
+        else {
+          for leftRow in items {
+            var m = false
+            for rightRow in jitems {
+              var keep = true
+              if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+              if keep {
+              }
+              append(if (left && !m) joined, leftRow :+ null)
+            }
+          }
+          items = joined.toSeq
+        }
+        var it = items
+        opts.get("where").foreach { f = >
+        let fn = f.asInstanceOf[Seq[Any] => Boolean]
+        it = it.filter(r => fn(r))
+      }
+      opts.get("sortKey").foreach { f = >
+      let fn = f.asInstanceOf[Seq[Any] => Any]
+      it = it.sortBy(r => fn(r))(_anyOrdering)
+    }
+    opts.get("skip").foreach { n = > it = it.drop(n.asInstanceOf[Int]) }
+    opts.get("take").foreach { n = > it = it.take(n.asInstanceOf[Int]) }
+    let sel = opts("select").asInstanceOf[Seq[Any] => Any]
+    it.map(r = > sel(r))
+}
---FILE---
@@ -0,0 +1,13 @@
+no convertible symbols found
+
+source snippet:
+  1: object Main {
+  2:     def main(args: Array[String]): Unit = {
+  3:         _json(scala.collection.mutable.Map("a" -> 1))
+  4:     }
+  5:     def _json(v: Any): Unit = println(_to_json(v))
+  6:     
+  7:     def _to_json(v: Any): String = v match {
+  8:             case null => "null"
+  9:             case s: String => "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\""
+ 10:             case b: Boolean => b.toString
---FILE---
@@ -0,0 +1 @@
+print((scala.collection.mutable.ArrayBuffer(1, 2) ++ scala.collection.mutable.ArrayBuffer(3, 4)))
---FILE---
@@ -0,0 +1,2 @@
+let xs = [10, 20, 30]
+print(xs[1])
---FILE---
@@ -0,0 +1,6 @@
+fun prepend(level, result) {
+  var result_var: = result
+  result_var = (scala.collection.mutable.ArrayBuffer(level) + result_var)
+  return result_var
+}
+print(prepend(scala.collection.mutable.ArrayBuffer(1, 2), scala.collection.mutable.ArrayBuffer(scala.collection.mutable.ArrayBuffer(3), scala.collection.mutable.ArrayBuffer(4))))
---FILE---
@@ -0,0 +1,34 @@
+let people = _load("", scala.collection.mutable.Map("format" -> "json")).map(_.asInstanceOf[Person])
+
+fun _load(path, opts, Any]) {
+  let fmt = opts.getOrElse("format", "json").asInstanceOf[String]
+  let src = if (path == "" || path == "-") scala.io.Source.stdin else scala.io.Source.fromFile(path)
+  let data = src.mkString
+  case "jsonl" = >
+  data.split("\n").toSeq.filter(_.nonEmpty).map { line = >
+}
+case "json" = >
+case Some(xs: List[_]) = > xs
+case Some(m) = > Seq(m)
+case _ = > Seq.empty
+}
+case _ = >
+case Some(xs: List[_]) = > xs
+case Some(m) = > Seq(m)
+case _ = > data.split("\n").toSeq
+}
+}
+}
+fun _save(src, path, opts, Any]) {
+  let fmt = opts.getOrElse("format", "json").asInstanceOf[String]
+  let out = if (path == "" || path == "-") new java.io.PrintWriter(System.out) else new java.io.PrintWriter(new java.io.File(path))
+  case "jsonl" = >
+  src.asInstanceOf[Seq[Any]].foreach(v = > out.println(_to_json(v)))
+  case "json" = >
+  case _ = >
+  case seq: Seq[_] = > seq.foreach(v => out.println(v.toString))
+  case other = > out.println(other.toString)
+}
+}
+} finally if (path ! = "" && path != "-") out.close()
+}
---FILE---
@@ -0,0 +1,8 @@
+fun Leaf() {
+  return _cast[scala.collection.mutable.Map[String, Any]](scala.collection.mutable.Map("__name" -> "Leaf"))
+}
+fun Node(left, Any], value, right, Any]) {
+  return scala.collection.mutable.Map("__name" -> "Node", "left" -> left, "value" -> value, "right" -> right)
+}
+var tree = Node(Leaf(), 1, Leaf())
+print((_cast[scala.collection.mutable.Map[String, Any]](tree("left")))("__name"))
---FILE---
@@ -0,0 +1,2 @@
+let scores = scala.collection.mutable.Map("Alice" -> 10, "Bob" -> 15)
+print(scores("Bob"))
---FILE---
@@ -0,0 +1 @@
+print(len(scala.collection.mutable.Map("a" -> 1, "b" -> 2)))
---FILE---
@@ -0,0 +1,25 @@
+fun searchMatrix(matrix, target) {
+  let m = len(matrix)
+  if (m == 0) {
+    return false
+  }
+  let n = len(_indexList(matrix, 0))
+  var left: = 0
+  var right: = ((m * n) - 1)
+  while (left <= right) {
+    let mid = (left + (((right - left)) / 2))
+    let row = (mid / n)
+    let col = (mid % n)
+    let value = matrix[row][col]
+    if (value == target) {
+      return true
+    else if (value < target) {
+      left = (mid + 1)
+    else {
+      right = (mid - 1)
+    }
+  }
+  return false
+}
+print(searchMatrix(scala.collection.mutable.ArrayBuffer(scala.collection.mutable.ArrayBuffer(1, 3, 5, 7), scala.collection.mutable.ArrayBuffer(10, 11, 16, 20), scala.collection.mutable.ArrayBuffer(23, 30, 34, 60)), 3))
+print(searchMatrix(scala.collection.mutable.ArrayBuffer(scala.collection.mutable.ArrayBuffer(1, 3, 5, 7), scala.collection.mutable.ArrayBuffer(10, 11, 16, 20), scala.collection.mutable.ArrayBuffer(23, 30, 34, 60)), 13))
---FILE---
@@ -0,0 +1 @@
+print((System.currentTimeMillis() * 1000000L > 0))
---FILE---
@@ -0,0 +1,4 @@
+fun add(a, b) {
+  return (a + b)
+}
+print(_reduce(scala.collection.mutable.ArrayBuffer(1, 2, 3), add, 0))
---FILE---
@@ -0,0 +1,2 @@
+let map = scala.collection.mutable.Map("a" -> 1)
+print(map("a"))
---FILE---
@@ -0,0 +1,6 @@
+let a = [1, 2, 3]
+let b = [3, 4]
+print((a ++ b).distinct)
+print(a.filterNot(b.contains))
+print(a.filter(b.contains).distinct)
+print((scala.collection.mutable.ArrayBuffer(1, 2) ++ scala.collection.mutable.ArrayBuffer(2, 3)).distinct)
---FILE---
@@ -0,0 +1 @@
+print(str(123))
---FILE---
@@ -0,0 +1,6 @@
+print(("a" < "b"))
+print(("a" <= "a"))
+print(("cat" > "car"))
+print(("dog" >= "dog"))
+print(("abc" == "abc"))
+print(("foo" != "bar"))
---FILE---
@@ -0,0 +1 @@
+print(("hello " + "world"))
---FILE---
@@ -0,0 +1,5 @@
+let it1 = "hi".iterator
+while it1.hasNext {
+  let ch = it1.next().toString
+  print(ch)
+}
---FILE---
@@ -0,0 +1,2 @@
+print("catch".contains("cat"))
+print("catch".contains("dog"))
---FILE---
@@ -0,0 +1,9 @@
+let text = "hello"
+print(_indexString(text, 1))
+
+fun _indexString(s, i) {
+  var idx = i
+  let chars = s.toVector
+  if (idx < 0) idx + = len(chars)
+  if (idx < 0 || idx > = chars.length) throw new RuntimeException("index out of range")
+}
---FILE---
@@ -0,0 +1,9 @@
+let text = "hello"
+print(_indexString(text, (-1)))
+
+fun _indexString(s, i) {
+  var idx = i
+  let chars = s.toVector
+  if (idx < 0) idx + = len(chars)
+  if (idx < 0 || idx > = chars.length) throw new RuntimeException("index out of range")
+}
---FILE---
@@ -0,0 +1,13 @@
+print("hello"[1: 4])
+
+fun _sliceString(s, i, j) {
+  var start = i
+  var end = j
+  let chars = s.toVector
+  let n = len(chars)
+  if (start < 0) start + = n
+  if (end < 0) end + = n
+  if (start < 0) start = 0
+  if (end > n) end = n
+  if (end < start) end = start
+}
---FILE---
@@ -0,0 +1 @@
+print(_to_json(scala.collection.mutable.Map("a" -> 1)))
---FILE---
@@ -0,0 +1,139 @@
+fun test_Q1_aggregates_revenue_and_quantity_by_returnflag___linestatus() {
+  expect((result = = scala.collection.mutable.ArrayBuffer(scala.collection.mutable.Map("returnflag" -> "N", "linestatus" -> "O", "sum_qty" -> 53, "sum_base_price" -> 3000, "sum_disc_price" -> (950 + 1800), "sum_charge" -> (((950 * 1.07)) + ((1800 * 1.05))), "avg_qty" -> 26.5, "avg_price" -> 1500, "avg_disc" -> 0.07500000000000001, "count_order" -> 2))))
+}
+let lineitem = [scala.collection.mutable.Map("l_quantity" -> 17, "l_extendedprice" -> 1000, "l_discount" -> 0.05, "l_tax" -> 0.07, "l_returnflag" -> "N", "l_linestatus" -> "O", "l_shipdate" -> "1998-08-01"), scala.collection.mutable.Map("l_quantity" -> 36, "l_extendedprice" -> 2000, "l_discount" -> 0.1, "l_tax" -> 0.05, "l_returnflag" -> "N", "l_linestatus" -> "O", "l_shipdate" -> "1998-09-01"), scala.collection.mutable.Map("l_quantity" -> 25, "l_extendedprice" -> 1500, "l_discount" -> 0, "l_tax" -> 0.08, "l_returnflag" -> "R", "l_linestatus" -> "F", "l_shipdate" -> "1998-09-03")]
+let result = _group_by((() => {
+let src = lineitem
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let row = args(0)
+}), "where" -> ((args: Seq[Any]) = > {
+let row = args(0)
+(row.l_shipdate < = "1998-09-02")
+})(), (row: Any) = > scala.collection.mutable.Map("returnflag" -> row.l_returnflag, "linestatus" -> row.l_linestatus)).map(g => scala.collection.mutable.Map("returnflag" -> g.key.returnflag, "linestatus" -> g.key.linestatus, "sum_qty" -> sum((() => {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})()), "sum_base_price" -> sum((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})()), "sum_disc_price" -> sum((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})()), "sum_charge" -> sum((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})()), "avg_qty" -> ((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})().sum / (() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})().size), "avg_price" -> ((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})().sum / (() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})().size), "avg_disc" -> ((() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+})().sum / (() = > {
+let src = g
+let res = _query(src, Seq(
+), Map("select" -> ((args: Seq[Any]) = > {
+let x = args(0)
+
+fun expect(cond) {
+}
+fun _group_by(src, keyfn) {
+  let groups = scala.collection.mutable.LinkedHashMap[String,_Group]()
+  for it in src {
+    let key = keyfn(it)
+    let ks = key.toString
+    let g = groups.getOrElseUpdate(ks, new _Group(key))
+    append(g.Items, it)
+  }
+}
+fun _query(src, joins, Any]], opts, Any]) {
+  var items = src.map(v => Seq[Any](v))
+  for j in joins {
+    let joined = scala.collection.mutable.ArrayBuffer[Seq[Any]]()
+    let jitems = j("items").asInstanceOf[Seq[Any]]
+    let on = j.get("on").map(_.asInstanceOf[Seq[Any] => Boolean])
+    let left = j.get("left").exists(_.asInstanceOf[Boolean])
+    let right = j.get("right").exists(_.asInstanceOf[Boolean])
+    if left && right {
+      let matched = Array.fill(jitems.length)(false)
+      for leftRow in items {
+        var m = false
+        for (rightRow, ri) in jitems.zipWithIndex {
+          var keep = true
+          if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+          if keep {
+          }
+          append(if (!m) joined, leftRow :+ null)
+        }
+        for (rightRow, ri) in jitems.zipWithIndex {
+          if !matched(ri) {
+            let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+            append(joined, undef :+ rightRow)
+          }
+        }
+      else if right {
+        for rightRow in jitems {
+          var m = false
+          for leftRow in items {
+            var keep = true
+            if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+            if keep {
+            }
+            if !m {
+              let undef = if (items.nonEmpty) Seq.fill(items.head.length)(null) else Seq[Any]()
+              append(joined, undef :+ rightRow)
+            }
+          }
+        else {
+          for leftRow in items {
+            var m = false
+            for rightRow in jitems {
+              var keep = true
+              if (on.isDefined) keep = on.get(leftRow :+ rightRow)
+              if keep {
+              }
+              append(if (left && !m) joined, leftRow :+ null)
+            }
+          }
+          items = joined.toSeq
+        }
+        var it = items
+        opts.get("where").foreach { f = >
+        let fn = f.asInstanceOf[Seq[Any] => Boolean]
+        it = it.filter(r => fn(r))
+      }
+      opts.get("sortKey").foreach { f = >
+      let fn = f.asInstanceOf[Seq[Any] => Any]
+      it = it.sortBy(r => fn(r))(_anyOrdering)
+    }
+    opts.get("skip").foreach { n = > it = it.drop(n.asInstanceOf[Int]) }
+    opts.get("take").foreach { n = > it = it.take(n.asInstanceOf[Int]) }
+    let sel = opts("select").asInstanceOf[Seq[Any] => Any]
+    it.map(r = > sel(r))
+}
---FILE---
@@ -0,0 +1,20 @@
+fun twoSum(nums, target) {
+  let n = len(nums)
+  var i1 = 0
+  while i1 < n {
+    let i = i1
+    i1 = i1 + 1
+    var i2 = (i + 1)
+    while i2 < n {
+      let j = i2
+      i2 = i2 + 1
+      if ((_indexList(nums, i) + _indexList(nums, j)) == target) {
+        return [i, j]
+      }
+    }
+  }
+  return [(-1), (-1)]
+}
+let result = twoSum(scala.collection.mutable.ArrayBuffer(2, 7, 11, 15), 9)
+print(result[0])
+print(result[1])
---FILE---
@@ -0,0 +1,18 @@
+var c: = 0
+var i1 = 0
+while i1 < 2 {
+  let _ = i1
+  i1 = i1 + 1
+  c = (c + 1)
+}
+let it2 = scala.collection.mutable.ArrayBuffer(1, 2).iterator
+while it2.hasNext {
+  let _ = it2.next()
+  c = (c + 1)
+}
+let it3 = "ab".iterator
+while it3.hasNext {
+  let _ = it3.next().toString
+  c = (c + 1)
+}
+print(c)
---FILE---
@@ -0,0 +1,6 @@
+fun inorder(t) {
+  return _cast[scala.collection.mutable.ArrayBuffer[Int]]((t match {
+  case Leaf = > _cast[scala.collection.mutable.ArrayBuffer[Int]](scala.collection.mutable.ArrayBuffer())
+  case Node(l, v, r) = > ((inorder(l) ++ scala.collection.mutable.ArrayBuffer(v)) + inorder(r))
+}
+print(inorder(Node(left = Leaf(), value = 1, right = Node(left = Leaf(), value = 2, right = Leaf()))))
---FILE---
@@ -0,0 +1,7 @@
+fun isLeaf(t) {
+  return (t match {
+  case Leaf = > true
+  case _ = > false
+}
+print(isLeaf(Leaf()))
+print(isLeaf(Node(left = Leaf(), value = 1, right = Leaf())))
---FILE---
@@ -0,0 +1,4 @@
+fun listit() {
+  return [Empty()]
+}
+print(len(listit()))
---FILE---
@@ -111,6 +111,9 @@ func convertFunc(lines []string, sym any2mochi.DocumentSymbol, root string) stri
 
 	indent := 1
 	write := func(s string) {
+		if indent < 0 {
+			indent = 0
+		}
 		b.WriteString(strings.Repeat("  ", indent))
 		b.WriteString(s)
 		b.WriteByte('\n')
@@ -174,13 +177,26 @@ func convertFunc(lines []string, sym any2mochi.DocumentSymbol, root string) stri
 			expr := strings.TrimSpace(strings.TrimPrefix(line, "return "))
 			write("return " + convertExpr(expr))
 		case strings.HasPrefix(line, "var "):
-			write("var " + strings.TrimPrefix(line, "var "))
+			content := strings.TrimPrefix(line, "var ")
+			if idx := strings.Index(content, "="); idx != -1 {
+				n := strings.Fields(strings.TrimSpace(content[:idx]))[0]
+				expr := strings.TrimSpace(content[idx+1:])
+				write("var " + n + " = " + convertExpr(expr))
+			} else {
+				write("var " + content)
+			}
 		case strings.HasPrefix(line, "val "):
 			if idx := strings.Index(line, "="); idx != -1 {
 				n := strings.Fields(strings.TrimSpace(line[4:idx]))[0]
+				n = strings.TrimSuffix(n, ":")
 				expr := strings.TrimSpace(line[idx+1:])
 				write("let " + n + " = " + convertExpr(expr))
 			}
+		case strings.Contains(line, ".append("):
+			idx := strings.Index(line, ".append(")
+			recv := strings.TrimSpace(line[:idx])
+			arg := strings.TrimSuffix(line[idx+8:], ")")
+			write("append(" + recv + ", " + convertExpr(arg) + ")")
 		case strings.Contains(line, "="):
 			parts := strings.SplitN(line, "=", 2)
 			left := strings.TrimSpace(parts[0])
@@ -204,9 +220,15 @@ func convertExpr(expr string) string {
 		inner := strings.TrimSuffix(strings.TrimPrefix(expr, prefix), ")")
 		expr = "[" + inner + "]"
 	}
+	if strings.HasSuffix(expr, ".size") {
+		expr = "len(" + strings.TrimSuffix(expr, ".size") + ")"
+	}
 	if strings.HasSuffix(expr, ".length") {
 		expr = "len(" + strings.TrimSuffix(expr, ".length") + ")"
 	}
+	if strings.HasSuffix(expr, ".sum") {
+		expr = "sum(" + strings.TrimSuffix(expr, ".sum") + ")"
+	}
 	if strings.HasPrefix(expr, "_indexList(") && strings.HasSuffix(expr, ")") {
 		inner := strings.TrimSuffix(strings.TrimPrefix(expr, "_indexList("), ")")
 		parts := splitArgs(inner)
@@ -376,18 +398,24 @@ func convertFromAST(fn Func) string {
 			continue
 		}
 		if line == "}" {
-			indent--
+			if indent > 0 {
+				indent--
+			}
 			write("}")
 			continue
 		}
 		if m := reElseIf.FindStringSubmatch(line); m != nil {
-			indent--
+			if indent > 0 {
+				indent--
+			}
 			write("else if " + convertExpr(strings.TrimSpace(m[1])) + " {")
 			indent++
 			continue
 		}
 		if reElse.MatchString(line) {
-			indent--
+			if indent > 0 {
+				indent--
+			}
 			write("else {")
 			indent++
 			continue
@@ -418,13 +446,26 @@ func convertFromAST(fn Func) string {
 			expr := strings.TrimSpace(strings.TrimPrefix(line, "return "))
 			write("return " + convertExpr(expr))
 		case strings.HasPrefix(line, "var "):
-			write("var " + strings.TrimPrefix(line, "var "))
+			content := strings.TrimPrefix(line, "var ")
+			if idx := strings.Index(content, "="); idx != -1 {
+				n := strings.Fields(strings.TrimSpace(content[:idx]))[0]
+				expr := strings.TrimSpace(content[idx+1:])
+				write("var " + n + " = " + convertExpr(expr))
+			} else {
+				write("var " + content)
+			}
 		case strings.HasPrefix(line, "val "):
 			if idx := strings.Index(line, "="); idx != -1 {
 				n := strings.Fields(strings.TrimSpace(line[4:idx]))[0]
+				n = strings.TrimSuffix(n, ":")
 				expr := strings.TrimSpace(line[idx+1:])
 				write("let " + n + " = " + convertExpr(expr))
 			}
+		case strings.Contains(line, ".append("):
+			idx := strings.Index(line, ".append(")
+			recv := strings.TrimSpace(line[:idx])
+			arg := strings.TrimSuffix(line[idx+8:], ")")
+			write("append(" + recv + ", " + convertExpr(arg) + ")")
 		case strings.Contains(line, "="):
 			parts := strings.SplitN(line, "=", 2)
 			left := strings.TrimSpace(parts[0])
---FILE---
@@ -4,33 +4,110 @@ import (
 	"bytes"
 	"context"
 	"encoding/json"
+	"fmt"
+	"os"
 	"os/exec"
+	"regexp"
+	"strings"
 	"time"
 )
 
 // parseCmd is the CLI used to parse Scala source into a simple AST.
 var parseCmd = "scalaast"
 
+// Func represents a top level Scala function extracted from the AST.
+// Line stores the line number where the function starts in the source.
+// Return holds the declared return type if present.
 type Func struct {
 	Name   string   `json:"name"`
 	Params []string `json:"params"`
+	Return string   `json:"return,omitempty"`
 	Body   []string `json:"body"`
+	Line   int      `json:"line"`
 }
 
 // runParse invokes the scalaast CLI to obtain the AST in JSON form.
 func runParse(src string) ([]Func, error) {
 	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
 	defer cancel()
-	cmd := exec.CommandContext(ctx, parseCmd)
-	cmd.Stdin = bytes.NewBufferString(src)
-	var out bytes.Buffer
-	cmd.Stdout = &out
-	if err := cmd.Run(); err != nil {
+
+	if _, err := exec.LookPath(parseCmd); err == nil {
+		cmd := exec.CommandContext(ctx, parseCmd)
+		cmd.Stdin = bytes.NewBufferString(src)
+		var out bytes.Buffer
+		cmd.Stdout = &out
+		if err := cmd.Run(); err != nil {
+			return nil, err
+		}
+		var funcs []Func
+		if err := json.Unmarshal(out.Bytes(), &funcs); err != nil {
+			return nil, err
+		}
+		return funcs, nil
+	}
+
+	tmp, err := os.CreateTemp("", "scala-src-*.scala")
+	if err != nil {
 		return nil, err
 	}
-	var funcs []Func
-	if err := json.Unmarshal(out.Bytes(), &funcs); err != nil {
+	defer os.Remove(tmp.Name())
+	if _, err := tmp.WriteString(src); err != nil {
 		return nil, err
 	}
+	tmp.Close()
+
+	cmd := exec.CommandContext(ctx, "scalac", "-Xfatal-warnings", "-Ystop-after:parser", tmp.Name())
+	var out bytes.Buffer
+	cmd.Stderr = &out
+	if err := cmd.Run(); err != nil {
+		return nil, fmt.Errorf("scalac parse error:\n%s", out.String())
+	}
+
+	funcs := parseSource(src)
 	return funcs, nil
 }
+
+func parseSource(src string) []Func {
+	lines := strings.Split(strings.ReplaceAll(src, "\r\n", "\n"), "\n")
+	reHeader := regexp.MustCompile(`^def\s+([a-zA-Z0-9_]+)\s*\(([^)]*)\)\s*(?::\s*([^=]+))?=\s*{`)
+	depth := 0
+	var funcs []Func
+	for i := 0; i < len(lines); i++ {
+		line := strings.TrimSpace(lines[i])
+		if depth == 0 {
+			if m := reHeader.FindStringSubmatch(line); m != nil {
+				name := m[1]
+				params := []string{}
+				for _, p := range strings.Split(m[2], ",") {
+					p = strings.TrimSpace(p)
+					if p == "" {
+						continue
+					}
+					if idx := strings.Index(p, ":"); idx != -1 {
+						p = p[:idx]
+					}
+					params = append(params, strings.TrimSpace(p))
+				}
+				ret := strings.TrimSpace(m[3])
+				body := []string{}
+				depth = 1
+				start := i + 1
+				for i = i + 1; i < len(lines); i++ {
+					l := strings.TrimSpace(lines[i])
+					if strings.Contains(l, "{") {
+						depth++
+					}
+					if strings.Contains(l, "}") {
+						depth--
+						if depth == 0 {
+							break
+						}
+					}
+					body = append(body, l)
+				}
+				funcs = append(funcs, Func{Name: name, Params: params, Return: ret, Body: body, Line: start})
+			}
+		}
+	}
+	return funcs
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes parser and conversion improvements, but empty description omits important details about fallback parsing and enhanced conversion features.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title matches code changes, but missing description prevents understanding of specific improvements like fallback parser and conversion enhancements.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title correctly summarizes improvements to parser and conversion, but the completely empty description fails to communicate what was actually changed, making this a case of incomplete description.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty, providing no information about the parser improvements (fallback parsing when scalaast unavailable) or conversion enhancements (better var/val handling, .append(), .size, .sum conversions, negative indent protection).

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
