# PR Annotation: 3196701510

## 📊 PR Metadata

- **PR ID:** 3196701510
- **PR Number:** #4704
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/4704

## 📈 Code Change Statistics

- **Files Changed:** 105
  - Source files: 1
  - Test files: 104
  - Doc files: 0
  - Config files: 0
- **Lines:** +1207 / -1037 (total churn: 2244)
- **File types:** .mochi:97|.out:5|.error:2|.go:1

---

## 📝 PR Title

```
Update SLT case400-499
```

## 📄 PR Description (Body)

```
## Summary
- regenerate select1 cases 400-499
- improve type detection for numeric/decimal and boolean strings

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_68656c08d3788320b5f46b01da9590fa
```

---

## 📁 Files Changed

tests/dataset/slt/out/evidence/select1/case400.mochi|tests/dataset/slt/out/evidence/select1/case401.mochi|tests/dataset/slt/out/evidence/select1/case402.mochi|tests/dataset/slt/out/evidence/select1/case403.mochi|tests/dataset/slt/out/evidence/select1/case404.mochi|tests/dataset/slt/out/evidence/select1/case405.mochi|tests/dataset/slt/out/evidence/select1/case406.mochi|tests/dataset/slt/out/evidence/select1/case407.mochi|tests/dataset/slt/out/evidence/select1/case408.mochi|tests/dataset/slt/out/evidence/select1/case409.error|tests/dataset/slt/out/evidence/select1/case409.mochi|tests/dataset/slt/out/evidence/select1/case409.out|tests/dataset/slt/out/evidence/select1/case410.mochi|tests/dataset/slt/out/evidence/select1/case411.mochi|tests/dataset/slt/out/evidence/select1/case412.mochi|tests/dataset/slt/out/evidence/select1/case413.mochi|tests/dataset/slt/out/evidence/select1/case414.mochi|tests/dataset/slt/out/evidence/select1/case415.mochi|tests/dataset/slt/out/evidence/select1/case416.mochi|tests/dataset/slt/out/evidence/select1/case417.mochi|tests/dataset/slt/out/evidence/select1/case418.mochi|tests/dataset/slt/out/evidence/select1/case419.mochi|tests/dataset/slt/out/evidence/select1/case420.mochi|tests/dataset/slt/out/evidence/select1/case421.mochi|tests/dataset/slt/out/evidence/select1/case421.out|tests/dataset/slt/out/evidence/select1/case422.mochi|tests/dataset/slt/out/evidence/select1/case423.mochi|tests/dataset/slt/out/evidence/select1/case424.mochi|tests/dataset/slt/out/evidence/select1/case424.out|tests/dataset/slt/out/evidence/select1/case425.mochi|tests/dataset/slt/out/evidence/select1/case426.mochi|tests/dataset/slt/out/evidence/select1/case427.mochi|tests/dataset/slt/out/evidence/select1/case428.mochi|tests/dataset/slt/out/evidence/select1/case429.mochi|tests/dataset/slt/out/evidence/select1/case431.mochi|tests/dataset/slt/out/evidence/select1/case432.mochi|tests/dataset/slt/out/evidence/select1/case433.mochi|tests/dataset/slt/out/evidence/select1/case434.mochi|tests/dataset/slt/out/evidence/select1/case435.mochi|tests/dataset/slt/out/evidence/select1/case436.mochi|tests/dataset/slt/out/evidence/select1/case437.mochi|tests/dataset/slt/out/evidence/select1/case438.mochi|tests/dataset/slt/out/evidence/select1/case439.mochi|tests/dataset/slt/out/evidence/select1/case440.mochi|tests/dataset/slt/out/evidence/select1/case441.mochi|tests/dataset/slt/out/evidence/select1/case442.mochi|tests/dataset/slt/out/evidence/select1/case443.mochi|tests/dataset/slt/out/evidence/select1/case444.mochi|tests/dataset/slt/out/evidence/select1/case445.mochi|tests/dataset/slt/out/evidence/select1/case446.mochi|tests/dataset/slt/out/evidence/select1/case447.mochi|tests/dataset/slt/out/evidence/select1/case448.mochi|tests/dataset/slt/out/evidence/select1/case449.mochi|tests/dataset/slt/out/evidence/select1/case450.mochi|tests/dataset/slt/out/evidence/select1/case451.mochi|tests/dataset/slt/out/evidence/select1/case452.mochi|tests/dataset/slt/out/evidence/select1/case453.mochi|tests/dataset/slt/out/evidence/select1/case454.mochi|tests/dataset/slt/out/evidence/select1/case455.mochi|tests/dataset/slt/out/evidence/select1/case456.mochi|tests/dataset/slt/out/evidence/select1/case457.mochi|tests/dataset/slt/out/evidence/select1/case458.mochi|tests/dataset/slt/out/evidence/select1/case459.mochi|tests/dataset/slt/out/evidence/select1/case460.mochi|tests/dataset/slt/out/evidence/select1/case461.mochi|tests/dataset/slt/out/evidence/select1/case462.mochi|tests/dataset/slt/out/evidence/select1/case463.mochi|tests/dataset/slt/out/evidence/select1/case464.mochi|tests/dataset/slt/out/evidence/select1/case465.mochi|tests/dataset/slt/out/evidence/select1/case466.mochi|tests/dataset/slt/out/evidence/select1/case467.mochi|tests/dataset/slt/out/evidence/select1/case468.mochi|tests/dataset/slt/out/evidence/select1/case469.mochi|tests/dataset/slt/out/evidence/select1/case470.mochi|tests/dataset/slt/out/evidence/select1/case471.mochi|tests/dataset/slt/out/evidence/select1/case472.mochi|tests/dataset/slt/out/evidence/select1/case473.mochi|tests/dataset/slt/out/evidence/select1/case474.mochi|tests/dataset/slt/out/evidence/select1/case475.mochi|tests/dataset/slt/out/evidence/select1/case476.mochi|tests/dataset/slt/out/evidence/select1/case476.out|tests/dataset/slt/out/evidence/select1/case477.mochi|tests/dataset/slt/out/evidence/select1/case478.mochi|tests/dataset/slt/out/evidence/select1/case479.mochi|tests/dataset/slt/out/evidence/select1/case480.mochi|tests/dataset/slt/out/evidence/select1/case482.mochi|tests/dataset/slt/out/evidence/select1/case483.error|tests/dataset/slt/out/evidence/select1/case483.mochi|tests/dataset/slt/out/evidence/select1/case483.out|tests/dataset/slt/out/evidence/select1/case484.mochi|tests/dataset/slt/out/evidence/select1/case485.mochi|tests/dataset/slt/out/evidence/select1/case486.mochi|tests/dataset/slt/out/evidence/select1/case487.mochi|tests/dataset/slt/out/evidence/select1/case488.mochi|tests/dataset/slt/out/evidence/select1/case490.mochi|tests/dataset/slt/out/evidence/select1/case491.mochi|tests/dataset/slt/out/evidence/select1/case492.mochi|tests/dataset/slt/out/evidence/select1/case493.mochi|tests/dataset/slt/out/evidence/select1/case494.mochi|tests/dataset/slt/out/evidence/select1/case495.mochi|tests/dataset/slt/out/evidence/select1/case496.mochi|tests/dataset/slt/out/evidence/select1/case497.mochi|tests/dataset/slt/out/evidence/select1/case498.mochi|tests/dataset/slt/out/evidence/select1/case499.mochi|tools/slt/logic/generate.go

---

## 🔧 Code Patches (Full Diffs)

@@ -228,8 +228,8 @@ let result = from row in t1
   where count(from x in t1
   where x.b < row.b
   select x) > 0
-  order by row.b - row.c
-  select row.b - row.c
+  order by (row.b - row.c)
+  select (row.b - row.c)
 for x in result {
   print(x)
 }
---FILE---
@@ -224,20 +224,22 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, (a+b+c+d+e)/5, abs(a), abs(b-c), c-d FROM t1 ORDER BY 3,7,1,4,6,2,5 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (row.a + row.b + row.c + row.d + row.e) / 5, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a + row.b * 2, (if row.a < 0 { -(row.a) } else { row.a })]
-  select [(if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (row.a + row.b + row.c + row.d + row.e) / 5, (if row.a < 0 { -(row.a) } else { row.a }), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.c - row.d]
-test "case401" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a + (row.b * 2)), (if row.a < 0 { -(row.a) } else { row.a })]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case401" {
   expect flatResult == [1120, 335, 111, 112, 111, 1, -1, 410, 617, 111, 207, 205, 2, 1, 1390, 416, 111, 137, 138, 2, 1, 1430, 428, 111, 142, 142, 2, 1, 402, 601, 222, 202, 201, 2, -1, 426, 635, 222, 212, 213, 3, 2, 486, 723, 222, 242, 243, 4, 3, 1510, 455, 333, 152, 153, 1, -4, 1290, 385, 333, 127, 127, 4, -3, 1600, 483, 333, 162, 163, 1, -3, 1670, 502, 333, 167, 168, 1, -3, 432, 652, 333, 217, 216, 3, -2, 1050, 317, 333, 107, 107, 1, -2, 364, 544, 333, 182, 182, 3, 1, 1240, 369, 333, 122, 121, 1, 1, 1180, 351, 333, 117, 115, 1, 3, 490, 743, 444, 247, 245, 2, -1, 1300, 391, 444, 132, 131, 4, 1, 376, 560, 444, 187, 188, 1, 2, 440, 666, 444, 222, 220, 1, 2, 382, 579, 444, 192, 191, 1, 3, 478, 711, 555, 237, 239, 1, -3, 358, 529, 555, 177, 179, 1, -2, 468, 698, 555, 232, 234, 1, -2, 398, 595, 555, 197, 199, 3, -1, 458, 685, 555, 227, 229, 3, -1, 1450, 439, 555, 147, 149, 2, -1, 1580, 475, 555, 157, 159, 3, -1, 1000, 304, 555, 102, 104, 2, 1, 1700, 514, 555, 172, 174, 2, 1]
 }
+
---FILE---
@@ -232,15 +232,16 @@ let result = from row in t1
   select [row.a, count(from x in t1
   where x.b < row.b
   select x), row.e]
-test "case402" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case402" {
   expect flatResult == [104, 0, 103, 107, 1, 109, 111, 2, 110, 121, 4, 120, 127, 5, 126, 131, 6, 132, 138, 7, 135, 142, 8, 144, 149, 9, 146, 153, 10, 152, 159, 11, 157, 163, 12, 162, 168, 13, 165, 174, 14, 173, 179, 15, 177, 182, 16, 180, 188, 17, 189, 199, 19, 197, 201, 20, 204, 205, 21, 209, 213, 22, 210, 216, 23, 219, 220, 24, 221, 229, 25, 227, 234, 26, 230, 239, 27, 237, 245, 29, 246]
 }
+
---FILE---
@@ -224,27 +224,29 @@ let t1 = [
 ]
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), c-d, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, b-c, a+b*2+c*3+d*4, (a+b+c+d+e)/5 FROM t1 WHERE EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) AND (c<=d-2 OR c>=d+2) ORDER BY 5,1,2,4,3,6,7 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where (count(from x in t1
   where x.b < row.b
-  select x) > 0 && ((row.c <= row.d - 2 || row.c >= row.d + 2)))
-  order by [row.b - row.c, count(from x in t1
+  select x) > 0 && ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
+  order by [(row.b - row.c), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5]
+  select x), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.c - row.d, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.b - row.c, row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5]
-test "case403" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.b - row.c), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case403" {
   expect flatResult == [0, 3, 222, 486, -4, 2419, 242, 0, 2, 222, 426, -3, 2125, 212, 0, -3, 333, 1600, -1, 1622, 162, 0, -2, 555, 358, -1, 1769, 177, 0, -2, 333, 1050, -1, 1067, 107, 0, 2, 444, 376, -1, 1861, 187, 0, 2, 444, 440, -1, 2226, 222, 0, 3, 333, 1180, -1, 1172, 117, 0, -4, 333, 1510, 1, 1521, 152, 0, -3, 555, 478, 1, 2368, 237, 0, -3, 333, 1670, 1, 1676, 167, 0, -2, 555, 468, 1, 2323, 232, 0, 3, 444, 382, 1, 1918, 192, 0, -2, 333, 432, 3, 2165, 217, 0, -3, 333, 1290, 4, 1272, 127]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE (a>b-2 AND a<b+2) ORDER BY 1 */
 let result = from row in t1
-  where ((row.a > row.b - 2 && row.a < row.b + 2))
-  order by (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })
-  select (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })
+  where ((row.a > (row.b - 2) && row.a < (row.b + 2)))
+  order by (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })
+  select (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })
 for x in result {
   print(x)
 }
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE (e>c OR e<d) AND e+d BETWEEN a+b-10 AND c+130 AND c>d ORDER BY 2,1 */
 let result = from row in t1
-  where ((((row.e > row.c || row.e < row.d)) && (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)) && row.c > row.d)
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-test "case405" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((((row.e > row.c || row.e < row.d)) && ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))) && row.c > row.d)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case405" {
   expect flatResult == [1826, 333, 1529, 555]
 }
+
---FILE---
@@ -226,25 +226,26 @@ let t1 = [
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), a+b*2+c*3, a, (a+b+c+d+e)/5, b FROM t1 WHERE b>c ORDER BY 4,2,6,5,3,7,1 */
 let result = from row in t1
   where row.b > row.c
-  order by [row.a + row.b * 2 + row.c * 3, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (row.a + row.b + row.c + row.d + row.e) / 5, row.a, count(from x in t1
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.a, count(from x in t1
   where x.b < row.b
   select x), row.b, count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where x.b < row.b
-  select x), row.a + row.b * 2 + row.c * 3, row.a, (row.a + row.b + row.c + row.d + row.e) / 5, row.b]
-test "case406" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), ((row.a + (row.b * 2)) + (row.c * 3)), row.a, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.b]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case406" {
   expect flatResult == [0, 1826, 4, 738, 121, 122, 124, 0, 1902, 5, 760, 127, 127, 129, 0, 2046, 7, 827, 138, 137, 139, 0, 2131, 8, 851, 142, 142, 143, 0, 2281, 10, 905, 153, 152, 151, 0, 2349, 11, 940, 159, 157, 158, 0, 2501, 13, 1000, 168, 167, 167, 0, 2878, 18, 1158, 191, 192, 194, 0, 2949, 19, 1180, 199, 197, 198, 0, 3260, 23, 1297, 216, 217, 218, 0, 3399, 25, 1360, 229, 227, 228, 0, 3473, 26, 1391, 234, 232, 232, 0, 3553, 27, 1416, 239, 237, 236, 0, 3706, 29, 1484, 245, 247, 249]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT a+b*2, a-b, a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 ORDER BY 1,3,4,2 */
 let result = from row in t1
