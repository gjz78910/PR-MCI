# PR Annotation: 3182407622

## 📊 PR Metadata

- **PR ID:** 3182407622
- **PR Number:** #3783
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/mochilang/mochi/pull/3783

## 📈 Code Change Statistics

- **Files Changed:** 55
  - Source files: 54
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +423 / -633 (total churn: 1056)
- **File types:** .out:54|.md:1

---

## 📝 PR Title

```
Re-run benchmarks and regenerate outputs
```

## 📄 PR Description (Body)

```
## Summary
- regenerate benchmark outputs via `mochi-bench`
- update BENCHMARK.md with latest results

## Testing
- `make fmt`
- `make test`


------
https://chatgpt.com/codex/tasks/task_e_685e78daebc88320b1040815a3e89f07
```

---

## 📁 Files Changed

BENCHMARK.md|bench/out/math_fact_rec_10.ir.out|bench/out/math_fact_rec_10.ts.out|bench/out/math_fact_rec_10.vm.go.out|bench/out/math_fact_rec_20.ir.out|bench/out/math_fact_rec_20.ts.out|bench/out/math_fact_rec_20.vm.go.out|bench/out/math_fact_rec_30.ir.out|bench/out/math_fact_rec_30.ts.out|bench/out/math_fact_rec_30.vm.go.out|bench/out/math_fib_iter_10.ir.out|bench/out/math_fib_iter_10.ts.out|bench/out/math_fib_iter_10.vm.go.out|bench/out/math_fib_iter_20.ir.out|bench/out/math_fib_iter_20.ts.out|bench/out/math_fib_iter_20.vm.go.out|bench/out/math_fib_iter_30.ir.out|bench/out/math_fib_iter_30.ts.out|bench/out/math_fib_iter_30.vm.go.out|bench/out/math_fib_rec_10.ir.out|bench/out/math_fib_rec_10.ts.out|bench/out/math_fib_rec_10.vm.go.out|bench/out/math_fib_rec_20.ir.out|bench/out/math_fib_rec_20.ts.out|bench/out/math_fib_rec_20.vm.go.out|bench/out/math_fib_rec_30.ir.out|bench/out/math_fib_rec_30.ts.out|bench/out/math_fib_rec_30.vm.go.out|bench/out/math_mul_loop_10.ir.out|bench/out/math_mul_loop_10.ts.out|bench/out/math_mul_loop_10.vm.go.out|bench/out/math_mul_loop_20.ir.out|bench/out/math_mul_loop_20.ts.out|bench/out/math_mul_loop_20.vm.go.out|bench/out/math_mul_loop_30.ir.out|bench/out/math_mul_loop_30.ts.out|bench/out/math_mul_loop_30.vm.go.out|bench/out/math_prime_count_10.ir.out|bench/out/math_prime_count_10.ts.out|bench/out/math_prime_count_10.vm.go.out|bench/out/math_prime_count_20.ir.out|bench/out/math_prime_count_20.ts.out|bench/out/math_prime_count_20.vm.go.out|bench/out/math_prime_count_30.ir.out|bench/out/math_prime_count_30.ts.out|bench/out/math_prime_count_30.vm.go.out|bench/out/math_sum_loop_10.ir.out|bench/out/math_sum_loop_10.ts.out|bench/out/math_sum_loop_10.vm.go.out|bench/out/math_sum_loop_20.ir.out|bench/out/math_sum_loop_20.ts.out|bench/out/math_sum_loop_20.vm.go.out|bench/out/math_sum_loop_30.ir.out|bench/out/math_sum_loop_30.ts.out|bench/out/math_sum_loop_30.vm.go.out

---

## 🔧 Code Patches (Full Diffs)

@@ -4,161 +4,161 @@
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 5 | best |
-| Mochi (VM) | 13 | +160.0% |
 | Mochi (Go) | 13 | +160.0% |
-| Typescript | 581 | +11520.0% |
-| Python | 913 | +18160.0% |
+| Mochi (VM) | 18 | +260.0% |
+| Python | 1014 | +20180.0% |
+| Typescript | 3194 | +63780.0% |
 
 ## math.fact_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 18 | best |
-| Mochi (VM) | 24 | +33.3% |
-| Mochi (Go) | 25 | +38.9% |
-| Typescript | 1215 | +6650.0% |
-| Python | 3158 | +17444.4% |
+| C | 12 | best |
+| Mochi (VM) | 35 | +191.7% |
+| Mochi (Go) | 36 | +200.0% |
+| Typescript | 1295 | +10691.7% |
+| Python | 2260 | +18733.3% |
 
 ## math.fact_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 13 | best |
