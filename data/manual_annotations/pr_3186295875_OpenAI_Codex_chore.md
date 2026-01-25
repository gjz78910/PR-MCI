# PR Annotation: 3186295875

## 📊 PR Metadata

- **PR ID:** 3186295875
- **PR Number:** #3976
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/mochilang/mochi/pull/3976

## 📈 Code Change Statistics

- **Files Changed:** 43
  - Source files: 42
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +705 / -892 (total churn: 1597)
- **File types:** .out:42|.md:1

---

## 📝 PR Title

```
Regenerate benchmark output
```

## 📄 PR Description (Body)

```
## Summary
- rerun Mochi benchmarks
- regenerate benchmark outputs and docs

## Testing
- `go test ./... --vet=off`

------
https://chatgpt.com/codex/tasks/task_e_68615f3352788320a2b43302c582b05d
```

---

## 📁 Files Changed

BENCHMARK.md|bench/out/math_fact_rec_10.ir.out|bench/out/math_fact_rec_10.vm.go.out|bench/out/math_fact_rec_20.ir.out|bench/out/math_fact_rec_20.vm.go.out|bench/out/math_fact_rec_30.ir.out|bench/out/math_fact_rec_30.vm.go.out|bench/out/math_fib_iter_10.ir.out|bench/out/math_fib_iter_10.vm.go.out|bench/out/math_fib_iter_20.ir.out|bench/out/math_fib_iter_20.vm.go.out|bench/out/math_fib_iter_30.ir.out|bench/out/math_fib_iter_30.vm.go.out|bench/out/math_fib_rec_10.ir.out|bench/out/math_fib_rec_10.vm.go.out|bench/out/math_fib_rec_20.ir.out|bench/out/math_fib_rec_20.vm.go.out|bench/out/math_fib_rec_30.ir.out|bench/out/math_fib_rec_30.vm.go.out|bench/out/math_matrix_mul_10.ir.out|bench/out/math_matrix_mul_10.vm.go.out|bench/out/math_matrix_mul_20.ir.out|bench/out/math_matrix_mul_20.vm.go.out|bench/out/math_matrix_mul_30.ir.out|bench/out/math_matrix_mul_30.vm.go.out|bench/out/math_mul_loop_10.ir.out|bench/out/math_mul_loop_10.vm.go.out|bench/out/math_mul_loop_20.ir.out|bench/out/math_mul_loop_20.vm.go.out|bench/out/math_mul_loop_30.ir.out|bench/out/math_mul_loop_30.vm.go.out|bench/out/math_prime_count_10.ir.out|bench/out/math_prime_count_10.vm.go.out|bench/out/math_prime_count_20.ir.out|bench/out/math_prime_count_20.vm.go.out|bench/out/math_prime_count_30.ir.out|bench/out/math_prime_count_30.vm.go.out|bench/out/math_sum_loop_10.ir.out|bench/out/math_sum_loop_10.vm.go.out|bench/out/math_sum_loop_20.ir.out|bench/out/math_sum_loop_20.vm.go.out|bench/out/math_sum_loop_30.ir.out|bench/out/math_sum_loop_30.vm.go.out

---

## 🔧 Code Patches (Full Diffs)

@@ -4,185 +4,185 @@
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 3 | best |
+| Mochi (VM) | 9 | +200.0% |
 | Mochi (Go) | 9 | +200.0% |
-| Mochi (VM) | 10 | +233.3% |
-| Typescript | 479 | +15866.7% |
-| Python | 613 | +20333.3% |
+| Python | 617 | +20466.7% |
+| Typescript | 873 | +29000.0% |
 
 ## math.fact_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 6 | best |
-| Mochi (VM) | 17 | +183.3% |
 | Mochi (Go) | 17 | +183.3% |
-| Typescript | 756 | +12500.0% |
-| Python | 1501 | +24916.7% |
+| Mochi (VM) | 22 | +266.7% |
+| Typescript | 707 | +11683.3% |
+| Python | 1297 | +21516.7% |
 
 ## math.fact_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 9 | best |
 | Mochi (Go) | 28 | +211.1% |
 | Mochi (VM) | 35 | +288.9% |
-| Typescript | 1056 | +11633.3% |
-| Python | 1932 | +21366.7% |
+| Typescript | 1167 | +12866.7% |
+| Python | 1988 | +21988.9% |
 
 ## math.fib_iter.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 3 | best |
 | Mochi (Go) | 7 | +133.3% |
 | Mochi (VM) | 9 | +200.0% |
-| Python | 409 | +13533.3% |
-| Typescript | 420 | +13900.0% |
+| Typescript | 297 | +9800.0% |
+| Python | 408 | +13500.0% |
 
 ## math.fib_iter.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 6 | best |
-| Mochi (VM) | 13 | +116.7% |
 | Mochi (Go) | 13 | +116.7% |
-| Typescript | 501 | +8250.0% |
-| Python | 676 | +11166.7% |
+| Mochi (VM) | 16 | +166.7% |
+| Typescript | 375 | +6150.0% |
+| Python | 677 | +11183.3% |
 
 ## math.fib_iter.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 9 | best |
-| Mochi (VM) | 18 | +100.0% |
 | Mochi (Go) | 18 | +100.0% |
-| Typescript | 718 | +7877.8% |
-| Python | 935 | +10288.9% |
+| Mochi (VM) | 23 | +155.6% |
+| Typescript | 493 | +5377.8% |
+| Python | 1018 | +11211.1% |
 
 ## math.fib_rec.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | Mochi (VM) | 0 | best |
 | Mochi (Go) | 0 | best |
 | C | 0 | best |
-| Python | 11 | ++Inf% |
-| Typescript | 24 | ++Inf% |
+| Python | 15 | ++Inf% |
+| Typescript | 27 | ++Inf% |
 
 ## math.fib_rec.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 16 | best |
-| Mochi (VM) | 35 | +118.8% |
 | Mochi (Go) | 35 | +118.8% |
-| Typescript | 747 | +4568.8% |
-| Python | 1023 | +6293.8% |
+| Mochi (VM) | 44 | +175.0% |
+| Typescript | 538 | +3262.5% |
+| Python | 1028 | +6325.0% |
 
 ## math.fib_rec.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| C | 1442 | best |
-| Mochi (Go) | 4365 | +202.7% |
-| Mochi (VM) | 4425 | +206.9% |
-| Typescript | 9610 | +566.4% |
-| Python | 127407 | +8735.4% |
+| C | 1461 | best |
+| Mochi (VM) | 4413 | +202.1% |
+| Mochi (Go) | 4421 | +202.6% |
+| Typescript | 9620 | +558.5% |
+| Python | 128311 | +8682.4% |
 
 ## math.matrix_mul.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| Mochi (Go) | 318 | best |
-| Mochi (VM) | 588 | +84.9% |
-| Python | 800 | +151.6% |
-| Typescript | 1126 | +254.1% |
+| Mochi (VM) | 107 | best |
+| Mochi (Go) | 145 | +35.5% |
+| Python | 791 | +639.3% |
+| Typescript | 6236 | +5728.0% |
 
 ## math.matrix_mul.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| Mochi (VM) | 795 | best |
-| Mochi (Go) | 1763 | +121.8% |
-| Typescript | 2334 | +193.6% |
-| Python | 5466 | +587.5% |
+| Mochi (Go) | 697 | best |
+| Typescript | 2519 | +261.4% |
+| Python | 5572 | +699.4% |
+| Mochi (VM) | 8058 | +1056.1% |
 
 ## math.matrix_mul.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
-| Mochi (Go) | 1902 | best |
-| Mochi (VM) | 2080 | +9.4% |
-| Python | 16975 | +792.5% |
-| Typescript | 22316 | +1073.3% |
+| Mochi (Go) | 1810 | best |
+| Mochi (VM) | 1818 | +0.4% |
+| Typescript | 16346 | +803.1% |
+| Python | 17284 | +854.9% |
 
 ## math.mul_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 2 | best |
-| Mochi (Go) | 7 | +250.0% |
-| Mochi (VM) | 8 | +300.0% |
-| Typescript | 318 | +15800.0% |
-| Python | 389 | +19350.0% |
+| Mochi (VM) | 6 | +200.0% |
+| Mochi (Go) | 6 | +200.0% |
+| Typescript | 269 | +13350.0% |
+| Python | 374 | +18600.0% |
 
 ## math.mul_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 5 | best |
 | Mochi (Go) | 12 | +140.0% |
 | Mochi (VM) | 15 | +200.0% |