-  order by [row.a + row.b * 2, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  order by [(row.a + (row.b * 2)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a - row.b]
-  select [row.a + row.b * 2, row.a - row.b, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), (row.a - row.b)]
+  select [(row.a + (row.b * 2)), (row.a - row.b), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-test "case407" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case407" {
   expect flatResult == [304, 4, 1529, 0, 317, 2, 1612, 0, 335, -1, 1680, 0, 351, -3, 1757, 0, 369, -3, 1826, 0, 385, -2, 1902, 0, 391, 1, 1985, 0, 416, -1, 2046, 0, 428, -1, 2131, 0, 439, 4, 2202, 0, 455, 2, 2281, 0, 475, 1, 2349, 0, 483, 3, 2432, 0, 502, 1, 2501, 0, 514, 4, 2579, 0, 529, 4, 2654, 0, 544, 1, 2728, 0, 560, 2, 2806, 0, 579, -3, 2878, 0, 595, 1, 2949, 0, 601, 1, 3039, 0, 617, -1, 3114, 0, 635, 2, 3175, 0, 652, -2, 3260, 0, 666, -3, 3331, 0, 685, 1, 3399, 0, 698, 2, 3473, 0, 711, 3, 3553, 0, 723, 3, 3629, 0, 743, -4, 3706, 0]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT e, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, (a+b+c+d+e)/5, d, d-e FROM t1 WHERE (c<=d-2 OR c>=d+2) OR d NOT BETWEEN 110 AND 150 OR (e>c OR e<d) ORDER BY 5,4,2,3,1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where ((((row.c <= row.d - 2 || row.c >= row.d + 2)) || (row.d < 110 || row.d > 150)) || ((row.e > row.c || row.e < row.d)))
-  order by [row.d - row.e, row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (row.a + row.b + row.c + row.d + row.e) / 5, row.e]
-  select [row.e, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (row.a + row.b + row.c + row.d + row.e) / 5, row.d, row.d - row.e]
-test "case408" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) || (row.d < 110 || row.d > 150)) || ((row.e > row.c || row.e < row.d)))
+  order by [(row.d - row.e), row.d, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.e]
+  select [row.e, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.d, (row.d - row.e)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case408" {
   expect flatResult == [144, 1430, 142, 140, -4, 189, 376, 187, 185, -4, 103, 1000, 102, 101, -2, 173, 1700, 172, 171, -2, 192, 382, 192, 190, -2, 209, 410, 207, 207, -2, 219, 432, 217, 217, -2, 109, 1050, 107, 108, -1, 117, 1180, 117, 116, -1, 157, 1580, 157, 156, -1, 197, 398, 197, 196, -1, 204, 402, 202, 203, -1, 227, 458, 227, 226, -1, 242, 486, 242, 241, -1, 132, 1300, 132, 133, 1, 135, 1390, 137, 136, 1, 177, 358, 177, 178, 1, 221, 440, 222, 222, 1, 237, 478, 237, 238, 1, 120, 1240, 122, 122, 2, 126, 1290, 127, 128, 2, 146, 1450, 147, 148, 2, 152, 1510, 152, 154, 2, 162, 1600, 162, 164, 2, 210, 426, 212, 212, 2, 246, 490, 247, 248, 2, 180, 364, 182, 183, 3, 230, 468, 232, 233, 3, 110, 1120, 112, 114, 4, 165, 1670, 167, 169, 4]
 }
+
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -224,25 +224,27 @@ let t1 = [
 ]
 
 /* SELECT a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, c, d FROM t1 WHERE (a>b-2 AND a<b+2) ORDER BY 4,5,2,1,3 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where ((row.a > row.b - 2 && row.a < row.b + 2))
+  where ((row.a > (row.b - 2) && row.a < (row.b + 2)))
   order by [row.c, row.d, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.c, row.d]
-test "case409" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.c, row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case409" {
   expect flatResult == [1680, 0, 1120, 113, 114, 1985, 0, 1300, 134, 133, 2046, 0, 1390, 137, 136, 2131, 0, 1430, 141, 140, 2349, 0, 1580, 155, 156, 2501, 0, 1670, 166, 169, 2728, 0, 364, 184, 183, 2949, 0, 398, 195, 196, 3039, 0, 402, 202, 203, 3114, 0, 410, 208, 207, 3399, 0, 458, 225, 226]
 }
+
---FILE---
@@ -1 +1,55 @@
-
+1680
+0
+1120
+113
+114
+1985
+0
+1300
+134
+133
+2046
+0
+1390
+137
+136
+2131
+0
+1430
+141
+140
+2349
+0
+1580
+155
+156
+2501
+0
+1670
+166
+169
+2728
+0
+364
+184
+183
+2949
+0
+398
+195
+196
+3039
+0
+402
+202
+203
+3114
+0
+410
+208
+207
+3399
+0
+458
+225
+226
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT c-d, abs(b-c), a+b*2 FROM t1 WHERE d>e AND a>b ORDER BY 1,2,3 */
 let result = from row in t1
   where (row.d > row.e && row.a > row.b)
-  order by [row.c - row.d, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a + row.b * 2]
-  select [row.c - row.d, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a + row.b * 2]
-test "case410" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.c - row.d), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a + (row.b * 2))]
+  select [(row.c - row.d), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a + (row.b * 2))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case410" {
   expect flatResult == [-4, 1, 455, -3, 1, 483, -3, 1, 502, -3, 1, 711, -2, 1, 529, -2, 1, 698, -1, 2, 439, 1, 3, 544, 1, 4, 391, 2, 3, 635]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT e, a+b*2+c*3 FROM t1 WHERE (e>a AND e<b) OR b>c OR (e>c OR e<d) ORDER BY 2,1 */
 let result = from row in t1
   where ((((row.e > row.a && row.e < row.b)) || row.b > row.c) || ((row.e > row.c || row.e < row.d)))
-  order by [row.a + row.b * 2 + row.c * 3, row.e]
-  select [row.e, row.a + row.b * 2 + row.c * 3]
-test "case411" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), row.e]
+  select [row.e, ((row.a + (row.b * 2)) + (row.c * 3))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case411" {
   expect flatResult == [103, 610, 109, 635, 110, 674, 117, 708, 120, 738, 126, 760, 132, 793, 135, 827, 144, 851, 146, 880, 152, 905, 157, 940, 162, 966, 165, 1000, 173, 1030, 177, 1057, 180, 1096, 189, 1121, 192, 1158, 197, 1180, 204, 1207, 209, 1241, 210, 1277, 219, 1297, 221, 1338, 227, 1360, 230, 1391, 237, 1416, 246, 1484]
 }
+
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT (a+b+c+d+e)/5 FROM t1 ORDER BY 1 */
 let result = from row in t1
-  order by (row.a + row.b + row.c + row.d + row.e) / 5
-  select (row.a + row.b + row.c + row.d + row.e) / 5
+  order by ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)
+  select ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)
 for x in result {
   print(x)
 }
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, a+b*2+c*3+d*4+e*5, a, b, a+b*2 FROM t1 WHERE b>c AND (e>a AND e<b) AND d NOT BETWEEN 110 AND 150 ORDER BY 5,1,2,3,4 */
 let result = from row in t1
   where ((row.b > row.c && ((row.e > row.a && row.e < row.b))) && (row.d < 110 || row.d > 150))
-  order by [row.a + row.b * 2, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.a, row.b]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.a, row.b, row.a + row.b * 2]
-test "case413" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.a + (row.b * 2)), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, row.b]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, row.b, (row.a + (row.b * 2))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case413" {
   expect flatResult == [1918, 2878, 191, 194, 579, 2476, 3706, 245, 249, 743]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT e, a+b*2+c*3+d*4, (a+b+c+d+e)/5 FROM t1 ORDER BY 2,3,1 */
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5, row.e]
-  select [row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5]
-test "case414" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.e]
+  select [row.e, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case414" {
   expect flatResult == [103, 1014, 102, 109, 1067, 107, 110, 1130, 112, 117, 1172, 117, 120, 1226, 122, 126, 1272, 127, 132, 1325, 132, 135, 1371, 137, 144, 1411, 142, 146, 1472, 147, 152, 1521, 152, 157, 1564, 157, 162, 1622, 162, 165, 1676, 167, 173, 1714, 172, 177, 1769, 177, 180, 1828, 182, 189, 1861, 187, 192, 1918, 192, 197, 1964, 197, 204, 2019, 202, 209, 2069, 207, 210, 2125, 212, 219, 2165, 217, 221, 2226, 222, 227, 2264, 227, 230, 2323, 232, 237, 2368, 237, 242, 2419, 242, 246, 2476, 247]
 }
+
---FILE---
@@ -224,23 +224,25 @@ let t1 = [
 ]
 
 /* SELECT (a+b+c+d+e)/5, d, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2+c*3+d*4, a, abs(a), a-b FROM t1 WHERE (a>b-2 AND a<b+2) AND EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) AND e+d BETWEEN a+b-10 AND c+130 ORDER BY 5,4,1,2,7,6,3 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where ((((row.a > row.b - 2 && row.a < row.b + 2)) && count(from x in t1
+  where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) && count(from x in t1
   where x.b < row.b
-  select x) > 0) && (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
-  order by [row.a, row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5, row.d, row.a - row.b, (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-  select [(row.a + row.b + row.c + row.d + row.e) / 5, row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a, (if row.a < 0 { -(row.a) } else { row.a }), row.a - row.b]
-test "case415" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x) > 0) && ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
+  order by [row.a, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.d, (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.d, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.a, (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case415" {
   expect flatResult == [112, 114, 1120, 1130, 111, 111, -1]
 }
+
---FILE---
@@ -224,29 +224,31 @@ let t1 = [
 ]
 
 /* SELECT c, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, b-c, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), a FROM t1 WHERE c BETWEEN b-2 AND d+2 ORDER BY 6,3,1,2,4,5 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (row.c >= row.b - 2 && row.c <= row.d + 2)
-  order by [row.a, row.b - row.c, row.c, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), count(from x in t1
+  where (row.c >= (row.b - 2) && row.c <= (row.d + 2))
+  order by [row.a, (row.b - row.c), row.c, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), count(from x in t1
   where x.b < row.b
   select x), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [row.c, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.b - row.c, count(from x in t1
+  select [row.c, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.b - row.c), count(from x in t1
   where x.b < row.b
   select x), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), row.a]
-test "case416" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case416" {
   expect flatResult == [102, 1000, -2, 0, 0, 104, 106, 1050, -1, 1, 0, 107, 113, 1120, -1, 2, 0, 111, 123, 1240, 1, 4, 0, 121, 134, 1300, -4, 6, 0, 131, 137, 1390, 2, 7, 0, 138, 141, 1430, 2, 8, 0, 142, 147, 1450, -2, 9, 0, 149, 150, 1510, 1, 10, 0, 153, 161, 1600, -1, 12, 0, 163, 166, 1670, 1, 13, 0, 168, 172, 1700, -2, 14, 0, 174, 176, 358, -1, 15, 0, 179, 184, 364, -3, 16, 0, 182, 187, 376, -1, 17, 0, 188, 202, 402, -2, 20, 0, 201, 208, 410, -2, 21, 0, 205, 214, 426, -3, 22, 0, 213, 224, 440, -1, 24, 0, 220, 231, 468, 1, 26, 0, 234, 235, 478, 1, 27, 0, 239, 247, 490, 2, 29, 0, 245]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT c-d, d-e, d, a+b*2+c*3 FROM t1 ORDER BY 3,2,4,1 */
 let result = from row in t1
-  order by [row.d, row.d - row.e, row.a + row.b * 2 + row.c * 3, row.c - row.d]
-  select [row.c - row.d, row.d - row.e, row.d, row.a + row.b * 2 + row.c * 3]
-test "case417" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.d, (row.d - row.e), ((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d)]
+  select [(row.c - row.d), (row.d - row.e), row.d, ((row.a + (row.b * 2)) + (row.c * 3))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case417" {
   expect flatResult == [1, -2, 101, 610, -2, -1, 108, 635, -1, 4, 114, 674, 3, -1, 116, 708, 1, 2, 122, 738, -3, 2, 128, 760, 1, 1, 133, 793, 1, 1, 136, 827, 1, -4, 140, 851, -1, 2, 148, 880, -4, 2, 154, 905, -1, -1, 156, 940, -3, 2, 164, 966, -3, 4, 169, 1000, 1, -2, 171, 1030, -2, 1, 178, 1057, 1, 3, 183, 1096, 2, -4, 185, 1121, 3, -2, 190, 1158, -1, -1, 196, 1180, -1, -1, 203, 1207, 1, -2, 207, 1241, 2, 2, 212, 1277, -2, -2, 217, 1297, 2, 1, 222, 1338, -1, -1, 226, 1360, -2, 3, 233, 1391, -3, 1, 238, 1416, 3, -1, 241, 1455, -1, 2, 248, 1484]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT abs(b-c) FROM t1 WHERE c BETWEEN b-2 AND d+2 AND (c<=d-2 OR c>=d+2) ORDER BY 1 */
 let result = from row in t1
-  where ((row.c >= row.b - 2 && row.c <= row.d + 2) && ((row.c <= row.d - 2 || row.c >= row.d + 2)))
-  order by (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
-  select (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
+  where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) && ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
+  order by (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
+  select (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
 for x in result {
   print(x)
 }
---FILE---
@@ -224,29 +224,31 @@ let t1 = [
 ]
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), d-e, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), c FROM t1 WHERE d>e OR a>b ORDER BY 4,3,2,1,5 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where (row.d > row.e || row.a > row.b)
   order by [count(from x in t1
   where x.b < row.b
-  select x), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.d - row.e, count(from x in t1
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.d - row.e), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), row.c]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.d - row.e, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), count(from x in t1
+  select x), (row.d - row.e), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), count(from x in t1
   where x.b < row.b
   select x), row.c]
-test "case419" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case419" {
   expect flatResult == [0, -2, 1000, 0, 102, 0, -1, 1050, 1, 106, 0, 4, 1120, 2, 113, 0, 2, 1240, 4, 123, 0, 2, 1290, 5, 125, 0, 1, 1300, 6, 134, 0, 1, 1390, 7, 137, 0, 2, 1450, 9, 147, 0, 2, 1510, 10, 150, 0, -1, 1580, 11, 155, 0, 2, 1600, 12, 161, 0, 4, 1670, 13, 166, 0, -2, 1700, 14, 172, 0, 1, 358, 15, 176, 0, 3, 364, 16, 184, 0, -4, 376, 17, 187, 0, -1, 398, 19, 195, 0, -1, 402, 20, 202, 0, 2, 426, 22, 214, 0, 1, 440, 24, 224, 0, -1, 458, 25, 225, 0, 3, 468, 26, 231, 0, 1, 478, 27, 235, 0, -1, 486, 28, 244, 0, 2, 490, 29, 247]
 }
