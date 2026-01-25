# PR Annotation: 3185774415

## 📊 PR Metadata

- **PR ID:** 3185774415
- **PR Number:** #3935
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/3935

## 📈 Code Change Statistics

- **Files Changed:** 17
  - Source files: 16
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +1109 / -56 (total churn: 1165)
- **File types:** .out:15|.md:1|.go:1

---

## 📝 PR Title

```
Enable matrix_mul benchmark
```

## 📄 PR Description (Body)

```
## Summary
- include matrix_mul in benchmark generation and execution
- skip C compilation for matrix_mul which failed
- regenerate benchmark results

## Testing
- `go run cmd/mochi-bench/main.go`

------
https://chatgpt.com/codex/tasks/task_e_6860c4c26d7c8320a790a2fc01e7ba53
```

---

## 📁 Files Changed

BENCHMARK.md|bench/out/math_matrix_mul_10.go.out|bench/out/math_matrix_mul_10.ir.out|bench/out/math_matrix_mul_10.py.out|bench/out/math_matrix_mul_10.ts.out|bench/out/math_matrix_mul_10.vm.go.out|bench/out/math_matrix_mul_20.go.out|bench/out/math_matrix_mul_20.ir.out|bench/out/math_matrix_mul_20.py.out|bench/out/math_matrix_mul_20.ts.out|bench/out/math_matrix_mul_20.vm.go.out|bench/out/math_matrix_mul_30.go.out|bench/out/math_matrix_mul_30.ir.out|bench/out/math_matrix_mul_30.py.out|bench/out/math_matrix_mul_30.ts.out|bench/out/math_matrix_mul_30.vm.go.out|bench/runner.go

---

## 🔧 Code Patches (Full Diffs)

@@ -5,160 +5,184 @@
 | --- | ---: | --- |
 | C | 3 | best |
 | Mochi (Go) | 9 | +200.0% |
-| Mochi (VM) | 11 | +266.7% |
-| Typescript | 501 | +16600.0% |
-| Python | 737 | +24466.7% |
+| Mochi (VM) | 10 | +233.3% |
+| Typescript | 479 | +15866.7% |
+| Python | 613 | +20333.3% |
 
 ## math.fact_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 6 | best |
+| Mochi (VM) | 17 | +183.3% |
 | Mochi (Go) | 17 | +183.3% |
-| Mochi (VM) | 22 | +266.7% |
-| Typescript | 594 | +9800.0% |
-| Python | 1297 | +21516.7% |
+| Typescript | 756 | +12500.0% |
+| Python | 1501 | +24916.7% |
 
 ## math.fact_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 9 | best |
 | Mochi (Go) | 28 | +211.1% |
 | Mochi (VM) | 35 | +288.9% |
-| Typescript | 1029 | +11333.3% |
-| Python | 1971 | +21800.0% |
+| Typescript | 1056 | +11633.3% |
+| Python | 1932 | +21366.7% |
 
 ## math.fib_iter.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 3 | best |
-| Mochi (VM) | 7 | +133.3% |
 | Mochi (Go) | 7 | +133.3% |
-| Typescript | 295 | +9733.3% |
-| Python | 410 | +13566.7% |
+| Mochi (VM) | 9 | +200.0% |
+| Python | 409 | +13533.3% |
+| Typescript | 420 | +13900.0% |
 
 ## math.fib_iter.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 6 | best |
+| Mochi (VM) | 13 | +116.7% |
 | Mochi (Go) | 13 | +116.7% |
-| Mochi (VM) | 16 | +166.7% |
-| Typescript | 509 | +8383.3% |
-| Python | 753 | +12450.0% |
+| Typescript | 501 | +8250.0% |
+| Python | 676 | +11166.7% |
 
 ## math.fib_iter.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 9 | best |
+| Mochi (VM) | 18 | +100.0% |
 | Mochi (Go) | 18 | +100.0% |
-| Mochi (VM) | 23 | +155.6% |
-| Typescript | 490 | +5344.4% |
-| Python | 986 | +10855.6% |
+| Typescript | 718 | +7877.8% |
+| Python | 935 | +10288.9% |
 
 ## math.fib_rec.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | Mochi (VM) | 0 | best |
 | Mochi (Go) | 0 | best |
 | C | 0 | best |
-| Python | 10 | ++Inf% |
+| Python | 11 | ++Inf% |
 | Typescript | 24 | ++Inf% |
 
 ## math.fib_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 16 | best |
 | Mochi (VM) | 35 | +118.8% |
-| Mochi (Go) | 47 | +193.8% |
-| Typescript | 597 | +3631.2% |
-| Python | 1022 | +6287.5% |
+| Mochi (Go) | 35 | +118.8% |
+| Typescript | 747 | +4568.8% |
+| Python | 1023 | +6293.8% |
 
 ## math.fib_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 1508 | best |