-| Mochi (VM) | 39 | +200.0% |
-| Mochi (Go) | 39 | +200.0% |
-| Typescript | 1160 | +8823.1% |
-| Python | 2822 | +21607.7% |
+| Mochi (Go) | 57 | +338.5% |
+| Mochi (VM) | 102 | +684.6% |
+| Typescript | 1382 | +10530.8% |
+| Python | 3454 | +26469.2% |
 
 ## math.fib_iter.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 9 | best |
-| Mochi (VM) | 10 | +11.1% |
-| Mochi (Go) | 10 | +11.1% |
-| Typescript | 482 | +5255.6% |
-| Python | 577 | +6311.1% |
+| C | 5 | best |
+| Mochi (Go) | 10 | +100.0% |
+| Mochi (VM) | 12 | +140.0% |
+| Typescript | 459 | +9080.0% |
+| Python | 684 | +13580.0% |
 
 ## math.fib_iter.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 13 | best |
-| Mochi (VM) | 18 | +38.5% |
-| Mochi (Go) | 18 | +38.5% |
-| Typescript | 628 | +4730.8% |
-| Python | 1021 | +7753.8% |
+| Mochi (VM) | 18 | best |
+| Mochi (Go) | 18 | best |
+| C | 20 | +11.1% |
+| Typescript | 670 | +3622.2% |
+| Python | 1233 | +6750.0% |
 
 ## math.fib_iter.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 13 | best |
-| Mochi (VM) | 26 | +100.0% |
-| Mochi (Go) | 26 | +100.0% |
-| Typescript | 691 | +5215.4% |
-| Python | 1315 | +10015.4% |
+| C | 15 | best |
+| Mochi (Go) | 26 | +73.3% |
+| Mochi (VM) | 32 | +113.3% |
+| Typescript | 790 | +5166.7% |
+| Python | 1607 | +10613.3% |
 
 ## math.fib_rec.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| Mochi (VM) | 0 | best |
 | Mochi (Go) | 0 | best |
 | C | 0 | best |
-| Python | 15 | ++Inf% |
-| Typescript | 39 | ++Inf% |
+| Mochi (VM) | 1 | ++Inf% |
+| Python | 18 | ++Inf% |
+| Typescript | 56 | ++Inf% |
 
 ## math.fib_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 23 | best |
-| Mochi (VM) | 49 | +113.0% |
-| Mochi (Go) | 49 | +113.0% |
-| Typescript | 593 | +2478.3% |
-| Python | 1485 | +6356.5% |
+| C | 30 | best |
+| Mochi (Go) | 49 | +63.3% |
+| Mochi (VM) | 56 | +86.7% |
+| Typescript | 1057 | +3423.3% |
+| Python | 1814 | +5946.7% |
 
 ## math.fib_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 2043 | best |
-| Mochi (VM) | 6136 | +200.3% |
-| Mochi (Go) | 6598 | +223.0% |
-| Typescript | 13220 | +547.1% |
-| Python | 180248 | +8722.7% |
+| C | 2870 | best |
+| Mochi (Go) | 6044 | +110.6% |
+| Mochi (VM) | 6185 | +115.5% |
+| Typescript | 17291 | +502.5% |
+| Python | 200296 | +6879.0% |
 
 ## math.mul_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 3 | best |
-| Mochi (VM) | 9 | +200.0% |
-| Mochi (Go) | 9 | +200.0% |
-| Typescript | 346 | +11433.3% |
-| Python | 577 | +19133.3% |
+| C | 4 | best |
+| Mochi (Go) | 11 | +175.0% |
+| Mochi (VM) | 59 | +1375.0% |
+| Typescript | 369 | +9125.0% |
+| Python | 663 | +16475.0% |
 
 ## math.mul_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 7 | best |
-| Mochi (VM) | 17 | +142.9% |
 | Mochi (Go) | 17 | +142.9% |
-| Typescript | 562 | +7928.6% |
-| Python | 1037 | +14714.3% |
+| Mochi (VM) | 25 | +257.1% |
+| Python | 1228 | +17442.9% |
+| Typescript | 9014 | +128671.4% |
 
 ## math.mul_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 11 | best |