+
---FILE---
@@ -224,23 +224,25 @@ let t1 = [
 ]
 
 /* SELECT (a+b+c+d+e)/5, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, abs(a), a+b*2 FROM t1 WHERE EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) OR c BETWEEN b-2 AND d+2 ORDER BY 2,4,3,1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where (count(from x in t1
   where x.b < row.b
-  select x) > 0 || (row.c >= row.b - 2 && row.c <= row.d + 2))
-  order by [(if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2, (if row.a < 0 { -(row.a) } else { row.a }), (row.a + row.b + row.c + row.d + row.e) / 5]
-  select [(row.a + row.b + row.c + row.d + row.e) / 5, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a < 0 { -(row.a) } else { row.a }), row.a + row.b * 2]
-test "case420" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x) > 0 || (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2)), (if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), (row.a + (row.b * 2))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case420" {
   expect flatResult == [177, 358, 179, 529, 182, 364, 182, 544, 187, 376, 188, 560, 192, 382, 191, 579, 197, 398, 199, 595, 202, 402, 201, 601, 207, 410, 205, 617, 212, 426, 213, 635, 217, 432, 216, 652, 222, 440, 220, 666, 227, 458, 229, 685, 232, 468, 234, 698, 237, 478, 239, 711, 242, 486, 243, 723, 247, 490, 245, 743, 102, 1000, 104, 304, 107, 1050, 107, 317, 112, 1120, 111, 335, 117, 1180, 115, 351, 122, 1240, 121, 369, 127, 1290, 127, 385, 132, 1300, 131, 391, 137, 1390, 138, 416, 142, 1430, 142, 428, 147, 1450, 149, 439, 152, 1510, 153, 455, 157, 1580, 159, 475, 162, 1600, 163, 483, 167, 1670, 168, 502, 172, 1700, 174, 514]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT a, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, b-c, a+b*2+c*3+d*4, c-d, d-e FROM t1 WHERE c>d OR e+d BETWEEN a+b-10 AND c+130 ORDER BY 7,3,6,5,2,1,4 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (row.c > row.d || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
-  order by [row.d - row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a, row.b - row.c]
-  select [row.a, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.b - row.c, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.c - row.d, row.d - row.e]
-test "case421" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (row.c > row.d || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
+  order by [(row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.c - row.d), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.a, (row.b - row.c)]
+  select [row.a, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.b - row.c), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.c - row.d), (row.d - row.e)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case421" {
   expect flatResult == [142, 1430, 222, 2, 1411, 1, -4, 188, 376, 333, -1, 1861, 2, -4, 205, 410, 222, -2, 2069, 1, -2, 191, 382, 222, 1, 1918, 3, -2, 104, 1000, 444, -2, 1014, 1, -2, 174, 1700, 444, -2, 1714, 1, -2, 115, 1180, 222, -1, 1172, 3, -1, 107, 1050, 333, -1, 1067, -2, -1, 243, 486, 444, -4, 2419, 3, -1, 138, 1390, 222, 2, 1371, 1, 1, 220, 440, 222, -1, 2226, 2, 1, 131, 1300, 333, -4, 1325, 1, 1, 127, 1290, 222, 4, 1272, -3, 2, 121, 1240, 222, 1, 1226, 1, 2, 213, 426, 333, -3, 2125, 2, 2, 182, 364, 333, -3, 1828, 1, 3, 111, 1120, 222, -1, 1130, -1, 4]
 }
+
---FILE---
@@ -119,4 +119,4 @@
 4
 call graph: main
 stack trace:
-  main:243
+  main:244
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT abs(a), c, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, d-e FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 AND (a>b-2 AND a<b+2) ORDER BY 1,3,2,4 */
 let result = from row in t1
-  where ((row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130) && ((row.a > row.b - 2 && row.a < row.b + 2)))
-  order by [(if row.a < 0 { -(row.a) } else { row.a }), (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.c, row.d - row.e]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), row.c, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.d - row.e]
-test "case422" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)) && ((row.a > (row.b - 2) && row.a < (row.b + 2))))
+  order by [(if row.a < 0 { -(row.a) } else { row.a }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.c, (row.d - row.e)]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), row.c, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.d - row.e)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case422" {
   expect flatResult == [111, 113, 111, 4]
 }
+
---FILE---
@@ -224,20 +224,22 @@ let t1 = [
 ]
 
 /* SELECT a+b*2+c*3, c-d, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2+c*3+d*4, (a+b+c+d+e)/5, a+b*2+c*3+d*4+e*5 FROM t1 ORDER BY 1,6,5,3,4,2 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (row.a + row.b + row.c + row.d + row.e) / 5, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.c - row.d]
-  select [row.a + row.b * 2 + row.c * 3, row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3 + row.d * 4, (row.a + row.b + row.c + row.d + row.e) / 5, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-test "case423" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.c - row.d)]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case423" {
   expect flatResult == [610, 1, 1000, 1014, 102, 1529, 635, -2, 1050, 1067, 107, 1612, 674, -1, 1120, 1130, 112, 1680, 708, 3, 1180, 1172, 117, 1757, 738, 1, 1240, 1226, 122, 1826, 760, -3, 1290, 1272, 127, 1902, 793, 1, 1300, 1325, 132, 1985, 827, 1, 1390, 1371, 137, 2046, 851, 1, 1430, 1411, 142, 2131, 880, -1, 1450, 1472, 147, 2202, 905, -4, 1510, 1521, 152, 2281, 940, -1, 1580, 1564, 157, 2349, 966, -3, 1600, 1622, 162, 2432, 1000, -3, 1670, 1676, 167, 2501, 1030, 1, 1700, 1714, 172, 2579, 1057, -2, 358, 1769, 177, 2654, 1096, 1, 364, 1828, 182, 2728, 1121, 2, 376, 1861, 187, 2806, 1158, 3, 382, 1918, 192, 2878, 1180, -1, 398, 1964, 197, 2949, 1207, -1, 402, 2019, 202, 3039, 1241, 1, 410, 2069, 207, 3114, 1277, 2, 426, 2125, 212, 3175, 1297, -2, 432, 2165, 217, 3260, 1338, 2, 440, 2226, 222, 3331, 1360, -1, 458, 2264, 227, 3399, 1391, -2, 468, 2323, 232, 3473, 1416, -3, 478, 2368, 237, 3553, 1455, 3, 486, 2419, 242, 3629, 1484, -1, 490, 2476, 247, 3706]
 }
+
---FILE---
@@ -224,12 +224,13 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END FROM t1 WHERE (e>c OR e<d) OR e+d BETWEEN a+b-10 AND c+130 ORDER BY 1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (((row.e > row.c || row.e < row.d)) || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
-  order by (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })
-  select (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })
+  where (((row.e > row.c || row.e < row.d)) || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
+  order by (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })
+  select (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })
 for x in result {
   print(x)
 }
---FILE---
@@ -28,4 +28,4 @@
 1700
 call graph: main
 stack trace:
-  main:238
+  main:239
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT b, a, a+b*2+c*3+d*4 FROM t1 ORDER BY 3,1,2 */
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3 + row.d * 4, row.b, row.a]
-  select [row.b, row.a, row.a + row.b * 2 + row.c * 3 + row.d * 4]
-test "case425" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b, row.a]
+  select [row.b, row.a, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case425" {
   expect flatResult == [100, 104, 1014, 105, 107, 1067, 112, 111, 1130, 118, 115, 1172, 124, 121, 1226, 129, 127, 1272, 130, 131, 1325, 139, 138, 1371, 143, 142, 1411, 145, 149, 1472, 151, 153, 1521, 158, 159, 1564, 160, 163, 1622, 167, 168, 1676, 170, 174, 1714, 175, 179, 1769, 181, 182, 1828, 186, 188, 1861, 194, 191, 1918, 198, 199, 1964, 200, 201, 2019, 206, 205, 2069, 211, 213, 2125, 218, 216, 2165, 223, 220, 2226, 228, 229, 2264, 232, 234, 2323, 236, 239, 2368, 240, 243, 2419, 249, 245, 2476]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT (a+b+c+d+e)/5, e, b FROM t1 WHERE d>e AND (a>b-2 AND a<b+2) AND d NOT BETWEEN 110 AND 150 ORDER BY 1,3,2 */
 let result = from row in t1
-  where ((row.d > row.e && ((row.a > row.b - 2 && row.a < row.b + 2))) && (row.d < 110 || row.d > 150))
-  order by [(row.a + row.b + row.c + row.d + row.e) / 5, row.b, row.e]
-  select [(row.a + row.b + row.c + row.d + row.e) / 5, row.e, row.b]
-test "case426" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((row.d > row.e && ((row.a > (row.b - 2) && row.a < (row.b + 2)))) && (row.d < 110 || row.d > 150))
+  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.b, row.e]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.e, row.b]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case426" {
   expect flatResult == [167, 165, 167, 182, 180, 181]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT abs(a), a+b*2+c*3, (a+b+c+d+e)/5, b-c FROM t1 WHERE (a>b-2 AND a<b+2) OR e+d BETWEEN a+b-10 AND c+130 ORDER BY 1,3,2,4 */
 let result = from row in t1
-  where (((row.a > row.b - 2 && row.a < row.b + 2)) || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
-  order by [(if row.a < 0 { -(row.a) } else { row.a }), (row.a + row.b + row.c + row.d + row.e) / 5, row.a + row.b * 2 + row.c * 3, row.b - row.c]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), row.a + row.b * 2 + row.c * 3, (row.a + row.b + row.c + row.d + row.e) / 5, row.b - row.c]
-test "case427" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (((row.a > (row.b - 2) && row.a < (row.b + 2))) || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
+  order by [(if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b * 2)) + (row.c * 3)), (row.b - row.c)]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), ((row.a + (row.b * 2)) + (row.c * 3)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.b - row.c)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case427" {
   expect flatResult == [104, 610, 102, -2, 107, 635, 107, -1, 111, 674, 112, -1, 115, 708, 117, -1, 121, 738, 122, 1, 127, 760, 127, 4, 131, 793, 132, -4, 138, 827, 137, 2, 142, 851, 142, 2, 159, 940, 157, 3, 168, 1000, 167, 1, 182, 1096, 182, -3, 199, 1180, 197, 3, 201, 1207, 202, -2, 205, 1241, 207, -2, 229, 1360, 227, 3]
 }
+
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT a-b FROM t1 ORDER BY 1 */
 let result = from row in t1
-  order by row.a - row.b
-  select row.a - row.b
+  order by (row.a - row.b)
+  select (row.a - row.b)
 for x in result {
   print(x)
 }
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT a-b, d-e, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE c BETWEEN b-2 AND d+2 ORDER BY 2,3,1 */
 let result = from row in t1
-  where (row.c >= row.b - 2 && row.c <= row.d + 2)
-  order by [row.d - row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a - row.b]
-  select [row.a - row.b, row.d - row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case429" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (row.c >= (row.b - 2) && row.c <= (row.d + 2))
+  order by [(row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a - row.b)]
+  select [(row.a - row.b), (row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case429" {
   expect flatResult == [-1, -4, 222, 2, -4, 333, -1, -2, 222, 4, -2, 444, 4, -2, 444, 1, -1, 333, 2, -1, 333, -3, 1, 222, -1, 1, 222, 1, 1, 333, 3, 1, 444, 4, 1, 444, -4, 2, 111, -3, 2, 222, 2, 2, 333, 2, 2, 333, 3, 2, 444, 4, 2, 444, 1, 3, 333, 2, 3, 333, -1, 4, 222, 1, 4, 333]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4, abs(b-c), (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 ORDER BY 2,4,3,1 */
 let result = from row in t1
-  order by [(if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), count(from x in t1
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
   where x.b < row.b
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), count(from x in t1
+  select x), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
   where x.b < row.b
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case431" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case431" {
   expect flatResult == [1130, 1, 2, 222, 1172, 1, 3, 222, 1226, 1, 4, 222, 1918, 1, 18, 222, 2226, 1, 24, 222, 1067, 1, 1, 333, 1521, 1, 10, 333, 1676, 1, 13, 333, 1861, 1, 17, 333, 2323, 1, 26, 333, 1622, 1, 12, 444, 1769, 1, 15, 444, 2368, 1, 27, 444, 2476, 2, 29, 111, 1371, 2, 7, 222, 1411, 2, 8, 222, 2069, 2, 21, 222, 2019, 2, 20, 333, 1014, 2, 0, 444, 1472, 2, 9, 444, 1714, 2, 14, 444, 2165, 3, 23, 222, 1564, 3, 11, 333, 1828, 3, 16, 333, 1964, 3, 19, 333, 2125, 3, 22, 333, 2264, 3, 25, 333, 1272, 4, 5, 222, 1325, 4, 6, 333, 2419, 4, 28, 444]
 }
+
---FILE---
@@ -225,7 +225,7 @@ let t1 = [
 
 /* SELECT abs(a) FROM t1 WHERE (e>c OR e<d) OR (c<=d-2 OR c>=d+2) ORDER BY 1 */
 let result = from row in t1
-  where (((row.e > row.c || row.e < row.d)) || ((row.c <= row.d - 2 || row.c >= row.d + 2)))
+  where (((row.e > row.c || row.e < row.d)) || ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
   order by (if row.a < 0 { -(row.a) } else { row.a })
   select (if row.a < 0 { -(row.a) } else { row.a })
 for x in result {
---FILE---
@@ -224,24 +224,26 @@ let t1 = [
 ]
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2 FROM t1 ORDER BY 1,3,4,2 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   order by [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2]
-test "case433" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case433" {
   expect flatResult == [0, 444, 358, 529, 0, 333, 364, 544, 0, 333, 376, 560, 0, 222, 382, 579, 0, 333, 398, 595, 0, 333, 402, 601, 0, 222, 410, 617, 0, 333, 426, 635, 0, 222, 432, 652, 0, 222, 440, 666, 0, 333, 458, 685, 0, 333, 468, 698, 0, 444, 478, 711, 0, 444, 486, 723, 0, 111, 490, 743, 0, 444, 1000, 304, 0, 333, 1050, 317, 0, 222, 1120, 335, 0, 222, 1180, 351, 0, 222, 1240, 369, 0, 222, 1290, 385, 0, 333, 1300, 391, 0, 222, 1390, 416, 0, 222, 1430, 428, 0, 444, 1450, 439, 0, 333, 1510, 455, 0, 333, 1580, 475, 0, 444, 1600, 483, 0, 333, 1670, 502, 0, 444, 1700, 514]
 }
+
---FILE---
@@ -226,21 +226,22 @@ let t1 = [
 /* SELECT c-d, a+b*2+c*3+d*4+e*5, b, (a+b+c+d+e)/5, a, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE d>e ORDER BY 4,5,6,1,3,2 */
 let result = from row in t1
   where row.d > row.e
-  order by [(row.a + row.b + row.c + row.d + row.e) / 5, row.a, count(from x in t1
+  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.a, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.c - row.d, row.b, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.b, (row.a + row.b + row.c + row.d + row.e) / 5, row.a, count(from x in t1
+  select x), (row.c - row.d), row.b, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [(row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.b, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.a, count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-test "case434" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case434" {
   expect flatResult == [-1, 1680, 112, 112, 111, 0, 1, 1826, 124, 122, 121, 0, -3, 1902, 129, 127, 127, 0, 1, 1985, 130, 132, 131, 0, 1, 2046, 139, 137, 138, 0, -1, 2202, 145, 147, 149, 0, -4, 2281, 151, 152, 153, 0, -3, 2432, 160, 162, 163, 0, -3, 2501, 167, 167, 168, 0, -2, 2654, 175, 177, 179, 0, 1, 2728, 181, 182, 182, 0, 2, 3175, 211, 212, 213, 0, 2, 3331, 223, 222, 220, 0, -2, 3473, 232, 232, 234, 0, -3, 3553, 236, 237, 239, 0, -1, 3706, 249, 247, 245, 0]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5, d-e, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), abs(b-c), c-d FROM t1 ORDER BY 2,1,3,4,5 */
 let result = from row in t1
-  order by [row.d - row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  order by [(row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.c - row.d]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.d - row.e, count(from x in t1
+  select x), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.c - row.d)]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.c - row.d]
-test "case435" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case435" {
   expect flatResult == [2131, -4, 0, 2, 1, 2806, -4, 0, 1, 2, 1529, -2, 0, 2, 1, 2579, -2, 0, 2, 1, 2878, -2, 0, 1, 3, 3114, -2, 0, 2, 1, 3260, -2, 0, 3, -2, 1612, -1, 0, 1, -2, 1757, -1, 0, 1, 3, 2349, -1, 0, 3, -1, 2949, -1, 0, 3, -1, 3039, -1, 0, 2, -1, 3399, -1, 0, 3, -1, 3629, -1, 0, 4, 3, 1985, 1, 0, 4, 1, 2046, 1, 0, 2, 1, 2654, 1, 0, 1, -2, 3331, 1, 0, 1, 2, 3553, 1, 0, 1, -3, 1826, 2, 0, 1, 1, 1902, 2, 0, 4, -3, 2202, 2, 0, 2, -1, 2281, 2, 0, 1, -4, 2432, 2, 0, 1, -3, 3175, 2, 0, 3, 2, 3706, 2, 0, 2, -1, 2728, 3, 0, 3, 1, 3473, 3, 0, 1, -2, 1680, 4, 0, 1, -1, 2501, 4, 0, 1, -3]
 }
+
---FILE---
@@ -224,23 +224,25 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, c-d, e, abs(a), d FROM t1 WHERE EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) AND (e>a AND e<b) ORDER BY 6,1,5,2,4,7,3 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where (count(from x in t1
   where x.b < row.b
   select x) > 0 && ((row.e > row.a && row.e < row.b)))
-  order by [(if row.a < 0 { -(row.a) } else { row.a }), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.e, row.a, row.c - row.d, row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.c - row.d, row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.d]
-test "case436" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if row.a < 0 { -(row.a) } else { row.a }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, row.a, (row.c - row.d), row.d, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.a, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.c - row.d), row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case436" {
   expect flatResult == [222, 115, 1180, 3, 117, 115, 116, 222, 191, 382, 3, 192, 191, 190, 222, 220, 440, 2, 221, 220, 222, 111, 245, 490, -1, 246, 245, 248]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT b, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, d FROM t1 ORDER BY 3,2,1 */
 let result = from row in t1
-  order by [row.d, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.b]
-  select [row.b, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.d]
-test "case437" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.d, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.b]
+  select [row.b, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case437" {
   expect flatResult == [100, 444, 101, 105, 333, 108, 112, 222, 114, 118, 222, 116, 124, 222, 122, 129, 222, 128, 130, 333, 133, 139, 222, 136, 143, 222, 140, 145, 444, 148, 151, 333, 154, 158, 333, 156, 160, 444, 164, 167, 333, 169, 170, 444, 171, 175, 444, 178, 181, 333, 183, 186, 333, 185, 194, 222, 190, 198, 333, 196, 200, 333, 203, 206, 222, 207, 211, 333, 212, 218, 222, 217, 223, 222, 222, 228, 333, 226, 232, 333, 233, 236, 444, 238, 240, 444, 241, 249, 111, 248]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT c-d, a-b, a+b*2+c*3+d*4, a+b*2+c*3+d*4+e*5, (a+b+c+d+e)/5 FROM t1 ORDER BY 3,2,4,5,1 */
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a - row.b, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (row.a + row.b + row.c + row.d + row.e) / 5, row.c - row.d]
-  select [row.c - row.d, row.a - row.b, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (row.a + row.b + row.c + row.d + row.e) / 5]
-test "case438" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.a - row.b), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.c - row.d)]
+  select [(row.c - row.d), (row.a - row.b), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case438" {
   expect flatResult == [1, 4, 1014, 1529, 102, -2, 2, 1067, 1612, 107, -1, -1, 1130, 1680, 112, 3, -3, 1172, 1757, 117, 1, -3, 1226, 1826, 122, -3, -2, 1272, 1902, 127, 1, 1, 1325, 1985, 132, 1, -1, 1371, 2046, 137, 1, -1, 1411, 2131, 142, -1, 4, 1472, 2202, 147, -4, 2, 1521, 2281, 152, -1, 1, 1564, 2349, 157, -3, 3, 1622, 2432, 162, -3, 1, 1676, 2501, 167, 1, 4, 1714, 2579, 172, -2, 4, 1769, 2654, 177, 1, 1, 1828, 2728, 182, 2, 2, 1861, 2806, 187, 3, -3, 1918, 2878, 192, -1, 1, 1964, 2949, 197, -1, 1, 2019, 3039, 202, 1, -1, 2069, 3114, 207, 2, 2, 2125, 3175, 212, -2, -2, 2165, 3260, 217, 2, -3, 2226, 3331, 222, -1, 1, 2264, 3399, 227, -2, 2, 2323, 3473, 232, -3, 3, 2368, 3553, 237, 3, 3, 2419, 3629, 242, -1, -4, 2476, 3706, 247]
 }
+
---FILE---
@@ -230,19 +230,20 @@ let result = from row in t1
   select x) > 0) || ((row.e > row.a && row.e < row.b)))
   order by [count(from x in t1
   where x.b < row.b
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.c - row.d]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), count(from x in t1
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.c - row.d)]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
   where x.b < row.b
