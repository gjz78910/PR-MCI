# PR Annotation: 3197779546

## 📊 PR Metadata

- **PR ID:** 3197779546
- **PR Number:** #4757
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/4757

## 📈 Code Change Statistics

- **Files Changed:** 99
  - Source files: 1
  - Test files: 98
  - Doc files: 0
  - Config files: 0
- **Lines:** +442 / -180 (total churn: 622)
- **File types:** .mochi:74|.error:13|.out:11|.go:1

---

## 📝 PR Title

```
slt: regenerate select1 cases 100-199
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

tests/dataset/slt/out/evidence/select1/case100.mochi|tests/dataset/slt/out/evidence/select1/case101.mochi|tests/dataset/slt/out/evidence/select1/case102.error|tests/dataset/slt/out/evidence/select1/case102.mochi|tests/dataset/slt/out/evidence/select1/case102.out|tests/dataset/slt/out/evidence/select1/case103.error|tests/dataset/slt/out/evidence/select1/case103.mochi|tests/dataset/slt/out/evidence/select1/case103.out|tests/dataset/slt/out/evidence/select1/case105.mochi|tests/dataset/slt/out/evidence/select1/case107.mochi|tests/dataset/slt/out/evidence/select1/case109.mochi|tests/dataset/slt/out/evidence/select1/case110.mochi|tests/dataset/slt/out/evidence/select1/case111.mochi|tests/dataset/slt/out/evidence/select1/case112.mochi|tests/dataset/slt/out/evidence/select1/case113.error|tests/dataset/slt/out/evidence/select1/case113.mochi|tests/dataset/slt/out/evidence/select1/case113.out|tests/dataset/slt/out/evidence/select1/case114.mochi|tests/dataset/slt/out/evidence/select1/case115.error|tests/dataset/slt/out/evidence/select1/case115.mochi|tests/dataset/slt/out/evidence/select1/case115.out|tests/dataset/slt/out/evidence/select1/case116.error|tests/dataset/slt/out/evidence/select1/case116.mochi|tests/dataset/slt/out/evidence/select1/case116.out|tests/dataset/slt/out/evidence/select1/case117.mochi|tests/dataset/slt/out/evidence/select1/case118.mochi|tests/dataset/slt/out/evidence/select1/case119.error|tests/dataset/slt/out/evidence/select1/case119.mochi|tests/dataset/slt/out/evidence/select1/case119.out|tests/dataset/slt/out/evidence/select1/case120.mochi|tests/dataset/slt/out/evidence/select1/case122.mochi|tests/dataset/slt/out/evidence/select1/case123.mochi|tests/dataset/slt/out/evidence/select1/case124.mochi|tests/dataset/slt/out/evidence/select1/case126.mochi|tests/dataset/slt/out/evidence/select1/case127.mochi|tests/dataset/slt/out/evidence/select1/case129.mochi|tests/dataset/slt/out/evidence/select1/case130.error|tests/dataset/slt/out/evidence/select1/case130.mochi|tests/dataset/slt/out/evidence/select1/case130.out|tests/dataset/slt/out/evidence/select1/case131.error|tests/dataset/slt/out/evidence/select1/case131.mochi|tests/dataset/slt/out/evidence/select1/case131.out|tests/dataset/slt/out/evidence/select1/case136.error|tests/dataset/slt/out/evidence/select1/case136.out|tests/dataset/slt/out/evidence/select1/case137.mochi|tests/dataset/slt/out/evidence/select1/case138.mochi|tests/dataset/slt/out/evidence/select1/case139.mochi|tests/dataset/slt/out/evidence/select1/case140.mochi|tests/dataset/slt/out/evidence/select1/case141.mochi|tests/dataset/slt/out/evidence/select1/case142.mochi|tests/dataset/slt/out/evidence/select1/case143.mochi|tests/dataset/slt/out/evidence/select1/case144.error|tests/dataset/slt/out/evidence/select1/case144.mochi|tests/dataset/slt/out/evidence/select1/case145.mochi|tests/dataset/slt/out/evidence/select1/case146.mochi|tests/dataset/slt/out/evidence/select1/case147.mochi|tests/dataset/slt/out/evidence/select1/case149.mochi|tests/dataset/slt/out/evidence/select1/case150.mochi|tests/dataset/slt/out/evidence/select1/case151.mochi|tests/dataset/slt/out/evidence/select1/case152.mochi|tests/dataset/slt/out/evidence/select1/case153.error|tests/dataset/slt/out/evidence/select1/case153.out|tests/dataset/slt/out/evidence/select1/case155.mochi|tests/dataset/slt/out/evidence/select1/case158.mochi|tests/dataset/slt/out/evidence/select1/case159.mochi|tests/dataset/slt/out/evidence/select1/case161.mochi|tests/dataset/slt/out/evidence/select1/case162.mochi|tests/dataset/slt/out/evidence/select1/case164.mochi|tests/dataset/slt/out/evidence/select1/case165.mochi|tests/dataset/slt/out/evidence/select1/case167.mochi|tests/dataset/slt/out/evidence/select1/case169.mochi|tests/dataset/slt/out/evidence/select1/case171.mochi|tests/dataset/slt/out/evidence/select1/case172.mochi|tests/dataset/slt/out/evidence/select1/case173.mochi|tests/dataset/slt/out/evidence/select1/case175.mochi|tests/dataset/slt/out/evidence/select1/case176.mochi|tests/dataset/slt/out/evidence/select1/case177.mochi|tests/dataset/slt/out/evidence/select1/case178.mochi|tests/dataset/slt/out/evidence/select1/case180.mochi|tests/dataset/slt/out/evidence/select1/case181.error|tests/dataset/slt/out/evidence/select1/case181.mochi|tests/dataset/slt/out/evidence/select1/case181.out|tests/dataset/slt/out/evidence/select1/case182.mochi|tests/dataset/slt/out/evidence/select1/case183.mochi|tests/dataset/slt/out/evidence/select1/case184.mochi|tests/dataset/slt/out/evidence/select1/case185.mochi|tests/dataset/slt/out/evidence/select1/case186.mochi|tests/dataset/slt/out/evidence/select1/case187.mochi|tests/dataset/slt/out/evidence/select1/case188.error|tests/dataset/slt/out/evidence/select1/case189.mochi|tests/dataset/slt/out/evidence/select1/case190.mochi|tests/dataset/slt/out/evidence/select1/case191.mochi|tests/dataset/slt/out/evidence/select1/case192.mochi|tests/dataset/slt/out/evidence/select1/case194.mochi|tests/dataset/slt/out/evidence/select1/case195.mochi|tests/dataset/slt/out/evidence/select1/case196.mochi|tests/dataset/slt/out/evidence/select1/case197.mochi|tests/dataset/slt/out/evidence/select1/case199.mochi|tools/slt/logic/generate.go

---

## 🔧 Code Patches (Full Diffs)

@@ -231,8 +231,8 @@ let result = from row in t1
   where (count(from x in t1
   where x.b < row.b
   select x) > 0 && row.b > row.c)
-  order by [(row.a - row.b), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.a]
-  select [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), (row.d - row.e), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
+  order by [(row.a - row.b), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.a]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), (row.d - row.e), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3, a FROM t1 WHERE (e>c OR e<d) OR a>b ORDER BY 1,2 */
 let result = from row in t1
   where (((row.e > row.c || row.e < row.d)) || row.a > row.b)
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), row.a]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), row.a]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), row.a]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), row.a]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, c-d, a+b*2+c*3 FROM t1 WHERE (c<=d-2 OR c>=d+2) AND (a>b-2 AND a<b+2) AND d NOT BETWEEN 110 AND 150 ORDER BY 1,2,3 */
 let result = from row in t1
   where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) && ((row.a > (row.b - 2) && row.a < (row.b + 2)))) && (row.d < 110 || row.d > 150))
-  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), ((row.a + (row.b + row.b)) + (row.c * 3))]
-  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), ((row.a + (row.b + row.b)) + (row.c * 3))]
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), ((row.a + (row.b * 2)) + (row.c * 3))]
+  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.c - row.d), ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,3 @@
-
+333
+-3
+1000
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,12 +226,12 @@ let t1 = [
 /* SELECT a+b*2, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), c-d, a+b*2+c*3 FROM t1 WHERE d>e ORDER BY 4,2,1,5,3 */
 let result = from row in t1
   where row.d > row.e
-  order by [(row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b + row.b)), ((row.a + (row.b + row.b)) + (row.c * 3)), count(from x in t1
+  order by [(row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b * 2)), ((row.a + (row.b * 2)) + (row.c * 3)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [(row.a + (row.b + row.b)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
+  select [(row.a + (row.b * 2)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (row.c - row.d), ((row.a + (row.b + row.b)) + (row.c * 3))]
+  select x), (row.c - row.d), ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,80 @@
-
+455
+333
+0
+-4
+905
+385
+222
+0
+-3
+760
+502
+333
+0
+-3
+1000
+483
+444
+0
+-3
+966
+711
+444
+0
+-3
+1416
+698
+333
+0
+-2
+1391
+529
+444
+0
+-2
+1057
+743
+111
+0
+-1
+1484
+335
+222
+0
+-1
+674
+439
+444
+0
+-1
+880
+369
+222
+0
+1
+738
+416
+222
+0
+1
+827
+391
+333
+0
+1
+793
+544
+333
+0
+1
+1096
+666
+222
+0
+2
+1338
+635
+333
+0
+2
+1277
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT c-d, b, d, a+b*2+c*3+d*4+e*5, a+b*2, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b) FROM t1 WHERE c>d ORDER BY 4,3,5,6,2,1 */
 let result = from row in t1
   where row.c > row.d
-  order by [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, (row.a + (row.b + row.b)), count(from x in t1
+  order by [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, (row.a + (row.b * 2)), count(from x in t1
   where x.b < row.b
   select x), row.b, (row.c - row.d)]
-  select [(row.c - row.d), row.b, row.d, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b + row.b)), count(from x in t1
+  select [(row.c - row.d), row.b, row.d, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b * 2)), count(from x in t1
   where x.b < row.b
   select x)]
 var flatResult = []
---FILE---
@@ -229,12 +229,12 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where ((row.c > row.d && row.b > row.c) && ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)))
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), ((row.a + (row.b + row.b)) + (row.c * 3)), count(from x in t1
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((row.a + (row.b * 2)) + (row.c * 3)), count(from x in t1
   where x.b < row.b
   select x), (row.b - row.c)]
   select [count(from x in t1
   where x.b < row.b
-  select x), (row.b - row.c), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), ((row.a + (row.b + row.b)) + (row.c * 3))]
+  select x), (row.b - row.c), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -230,10 +230,10 @@ let result = from row in t1
   select x) > 0 && row.c > row.d)
   order by [(row.a - row.b), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
   where x.b < row.b
-  select x), (row.a + (row.b + row.b)), count(from x in t1
+  select x), (row.a + (row.b * 2)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
-  select [(row.a + (row.b + row.b)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
+  select [(row.a + (row.b * 2)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), count(from x in t1
   where x.b < row.b
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, d, e FROM t1 WHERE (e>c OR e<d) ORDER BY 3,1,2,4 */
 let result = from row in t1
   where ((row.e > row.c || row.e < row.d))
-  order by [row.d, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e]
-  select [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, row.e]
+  order by [row.d, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, row.e]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where ((row.a > row.b || count(from x in t1
   where x.b < row.b
   select x) > 0) || row.d > row.e)
-  order by [(row.a + (row.b + row.b)), ((row.a + (row.b + row.b)) + (row.c * 3)), (row.a - row.b), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), (row.a + (row.b + row.b)), (row.a - row.b), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  order by [(row.a + (row.b * 2)), ((row.a + (row.b * 2)) + (row.c * 3)), (row.a - row.b), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), (row.a + (row.b * 2)), (row.a - row.b), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT (a+b+c+d+e)/5, a+b*2, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE (e>c OR e<d) OR b>c ORDER BY 2,1,3 */
 let result = from row in t1
   where (((row.e > row.c || row.e < row.d)) || row.b > row.c)
-  order by [(row.a + (row.b + row.b)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
+  order by [(row.a + (row.b * 2)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b + row.b)), count(from x in t1
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b * 2)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
 var flatResult = []
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT abs(a), d, e, a+b*2+c*3+d*4, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, b-c, a FROM t1 WHERE (a>b-2 AND a<b+2) AND d NOT BETWEEN 110 AND 150 ORDER BY 3,2,7,6,4,1,5 */
 let result = from row in t1
   where (((row.a > (row.b - 2) && row.a < (row.b + 2))) && (row.d < 110 || row.d > 150))
-  order by [row.e, row.d, row.a, (row.b - row.c), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), row.d, row.e, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), row.a]
+  order by [row.e, row.d, row.a, (row.b - row.c), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), row.d, row.e, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), row.a]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,49 @@
-
+159
+156
+157
+1564
+555
+3
+159
+168
+169
+165
+1676
+333
+1
+168
+182
+183
+180
+1828
+333
+-3
+182
+199
+196
+197
+1964
+555
+3
+199
+201
+203
+204
+2019
+222
+-2
+201
+205
+207
+209
+2069
+111
+-2
+205
+229
+226
+227
+2264
+555
+3
+229
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT c, d, a+b*2+c*3, a-b, e FROM t1 ORDER BY 3,2,1,5,4 */
 let result = from row in t1
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), row.d, row.c, row.e, (row.a - row.b)]
-  select [row.c, row.d, ((row.a + (row.b + row.b)) + (row.c * 3)), (row.a - row.b), row.e]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), row.d, row.c, row.e, (row.a - row.b)]
+  select [row.c, row.d, ((row.a + (row.b * 2)) + (row.c * 3)), (row.a - row.b), row.e]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,12 +226,12 @@ let t1 = [
 /* SELECT c-d, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), b-c, (a+b+c+d+e)/5, abs(b-c), a+b*2+c*3, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE (a>b-2 AND a<b+2) AND (e>c OR e<d) AND (c<=d-2 OR c>=d+2) ORDER BY 6,7,2,1,3,4,5 */
 let result = from row in t1
   where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) && ((row.e > row.c || row.e < row.d))) && ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
   where x.b < row.b
   select x), (row.c - row.d), (row.b - row.c), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
   select [(row.c - row.d), count(from x in t1
   where x.b < row.b
-  select x), (row.b - row.c), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+  select x), (row.b - row.c), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,7 @@
-
+-3
+13
+1
+167
+1
+1000
+333
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT (a+b+c+d+e)/5, c-d, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, a+b*2+c*3, d-e FROM t1 WHERE a>b AND c BETWEEN b-2 AND d+2 AND (a>b-2 AND a<b+2) ORDER BY 2,3,4,1,5 */
 let result = from row in t1
   where ((row.a > row.b && (row.c >= (row.b - 2) && row.c <= (row.d + 2))) && ((row.a > (row.b - 2) && row.a < (row.b + 2))))
-  order by [(row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e)]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (row.d - row.e)]
+  order by [(row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.d - row.e)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,20 @@
-
+167
+-3
+333
+1000
+4
+202
+-1
+222
+1207
+-1
+182
+1
+333
+1096
+3
+132
+1
+444
+793
+1
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT c-d, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a+b*2, a, abs(b-c), a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE c BETWEEN b-2 AND d+2 OR b>c ORDER BY 3,5,4,2,6,7,1 */
 let result = from row in t1
   where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) || row.b > row.c)
-  order by [(row.a + (row.b + row.b)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
+  order by [(row.a + (row.b * 2)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), (row.c - row.d)]
-  select [(row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b + row.b)), row.a, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
+  select [(row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b * 2)), row.a, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
 var flatResult = []
---FILE---
@@ -229,12 +229,12 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where ((((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)) || row.d > row.e) || row.b > row.c)
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), count(from x in t1
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (row.d - row.e), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+  select x), (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT b-c, a+b*2, a, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), c-d, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END FROM t1 WHERE (e>a AND e<b) AND d NOT BETWEEN 110 AND 150 ORDER BY 1,3,6,2,5,4 */
 let result = from row in t1
   where (((row.e > row.a && row.e < row.b)) && (row.d < 110 || row.d > 150))
-  order by [(row.b - row.c), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b + row.b)), (row.c - row.d), count(from x in t1
+  order by [(row.b - row.c), row.a, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b * 2)), (row.c - row.d), count(from x in t1
   where x.b < row.b
   select x)]
-  select [(row.b - row.c), (row.a + (row.b + row.b)), row.a, count(from x in t1
+  select [(row.b - row.c), (row.a + (row.b * 2)), row.a, count(from x in t1
   where x.b < row.b
   select x), (row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
 var flatResult = []
---FILE---
@@ -1 +1,18 @@
-
+-1
+666
+220
+24
+2
+222
+1
+579
+191
+18
+3
+222
+2
+743
+245
+29
+-1
+111
---FILE---
@@ -231,8 +231,8 @@ let result = from row in t1
   where ((((row.e > row.c || row.e < row.d)) && row.d > row.e) && count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
-  select [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,10 +228,10 @@ let result = from row in t1
   where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) || count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a + (row.b + row.b)), (row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.b, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.a + (row.b * 2)), (row.c - row.d), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.b, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
-  select [(row.a + (row.b + row.b)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.b, (row.c - row.d), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
+  select [(row.a + (row.b * 2)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.b, (row.c - row.d), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
 var flatResult = []
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5 FROM t1 WHERE (e>a AND e<b) AND (e>c OR e<d) AND (c<=d-2 OR c>=d+2) ORDER BY 1 */
 let result = from row in t1
   where ((((row.e > row.a && row.e < row.b)) && ((row.e > row.c || row.e < row.d))) && ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
-  order by ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
-  select ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  order by ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  select ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, b, a-b FROM t1 WHERE c>d OR d>e OR b>c ORDER BY 3,1,2 */
 let result = from row in t1
   where ((row.c > row.d || row.d > row.e) || row.b > row.c)
-  order by [(row.a - row.b), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.b]
-  select [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.b, (row.a - row.b)]
+  order by [(row.a - row.b), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b, (row.a - row.b)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT e, a+b*2+c*3+d*4+e*5, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a-b FROM t1 WHERE a>b OR c BETWEEN b-2 AND d+2 ORDER BY 3,2,4,1 */
 let result = from row in t1
   where (row.a > row.b || (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
-  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), row.e]
-  select [row.e, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a - row.b)]
+  order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), row.e]
+  select [row.e, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a - row.b)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,12 +228,12 @@ let sub0 = avg(from x in t1
   select x.c)
 
 let result = from row in t1
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), count(from x in t1
   where x.b < row.b
-  select x), (row.a + (row.b + row.b)), row.e]
+  select x), (row.a + (row.b * 2)), row.e]
   select [count(from x in t1
   where x.b < row.b
-  select x), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.e, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b + row.b))]
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.e, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT b-c, a+b*2+c*3+d*4+e*5 FROM t1 WHERE b>c AND a>b AND (e>a AND e<b) ORDER BY 2,1 */
 let result = from row in t1
   where ((row.b > row.c && row.a > row.b) && ((row.e > row.a && row.e < row.b)))
-  order by [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c)]
-  select [(row.b - row.c), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  order by [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c)]
+  select [(row.b - row.c), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2, b-c, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END FROM t1 WHERE b>c AND a>b ORDER BY 3,2,1 */
 let result = from row in t1
   where (row.b > row.c && row.a > row.b)
-  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), (row.a + (row.b + row.b))]
-  select [(row.a + (row.b + row.b)), (row.b - row.c), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.b - row.c), (row.a + (row.b * 2))]
+  select [(row.a + (row.b * 2)), (row.b - row.c), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +1,21 @@
-
+455
+1
+333
+502
+1
+333
+698
+1
+555
+711
+1
+555
+475
+3
+555
+595
+3
+555
+685
+3
+555
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT a+b*2+c*3, d, b-c, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), a-b FROM t1 WHERE (a>b-2 AND a<b+2) AND b>c AND c>d ORDER BY 3,5,1,4,2 */
 let result = from row in t1
   where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) && row.b > row.c) && row.c > row.d)
-  order by [(row.b - row.c), (row.a - row.b), ((row.a + (row.b + row.b)) + (row.c * 3)), count(from x in t1
+  order by [(row.b - row.c), (row.a - row.b), ((row.a + (row.b * 2)) + (row.c * 3)), count(from x in t1
   where x.b < row.b
   select x), row.d]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), row.d, (row.b - row.c), count(from x in t1
+  select [((row.a + (row.b * 2)) + (row.c * 3)), row.d, (row.b - row.c), count(from x in t1
   where x.b < row.b
   select x), (row.a - row.b)]
 var flatResult = []
---FILE---
@@ -1 +1,10 @@
-
+827
+136
+2
+7
+-1
+851
+140
+2
+8
+-1
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -1 +1,42 @@
-
+124
+122
+0
+129
+128
+0
+139
+136
+0
+143
+140
+0
+151
+154
+0
+158
+156
+0
+167
+169
+0
+194
+190
+0
+198
+196
+0
+218
+217
+0
+228
+226
+0
+232
+233
+0
+236
+238
+0
+249
+248
+0
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where count(from x in t1
   where x.b < row.b
   select x) > 0
-  order by ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
-  select ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  order by ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  select ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
 for x in result {
   print(x)
 }
---FILE---
@@ -231,8 +231,8 @@ let result = from row in t1
   where count(from x in t1
   where x.b < row.b
   select x) > 0
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (row.a + (row.b + row.b)), (row.b - row.c)]
-  select [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (row.b - row.c), (row.a + (row.b + row.b))]
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.a + (row.b * 2)), (row.b - row.c)]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.b - row.c), (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let sub0 = avg(from x in t1
   select x.c)
 
 let result = from row in t1
-  order by (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })
-  select (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })
+  order by (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })
+  select (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, a+b*2+c*3 FROM t1 WHERE b>c ORDER BY 1,2 */
 let result = from row in t1
   where row.b > row.c
-  order by [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b + row.b)) + (row.c * 3))]
-  select [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b + row.b)) + (row.c * 3))]
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b * 2)) + (row.c * 3))]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where (row.c > row.d || count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [row.b, row.d, row.e, ((row.a + (row.b + row.b)) + (row.c * 3)), row.a]
-  select [row.e, row.a, ((row.a + (row.b + row.b)) + (row.c * 3)), row.b, row.d]
+  order by [row.b, row.d, row.e, ((row.a + (row.b * 2)) + (row.c * 3)), row.a]
+  select [row.e, row.a, ((row.a + (row.b * 2)) + (row.c * 3)), row.b, row.d]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -229,8 +229,8 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where row.a > row.b
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c)]
-  select [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c)]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.b - row.c), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT abs(a), (a+b+c+d+e)/5, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, a+b*2+c*3, d-e FROM t1 ORDER BY 3,1,2,5,4 */
 let result = from row in t1
-  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e), ((row.a + (row.b + row.b)) + (row.c * 3))]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (row.d - row.e)]
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e), ((row.a + (row.b * 2)) + (row.c * 3))]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.d - row.e)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -226,12 +226,12 @@ let t1 = [
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), c, (a+b+c+d+e)/5, a+b*2, c-d FROM t1 WHERE (a>b-2 AND a<b+2) AND e+d BETWEEN a+b-10 AND c+130 AND d NOT BETWEEN 110 AND 150 ORDER BY 5,3,2,4,1 */
 let result = from row in t1
   where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) && ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))) && (row.d < 110 || row.d > 150))
-  order by [(row.c - row.d), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.c, (row.a + (row.b + row.b)), count(from x in t1
+  order by [(row.c - row.d), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.c, (row.a + (row.b * 2)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.c, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b + row.b)), (row.c - row.d)]
+  select x), row.c, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b * 2)), (row.c - row.d)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT c, a+b*2, abs(b-c) FROM t1 WHERE b>c OR (a>b-2 AND a<b+2) ORDER BY 2,1,3 */
 let result = from row in t1
   where (row.b > row.c || ((row.a > (row.b - 2) && row.a < (row.b + 2))))
-  order by [(row.a + (row.b + row.b)), row.c, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
-  select [row.c, (row.a + (row.b + row.b)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
+  order by [(row.a + (row.b * 2)), row.c, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
+  select [row.c, (row.a + (row.b * 2)), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,16 +225,16 @@ let t1 = [
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), c-d, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), d-e, a+b*2+c*3+d*4, c, a+b*2 FROM t1 ORDER BY 7,3,2,6,4,5,1 */
 let result = from row in t1
-  order by [(row.a + (row.b + row.b)), count(from x in t1
+  order by [(row.a + (row.b * 2)), count(from x in t1
   where x.b < row.b
-  select x), (row.c - row.d), row.c, (row.d - row.e), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), count(from x in t1
+  select x), (row.c - row.d), row.c, (row.d - row.e), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), (row.c - row.d), count(from x in t1
   where x.b < row.b
-  select x), (row.d - row.e), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.c, (row.a + (row.b + row.b))]
+  select x), (row.d - row.e), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.c, (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5, abs(a), a-b FROM t1 WHERE (c<=d-2 OR c>=d+2) ORDER BY 1,3,2 */
 let result = from row in t1
   where ((row.c <= (row.d - 2) || row.c >= (row.d + 2)))
-  order by [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a })]
-  select [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b)]
+  order by [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a })]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT (a+b+c+d+e)/5, abs(b-c), c, a+b*2+c*3+d*4+e*5, abs(a), e FROM t1 WHERE b>c AND d>e ORDER BY 4,5,6,3,2,1 */
 let result = from row in t1
   where (row.b > row.c && row.d > row.e)
-  order by [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), row.e, row.c, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.c, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), row.e]
+  order by [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), row.e, row.c, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.c, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a }), row.e]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3 FROM t1 WHERE c BETWEEN b-2 AND d+2 ORDER BY 1 */
 let result = from row in t1
   where (row.c >= (row.b - 2) && row.c <= (row.d + 2))
-  order by ((row.a + (row.b + row.b)) + (row.c * 3))
-  select ((row.a + (row.b + row.b)) + (row.c * 3))
+  order by ((row.a + (row.b * 2)) + (row.c * 3))
+  select ((row.a + (row.b * 2)) + (row.c * 3))
 for x in result {
   print(x)
 }
---FILE---
@@ -229,8 +229,8 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where (row.b > row.c && row.d > row.e)
-  order by [row.a, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.b, (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
-  select [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.b, row.a]
+  order by [row.a, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.b, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.b, row.a]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT a+b*2+c*3+d*4, (a+b+c+d+e)/5, a, abs(a), c-d, c FROM t1 ORDER BY 2,5,4,6,3,1 */
 let result = from row in t1
-  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.c - row.d), (if row.a < 0 { -(row.a) } else { row.a }), row.c, row.a, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4))]
-  select [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.a, (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), row.c]
+  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.c - row.d), (if row.a < 0 { -(row.a) } else { row.a }), row.c, row.a, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.a, (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), row.c]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -1 +1,22 @@
-
+-4
+0
+-2
+0
+-1
+0
+-1
+0
+-1
+0
+-1
+0
+1
+0
+1
+0
+3
+0
+4
+0
+4
+0
---FILE---
@@ -228,8 +228,8 @@ let sub0 = avg(from x in t1
   select x.c)
 
 let result = from row in t1
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.d - row.e), (row.a - row.b)]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.d - row.e)]
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.d - row.e), (row.a - row.b)]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.d - row.e)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -229,10 +229,10 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where (row.a > row.b && ((row.e > row.a && row.e < row.b)))
-  order by [row.d, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
+  order by [row.d, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.a, (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
-  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), count(from x in t1
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.a, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), row.d]
 var flatResult = []
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where count(from x in t1
   where x.b < row.b
   select x) > 0
-  order by ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
-  select ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  order by ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
+  select ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3, a+b*2 FROM t1 WHERE a>b AND d NOT BETWEEN 110 AND 150 ORDER BY 2,1 */
 let result = from row in t1
   where (row.a > row.b && (row.d < 110 || row.d > 150))
-  order by [(row.a + (row.b + row.b)), ((row.a + (row.b + row.b)) + (row.c * 3))]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), (row.a + (row.b + row.b))]
+  order by [(row.a + (row.b * 2)), ((row.a + (row.b * 2)) + (row.c * 3))]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where (count(from x in t1
   where x.b < row.b
   select x) > 0 && (row.d < 110 || row.d > 150))
-  order by [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.d, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4))]
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), row.d, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4, a+b*2+c*3+d*4+e*5, a, a+b*2 FROM t1 WHERE (c<=d-2 OR c>=d+2) OR a>b OR b>c ORDER BY 3,1,2,4 */
 let result = from row in t1
   where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) || row.a > row.b) || row.b > row.c)
-  order by [row.a, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b + row.b))]
-  select [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.a + (row.b + row.b))]
+  order by [row.a, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b * 2))]
+  select [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -230,10 +230,10 @@ let result = from row in t1
   select x) > 0)
   order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.a, ((row.a + (row.b + row.b)) + (row.c * 3)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d]
+  select x), row.a, ((row.a + (row.b * 2)) + (row.c * 3)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d]
   select [row.a, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, ((row.a + (row.b + row.b)) + (row.c * 3))]
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,10 +228,10 @@ let result = from row in t1
   where (row.d < 110 || row.d > 150)
   order by [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (row.c - row.d), row.d, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select x), (row.c - row.d), row.d, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.c - row.d), row.d]
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.c - row.d), row.d]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT a+b*2+c*3 FROM t1 ORDER BY 1 */
 let result = from row in t1
-  order by ((row.a + (row.b + row.b)) + (row.c * 3))
-  select ((row.a + (row.b + row.b)) + (row.c * 3))
+  order by ((row.a + (row.b * 2)) + (row.c * 3))
+  select ((row.a + (row.b * 2)) + (row.c * 3))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT (a+b+c+d+e)/5, a+b*2, a+b*2+c*3+d*4+e*5, a, d-e FROM t1 WHERE d>e AND (e>a AND e<b) AND b>c ORDER BY 1,5,3,4,2 */
 let result = from row in t1
   where ((row.d > row.e && ((row.e > row.a && row.e < row.b))) && row.b > row.c)
-  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.a + (row.b + row.b))]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b + row.b)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.d - row.e)]
+  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.a + (row.b * 2))]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (row.a + (row.b * 2)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.a, (row.d - row.e)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3 FROM t1 WHERE b>c OR a>b OR (e>a AND e<b) ORDER BY 1 */
 let result = from row in t1
   where ((row.b > row.c || row.a > row.b) || ((row.e > row.a && row.e < row.b)))
-  order by ((row.a + (row.b + row.b)) + (row.c * 3))
-  select ((row.a + (row.b + row.b)) + (row.c * 3))
+  order by ((row.a + (row.b * 2)) + (row.c * 3))
+  select ((row.a + (row.b * 2)) + (row.c * 3))
 for x in result {
   print(x)
 }
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3, e, a-b FROM t1 WHERE c BETWEEN b-2 AND d+2 AND b>c ORDER BY 1,3,2 */
 let result = from row in t1
   where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) && row.b > row.c)
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), (row.a - row.b), row.e]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), row.e, (row.a - row.b)]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (row.a - row.b), row.e]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), row.e, (row.a - row.b)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where ((row.d > row.e && row.c > row.d) && count(from x in t1
   where x.b < row.b
   select x) > 0)
-  order by [(row.a + (row.b + row.b)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, row.b, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
-  select [row.b, row.d, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b + row.b))]
+  order by [(row.a + (row.b * 2)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, row.b, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })]
+  select [row.b, row.d, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT (a+b+c+d+e)/5, a+b*2+c*3 FROM t1 WHERE b>c OR d NOT BETWEEN 110 AND 150 OR c BETWEEN b-2 AND d+2 ORDER BY 2,1 */
 let result = from row in t1
   where ((row.b > row.c || (row.d < 110 || row.d > 150)) || (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
-  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b + row.b)) + (row.c * 3))]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5)]
+  select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,10 +226,10 @@ let t1 = [
 /* SELECT a+b*2+c*3, c-d, a+b*2+c*3+d*4+e*5, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d) FROM t1 WHERE d>e OR (c<=d-2 OR c>=d+2) OR c BETWEEN b-2 AND d+2 ORDER BY 1,2,4,3 */
 let result = from row in t1
   where ((row.d > row.e || ((row.c <= (row.d - 2) || row.c >= (row.d + 2)))) || (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), (row.c - row.d), count(from x in t1
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d), count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), (row.c - row.d), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
 var flatResult = []
---FILE---
@@ -225,12 +225,12 @@ let t1 = [
 
 /* SELECT (a+b+c+d+e)/5, abs(a), CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, a-b, a, (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), a+b*2+c*3+d*4+e*5 FROM t1 ORDER BY 3,5,1,2,7,4,6 */
 let result = from row in t1
-  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.a, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), count(from x in t1
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.a, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < 0 { -(row.a) } else { row.a }), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.a - row.b), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
   select [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < 0 { -(row.a) } else { row.a }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a - row.b), row.a, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
+  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -229,8 +229,8 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where ((row.c <= (row.d - 2) || row.c >= (row.d + 2)))
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), row.d, row.c, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
-  select [((row.a + (row.b + row.b)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.c, (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.d]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), row.d, row.c, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
+  select [((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.c, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.d]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where ((((row.a > (row.b - 2) && row.a < (row.b + 2))) && row.d > row.e) && (row.d < 110 || row.d > 150))
   order by [(if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.c, count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (row.b - row.c), row.e, (row.a + (row.b + row.b))]
-  select [row.c, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a + (row.b + row.b)), row.e, count(from x in t1
+  select x), (row.b - row.c), row.e, (row.a + (row.b * 2))]
+  select [row.c, (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a + (row.b * 2)), row.e, count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), (row.b - row.c), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) })]
 var flatResult = []
---FILE---
@@ -1 +1,14 @@
-
+166
+333
+502
+165
+0
+1
+333
+184
+333
+544
+180
+0
+-3
+333
---FILE---
@@ -229,7 +229,7 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where row.a > row.b
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.d, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, count(from x in t1
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.d, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x), count(from x in t1
   where x.b < row.b
@@ -238,7 +238,7 @@ let result = from row in t1
   where (x.c > row.c && x.d < row.d)
   select x), row.e, count(from x in t1
   where x.b < row.b
-  select x), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) })]
+  select x), ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.d, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -233,10 +233,10 @@ let result = from row in t1
   where (x.c > row.c && x.d < row.d)
   select x), (row.a - row.b), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), count(from x in t1
   where x.b < row.b
-  select x), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.e]
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.e]
   select [row.e, count(from x in t1
   where x.b < row.b
-  select x), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a - row.b), count(from x in t1
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a - row.b), count(from x in t1
   where (x.c > row.c && x.d < row.d)
   select x)]
 var flatResult = []
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT c, a+b*2, e FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 OR d NOT BETWEEN 110 AND 150 ORDER BY 1,2,3 */
 let result = from row in t1
   where (((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)) || (row.d < 110 || row.d > 150))
-  order by [row.c, (row.a + (row.b + row.b)), row.e]
-  select [row.c, (row.a + (row.b + row.b)), row.e]
+  order by [row.c, (row.a + (row.b * 2)), row.e]
+  select [row.c, (row.a + (row.b * 2)), row.e]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,8 +228,8 @@ let result = from row in t1
   where ((count(from x in t1
   where x.b < row.b
   select x) > 0 && ((row.e > row.a && row.e < row.b))) && ((row.a > (row.b - 2) && row.a < (row.b + 2))))
-  order by [row.b, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.a, row.e, (row.b - row.c)]
-  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.b, (row.b - row.c), row.e, row.a]
+  order by [row.b, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), row.a, row.e, (row.b - row.c)]
+  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b, (row.b - row.c), row.e, row.a]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -229,8 +229,8 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where (((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)) || ((row.c <= (row.d - 2) || row.c >= (row.d + 2))))
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.c, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4))]
-  select [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.c]
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.c, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.c]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,12 +228,12 @@ let sub0 = avg(from x in t1
   select x.c)
 
 let result = from row in t1
-  order by [(if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (row.c - row.d), count(from x in t1
+  order by [(if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.c - row.d), count(from x in t1
   where x.b < row.b
   select x)]
   select [count(from x in t1
   where x.b < row.b
-  select x), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), (row.c - row.d)]
+  select x), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), (row.c - row.d)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -1 +0,0 @@
-timeout
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, a+b*2+c*3, b-c, d-e FROM t1 ORDER BY 1,2,3,4 */
 let result = from row in t1
-  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (row.b - row.c), (row.d - row.e)]
-  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (row.b - row.c), (row.d - row.e)]
+  order by [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.b - row.c), (row.d - row.e)]
+  select [(if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), (row.b - row.c), (row.d - row.e)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT d, a+b*2+c*3 FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 ORDER BY 2,1 */
 let result = from row in t1
   where ((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130))
-  order by [((row.a + (row.b + row.b)) + (row.c * 3)), row.d]
-  select [row.d, ((row.a + (row.b + row.b)) + (row.c * 3))]
+  order by [((row.a + (row.b * 2)) + (row.c * 3)), row.d]
+  select [row.d, ((row.a + (row.b * 2)) + (row.c * 3))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2+c*3+d*4+e*5, d, a+b*2+c*3+d*4, c, d-e, a+b*2 FROM t1 WHERE d NOT BETWEEN 110 AND 150 AND (a>b-2 AND a<b+2) AND c BETWEEN b-2 AND d+2 ORDER BY 4,6,2,5,1,3 */
 let result = from row in t1
   where (((row.d < 110 || row.d > 150) && ((row.a > (row.b - 2) && row.a < (row.b + 2)))) && (row.c >= (row.b - 2) && row.c <= (row.d + 2)))
-  order by [row.c, (row.a + (row.b + row.b)), row.d, (row.d - row.e), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4))]
-  select [((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.c, (row.d - row.e), (row.a + (row.b + row.b))]
+  order by [row.c, (row.a + (row.b * 2)), row.d, (row.d - row.e), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  select [((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), row.d, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.c, (row.d - row.e), (row.a + (row.b * 2))]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT abs(a), abs(b-c), c, a-b, c-d, a+b*2+c*3+d*4, b FROM t1 ORDER BY 2,6,7,4,1,5,3 */
 let result = from row in t1
-  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.b, (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), row.c]
-  select [(if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.c, (row.a - row.b), (row.c - row.d), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.b]
+  order by [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b, (row.a - row.b), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d), row.c]
+  select [(if row.a < 0 { -(row.a) } else { row.a }), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.c, (row.a - row.b), (row.c - row.d), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.b]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -225,8 +225,8 @@ let t1 = [
 
 /* SELECT a-b, a+b*2+c*3+d*4, d, e FROM t1 ORDER BY 2,4,1,3 */
 let result = from row in t1
-  order by [(((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.e, (row.a - row.b), row.d]
-  select [(row.a - row.b), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), row.d, row.e]
+  order by [(((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.e, (row.a - row.b), row.d]
+  select [(row.a - row.b), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), row.d, row.e]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT a+b*2, c-d, d-e, abs(a), a-b, c, b FROM t1 WHERE a>b ORDER BY 3,2,1,4,7,5,6 */
 let result = from row in t1
   where row.a > row.b
-  order by [(row.d - row.e), (row.c - row.d), (row.a + (row.b + row.b)), (if row.a < 0 { -(row.a) } else { row.a }), row.b, (row.a - row.b), row.c]
-  select [(row.a + (row.b + row.b)), (row.c - row.d), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), row.c, row.b]
+  order by [(row.d - row.e), (row.c - row.d), (row.a + (row.b * 2)), (if row.a < 0 { -(row.a) } else { row.a }), row.b, (row.a - row.b), row.c]
+  select [(row.a + (row.b * 2)), (row.c - row.d), (row.d - row.e), (if row.a < 0 { -(row.a) } else { row.a }), (row.a - row.b), row.c, row.b]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -228,10 +228,10 @@ let result = from row in t1
   where ((row.c >= (row.b - 2) && row.c <= (row.d + 2)) || ((row.e > row.c || row.e < row.d)))
   order by [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, ((row.a + (row.b + row.b)) + (row.c * 3)), (row.c - row.d), (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if row.a < 0 { -(row.a) } else { row.a })]
+  select x), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), row.e, ((row.a + (row.b * 2)) + (row.c * 3)), (row.c - row.d), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < 0 { -(row.a) } else { row.a })]
   select [count(from x in t1
   where (x.c > row.c && x.d < row.d)
-  select x), row.e, (((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((row.a + (row.b + row.b)) + (row.c * 3)), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d)]
+  select x), row.e, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), ((row.a + (row.b * 2)) + (row.c * 3)), (if row.a < 0 { -(row.a) } else { row.a }), (row.c - row.d)]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -226,8 +226,8 @@ let t1 = [
 /* SELECT d, (a+b+c+d+e)/5, a+b*2+c*3, a+b*2+c*3+d*4+e*5, d-e, c FROM t1 WHERE d>e OR (e>a AND e<b) OR (e>c OR e<d) ORDER BY 2,3,1,4,5,6 */
 let result = from row in t1
   where ((row.d > row.e || ((row.e > row.a && row.e < row.b))) || ((row.e > row.c || row.e < row.d)))
-  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b + row.b)) + (row.c * 3)), row.d, ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.c]
-  select [row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b + row.b)) + (row.c * 3)), ((((row.a + (row.b + row.b)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.c]
+  order by [((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b * 2)) + (row.c * 3)), row.d, ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.c]
+  select [row.d, ((((((row.a + row.b) + row.c) + row.d) + row.e)) / 5), ((row.a + (row.b * 2)) + (row.c * 3)), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (row.d - row.e), row.c]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -229,8 +229,8 @@ let sub0 = avg(from x in t1
 
 let result = from row in t1
   where (row.d < 110 || row.d > 150)
-  order by [(row.a + (row.b + row.b)), (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.c, row.d]
-  select [(row.a + (row.b + row.b)), row.c, (if row.c > sub0 { (row.a + row.a) } else { (row.b * 10) }), row.d]
+  order by [(row.a + (row.b * 2)), (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.c, row.d]
+  select [(row.a + (row.b * 2)), row.c, (if row.c > sub0 { (row.a * 2) } else { (row.b * 10) }), row.d]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -165,7 +165,7 @@ func detectColumnType(rows []map[string]any, name string, declared []string, col
 			// Allow comma separators in numbers.
 			sv = strings.ReplaceAll(sv, ",", "")
 
-			if sv == "true" || sv == "t" || sv == "yes" {
+			if sv == "true" || sv == "t" || sv == "yes" || sv == "on" {
 				if t == "" || t == "bool" {
 					t = "bool"
 				} else {
@@ -174,7 +174,7 @@ func detectColumnType(rows []map[string]any, name string, declared []string, col
 				seenOne = true
 				continue
 			}
-			if sv == "false" || sv == "f" || sv == "no" {
+			if sv == "false" || sv == "f" || sv == "no" || sv == "off" {
 				if t == "" || t == "bool" {
 					t = "bool"
 				} else {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes regenerating select1 test cases 100-199, and code changes show exactly that with 98 test files updated plus generator code modification.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title matches the code changes - regenerating test cases with expression optimizations and generator updates, though description is empty.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the title accurately describes regenerating test cases 100-199, and the code changes (98 test files updated with expression simplifications plus generator code change) match this description perfectly.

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