-| Typescript | 617 | +12240.0% |
-| Python | 740 | +14700.0% |
+| Typescript | 541 | +10720.0% |
+| Python | 739 | +14680.0% |
 
 ## math.mul_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 8 | best |
-| Mochi (Go) | 18 | +125.0% |
-| Mochi (VM) | 22 | +175.0% |
-| Typescript | 495 | +6087.5% |
-| Python | 1163 | +14437.5% |
+| Mochi (VM) | 18 | +125.0% |
+| Mochi (Go) | 30 | +275.0% |
+| Python | 1180 | +14650.0% |
+| Typescript | 2600 | +32400.0% |
 
 ## math.prime_count.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 1 | best |
-| Mochi (VM) | 3 | +200.0% |
 | Mochi (Go) | 3 | +200.0% |
+| Mochi (VM) | 4 | +300.0% |
+| Typescript | 192 | +19100.0% |
 | Python | 201 | +20000.0% |
-| Typescript | 281 | +28000.0% |
 
 ## math.prime_count.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 8 | best |
+| Mochi (VM) | 19 | +137.5% |
 | Mochi (Go) | 19 | +137.5% |
-| Mochi (VM) | 23 | +187.5% |
-| Typescript | 287 | +3487.5% |
-| Python | 546 | +6725.0% |
+| Typescript | 325 | +3962.5% |
+| Python | 562 | +6925.0% |
 
 ## math.prime_count.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 17 | best |
 | Mochi (Go) | 36 | +111.8% |
-| Mochi (VM) | 45 | +164.7% |
-| Typescript | 451 | +2552.9% |
-| Python | 959 | +5541.2% |
+| Mochi (VM) | 68 | +300.0% |
+| Typescript | 406 | +2288.2% |
+| Python | 904 | +5217.6% |
 
 ## math.sum_loop.10
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
-| Mochi (VM) | 8 | ++Inf% |
-| Mochi (Go) | 8 | ++Inf% |
-| Typescript | 226 | ++Inf% |
-| Python | 338 | ++Inf% |
+| Mochi (VM) | 6 | ++Inf% |
+| Mochi (Go) | 6 | ++Inf% |
+| Typescript | 244 | ++Inf% |
+| Python | 335 | ++Inf% |
 
 ## math.sum_loop.20
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
 | Mochi (Go) | 12 | ++Inf% |
-| Mochi (VM) | 14 | ++Inf% |
-| Typescript | 481 | ++Inf% |
-| Python | 541 | ++Inf% |
+| Mochi (VM) | 15 | ++Inf% |
+| Typescript | 380 | ++Inf% |
+| Python | 540 | ++Inf% |
 
 ## math.sum_loop.30
 | Language | Time (µs) | +/- |
 | --- | ---: | --- |
 | C | 0 | best |
+| Mochi (VM) | 18 | ++Inf% |
 | Mochi (Go) | 18 | ++Inf% |
-| Mochi (VM) | 22 | ++Inf% |
-| Typescript | 578 | ++Inf% |
-| Python | 778 | ++Inf% |
+| Typescript | 570 | ++Inf% |
+| Python | 859 | ++Inf% |
 
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 10
   Const        r0, 10
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fact_rec(n)
-  Move         r7, r0
-  Call         r3, fact_rec, r7
+  Move         r6, r0
+  Call         r3, fact_rec, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fact_rec(n: int): int {
-func fact_rec (regs=8)
+func fact_rec (regs=3)
   // if n == 0 {
   Const        r1, 0
   Equal        r2, r0, r1
   JumpIfFalse  r2, L0
   // return 1
-  Const        r3, 1
-  Return       r3
+  Const        r2, 1
+  Return       r2
 L0:
   // return n * fact_rec(n - 1)
-  Sub          r4, r0, r3
-  Call         r6, fact_rec, r4
-  Mul          r7, r0, r6
-  Return       r7
-  Return       r0
+  Sub          r1, r0, r2
+  Call         r2, fact_rec, r1
+  Mul          r1, r0, r2
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":6,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":7,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":2,"B":1,"C":1,"D":1,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5}],"NumRegs":3,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 20
   Const        r0, 20
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fact_rec(n)
-  Move         r7, r0
-  Call         r3, fact_rec, r7
+  Move         r6, r0
+  Call         r3, fact_rec, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fact_rec(n: int): int {
-func fact_rec (regs=8)
+func fact_rec (regs=3)
   // if n == 0 {
   Const        r1, 0
   Equal        r2, r0, r1
   JumpIfFalse  r2, L0
   // return 1
-  Const        r3, 1
-  Return       r3
+  Const        r2, 1
+  Return       r2
 L0:
   // return n * fact_rec(n - 1)
-  Sub          r4, r0, r3
-  Call         r6, fact_rec, r4
-  Mul          r7, r0, r6
-  Return       r7
-  Return       r0
+  Sub          r1, r0, r2
+  Call         r2, fact_rec, r1
+  Mul          r1, r0, r2
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":6,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":7,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":2,"B":1,"C":1,"D":1,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5}],"NumRegs":3,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 30
   Const        r0, 30
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fact_rec(n)
-  Move         r7, r0
-  Call         r3, fact_rec, r7
+  Move         r6, r0
+  Call         r3, fact_rec, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fact_rec(n: int): int {
-func fact_rec (regs=8)
+func fact_rec (regs=3)
   // if n == 0 {
   Const        r1, 0
   Equal        r2, r0, r1
   JumpIfFalse  r2, L0
   // return 1
-  Const        r3, 1
-  Return       r3
+  Const        r2, 1
+  Return       r2
 L0:
   // return n * fact_rec(n - 1)
-  Sub          r4, r0, r3
-  Call         r6, fact_rec, r4
-  Mul          r7, r0, r6
-  Return       r7
-  Return       r0
+  Sub          r1, r0, r2
+  Call         r2, fact_rec, r1
+  Mul          r1, r0, r2
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":6,"B":1,"C":1,"D":4,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":7,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":7,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":24,"A":2,"B":1,"C":1,"D":1,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":4,"A":1,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5}],"NumRegs":3,"NumParams":1,"Name":"fact_rec","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fact_rec(n: int): int {","  if n == 0 {","    return 1","  }","  return n * fact_rec(n - 1)","}","","// let n = 4","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fact_rec(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,62 +1,63 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 10
   Const        r0, 10
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fib(n)
-  Move         r7, r0
-  Call         r3, fib, r7
+  Move         r6, r0
+  Call         r3, fib, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=10)
+func fib (regs=5)
   // var a = 0
   Const        r1, 0
   Move         r2, r1
   // var b = 1
-  Const        r4, 1
-  // for i in 0..n {
-  Move         r5, r1
+  Const        r3, 1
 L1:
-  Less         r6, r5, r0
-  JumpIfFalse  r6, L0
+  // for i in 0..n {
+  Move         r4, r1
+  Less         r1, r4, r0
+  JumpIfFalse  r1, L0
   // a = b
-  Move         r2, r4
+  Move         r2, r3
   // for i in 0..n {
-  Const        r8, 1
-  Add          r5, r5, r8
+  Const        r1, 1
+  Add          r4, r4, r1
   Jump         L1
 L0:
   // return a
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":5,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":6,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":5,"B":5,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":1,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":4,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9}],"NumRegs":5,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,62 +1,63 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 20
   Const        r0, 20
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fib(n)
-  Move         r7, r0
-  Call         r3, fib, r7
+  Move         r6, r0
+  Call         r3, fib, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=10)
+func fib (regs=5)
   // var a = 0
   Const        r1, 0
   Move         r2, r1
   // var b = 1
-  Const        r4, 1
-  // for i in 0..n {
-  Move         r5, r1
+  Const        r3, 1
 L1:
-  Less         r6, r5, r0
-  JumpIfFalse  r6, L0
+  // for i in 0..n {
+  Move         r4, r1
+  Less         r1, r4, r0
+  JumpIfFalse  r1, L0
   // a = b
-  Move         r2, r4
+  Move         r2, r3
   // for i in 0..n {
-  Const        r8, 1
-  Add          r5, r5, r8
+  Const        r1, 1
+  Add          r4, r4, r1
   Jump         L1
 L0:
   // return a
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":5,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":6,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":5,"B":5,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":1,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":4,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9}],"NumRegs":5,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,62 +1,63 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 30
   Const        r0, 30
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = fib(n)
-  Move         r7, r0
-  Call         r3, fib, r7
+  Move         r6, r0
+  Call         r3, fib, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=10)
+func fib (regs=5)
   // var a = 0
   Const        r1, 0
   Move         r2, r1
   // var b = 1