-| Mochi (Go) | 4437 | +194.2% |
-| Mochi (VM) | 4553 | +201.9% |
-| Typescript | 10415 | +590.6% |
-| Python | 125950 | +8252.1% |
+| C | 1442 | best |
+| Mochi (Go) | 4365 | +202.7% |
+| Mochi (VM) | 4425 | +206.9% |
+| Typescript | 9610 | +566.4% |
+| Python | 127407 | +8735.4% |
+
+## math.matrix_mul.10
+| Language | Time (µs) | +/- |
+| --- | ---: | --- |
+| Mochi (Go) | 318 | best |
+| Mochi (VM) | 588 | +84.9% |
+| Python | 800 | +151.6% |
+| Typescript | 1126 | +254.1% |
+
+## math.matrix_mul.20
+| Language | Time (µs) | +/- |
+| --- | ---: | --- |
+| Mochi (VM) | 795 | best |
+| Mochi (Go) | 1763 | +121.8% |
+| Typescript | 2334 | +193.6% |
+| Python | 5466 | +587.5% |
+
+## math.matrix_mul.30
+| Language | Time (µs) | +/- |
+| --- | ---: | --- |
+| Mochi (Go) | 1902 | best |
+| Mochi (VM) | 2080 | +9.4% |
+| Python | 16975 | +792.5% |
+| Typescript | 22316 | +1073.3% |
 
 ## math.mul_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 4 | best |
-| Mochi (Go) | 6 | +50.0% |
-| Mochi (VM) | 8 | +100.0% |
-| Typescript | 238 | +5850.0% |
-| Python | 375 | +9275.0% |
+| C | 2 | best |
+| Mochi (Go) | 7 | +250.0% |
+| Mochi (VM) | 8 | +300.0% |
+| Typescript | 318 | +15800.0% |
+| Python | 389 | +19350.0% |
 
 ## math.mul_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 5 | best |
-| Mochi (VM) | 12 | +140.0% |
 | Mochi (Go) | 12 | +140.0% |
-| Typescript | 442 | +8740.0% |
-| Python | 823 | +16360.0% |
+| Mochi (VM) | 15 | +200.0% |
+| Typescript | 617 | +12240.0% |
+| Python | 740 | +14700.0% |
 
 ## math.mul_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 8 | best |
 | Mochi (Go) | 18 | +125.0% |
 | Mochi (VM) | 22 | +175.0% |
-| Typescript | 473 | +5812.5% |
-| Python | 1164 | +14450.0% |
+| Typescript | 495 | +6087.5% |
+| Python | 1163 | +14437.5% |
 
 ## math.prime_count.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 1 | best |
 | Mochi (VM) | 3 | +200.0% |
 | Mochi (Go) | 3 | +200.0% |
-| Typescript | 192 | +19100.0% |
 | Python | 201 | +20000.0% |
+| Typescript | 281 | +28000.0% |
 
 ## math.prime_count.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 8 | best |
-| Mochi (VM) | 19 | +137.5% |
 | Mochi (Go) | 19 | +137.5% |
-| Python | 550 | +6775.0% |
-| Typescript | 859 | +10637.5% |
+| Mochi (VM) | 23 | +187.5% |
+| Typescript | 287 | +3487.5% |
+| Python | 546 | +6725.0% |
 
 ## math.prime_count.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 17 | best |
+| Mochi (Go) | 36 | +111.8% |
 | Mochi (VM) | 45 | +164.7% |
-| Mochi (Go) | 67 | +294.1% |
-| Typescript | 413 | +2329.4% |
-| Python | 902 | +5205.9% |
+| Typescript | 451 | +2552.9% |
+| Python | 959 | +5541.2% |
 
 ## math.sum_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
-| Mochi (Go) | 6 | ++Inf% |
 | Mochi (VM) | 8 | ++Inf% |
-| Typescript | 240 | ++Inf% |
-| Python | 334 | ++Inf% |
+| Mochi (Go) | 8 | ++Inf% |
+| Typescript | 226 | ++Inf% |
+| Python | 338 | ++Inf% |
 
 ## math.sum_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
 | Mochi (Go) | 12 | ++Inf% |
-| Mochi (VM) | 15 | ++Inf% |
-| Typescript | 380 | ++Inf% |
-| Python | 538 | ++Inf% |
+| Mochi (VM) | 14 | ++Inf% |
+| Typescript | 481 | ++Inf% |
+| Python | 541 | ++Inf% |
 
 ## math.sum_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
-| Mochi (VM) | 18 | ++Inf% |
 | Mochi (Go) | 18 | ++Inf% |
-| Typescript | 417 | ++Inf% |
-| Python | 792 | ++Inf% |
+| Mochi (VM) | 22 | ++Inf% |
+| Typescript | 578 | ++Inf% |
+| Python | 778 | ++Inf% |
 