-  select x), row.c - row.d]
-test "case439" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case439" {
   expect flatResult == [444, 0, 1, 333, 1, -2, 222, 2, -1, 222, 3, 3, 222, 4, 1, 222, 5, -3, 333, 6, 1, 222, 7, 1, 222, 8, 1, 444, 9, -1, 333, 10, -4, 333, 11, -1, 444, 12, -3, 333, 13, -3, 444, 14, 1, 444, 15, -2, 333, 16, 1, 333, 17, 2, 222, 18, 3, 333, 19, -1, 333, 20, -1, 222, 21, 1, 333, 22, 2, 222, 23, -2, 222, 24, 2, 333, 25, -1, 333, 26, -2, 444, 27, -3, 444, 28, 3, 111, 29, -1]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), e FROM t1 ORDER BY 3,1,2 */
 let result = from row in t1
-  order by [row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  order by [row.e, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), row.e]
-test "case440" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case440" {
   expect flatResult == [1529, 0, 103, 1612, 0, 109, 1680, 0, 110, 1757, 0, 117, 1826, 0, 120, 1902, 0, 126, 1985, 0, 132, 2046, 0, 135, 2131, 0, 144, 2202, 0, 146, 2281, 0, 152, 2349, 0, 157, 2432, 0, 162, 2501, 0, 165, 2579, 0, 173, 2654, 0, 177, 2728, 0, 180, 2806, 0, 189, 2878, 0, 192, 2949, 0, 197, 3039, 0, 204, 3114, 0, 209, 3175, 0, 210, 3260, 0, 219, 3331, 0, 221, 3399, 0, 227, 3473, 0, 230, 3553, 0, 237, 3629, 0, 242, 3706, 0, 246]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT c-d, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, c, a+b*2+c*3, d-e, a+b*2+c*3+d*4+e*5 FROM t1 ORDER BY 3,4,6,5,1,2 */
 let result = from row in t1
-  order by [row.c, row.a + row.b * 2 + row.c * 3, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.d - row.e, row.c - row.d, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-  select [row.c - row.d, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.c, row.a + row.b * 2 + row.c * 3, row.d - row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-test "case441" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.c, ((row.a + (row.b * 2)) + (row.c * 3)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), (row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+  select [(row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.c, ((row.a + (row.b * 2)) + (row.c * 3)), (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case441" {
   expect flatResult == [1, 555, 102, 610, -2, 1529, -2, 333, 106, 635, -1, 1612, -1, 111, 113, 674, 4, 1680, 3, 333, 119, 708, -1, 1757, 1, 333, 123, 738, 2, 1826, -3, 333, 125, 760, 2, 1902, 1, 444, 134, 793, 1, 1985, 1, 111, 137, 827, 1, 2046, 1, 111, 141, 851, -4, 2131, -1, 555, 147, 880, 2, 2202, -4, 333, 150, 905, 2, 2281, -1, 555, 155, 940, -1, 2349, -3, 333, 161, 966, 2, 2432, -3, 333, 166, 1000, 4, 2501, 1, 555, 172, 1030, -2, 2579, -2, 555, 176, 1057, 1, 2654, 1, 333, 184, 1096, 3, 2728, 2, 444, 187, 1121, -4, 2806, 3, 444, 193, 1158, -2, 2878, -1, 555, 195, 1180, -1, 2949, -1, 222, 202, 1207, -1, 3039, 1, 111, 208, 1241, -2, 3114, 2, 222, 214, 1277, 2, 3175, -2, 333, 215, 1297, -2, 3260, 2, 444, 224, 1338, 1, 3331, -1, 555, 225, 1360, -1, 3399, -2, 555, 231, 1391, 3, 3473, -3, 555, 235, 1416, 1, 3553, 3, 222, 244, 1455, -1, 3629, -1, 444, 247, 1484, 2, 3706]
 }
+
---FILE---
@@ -228,17 +228,18 @@ let result = from row in t1
   where count(from x in t1
   where x.b < row.b
   select x) > 0
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.c, row.a - row.b, row.a + row.b * 2 + row.c * 3, row.a, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.a + row.b * 2]
-  select [row.a + row.b * 2, row.a - row.b, row.c, row.a, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.a + row.b * 2 + row.c * 3]
-test "case442" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.c, (row.a - row.b), ((row.a + (row.b * 2)) + (row.c * 3)), row.a, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b * 2))]
+  select [(row.a + (row.b * 2)), (row.a - row.b), row.c, row.a, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), ((row.a + (row.b * 2)) + (row.c * 3))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case442" {
   expect flatResult == [335, -1, 113, 111, 111, 1680, 674, 416, -1, 137, 138, 111, 2046, 827, 428, -1, 141, 142, 111, 2131, 851, 617, -1, 208, 205, 111, 3114, 1241, 601, 1, 202, 201, 222, 3039, 1207, 635, 2, 214, 213, 222, 3175, 1277, 723, 3, 244, 243, 222, 3629, 1455, 317, 2, 106, 107, 333, 1612, 635, 351, -3, 119, 115, 333, 1757, 708, 369, -3, 123, 121, 333, 1826, 738, 385, -2, 125, 127, 333, 1902, 760, 455, 2, 150, 153, 333, 2281, 905, 483, 3, 161, 163, 333, 2432, 966, 502, 1, 166, 168, 333, 2501, 1000, 544, 1, 184, 182, 333, 2728, 1096, 652, -2, 215, 216, 333, 3260, 1297, 391, 1, 134, 131, 444, 1985, 793, 560, 2, 187, 188, 444, 2806, 1121, 579, -3, 193, 191, 444, 2878, 1158, 666, -3, 224, 220, 444, 3331, 1338, 743, -4, 247, 245, 444, 3706, 1484, 439, 4, 147, 149, 555, 2202, 880, 475, 1, 155, 159, 555, 2349, 940, 514, 4, 172, 174, 555, 2579, 1030, 529, 4, 176, 179, 555, 2654, 1057, 595, 1, 195, 199, 555, 2949, 1180, 685, 1, 225, 229, 555, 3399, 1360, 698, 2, 231, 234, 555, 3473, 1391, 711, 3, 235, 239, 555, 3553, 1416]
 }
+
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT abs(b-c) FROM t1 ORDER BY 1 */
 let result = from row in t1
-  order by (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
-  select (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
+  order by (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
+  select (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
 for x in result {
   print(x)
 }
---FILE---
@@ -227,19 +227,20 @@ let t1 = [
 let result = from row in t1
   order by [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.b - row.c, row.b, row.e, row.c, (if row.a < 0 { -(row.a) } else { row.a })]
+  select x), (row.b - row.c), row.b, row.e, row.c, (if row.a < 0 { -(row.a) } else { row.a })]
   select [row.b, row.c, (if row.a < 0 { -(row.a) } else { row.a }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.b - row.c, row.e]
-test "case444" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.b - row.c), row.e]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case444" {
   expect flatResult == [130, 134, 131, 0, -4, 132, 240, 244, 243, 0, -4, 242, 181, 184, 182, 0, -3, 180, 211, 214, 213, 0, -3, 210, 100, 102, 104, 0, -2, 103, 145, 147, 149, 0, -2, 146, 170, 172, 174, 0, -2, 173, 200, 202, 201, 0, -2, 204, 206, 208, 205, 0, -2, 209, 105, 106, 107, 0, -1, 109, 112, 113, 111, 0, -1, 110, 118, 119, 115, 0, -1, 117, 160, 161, 163, 0, -1, 162, 175, 176, 179, 0, -1, 177, 186, 187, 188, 0, -1, 189, 223, 224, 220, 0, -1, 221, 124, 123, 121, 0, 1, 120, 151, 150, 153, 0, 1, 152, 167, 166, 168, 0, 1, 165, 194, 193, 191, 0, 1, 192, 232, 231, 234, 0, 1, 230, 236, 235, 239, 0, 1, 237, 139, 137, 138, 0, 2, 135, 143, 141, 142, 0, 2, 144, 249, 247, 245, 0, 2, 246, 158, 155, 159, 0, 3, 157, 198, 195, 199, 0, 3, 197, 218, 215, 216, 0, 3, 219, 228, 225, 229, 0, 3, 227, 129, 125, 127, 0, 4, 126]
 }
+
---FILE---
@@ -224,25 +224,27 @@ let t1 = [
 ]
 
 /* SELECT c, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), d-e, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, b FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 ORDER BY 1,4,3,5,2 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)
-  order by [row.c, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.d - row.e, row.b, count(from x in t1
+  where ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))
+  order by [row.c, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.d - row.e), row.b, count(from x in t1
   where x.b < row.b
   select x)]
   select [row.c, count(from x in t1
   where x.b < row.b
-  select x), row.d - row.e, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.b]
-test "case445" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.d - row.e), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.b]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case445" {
   expect flatResult == [102, 0, -2, 1000, 100, 106, 1, -1, 1050, 105, 113, 2, 4, 1120, 112, 119, 3, -1, 1180, 118, 123, 4, 2, 1240, 124, 125, 5, 2, 1290, 129]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT a, c FROM t1 WHERE d>e OR b>c OR e+d BETWEEN a+b-10 AND c+130 ORDER BY 1,2 */
 let result = from row in t1
-  where ((row.d > row.e || row.b > row.c) || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
+  where ((row.d > row.e || row.b > row.c) || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
   order by [row.a, row.c]
   select [row.a, row.c]
-test "case446" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case446" {
   expect flatResult == [104, 102, 107, 106, 111, 113, 115, 119, 121, 123, 127, 125, 131, 134, 138, 137, 142, 141, 149, 147, 153, 150, 159, 155, 163, 161, 168, 166, 179, 176, 182, 184, 191, 193, 199, 195, 213, 214, 216, 215, 220, 224, 229, 225, 234, 231, 239, 235, 245, 247]
 }
+
---FILE---
@@ -224,24 +224,26 @@ let t1 = [
 ]
 
 /* SELECT a+b*2+c*3+d*4, c-d, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2, b, b-c, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 ORDER BY 5,2,4,1,6,3,7 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  order by [row.b, row.c - row.d, row.a + row.b * 2, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.b - row.c, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), count(from x in t1
+  order by [row.b, (row.c - row.d), (row.a + (row.b * 2)), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.b - row.c), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4, row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2, row.b, row.b - row.c, count(from x in t1
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2)), row.b, (row.b - row.c), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-test "case447" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case447" {
   expect flatResult == [1014, 1, 1000, 304, 100, -2, 0, 1067, -2, 1050, 317, 105, -1, 0, 1130, -1, 1120, 335, 112, -1, 0, 1172, 3, 1180, 351, 118, -1, 0, 1226, 1, 1240, 369, 124, 1, 0, 1272, -3, 1290, 385, 129, 4, 0, 1325, 1, 1300, 391, 130, -4, 0, 1371, 1, 1390, 416, 139, 2, 0, 1411, 1, 1430, 428, 143, 2, 0, 1472, -1, 1450, 439, 145, -2, 0, 1521, -4, 1510, 455, 151, 1, 0, 1564, -1, 1580, 475, 158, 3, 0, 1622, -3, 1600, 483, 160, -1, 0, 1676, -3, 1670, 502, 167, 1, 0, 1714, 1, 1700, 514, 170, -2, 0, 1769, -2, 358, 529, 175, -1, 0, 1828, 1, 364, 544, 181, -3, 0, 1861, 2, 376, 560, 186, -1, 0, 1918, 3, 382, 579, 194, 1, 0, 1964, -1, 398, 595, 198, 3, 0, 2019, -1, 402, 601, 200, -2, 0, 2069, 1, 410, 617, 206, -2, 0, 2125, 2, 426, 635, 211, -3, 0, 2165, -2, 432, 652, 218, 3, 0, 2226, 2, 440, 666, 223, -1, 0, 2264, -1, 458, 685, 228, 3, 0, 2323, -2, 468, 698, 232, 1, 0, 2368, -3, 478, 711, 236, 1, 0, 2419, 3, 486, 723, 240, -4, 0, 2476, -1, 490, 743, 249, 2, 0]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a, b, abs(a), a+b*2, c-d FROM t1 WHERE b>c ORDER BY 1,6,5,3,4,2 */
 let result = from row in t1
   where row.b > row.c
-  order by [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.c - row.d, row.a + row.b * 2, row.b, (if row.a < 0 { -(row.a) } else { row.a }), row.a]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a, row.b, (if row.a < 0 { -(row.a) } else { row.a }), row.a + row.b * 2, row.c - row.d]
-test "case448" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.c - row.d), (row.a + (row.b * 2)), row.b, (if row.a < 0 { -(row.a) } else { row.a }), row.a]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.a, row.b, (if row.a < 0 { -(row.a) } else { row.a }), (row.a + (row.b * 2)), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case448" {
   expect flatResult == [111, 245, 249, 245, 743, -1, 222, 127, 129, 127, 385, -3, 222, 216, 218, 216, 652, -2, 222, 121, 124, 121, 369, 1, 222, 138, 139, 138, 416, 1, 222, 142, 143, 142, 428, 1, 222, 191, 194, 191, 579, 3, 333, 153, 151, 153, 455, -4, 333, 168, 167, 168, 502, -3, 333, 234, 232, 234, 698, -2, 333, 159, 158, 159, 475, -1, 333, 199, 198, 199, 595, -1, 333, 229, 228, 229, 685, -1, 444, 239, 236, 239, 711, -3]
 }