-  Const        r4, 1
-  // for i in 0..n {
-  Move         r5, r1
+  Const        r3, 1
 L1:
-  Less         r6, r5, r0
-  JumpIfFalse  r6, L0
+  // for i in 0..n {
+  Move         r4, r1
+  Less         r1, r4, r0
+  JumpIfFalse  r1, L0
   // a = b
-  Move         r2, r4
+  Move         r2, r3
   // for i in 0..n {
-  Const        r8, 1
-  Add          r5, r5, r8
+  Const        r1, 1
+  Add          r4, r4, r1
   Jump         L1
 L0:
   // return a
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":5,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":6,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":5,"B":5,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":25},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":9,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":1,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":2,"A":4,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9}],"NumRegs":5,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  var a = 0","  var b = 1","  for i in 0..n {","    let tmp = a + b","    a = b","    b = tmp","  }","  return a","}","","// let n = 100","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = fib(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=13)
+func main (regs=6)
   // let n = 10
   Const        r0, 10
   // let start = now()
@@ -7,37 +7,38 @@ func main (regs=13)
   Move         r2, r0
   Call         r3, fib, r2
   // let duration = (now() - start) / 1000
-  Now          r4
-  SubInt       r5, r4, r1
-  Const        r6, 1000
-  DivInt       r7, r5, r6
+  Now          r2
+  SubInt       r4, r2, r1
+  Const        r2, 1000
+  DivInt       r1, r4, r2
   // "duration_us": duration,
-  Const        r8, "duration_us"
+  Const        r2, "duration_us"
   // "output": result,
-  Const        r9, "output"
+  Const        r4, "output"
   // "duration_us": duration,
-  Move         r10, r7
+  Move         r5, r2
+  Move         r2, r1
   // "output": result,
-  Move         r11, r3
+  Move         r1, r4
+  Move         r4, r3
   // json({
-  MakeMap      r12, 2, r8
-  JSON         r12
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=11)
+func fib (regs=4)
   // if n <= 1 { return n }
   Const        r1, 1
   LessEq       r2, r0, r1
   JumpIfFalse  r2, L0
   Return       r0
 L0:
   // return fib(n - 1) + fib(n - 2)
-  Sub          r3, r0, r1
-  Call         r5, fib, r3
-  Const        r7, 2
-  Sub          r6, r0, r7
-  Call         r9, fib, r6
-  Add          r10, r5, r9
-  Return       r10
-  Return       r0
+  Sub          r2, r0, r1
+  Call         r1, fib, r2
+  Const        r2, 2
+  Sub          r3, r0, r2
+  Call         r2, fib, r3
+  Add          r3, r1, r2
+  Return       r3
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":5,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":7,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":10,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":11,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":12,"B":2,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":13,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":3,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":5,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":9,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":10,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":11,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 10","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":4,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":1,"B":4,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":6,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":1,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":3,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":2,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":1,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3}],"NumRegs":4,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 10","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=13)
+func main (regs=6)
   // let n = 20
   Const        r0, 20
   // let start = now()
@@ -7,37 +7,38 @@ func main (regs=13)
   Move         r2, r0
   Call         r3, fib, r2
   // let duration = (now() - start) / 1000
-  Now          r4
-  SubInt       r5, r4, r1
-  Const        r6, 1000
-  DivInt       r7, r5, r6
+  Now          r2
+  SubInt       r4, r2, r1
+  Const        r2, 1000
+  DivInt       r1, r4, r2
   // "duration_us": duration,
-  Const        r8, "duration_us"
+  Const        r2, "duration_us"
   // "output": result,
-  Const        r9, "output"
+  Const        r4, "output"
   // "duration_us": duration,
-  Move         r10, r7
+  Move         r5, r2
+  Move         r2, r1
   // "output": result,
-  Move         r11, r3
+  Move         r1, r4
+  Move         r4, r3
   // json({
-  MakeMap      r12, 2, r8
-  JSON         r12
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=11)
+func fib (regs=4)
   // if n <= 1 { return n }
   Const        r1, 1
   LessEq       r2, r0, r1
   JumpIfFalse  r2, L0
   Return       r0
 L0:
   // return fib(n - 1) + fib(n - 2)
-  Sub          r3, r0, r1
-  Call         r5, fib, r3
-  Const        r7, 2
-  Sub          r6, r0, r7
-  Call         r9, fib, r6
-  Add          r10, r5, r9
-  Return       r10
-  Return       r0
+  Sub          r2, r0, r1
+  Call         r1, fib, r2
+  Const        r2, 2
+  Sub          r3, r0, r2
+  Call         r2, fib, r3
+  Add          r3, r1, r2
+  Return       r3
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":5,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":7,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":10,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":11,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":12,"B":2,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":13,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":3,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":5,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":9,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":10,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":11,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 20","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":4,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":1,"B":4,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":6,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":1,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":3,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":2,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":1,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3}],"NumRegs":4,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 20","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=13)
+func main (regs=6)
   // let n = 30
   Const        r0, 30
   // let start = now()
@@ -7,37 +7,38 @@ func main (regs=13)
   Move         r2, r0
   Call         r3, fib, r2
   // let duration = (now() - start) / 1000
-  Now          r4
-  SubInt       r5, r4, r1
-  Const        r6, 1000
-  DivInt       r7, r5, r6
+  Now          r2
+  SubInt       r4, r2, r1
+  Const        r2, 1000
+  DivInt       r1, r4, r2
   // "duration_us": duration,
-  Const        r8, "duration_us"
+  Const        r2, "duration_us"
   // "output": result,
-  Const        r9, "output"
+  Const        r4, "output"
   // "duration_us": duration,
-  Move         r10, r7
+  Move         r5, r2
+  Move         r2, r1
   // "output": result,
-  Move         r11, r3
+  Move         r1, r4
+  Move         r4, r3
   // json({