-| Mochi (VM) | 25 | +127.3% |
-| Mochi (Go) | 25 | +127.3% |
-| Typescript | 643 | +5745.5% |
-| Python | 1720 | +15536.4% |
+| C | 14 | best |
+| Mochi (VM) | 25 | +78.6% |
+| Mochi (Go) | 25 | +78.6% |
+| Typescript | 1058 | +7457.1% |
+| Python | 1983 | +14064.3% |
 
 ## math.prime_count.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 1 | best |
-| Mochi (VM) | 4 | +300.0% |
-| Mochi (Go) | 4 | +300.0% |
-| Python | 375 | +37400.0% |
-| Typescript | 414 | +41300.0% |
+| C | 3 | best |
+| Mochi (Go) | 13 | +333.3% |
+| Mochi (VM) | 34 | +1033.3% |
+| Typescript | 261 | +8600.0% |
+| Python | 350 | +11566.7% |
 
 ## math.prime_count.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| Mochi (VM) | 26 | best |
-| Mochi (Go) | 26 | best |
-| Typescript | 390 | +1400.0% |
-| C | 504 | +1838.5% |
-| Python | 781 | +2903.8% |
+| C | 21 | best |
+| Mochi (Go) | 77 | +266.7% |
+| Mochi (VM) | 112 | +433.3% |
+| Typescript | 522 | +2385.7% |
+| Python | 958 | +4461.9% |
 
 ## math.prime_count.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 24 | best |
-| Mochi (VM) | 50 | +108.3% |
-| Mochi (Go) | 50 | +108.3% |
-| Typescript | 551 | +2195.8% |
-| Python | 1361 | +5570.8% |
+| Mochi (VM) | 145 | best |
+| Mochi (Go) | 145 | best |
+| C | 288 | +98.6% |
+| Typescript | 940 | +548.3% |
+| Python | 1776 | +1124.8% |
 
 ## math.sum_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
-| Mochi (VM) | 9 | ++Inf% |
+| Mochi (VM) | 8 | ++Inf% |
 | Mochi (Go) | 9 | ++Inf% |
-| Typescript | 338 | ++Inf% |
-| Python | 470 | ++Inf% |
+| Python | 588 | ++Inf% |
+| Typescript | 610 | ++Inf% |
 
 ## math.sum_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
 | Mochi (VM) | 17 | ++Inf% |
-| Mochi (Go) | 17 | ++Inf% |
-| Typescript | 480 | ++Inf% |
-| Python | 753 | ++Inf% |
+| Mochi (Go) | 30 | ++Inf% |
+| Typescript | 551 | ++Inf% |
+| Python | 647 | ++Inf% |
 
 ## math.sum_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
-| Mochi (VM) | 25 | ++Inf% |
-| Mochi (Go) | 25 | ++Inf% |
-| Typescript | 621 | ++Inf% |
-| Python | 1152 | ++Inf% |
+| Mochi (VM) | 23 | ++Inf% |
+| Mochi (Go) | 44 | ++Inf% |
+| Typescript | 721 | ++Inf% |
+| Python | 1297 | ++Inf% |
 
---FILE---
@@ -66,4 +66,3 @@ L0:
   Mul          r8, r0, r7
   Return       r8
   Return       r0