+
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4 FROM t1 ORDER BY 1 */
 let result = from row in t1
-  order by row.a + row.b * 2 + row.c * 3 + row.d * 4
-  select row.a + row.b * 2 + row.c * 3 + row.d * 4
+  order by (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))
+  select (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))
 for x in result {
   print(x)
 }
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a+b*2+c*3+d*4, e, a+b*2, a+b*2+c*3, d, (a+b+c+d+e)/5 FROM t1 ORDER BY 2,1,5,3,6,4,7 */
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3, row.e, row.d, row.a + row.b * 2, (row.a + row.b + row.c + row.d + row.e) / 5]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.e, row.a + row.b * 2, row.a + row.b * 2 + row.c * 3, row.d, (row.a + row.b + row.c + row.d + row.e) / 5]
-test "case450" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), row.e, row.d, (row.a + (row.b * 2)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.e, (row.a + (row.b * 2)), ((row.a + (row.b * 2)) + (row.c * 3)), row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case450" {
   expect flatResult == [444, 1014, 103, 304, 610, 101, 102, 333, 1067, 109, 317, 635, 108, 107, 222, 1130, 110, 335, 674, 114, 112, 222, 1172, 117, 351, 708, 116, 117, 222, 1226, 120, 369, 738, 122, 122, 222, 1272, 126, 385, 760, 128, 127, 333, 1325, 132, 391, 793, 133, 132, 222, 1371, 135, 416, 827, 136, 137, 222, 1411, 144, 428, 851, 140, 142, 444, 1472, 146, 439, 880, 148, 147, 333, 1521, 152, 455, 905, 154, 152, 333, 1564, 157, 475, 940, 156, 157, 444, 1622, 162, 483, 966, 164, 162, 333, 1676, 165, 502, 1000, 169, 167, 444, 1714, 173, 514, 1030, 171, 172, 444, 1769, 177, 529, 1057, 178, 177, 333, 1828, 180, 544, 1096, 183, 182, 333, 1861, 189, 560, 1121, 185, 187, 222, 1918, 192, 579, 1158, 190, 192, 333, 1964, 197, 595, 1180, 196, 197, 333, 2019, 204, 601, 1207, 203, 202, 222, 2069, 209, 617, 1241, 207, 207, 333, 2125, 210, 635, 1277, 212, 212, 222, 2165, 219, 652, 1297, 217, 217, 222, 2226, 221, 666, 1338, 222, 222, 333, 2264, 227, 685, 1360, 226, 227, 333, 2323, 230, 698, 1391, 233, 232, 444, 2368, 237, 711, 1416, 238, 237, 444, 2419, 242, 723, 1455, 241, 242, 111, 2476, 246, 743, 1484, 248, 247]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT d-e, c-d, a FROM t1 WHERE b>c AND (e>a AND e<b) AND c>d ORDER BY 1,2,3 */
 let result = from row in t1
   where ((row.b > row.c && ((row.e > row.a && row.e < row.b))) && row.c > row.d)
-  order by [row.d - row.e, row.c - row.d, row.a]
-  select [row.d - row.e, row.c - row.d, row.a]
-test "case451" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.d - row.e), (row.c - row.d), row.a]
+  select [(row.d - row.e), (row.c - row.d), row.a]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case451" {
   expect flatResult == [-2, 3, 191]
 }
+
---FILE---
@@ -225,26 +225,27 @@ let t1 = [
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), a+b*2, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), b-c, a, abs(a) FROM t1 WHERE (a>b-2 AND a<b+2) OR (c<=d-2 OR c>=d+2) OR d>e ORDER BY 3,5,6,2,1,7,4 */
 let result = from row in t1
-  where ((((row.a > row.b - 2 && row.a < row.b + 2)) || ((row.c <= row.d - 2 || row.c >= row.d + 2))) || row.d > row.e)
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.b - row.c, row.a, row.a + row.b * 2, count(from x in t1
+  where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) || ((row.c <= (row.d - 2) || row.c >= (row.d + 2)))) || row.d > row.e)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), row.a, (row.a + (row.b * 2)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), (if row.a < 0 { -(row.a) } else { row.a }), count(from x in t1
   where x.b < row.b
   select x)]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
+  select x), (row.a + (row.b * 2)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
   where x.b < row.b
-  select x), row.b - row.c, row.a, (if row.a < 0 { -(row.a) } else { row.a })]
-test "case452" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.b - row.c), row.a, (if row.a < 0 { -(row.a) } else { row.a })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case452" {
   expect flatResult == [0, 617, 111, 21, -2, 205, 205, 0, 335, 111, 2, -1, 111, 111, 0, 416, 111, 7, 2, 138, 138, 0, 428, 111, 8, 2, 142, 142, 0, 723, 222, 28, -4, 243, 243, 0, 635, 222, 22, -3, 213, 213, 0, 601, 222, 20, -2, 201, 201, 0, 544, 333, 16, -3, 182, 182, 0, 317, 333, 1, -1, 107, 107, 0, 351, 333, 3, -1, 115, 115, 0, 483, 333, 12, -1, 163, 163, 0, 369, 333, 4, 1, 121, 121, 0, 455, 333, 10, 1, 153, 153, 0, 502, 333, 13, 1, 168, 168, 0, 652, 333, 23, 3, 216, 216, 0, 385, 333, 5, 4, 127, 127, 0, 391, 444, 6, -4, 131, 131, 0, 560, 444, 17, -1, 188, 188, 0, 666, 444, 24, -1, 220, 220, 0, 579, 444, 18, 1, 191, 191, 0, 743, 444, 29, 2, 245, 245, 0, 439, 555, 9, -2, 149, 149, 0, 529, 555, 15, -1, 179, 179, 0, 698, 555, 26, 1, 234, 234, 0, 711, 555, 27, 1, 239, 239, 0, 475, 555, 11, 3, 159, 159, 0, 595, 555, 19, 3, 199, 199, 0, 685, 555, 25, 3, 229, 229]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, e, (a+b+c+d+e)/5, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END FROM t1 WHERE (a>b-2 AND a<b+2) OR d NOT BETWEEN 110 AND 150 OR d>e ORDER BY 1,4,2,3 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where ((((row.a > row.b - 2 && row.a < row.b + 2)) || (row.d < 110 || row.d > 150)) || row.d > row.e)
-  order by [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.e, (row.a + row.b + row.c + row.d + row.e) / 5]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.e, (row.a + row.b + row.c + row.d + row.e) / 5, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-test "case453" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) || (row.d < 110 || row.d > 150)) || row.d > row.e)
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.e, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case453" {
   expect flatResult == [111, 246, 247, 490, 222, 192, 192, 382, 222, 209, 207, 410, 222, 219, 217, 432, 222, 221, 222, 440, 222, 110, 112, 1120, 222, 120, 122, 1240, 222, 126, 127, 1290, 222, 135, 137, 1390, 222, 144, 142, 1430, 333, 180, 182, 364, 333, 189, 187, 376, 333, 197, 197, 398, 333, 204, 202, 402, 333, 210, 212, 426, 333, 227, 227, 458, 333, 230, 232, 468, 333, 109, 107, 1050, 333, 132, 132, 1300, 333, 152, 152, 1510, 333, 157, 157, 1580, 333, 165, 167, 1670, 444, 177, 177, 358, 444, 237, 237, 478, 444, 242, 242, 486, 444, 103, 102, 1000, 444, 146, 147, 1450, 444, 162, 162, 1600, 444, 173, 172, 1700]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT b, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, c-d, a+b*2+c*3+d*4+e*5, b-c, a+b*2, d-e FROM t1 WHERE (c<=d-2 OR c>=d+2) AND (e>a AND e<b) ORDER BY 3,4,1,5,6,2,7 */
 let result = from row in t1
-  where (((row.c <= row.d - 2 || row.c >= row.d + 2)) && ((row.e > row.a && row.e < row.b)))
-  order by [row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.b, row.b - row.c, row.a + row.b * 2, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.d - row.e]
-  select [row.b, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.b - row.c, row.a + row.b * 2, row.d - row.e]
-test "case454" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (((row.c <= (row.d - 2) || row.c >= (row.d + 2))) && ((row.e > row.a && row.e < row.b)))
+  order by [(row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.b, (row.b - row.c), (row.a + (row.b * 2)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.d - row.e)]
+  select [row.b, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c), (row.a + (row.b * 2)), (row.d - row.e)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case454" {
   expect flatResult == [223, 444, 2, 3331, -1, 666, 1, 118, 333, 3, 1757, -1, 351, -1, 194, 444, 3, 2878, 1, 579, -2]
 }
+
---FILE---
@@ -225,22 +225,23 @@ let t1 = [
 
 /* SELECT (a+b+c+d+e)/5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), a+b*2+c*3, a, a-b, d FROM t1 WHERE (e>a AND e<b) AND c BETWEEN b-2 AND d+2 ORDER BY 6,1,2,3,5,4 */
 let result = from row in t1
-  where (((row.e > row.a && row.e < row.b)) && (row.c >= row.b - 2 && row.c <= row.d + 2))
-  order by [row.d, (row.a + row.b + row.c + row.d + row.e) / 5, count(from x in t1
+  where (((row.e > row.a && row.e < row.b)) && (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
+  order by [row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3, row.a - row.b, row.a]
-  select [(row.a + row.b + row.c + row.d + row.e) / 5, count(from x in t1
+  select x), ((row.a + (row.b * 2)) + (row.c * 3)), (row.a - row.b), row.a]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3, row.a, row.a - row.b, row.d]
-test "case455" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), ((row.a + (row.b * 2)) + (row.c * 3)), row.a, (row.a - row.b), row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case455" {
   expect flatResult == [222, 0, 1338, 220, -3, 222, 247, 0, 1484, 245, -4, 248]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT c-d FROM t1 WHERE c BETWEEN b-2 AND d+2 OR (c<=d-2 OR c>=d+2) ORDER BY 1 */
 let result = from row in t1
-  where ((row.c >= row.b - 2 && row.c <= row.d + 2) || ((row.c <= row.d - 2 || row.c >= row.d + 2)))
-  order by row.c - row.d
-  select row.c - row.d
+  where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) || ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
+  order by (row.c - row.d)
+  select (row.c - row.d)
 for x in result {
   print(x)
 }
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5, d-e, abs(a), c-d FROM t1 ORDER BY 2,3,4,1 */
 let result = from row in t1
-  order by [row.d - row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.d - row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.c - row.d]
-test "case457" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case457" {
   expect flatResult == [2131, -4, 142, 1, 2806, -4, 188, 2, 1529, -2, 104, 1, 2579, -2, 174, 1, 2878, -2, 191, 3, 3114, -2, 205, 1, 3260, -2, 216, -2, 1612, -1, 107, -2, 1757, -1, 115, 3, 2349, -1, 159, -1, 2949, -1, 199, -1, 3039, -1, 201, -1, 3399, -1, 229, -1, 3629, -1, 243, 3, 1985, 1, 131, 1, 2046, 1, 138, 1, 2654, 1, 179, -2, 3331, 1, 220, 2, 3553, 1, 239, -3, 1826, 2, 121, 1, 1902, 2, 127, -3, 2202, 2, 149, -1, 2281, 2, 153, -4, 2432, 2, 163, -3, 3175, 2, 213, 2, 3706, 2, 245, -1, 2728, 3, 182, 1, 3473, 3, 234, -2, 1680, 4, 111, -1, 2501, 4, 168, -3]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5, c FROM t1 WHERE d>e OR (e>c OR e<d) ORDER BY 2,1 */
 let result = from row in t1
   where (row.d > row.e || ((row.e > row.c || row.e < row.d)))
-  order by [row.c, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.c]
-test "case458" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.c, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.c]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case458" {
   expect flatResult == [1529, 102, 1612, 106, 1680, 113, 1826, 123, 1902, 125, 1985, 134, 2046, 137, 2131, 141, 2202, 147, 2281, 150, 2349, 155, 2432, 161, 2501, 166, 2579, 172, 2654, 176, 2728, 184, 2806, 187, 2949, 195, 3039, 202, 3114, 208, 3175, 214, 3260, 215, 3331, 224, 3399, 225, 3473, 231, 3553, 235, 3706, 247]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT a, a+b*2+c*3+d*4, d FROM t1 ORDER BY 1,3,2 */
 let result = from row in t1
-  order by [row.a, row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4]
-  select [row.a, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.d]
-test "case459" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.a, row.d, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [row.a, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case459" {
   expect flatResult == [104, 1014, 101, 107, 1067, 108, 111, 1130, 114, 115, 1172, 116, 121, 1226, 122, 127, 1272, 128, 131, 1325, 133, 138, 1371, 136, 142, 1411, 140, 149, 1472, 148, 153, 1521, 154, 159, 1564, 156, 163, 1622, 164, 168, 1676, 169, 174, 1714, 171, 179, 1769, 178, 182, 1828, 183, 188, 1861, 185, 191, 1918, 190, 199, 1964, 196, 201, 2019, 203, 205, 2069, 207, 213, 2125, 212, 216, 2165, 217, 220, 2226, 222, 229, 2264, 226, 234, 2323, 233, 239, 2368, 238, 243, 2419, 241, 245, 2476, 248]
 }
+
---FILE---
@@ -225,20 +225,21 @@ let t1 = [
 
 /* SELECT b, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, d-e, abs(a), (a+b+c+d+e)/5 FROM t1 WHERE d NOT BETWEEN 110 AND 150 OR e+d BETWEEN a+b-10 AND c+130 OR EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) ORDER BY 3,2,1,5,4 */
 let result = from row in t1
-  where (((row.d < 110 || row.d > 150) || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)) || count(from x in t1
+  where (((row.d < 110 || row.d > 150) || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))) || count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [row.d - row.e, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.b, (row.a + row.b + row.c + row.d + row.e) / 5, (if row.a < 0 { -(row.a) } else { row.a })]
-  select [row.b, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.d - row.e, (if row.a < 0 { -(row.a) } else { row.a }), (row.a + row.b + row.c + row.d + row.e) / 5]
-test "case460" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.d - row.e), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.b, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < 0 { -(row.a) } else { row.a })]
+  select [row.b, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case460" {
   expect flatResult == [143, 111, -4, 142, 142, 186, 444, -4, 188, 187, 206, 111, -2, 205, 207, 218, 333, -2, 216, 217, 194, 444, -2, 191, 192, 100, 555, -2, 104, 102, 170, 555, -2, 174, 172, 200, 222, -1, 201, 202, 240, 222, -1, 243, 242, 105, 333, -1, 107, 107, 118, 333, -1, 115, 117, 158, 555, -1, 159, 157, 198, 555, -1, 199, 197, 228, 555, -1, 229, 227, 139, 111, 1, 138, 137, 130, 444, 1, 131, 132, 223, 444, 1, 220, 222, 175, 555, 1, 179, 177, 236, 555, 1, 239, 237, 211, 222, 2, 213, 212, 124, 333, 2, 121, 122, 129, 333, 2, 127, 127, 151, 333, 2, 153, 152, 160, 333, 2, 163, 162, 249, 444, 2, 245, 247, 145, 555, 2, 149, 147, 181, 333, 3, 182, 182, 232, 555, 3, 234, 232, 112, 111, 4, 111, 112, 167, 333, 4, 168, 167]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT a-b, (a+b+c+d+e)/5, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, abs(a), d-e, abs(b-c), a+b*2+c*3+d*4 FROM t1 ORDER BY 6,4,5,3,1,2,7 */
 let result = from row in t1
-  order by [(if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.a < 0 { -(row.a) } else { row.a }), row.d - row.e, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.a - row.b, (row.a + row.b + row.c + row.d + row.e) / 5, row.a + row.b * 2 + row.c * 3 + row.d * 4]
-  select [row.a - row.b, (row.a + row.b + row.c + row.d + row.e) / 5, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), row.d - row.e, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a + row.b * 2 + row.c * 3 + row.d * 4]
-test "case461" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < 0 { -(row.a) } else { row.a }), (row.d - row.e), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a - row.b), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [(row.a - row.b), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), (row.d - row.e), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case461" {
   expect flatResult == [2, 107, 333, 107, -1, 1, 1067, -1, 112, 111, 111, 4, 1, 1130, -3, 117, 333, 115, -1, 1, 1172, -3, 122, 333, 121, 2, 1, 1226, 2, 152, 333, 153, 2, 1, 1521, 3, 162, 333, 163, 2, 1, 1622, 1, 167, 333, 168, 4, 1, 1676, 4, 177, 555, 179, 1, 1, 1769, 2, 187, 444, 188, -4, 1, 1861, -3, 192, 444, 191, -2, 1, 1918, -3, 222, 444, 220, 1, 1, 2226, 2, 232, 555, 234, 3, 1, 2323, 3, 237, 555, 239, 1, 1, 2368, 4, 102, 555, 104, -2, 2, 1014, -1, 137, 111, 138, 1, 2, 1371, -1, 142, 111, 142, -4, 2, 1411, 4, 147, 555, 149, 2, 2, 1472, 4, 172, 555, 174, -2, 2, 1714, 1, 202, 222, 201, -1, 2, 2019, -1, 207, 111, 205, -2, 2, 2069, -4, 247, 444, 245, 2, 2, 2476, 1, 157, 555, 159, -1, 3, 1564, 1, 182, 333, 182, 3, 3, 1828, 1, 197, 555, 199, -1, 3, 1964, 2, 212, 222, 213, 2, 3, 2125, -2, 217, 333, 216, -2, 3, 2165, 1, 227, 555, 229, -1, 3, 2264, -2, 127, 333, 127, 2, 4, 1272, 1, 132, 444, 131, 1, 4, 1325, 3, 242, 222, 243, -1, 4, 2419]
 }