-  MakeMap      r12, 2, r8
-  JSON         r12
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun fib(n: int): int {
-func fib (regs=11)
+func fib (regs=4)
   // if n <= 1 { return n }
   Const        r1, 1
   LessEq       r2, r0, r1
   JumpIfFalse  r2, L0
   Return       r0
 L0:
   // return fib(n - 1) + fib(n - 2)
-  Sub          r3, r0, r1
-  Call         r5, fib, r3
-  Const        r7, 2
-  Sub          r6, r0, r7
-  Call         r9, fib, r6
-  Add          r10, r5, r9
-  Return       r10
-  Return       r0
+  Sub          r2, r0, r1
+  Call         r1, fib, r2
+  Const        r2, 2
+  Sub          r3, r0, r2
+  Call         r2, fib, r3
+  Add          r3, r1, r2
+  Return       r3
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":5,"B":4,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":7,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":10,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":11,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":12,"B":2,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":13,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":3,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":5,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":6,"B":0,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":9,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":10,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":11,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 30","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":29,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":24,"A":3,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":29,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":50,"A":4,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":54,"A":1,"B":4,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":1,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":6,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":10,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":3,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":1,"B":1,"C":1,"D":2,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":3,"B":0,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":24,"A":2,"B":1,"C":1,"D":3,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":1,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3}],"NumRegs":4,"NumParams":1,"Name":"fib","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun fib(n: int): int {","  if n \u003c= 1 { return n }","  return fib(n - 1) + fib(n - 2)","}","","// let n = 10","let n = 30","let start = now()","let result = fib(n)","let duration = (now() - start) / 1000","","json({","    \"duration_us\": duration,","    \"output\": result,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,119 +1,54 @@
-func main (regs=59)
+func main (regs=2)
   // let size = 10
   Const        r0, 10
-  // var a: list<list<int>> = []
-  Const        r2, []
-  // for i in 0..size {
-  Const        r3, 0
-  Move         r4, r3
-L2:
-  Less         r5, r4, r0
-  JumpIfFalse  r5, L0
-  // for j in 0..size {
-  Jump         L1
-  // a = a + [row]
-  MakeList     r17, 1, r16
-  Add          r2, r2, r17
-  // for i in 0..size {
-  Jump         L2
 L0:
-  // var b: list<list<int>> = []
-  Const        r22, []
-  // for i in 0..size {
-  Move         r4, r3
-L1:
-  Less         r23, r4, r0
-  JumpIfFalse  r23, L3
-  // var row: list<int> = []
-  Const        r25, []
   // for j in 0..size {
-  Move         r26, r3
-L5:
-  Less         r27, r26, r0
-  JumpIfFalse  r27, L4
-  Const        r32, 1
-  Add          r26, r26, r32
-  Jump         L5
-L4:
-  // b = b + [row]
-  Move         r34, r25
-  MakeList     r35, 1, r34
-  Add          r22, r22, r35
-  // for i in 0..size {
-  Const        r37, 1
-  Add          r4, r4, r37
-  Jump         L1
-L3:
-  // var last: list<list<int>> = []
-  Const        r40, []
-  // for i in 0..repeat {
-  Move         r4, r3
-L7:
-  Less         r42, r4, r0
-  JumpIfFalse  r42, L6
-  // last = matmul(a, b)
-  Call2        r40, matmul, r2, r22
-  // for i in 0..repeat {
-  Const        r46, 1
-  Add          r4, r4, r46
-  Jump         L7
-L6:
-  // "duration_us": duration,
-  Const        r52, "duration_us"
-  // "output": last[0][0], // last[0][0] type any does not support indexing
-  Const        r53, "output"
-  Index        r54, r40, r3
-  Index        r55, r54, r3
-  // json({
-  MakeMap      r58, 2, r52
-  JSON         r58
-  Return       r0
+  Jump         L0
 
   // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
-func matmul (regs=36)
+func matmul (regs=9)
   // let n = len(a)
   Len          r2, r0
   // let m = len(b[0])
   Const        r3, 0
   Index        r4, r1, r3
   Len          r5, r4
+L3:
   // let p = len(b)
-  Len          r6, r1
+  Len          r4, r1
   // var result: list<list<int>> = []
-  Const        r8, []
+  Const        r1, []
   // for i in 0..n {
-  Move         r9, r3
+  Move         r6, r3
 L4:
-  Less         r10, r9, r2
-  JumpIfFalse  r10, L0
+  Less         r7, r6, r2
+L0:
+  JumpIfFalse  r7, L0
   // var row: list<int> = []
-  Const        r12, []
+  Const        r7, []
   // for j in 0..m {
-  Move         r13, r3
-L3:
-  Less         r14, r13, r5
-  JumpIfFalse  r14, L1
+  Move         r2, r3
+  Less         r8, r2, r5
+  JumpIfFalse  r8, L1
   // for k in 0..p {
-  Less         r17, r3, r6
-  JumpIfFalse  r17, L2
+  Less         r8, r3, r4
+  JumpIfFalse  r8, L2
 L2:
   // row = row + [sum]
-  MakeList     r27, 1, r26
-  Add          r12, r12, r27
+  MakeList     r4, 1, r8
+  Add          r7, r7, r4
   // for j in 0..m {
-  Const        r29, 1
-  Add          r13, r13, r29
+  Const        r4, 1
+  Add          r2, r2, r4
   Jump         L3
 L1:
   // result = result + [row]
-  Move         r31, r12
-  MakeList     r32, 1, r31
-  Add          r8, r8, r32
+  Move         r4, r7
+  MakeList     r7, 1, r4
+  Add          r1, r1, r7
   // for i in 0..n {
-  Const        r34, 1
-  Add          r9, r9, r34
+  Const        r7, 1
+  Add          r6, r6, r7
   Jump         L4
-L0:
   // return result
-  Return       r8
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":5,"B":10,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":17,"B":1,"C":16,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":2,"B":2,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":22,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":23,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":23,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":25,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":26,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":27,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":27,"B":21,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":32,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":26,"B":26,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":16,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":34,"B":25,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":35,"B":1,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":22,"B":22,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":37,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":4,"B":4,"C":37,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":40,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":42,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":42,"B":35,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":40,"B":1,"C":2,"D":22,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":46,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":4,"B":4,"C":46,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":52,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":54,"B":40,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":54,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":58,"B":2,"C":52,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":58,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":59,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 10","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30}],"NumRegs":2,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":7,"B":6,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":7,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":8,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":8,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":4,"B":1,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":7,"B":7,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":2,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":7,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":1,"B":1,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":6,"B":6,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19}],"NumRegs":9,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 10","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,121 +1,54 @@
-func main (regs=60)
+func main (regs=2)
   // let size = 20
   Const        r0, 20
-  // let repeat = 10
-  Const        r1, 10
-  // var a: list<list<int>> = []
-  Const        r3, []
-  // for i in 0..size {
-  Const        r4, 0
-  Move         r5, r4
-L2:
-  Less         r6, r5, r0
-  JumpIfFalse  r6, L0
-  // for j in 0..size {
-  Jump         L1
-  // a = a + [row]
-  MakeList     r18, 1, r17
-  Add          r3, r3, r18
-  // for i in 0..size {
-  Jump         L2
 L0:
-  // var b: list<list<int>> = []
-  Const        r23, []
-  // for i in 0..size {
-  Move         r5, r4
-L1:
-  Less         r24, r5, r0
-  JumpIfFalse  r24, L3
-  // var row: list<int> = []
-  Const        r26, []
   // for j in 0..size {
-  Move         r27, r4
-L5:
-  Less         r28, r27, r0
-  JumpIfFalse  r28, L4
-  Const        r33, 1
-  Add          r27, r27, r33
-  Jump         L5
-L4:
-  // b = b + [row]
-  Move         r35, r26
-  MakeList     r36, 1, r35
-  Add          r23, r23, r36
-  // for i in 0..size {
-  Const        r38, 1
-  Add          r5, r5, r38
-  Jump         L1
-L3:
-  // var last: list<list<int>> = []
-  Const        r41, []
-  // for i in 0..repeat {
-  Move         r5, r4
-L7:
-  Less         r43, r5, r1
-  JumpIfFalse  r43, L6
-  // last = matmul(a, b)
-  Call2        r41, matmul, r3, r23
-  // for i in 0..repeat {
-  Const        r47, 1
-  Add          r5, r5, r47
-  Jump         L7
-L6:
-  // "duration_us": duration,
-  Const        r53, "duration_us"
-  // "output": last[0][0], // last[0][0] type any does not support indexing
-  Const        r54, "output"
-  Index        r55, r41, r4
-  Index        r56, r55, r4
-  // json({
-  MakeMap      r59, 2, r53
-  JSON         r59
-  Return       r0
+  Jump         L0
 
   // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
-func matmul (regs=36)
+func matmul (regs=9)
   // let n = len(a)
   Len          r2, r0
   // let m = len(b[0])
   Const        r3, 0
   Index        r4, r1, r3
   Len          r5, r4
+L3:
   // let p = len(b)
-  Len          r6, r1
+  Len          r4, r1
   // var result: list<list<int>> = []
-  Const        r8, []
+  Const        r1, []
   // for i in 0..n {
-  Move         r9, r3
+  Move         r6, r3
 L4:
-  Less         r10, r9, r2
-  JumpIfFalse  r10, L0
+  Less         r7, r6, r2
+L0:
+  JumpIfFalse  r7, L0
   // var row: list<int> = []
-  Const        r12, []
+  Const        r7, []
   // for j in 0..m {
-  Move         r13, r3
-L3:
-  Less         r14, r13, r5
-  JumpIfFalse  r14, L1
+  Move         r2, r3
+  Less         r8, r2, r5
+  JumpIfFalse  r8, L1
   // for k in 0..p {
-  Less         r17, r3, r6
-  JumpIfFalse  r17, L2
+  Less         r8, r3, r4
+  JumpIfFalse  r8, L2
 L2:
   // row = row + [sum]
-  MakeList     r27, 1, r26
-  Add          r12, r12, r27
+  MakeList     r4, 1, r8
+  Add          r7, r7, r4
   // for j in 0..m {
-  Const        r29, 1
-  Add          r13, r13, r29
+  Const        r4, 1
+  Add          r2, r2, r4
   Jump         L3
 L1:
   // result = result + [row]
-  Move         r31, r12
-  MakeList     r32, 1, r31
-  Add          r8, r8, r32
+  Move         r4, r7
+  MakeList     r7, 1, r4
+  Add          r1, r1, r7
   // for i in 0..n {