-
---FILE---
@@ -1,34 +1,31 @@
 // Generated by Mochi TypeScript compiler
 
 function fact_rec(n: number): number {
-  if (n == 0) {
+  if ((n == 0)) {
     return 1;
   }
-  return n * fact_rec(n - 1);
+  return (n * fact_rec(n - 1));
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 10;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fact_rec(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":7,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":8,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -66,4 +66,3 @@ L0:
   Mul          r8, r0, r7
   Return       r8
   Return       r0
-
---FILE---
@@ -1,34 +1,31 @@
 // Generated by Mochi TypeScript compiler
 
 function fact_rec(n: number): number {
-  if (n == 0) {
+  if ((n == 0)) {
     return 1;
   }
-  return n * fact_rec(n - 1);
+  return (n * fact_rec(n - 1));
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 20;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fact_rec(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":7,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":8,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -66,4 +66,3 @@ L0:
   Mul          r8, r0, r7
   Return       r8
   Return       r0
-
---FILE---
@@ -1,34 +1,31 @@
 // Generated by Mochi TypeScript compiler
 
 function fact_rec(n: number): number {
-  if (n == 0) {
+  if ((n == 0)) {
     return 1;
   }
-  return n * fact_rec(n - 1);
+  return (n * fact_rec(n - 1));
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 30;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fact_rec(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":7,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":8,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -75,4 +75,3 @@ L0:
   // return a
   Return       r2
   Return       r0
-
---FILE---
@@ -2,40 +2,34 @@
 
 function fib(n: number): number {
   let a: number = 0;
-  (globalThis as any).a = a;
   let b: number = 1;
-  (globalThis as any).b = b;
   for (let i: number = 0; i < n; i++) {
     let tmp: number = a + b;
-    (globalThis as any).tmp = tmp;
     a = b;
     b = tmp;
   }
   return a;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 10;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fib(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":7,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":48,"A":8,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":1,"A":4,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -75,4 +75,3 @@ L0:
   // return a
   Return       r2
   Return       r0
-
---FILE---
@@ -2,40 +2,34 @@
 
 function fib(n: number): number {
   let a: number = 0;
-  (globalThis as any).a = a;
   let b: number = 1;
-  (globalThis as any).b = b;
   for (let i: number = 0; i < n; i++) {
     let tmp: number = a + b;
-    (globalThis as any).tmp = tmp;
     a = b;
     b = tmp;
   }
   return a;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 20;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fib(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":7,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":48,"A":8,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":1,"A":4,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -75,4 +75,3 @@ L0:
   // return a
   Return       r2
   Return       r0
-
---FILE---
@@ -2,40 +2,34 @@
 
 function fib(n: number): number {
   let a: number = 0;
-  (globalThis as any).a = a;
   let b: number = 1;
-  (globalThis as any).b = b;
   for (let i: number = 0; i < n; i++) {
     let tmp: number = a + b;
-    (globalThis as any).tmp = tmp;
     a = b;
     b = tmp;
   }
   return a;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 30;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = fib(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":7,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":48,"A":8,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":1,"A":4,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -50,4 +50,3 @@ L0:
   Add          r11, r6, r10
   Return       r11
   Return       r0
-
---FILE---
@@ -1,29 +1,26 @@
 // Generated by Mochi TypeScript compiler
 
 function fib(n: number): number {
-  if (n <= 1) {
+  if ((n <= 1)) {
     return n;
   }
-  return fib(n - 1) + fib(n - 2);
+  return (fib(n - 1) + fib(n - 2));
 }
 
+let duration: number;
+let n: number;
+let result: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
-  let result: number = fib(n);
-  (globalThis as any).result = result;
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: result,
-    }),
-  );
+  n = 10;
+  start = performance.now() * 1000000;
+  result = fib(n);
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": result,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":5,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":8,"B":7,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":11,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":14,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":15,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":17,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":6,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":9,"B":0,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":10,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":11,"B":6,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 10","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -50,4 +50,3 @@ L0:
   Add          r11, r6, r10
   Return       r11
   Return       r0
-
---FILE---
@@ -1,29 +1,26 @@
 // Generated by Mochi TypeScript compiler
 
 function fib(n: number): number {
-  if (n <= 1) {
+  if ((n <= 1)) {
     return n;
   }
-  return fib(n - 1) + fib(n - 2);
+  return (fib(n - 1) + fib(n - 2));
 }
 
+let duration: number;
+let n: number;
+let result: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
-  let result: number = fib(n);
-  (globalThis as any).result = result;
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: result,
-    }),
-  );
+  n = 20;
+  start = performance.now() * 1000000;
+  result = fib(n);
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": result,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":5,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":8,"B":7,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":11,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":14,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":15,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":17,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":6,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":9,"B":0,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":10,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":11,"B":6,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 20","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -50,4 +50,3 @@ L0:
   Add          r11, r6, r10
   Return       r11
   Return       r0
-
---FILE---
@@ -1,29 +1,26 @@
 // Generated by Mochi TypeScript compiler
 
 function fib(n: number): number {
-  if (n <= 1) {
+  if ((n <= 1)) {
     return n;
   }
-  return fib(n - 1) + fib(n - 2);
+  return (fib(n - 1) + fib(n - 2));
 }
 
+let duration: number;
+let n: number;
+let result: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
-  let result: number = fib(n);
-  (globalThis as any).result = result;
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: result,
-    }),
-  );
+  n = 30;
+  start = performance.now() * 1000000;
+  result = fib(n);
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": result,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":5,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":8,"B":7,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":11,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":14,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":15,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":17,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":6,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":9,"B":0,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":10,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":11,"B":6,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":12,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 30","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return result
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function mul(n: number): number {
   let result: number = 1;
-  (globalThis as any).result = result;
   for (let i: number = 1; i < n; i++) {
     result = result * i;
   }
   return result;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 10;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = mul(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 10","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return result
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function mul(n: number): number {
   let result: number = 1;
-  (globalThis as any).result = result;
   for (let i: number = 1; i < n; i++) {
     result = result * i;
   }
   return result;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 20;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = mul(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 20","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return result
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function mul(n: number): number {
   let result: number = 1;
-  (globalThis as any).result = result;
   for (let i: number = 1; i < n; i++) {
     result = result * i;
   }
   return result;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 30;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = mul(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 30","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -108,4 +108,3 @@ L1:
   Const        r15, true
   Return       r15
   Return       r0
-
---FILE---
@@ -1,46 +1,44 @@
 // Generated by Mochi TypeScript compiler
 
 function is_prime(n: number): boolean {
-  if (n < 2) {
+  if ((n < 2)) {
     return false;
   }
-  for (let i: number = 2; i < n - 1; i++) {
-    if (n % i == 0) {
+  for (let i: number = 2; i < (n - 1); i++) {
+    if (((n % i) == 0)) {
       return false;
     }
   }
   return true;
 }
 
+let duration: number;
+let end: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let repeat: number = 100;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 10;
+  repeat = 100;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let r: number = 0; r < repeat; r++) {
     let count: number = 0;
-    (globalThis as any).count = count;
     for (let i: number = 2; i < n; i++) {
       if (is_prime(i)) {
         count = count + 1;
       }
     }
     last = count;
   }
-  let end: number = performance.now() * 1000000;
-  (globalThis as any).end = end;
-  let duration: number = Math.trunc((end - start) / 1000);
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":10,"B":33,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":12,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":15,"B":14,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":15,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":16,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":17,"B":1,"C":1,"D":16,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":17,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":19,"B":12,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":12,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":21,"B":14,"C":20,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":16,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":22,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":23,"B":9,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":23,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":1,"A":25,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":26,"B":25,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":28,"B":26,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":1,"A":29,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":31,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":32,"B":30,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":33,"B":29,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":34,"B":31,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":35,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":36,"B":2,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":36,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":37,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":8,"B":7,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":8,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":9,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":11,"B":9,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":11,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":14,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":16,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 10","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -108,4 +108,3 @@ L1:
   Const        r15, true
   Return       r15
   Return       r0
-
---FILE---
@@ -1,46 +1,44 @@
 // Generated by Mochi TypeScript compiler
 
 function is_prime(n: number): boolean {
-  if (n < 2) {
+  if ((n < 2)) {
     return false;
   }
-  for (let i: number = 2; i < n - 1; i++) {
-    if (n % i == 0) {
+  for (let i: number = 2; i < (n - 1); i++) {
+    if (((n % i) == 0)) {
       return false;
     }
   }
   return true;
 }
 
+let duration: number;
+let end: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let repeat: number = 100;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 20;
+  repeat = 100;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let r: number = 0; r < repeat; r++) {
     let count: number = 0;
-    (globalThis as any).count = count;
     for (let i: number = 2; i < n; i++) {
       if (is_prime(i)) {
         count = count + 1;
       }
     }
     last = count;
   }
-  let end: number = performance.now() * 1000000;
-  (globalThis as any).end = end;
-  let duration: number = Math.trunc((end - start) / 1000);
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":10,"B":33,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":12,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":15,"B":14,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":15,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":16,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":17,"B":1,"C":1,"D":16,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":17,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":19,"B":12,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":12,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":21,"B":14,"C":20,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":16,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":22,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":23,"B":9,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":23,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":1,"A":25,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":26,"B":25,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":28,"B":26,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":1,"A":29,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":31,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":32,"B":30,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":33,"B":29,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":34,"B":31,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":35,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":36,"B":2,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":36,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":37,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":8,"B":7,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":8,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":9,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":11,"B":9,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":11,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":14,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":16,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 20","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -108,4 +108,3 @@ L1:
   Const        r15, true
   Return       r15
   Return       r0
-
---FILE---
@@ -1,46 +1,44 @@
 // Generated by Mochi TypeScript compiler
 
 function is_prime(n: number): boolean {
-  if (n < 2) {
+  if ((n < 2)) {
     return false;
   }
-  for (let i: number = 2; i < n - 1; i++) {
-    if (n % i == 0) {
+  for (let i: number = 2; i < (n - 1); i++) {
+    if (((n % i) == 0)) {
       return false;
     }
   }
   return true;
 }
 
+let duration: number;
+let end: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let repeat: number = 100;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 30;
+  repeat = 100;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let r: number = 0; r < repeat; r++) {
     let count: number = 0;
-    (globalThis as any).count = count;
     for (let i: number = 2; i < n; i++) {
       if (is_prime(i)) {
         count = count + 1;
       }
     }
     last = count;
   }
-  let end: number = performance.now() * 1000000;
-  (globalThis as any).end = end;
-  let duration: number = Math.trunc((end - start) / 1000);
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  end = performance.now() * 1000000;
+  duration = Math.trunc((end - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":10,"B":33,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":12,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":15,"B":14,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":15,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":16,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":17,"B":1,"C":1,"D":16,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":17,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":19,"B":12,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":12,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":21,"B":14,"C":20,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":14,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":16,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":22,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":23,"B":9,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":9,"B":23,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":1,"A":25,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":26,"B":25,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":28,"B":26,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":1,"A":29,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":31,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":32,"B":30,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":33,"B":29,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":34,"B":31,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":35,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":36,"B":2,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":36,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":37,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":8,"B":7,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":8,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":9,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":11,"B":9,"C":10,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":11,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":14,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":7,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":16,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 30","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return total
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function sum_loop(n: number): number {
   let total: number = 0;
-  (globalThis as any).total = total;
   for (let i: number = 1; i < n; i++) {
     total = total + i;
   }
   return total;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 10;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 10;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = sum_loop(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":48,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return total
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function sum_loop(n: number): number {
   let total: number = 0;
-  (globalThis as any).total = total;
   for (let i: number = 1; i < n; i++) {
     total = total + i;
   }
   return total;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 20;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 20;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = sum_loop(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":48,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }
---FILE---
@@ -68,4 +68,3 @@ L0:
   // return total
   Return       r2
   Return       r0
-
---FILE---
@@ -2,35 +2,31 @@
 
 function sum_loop(n: number): number {
   let total: number = 0;
-  (globalThis as any).total = total;
   for (let i: number = 1; i < n; i++) {
     total = total + i;
   }
   return total;
 }
 
+let duration: number;
+let last: number;
+let n: number;
+let repeat: number;
+let start: number;
+
 function main(): void {
-  let n: number = 30;
-  (globalThis as any).n = n;
-  let repeat: number = 1000;
-  (globalThis as any).repeat = repeat;
-  let last: number = 0;
-  (globalThis as any).last = last;
-  let start: number = performance.now() * 1000000;
-  (globalThis as any).start = start;
+  n = 30;
+  repeat = 1000;
+  last = 0;
+  start = performance.now() * 1000000;
   for (let i: number = 0; i < repeat; i++) {
     last = sum_loop(n);
   }
-  let duration: number = Math.trunc(
-    (performance.now() * 1000000 - start) / 1000,
-  );
-  (globalThis as any).duration = duration;
-  console.log(
-    _json({
-      duration_us: duration,
-      output: last,
-    }),
-  );
+  duration = Math.trunc((performance.now() * 1000000 - start) / 1000);
+  console.log(_json({
+    "duration_us": duration,
+    "output": last,
+  }));
 }
 function _json(v: any): string {
   function _sort(x: any): any {
---FILE---
@@ -1,20 +1,13 @@
 package main
-
 import (
 	"encoding/json"
-	"mochi/runtime/vm"
 	"os"
+	"mochi/runtime/vm"
 )
-
 var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":10,"B":9,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":10,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":11,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":5,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":14,"B":9,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":9,"B":14,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":16,"B":15,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":18,"B":16,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":19,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":20,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":22,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":23,"B":19,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":24,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":25,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":26,"B":2,"C":22,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":27,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":48,"A":6,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
-
 func main() {
 	var p vm.Program
-	if err := json.Unmarshal(progData, &p); err != nil {
-		panic(err)
-	}
+	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
 	m := vm.New(&p, os.Stdout)
-	if err := m.Run(); err != nil {
-		panic(err)
-	}
+	if err := m.Run(); err != nil { panic(err) }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states regeneration of benchmark outputs and BENCHMARK.md update, which matches the 55 files changed including updated benchmark output files and documentation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description correctly describes regenerating benchmark outputs and updating BENCHMARK.md, which aligns with the actual changes to benchmark output files and documentation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Description accurately describes regenerating benchmark outputs via mochi-bench and updating BENCHMARK.md with latest results, which matches the actual code changes including updated benchmark output files and documentation with new timing results.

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