+
---FILE---
@@ -225,7 +225,7 @@ let t1 = [
 
 /* SELECT d FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 ORDER BY 1 */
 let result = from row in t1
-  where (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)
+  where ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))
   order by row.d
   select row.d
 for x in result {
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5, d-e, abs(a), a-b, b, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE c>d ORDER BY 5,4,3,2,1,6 */
 let result = from row in t1
   where row.c > row.d
-  order by [row.b, row.a - row.b, (if row.a < 0 { -(row.a) } else { row.a }), row.d - row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.d - row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.a - row.b, row.b, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-test "case463" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.b, (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a }), (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), row.b, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case463" {
   expect flatResult == [1529, -2, 104, 4, 100, 555, 1757, -1, 115, -3, 118, 333, 1826, 2, 121, -3, 124, 333, 1985, 1, 131, 1, 130, 444, 2046, 1, 138, -1, 139, 111, 2131, -4, 142, -1, 143, 111, 2579, -2, 174, 4, 170, 555, 2728, 3, 182, 1, 181, 333, 2806, -4, 188, 2, 186, 444, 2878, -2, 191, -3, 194, 444, 3114, -2, 205, -1, 206, 111, 3175, 2, 213, 2, 211, 222, 3331, 1, 220, -3, 223, 444, 3629, -1, 243, 3, 240, 222]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5 FROM t1 WHERE c>d OR e+d BETWEEN a+b-10 AND c+130 ORDER BY 1 */
 let result = from row in t1
-  where (row.c > row.d || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130))
-  order by row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5
-  select row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5
+  where (row.c > row.d || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
+  order by ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  select ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE d>e OR (e>a AND e<b) ORDER BY 1 */
 let result = from row in t1
   where (row.d > row.e || ((row.e > row.a && row.e < row.b)))
-  order by (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })
-  select (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })
+  order by (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })
+  select (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })
 for x in result {
   print(x)
 }
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT c-d, a+b*2+c*3, a FROM t1 ORDER BY 1,2,3 */
 let result = from row in t1
-  order by [row.c - row.d, row.a + row.b * 2 + row.c * 3, row.a]
-  select [row.c - row.d, row.a + row.b * 2 + row.c * 3, row.a]
-test "case466" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.c - row.d), ((row.a + (row.b * 2)) + (row.c * 3)), row.a]
+  select [(row.c - row.d), ((row.a + (row.b * 2)) + (row.c * 3)), row.a]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case466" {
   expect flatResult == [-4, 905, 153, -3, 760, 127, -3, 966, 163, -3, 1000, 168, -3, 1416, 239, -2, 635, 107, -2, 1057, 179, -2, 1297, 216, -2, 1391, 234, -1, 674, 111, -1, 880, 149, -1, 940, 159, -1, 1180, 199, -1, 1207, 201, -1, 1360, 229, -1, 1484, 245, 1, 610, 104, 1, 738, 121, 1, 793, 131, 1, 827, 138, 1, 851, 142, 1, 1030, 174, 1, 1096, 182, 1, 1241, 205, 2, 1121, 188, 2, 1277, 213, 2, 1338, 220, 3, 708, 115, 3, 1158, 191, 3, 1455, 243]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT (a+b+c+d+e)/5, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE c>d AND b>c AND (a>b-2 AND a<b+2) ORDER BY 2,1 */
 let result = from row in t1