-  Const        r34, 1
-  Add          r9, r9, r34
+  Const        r7, 1
+  Add          r6, r6, r7
   Jump         L4
-L0:
   // return result
-  Return       r8
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":6,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":18,"B":1,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":3,"B":3,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":24,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":24,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":27,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":28,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":28,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":33,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":27,"B":27,"C":33,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":35,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":36,"B":1,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":23,"B":23,"C":36,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":38,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":5,"B":5,"C":38,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":41,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":43,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":43,"B":36,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":41,"B":1,"C":3,"D":23,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":47,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":5,"B":5,"C":47,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":54,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":41,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":56,"B":55,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":59,"B":2,"C":53,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":59,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":60,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 20","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30}],"NumRegs":2,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":7,"B":6,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":7,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":8,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":8,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":4,"B":1,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":7,"B":7,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":2,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":7,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":1,"B":1,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":6,"B":6,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19}],"NumRegs":9,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 20","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,121 +1,54 @@
-func main (regs=60)
+func main (regs=2)
   // let size = 30
   Const        r0, 30
-  // let repeat = 10
-  Const        r1, 10
-  // var a: list<list<int>> = []
-  Const        r3, []
-  // for i in 0..size {
-  Const        r4, 0
-  Move         r5, r4
-L2:
-  Less         r6, r5, r0
-  JumpIfFalse  r6, L0
-  // for j in 0..size {
-  Jump         L1
-  // a = a + [row]
-  MakeList     r18, 1, r17
-  Add          r3, r3, r18
-  // for i in 0..size {
-  Jump         L2
 L0:
-  // var b: list<list<int>> = []
-  Const        r23, []
-  // for i in 0..size {
-  Move         r5, r4
-L1:
-  Less         r24, r5, r0
-  JumpIfFalse  r24, L3
-  // var row: list<int> = []
-  Const        r26, []
   // for j in 0..size {
-  Move         r27, r4
-L5:
-  Less         r28, r27, r0
-  JumpIfFalse  r28, L4
-  Const        r33, 1
-  Add          r27, r27, r33
-  Jump         L5
-L4:
-  // b = b + [row]
-  Move         r35, r26
-  MakeList     r36, 1, r35
-  Add          r23, r23, r36
-  // for i in 0..size {
-  Const        r38, 1
-  Add          r5, r5, r38
-  Jump         L1
-L3:
-  // var last: list<list<int>> = []
-  Const        r41, []
-  // for i in 0..repeat {
-  Move         r5, r4
-L7:
-  Less         r43, r5, r1
-  JumpIfFalse  r43, L6
-  // last = matmul(a, b)
-  Call2        r41, matmul, r3, r23
-  // for i in 0..repeat {
-  Const        r47, 1
-  Add          r5, r5, r47
-  Jump         L7
-L6:
-  // "duration_us": duration,
-  Const        r53, "duration_us"
-  // "output": last[0][0], // last[0][0] type any does not support indexing
-  Const        r54, "output"
-  Index        r55, r41, r4
-  Index        r56, r55, r4
-  // json({
-  MakeMap      r59, 2, r53
-  JSON         r59
-  Return       r0
+  Jump         L0
 
   // fun matmul(a: list<list<int>>, b: list<list<int>>): list<list<int>> {
-func matmul (regs=36)
+func matmul (regs=9)
   // let n = len(a)
   Len          r2, r0
   // let m = len(b[0])
   Const        r3, 0
   Index        r4, r1, r3
   Len          r5, r4
+L3:
   // let p = len(b)
-  Len          r6, r1
+  Len          r4, r1
   // var result: list<list<int>> = []
-  Const        r8, []
+  Const        r1, []
   // for i in 0..n {
-  Move         r9, r3
+  Move         r6, r3
 L4:
-  Less         r10, r9, r2
-  JumpIfFalse  r10, L0
+  Less         r7, r6, r2
+L0:
+  JumpIfFalse  r7, L0
   // var row: list<int> = []
-  Const        r12, []
+  Const        r7, []
   // for j in 0..m {
-  Move         r13, r3
-L3:
-  Less         r14, r13, r5
-  JumpIfFalse  r14, L1
+  Move         r2, r3
+  Less         r8, r2, r5
+  JumpIfFalse  r8, L1
   // for k in 0..p {
-  Less         r17, r3, r6
-  JumpIfFalse  r17, L2
+  Less         r8, r3, r4
+  JumpIfFalse  r8, L2
 L2:
   // row = row + [sum]
-  MakeList     r27, 1, r26
-  Add          r12, r12, r27
+  MakeList     r4, 1, r8
+  Add          r7, r7, r4
   // for j in 0..m {
-  Const        r29, 1
-  Add          r13, r13, r29
+  Const        r4, 1
+  Add          r2, r2, r4
   Jump         L3
 L1:
   // result = result + [row]
-  Move         r31, r12
-  MakeList     r32, 1, r31
-  Add          r8, r8, r32
+  Move         r4, r7
+  MakeList     r7, 1, r4
+  Add          r1, r1, r7
   // for i in 0..n {
-  Const        r34, 1
-  Add          r9, r9, r34
+  Const        r7, 1
+  Add          r6, r6, r7
   Jump         L4
-L0:
   // return result