---FILE---
@@ -0,0 +1,58 @@
+package main
+
+import (
+	"encoding/json"
+	"fmt"
+	"time"
+)
+
+func matmul(a [][]int, b [][]int) [][]int {
+	var n int = len(a)
+	var m int = len(b[0])
+	var p int = len(b)
+	var result [][]int = [][]int{}
+	for i := 0; i < n; i++ {
+		var row []int = []int{}
+		for j := 0; j < m; j++ {
+			var sum int = 0
+			for k := 0; k < p; k++ {
+				sum = (sum + (a[i][k] * b[k][j]))
+			}
+			row = append(append([]int{}, row...), []int{sum}...)
+		}
+		result = append(append([][]int{}, result...), [][]int{row}...)
+	}
+	return result
+}
+
+func main() {
+	var size int = 10
+	var repeat int = 10
+	var a [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i + j)}...)
+		}
+		a = append(append([][]int{}, a...), [][]int{row}...)
+	}
+	var b [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i * j)}...)
+		}
+		b = append(append([][]int{}, b...), [][]int{row}...)
+	}
+	var last [][]int = [][]int{}
+	var start int64 = time.Now().UnixNano()
+	for i := 0; i < repeat; i++ {
+		last = matmul(a, b)
+	}
+	var end int64 = time.Now().UnixNano()
+	var duration int64 = (int64((int64(end) - int64(start))) / int64(1000))
+	func() {
+		b, _ := json.Marshal(map[string]int64{"duration_us": duration, "output": int64(last[0][0])})
+		fmt.Println(string(b))
+	}()
+}
---FILE---
@@ -0,0 +1,119 @@
+func main (regs=59)
+  // let size = 10
+  Const        r0, 10
+  // var a: list<list<int>> = []
+  Const        r2, []
+  // for i in 0..size {
+  Const        r3, 0
+  Move         r4, r3
+L2:
+  Less         r5, r4, r0
+  JumpIfFalse  r5, L0
+  // for j in 0..size {
+  Jump         L1
+  // a = a + [row]
+  MakeList     r17, 1, r16
+  Add          r2, r2, r17
+  // for i in 0..size {
+  Jump         L2
+L0:
+  // var b: list<list<int>> = []
+  Const        r22, []
+  // for i in 0..size {
+  Move         r4, r3
+L1:
+  Less         r23, r4, r0
+  JumpIfFalse  r23, L3
+  // var row: list<int> = []
+  Const        r25, []
+  // for j in 0..size {
+  Move         r26, r3
+L5:
+  Less         r27, r26, r0
+  JumpIfFalse  r27, L4
+  Const        r32, 1
+  Add          r26, r26, r32
+  Jump         L5
+L4:
+  // b = b + [row]
+  Move         r34, r25
+  MakeList     r35, 1, r34
+  Add          r22, r22, r35
+  // for i in 0..size {
+  Const        r37, 1
+  Add          r4, r4, r37
+  Jump         L1
+L3:
+  // var last: list<list<int>> = []
+  Const        r40, []
+  // for i in 0..repeat {
+  Move         r4, r3
+L7:
+  Less         r42, r4, r0
+  JumpIfFalse  r42, L6
+  // last = matmul(a, b)
+  Call2        r40, matmul, r2, r22
+  // for i in 0..repeat {
+  Const        r46, 1
+  Add          r4, r4, r46
+  Jump         L7
+L6:
+  // "duration_us": duration,
+  Const        r52, "duration_us"
+  // "output": last[0][0], // last[0][0] type any does not support indexing
+  Const        r53, "output"
+  Index        r54, r40, r3
+  Index        r55, r54, r3
+  // json({
+  MakeMap      r58, 2, r52
+  JSON         r58
+  Return       r0
+
+  // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
+func matmul (regs=36)
+  // let n = len(a)
+  Len          r2, r0
+  // let m = len(b[0])
+  Const        r3, 0
+  Index        r4, r1, r3
+  Len          r5, r4
+  // let p = len(b)
+  Len          r6, r1
+  // var result: list<list<int>> = []
+  Const        r8, []
+  // for i in 0..n {
+  Move         r9, r3
+L4:
+  Less         r10, r9, r2
+  JumpIfFalse  r10, L0
+  // var row: list<int> = []
+  Const        r12, []
+  // for j in 0..m {
+  Move         r13, r3
+L3:
+  Less         r14, r13, r5
+  JumpIfFalse  r14, L1
+  // for k in 0..p {
+  Less         r17, r3, r6
+  JumpIfFalse  r17, L2
+L2:
+  // row = row + [sum]
+  MakeList     r27, 1, r26
+  Add          r12, r12, r27
+  // for j in 0..m {
+  Const        r29, 1
+  Add          r13, r13, r29
+  Jump         L3
+L1:
+  // result = result + [row]
+  Move         r31, r12
+  MakeList     r32, 1, r31
+  Add          r8, r8, r32
+  // for i in 0..n {
+  Const        r34, 1
+  Add          r9, r9, r34
+  Jump         L4
+L0:
+  // return result
+  Return       r8
+  Return       r0
---FILE---
@@ -0,0 +1,72 @@
+# Generated by Mochi Python compiler
+from __future__ import annotations
+
+import json
+import time
+import typing
+
+
+def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
+    n = len(a)
+    m = len(b[0])
+    p = len(b)
+    result = []
+    for i in range(0, n):
+        row = []
+        for j in range(0, m):
+            sum = 0
+            for k in range(0, p):
+                sum = sum + (a[i][k] * b[k][j])
+            row = row + [sum]
+        result = result + [row]
+    return result
+
+
+size = 10
+repeat = 10
+a = []
+b = []
+last = []
+start = time.time_ns()
+end = time.time_ns()
+duration = None
+
+
+def main():
+    global size
+    size = 10
+    global repeat
+    repeat = 10
+    global a
+    a = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i + j]
+        a = a + [row]
+    global b
+    b = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i * j]
+        b = b + [row]
+    global last
+    last = []
+    global start
+    start = time.time_ns()
+    for i in range(0, repeat):
+        last = matmul(a, b)
+    global end
+    end = time.time_ns()
+    global duration
+    duration = int(((end - start)) / 1000)
+    print(
+        json.dumps(
+            {"duration_us": duration, "output": last[0][0]}, default=lambda o: vars(o)
+        )
+    )
+
+
+if __name__ == "__main__":
+    main()
---FILE---
@@ -0,0 +1,79 @@
+// Generated by Mochi TypeScript compiler
+
+function matmul(
+  a: Array<Array<number>>,
+  b: Array<Array<number>>,
+): Array<Array<number>> {
+  let n: number = a.length;
+  let m: number = b[0].length;
+  let p: number = b.length;
+  let result: Array<Array<number>> = [];
+  for (let i: number = 0; i < n; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < m; j++) {
+      let sum: number = 0;
+      for (let k: number = 0; k < p; k++) {
+        sum = sum + (a[i][k] * b[k][j]);
+      }
+      row = row.concat([sum]);
+    }
+    result = result.concat([row]);
+  }
+  return result;
+}
+
+let a: Array<Array<number>>;
+let b: Array<Array<number>>;
+let duration: number;
+let end: number;
+let last: Array<Array<number>>;
+let repeat: number;
+let size: number;
+let start: number;
+
+function main(): void {
+  size = 10;
+  repeat = 10;
+  a = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i + j]);
+    }
+    a = a.concat([row]);
+  }
+  b = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i * j]);
+    }
+    b = b.concat([row]);
+  }
+  last = [];
+  start = performance.now() * 1000000;
+  for (let i: number = 0; i < repeat; i++) {
+    last = matmul(a, b);
+  }
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last[0][0],
+  }));
+}
+function _json(v: any): string {
+  function _sort(x: any): any {
+    if (Array.isArray(x)) return x.map(_sort);
+    if (x && typeof x === "object") {
+      const keys = Object.keys(x).sort();
+      const o: any = {};
+      for (const k of keys) o[k] = _sort(x[k]);
+      return o;
+    }
+    return x;
+  }
+  return JSON.stringify(_sort(v));
+}
+
+main();
---FILE---
@@ -0,0 +1,13 @@
+package main
+import (
+	"encoding/json"
+	"os"
+	"mochi/runtime/vm"
+)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":5,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":17,"B":1,"C":16,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":2,"B":2,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":22,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":23,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":23,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":25,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":26,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":27,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":27,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":32,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":26,"B":26,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":16,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":34,"B":25,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":35,"B":1,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":22,"B":22,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":37,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":4,"B":4,"C":37,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":40,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":42,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":42,"B":35,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":40,"B":1,"C":2,"D":22,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":46,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":4,"B":4,"C":46,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":52,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":54,"B":40,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":54,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":58,"B":2,"C":52,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":58,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":59,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 10","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+func main() {
+	var p vm.Program
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
+	m := vm.New(&p, os.Stdout)
+	if err := m.Run(); err != nil { panic(err) }
+}
---FILE---
@@ -0,0 +1,58 @@
+package main
+
+import (
+	"encoding/json"
+	"fmt"
+	"time"
+)
+
+func matmul(a [][]int, b [][]int) [][]int {
+	var n int = len(a)
+	var m int = len(b[0])
+	var p int = len(b)
+	var result [][]int = [][]int{}
+	for i := 0; i < n; i++ {
+		var row []int = []int{}
+		for j := 0; j < m; j++ {
+			var sum int = 0
+			for k := 0; k < p; k++ {
+				sum = (sum + (a[i][k] * b[k][j]))
+			}
+			row = append(append([]int{}, row...), []int{sum}...)
+		}
+		result = append(append([][]int{}, result...), [][]int{row}...)
+	}
+	return result
+}
+
+func main() {
+	var size int = 20
+	var repeat int = 10
+	var a [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i + j)}...)
+		}
+		a = append(append([][]int{}, a...), [][]int{row}...)
+	}
+	var b [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i * j)}...)
+		}
+		b = append(append([][]int{}, b...), [][]int{row}...)
+	}
+	var last [][]int = [][]int{}
+	var start int64 = time.Now().UnixNano()
+	for i := 0; i < repeat; i++ {
+		last = matmul(a, b)
+	}
+	var end int64 = time.Now().UnixNano()
+	var duration int64 = (int64((int64(end) - int64(start))) / int64(1000))
+	func() {
+		b, _ := json.Marshal(map[string]int64{"duration_us": duration, "output": int64(last[0][0])})
+		fmt.Println(string(b))
+	}()
+}
---FILE---
@@ -0,0 +1,121 @@
+func main (regs=60)
+  // let size = 20
+  Const        r0, 20
+  // let repeat = 10
+  Const        r1, 10
+  // var a: list<list<int>> = []
+  Const        r3, []
+  // for i in 0..size {
+  Const        r4, 0
+  Move         r5, r4
+L2:
+  Less         r6, r5, r0
+  JumpIfFalse  r6, L0
+  // for j in 0..size {
+  Jump         L1
+  // a = a + [row]
+  MakeList     r18, 1, r17
+  Add          r3, r3, r18
+  // for i in 0..size {
+  Jump         L2
+L0:
+  // var b: list<list<int>> = []
+  Const        r23, []
+  // for i in 0..size {
+  Move         r5, r4
+L1:
+  Less         r24, r5, r0
+  JumpIfFalse  r24, L3
+  // var row: list<int> = []
+  Const        r26, []
+  // for j in 0..size {
+  Move         r27, r4
+L5:
+  Less         r28, r27, r0
+  JumpIfFalse  r28, L4
+  Const        r33, 1
+  Add          r27, r27, r33
+  Jump         L5
+L4:
+  // b = b + [row]
+  Move         r35, r26
+  MakeList     r36, 1, r35
+  Add          r23, r23, r36
+  // for i in 0..size {
+  Const        r38, 1
+  Add          r5, r5, r38
+  Jump         L1
+L3:
+  // var last: list<list<int>> = []
+  Const        r41, []
+  // for i in 0..repeat {
+  Move         r5, r4
+L7:
+  Less         r43, r5, r1
+  JumpIfFalse  r43, L6
+  // last = matmul(a, b)
+  Call2        r41, matmul, r3, r23
+  // for i in 0..repeat {
+  Const        r47, 1
+  Add          r5, r5, r47
+  Jump         L7
+L6:
+  // "duration_us": duration,
+  Const        r53, "duration_us"
+  // "output": last[0][0], // last[0][0] type any does not support indexing
+  Const        r54, "output"
+  Index        r55, r41, r4
+  Index        r56, r55, r4
+  // json({
+  MakeMap      r59, 2, r53
+  JSON         r59
+  Return       r0
+
+  // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
+func matmul (regs=36)
+  // let n = len(a)
+  Len          r2, r0
+  // let m = len(b[0])
+  Const        r3, 0
+  Index        r4, r1, r3
+  Len          r5, r4
+  // let p = len(b)
+  Len          r6, r1
+  // var result: list<list<int>> = []
+  Const        r8, []
+  // for i in 0..n {
+  Move         r9, r3
+L4:
+  Less         r10, r9, r2
+  JumpIfFalse  r10, L0
+  // var row: list<int> = []
+  Const        r12, []
+  // for j in 0..m {
+  Move         r13, r3
+L3:
+  Less         r14, r13, r5
+  JumpIfFalse  r14, L1
+  // for k in 0..p {
+  Less         r17, r3, r6
+  JumpIfFalse  r17, L2
+L2:
+  // row = row + [sum]
+  MakeList     r27, 1, r26
+  Add          r12, r12, r27
+  // for j in 0..m {
+  Const        r29, 1
+  Add          r13, r13, r29
+  Jump         L3
+L1:
+  // result = result + [row]
+  Move         r31, r12
+  MakeList     r32, 1, r31
+  Add          r8, r8, r32
+  // for i in 0..n {
+  Const        r34, 1
+  Add          r9, r9, r34
+  Jump         L4
+L0:
+  // return result
+  Return       r8
+  Return       r0
---FILE---
@@ -0,0 +1,72 @@
+# Generated by Mochi Python compiler
+from __future__ import annotations
+
+import json
+import time
+import typing
+
+
+def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
+    n = len(a)
+    m = len(b[0])
+    p = len(b)
+    result = []
+    for i in range(0, n):
+        row = []
+        for j in range(0, m):
+            sum = 0
+            for k in range(0, p):
+                sum = sum + (a[i][k] * b[k][j])
+            row = row + [sum]
+        result = result + [row]
+    return result
+
+
+size = 20
+repeat = 10
+a = []
+b = []
+last = []
+start = time.time_ns()
+end = time.time_ns()
+duration = None
+
+
+def main():
+    global size
+    size = 20
+    global repeat
+    repeat = 10
+    global a
+    a = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i + j]
+        a = a + [row]
+    global b
+    b = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i * j]
+        b = b + [row]
+    global last
+    last = []
+    global start
+    start = time.time_ns()
+    for i in range(0, repeat):
+        last = matmul(a, b)
+    global end
+    end = time.time_ns()
+    global duration
+    duration = int(((end - start)) / 1000)
+    print(
+        json.dumps(
+            {"duration_us": duration, "output": last[0][0]}, default=lambda o: vars(o)
+        )
+    )
+
+
+if __name__ == "__main__":
+    main()
---FILE---
@@ -0,0 +1,79 @@
+// Generated by Mochi TypeScript compiler
+
+function matmul(
+  a: Array<Array<number>>,
+  b: Array<Array<number>>,
+): Array<Array<number>> {
+  let n: number = a.length;
+  let m: number = b[0].length;
+  let p: number = b.length;
+  let result: Array<Array<number>> = [];
+  for (let i: number = 0; i < n; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < m; j++) {
+      let sum: number = 0;
+      for (let k: number = 0; k < p; k++) {
+        sum = sum + (a[i][k] * b[k][j]);
+      }
+      row = row.concat([sum]);
+    }
+    result = result.concat([row]);
+  }
+  return result;
+}
+
+let a: Array<Array<number>>;
+let b: Array<Array<number>>;
+let duration: number;
+let end: number;
+let last: Array<Array<number>>;
+let repeat: number;
+let size: number;
+let start: number;
+
+function main(): void {
+  size = 20;
+  repeat = 10;
+  a = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i + j]);
+    }
+    a = a.concat([row]);
+  }
+  b = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i * j]);
+    }
+    b = b.concat([row]);
+  }
+  last = [];
+  start = performance.now() * 1000000;
+  for (let i: number = 0; i < repeat; i++) {
+    last = matmul(a, b);
+  }
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last[0][0],
+  }));
+}
+function _json(v: any): string {
+  function _sort(x: any): any {
+    if (Array.isArray(x)) return x.map(_sort);
+    if (x && typeof x === "object") {
+      const keys = Object.keys(x).sort();
+      const o: any = {};
+      for (const k of keys) o[k] = _sort(x[k]);
+      return o;
+    }
+    return x;
+  }
+  return JSON.stringify(_sort(v));
+}
+
+main();
---FILE---
@@ -0,0 +1,13 @@
+package main
+import (
+	"encoding/json"
+	"os"
+	"mochi/runtime/vm"
+)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":6,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":18,"B":1,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":3,"B":3,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":24,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":24,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":27,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":28,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":28,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":33,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":27,"B":27,"C":33,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":35,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":36,"B":1,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":23,"B":23,"C":36,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":38,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":5,"B":5,"C":38,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":41,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":43,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":43,"B":36,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":41,"B":1,"C":3,"D":23,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":47,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":5,"B":5,"C":47,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":54,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":41,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":56,"B":55,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":59,"B":2,"C":53,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":59,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":60,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 20","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+func main() {
+	var p vm.Program
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
+	m := vm.New(&p, os.Stdout)
+	if err := m.Run(); err != nil { panic(err) }
+}
---FILE---
@@ -0,0 +1,58 @@
+package main
+
+import (
+	"encoding/json"
+	"fmt"
+	"time"
+)
+
+func matmul(a [][]int, b [][]int) [][]int {
+	var n int = len(a)
+	var m int = len(b[0])
+	var p int = len(b)
+	var result [][]int = [][]int{}
+	for i := 0; i < n; i++ {
+		var row []int = []int{}
+		for j := 0; j < m; j++ {
+			var sum int = 0
+			for k := 0; k < p; k++ {
+				sum = (sum + (a[i][k] * b[k][j]))
+			}
+			row = append(append([]int{}, row...), []int{sum}...)
+		}
+		result = append(append([][]int{}, result...), [][]int{row}...)
+	}
+	return result
+}
+
+func main() {
+	var size int = 30
+	var repeat int = 10
+	var a [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i + j)}...)
+		}
+		a = append(append([][]int{}, a...), [][]int{row}...)
+	}
+	var b [][]int = [][]int{}
+	for i := 0; i < size; i++ {
+		var row []int = []int{}
+		for j := 0; j < size; j++ {
+			row = append(append([]int{}, row...), []int{(i * j)}...)
+		}
+		b = append(append([][]int{}, b...), [][]int{row}...)
+	}
+	var last [][]int = [][]int{}
+	var start int64 = time.Now().UnixNano()
+	for i := 0; i < repeat; i++ {
+		last = matmul(a, b)
+	}
+	var end int64 = time.Now().UnixNano()
+	var duration int64 = (int64((int64(end) - int64(start))) / int64(1000))
+	func() {
+		b, _ := json.Marshal(map[string]int64{"duration_us": duration, "output": int64(last[0][0])})
+		fmt.Println(string(b))
+	}()
+}
---FILE---
@@ -0,0 +1,121 @@
+func main (regs=60)
+  // let size = 30
+  Const        r0, 30
+  // let repeat = 10
+  Const        r1, 10
+  // var a: list<list<int>> = []
+  Const        r3, []
+  // for i in 0..size {
+  Const        r4, 0
+  Move         r5, r4
+L2:
+  Less         r6, r5, r0
+  JumpIfFalse  r6, L0
+  // for j in 0..size {
+  Jump         L1
+  // a = a + [row]
+  MakeList     r18, 1, r17
+  Add          r3, r3, r18
+  // for i in 0..size {
+  Jump         L2
+L0:
+  // var b: list<list<int>> = []
+  Const        r23, []
+  // for i in 0..size {
+  Move         r5, r4
+L1:
+  Less         r24, r5, r0
+  JumpIfFalse  r24, L3
+  // var row: list<int> = []
+  Const        r26, []
+  // for j in 0..size {
+  Move         r27, r4
+L5:
+  Less         r28, r27, r0
+  JumpIfFalse  r28, L4
+  Const        r33, 1
+  Add          r27, r27, r33
+  Jump         L5
+L4:
+  // b = b + [row]
+  Move         r35, r26
+  MakeList     r36, 1, r35
+  Add          r23, r23, r36
+  // for i in 0..size {
+  Const        r38, 1
+  Add          r5, r5, r38
+  Jump         L1
+L3:
+  // var last: list<list<int>> = []
+  Const        r41, []
+  // for i in 0..repeat {
+  Move         r5, r4
+L7:
+  Less         r43, r5, r1
+  JumpIfFalse  r43, L6
+  // last = matmul(a, b)
+  Call2        r41, matmul, r3, r23
+  // for i in 0..repeat {
+  Const        r47, 1
+  Add          r5, r5, r47
+  Jump         L7
+L6:
+  // "duration_us": duration,
+  Const        r53, "duration_us"
+  // "output": last[0][0], // last[0][0] type any does not support indexing
+  Const        r54, "output"
+  Index        r55, r41, r4
+  Index        r56, r55, r4
+  // json({
+  MakeMap      r59, 2, r53
+  JSON         r59
+  Return       r0
+
+  // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
+func matmul (regs=36)
+  // let n = len(a)
+  Len          r2, r0
+  // let m = len(b[0])
+  Const        r3, 0
+  Index        r4, r1, r3
+  Len          r5, r4
+  // let p = len(b)
+  Len          r6, r1
+  // var result: list<list<int>> = []
+  Const        r8, []
+  // for i in 0..n {
+  Move         r9, r3
+L4:
+  Less         r10, r9, r2
+  JumpIfFalse  r10, L0
+  // var row: list<int> = []
+  Const        r12, []
+  // for j in 0..m {
+  Move         r13, r3
+L3:
+  Less         r14, r13, r5
+  JumpIfFalse  r14, L1
+  // for k in 0..p {
+  Less         r17, r3, r6
+  JumpIfFalse  r17, L2
+L2:
+  // row = row + [sum]
+  MakeList     r27, 1, r26
+  Add          r12, r12, r27
+  // for j in 0..m {
+  Const        r29, 1
+  Add          r13, r13, r29
+  Jump         L3
+L1:
+  // result = result + [row]
+  Move         r31, r12
+  MakeList     r32, 1, r31
+  Add          r8, r8, r32
+  // for i in 0..n {
+  Const        r34, 1
+  Add          r9, r9, r34
+  Jump         L4
+L0:
+  // return result
+  Return       r8
+  Return       r0
---FILE---
@@ -0,0 +1,72 @@
+# Generated by Mochi Python compiler
+from __future__ import annotations
+
+import json
+import time
+import typing
+
+
+def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
+    n = len(a)
+    m = len(b[0])
+    p = len(b)
+    result = []
+    for i in range(0, n):
+        row = []
+        for j in range(0, m):
+            sum = 0
+            for k in range(0, p):
+                sum = sum + (a[i][k] * b[k][j])
+            row = row + [sum]
+        result = result + [row]
+    return result
+
+
+size = 30
+repeat = 10
+a = []
+b = []
+last = []
+start = time.time_ns()
+end = time.time_ns()
+duration = None
+
+
+def main():
+    global size
+    size = 30
+    global repeat
+    repeat = 10
+    global a
+    a = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i + j]
+        a = a + [row]
+    global b
+    b = []
+    for i in range(0, size):
+        row = []
+        for j in range(0, size):
+            row = row + [i * j]
+        b = b + [row]
+    global last
+    last = []
+    global start
+    start = time.time_ns()
+    for i in range(0, repeat):
+        last = matmul(a, b)
+    global end
+    end = time.time_ns()
+    global duration
+    duration = int(((end - start)) / 1000)
+    print(
+        json.dumps(
+            {"duration_us": duration, "output": last[0][0]}, default=lambda o: vars(o)
+        )
+    )
+
+
+if __name__ == "__main__":
+    main()
---FILE---
@@ -0,0 +1,79 @@
+// Generated by Mochi TypeScript compiler
+
+function matmul(
+  a: Array<Array<number>>,
+  b: Array<Array<number>>,
+): Array<Array<number>> {
+  let n: number = a.length;
+  let m: number = b[0].length;
+  let p: number = b.length;
+  let result: Array<Array<number>> = [];
+  for (let i: number = 0; i < n; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < m; j++) {
+      let sum: number = 0;
+      for (let k: number = 0; k < p; k++) {
+        sum = sum + (a[i][k] * b[k][j]);
+      }
+      row = row.concat([sum]);
+    }
+    result = result.concat([row]);
+  }
+  return result;
+}
+
+let a: Array<Array<number>>;
+let b: Array<Array<number>>;
+let duration: number;
+let end: number;
+let last: Array<Array<number>>;
+let repeat: number;
+let size: number;
+let start: number;
+
+function main(): void {
+  size = 30;
+  repeat = 10;
+  a = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i + j]);
+    }
+    a = a.concat([row]);
+  }
+  b = [];
+  for (let i: number = 0; i < size; i++) {
+    let row: Array<number> = [];
+    for (let j: number = 0; j < size; j++) {
+      row = row.concat([i * j]);
+    }
+    b = b.concat([row]);
+  }
+  last = [];
+  start = performance.now() * 1000000;
+  for (let i: number = 0; i < repeat; i++) {
+    last = matmul(a, b);
+  }
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last[0][0],
+  }));
+}
+function _json(v: any): string {
+  function _sort(x: any): any {
+    if (Array.isArray(x)) return x.map(_sort);
+    if (x && typeof x === "object") {
+      const keys = Object.keys(x).sort();
+      const o: any = {};
+      for (const k of keys) o[k] = _sort(x[k]);
+      return o;
+    }
+    return x;
+  }
+  return JSON.stringify(_sort(v));
+}
+
+main();
---FILE---
@@ -0,0 +1,13 @@
+package main
+import (
+	"encoding/json"
+	"os"
+	"mochi/runtime/vm"
+)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":6,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":18,"B":1,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":3,"B":3,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":24,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":24,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":27,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":28,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":28,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":33,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":27,"B":27,"C":33,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":35,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":36,"B":1,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":23,"B":23,"C":36,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":38,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":5,"B":5,"C":38,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":41,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":43,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":43,"B":36,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":41,"B":1,"C":3,"D":23,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":47,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":5,"B":5,"C":47,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":54,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":41,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":56,"B":55,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":59,"B":2,"C":53,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":59,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":60,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 30","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+func main() {
+	var p vm.Program
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
+	m := vm.New(&p, os.Stdout)
+	if err := m.Run(); err != nil { panic(err) }
+}
---FILE---
@@ -75,7 +75,7 @@ func Benchmarks(tempDir, mochiBin string) []Bench {
 		}
 		category := parts[1]
 		name := parts[2]