-  where ((row.c > row.d && row.b > row.c) && ((row.a > row.b - 2 && row.a < row.b + 2)))
-  order by [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (row.a + row.b + row.c + row.d + row.e) / 5]
-  select [(row.a + row.b + row.c + row.d + row.e) / 5, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case467" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((row.c > row.d && row.b > row.c) && ((row.a > (row.b - 2) && row.a < (row.b + 2))))
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case467" {
   expect flatResult == [137, 222, 142, 222]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT a, abs(a), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE (a>b-2 AND a<b+2) OR d NOT BETWEEN 110 AND 150 OR (e>c OR e<d) ORDER BY 2,1,3 */
 let result = from row in t1
-  where ((((row.a > row.b - 2 && row.a < row.b + 2)) || (row.d < 110 || row.d > 150)) || ((row.e > row.c || row.e < row.d)))
-  order by [(if row.a < 0 { -(row.a) } else { row.a }), row.a, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-  select [row.a, (if row.a < 0 { -(row.a) } else { row.a }), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case468" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) || (row.d < 110 || row.d > 150)) || ((row.e > row.c || row.e < row.d)))
+  order by [(if row.a < 0 { -(row.a) } else { row.a }), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+  select [row.a, (if row.a < 0 { -(row.a) } else { row.a }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case468" {
   expect flatResult == [104, 104, 444, 107, 107, 333, 111, 111, 222, 121, 121, 222, 127, 127, 222, 131, 131, 333, 138, 138, 222, 142, 142, 222, 149, 149, 444, 153, 153, 333, 159, 159, 333, 163, 163, 444, 168, 168, 333, 174, 174, 444, 179, 179, 444, 182, 182, 333, 188, 188, 333, 191, 191, 222, 199, 199, 333, 201, 201, 333, 205, 205, 222, 213, 213, 333, 216, 216, 222, 220, 220, 222, 229, 229, 333, 234, 234, 333, 239, 239, 444, 243, 243, 444, 245, 245, 111]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5 FROM t1 WHERE (a>b-2 AND a<b+2) OR c BETWEEN b-2 AND d+2 ORDER BY 1 */
 let result = from row in t1
-  where (((row.a > row.b - 2 && row.a < row.b + 2)) || (row.c >= row.b - 2 && row.c <= row.d + 2))
-  order by row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5
-  select row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5
+  where (((row.a > (row.b - 2) && row.a < (row.b + 2))) || (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
+  order by ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  select ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT abs(b-c) FROM t1 WHERE c>d AND d NOT BETWEEN 110 AND 150 AND a>b ORDER BY 1 */
 let result = from row in t1
   where ((row.c > row.d && (row.d < 110 || row.d > 150)) && row.a > row.b)
-  order by (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
-  select (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })
+  order by (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
+  select (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
 for x in result {
   print(x)
 }
---FILE---
@@ -224,24 +224,26 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a FROM t1 ORDER BY 4,2,3,1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   order by [row.a, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-  select [(if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), count(from x in t1
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a]
-test "case471" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.a]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case471" {
   expect flatResult == [1000, 0, 444, 104, 1050, 0, 333, 107, 1120, 0, 222, 111, 1180, 0, 222, 115, 1240, 0, 222, 121, 1290, 0, 222, 127, 1300, 0, 333, 131, 1390, 0, 222, 138, 1430, 0, 222, 142, 1450, 0, 444, 149, 1510, 0, 333, 153, 1580, 0, 333, 159, 1600, 0, 444, 163, 1670, 0, 333, 168, 1700, 0, 444, 174, 358, 0, 444, 179, 364, 0, 333, 182, 376, 0, 333, 188, 382, 0, 222, 191, 398, 0, 333, 199, 402, 0, 333, 201, 410, 0, 222, 205, 426, 0, 333, 213, 432, 0, 222, 216, 440, 0, 222, 220, 458, 0, 333, 229, 468, 0, 333, 234, 478, 0, 444, 239, 486, 0, 444, 243, 490, 0, 111, 245]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT e, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a+b*2+c*3+d*4, a+b*2+c*3, c-d, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE c>d ORDER BY 1,2,5,3,4,7,6 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where row.c > row.d
-  order by [row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a + row.b * 2 + row.c * 3, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-  select [row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a + row.b * 2 + row.c * 3, row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-test "case472" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.e, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.c - row.d), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b * 2)) + (row.c * 3)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [row.e, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case472" {
   expect flatResult == [103, 444, 1014, 610, 1, 1000, 555, 117, 222, 1172, 708, 3, 1180, 333, 120, 222, 1226, 738, 1, 1240, 333, 132, 333, 1325, 793, 1, 1300, 444, 135, 222, 1371, 827, 1, 1390, 111, 144, 222, 1411, 851, 1, 1430, 111, 173, 444, 1714, 1030, 1, 1700, 555, 180, 333, 1828, 1096, 1, 364, 333, 189, 333, 1861, 1121, 2, 376, 444, 192, 222, 1918, 1158, 3, 382, 444, 209, 222, 2069, 1241, 1, 410, 111, 210, 333, 2125, 1277, 2, 426, 222, 221, 222, 2226, 1338, 2, 440, 444, 242, 444, 2419, 1455, 3, 486, 222]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT abs(a), a-b, a+b*2+c*3 FROM t1 WHERE (a>b-2 AND a<b+2) ORDER BY 3,1,2 */
 let result = from row in t1
-  where ((row.a > row.b - 2 && row.a < row.b + 2))
-  order by [row.a + row.b * 2 + row.c * 3, (if row.a < 0 { -(row.a) } else { row.a }), row.a - row.b]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), row.a - row.b, row.a + row.b * 2 + row.c * 3]
-test "case473" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((row.a > (row.b - 2) && row.a < (row.b + 2)))
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b)]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), ((row.a + (row.b * 2)) + (row.c * 3))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case473" {
   expect flatResult == [111, -1, 674, 131, 1, 793, 138, -1, 827, 142, -1, 851, 159, 1, 940, 168, 1, 1000, 182, 1, 1096, 199, 1, 1180, 201, 1, 1207, 205, -1, 1241, 229, 1, 1360]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT a-b, abs(a), CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END FROM t1 WHERE (e>c OR e<d) ORDER BY 3,2,4,1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where ((row.e > row.c || row.e < row.d))
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a - row.b]
-  select [row.a - row.b, (if row.a < 0 { -(row.a) } else { row.a }), (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-test "case474" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a - row.b)]
+  select [(row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case474" {
   expect flatResult == [-1, 111, 111, 1120, -1, 138, 111, 1390, -1, 142, 111, 1430, -1, 205, 111, 410, 1, 201, 222, 402, 2, 213, 222, 426, 2, 107, 333, 1050, -3, 121, 333, 1240, -2, 127, 333, 1290, 2, 153, 333, 1510, 3, 163, 333, 1600, 1, 168, 333, 1670, 1, 182, 333, 364, -2, 216, 333, 432, 1, 131, 444, 1300, 2, 188, 444, 376, -3, 220, 444, 440, -4, 245, 444, 490, 4, 104, 555, 1000, 4, 149, 555, 1450, 1, 159, 555, 1580, 4, 174, 555, 1700, 4, 179, 555, 358, 1, 199, 555, 398, 1, 229, 555, 458, 2, 234, 555, 468, 3, 239, 555, 478]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT b-c, c-d, a+b*2+c*3+d*4+e*5 FROM t1 WHERE a>b OR d NOT BETWEEN 110 AND 150 ORDER BY 1,2,3 */
 let result = from row in t1
   where (row.a > row.b || (row.d < 110 || row.d > 150))
-  order by [row.b - row.c, row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.b - row.c, row.c - row.d, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-test "case475" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.b - row.c), (row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [(row.b - row.c), (row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case475" {
   expect flatResult == [-4, 1, 1985, -4, 3, 3629, -3, 1, 2728, -3, 2, 3175, -2, -1, 2202, -2, -1, 3039, -2, 1, 1529, -2, 1, 2579, -2, 1, 3114, -1, -3, 2432, -1, -2, 1612, -1, -2, 2654, -1, 2, 2806, -1, 2, 3331, 1, -4, 2281, 1, -3, 2501, 1, -3, 3553, 1, -2, 3473, 1, 3, 2878, 2, -1, 3706, 3, -2, 3260, 3, -1, 2349, 3, -1, 2949, 3, -1, 3399]
 }
+
---FILE---
@@ -224,23 +224,25 @@ let t1 = [
 ]
 
 /* SELECT b, a+b*2+c*3, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, c-d FROM t1 WHERE EXISTS(SELECT 1 FROM t1 AS x WHERE x.b<t1.b) OR (e>c OR e<d) OR (c<=d-2 OR c>=d+2) ORDER BY 1,3,2,4 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where ((count(from x in t1
   where x.b < row.b
-  select x) > 0 || ((row.e > row.c || row.e < row.d))) || ((row.c <= row.d - 2 || row.c >= row.d + 2)))
-  order by [row.b, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3, row.c - row.d]
-  select [row.b, row.a + row.b * 2 + row.c * 3, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.c - row.d]
-test "case476" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x) > 0 || ((row.e > row.c || row.e < row.d))) || ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
+  order by [row.b, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d)]
+  select [row.b, ((row.a + (row.b * 2)) + (row.c * 3)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case476" {
   expect flatResult == [100, 610, 1000, 1, 105, 635, 1050, -2, 112, 674, 1120, -1, 118, 708, 1180, 3, 124, 738, 1240, 1, 129, 760, 1290, -3, 130, 793, 1300, 1, 139, 827, 1390, 1, 143, 851, 1430, 1, 145, 880, 1450, -1, 151, 905, 1510, -4, 158, 940, 1580, -1, 160, 966, 1600, -3, 167, 1000, 1670, -3, 170, 1030, 1700, 1, 175, 1057, 358, -2, 181, 1096, 364, 1, 186, 1121, 376, 2, 194, 1158, 382, 3, 198, 1180, 398, -1, 200, 1207, 402, -1, 206, 1241, 410, 1, 211, 1277, 426, 2, 218, 1297, 432, -2, 223, 1338, 440, 2, 228, 1360, 458, -1, 232, 1391, 468, -2, 236, 1416, 478, -3, 240, 1455, 486, 3, 249, 1484, 490, -1]
 }
+
---FILE---
@@ -120,4 +120,4 @@
 -1
 call graph: main
 stack trace:
-  main:245
+  main:246
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a-b, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE c>d AND b>c ORDER BY 2,1 */
 let result = from row in t1
   where (row.c > row.d && row.b > row.c)
-  order by [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a - row.b]
-  select [row.a - row.b, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case477" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a - row.b)]
+  select [(row.a - row.b), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case477" {
   expect flatResult == [-3, 222, -3, 222, -1, 222, -1, 222]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT c-d, b-c, abs(b-c), CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 ORDER BY 1,3,4,2 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)
-  order by [row.c - row.d, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.b - row.c]
-  select [row.c - row.d, row.b - row.c, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 })]
-test "case478" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))
+  order by [(row.c - row.d), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.b - row.c)]
+  select [(row.c - row.d), (row.b - row.c), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case478" {
   expect flatResult == [-3, 4, 4, 1290, -2, -1, 1, 1050, -1, -1, 1, 1120, 1, 1, 1, 1240, 1, -2, 2, 1000, 3, -1, 1, 1180]
 }
+
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT a+b*2+c*3+d*4+e*5, CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, b, a+b*2+c*3 FROM t1 WHERE c BETWEEN b-2 AND d+2 ORDER BY 3,4,2,1 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  where (row.c >= row.b - 2 && row.c <= row.d + 2)
-  order by [row.b, row.a + row.b * 2 + row.c * 3, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.b, row.a + row.b * 2 + row.c * 3]
-test "case479" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where (row.c >= (row.b - 2) && row.c <= (row.d + 2))
+  order by [row.b, ((row.a + (row.b * 2)) + (row.c * 3)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.b, ((row.a + (row.b * 2)) + (row.c * 3))]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case479" {
   expect flatResult == [1529, 1000, 100, 610, 1612, 1050, 105, 635, 1680, 1120, 112, 674, 1826, 1240, 124, 738, 1985, 1300, 130, 793, 2046, 1390, 139, 827, 2131, 1430, 143, 851, 2202, 1450, 145, 880, 2281, 1510, 151, 905, 2432, 1600, 160, 966, 2501, 1670, 167, 1000, 2579, 1700, 170, 1030, 2654, 358, 175, 1057, 2728, 364, 181, 1096, 2806, 376, 186, 1121, 3039, 402, 200, 1207, 3114, 410, 206, 1241, 3175, 426, 211, 1277, 3331, 440, 223, 1338, 3473, 468, 232, 1391, 3553, 478, 236, 1416, 3706, 490, 249, 1484]
 }
+
---FILE---
@@ -226,25 +226,26 @@ let t1 = [
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, d, c, a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE (e>a AND e<b) ORDER BY 4,2,3,1,5,6 */
 let result = from row in t1
   where ((row.e > row.a && row.e < row.b))
-  order by [row.c, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.d, count(from x in t1
+  order by [row.c, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, count(from x in t1
   where x.b < row.b
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
   select [count(from x in t1
   where x.b < row.b
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.d, row.c, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, row.c, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-test "case480" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case480" {
   expect flatResult == [3, 222, 116, 119, 1757, 0, 18, 222, 190, 193, 2878, 0, 24, 222, 222, 224, 3331, 0, 29, 111, 248, 247, 3706, 0]
 }
+
---FILE---
@@ -228,21 +228,22 @@ let result = from row in t1
   where ((((row.e > row.a && row.e < row.b)) && (row.d < 110 || row.d > 150)) && count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [row.a + row.b * 2, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.a < 0 { -(row.a) } else { row.a }), row.e, count(from x in t1
+  order by [(row.a + (row.b * 2)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < 0 { -(row.a) } else { row.a }), row.e, count(from x in t1
   where x.b < row.b
-  select x), row.a, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
+  select x), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
   select [count(from x in t1
   where x.b < row.b
-  select x), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.a < 0 { -(row.a) } else { row.a }), row.a + row.b * 2, row.a, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.e]
-test "case482" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < 0 { -(row.a) } else { row.a }), (row.a + (row.b * 2)), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case482" {
   expect flatResult == [18, 1, 191, 579, 191, 222, 192, 24, 1, 220, 666, 220, 222, 221, 29, 2, 245, 743, 245, 111, 246]
 }
+
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -224,21 +224,23 @@ let t1 = [
 ]
 
 /* SELECT CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, abs(a), c, d FROM t1 WHERE (e>a AND e<b) AND d NOT BETWEEN 110 AND 150 ORDER BY 2,1,5,3,4 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
   where (((row.e > row.a && row.e < row.b)) && (row.d < 110 || row.d > 150))
-  order by [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.d, (if row.a < 0 { -(row.a) } else { row.a }), row.c]
-  select [(if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), row.c, row.d]
-test "case483" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.d, (if row.a < 0 { -(row.a) } else { row.a }), row.c]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), row.c, row.d]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case483" {
   expect flatResult == [382, 444, 191, 193, 190, 440, 444, 220, 224, 222, 490, 444, 245, 247, 248]
 }
+
---FILE---
@@ -1 +1,15 @@
-
+382
+444
+191
+193
+190
+440
+444
+220
+224
+222
+490
+444
+245
+247
+248
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5, a-b, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, c, e FROM t1 WHERE d>e ORDER BY 2,5,1,4,3 */
 let result = from row in t1
   where row.d > row.e
-  order by [row.a - row.b, row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.c, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.a - row.b, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.c, row.e]
-test "case484" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.a - row.b), row.e, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.c, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.c, row.e]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case484" {
   expect flatResult == [3706, -4, 111, 247, 246, 1826, -3, 222, 123, 120, 3331, -3, 222, 224, 221, 1902, -2, 222, 125, 126, 1680, -1, 222, 113, 110, 2046, -1, 222, 137, 135, 1985, 1, 333, 134, 132, 2501, 1, 333, 166, 165, 2728, 1, 333, 184, 180, 2281, 2, 333, 150, 152, 3175, 2, 333, 214, 210, 3473, 2, 333, 231, 230, 2432, 3, 444, 161, 162, 3553, 3, 444, 235, 237, 2202, 4, 444, 147, 146, 2654, 4, 444, 176, 177]
 }
+
---FILE---
@@ -230,19 +230,20 @@ let result = from row in t1
   select x) > 0)
   order by [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.b, row.e, row.d - row.e, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.c]
+  select x), row.b, row.e, (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.c]
   select [row.e, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.b, row.d - row.e, row.c]
-test "case485" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.b, (row.d - row.e), row.c]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case485" {
   expect flatResult == [120, 0, 1826, 124, 2, 123, 132, 0, 1985, 130, 1, 134, 135, 0, 2046, 139, 1, 137, 180, 0, 2728, 181, 3, 184, 210, 0, 3175, 211, 2, 214, 221, 0, 3331, 223, 1, 224]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, abs(b-c), a+b*2+c*3, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, abs(a) FROM t1 WHERE d>e ORDER BY 3,4,1,5,2 */
 let result = from row in t1
   where row.d > row.e
-  order by [row.a + row.b * 2 + row.c * 3, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.a < 0 { -(row.a) } else { row.a }), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c })]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a + row.b * 2 + row.c * 3, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (if row.a < 0 { -(row.a) } else { row.a })]
-test "case486" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.a < 0 { -(row.a) } else { row.a })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case486" {
   expect flatResult == [1130, 1, 674, 222, 111, 1226, 1, 738, 222, 121, 1272, 4, 760, 222, 127, 1325, 4, 793, 333, 131, 1371, 2, 827, 222, 138, 1472, 2, 880, 444, 149, 1521, 1, 905, 333, 153, 1622, 1, 966, 444, 163, 1676, 1, 1000, 333, 168, 1769, 1, 1057, 444, 179, 1828, 3, 1096, 333, 182, 2125, 3, 1277, 333, 213, 2226, 1, 1338, 222, 220, 2323, 1, 1391, 333, 234, 2368, 1, 1416, 444, 239, 2476, 2, 1484, 111, 245]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT b-c, d-e, abs(a) FROM t1 ORDER BY 1,3,2 */
 let result = from row in t1
-  order by [row.b - row.c, (if row.a < 0 { -(row.a) } else { row.a }), row.d - row.e]
-  select [row.b - row.c, row.d - row.e, (if row.a < 0 { -(row.a) } else { row.a })]
-test "case487" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.b - row.c), (if row.a < 0 { -(row.a) } else { row.a }), (row.d - row.e)]
+  select [(row.b - row.c), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case487" {
   expect flatResult == [-4, 1, 131, -4, -1, 243, -3, 3, 182, -3, 2, 213, -2, -2, 104, -2, 2, 149, -2, -2, 174, -2, -1, 201, -2, -2, 205, -1, -1, 107, -1, 4, 111, -1, -1, 115, -1, 2, 163, -1, 1, 179, -1, -4, 188, -1, 1, 220, 1, 2, 121, 1, 2, 153, 1, 4, 168, 1, -2, 191, 1, 3, 234, 1, 1, 239, 2, 1, 138, 2, -4, 142, 2, 2, 245, 3, -1, 159, 3, -1, 199, 3, -2, 216, 3, -1, 229, 4, 2, 127]
 }
+
---FILE---
@@ -227,7 +227,7 @@ let t1 = [
 let result = from row in t1
   where ((count(from x in t1
   where x.b < row.b
-  select x) > 0 && ((row.c <= row.d - 2 || row.c >= row.d + 2))) && ((row.e > row.c || row.e < row.d)))
+  select x) > 0 && ((row.c <= (row.d - 2) || row.c >= (row.d + 2)))) && ((row.e > row.c || row.e < row.d)))
   order by row.e
   select row.e
 for x in result {
---FILE---
@@ -224,20 +224,22 @@ let t1 = [
 ]
 
 /* SELECT a+b*2, abs(a), CASE WHEN c>(SELECT avg(c) FROM t1) THEN a*2 ELSE b*10 END, a+b*2+c*3, c-d FROM t1 ORDER BY 4,1,5,3,2 */
+let sub0 = avg(from x in t1
+  select x.c)
+
 let result = from row in t1
-  order by [row.a + row.b * 2 + row.c * 3, row.a + row.b * 2, row.c - row.d, (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), (if row.a < 0 { -(row.a) } else { row.a })]
-  select [row.a + row.b * 2, (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > avg(from x in t1
-  select x.c) { row.a * 2 } else { row.b * 10 }), row.a + row.b * 2 + row.c * 3, row.c - row.d]
-test "case490" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (row.a + (row.b * 2)), (row.c - row.d), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a })]
+  select [(row.a + (row.b * 2)), (if row.a < 0 { -(row.a) } else { row.a }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case490" {
   expect flatResult == [304, 104, 1000, 610, 1, 317, 107, 1050, 635, -2, 335, 111, 1120, 674, -1, 351, 115, 1180, 708, 3, 369, 121, 1240, 738, 1, 385, 127, 1290, 760, -3, 391, 131, 1300, 793, 1, 416, 138, 1390, 827, 1, 428, 142, 1430, 851, 1, 439, 149, 1450, 880, -1, 455, 153, 1510, 905, -4, 475, 159, 1580, 940, -1, 483, 163, 1600, 966, -3, 502, 168, 1670, 1000, -3, 514, 174, 1700, 1030, 1, 529, 179, 358, 1057, -2, 544, 182, 364, 1096, 1, 560, 188, 376, 1121, 2, 579, 191, 382, 1158, 3, 595, 199, 398, 1180, -1, 601, 201, 402, 1207, -1, 617, 205, 410, 1241, 1, 635, 213, 426, 1277, 2, 652, 216, 432, 1297, -2, 666, 220, 440, 1338, 2, 685, 229, 458, 1360, -1, 698, 234, 468, 1391, -2, 711, 239, 478, 1416, -3, 723, 243, 486, 1455, 3, 743, 245, 490, 1484, -1]
 }
+
---FILE---
@@ -226,17 +226,18 @@ let t1 = [
 /* SELECT c-d, e, a+b*2, b, abs(a) FROM t1 WHERE d NOT BETWEEN 110 AND 150 OR (e>c OR e<d) ORDER BY 2,5,3,1,4 */
 let result = from row in t1
   where ((row.d < 110 || row.d > 150) || ((row.e > row.c || row.e < row.d)))
-  order by [row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.a + row.b * 2, row.c - row.d, row.b]
-  select [row.c - row.d, row.e, row.a + row.b * 2, row.b, (if row.a < 0 { -(row.a) } else { row.a })]
-test "case491" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.e, (if row.a < 0 { -(row.a) } else { row.a }), (row.a + (row.b * 2)), (row.c - row.d), row.b]
+  select [(row.c - row.d), row.e, (row.a + (row.b * 2)), row.b, (if row.a < 0 { -(row.a) } else { row.a })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case491" {
   expect flatResult == [1, 103, 304, 100, 104, -2, 109, 317, 105, 107, -1, 110, 335, 112, 111, 1, 120, 369, 124, 121, -3, 126, 385, 129, 127, 1, 132, 391, 130, 131, 1, 135, 416, 139, 138, 1, 144, 428, 143, 142, -1, 146, 439, 145, 149, -4, 152, 455, 151, 153, -1, 157, 475, 158, 159, -3, 162, 483, 160, 163, -3, 165, 502, 167, 168, 1, 173, 514, 170, 174, -2, 177, 529, 175, 179, 1, 180, 544, 181, 182, 2, 189, 560, 186, 188, 3, 192, 579, 194, 191, -1, 197, 595, 198, 199, -1, 204, 601, 200, 201, 1, 209, 617, 206, 205, 2, 210, 635, 211, 213, -2, 219, 652, 218, 216, 2, 221, 666, 223, 220, -1, 227, 685, 228, 229, -2, 230, 698, 232, 234, -3, 237, 711, 236, 239, 3, 242, 723, 240, 243, -1, 246, 743, 249, 245]
 }
+
---FILE---
@@ -225,22 +225,23 @@ let t1 = [
 
 /* SELECT e, abs(a), c-d, a, c, a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE c BETWEEN b-2 AND d+2 ORDER BY 2,7,6,5,3,1,4 */
 let result = from row in t1
-  where (row.c >= row.b - 2 && row.c <= row.d + 2)
+  where (row.c >= (row.b - 2) && row.c <= (row.d + 2))
   order by [(if row.a < 0 { -(row.a) } else { row.a }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, row.c, row.c - row.d, row.e, row.a]
-  select [row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.c - row.d, row.a, row.c, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, count(from x in t1
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.c, (row.c - row.d), row.e, row.a]
+  select [row.e, (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), row.a, row.c, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-test "case492" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case492" {
   expect flatResult == [103, 104, 1, 104, 102, 1529, 0, 109, 107, -2, 107, 106, 1612, 0, 110, 111, -1, 111, 113, 1680, 0, 120, 121, 1, 121, 123, 1826, 0, 132, 131, 1, 131, 134, 1985, 0, 135, 138, 1, 138, 137, 2046, 0, 144, 142, 1, 142, 141, 2131, 0, 146, 149, -1, 149, 147, 2202, 0, 152, 153, -4, 153, 150, 2281, 0, 162, 163, -3, 163, 161, 2432, 0, 165, 168, -3, 168, 166, 2501, 0, 173, 174, 1, 174, 172, 2579, 0, 177, 179, -2, 179, 176, 2654, 0, 180, 182, 1, 182, 184, 2728, 0, 189, 188, 2, 188, 187, 2806, 0, 204, 201, -1, 201, 202, 3039, 0, 209, 205, 1, 205, 208, 3114, 0, 210, 213, 2, 213, 214, 3175, 0, 221, 220, 2, 220, 224, 3331, 0, 230, 234, -2, 234, 231, 3473, 0, 237, 239, -3, 239, 235, 3553, 0, 246, 245, -1, 245, 247, 3706, 0]
 }
+
---FILE---
@@ -225,9 +225,9 @@ let t1 = [
 
 /* SELECT a+b*2+c*3 FROM t1 WHERE (c<=d-2 OR c>=d+2) OR e+d BETWEEN a+b-10 AND c+130 OR (e>c OR e<d) ORDER BY 1 */
 let result = from row in t1
-  where ((((row.c <= row.d - 2 || row.c >= row.d + 2)) || (row.e + row.d >= row.a + row.b - 10 && row.e + row.d <= row.c + 130)) || ((row.e > row.c || row.e < row.d)))
-  order by row.a + row.b * 2 + row.c * 3
-  select row.a + row.b * 2 + row.c * 3
+  where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) || ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))) || ((row.e > row.c || row.e < row.d)))
+  order by ((row.a + (row.b * 2)) + (row.c * 3))
+  select ((row.a + (row.b * 2)) + (row.c * 3))
 for x in result {
   print(x)
 }
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT e, a-b, c, a FROM t1 ORDER BY 1,4,2,3 */
 let result = from row in t1