-  Return       r8
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":27},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":9,"A":6,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":13,"A":6,"B":11,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":18,"A":18,"B":1,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":2,"A":3,"B":3,"C":18,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":33},{"Op":12,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":28},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":36},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":9,"A":24,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":13,"A":24,"B":28,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":26,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":38},{"Op":1,"A":27,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":9,"A":28,"B":27,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":13,"A":28,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":0,"A":33,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":2,"A":27,"B":27,"C":33,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":12,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":39},{"Op":1,"A":35,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":18,"A":36,"B":1,"C":35,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":2,"A":23,"B":23,"C":36,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":42},{"Op":0,"A":38,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":2,"A":5,"B":5,"C":38,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":12,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":37},{"Op":0,"A":41,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":45},{"Op":1,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":9,"A":43,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":13,"A":43,"B":36,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":23,"A":41,"B":1,"C":3,"D":23,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":48},{"Op":0,"A":47,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":2,"A":5,"B":5,"C":47,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":12,"A":30,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":47},{"Op":0,"A":53,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":55},{"Op":0,"A":54,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":55,"B":41,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":15,"A":56,"B":55,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":56},{"Op":19,"A":59,"B":2,"C":53,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":30,"A":59,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":54},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":60,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":9,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":10,"B":9,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":10,"B":26,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":12,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":13,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":14,"B":13,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":14,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":17,"B":3,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":17,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":27,"B":1,"C":26,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":12,"B":12,"C":27,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":29,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":13,"B":13,"C":29,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":31,"B":12,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":32,"B":1,"C":31,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":8,"B":8,"C":32,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":34,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":9,"B":9,"C":34,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":36,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 30","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":23},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30}],"NumRegs":2,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":14,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":15,"A":4,"B":1,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":14,"A":4,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":6},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":9,"A":7,"B":6,"C":2,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":13,"A":7,"B":8,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":5,"Int":0,"Float":0,"Str":"","Bool":false,"List":[],"Map":null,"Func":null},"Line":8},{"Op":1,"A":2,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":13,"A":8,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":9,"A":8,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":13,"A":8,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":18,"A":4,"B":1,"C":8,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":7,"B":7,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":2,"A":2,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":12,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":1,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":18,"A":7,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":2,"A":1,"B":1,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":2,"A":6,"B":6,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":7},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19}],"NumRegs":9,"NumParams":2,"Name":"matmul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun matmul(a: list\u003clist\u003cint\u003e\u003e, b: list\u003clist\u003cint\u003e\u003e): list\u003clist\u003cint\u003e\u003e {","  let n = len(a)","  let m = len(b[0])","  let p = len(b)","","  var result: list\u003clist\u003cint\u003e\u003e = []","  for i in 0..n {","    var row: list\u003cint\u003e = []","    for j in 0..m {","      var sum: int = 0","      for k in 0..p {","        sum = sum + a[i][k] * b[k][j]","      }","      row = row + [sum]","    }","    result = result + [row]","  }","  // json(result)","  return result","}","","// let size = 10","let size = 30","let repeat = 10","","// build input matrices","var a: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i + j]","  }","  a = a + [row]","}","","var b: list\u003clist\u003cint\u003e\u003e = []","for i in 0..size {","  var row: list\u003cint\u003e = []","  for j in 0..size {","    row = row + [i * j]","  }","  b = b + [row]","}","","var last: list\u003clist\u003cint\u003e\u003e = []","let start = now()","for i in 0..repeat {","  last = matmul(a, b)","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end-start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last[0][0], // last[0][0] type any does not support indexing","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,58 +1,59 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 10
   Const        r0, 10
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = mul(n)
-  Move         r7, r0
-  Call         r3, mul, r7
+  Move         r6, r0
+  Call         r3, mul, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun mul(n: int): int {
-func mul (regs=8)
+func mul (regs=4)
   // var result = 1
   Const        r1, 1
   Move         r2, r1
   // for i in 1..n {
   Move         r3, r1
 L1:
-  Less         r4, r3, r0
-  JumpIfFalse  r4, L0
+  Less         r1, r3, r0
+  JumpIfFalse  r1, L0
   // result = result * i
   MulInt       r2, r2, r3
   // for i in 1..n {
   Jump         L1
 L0:
   // return result
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 10","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 10","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,58 +1,59 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 20
   Const        r0, 20
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = mul(n)
-  Move         r7, r0
-  Call         r3, mul, r7
+  Move         r6, r0
+  Call         r3, mul, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun mul(n: int): int {
-func mul (regs=8)
+func mul (regs=4)
   // var result = 1
   Const        r1, 1
   Move         r2, r1
   // for i in 1..n {
   Move         r3, r1
 L1:
-  Less         r4, r3, r0
-  JumpIfFalse  r4, L0
+  Less         r1, r3, r0
+  JumpIfFalse  r1, L0
   // result = result * i
   MulInt       r2, r2, r3
   // for i in 1..n {
   Jump         L1
 L0:
   // return result
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 20","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 20","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,58 +1,59 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 30
   Const        r0, 30
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = mul(n)
-  Move         r7, r0
-  Call         r3, mul, r7
+  Move         r6, r0
+  Call         r3, mul, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun mul(n: int): int {
-func mul (regs=8)
+func mul (regs=4)
   // var result = 1
   Const        r1, 1
   Move         r2, r1
   // for i in 1..n {
   Move         r3, r1
 L1:
-  Less         r4, r3, r0
-  JumpIfFalse  r4, L0
+  Less         r1, r3, r0
+  JumpIfFalse  r1, L0
   // result = result * i
   MulInt       r2, r2, r3
   // for i in 1..n {
   Jump         L1
 L0:
   // return result
   Return       r2
-  Return       r0
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":4,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":4,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":8,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 30","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":12},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":2,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":52,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":12,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"mul","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun mul(n: int): int {","  var result = 1","  for i in 1..n {","    result = result * i","  }","  return result","}","","let n = 30","// let n = 50","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = mul(n)","}","let duration = (now() - start) / 1000","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=28)
+func main (regs=10)
   // let n = 10
   Const        r0, 10
   // let repeat = 100
@@ -10,85 +10,84 @@ func main (regs=28)
   Now          r4
   // for r in 0..repeat {
   Move         r5, r2
-L4:
+L0:
   Less         r6, r5, r1
+L2:
   JumpIfFalse  r6, L0
   // var count = 0
-  Move         r7, r2
+  Move         r1, r2
+L1:
   // for i in 2..n {
-  Const        r9, 2
-L3:
-  Less         r10, r9, r0
-  JumpIfFalse  r10, L1
+  Const        r2, 2
+  Less         r7, r2, r0
+  JumpIfFalse  r7, L0
   // if is_prime(i) {
-  Move         r11, r9
-  Call         r12, is_prime, r11
-  JumpIfFalse  r12, L2
+  Move         r8, r2
+  Call         r9, is_prime, r8
+  JumpIfFalse  r9, L1
   // count = count + 1
-  Const        r13, 1
-  AddInt       r7, r7, r13
-L2:
+  Const        r9, 1
+  AddInt       r1, r1, r9
   // for i in 2..n {
-  Const        r15, 1
-  Add          r9, r9, r15
-  Jump         L3
-L1:
+  Const        r9, 1
+  Add          r2, r2, r9
+  Jump         L2
   // last = count
-  Move         r3, r7
+  Move         r3, r1
   // for r in 0..repeat {
-  Const        r17, 1
-  Add          r5, r5, r17
-  Jump         L4
-L0:
+  Const        r9, 1
+  Add          r5, r5, r9
+  Jump         L0
   // let end = now()
-  Now          r19
+  Now          r9
   // let duration = (end - start) / 1000
-  SubInt       r20, r19, r4
-  Const        r21, 1000
-  DivInt       r22, r20, r21
+  SubInt       r6, r9, r4
+  Const        r9, 1000
+  DivInt       r4, r6, r9
   // "duration_us": duration,
-  Const        r23, "duration_us"
+  Const        r9, "duration_us"
   // "output": last,
-  Const        r24, "output"
+  Const        r6, "output"
   // "duration_us": duration,
-  Move         r25, r22
+  Move         r5, r9
+  Move         r9, r4
   // "output": last,
-  Move         r26, r3
+  Move         r4, r6
+  Move         r6, r3
   // json({
-  MakeMap      r27, 2, r23
-  JSON         r27
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun is_prime(n: int): bool {
-func is_prime (regs=14)
+func is_prime (regs=6)
   // if n < 2 { return false }
   Const        r1, 2
+L3:
   Less         r2, r0, r1
   JumpIfFalse  r2, L0
-  Const        r3, false
-  Return       r3
+  Const        r2, false
 L0:
+  Return       r2
   // for i in 2..(n - 1) {
-  Const        r4, 1
-  Sub          r5, r0, r4
-  Move         r6, r1
-L3:
-  Less         r7, r6, r5
-  JumpIfFalse  r7, L1
+  Const        r3, 1
+  Sub          r4, r0, r3
+  Move         r3, r1
+  Less         r1, r3, r4
+  JumpIfFalse  r1, L1
   // if n % i == 0 {
-  Mod          r8, r0, r6
-  Const        r9, 0
-  Equal        r10, r8, r9
-  JumpIfFalse  r10, L2
+  Mod          r1, r0, r3
+  Const        r4, 0
+  Equal        r5, r1, r4
+  JumpIfFalse  r5, L2
   // return false
-  Return       r3
+  Return       r2
 L2:
   // for i in 2..(n - 1) {
-  Const        r11, 1
-  Add          r6, r6, r11
+  Const        r5, 1
+  Add          r3, r3, r5
   Jump         L3
 L1:
   // return true
-  Const        r13, true
-  Return       r13
-  Return       r0
+  Const        r5, true
+  Return       r5
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":10,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":10,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":11,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":12,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":7,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":9,"B":9,"C":15,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":19,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":20,"B":19,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":22,"B":20,"C":21,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":25,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":26,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":27,"B":2,"C":23,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":28,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":7,"B":6,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":7,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":8,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":10,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":6,"B":6,"C":11,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":14,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 10","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":1,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":8,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":9,"B":1,"C":1,"D":8,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":9,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":1,"B":1,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":2,"B":2,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":6,"B":9,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":4,"B":6,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":9,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":1,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":5,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":5,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":3,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8}],"NumRegs":6,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 10","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=28)
+func main (regs=10)
   // let n = 20
   Const        r0, 20
   // let repeat = 100
@@ -10,85 +10,84 @@ func main (regs=28)
   Now          r4
   // for r in 0..repeat {
   Move         r5, r2
-L4:
+L0:
   Less         r6, r5, r1
+L2:
   JumpIfFalse  r6, L0
   // var count = 0
-  Move         r7, r2
+  Move         r1, r2
+L1:
   // for i in 2..n {
-  Const        r9, 2
-L3:
-  Less         r10, r9, r0
-  JumpIfFalse  r10, L1
+  Const        r2, 2
+  Less         r7, r2, r0
+  JumpIfFalse  r7, L0
   // if is_prime(i) {
-  Move         r11, r9
-  Call         r12, is_prime, r11
-  JumpIfFalse  r12, L2
+  Move         r8, r2
+  Call         r9, is_prime, r8
+  JumpIfFalse  r9, L1
   // count = count + 1
-  Const        r13, 1
-  AddInt       r7, r7, r13
-L2:
+  Const        r9, 1
+  AddInt       r1, r1, r9
   // for i in 2..n {