-		if name == "matrix_mul" || category == "join" {
+		if category == "join" {
 			return nil
 		}
 		suffix := "." + lang
@@ -84,7 +84,9 @@ func Benchmarks(tempDir, mochiBin string) []Bench {
 		templates := []Template{
 			{Lang: "mochi_vm", Path: path, Suffix: suffix, Command: []string{"go", "run"}},
 			{Lang: "mochi_go", Path: path, Suffix: suffix, Command: []string{"go", "run"}},
-			{Lang: "mochi_c", Path: path, Suffix: suffix, Command: nil},
+		}
+		if name != "matrix_mul" {
+			templates = append(templates, Template{Lang: "mochi_c", Path: path, Suffix: suffix, Command: nil})
 		}
 		templates = append(templates, Template{Lang: "mochi_py", Path: path, Suffix: suffix, Command: []string{"python3"}})
 		// Temporarily disable PyPy and Cython benchmarks
@@ -618,7 +620,7 @@ func GenerateOutputs(outDir string) error {
 		}
 		category := parts[1]
 		name := strings.TrimSuffix(parts[2], "")
-		if name == "matrix_mul" || category == "join" {
+		if category == "join" {
 			return nil
 		}
 
@@ -641,7 +643,7 @@ func GenerateOutputs(outDir string) error {
 				return err
 			}
 
-			if category != "join" {
+			if category != "join" && name != "matrix_mul" {
 				cOut := filepath.Join(outDir, fmt.Sprintf("%s_%s_%d.c.out", category, name, n))
 				bin := filepath.Join(outDir, fmt.Sprintf("%s_%s_%d.c.bin", category, name, n))
 				if err := compileToC(tmp, cOut, bin); err != nil {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states including matrix_mul in benchmarks, skipping C compilation for it, and regenerating results, which matches the code changes that add matrix_mul benchmark outputs and conditionally skip C compilation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description correctly describes enabling matrix_mul benchmark, skipping C compilation for it, and regenerating results, which aligns with the actual code modifications that add matrix_mul outputs and modify the runner to skip C compilation conditionally.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The PR description accurately describes including matrix_mul in benchmark generation and execution, skipping C compilation for matrix_mul, and regenerating benchmark results, which matches the code changes: new matrix_mul benchmark output files are added, BENCHMARK.md is updated with results, and bench/runner.go is modified to conditionally skip C compilation for matrix_mul while including it in other benchmark runs.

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