-  order by [row.e, row.a, row.a - row.b, row.c]
-  select [row.e, row.a - row.b, row.c, row.a]
-test "case494" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [row.e, row.a, (row.a - row.b), row.c]
+  select [row.e, (row.a - row.b), row.c, row.a]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case494" {
   expect flatResult == [103, 4, 102, 104, 109, 2, 106, 107, 110, -1, 113, 111, 117, -3, 119, 115, 120, -3, 123, 121, 126, -2, 125, 127, 132, 1, 134, 131, 135, -1, 137, 138, 144, -1, 141, 142, 146, 4, 147, 149, 152, 2, 150, 153, 157, 1, 155, 159, 162, 3, 161, 163, 165, 1, 166, 168, 173, 4, 172, 174, 177, 4, 176, 179, 180, 1, 184, 182, 189, 2, 187, 188, 192, -3, 193, 191, 197, 1, 195, 199, 204, 1, 202, 201, 209, -1, 208, 205, 210, 2, 214, 213, 219, -2, 215, 216, 221, -3, 224, 220, 227, 1, 225, 229, 230, 2, 231, 234, 237, 3, 235, 239, 242, 3, 244, 243, 246, -4, 247, 245]
 }
+
---FILE---
@@ -225,22 +225,23 @@ let t1 = [
 
 /* SELECT a+b*2, e, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), a-b, b-c, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE (c<=d-2 OR c>=d+2) AND d NOT BETWEEN 110 AND 150 AND c>d ORDER BY 3,4,6,5,1,2 */
 let result = from row in t1
-  where ((((row.c <= row.d - 2 || row.c >= row.d + 2)) && (row.d < 110 || row.d > 150)) && row.c > row.d)
+  where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) && (row.d < 110 || row.d > 150)) && row.c > row.d)
   order by [count(from x in t1
   where x.b < row.b
-  select x), row.a - row.b, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), row.b - row.c, row.a + row.b * 2, row.e]
-  select [row.a + row.b * 2, row.e, count(from x in t1
+  select x), (row.a - row.b), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), (row.a + (row.b * 2)), row.e]
+  select [(row.a + (row.b * 2)), row.e, count(from x in t1
   where x.b < row.b
-  select x), row.a - row.b, row.b - row.c, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-test "case495" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.a - row.b), (row.b - row.c), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case495" {
   expect flatResult == [560, 189, 17, 2, -1, 444, 579, 192, 18, -3, 1, 444, 635, 210, 22, 2, -3, 222, 666, 221, 24, -3, -1, 444, 723, 242, 28, 3, -4, 222]
 }
+
---FILE---
@@ -225,18 +225,19 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4+e*5, abs(b-c), e, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, abs(a), a FROM t1 WHERE d>e AND b>c AND c BETWEEN b-2 AND d+2 ORDER BY 4,3,6,1,2,5 */
 let result = from row in t1
-  where ((row.d > row.e && row.b > row.c) && (row.c >= row.b - 2 && row.c <= row.d + 2))
-  order by [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.e, row.a, row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), (if row.a < 0 { -(row.a) } else { row.a })]
-  select [row.a + row.b * 2 + row.c * 3 + row.d * 4 + row.e * 5, (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), row.a]
-test "case496" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  where ((row.d > row.e && row.b > row.c) && (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, row.a, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < 0 { -(row.a) } else { row.a })]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.e, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), row.a]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case496" {
   expect flatResult == [3706, 2, 246, 111, 245, 245, 1826, 1, 120, 222, 121, 121, 2046, 2, 135, 222, 138, 138, 2281, 1, 152, 333, 153, 153, 2501, 1, 165, 333, 168, 168, 3473, 1, 230, 333, 234, 234, 3553, 1, 237, 444, 239, 239]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, abs(b-c), (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), a+b*2+c*3+d*4, a-b, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 ORDER BY 2,5,3,6,4,1 */
 let result = from row in t1
-  order by [(if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.a - row.b, count(from x in t1
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a - row.b), count(from x in t1
   where x.b < row.b
-  select x), (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, (if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) })]
-  select [(if row.a + 1 == row.b { 111 } else { (if row.a + 1 == row.c { 222 } else { (if row.a + 1 == row.d { 333 } else { (if row.a + 1 == row.e { 444 } else { 555 }) }) }) }), (if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), count(from x in t1
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
   where x.b < row.b
-  select x), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.a - row.b, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) })]
-test "case497" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.a - row.b), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case497" {
   expect flatResult == [333, 1, 3, 1172, -3, 222, 333, 1, 4, 1226, -3, 222, 444, 1, 18, 1918, -3, 222, 444, 1, 24, 2226, -3, 222, 111, 1, 2, 1130, -1, 222, 333, 1, 13, 1676, 1, 333, 333, 1, 1, 1067, 2, 333, 333, 1, 10, 1521, 2, 333, 444, 1, 17, 1861, 2, 333, 555, 1, 26, 2323, 2, 333, 333, 1, 12, 1622, 3, 444, 555, 1, 27, 2368, 3, 444, 555, 1, 15, 1769, 4, 444, 444, 2, 29, 2476, -4, 111, 111, 2, 7, 1371, -1, 222, 111, 2, 8, 1411, -1, 222, 111, 2, 21, 2069, -1, 222, 222, 2, 20, 2019, 1, 333, 555, 2, 0, 1014, 4, 444, 555, 2, 9, 1472, 4, 444, 555, 2, 14, 1714, 4, 444, 333, 3, 23, 2165, -2, 222, 555, 3, 11, 1564, 1, 333, 333, 3, 16, 1828, 1, 333, 555, 3, 19, 1964, 1, 333, 555, 3, 25, 2264, 1, 333, 222, 3, 22, 2125, 2, 333, 333, 4, 5, 1272, -2, 222, 444, 4, 6, 1325, 1, 333, 222, 4, 28, 2419, 3, 444]
 }
+
---FILE---
@@ -225,21 +225,22 @@ let t1 = [
 
 /* SELECT abs(b-c), (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), d-e, a-b FROM t1 ORDER BY 1,3,4,2 */
 let result = from row in t1
-  order by [(if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), row.d - row.e, row.a - row.b, count(from x in t1
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.d - row.e), (row.a - row.b), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [(if row.b - row.c < 0 { -(row.b - row.c) } else { row.b - row.c }), count(from x in t1
+  select [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.d - row.e, row.a - row.b]
-test "case498" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  select x), (row.d - row.e), (row.a - row.b)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case498" {
   expect flatResult == [1, 0, -4, 2, 1, 0, -2, -3, 1, 0, -1, -3, 1, 0, -1, 2, 1, 0, 1, -3, 1, 0, 1, 3, 1, 0, 1, 4, 1, 0, 2, -3, 1, 0, 2, 2, 1, 0, 2, 3, 1, 0, 3, 2, 1, 0, 4, -1, 1, 0, 4, 1, 2, 0, -4, -1, 2, 0, -2, -1, 2, 0, -2, 4, 2, 0, -2, 4, 2, 0, -1, 1, 2, 0, 1, -1, 2, 0, 2, -4, 2, 0, 2, 4, 3, 0, -2, -2, 3, 0, -1, 1, 3, 0, -1, 1, 3, 0, -1, 1, 3, 0, 2, 2, 3, 0, 3, 1, 4, 0, -1, 3, 4, 0, 1, 1, 4, 0, 2, -2]
 }
+
---FILE---
@@ -225,17 +225,18 @@ let t1 = [
 
 /* SELECT CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a+b*2+c*3+d*4, d-e FROM t1 ORDER BY 3,1,2 */
 let result = from row in t1
-  order by [row.d - row.e, (if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4]
-  select [(if row.a < row.b - 3 { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < row.b + 3 { 333 } else { 444 }) }) }), row.a + row.b * 2 + row.c * 3 + row.d * 4, row.d - row.e]
-test "case499" {
-  var flatResult = []
-  for row in result {
-    for x in row {
-      flatResult = append(flatResult, x)
-    }
-  }
-  for x in flatResult {
-    print(x)
+  order by [(row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (row.d - row.e)]
+var flatResult = []
+for row in result {
+  for x in row {
+    flatResult = append(flatResult, x)
   }
+}
+for x in flatResult {
+  print(x)
+}
+test "case499" {
   expect flatResult == [222, 1411, -4, 333, 1861, -4, 222, 1918, -2, 222, 2069, -2, 222, 2165, -2, 444, 1014, -2, 444, 1714, -2, 222, 1172, -1, 333, 1067, -1, 333, 1564, -1, 333, 1964, -1, 333, 2019, -1, 333, 2264, -1, 444, 2419, -1, 222, 1371, 1, 222, 2226, 1, 333, 1325, 1, 444, 1769, 1, 444, 2368, 1, 111, 2476, 2, 222, 1226, 2, 222, 1272, 2, 333, 1521, 2, 333, 2125, 2, 444, 1472, 2, 444, 1622, 2, 333, 1828, 3, 333, 2323, 3, 222, 1130, 4, 333, 1676, 4]
 }
+
---FILE---
@@ -131,9 +131,9 @@ func detectColumnType(rows []map[string]any, name string, declared []string, col
 			switch {
 			case strings.Contains(typ, "int"):
 				return "int"
-			case strings.Contains(typ, "real"), strings.Contains(typ, "float"), strings.Contains(typ, "double"):
+			case strings.Contains(typ, "real"), strings.Contains(typ, "float"), strings.Contains(typ, "double"), strings.Contains(typ, "numeric"), strings.Contains(typ, "decimal"):
 				return "float"
-			case strings.Contains(typ, "bool"):
+			case strings.Contains(typ, "bool"), strings.Contains(typ, "bit"):
 				return "bool"
 			case strings.Contains(typ, "char"), strings.Contains(typ, "text"):
 				return "string"
@@ -155,8 +155,8 @@ func detectColumnType(rows []map[string]any, name string, declared []string, col
 			// Attempt to infer numeric or boolean types when
 			// the value is stored as a string. This happens in a
 			// few SLT files and improves generated type accuracy.
-			v := strings.ToLower(val)
-			if v == "true" || v == "false" {
+			v := strings.ToLower(strings.TrimSpace(val))
+			if v == "true" || v == "false" || v == "t" || v == "f" {
 				if t == "" || t == "bool" {
 					t = "bool"
 				} else {
@@ -616,21 +616,21 @@ func Generate(c Case) string {
 
 	tblNameStr := tblName.Name.String()
 
-        subExprs := collectSubqueries(sel)
-        subs := map[string]string{}
-        for i, s := range subExprs {
-                if strings.Contains(s, "row.") {
-                        // Correlated subqueries reference the current row and
-                        // must remain inline.
-                        continue
-                }
-                name := fmt.Sprintf("sub%d", i)
-                subs[s] = name
-                sb.WriteString(fmt.Sprintf("let %s = %s\n", name, s))
-        }
-        if len(subs) > 0 {
-                sb.WriteString("\n")
-        }
+	subExprs := collectSubqueries(sel)
+	subs := map[string]string{}
+	for i, s := range subExprs {
+		if strings.Contains(s, "row.") {
+			// Correlated subqueries reference the current row and
+			// must remain inline.
+			continue
+		}
+		name := fmt.Sprintf("sub%d", i)
+		subs[s] = name
+		sb.WriteString(fmt.Sprintf("let %s = %s\n", name, s))
+	}
+	if len(subs) > 0 {
+		sb.WriteString("\n")
+	}
 
 	// Handle SELECT count(*)
 	if len(sel.SelectExprs) == 1 {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states regeneration of test cases 400-499 and type detection improvements, which matches the 104 regenerated test files and generate.go changes adding bit type and boolean string detection enhancements.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Brief but accurate description covers both main changes: test case regeneration (104 files) and type detection improvements for numeric/decimal and boolean strings in the generator code.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Description correctly identifies both the test case regeneration and type detection improvements, matching the actual code changes across test files and generator source code.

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