-  Const        r15, 1
-  Add          r9, r9, r15
-  Jump         L3
-L1:
+  Const        r9, 1
+  Add          r2, r2, r9
+  Jump         L2
   // last = count
-  Move         r3, r7
+  Move         r3, r1
   // for r in 0..repeat {
-  Const        r17, 1
-  Add          r5, r5, r17
-  Jump         L4
-L0:
+  Const        r9, 1
+  Add          r5, r5, r9
+  Jump         L0
   // let end = now()
-  Now          r19
+  Now          r9
   // let duration = (end - start) / 1000
-  SubInt       r20, r19, r4
-  Const        r21, 1000
-  DivInt       r22, r20, r21
+  SubInt       r6, r9, r4
+  Const        r9, 1000
+  DivInt       r4, r6, r9
   // "duration_us": duration,
-  Const        r23, "duration_us"
+  Const        r9, "duration_us"
   // "output": last,
-  Const        r24, "output"
+  Const        r6, "output"
   // "duration_us": duration,
-  Move         r25, r22
+  Move         r5, r9
+  Move         r9, r4
   // "output": last,
-  Move         r26, r3
+  Move         r4, r6
+  Move         r6, r3
   // json({
-  MakeMap      r27, 2, r23
-  JSON         r27
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun is_prime(n: int): bool {
-func is_prime (regs=14)
+func is_prime (regs=6)
   // if n < 2 { return false }
   Const        r1, 2
+L3:
   Less         r2, r0, r1
   JumpIfFalse  r2, L0
-  Const        r3, false
-  Return       r3
+  Const        r2, false
 L0:
+  Return       r2
   // for i in 2..(n - 1) {
-  Const        r4, 1
-  Sub          r5, r0, r4
-  Move         r6, r1
-L3:
-  Less         r7, r6, r5
-  JumpIfFalse  r7, L1
+  Const        r3, 1
+  Sub          r4, r0, r3
+  Move         r3, r1
+  Less         r1, r3, r4
+  JumpIfFalse  r1, L1
   // if n % i == 0 {
-  Mod          r8, r0, r6
-  Const        r9, 0
-  Equal        r10, r8, r9
-  JumpIfFalse  r10, L2
+  Mod          r1, r0, r3
+  Const        r4, 0
+  Equal        r5, r1, r4
+  JumpIfFalse  r5, L2
   // return false
-  Return       r3
+  Return       r2
 L2:
   // for i in 2..(n - 1) {
-  Const        r11, 1
-  Add          r6, r6, r11
+  Const        r5, 1
+  Add          r3, r3, r5
   Jump         L3
 L1:
   // return true
-  Const        r13, true
-  Return       r13
-  Return       r0
+  Const        r5, true
+  Return       r5
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":10,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":10,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":11,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":12,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":7,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":9,"B":9,"C":15,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":19,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":20,"B":19,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":22,"B":20,"C":21,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":25,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":26,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":27,"B":2,"C":23,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":28,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":7,"B":6,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":7,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":8,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":10,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":6,"B":6,"C":11,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":14,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 20","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":1,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":8,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":9,"B":1,"C":1,"D":8,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":9,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":1,"B":1,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":2,"B":2,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":6,"B":9,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":4,"B":6,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":9,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":1,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":5,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":5,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":3,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8}],"NumRegs":6,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 20","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,4 +1,4 @@
-func main (regs=28)
+func main (regs=10)
   // let n = 30
   Const        r0, 30
   // let repeat = 100
@@ -10,85 +10,84 @@ func main (regs=28)
   Now          r4
   // for r in 0..repeat {
   Move         r5, r2
-L4:
+L0:
   Less         r6, r5, r1
+L2:
   JumpIfFalse  r6, L0
   // var count = 0
-  Move         r7, r2
+  Move         r1, r2
+L1:
   // for i in 2..n {
-  Const        r9, 2
-L3:
-  Less         r10, r9, r0
-  JumpIfFalse  r10, L1
+  Const        r2, 2
+  Less         r7, r2, r0
+  JumpIfFalse  r7, L0
   // if is_prime(i) {
-  Move         r11, r9
-  Call         r12, is_prime, r11
-  JumpIfFalse  r12, L2
+  Move         r8, r2
+  Call         r9, is_prime, r8
+  JumpIfFalse  r9, L1
   // count = count + 1
-  Const        r13, 1
-  AddInt       r7, r7, r13
-L2:
+  Const        r9, 1
+  AddInt       r1, r1, r9
   // for i in 2..n {
-  Const        r15, 1
-  Add          r9, r9, r15
-  Jump         L3
-L1:
+  Const        r9, 1
+  Add          r2, r2, r9
+  Jump         L2
   // last = count
-  Move         r3, r7
+  Move         r3, r1
   // for r in 0..repeat {
-  Const        r17, 1
-  Add          r5, r5, r17
-  Jump         L4
-L0:
+  Const        r9, 1
+  Add          r5, r5, r9
+  Jump         L0
   // let end = now()
-  Now          r19
+  Now          r9
   // let duration = (end - start) / 1000
-  SubInt       r20, r19, r4
-  Const        r21, 1000
-  DivInt       r22, r20, r21
+  SubInt       r6, r9, r4
+  Const        r9, 1000
+  DivInt       r4, r6, r9
   // "duration_us": duration,
-  Const        r23, "duration_us"
+  Const        r9, "duration_us"
   // "output": last,
-  Const        r24, "output"
+  Const        r6, "output"
   // "duration_us": duration,
-  Move         r25, r22
+  Move         r5, r9
+  Move         r9, r4
   // "output": last,
-  Move         r26, r3
+  Move         r4, r6
+  Move         r6, r3
   // json({
-  MakeMap      r27, 2, r23
-  JSON         r27
+  MakeMap      r3, 2, r5
+  JSON         r3
   Return       r0
 
   // fun is_prime(n: int): bool {
-func is_prime (regs=14)
+func is_prime (regs=6)
   // if n < 2 { return false }
   Const        r1, 2
+L3:
   Less         r2, r0, r1
   JumpIfFalse  r2, L0
-  Const        r3, false
-  Return       r3
+  Const        r2, false
 L0:
+  Return       r2
   // for i in 2..(n - 1) {
-  Const        r4, 1
-  Sub          r5, r0, r4
-  Move         r6, r1
-L3:
-  Less         r7, r6, r5
-  JumpIfFalse  r7, L1
+  Const        r3, 1
+  Sub          r4, r0, r3
+  Move         r3, r1
+  Less         r1, r3, r4
+  JumpIfFalse  r1, L1
   // if n % i == 0 {
-  Mod          r8, r0, r6
-  Const        r9, 0
-  Equal        r10, r8, r9
-  JumpIfFalse  r10, L2
+  Mod          r1, r0, r3
+  Const        r4, 0
+  Equal        r5, r1, r4
+  JumpIfFalse  r5, L2
   // return false
-  Return       r3
+  Return       r2
 L2:
   // for i in 2..(n - 1) {
-  Const        r11, 1
-  Add          r6, r6, r11
+  Const        r5, 1
+  Add          r3, r3, r5
   Jump         L3
 L1:
   // return true
-  Const        r13, true
-  Return       r13
-  Return       r0
+  Const        r5, true
+  Return       r5
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":24,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":10,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":10,"B":20,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":11,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":12,"B":1,"C":1,"D":11,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":12,"B":17,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":7,"B":7,"C":13,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":9,"B":9,"C":15,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":10,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":17,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":17,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":19,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":20,"B":19,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":21,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":22,"B":20,"C":21,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":23,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":24,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":25,"B":22,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":26,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":27,"B":2,"C":23,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":27,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":28,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":5,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":5,"B":0,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":7,"B":6,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":7,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":8,"B":0,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":10,"B":8,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":10,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":6,"B":6,"C":11,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":8,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":13,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":14,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 30","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":100,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":16},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":13,"A":6,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":1,"A":1,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":18},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":9,"A":7,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":13,"A":7,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":8,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":24,"A":9,"B":1,"C":1,"D":8,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":13,"A":9,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":48,"A":1,"B":1,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":2,"A":2,"B":2,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":12,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":19},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":24},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":29,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":26},{"Op":50,"A":6,"B":9,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":54,"A":4,"B":6,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":27},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":5,"B":9,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":9,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":31},{"Op":1,"A":4,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":1,"A":6,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":32},{"Op":19,"A":3,"B":2,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":30},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":10,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":2,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":9,"A":2,"B":0,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":13,"A":2,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":3,"A":4,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":1,"A":3,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":1,"B":3,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":1,"B":18,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":6,"A":1,"B":0,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":7,"A":5,"B":1,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":13,"A":5,"B":15,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":4},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":5},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":3,"B":3,"C":5,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":4,"Int":0,"Float":0,"Str":"","Bool":true,"List":null,"Map":null,"Func":null},"Line":8},{"Op":26,"A":5,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":8}],"NumRegs":6,"NumParams":1,"Name":"is_prime","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun is_prime(n: int): bool {","  if n \u003c 2 { return false }","  for i in 2..(n - 1) {","    if n % i == 0 {","      return false","    }","  }","  return true","}","","let n = 30","// let n = 10","let repeat = 100","var last = 0","","let start = now()","for r in 0..repeat {","  var count = 0","  for i in 2..n {","    if is_prime(i) {","      count = count + 1","    }","  }","  last = count","}","let end = now()","let duration = (end - start) / 1000","// print(start, end, end - start, duration)","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 10
   Const        r0, 10
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = sum_loop(n)
-  Move         r7, r0
-  Call         r3, sum_loop, r7
+  Move         r6, r0
+  Call         r3, sum_loop, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun sum_loop(n: int): int {
-func sum_loop (regs=9)
+func sum_loop (regs=4)
   // var total = 0
-  Const        r2, 0
-  // for i in 1..n {
-  Const        r4, 1
+  Const        r1, 0
 L1:
-  Less         r5, r4, r0
-  JumpIfFalse  r5, L0
-  Const        r7, 1
-  Add          r4, r4, r7
-  Jump         L1
+  // for i in 1..n {
+  Const        r2, 1
+  Less         r3, r2, r0
 L0:
+  JumpIfFalse  r3, L0
+  Const        r3, 1
+  Add          r2, r2, r3
+  Jump         L1
   // return total
-  Return       r2
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":4,"B":4,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":10,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":3,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 10","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 20
   Const        r0, 20
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = sum_loop(n)
-  Move         r7, r0
-  Call         r3, sum_loop, r7
+  Move         r6, r0
+  Call         r3, sum_loop, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun sum_loop(n: int): int {
-func sum_loop (regs=9)
+func sum_loop (regs=4)
   // var total = 0
-  Const        r2, 0
-  // for i in 1..n {
-  Const        r4, 1
+  Const        r1, 0
 L1:
-  Less         r5, r4, r0
-  JumpIfFalse  r5, L0
-  Const        r7, 1
-  Add          r4, r4, r7
-  Jump         L1
+  // for i in 1..n {
+  Const        r2, 1
+  Less         r3, r2, r0
 L0:
+  JumpIfFalse  r3, L0
+  Const        r3, 1
+  Add          r2, r2, r3
+  Jump         L1
   // return total
-  Return       r2
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":4,"B":4,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":20,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":3,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 20","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }
---FILE---
@@ -1,56 +1,57 @@
-func main (regs=19)
+func main (regs=7)
   // let n = 30
   Const        r0, 30
   // let repeat = 1000
   Const        r1, 1000
+L1:
   // var last = 0
   Const        r2, 0
   Move         r3, r2
   // let start = now()
   Now          r4
   // for i in 0..repeat {
   Move         r5, r2
-L1:
-  Less         r6, r5, r1
-  JumpIfFalse  r6, L0
+L0:
+  Less         r2, r5, r1
+  JumpIfFalse  r2, L0
   // last = sum_loop(n)
-  Move         r7, r0
-  Call         r3, sum_loop, r7
+  Move         r6, r0
+  Call         r3, sum_loop, r6
   // for i in 0..repeat {
-  Const        r9, 1
-  Add          r5, r5, r9
+  Const        r6, 1
+  Add          r5, r5, r6
   Jump         L1
-L0:
   // let duration = (now() - start) / 1000
-  Now          r11
-  SubInt       r12, r11, r4
-  DivInt       r13, r12, r1
+  Now          r6
+  SubInt       r2, r6, r4
+  DivInt       r6, r2, r1
   // "duration_us": duration,
-  Const        r14, "duration_us"
+  Const        r2, "duration_us"
   // "output": last,
-  Const        r15, "output"
+  Const        r1, "output"
   // "duration_us": duration,
-  Move         r16, r13
+  Move         r4, r2
+  Move         r2, r6
   // "output": last,
-  Move         r17, r3
+  Move         r6, r1
+  Move         r1, r3
   // json({
-  MakeMap      r18, 2, r14
-  JSON         r18
+  MakeMap      r3, 2, r4
+  JSON         r3
   Return       r0
 
   // fun sum_loop(n: int): int {
-func sum_loop (regs=9)
+func sum_loop (regs=4)
   // var total = 0
-  Const        r2, 0
-  // for i in 1..n {
-  Const        r4, 1
+  Const        r1, 0
 L1:
-  Less         r5, r4, r0
-  JumpIfFalse  r5, L0
-  Const        r7, 1
-  Add          r4, r4, r7
-  Jump         L1
+  // for i in 1..n {
+  Const        r2, 1
+  Less         r3, r2, r0
 L0:
+  JumpIfFalse  r3, L0
+  Const        r3, 1
+  Add          r2, r2, r3
+  Jump         L1
   // return total
-  Return       r2
-  Return       r0
+  Return       r1
---FILE---
@@ -4,7 +4,7 @@ import (
 	"os"
 	"mochi/runtime/vm"
 )
-var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":6,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":6,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":7,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":9,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":9,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":11,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":12,"B":11,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":13,"B":12,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":14,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":15,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":16,"B":13,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":17,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":18,"B":2,"C":14,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":18,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":19,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":5,"B":4,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":5,"B":7,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":7,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":4,"B":4,"C":7,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":9,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
+var progData = []byte(`{"Funcs":[{"Code":[{"Op":0,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":30,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":9},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1000,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":10},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":1,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":11},{"Op":29,"A":4,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":13},{"Op":1,"A":5,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":9,"A":2,"B":5,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":13,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":1,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":24,"A":3,"B":1,"C":1,"D":6,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":15},{"Op":0,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":2,"A":5,"B":5,"C":6,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":12,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":14},{"Op":29,"A":6,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":50,"A":2,"B":6,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":54,"A":6,"B":2,"C":1,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":17},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"duration_us","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":3,"Int":0,"Float":0,"Str":"output","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":4,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":2,"B":6,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":21},{"Op":1,"A":6,"B":1,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":1,"A":1,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":22},{"Op":19,"A":3,"B":2,"C":4,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":30,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":20},{"Op":26,"A":0,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":0}],"NumRegs":7,"NumParams":0,"Name":"main","Line":0},{"Code":[{"Op":0,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":2},{"Op":0,"A":2,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":9,"A":3,"B":2,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":13,"A":3,"B":3,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":0,"A":3,"B":0,"C":0,"D":0,"Val":{"Tag":1,"Int":1,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":2,"A":2,"B":2,"C":3,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":12,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":3},{"Op":26,"A":1,"B":0,"C":0,"D":0,"Val":{"Tag":0,"Int":0,"Float":0,"Str":"","Bool":false,"List":null,"Map":null,"Func":null},"Line":6}],"NumRegs":4,"NumParams":1,"Name":"sum_loop","Line":1}],"Types":null,"file":"bench/out/tmp.mochi","source":["fun sum_loop(n: int): int {","  var total = 0","  for i in 1..n {","    total = total + i","  }","  return total","}","","let n = 30","let repeat = 1000","var last = 0","","let start = now()","for i in 0..repeat {","  last = sum_loop(n)","}","let duration = (now() - start) / 1000","","","json({","  \"duration_us\": duration,","  \"output\": last,","})",""]}`)
 func main() {
 	var p vm.Program
 	if err := json.Unmarshal(progData, &p); err != nil { panic(err) }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states regenerating benchmark output, which matches the code changes that update 42 benchmark output files and BENCHMARK.md documentation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description correctly describes rerunning Mochi benchmarks and regenerating benchmark outputs and docs, which aligns with the actual code modifications that update benchmark output files and documentation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The PR description accurately describes regenerating benchmark output by rerunning Mochi benchmarks, which matches the code changes: 43 files were modified (42 .out benchmark output files and 1 BENCHMARK.md documentation file) with updated benchmark results, totaling 705 lines added and 892 lines removed.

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
