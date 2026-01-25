# PR Annotation: 3212317294

## 📊 PR Metadata

- **PR ID:** 3212317294
- **PR Number:** #6477
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/mochilang/mochi/pull/6477

## 📈 Code Change Statistics

- **Files Changed:** 11
  - Source files: 11
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +5253 / -676 (total churn: 5929)
- **File types:** .go:11

---

## 📝 PR Title

```
Restore archived TS compiler
```

## 📄 PR Description (Body)

```
## Summary
- backup newer TypeScript compiler implementation
- restore archived TypeScript compiler files
- run tests

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_686d09afb9708320bdd568eef8512b6b
```

---

## 📁 Files Changed

compiler/x/ts/compiler.go|compiler/x/ts/compiler_test.go|compiler/x/ts/helpers.go|compiler/x/ts/infer.go|compiler/x/ts/machine_test.go|compiler/x/ts/roundtrip_vm_test.go|compiler/x/ts/runtime.go|compiler/x/ts/tools.go|compiler/x/ts_backup/compiler.go|compiler/x/ts_backup/compiler_test.go|compiler/x/ts_backup/tools.go

---

## 🔧 Code Patches (Full Diffs)

@@ -12,85 +12,476 @@ import (
 	"testing"
 
 	tscode "mochi/compiler/x/ts"
+	"mochi/golden"
 	"mochi/parser"
+	"mochi/runtime/mod"
+	"mochi/runtime/vm"
+	"mochi/types"
 )
 
-func findRepoRoot(t *testing.T) string {
-	dir, err := os.Getwd()
-	if err != nil {
-		t.Fatal(err)
+func TestTSCompiler_SubsetPrograms(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
 	}
-	for i := 0; i < 10; i++ {
-		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
-			return dir
+	golden.Run(t, "tests/compiler/valid", ".mochi", ".out", func(src string) ([]byte, error) {
+		prog, err := parser.Parse(src)
+		if err != nil {
+			return nil, fmt.Errorf("❌ parse error: %w", err)
 		}
-		parent := filepath.Dir(dir)
-		if parent == dir {
-			break
+		typeEnv := types.NewEnv(nil)
+		if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+			return nil, fmt.Errorf("❌ type error: %v", errs[0])
 		}
-		dir = parent
-	}
-	t.Fatal("go.mod not found")
-	return ""
+		modRoot, _ := mod.FindRoot(filepath.Dir(src))
+		if modRoot == "" {
+			modRoot = filepath.Dir(src)
+		}
+		c := tscode.New(typeEnv, modRoot)
+		code, err := c.Compile(prog)
+		if err != nil {
+			return nil, fmt.Errorf("❌ compile error: %w", err)
+		}
+		dir := t.TempDir()
+		file := filepath.Join(dir, "main.ts")
+		if err := os.WriteFile(file, code, 0644); err != nil {
+			return nil, fmt.Errorf("write error: %w", err)
+		}
+		cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+		cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+			cmd.Stdin = bytes.NewReader(data)
+		}
+		out, err := cmd.CombinedOutput()
+		if err != nil {
+			return nil, fmt.Errorf("❌ deno run error: %w\n%s", err, out)
+		}
+		return bytes.TrimSpace(out), nil
+	})
+	golden.Run(t, "tests/compiler/ts", ".mochi", ".out", func(src string) ([]byte, error) {
+		prog, err := parser.Parse(src)
+		if err != nil {
+			return nil, fmt.Errorf("❌ parse error: %w", err)
+		}
+		typeEnv := types.NewEnv(nil)
+		if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+			return nil, fmt.Errorf("❌ type error: %v", errs[0])
+		}
+		modRoot, _ := mod.FindRoot(filepath.Dir(src))
+		if modRoot == "" {
+			modRoot = filepath.Dir(src)
+		}
+		c := tscode.New(typeEnv, modRoot)
+		code, err := c.Compile(prog)
+		if err != nil {
+			return nil, fmt.Errorf("❌ compile error: %w", err)
+		}
+		dir := t.TempDir()
+		file := filepath.Join(dir, "main.ts")
+		if err := os.WriteFile(file, code, 0644); err != nil {
+			return nil, fmt.Errorf("write error: %w", err)
+		}
+		cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+		cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+			cmd.Stdin = bytes.NewReader(data)
+		}
+		out, err := cmd.CombinedOutput()
+		if err != nil {
+			return nil, fmt.Errorf("❌ deno run error: %w\n%s", err, out)
+		}
+		return bytes.TrimSpace(out), nil
+	})
 }
 
-func writeError(dir, name, src string, err error) {
-	lines := strings.Split(src, "\n")
-	msg := err.Error()
-	line := 0
-	if idx := strings.Index(msg, ":"); idx != -1 {
-		fmt.Sscanf(msg[idx+1:], "%d", &line)
-	}
-	start := line - 2
-	if start < 0 {
-		start = 0
+func TestTSCompiler_GoldenOutput(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
 	}
-	end := line + 1
-	if end > len(lines) {
-		end = len(lines)
+
+	compileRun := func(t *testing.T, src string) ([]byte, error) {
+		prog, err := parser.Parse(src)
+		if err != nil {
+			return nil, fmt.Errorf("❌ parse error: %w", err)
+		}
+		typeEnv := types.NewEnv(nil)
+		if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+			return nil, fmt.Errorf("❌ type error: %v", errs[0])
+		}
+		modRoot, _ := mod.FindRoot(filepath.Dir(src))
+		if modRoot == "" {
+			modRoot = filepath.Dir(src)
+		}
+		c := tscode.New(typeEnv, modRoot)
+		code, err := c.Compile(prog)
+		if err != nil {
+			return nil, fmt.Errorf("❌ compile error: %w", err)
+		}
+
+		// Verify the emitted code can run correctly and match the
+		// behaviour of the Mochi VM.
+		dir := t.TempDir()
+		file := filepath.Join(dir, "main.ts")
+		if err := os.WriteFile(file, code, 0644); err != nil {
+			return nil, fmt.Errorf("write error: %w", err)
+		}
+		cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+		cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+		var inData []byte
+		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+			inData = data
+			cmd.Stdin = bytes.NewReader(data)
+		}
+		out, err := cmd.CombinedOutput()
+		if err != nil {
+			return nil, fmt.Errorf("❌ deno run error: %w\n%s", err, out)
+		}
+		gotOut := bytes.TrimSpace(out)
+
+		// Execute with the Mochi VM for reference output.
+		vmProg, err := vm.CompileWithSource(prog, typeEnv, string(mustRead(src)))
+		if err != nil {
+			return nil, fmt.Errorf("vm compile error: %w", err)
+		}
+		var buf bytes.Buffer
+		vmExec := vm.NewWithIO(vmProg, bytes.NewReader(inData), &buf)
+		if err := vmExec.Run(); err != nil {
+			if ve, ok := err.(*vm.VMError); ok {
+				return nil, fmt.Errorf("vm run error:\n%s", ve.Format(vmProg))
+			}
+			return nil, fmt.Errorf("vm run error: %v", err)
+		}
+		want := bytes.TrimSpace(buf.Bytes())
+
+		if !bytes.Equal(gotOut, want) {
+			t.Errorf("output mismatch vs VM for %s\n\n--- Deno ---\n%s\n\n--- VM ---\n%s\n", filepath.Base(src), gotOut, want)
+		}
+
+		return bytes.TrimSpace(code), nil
 	}
-	ctx := strings.Join(lines[start:end], "\n")
-	os.WriteFile(filepath.Join(dir, name+".error"), []byte(fmt.Sprintf("line %d: %v\n%s", line, err, ctx)), 0644)
+
+	golden.Run(t, "tests/compiler/valid", ".mochi", ".ts.out", func(src string) ([]byte, error) {
+		return compileRun(t, src)
+	})
+	golden.Run(t, "tests/compiler/ts", ".mochi", ".ts.out", func(src string) ([]byte, error) {
+		return compileRun(t, src)
+	})
 }
 
-func TestCompilePrograms(t *testing.T) {
-	if _, err := exec.LookPath("deno"); err != nil {
-		t.Skip("deno not installed")
+func TestTSCompiler_LeetCodeExamples(t *testing.T) {
+	t.Skip("disabled in current environment")
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
 	}
-	root := findRepoRoot(t)
-	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
-	files, err := filepath.Glob(pattern)
+	for i := 1; i <= 133; i++ {
+		runExample(t, i)
+	}
+	runExample(t, 272)
+}
+
+func runExample(t *testing.T, i int) {
+	dir := filepath.Join("..", "..", "examples", "leetcode", fmt.Sprint(i))
+	files, err := filepath.Glob(filepath.Join(dir, "*.mochi"))
 	if err != nil {
 		t.Fatalf("glob error: %v", err)
 	}
-	outDir := filepath.Join(root, "tests", "machine", "x", "ts")
-	os.MkdirAll(outDir, 0755)
-	for _, src := range files {
-		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
+	for _, f := range files {
+		name := fmt.Sprintf("%d/%s", i, filepath.Base(f))
 		t.Run(name, func(t *testing.T) {
-			data, err := os.ReadFile(src)
+			prog, err := parser.Parse(f)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			typeEnv := types.NewEnv(nil)
+			if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			c := tscode.New(typeEnv, "")
+			code, err := c.Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			tmp := t.TempDir()
+			file := filepath.Join(tmp, "main.ts")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+			if data, err := os.ReadFile(strings.TrimSuffix(f, ".mochi") + ".in"); err == nil {
+				cmd.Stdin = bytes.NewReader(data)
+			}
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("deno run error: %v\n%s", err, out)
+			}
+			_ = out
+		})
+	}
+}
+
+func TestTSCompiler_TPCHQueries(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+	root := findRepoRoot(t)
+	for i := 1; i <= 2; i++ {
+		base := fmt.Sprintf("q%d", i)
+		src := filepath.Join(root, "tests", "dataset", "tpc-h", base+".mochi")
+		codeWantPath := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "ts", base+".ts.out")
+		outWantPath := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "ts", base+".out")
+		if _, err := os.Stat(codeWantPath); err != nil {
+			continue
+		}
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			modRoot, _ := mod.FindRoot(filepath.Dir(src))
+			if modRoot == "" {
+				modRoot = filepath.Dir(src)
+			}
+			code, err := tscode.New(env, modRoot).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.ts.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.ts")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("deno run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(outWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+}
+
+func TestTSCompiler_JOBQueries(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+	root := findRepoRoot(t)
+	for i := 1; i <= 10; i++ {
+		base := fmt.Sprintf("q%d", i)
+		src := filepath.Join(root, "tests", "dataset", "job", base+".mochi")
+		codeWant := filepath.Join(root, "tests", "dataset", "job", "compiler", "ts", base+".ts.out")
+		outWant := filepath.Join(root, "tests", "dataset", "job", "compiler", "ts", base+".out")
+		if _, err := os.Stat(codeWant); err != nil {
+			continue
+		}
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			modRoot, _ := mod.FindRoot(filepath.Dir(src))
+			if modRoot == "" {
+				modRoot = filepath.Dir(src)
+			}
+			code, err := tscode.New(env, modRoot).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.ts.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.ts")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", "--ext=ts", file)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("deno run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(outWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+}
+
+func TestTSCompiler_TPCDSQueries(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+	root := findRepoRoot(t)
+	for i := 1; i <= 99; i++ {
+		base := fmt.Sprintf("q%d", i)
+		src := filepath.Join(root, "tests", "dataset", "tpc-ds", base+".mochi")
+		codeWant := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "ts", base+".ts.out")
+		outWant := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "ts", base+".out")
+		if _, err := os.Stat(codeWant); err != nil {
+			continue
+		}
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			modRoot, _ := mod.FindRoot(filepath.Dir(src))
+			if modRoot == "" {
+				modRoot = filepath.Dir(src)
+			}
+			code, err := tscode.New(env, modRoot).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.ts.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.ts")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+			out, err := cmd.CombinedOutput()
 			if err != nil {
-				t.Fatal(err)
+				t.Fatalf("deno run error: %v\n%s", err, out)
 			}
-			prog, err := parser.ParseString(string(data))
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(outWant)
 			if err != nil {
-				writeError(outDir, name, string(data), err)
-				return
+				t.Fatalf("read golden: %v", err)
 			}
-			code, err := tscode.New().Compile(prog)
+			if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+}
+
+func TestTSCompiler_SLTQueries(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+	root := findRepoRoot(t)
+	cases := []string{"case1", "case2", "case3", "case4", "case5"}
+	for _, base := range cases {
+		src := filepath.Join(root, "tests", "dataset", "slt", "out", "select1", base+".mochi")
+		codeWant := filepath.Join(root, "tests", "dataset", "slt", "compiler", "ts", base+".ts.out")
+		outWant := filepath.Join(root, "tests", "dataset", "slt", "compiler", "ts", base+".out")
+		if _, err := os.Stat(codeWant); err != nil {
+			continue
+		}
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			modRoot, _ := mod.FindRoot(filepath.Dir(src))
+			if modRoot == "" {
+				modRoot = filepath.Dir(src)
+			}
+			code, err := tscode.New(env, modRoot).Compile(prog)
 			if err != nil {
-				writeError(outDir, name, string(data), err)
-				return
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.ts.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
 			}
-			srcFile := filepath.Join(outDir, name+".ts")
-			os.WriteFile(srcFile, code, 0644)
-			cmd := exec.Command("deno", "run", "--quiet", srcFile)
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.ts")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", file)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
 			out, err := cmd.CombinedOutput()
 			if err != nil {
-				writeError(outDir, name, string(code), fmt.Errorf("run: %v\n%s", err, out))
-				return
+				t.Fatalf("deno run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(outWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, gotOut, bytes.TrimSpace(wantOut))
 			}
-			os.WriteFile(filepath.Join(outDir, name+".out"), bytes.TrimSpace(out), 0644)
 		})
 	}
 }
+
+func findRepoRoot(t *testing.T) string {
+	dir, err := os.Getwd()
+	if err != nil {
+		t.Fatal("cannot determine working directory")
+	}
+	for i := 0; i < 10; i++ {
+		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
+			return dir
+		}
+		parent := filepath.Dir(dir)
+		if parent == dir {
+			break
+		}
+		dir = parent
+	}
+	t.Fatal("go.mod not found (not in Go module)")
+	return ""
+}
+
+func mustRead(path string) []byte {
+	data, err := os.ReadFile(path)
+	if err != nil {
+		panic(err)
+	}
+	return data
+}
---FILE---
@@ -0,0 +1,273 @@
+//go:build slow
+
+package tscode
+
+import (
+	"fmt"
+	"reflect"
+	"strings"
+
+	"mochi/parser"
+	"mochi/types"
+)
+
+var tsReserved = map[string]struct{}{
+	// JavaScript/TypeScript keywords
+	"break": {}, "case": {}, "catch": {}, "class": {}, "const": {}, "continue": {},
+	"debugger": {}, "default": {}, "delete": {}, "do": {}, "else": {}, "enum": {},
+	"export": {}, "extends": {}, "false": {}, "finally": {}, "for": {}, "function": {},
+	"if": {}, "import": {}, "in": {}, "instanceof": {}, "new": {}, "null": {},
+	"return": {}, "super": {}, "switch": {}, "this": {}, "throw": {}, "true": {},
+	"try": {}, "typeof": {}, "var": {}, "void": {}, "while": {}, "with": {},
+	"yield": {}, "let": {}, "interface": {}, "package": {}, "private": {},
+	"protected": {}, "public": {}, "static": {}, "await": {}, "implements": {},
+	"arguments": {}, "eval": {},
+	// Avoid collision with DOM types
+	"Node": {},
+}
+
+const indentStr = "  "
+
+func (c *Compiler) writeln(s string) {
+	c.writeIndent()
+	c.buf.WriteString(s)
+	c.buf.WriteByte('\n')
+}
+
+func (c *Compiler) writeIndent() {
+	for i := 0; i < c.indent; i++ {
+		c.buf.WriteString(indentStr)
+	}
+}
+
+func indentBlock(s string, depth int) string {
+	if s == "" {
+		return s
+	}
+	prefix := strings.Repeat(indentStr, depth)
+	lines := strings.Split(strings.TrimRight(s, "\n"), "\n")
+	for i, line := range lines {
+		lines[i] = prefix + line
+	}
+	return strings.Join(lines, "\n") + "\n"
+}
+
+func simpleStringKey(e *parser.Expr) (string, bool) {
+	if e == nil {
+		return "", false
+	}
+	if len(e.Binary.Right) != 0 {
+		return "", false
+	}
+	u := e.Binary.Left
+	if len(u.Ops) != 0 {
+		return "", false
+	}
+	p := u.Value
+	if len(p.Ops) != 0 {
+		return "", false
+	}
+	if p.Target.Selector != nil && len(p.Target.Selector.Tail) == 0 {
+		return p.Target.Selector.Root, true
+	}
+	if p.Target.Lit != nil && p.Target.Lit.Str != nil {
+		return *p.Target.Lit.Str, true
+	}
+	return "", false
+}
+
+func (c *Compiler) compileStructType(st types.StructType) {
+	name := sanitizeName(st.Name)
+	if c.structs[name] {
+		return
+	}
+	c.structs[name] = true
+	c.writeln(fmt.Sprintf("type %s = {", name))
+	c.indent++
+	for _, fn := range st.Order {
+		if typ, ok := st.Fields[fn]; ok {
+			ts := tsType(typ)
+			if ts != "" {
+				c.writeln(fmt.Sprintf("%s: %s;", sanitizeName(fn), ts))
+				continue
+			}
+		}
+		c.writeln(fmt.Sprintf("%s: any;", sanitizeName(fn)))
+	}
+	c.indent--
+	c.writeln("}")
+	c.writeln("")
+	for _, ft := range st.Fields {
+		if sub, ok := ft.(types.StructType); ok {
+			c.compileStructType(sub)
+		}
+	}
+}
+
+func unexportName(name string) string {
+	if name == "" {
+		return ""
+	}
+	runes := []rune(name)
+	if runes[0] >= 'A' && runes[0] <= 'Z' {
+		runes[0] = runes[0] - 'A' + 'a'
+	}
+	return string(runes)
+}
+
+func sanitizeName(name string) string {
+	var b strings.Builder
+	for i, r := range name {
+		if r == '_' || ('0' <= r && r <= '9' && i > 0) || ('A' <= r && r <= 'Z') || ('a' <= r && r <= 'z') {
+			b.WriteRune(r)
+		} else {
+			b.WriteRune('_')
+		}
+	}
+	if b.Len() == 0 || !((b.String()[0] >= 'A' && b.String()[0] <= 'Z') || (b.String()[0] >= 'a' && b.String()[0] <= 'z') || b.String()[0] == '_') {
+		return "_" + b.String()
+	}
+	res := b.String()
+	if _, ok := tsReserved[res]; ok {
+		return "_" + res
+	}
+	return res
+}
+
+func isUnderscoreExpr(e *parser.Expr) bool {
+	if e == nil {
+		return false
+	}
+	if len(e.Binary.Right) != 0 {
+		return false
+	}
+	u := e.Binary.Left
+	if len(u.Ops) != 0 {
+		return false
+	}
+	p := u.Value
+	if len(p.Ops) != 0 {
+		return false
+	}
+	if p.Target.Selector != nil && p.Target.Selector.Root == "_" && len(p.Target.Selector.Tail) == 0 {
+		return true
+	}
+	return false
+}
+
+func equalTypes(a, b types.Type) bool {
+	if _, ok := a.(types.AnyType); ok {
+		return true
+	}
+	if _, ok := b.(types.AnyType); ok {
+		return true
+	}
+	if isInt64(a) && (isInt64(b) || isInt(b)) {
+		return true
+	}
+	if isInt64(b) && (isInt64(a) || isInt(a)) {
+		return true
+	}
+	if isInt(a) && isInt(b) {
+		return true
+	}
+	return reflect.DeepEqual(a, b)
+}
+
+func isInt64(t types.Type) bool {
+	_, ok := t.(types.Int64Type)
+	return ok
+}
+
+func isInt(t types.Type) bool {
+	_, ok := t.(types.IntType)
+	return ok
+}
+
+func isFloat(t types.Type) bool {
+	_, ok := t.(types.FloatType)
+	return ok
+}
+
+func isString(t types.Type) bool {
+	_, ok := t.(types.StringType)
+	return ok
+}
+
+func isList(t types.Type) bool {
+	_, ok := t.(types.ListType)
+	return ok
+}
+
+func isMap(t types.Type) bool {
+	_, ok := t.(types.MapType)
+	return ok
+}
+
+func isStruct(t types.Type) bool {
+	switch t.(type) {
+	case types.StructType, types.UnionType:
+		return true
+	default:
+		return false
+	}
+}
+
+func tsType(t types.Type) string {
+	switch tt := t.(type) {
+	case types.IntType, types.Int64Type, types.FloatType:
+		return "number"
+	case types.StringType:
+		return "string"
+	case types.BoolType:
+		return "boolean"
+	case types.ListType:
+		elem := tsType(tt.Elem)
+		// Use [] notation for simple array types to improve readability.
+		if elem == "any" {
+			return "any[]"
+		}
+		return elem + "[]"
+	case types.MapType:
+		return "Record<" + tsType(tt.Key) + ", " + tsType(tt.Value) + ">"
+	case types.StructType:
+		return sanitizeName(tt.Name)
+	case types.UnionType:
+		return sanitizeName(tt.Name)
+	case types.FuncType:
+		var args []string
+		for i, p := range tt.Params {
+			arg := fmt.Sprintf("p%d: %s", i, tsType(p))
+			if tt.Variadic && i == len(tt.Params)-1 {
+				arg = "..." + arg
+			}
+			args = append(args, arg)
+		}
+		ret := tsType(tt.Return)
+		return fmt.Sprintf("(%s) => %s", strings.Join(args, ", "), ret)
+	case types.VoidType:
+		return "void"
+	case types.AnyType:
+		return "any"
+	default:
+		return "any"
+	}
+}
+
+func isAny(t types.Type) bool {
+	_, ok := t.(types.AnyType)
+	return ok
+}
+
+func contains(sl []string, s string) bool {
+	for _, v := range sl {
+		if v == s {
+			return true
+		}
+	}
+	return false
+}
+
+func (c *Compiler) resolveTypeRef(t *parser.TypeRef) types.Type {
+	return types.ResolveTypeRef(t, c.env)
+}
---FILE---
@@ -0,0 +1,49 @@
+//go:build slow
+
+package tscode
+
+import (
+	"mochi/parser"
+	"mochi/types"
+)
+
+// inferExprType delegates to types.ExprType.
+func (c *Compiler) inferExprType(e *parser.Expr) types.Type {
+	return types.ExprType(e, c.env)
+}
+
+// inferExprTypeHint delegates to types.ExprTypeHint.
+func (c *Compiler) inferExprTypeHint(e *parser.Expr, hint types.Type) types.Type {
+	return types.ExprTypeHint(e, hint, c.env)
+}
+
+func (c *Compiler) inferUnaryType(u *parser.Unary) types.Type {
+	if u == nil {
+		return types.AnyType{}
+	}
+	expr := &parser.Expr{Binary: &parser.BinaryExpr{Left: u}}
+	return types.ExprType(expr, c.env)
+}
+
+func (c *Compiler) inferPostfixType(p *parser.PostfixExpr) types.Type {
+	if p == nil {
+		return types.AnyType{}
+	}
+	unary := &parser.Unary{Value: p}
+	expr := &parser.Expr{Binary: &parser.BinaryExpr{Left: unary}}
+	return types.ExprType(expr, c.env)
+}
+
+func (c *Compiler) inferPrimaryType(p *parser.Primary) types.Type {
+	if p == nil {
+		return types.AnyType{}
+	}
+	postfix := &parser.PostfixExpr{Target: p}
+	unary := &parser.Unary{Value: postfix}
+	expr := &parser.Expr{Binary: &parser.BinaryExpr{Left: unary}}
+	return types.ExprType(expr, c.env)
+}
+
+func resultType(op string, left, right types.Type) types.Type {
+	return types.ResultType(op, left, right)
+}
---FILE---
@@ -0,0 +1,96 @@
+//go:build slow
+
+package tscode_test
+
+import (
+	"bytes"
+	"fmt"
+	"os"
+	"os/exec"
+	"path/filepath"
+	"strings"
+	"testing"
+
+	tscode "mochi/compiler/x/ts"
+	"mochi/parser"
+	"mochi/types"
+)
+
+func TestGenerateMachineOutput(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+	root := findRepoRoot3(t)
+	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
+	files, err := filepath.Glob(pattern)
+	if err != nil {
+		t.Fatalf("glob: %v", err)
+	}
+
+	outDir := filepath.Join(root, "tests", "machine", "x", "ts")
+	_ = os.MkdirAll(outDir, 0755)
+
+	for _, src := range files {
+		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
+		t.Run(name, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				writeError(outDir, name, err)
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				writeError(outDir, name, errs[0])
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := tscode.New(env, filepath.Dir(src)).Compile(prog)
+			if err != nil {
+				writeError(outDir, name, err)
+				t.Fatalf("compile error: %v", err)
+			}
+			codePath := filepath.Join(outDir, name+".ts")
+			if err := os.WriteFile(codePath, code, 0644); err != nil {
+				t.Fatalf("write code: %v", err)
+			}
+			cmd := exec.Command("deno", "run", "--quiet", "--allow-net", "--allow-read", codePath)
+			cmd.Env = append(os.Environ(), "DENO_TLS_CA_STORE=system")
+			cmd.Dir = filepath.Join(filepath.Dir(src), "..")
+			if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+				cmd.Stdin = bytes.NewReader(data)
+			}
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				writeError(outDir, name, fmt.Errorf("run error: %w\n%s", err, out))
+				t.Fatalf("run error: %v", err)
+			}
+			out = bytes.TrimSpace(out)
+			if err := os.WriteFile(filepath.Join(outDir, name+".out"), out, 0644); err != nil {
+				t.Fatalf("write out: %v", err)
+			}
+		})
+	}
+}
+
+func writeError(dir, name string, err error) {
+	path := filepath.Join(dir, name+".error")
+	_ = os.WriteFile(path, []byte(err.Error()), 0644)
+}
+
+func findRepoRoot3(t *testing.T) string {
+	dir, err := os.Getwd()
+	if err != nil {
+		t.Fatal("cannot determine working directory")
+	}
+	for i := 0; i < 10; i++ {
+		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
+			return dir
+		}
+		parent := filepath.Dir(dir)
+		if parent == dir {
+			break
+		}
+		dir = parent
+	}
+	t.Fatal("go.mod not found")
+	return ""
+}
---FILE---
@@ -0,0 +1,127 @@
+//go:build slow
+
+package tscode_test
+
+import (
+	"bytes"
+	"fmt"
+	"os"
+	"path/filepath"
+	"sort"
+	"testing"
+
+	tscode "mochi/compiler/x/ts"
+	"mochi/parser"
+	"mochi/runtime/mod"
+	"mochi/runtime/vm"
+	tsconv "mochi/tools/ts2mochi"
+	"mochi/types"
+)
+
+func TestTSRoundTripVM(t *testing.T) {
+	if err := tscode.EnsureDeno(); err != nil {
+		t.Skipf("deno not installed: %v", err)
+	}
+
+	root := findRepoRoot2(t)
+	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
+	files, err := filepath.Glob(pattern)
+	if err != nil {
+		t.Fatal(err)
+	}
+	sort.Strings(files)
+
+	var statuses []string
+	for _, src := range files {
+		name := filepath.Base(src)
+		status := runRoundTrip(src)
+		statuses = append(statuses, fmt.Sprintf("%s: %s", name, status))
+	}
+
+	writeStatusMarkdown(filepath.Join(root, "tests", "any2mochi", "ts"), statuses)
+}
+
+func runRoundTrip(path string) string {
+	prog, err := parser.Parse(path)
+	if err != nil {
+		return fmt.Sprintf("parse error: %v", err)
+	}
+	env := types.NewEnv(nil)
+	if errs := types.Check(prog, env); len(errs) > 0 {
+		return fmt.Sprintf("type error: %v", errs[0])
+	}
+	modRoot, _ := mod.FindRoot(filepath.Dir(path))
+	if modRoot == "" {
+		modRoot = filepath.Dir(path)
+	}
+	tsCode, err := tscode.New(env, modRoot).Compile(prog)
+	if err != nil {
+		return fmt.Sprintf("compile error: %v", err)
+	}
+	tmp, err := os.CreateTemp("", "ts-src-*.ts")
+	if err != nil {
+		return fmt.Sprintf("temp error: %v", err)
+	}
+	if _, err := tmp.Write(tsCode); err != nil {
+		os.Remove(tmp.Name())
+		return fmt.Sprintf("temp write: %v", err)
+	}
+	tmp.Close()
+	defer os.Remove(tmp.Name())
+	mochiCode, err := tsconv.ConvertFile(tmp.Name())
+	if err != nil {
+		return fmt.Sprintf("convert error: %v", err)
+	}
+	prog2, err := parser.ParseString(string(mochiCode))
+	if err != nil {
+		return fmt.Sprintf("parse2 error: %v", err)
+	}
+	env2 := types.NewEnv(nil)
+	if errs := types.Check(prog2, env2); len(errs) > 0 {
+		return fmt.Sprintf("type2 error: %v", errs[0])
+	}
+	p, err := vm.CompileWithSource(prog2, env2, string(mochiCode))
+	if err != nil {
+		return fmt.Sprintf("vm compile error: %v", err)
+	}
+	var buf bytes.Buffer
+	m := vm.New(p, &buf)
+	if err := m.Run(); err != nil {
+		if ve, ok := err.(*vm.VMError); ok {
+			return fmt.Sprintf("vm run error: %s", ve.Format(p))
+		}
+		return fmt.Sprintf("vm run error: %v", err)
+	}
+	return "ok"
+}
+
+func writeStatusMarkdown(dir string, statuses []string) {
+	sort.Strings(statuses)
+	_ = os.MkdirAll(dir, 0755)
+	path := filepath.Join(dir, "ERRORS.md")
+	var buf bytes.Buffer
+	buf.WriteString("# Round Trip VM Status\n\n")
+	for _, s := range statuses {
+		buf.WriteString("- " + s + "\n")
+	}
+	_ = os.WriteFile(path, buf.Bytes(), 0644)
+}
+
+func findRepoRoot2(t *testing.T) string {
+	dir, err := os.Getwd()
+	if err != nil {
+		t.Fatal("cannot determine working directory")
+	}
+	for i := 0; i < 10; i++ {
+		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
+			return dir
+		}
+		parent := filepath.Dir(dir)
+		if parent == dir {
+			break
+		}
+		dir = parent
+	}
+	t.Fatal("go.mod not found (not in Go module)")
+	return ""
+}
---FILE---
@@ -0,0 +1,556 @@
+//go:build slow
+
+package tscode
+
+import "sort"
+
+// Runtime helper functions injected into generated programs.
+const (
+	helperIndexString = "function _indexString(s: string, i: number): string {\n" +
+		"  const runes = Array.from(s);\n" +
+		"  if (i < 0) { i += runes.length }\n" +
+		"  if (i < 0 || i >= runes.length) throw new Error('index out of range');\n" +
+		"  return runes[i];\n" +
+		"}\n"
+	helperSliceString = "function _sliceString(s: string, i: number, j: number): string {\n" +
+		"  let start = i;\n" +
+		"  let end = j;\n" +
+		"  const runes = Array.from(s);\n" +
+		"  const n = runes.length;\n" +
+		"  if (start < 0) start += n;\n" +
+		"  if (end < 0) end += n;\n" +
+		"  if (start < 0) start = 0;\n" +
+		"  if (end > n) end = n;\n" +
+		"  if (end < start) end = start;\n" +
+		"  return runes.slice(start, end).join('');\n" +
+		"}\n"
+	helperSlice = "function _slice<T>(v: T[] | string, i: number, j: number): T[] | string {\n" +
+		"  if (typeof v === 'string') return _sliceString(v, i, j);\n" +
+		"  if (!Array.isArray(v)) return [];\n" +
+		"  let start = i;\n" +
+		"  let end = j;\n" +
+		"  const n = v.length;\n" +
+		"  if (start < 0) start += n;\n" +
+		"  if (end < 0) end += n;\n" +
+		"  if (start < 0) start = 0;\n" +
+		"  if (end > n) end = n;\n" +
+		"  if (end < start) end = start;\n" +
+		"  return v.slice(start, end);\n" +
+		"}\n"
+	helperCount = "function _count(v: any): number {\n" +
+		"  if (Array.isArray(v)) return v.length;\n" +
+		"  if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) return (v as any).items.length;\n" +
+		"    if (Array.isArray((v as any).Items)) return (v as any).Items.length;\n" +
+		"  }\n" +
+		"  return 0;\n" +
+		"}\n"
+
+	helperAppend = "function _append<T>(lst: T[] | null, v: T): T[] {\n" +
+		"  const out = lst ? lst.slice() : [];\n" +
+		"  out.push(v);\n" +
+		"  return out;\n" +
+		"}\n"
+
+	helperAvg = "function _avg(v: any): number {\n" +
+		"  let list: any[] | null = null;\n" +
+		"  if (Array.isArray(v)) list = v;\n" +
+		"  else if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) list = (v as any).items;\n" +
+		"    else if (Array.isArray((v as any).Items)) list = (v as any).Items;\n" +
+		"  }\n" +
+		"  if (!list || list.length === 0) return 0;\n" +
+		"  let sum = 0;\n" +
+		"  for (const n of list) sum += Number(n);\n" +
+		"  return sum / list.length;\n" +
+		"}\n"
+
+	helperReduce = "function _reduce(src: any[], fn: (a: any, b: any) => any, acc: any): any {\n" +
+		"  for (const it of src) {\n" +
+		"    acc = fn(acc, it);\n" +
+		"  }\n" +
+		"  return acc;\n" +
+		"}\n"
+
+	helperSum = "function _sum(v: any): number {\n" +
+		"  let list: any[] | null = null;\n" +
+		"  if (Array.isArray(v)) list = v;\n" +
+		"  else if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) list = (v as any).items;\n" +
+		"    else if (Array.isArray((v as any).Items)) list = (v as any).Items;\n" +
+		"  }\n" +
+		"  if (!list || list.length === 0) return 0;\n" +
+		"  let sum = 0;\n" +
+		"  for (const n of list) sum += Number(n);\n" +
+		"  return sum;\n" +
+		"}\n"
+
+	helperJSON = "function _json(v: any): string {\n" +
+		"  function _sort(x: any): any {\n" +
+		"    if (Array.isArray(x)) return x.map(_sort);\n" +
+		"    if (x && typeof x === 'object') {\n" +
+		"      const keys = Object.keys(x).sort();\n" +
+		"      const o: any = {};\n" +
+		"      for (const k of keys) o[k] = _sort(x[k]);\n" +
+		"      return o;\n" +
+		"    }\n" +
+		"    return x;\n" +
+		"  }\n" +
+		"  return JSON.stringify(_sort(v));\n" +
+		"}\n"
+
+	helperMin = "function _min(v: any): any {\n" +
+		"  let list: any[] | null = null;\n" +
+		"  if (Array.isArray(v)) list = v;\n" +
+		"  else if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) list = (v as any).items;\n" +
+		"    else if (Array.isArray((v as any).Items)) list = (v as any).Items;\n" +
+		"  }\n" +
+		"  if (!list || list.length === 0) return 0;\n" +
+		"  let m: any = list[0];\n" +
+		"  if (typeof m === 'string') {\n" +
+		"    for (const s of list) { if (typeof s === 'string' && s < m) m = s; }\n" +
+		"    return m;\n" +
+		"  }\n" +
+		"  let mv = Number(m);\n" +
+		"  for (const n of list) { const num = Number(n); if (num < mv) mv = num; }\n" +
+		"  return mv;\n" +
+		"}\n"
+
+	helperMax = "function _max(v: any): number {\n" +
+		"  let list: any[] | null = null;\n" +
+		"  if (Array.isArray(v)) list = v;\n" +
+		"  else if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) list = (v as any).items;\n" +
+		"    else if (Array.isArray((v as any).Items)) list = (v as any).Items;\n" +
+		"  }\n" +
+		"  if (!list || list.length === 0) return 0;\n" +
+		"  let m = Number(list[0]);\n" +
+		"  for (const n of list) { const num = Number(n); if (num > m) m = num; }\n" +
+		"  return m;\n" +
+		"}\n"
+
+	helperExists = "function _exists(v: any): boolean {\n" +
+		"  if (Array.isArray(v)) return v.length > 0;\n" +
+		"  if (v && typeof v === 'object') {\n" +
+		"    if (Array.isArray((v as any).items)) return (v as any).items.length > 0;\n" +
+		"    if (Array.isArray((v as any).Items)) return (v as any).Items.length > 0;\n" +
+		"    return Object.keys(v).length > 0;\n" +
+		"  }\n" +
+		"  if (typeof v === 'string') return v.length > 0;\n" +
+		"  return false;\n" +
+		"}\n"
+
+	helperContains = "function _contains(c: any, v: any): boolean {\n" +
+		"  if (Array.isArray(c)) return c.includes(v);\n" +
+		"  if (typeof c === 'string') return c.includes(String(v));\n" +
+		"  if (c && typeof c === 'object') {\n" +
+		"    return Object.prototype.hasOwnProperty.call(c, String(v));\n" +
+		"  }\n" +
+		"  return false;\n" +
+		"}\n"
+
+	helperValues = "function _values<T>(m: Record<string, T>): T[] {\n" +
+		"  if (m && typeof m === 'object' && !Array.isArray(m)) {\n" +
+		"    return Object.values(m);\n" +
+		"  }\n" +
+		"  throw new Error('values() expects map');\n" +
+		"}\n"
+
+	helperInput = "function _input(): string {\n" +
+		"  const v = prompt('');\n" +
+		"  return v === null ? '' : v;\n" +
+		"}\n"
+
+	helperIter = "function _iter<T>(v: Iterable<T> | Record<string, T> | any): Iterable<T | string> {\n" +
+		"  if (v && typeof v === 'object' && !Array.isArray(v) && !(Symbol.iterator in v)) {\n" +
+		"    return Object.keys(v);\n" +
+		"  }\n" +
+		"  return v as Iterable<T>;\n" +
+		"}\n"
+
+	helperGenText = "function _gen_text(prompt: string, model: string | null, params: any | null): string {\n" +
+		"  // TODO: integrate with your preferred LLM\n" +
+		"  return prompt;\n" +
+		"}\n"
+
+	helperGenEmbed = "function _gen_embed(text: string, model: string | null, params: any | null): number[] {\n" +
+		"  // TODO: integrate with your preferred embedding model\n" +
+		"  return Array.from(text).map(c => c.charCodeAt(0));\n" +
+		"}\n"
+
+	helperGenStruct = "function _gen_struct<T>(prompt: string, model: string | null, params: any | null): T {\n" +
+		"  // TODO: integrate with your preferred LLM and parse JSON\n" +
+		"  return JSON.parse(prompt) as T;\n" +
+		"}\n"
+
+	helperEqual = "function _equal(a: any, b: any): boolean {\n" +
+		"  if (Array.isArray(a) && Array.isArray(b)) {\n" +
+		"    if (a.length !== b.length) return false;\n" +
+		"    for (let i = 0; i < a.length; i++) { if (!_equal(a[i], b[i])) return false; }\n" +
+		"    return true;\n" +
+		"  }\n" +
+		"  if (a && b && typeof a === 'object' && typeof b === 'object') {\n" +
+		"    const ak = Object.keys(a); const bk = Object.keys(b);\n" +
+		"    if (ak.length !== bk.length) return false;\n" +
+		"    for (const k of ak) { if (!bk.includes(k) || !_equal((a as any)[k], (b as any)[k])) return false; }\n" +
+		"    return true;\n" +
+		"  }\n" +
+		"  return a === b;\n" +
+		"}\n"
+
+	helperFetch = "async function _fetch(url: string, opts: any): Promise<any> {\n" +
+		"  if (url.startsWith('file://')) {\n" +
+		"    let path = url.slice(7);\n" +
+		"    if (!path.startsWith('/')) {\n" +
+		"      try {\n" +
+		"        const t = Deno.readTextFileSync(path);\n" +
+		"        try { return JSON.parse(t); } catch { return t; }\n" +
+		"      } catch {\n" +
+		"        path = Deno.cwd() + '/../..' + '/' + path;\n" +
+		"      }\n" +
+		"    }\n" +
+		"    const text = Deno.readTextFileSync(path);\n" +
+		"    try { return JSON.parse(text); } catch { return text; }\n" +
+		"  }\n" +
+		"  const init: RequestInit = { method: opts?.method ?? 'GET' };\n" +
+		"  if (opts?.headers) { init.headers = _toAnyMap(opts.headers); }\n" +
+		"  if (opts && 'body' in opts) { init.body = JSON.stringify(opts.body); }\n" +
+		"  if (opts?.query) {\n" +
+		"    const qs = new URLSearchParams();\n" +
+		"    for (const [k, v] of Object.entries(_toAnyMap(opts.query))) {\n" +
+		"      qs.set(k, String(v));\n" +
+		"    }\n" +
+		"    const sep = url.includes('?') ? '&' : '?';\n" +
+		"    url = url + sep + qs.toString();\n" +
+		"  }\n" +
+		"  let ctrl: AbortController | undefined;\n" +
+		"  let id: any;\n" +
+		"  if (opts?.timeout) {\n" +
+		"    ctrl = new AbortController();\n" +
+		"    id = setTimeout(() => ctrl!.abort(), Number(opts.timeout) * 1000);\n" +
+		"    init.signal = ctrl.signal;\n" +
+		"  }\n" +
+		"  const resp = await fetch(url, init);\n" +
+		"  if (id) clearTimeout(id);\n" +
+		"  const text = await resp.text();\n" +
+		"  try { return JSON.parse(text); } catch { return text; }\n" +
+		"}\n"
+
+	helperToAnyMap = "function _toAnyMap(m: any): Record<string, any> {\n" +
+		"  return m as Record<string, any>;\n" +
+		"}\n"
+
+	helperUnionAll = "function _union_all<T>(a: T[], b: T[]): T[] {\n" +
+		"  return a.concat(b);\n" +
+		"}\n"
+
+	helperUnion = "function _union<T>(a: T[], b: T[]): T[] {\n" +
+		"  const res: T[] = [];\n" +
+		"  const seen = new Set<T>();\n" +
+		"  for (const it of a) { if (!seen.has(it)) { seen.add(it); res.push(it); } }\n" +
+		"  for (const it of b) { if (!seen.has(it)) { seen.add(it); res.push(it); } }\n" +
+		"  return res;\n" +
+		"}\n"
+
+	helperExcept = "function _except<T>(a: T[], b: T[]): T[] {\n" +
+		"  const remove = new Set<T>(b);\n" +
+		"  const res: T[] = [];\n" +
+		"  for (const it of a) { if (!remove.has(it)) res.push(it); }\n" +
+		"  return res;\n" +
+		"}\n"
+
+	helperIntersect = "function _intersect<T>(a: T[], b: T[]): T[] {\n" +
+		"  const keep = new Set<T>(b);\n" +
+		"  const res: T[] = [];\n" +
+		"  const seen = new Set<T>();\n" +
+		"  for (const it of a) { if (keep.has(it) && !seen.has(it)) { seen.add(it); res.push(it); } }\n" +
+		"  return res;\n" +
+		"}\n"
+
+	helperStream = "class Stream {\n" +
+		"  name: string;\n" +
+		"  handlers: Array<(data: any) => any | Promise<any>> = [];\n" +
+		"  constructor(name: string) {\n" +
+		"    this.name = name;\n" +
+		"  }\n" +
+		"  append(data: any): Promise<any> {\n" +
+		"    const tasks: Promise<any>[] = [];\n" +
+		"    for (const h of [...this.handlers]) {\n" +
+		"      tasks.push(Promise.resolve(h(data)));\n" +
+		"    }\n" +
+		"    const p = Promise.all(tasks).then(() => data);\n" +
+		"    _pending.push(p);\n" +
+		"    return p;\n" +
+		"  }\n" +
+		"  register(handler: (data: any) => any | Promise<any>): void {\n" +
+		"    this.handlers.push(handler);\n" +
+		"  }\n" +
+		"}\n"
+
+	helperWaitAll = "const _pending: Promise<any>[] = [];\n" +
+		"async function _waitAll(): Promise<void> {\n" +
+		"  await Promise.all(_pending);\n" +
+		"}\n"
+
+	helperAgent = "class Agent {\n" +
+		"  name: string;\n" +
+		"  handlers: Record<string, (ev: any) => any | Promise<any>> = {};\n" +
+		"  intents: Record<string, (...args: any[]) => any> = {};\n" +
+		"  state: Record<string, any> = {};\n" +
+		"  constructor(name: string) {\n" +
+		"    this.name = name;\n" +
+		"  }\n" +
+		"  start(): void {}\n" +
+		"  on(stream: Stream, handler: (ev: any) => any | Promise<any>): void {\n" +
+		"    stream.register(handler);\n" +
+		"  }\n" +
+		"  registerIntent(name: string, handler: (...args: any[]) => any): void {\n" +
+		"    this.intents[name] = handler;\n" +
+		"  }\n" +
+		"  async call(name: string, ...args: any[]): Promise<any> {\n" +
+		"    const fn = this.intents[name];\n" +
+		"    if (!fn) throw new Error('unknown intent: ' + name);\n" +
+		"    let res = fn(...args);\n" +
+		"    if (res instanceof Promise) res = await res;\n" +
+		"    return res;\n" +
+		"  }\n" +
+		"  set(name: string, value: any): void { this.state[name] = value; }\n" +
+		"  get(name: string): any { return this.state[name]; }\n" +
+		"}\n"
+
+	helperQuery = "function _query(src: any[], joins: any[], opts: any): any {\n" +
+		"  let items = src.map(v => [v]);\n" +
+		"  for (const j of joins) {\n" +
+		"    const joined: any[] = [];\n" +
+		"    if (j.right && j.left) {\n" +
+		"      const matched: boolean[] = new Array(j.items.length).fill(false);\n" +
+		"      for (const left of items) {\n" +
+		"        let m = false;\n" +
+		"        for (let ri = 0; ri < j.items.length; ri++) {\n" +
+		"          const right = j.items[ri];\n" +
+		"          let keep = true;\n" +
+		"          if (left.some((v: any) => v === null) || right === null) {\n" +
+		"            keep = false;\n" +
+		"          } else if (j.on) { keep = j.on(...left, right); }\n" +
+		"          if (!keep) continue;\n" +
+		"          m = true; matched[ri] = true;\n" +
+		"          joined.push([...left, right]);\n" +
+		"        }\n" +
+		"        if (!m) joined.push([...left, null]);\n" +
+		"      }\n" +
+		"      for (let ri = 0; ri < j.items.length; ri++) {\n" +
+		"        if (!matched[ri]) {\n" +
+		"          const undef = Array(items[0]?.length || 0).fill(null);\n" +
+		"          joined.push([...undef, j.items[ri]]);\n" +
+		"        }\n" +
+		"      }\n" +
+		"    } else if (j.right) {\n" +
+		"      for (const right of j.items) {\n" +
+		"        let m = false;\n" +
+		"        for (const left of items) {\n" +
+		"          let keep = true;\n" +
+		"          if (left.some((v: any) => v === null) || right === null) {\n" +
+		"            keep = false;\n" +
+		"          } else if (j.on) { keep = j.on(...left, right); }\n" +
+		"          if (!keep) continue;\n" +
+		"          m = true; joined.push([...left, right]);\n" +
+		"        }\n" +
+		"        if (!m) {\n" +
+		"          const undef = Array(items[0]?.length || 0).fill(null);\n" +
+		"          joined.push([...undef, right]);\n" +
+		"        }\n" +
+		"      }\n" +
+		"    } else {\n" +
+		"      for (const left of items) {\n" +
+		"        let m = false;\n" +
+		"        for (const right of j.items) {\n" +
+		"          let keep = true;\n" +
+		"          if (left.some((v: any) => v === null) || right === null) {\n" +
+		"            keep = false;\n" +
+		"          } else if (j.on) { keep = j.on(...left, right); }\n" +
+		"          if (!keep) continue;\n" +
+		"          m = true; joined.push([...left, right]);\n" +
+		"        }\n" +
+		"        if (j.left && !m) joined.push([...left, null]);\n" +
+		"      }\n" +
+		"    }\n" +
+		"    items = joined;\n" +
+		"  }\n" +
+		"  if (opts.where) items = items.filter(r => opts.where(...r));\n" +
+		"  if (opts.sortKey) {\n" +
+		"    let pairs = items.map(it => ({item: it, key: opts.sortKey(...it)}));\n" +
+		"    pairs.sort((a,b) => {\n" +
+		"      const ak = a.key; const bk = b.key;\n" +
+		"      if (typeof ak === 'number' && typeof bk === 'number') return ak - bk;\n" +
+		"      if (typeof ak === 'string' && typeof bk === 'string') return ak < bk ? -1 : (ak > bk ? 1 : 0);\n" +
+		"      return String(ak) < String(bk) ? -1 : (String(ak) > String(bk) ? 1 : 0);\n" +
+		"    });\n" +
+		"    items = pairs.map(p => p.item);\n" +
+		"  }\n" +
+		"  if (opts.skip !== undefined) { const n = opts.skip; items = n < items.length ? items.slice(n) : []; }\n" +
+		"  if (opts.take !== undefined) { const n = opts.take; if (n < items.length) items = items.slice(0, n); }\n" +
+		"  const res = [];\n" +
+		"  for (const r of items) res.push(opts.select(...r));\n" +
+		"  return res;\n" +
+		"}\n"
+
+	helperDataset = "import { readAllSync } from \"https://deno.land/std@0.221.0/io/read_all.ts\";\n" +
+		"import { parse as _yamlParse, stringify as _yamlStringify } from \"https://deno.land/std@0.221.0/yaml/mod.ts\";\n" +
+		"function _readInput(path: string | null): string {\n" +
+		"  if (!path || path === '-') {\n" +
+		"    const data = readAllSync(Deno.stdin);\n" +
+		"    return new TextDecoder().decode(data);\n" +
+		"  }\n" +
+		"  return Deno.readTextFileSync(path);\n" +
+		"}\n" +
+		"function _writeOutput(path: string | null, text: string): void {\n" +
+		"  const data = new TextEncoder().encode(text);\n" +
+		"  if (!path || path === '-') {\n" +
+		"    Deno.stdout.writeSync(data);\n" +
+		"  } else {\n" +
+		"    Deno.writeFileSync(path, data);\n" +
+		"  }\n" +
+		"}\n" +
+		"function _parseCSV(text: string, header: boolean, delim: string): any[] {\n" +
+		"  const lines = text.trim().split(/\\r?\\n/);\n" +
+		"  if (lines.length === 0) return [];\n" +
+		"  let headers: string[] = [];\n" +
+		"  let start = 0;\n" +
+		"  if (header) { headers = lines[0].split(delim); start = 1; } else { headers = lines[0].split(delim).map((_,i)=>`c${i}`); }\n" +
+		"  const out: any[] = [];\n" +
+		"  for (let i=start; i<lines.length; i++) {\n" +
+		"    if (!lines[i]) continue;\n" +
+		"    const parts = lines[i].split(delim);\n" +
+		"    const m: Record<string, any> = {};\n" +
+		"    for (let j=0; j<headers.length; j++) {\n" +
+		"      const val = parts[j] ?? '';\n" +
+		"      if (/^-?\\d+$/.test(val)) m[headers[j]] = parseInt(val,10);\n" +
+		"      else if (/^-?\\d*\\.\\d+(e[+-]?\\d+)?$/i.test(val)) m[headers[j]] = parseFloat(val);\n" +
+		"      else m[headers[j]] = val;\n" +
+		"    }\n" +
+		"    out.push(m);\n" +
+		"  }\n" +
+		"  return out;\n" +
+		"}\n" +
+		"function _load(path: string | null, opts: any): any[] {\n" +
+		"  const format = opts?.format ?? 'csv';\n" +
+		"  const header = opts?.header ?? true;\n" +
+		"  let delim = (opts?.delimiter ?? ',')[0];\n" +
+		"  const text = _readInput(path);\n" +
+		"  let items: any[];\n" +
+		"  switch (format) {\n" +
+		"    case 'jsonl':\n" +
+		"      items = text.trim().split(/\\r?\\n/).filter(l=>l).map(l=>JSON.parse(l));\n" +
+		"      break;\n" +
+		"    case 'json':\n" +
+		"      const d = JSON.parse(text); items = Array.isArray(d)?d:[d];\n" +
+		"      break;\n" +
+		"    case 'yaml':\n" +
+		"      const y = _yamlParse(text); items = Array.isArray(y)?y:[y];\n" +
+		"      break;\n" +
+		"    case 'tsv':\n" +
+		"      delim = '\t';\n" +
+		"      items = _parseCSV(text, header, delim);\n" +
+		"      break;\n" +
+		"    default:\n" +
+		"      items = _parseCSV(text, header, delim);\n" +
+		"  }\n" +
+		"  if (opts?.filter) {\n" +
+		"    const f = _toAnyMap(opts.filter);\n" +
+		"    items = items.filter(r => {\n" +
+		"      for (const [k, v] of Object.entries(f)) {\n" +
+		"        if (r[k] !== v) return false;\n" +
+		"      }\n" +
+		"      return true;\n" +
+		"    });\n" +
+		"  }\n" +
+		"  if (opts?.page !== undefined && opts?.pageSize !== undefined) {\n" +
+		"    const start = opts.page * opts.pageSize;\n" +
+		"    items = start < items.length ? items.slice(start, start + opts.pageSize) : [];\n" +
+		"  } else {\n" +
+		"    if (opts?.skip !== undefined) { const n = opts.skip; items = n < items.length ? items.slice(n) : []; }\n" +
+		"    if (opts?.take !== undefined) { const n = opts.take; if (n < items.length) items = items.slice(0, n); }\n" +
+		"  }\n" +
+		"  return items;\n" +
+		"}\n" +
+		"function _save(rows: any[], path: string | null, opts: any): void {\n" +
+		"  const format = opts?.format ?? 'csv';\n" +
+		"  const header = opts?.header ?? false;\n" +
+		"  let delim = (opts?.delimiter ?? ',')[0];\n" +
+		"  switch (format) {\n" +
+		"    case 'jsonl':\n" +
+		"      _writeOutput(path, rows.map(r=>JSON.stringify(r)).join('\\n') + '\\n');\n" +
+		"      break;\n" +
+		"    case 'json':\n" +
+		"      _writeOutput(path, rows.length===1 ? JSON.stringify(rows[0]) : JSON.stringify(rows));\n" +
+		"      break;\n" +
+		"    case 'yaml':\n" +
+		"      _writeOutput(path, rows.length===1 ? _yamlStringify(rows[0]) : _yamlStringify(rows));\n" +
+		"      break;\n" +
+		"    case 'tsv':\n" +
+		"      delim = '\t';\n" +
+		"    default:\n" +
+		"      const headers = rows.length > 0 ? Object.keys(rows[0]).sort() : [];\n" +
+		"      const lines: string[] = [];\n" +
+		"      if (header) lines.push(headers.join(delim));\n" +
+		"      for (const row of rows) {\n" +
+		"        lines.push(headers.map(h => row[h] !== undefined ? String(row[h]) : '').join(delim));\n" +
+		"      }\n" +
+		"      _writeOutput(path, lines.join('\\n') + '\\n');\n" +
+		"  }\n" +
+		"}\n"
+)
+
+var helperMap = map[string]string{
+	"_indexString": helperIndexString,
+	"_sliceString": helperSliceString,
+	"_slice":       helperSlice,
+	"_append":      helperAppend,
+	"_count":       helperCount,
+	"_avg":         helperAvg,
+	"_reduce":      helperReduce,
+	"_sum":         helperSum,
+	"_min":         helperMin,
+	"_max":         helperMax,
+	"_exists":      helperExists,
+	"_contains":    helperContains,
+	"_values":      helperValues,
+	"_input":       helperInput,
+	"_iter":        helperIter,
+	"_gen_text":    helperGenText,
+	"_gen_embed":   helperGenEmbed,
+	"_gen_struct":  helperGenStruct,
+	"_equal":       helperEqual,
+	"_fetch":       helperFetch,
+	"_toAnyMap":    helperToAnyMap,
+	"_union_all":   helperUnionAll,
+	"_union":       helperUnion,
+	"_except":      helperExcept,
+	"_intersect":   helperIntersect,
+	"_stream":      helperStream,
+	"_waitAll":     helperWaitAll,
+	"_agent":       helperAgent,
+	"_query":       helperQuery,
+	"_dataset":     helperDataset,
+	"_json":        helperJSON,
+}
+
+func (c *Compiler) use(name string) {
+	c.helpers[name] = true
+}
+
+func (c *Compiler) emitRuntime() {
+	if len(c.helpers) == 0 {
+		return
+	}
+	names := make([]string, 0, len(c.helpers))
+	for n := range c.helpers {
+		names = append(names, n)
+	}
+	sort.Strings(names)
+	for _, n := range names {
+		c.buf.WriteString(helperMap[n])
+		c.buf.WriteByte('\n')
+	}
+}
---FILE---
@@ -12,13 +12,15 @@ import (
 
 // EnsureDeno verifies that the Deno binary is installed and attempts to
 // install it if missing. It is safe to call from tests.
-func EnsureDeno() error { return ensureDeno() }
+func EnsureDeno() error {
+	return ensureDeno()
+}
 
 func ensureDeno() error {
 	if _, err := exec.LookPath("deno"); err == nil {
 		return nil
 	}
-	fmt.Println("🦕 Installing Deno...")
+	fmt.Println("\U0001F985 Installing Deno...")
 	if runtime.GOOS == "windows" {
 		if _, err := exec.LookPath("choco"); err == nil {
 			cmd := exec.Command("choco", "install", "-y", "deno")
@@ -93,7 +95,7 @@ func EnsureTSLanguageServer() error {
 	}
 	for _, inst := range installers {
 		if _, err := exec.LookPath(inst.bin); err == nil {
-			fmt.Println("🦕 Installing TS language server via", inst.bin, "...")
+			fmt.Println("\U0001F985 Installing TS language server via", inst.bin, "...")
 			cmd := exec.Command(inst.bin, inst.args...)
 			cmd.Stdout = os.Stdout
 			cmd.Stderr = os.Stderr
---FILE---
@@ -0,0 +1,801 @@
+//go:build slow
+
+package tscode
+
+import (
+	"bytes"
+	"fmt"
+	"strings"
+
+	"mochi/parser"
+)
+
+// Compiler translates a limited subset of Mochi into TypeScript.
+type Compiler struct {
+	buf                bytes.Buffer
+	indent             int
+	tmp                int
+	needContainsHelper bool
+	funParams          map[string]int
+}
+
+// New returns a new Compiler.
+func New() *Compiler {
+	return &Compiler{funParams: make(map[string]int)}
+}
+
+func (c *Compiler) newTmp() string {
+	c.tmp++
+	return fmt.Sprintf("_tmp%d", c.tmp)
+}
+
+// Compile converts the parsed Mochi program into TypeScript source code.
+func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
+	c.buf.Reset()
+	c.indent = 0
+	c.needContainsHelper = false
+	c.funParams = make(map[string]int)
+	for _, st := range prog.Statements {
+		if st.Fun != nil {
+			c.funParams[st.Fun.Name] = len(st.Fun.Params)
+		}
+	}
+	for _, st := range prog.Statements {
+		if err := c.stmt(st); err != nil {
+			return nil, err
+		}
+	}
+	code := c.buf.Bytes()
+	if c.needContainsHelper {
+		helper := "function contains(a: any, b: any) {\n" +
+			"  if (Array.isArray(a) || typeof a === \"string\") return a.includes(b);\n" +
+			"  return Object.prototype.hasOwnProperty.call(a, b);\n" +
+			"}\n"
+		code = append([]byte(helper), code...)
+	}
+	return code, nil
+}
+
+func (c *Compiler) writeln(s string) {
+	for i := 0; i < c.indent; i++ {
+		c.buf.WriteString("  ")
+	}
+	c.buf.WriteString(s)
+	c.buf.WriteByte('\n')
+}
+
+func (c *Compiler) stmt(s *parser.Statement) error {
+	switch {
+	case s.Let != nil:
+		if s.Let.Value == nil {
+			c.writeln(fmt.Sprintf("let %s = null;", s.Let.Name))
+		} else {
+			val, err := c.expr(s.Let.Value)
+			if err != nil {
+				return err
+			}
+			c.writeln(fmt.Sprintf("let %s = %s;", s.Let.Name, val))
+		}
+	case s.Var != nil:
+		if s.Var.Value == nil {
+			c.writeln(fmt.Sprintf("let %s = null;", s.Var.Name))
+		} else {
+			val, err := c.expr(s.Var.Value)
+			if err != nil {
+				return err
+			}
+			c.writeln(fmt.Sprintf("let %s = %s;", s.Var.Name, val))
+		}
+	case s.Return != nil:
+		val, err := c.expr(s.Return.Value)
+		if err != nil {
+			return err
+		}
+		c.writeln("return " + val + ";")
+	case s.Expr != nil:
+		val, err := c.expr(s.Expr.Expr)
+		if err != nil {
+			return err
+		}
+		c.writeln(val + ";")
+	case s.If != nil:
+		return c.ifStmt(s.If)
+	case s.While != nil:
+		cond, err := c.expr(s.While.Cond)
+		if err != nil {
+			return err
+		}
+		c.writeln("while (" + cond + ") {")
+		c.indent++
+		for _, st := range s.While.Body {
+			if err := c.stmt(st); err != nil {
+				return err
+			}
+		}
+		c.indent--
+		c.writeln("}")
+	case s.For != nil:
+		return c.forStmt(s.For)
+	case s.Fun != nil:
+		return c.funStmt(s.Fun)
+	case s.Break != nil:
+		c.writeln("break;")
+	case s.Continue != nil:
+		c.writeln("continue;")
+	case s.Assign != nil:
+		target, err := c.assignTarget(s.Assign)
+		if err != nil {
+			return err
+		}
+		val, err := c.expr(s.Assign.Value)
+		if err != nil {
+			return err
+		}
+		c.writeln(fmt.Sprintf("%s = %s;", target, val))
+	case s.Test != nil:
+		for _, st := range s.Test.Body {
+			if st.Expect != nil {
+				exp, err := c.expr(st.Expect.Value)
+				if err != nil {
+					return err
+				}
+				msg := fmt.Sprintf("%s failed", s.Test.Name)
+				c.writeln(fmt.Sprintf("if (!(%s)) { throw new Error(%q); }", exp, msg))
+			} else {
+				if err := c.stmt(st); err != nil {
+					return err
+				}
+			}
+		}
+	case s.Type != nil:
+		return c.typeDecl(s.Type)
+	default:
+		return fmt.Errorf("unsupported statement at line %d", s.Pos.Line)
+	}
+	return nil
+}
+
+func (c *Compiler) ifStmt(i *parser.IfStmt) error {
+	cond, err := c.expr(i.Cond)
+	if err != nil {
+		return err
+	}
+	c.writeln("if (" + cond + ") {")
+	c.indent++
+	for _, st := range i.Then {
+		if err := c.stmt(st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	if i.Else != nil {
+		c.writeln("} else {")
+		c.indent++
+		for _, st := range i.Else {
+			if err := c.stmt(st); err != nil {
+				return err
+			}
+		}
+		c.indent--
+		c.writeln("}")
+	} else {
+		c.writeln("}")
+	}
+	return nil
+}
+
+func (c *Compiler) forStmt(f *parser.ForStmt) error {
+	src, err := c.expr(f.Source)
+	if err != nil {
+		return err
+	}
+	if f.RangeEnd != nil {
+		end, err := c.expr(f.RangeEnd)
+		if err != nil {
+			return err
+		}
+		c.writeln(fmt.Sprintf("for (let %s = %s; %s < %s; %s++) {", f.Name, src, f.Name, end, f.Name))
+	} else {
+		tmp := c.newTmp()
+		c.writeln(fmt.Sprintf("const %s = %s;", tmp, src))
+		c.writeln(fmt.Sprintf("for (const %s of (Array.isArray(%s) ? %s : Object.keys(%s))) {", f.Name, tmp, tmp, tmp))
+	}
+	c.indent++
+	for _, st := range f.Body {
+		if err := c.stmt(st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	c.writeln("}")
+	return nil
+}
+
+func (c *Compiler) funStmt(f *parser.FunStmt) error {
+	params := make([]string, len(f.Params))
+	for i, p := range f.Params {
+		params[i] = p.Name
+	}
+	c.writeln(fmt.Sprintf("function %s(%s) {", f.Name, strings.Join(params, ", ")))
+	c.indent++
+	for _, st := range f.Body {
+		if err := c.stmt(st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	c.writeln("}")
+	return nil
+}
+
+func (c *Compiler) typeDecl(td *parser.TypeDecl) error {
+	if len(td.Members) > 0 && len(td.Variants) == 0 {
+		fields := make([]string, 0, len(td.Members))
+		for _, m := range td.Members {
+			if m.Field != nil {
+				fields = append(fields, fmt.Sprintf("%s: any;", m.Field.Name))
+			}
+		}
+		c.writeln(fmt.Sprintf("type %s = { %s };", td.Name, strings.Join(fields, " ")))
+		return nil
+	}
+	return fmt.Errorf("unsupported type declaration")
+}
+
+func (c *Compiler) assignTarget(a *parser.AssignStmt) (string, error) {
+	target := a.Name
+	for _, idx := range a.Index {
+		if idx.Colon != nil || idx.End != nil || idx.Colon2 != nil || idx.Step != nil {
+			return "", fmt.Errorf("slice assignment not supported")
+		}
+		if idx.Start == nil {
+			return "", fmt.Errorf("missing index expression")
+		}
+		v, err := c.expr(idx.Start)
+		if err != nil {
+			return "", err
+		}
+		target = fmt.Sprintf("%s[%s]", target, v)
+	}
+	for _, f := range a.Field {
+		target = fmt.Sprintf("%s.%s", target, f.Name)
+	}
+	return target, nil
+}
+
+func (c *Compiler) funExpr(fe *parser.FunExpr) (string, error) {
+	params := make([]string, len(fe.Params))
+	for i, p := range fe.Params {
+		params[i] = p.Name
+	}
+	if fe.ExprBody != nil {
+		body, err := c.expr(fe.ExprBody)
+		if err != nil {
+			return "", err
+		}
+		return fmt.Sprintf("(%s) => %s", strings.Join(params, ", "), body), nil
+	}
+	return "", fmt.Errorf("unsupported function literal")
+}
+
+func (c *Compiler) queryExpr(q *parser.QueryExpr) (string, error) {
+	if len(q.Joins) > 0 {
+		return "", fmt.Errorf("query joins not supported")
+	}
+	src, err := c.expr(q.Source)
+	if err != nil {
+		return "", err
+	}
+	fromSrcs := make([]string, len(q.Froms))
+	for i, f := range q.Froms {
+		fs, err := c.expr(f.Src)
+		if err != nil {
+			return "", err
+		}
+		fromSrcs[i] = fs
+	}
+	sel, err := c.expr(q.Select)
+	if err != nil {
+		return "", err
+	}
+	var whereStr, sortStr, skipStr, takeStr string
+	if q.Where != nil {
+		whereStr, err = c.expr(q.Where)
+		if err != nil {
+			return "", err
+		}
+	}
+	if q.Sort != nil {
+		sortStr, err = c.expr(q.Sort)
+		if err != nil {
+			return "", err
+		}
+	}
+	if q.Skip != nil {
+		skipStr, err = c.expr(q.Skip)
+		if err != nil {
+			return "", err
+		}
+	}
+	if q.Take != nil {
+		takeStr, err = c.expr(q.Take)
+		if err != nil {
+			return "", err
+		}
+	}
+
+	var b bytes.Buffer
+	indent := 0
+	writeln := func(s string) {
+		for i := 0; i < indent; i++ {
+			b.WriteString("  ")
+		}
+		b.WriteString(s)
+		b.WriteByte('\n')
+	}
+	res := c.newTmp()
+	writeln("(() => {")
+	indent++
+
+	if q.Group != nil {
+		if len(q.Group.Exprs) != 1 {
+			return "", fmt.Errorf("group by multiple expressions not supported")
+		}
+		keyStr, err := c.expr(q.Group.Exprs[0])
+		if err != nil {
+			return "", err
+		}
+		var havingStr string
+		if q.Group.Having != nil {
+			havingStr, err = c.expr(q.Group.Having)
+			if err != nil {
+				return "", err
+			}
+		}
+		writeln("const groups = {};")
+		writeln(fmt.Sprintf("for (const %s of %s) {", q.Var, src))
+		indent++
+		for i, fs := range fromSrcs {
+			writeln(fmt.Sprintf("for (const %s of %s) {", q.Froms[i].Var, fs))
+			indent++
+		}
+		if whereStr != "" {
+			writeln("if (!(" + whereStr + ")) continue;")
+		}
+		writeln(fmt.Sprintf("const _k = JSON.stringify(%s);", keyStr))
+		writeln("let g = groups[_k];")
+		writeln(fmt.Sprintf("if (!g) { g = []; g.key = %s; g.items = g; groups[_k] = g; }", keyStr))
+		writeln(fmt.Sprintf("g.push(%s);", q.Var))
+		for range q.Froms {
+			indent--
+			writeln("}")
+		}
+		indent--
+		writeln("}")
+		writeln("let res = [];")
+		writeln("for (const _k in groups) {")
+		indent++
+		writeln("const g = groups[_k];")
+		if havingStr != "" {
+			writeln("if (!(" + havingStr + ")) continue;")
+		}
+		if sortStr != "" {
+			writeln("res.push({item: " + sel + ", key: " + sortStr + "});")
+		} else {
+			writeln("res.push(" + sel + ");")
+		}
+		indent--
+		writeln("}")
+	} else {
+		writeln("const " + res + " = [];")
+		writeln(fmt.Sprintf("for (const %s of %s) {", q.Var, src))
+		indent++
+		for i, fs := range fromSrcs {
+			writeln(fmt.Sprintf("for (const %s of %s) {", q.Froms[i].Var, fs))
+			indent++
+		}
+		if whereStr != "" {
+			writeln("if (!(" + whereStr + ")) continue;")
+		}
+		if sortStr != "" {
+			writeln(res + ".push({item: " + sel + ", key: " + sortStr + "});")
+		} else {
+			writeln(res + ".push(" + sel + ");")
+		}
+		for range q.Froms {
+			indent--
+			writeln("}")
+		}
+		indent--
+		writeln("}")
+		writeln("let res = " + res + ";")
+	}
+
+	if sortStr != "" {
+		writeln("res = res.sort((a,b)=> a.key < b.key ? -1 : a.key > b.key ? 1 : 0).map(x=>x.item);")
+	}
+	if skipStr != "" || takeStr != "" {
+		start := "0"
+		if skipStr != "" {
+			start = skipStr
+		}
+		end := "res.length"
+		if takeStr != "" {
+			if skipStr != "" {
+				end = "(" + skipStr + " + " + takeStr + ")"
+			} else {
+				end = takeStr
+			}
+		}
+		writeln(fmt.Sprintf("res = res.slice(%s, %s);", start, end))
+	}
+	writeln("return res;")
+	indent--
+	writeln("})()")
+	return b.String(), nil
+}
+
+func (c *Compiler) ifExpr(i *parser.IfExpr) (string, error) {
+	cond, err := c.expr(i.Cond)
+	if err != nil {
+		return "", err
+	}
+	thenVal, err := c.expr(i.Then)
+	if err != nil {
+		return "", err
+	}
+	var elseVal string
+	if i.ElseIf != nil {
+		elseVal, err = c.ifExpr(i.ElseIf)
+		if err != nil {
+			return "", err
+		}
+	} else if i.Else != nil {
+		elseVal, err = c.expr(i.Else)
+		if err != nil {
+			return "", err
+		}
+	} else {
+		elseVal = "undefined"
+	}
+	return fmt.Sprintf("(%s ? %s : %s)", cond, thenVal, elseVal), nil
+}
+
+func (c *Compiler) matchExpr(m *parser.MatchExpr) (string, error) {
+	target, err := c.expr(m.Target)
+	if err != nil {
+		return "", err
+	}
+	var b bytes.Buffer
+	indent := 0
+	writeln := func(s string) {
+		for i := 0; i < indent; i++ {
+			b.WriteString("  ")
+		}
+		b.WriteString(s)
+		b.WriteByte('\n')
+	}
+	tmp := c.newTmp()
+	writeln("(() => {")
+	indent++
+	writeln(fmt.Sprintf("const %s = %s;", tmp, target))
+	writeln("let _res;")
+	writeln(fmt.Sprintf("switch (%s) {", tmp))
+	indent++
+	hasDefault := false
+	for _, cs := range m.Cases {
+		if isUnderscoreExpr(cs.Pattern) {
+			res, err := c.expr(cs.Result)
+			if err != nil {
+				return "", err
+			}
+			writeln("default:")
+			indent++
+			writeln(fmt.Sprintf("_res = %s;", res))
+			writeln("break;")
+			indent--
+			hasDefault = true
+			continue
+		}
+		pat, err := c.expr(cs.Pattern)
+		if err != nil {
+			return "", err
+		}
+		res, err := c.expr(cs.Result)
+		if err != nil {
+			return "", err
+		}
+		writeln(fmt.Sprintf("case %s:", pat))
+		indent++
+		writeln(fmt.Sprintf("_res = %s;", res))
+		writeln("break;")
+		indent--
+	}
+	if !hasDefault {
+		writeln("default:")
+		indent++
+		writeln("_res = undefined;")
+		writeln("break;")
+		indent--
+	}
+	indent--
+	writeln("}")
+	writeln("return _res;")
+	indent--
+	writeln("})()")
+	return b.String(), nil
+}
+
+func (c *Compiler) expr(e *parser.Expr) (string, error) {
+	if e == nil {
+		return "", nil
+	}
+	return c.binary(e.Binary)
+}
+
+func (c *Compiler) binary(b *parser.BinaryExpr) (string, error) {
+	left, err := c.unary(b.Left)
+	if err != nil {
+		return "", err
+	}
+	result := left
+	for _, op := range b.Right {
+		r, err := c.postfix(op.Right)
+		if err != nil {
+			return "", err
+		}
+		switch op.Op {
+		case "union":
+			if op.All {
+				result = fmt.Sprintf("%s.concat(%s)", result, r)
+			} else {
+				result = fmt.Sprintf("Array.from(new Set([...%s, ...%s]))", result, r)
+			}
+		case "except":
+			result = fmt.Sprintf("%s.filter(x => !%s.includes(x))", result, r)
+		case "intersect":
+			result = fmt.Sprintf("%s.filter(x => %s.includes(x))", result, r)
+		case "in":
+			c.needContainsHelper = true
+			result = fmt.Sprintf("contains(%s, %s)", r, result)
+		default:
+			result = fmt.Sprintf("(%s %s %s)", result, op.Op, r)
+		}
+	}
+	return result, nil
+}
+
+func (c *Compiler) unary(u *parser.Unary) (string, error) {
+	val, err := c.postfix(u.Value)
+	if err != nil {
+		return "", err
+	}
+	for i := len(u.Ops) - 1; i >= 0; i-- {
+		op := u.Ops[i]
+		switch op {
+		case "-", "!":
+			val = fmt.Sprintf("(%s%s)", op, val)
+		default:
+			return "", fmt.Errorf("unary %s unsupported", op)
+		}
+	}
+	return val, nil
+}
+
+func (c *Compiler) postfix(p *parser.PostfixExpr) (string, error) {
+	val, err := c.primary(p.Target)
+	if err != nil {
+		return "", err
+	}
+	for i := 0; i < len(p.Ops); i++ {
+		op := p.Ops[i]
+		if op.Field != nil && op.Field.Name == "contains" && i+1 < len(p.Ops) && p.Ops[i+1].Call != nil {
+			val = fmt.Sprintf("%s.includes", val)
+			continue
+		}
+		if op.Call != nil {
+			if strings.HasSuffix(val, ".contains") {
+				val = strings.TrimSuffix(val, ".contains") + ".includes"
+			}
+			args := make([]string, len(op.Call.Args))
+			for i, a := range op.Call.Args {
+				s, err := c.expr(a)
+				if err != nil {
+					return "", err
+				}
+				args[i] = s
+			}
+			if arity, ok := c.funParams[val]; ok && len(args) < arity {
+				val = fmt.Sprintf("(...args) => %s(%s, ...args)", val, strings.Join(args, ", "))
+			} else {
+				val = fmt.Sprintf("%s(%s)", val, strings.Join(args, ", "))
+			}
+		} else if op.Index != nil {
+			idx, err := c.expr(op.Index.Start)
+			if err != nil {
+				return "", err
+			}
+			val = fmt.Sprintf("%s[%s]", val, idx)
+		} else if op.Field != nil {
+			val = fmt.Sprintf("%s.%s", val, op.Field.Name)
+		} else if op.Cast != nil {
+			// ignore types
+		}
+	}
+	return val, nil
+}
+
+func (c *Compiler) primary(p *parser.Primary) (string, error) {
+	switch {
+	case p == nil:
+		return "", nil
+	case p.Lit != nil:
+		if p.Lit.Int != nil {
+			return fmt.Sprint(*p.Lit.Int), nil
+		}
+		if p.Lit.Str != nil {
+			return fmt.Sprintf("%q", *p.Lit.Str), nil
+		}
+		if p.Lit.Bool != nil {
+			if *p.Lit.Bool {
+				return "true", nil
+			}
+			return "false", nil
+		}
+	case p.List != nil:
+		elems := make([]string, len(p.List.Elems))
+		for i, e := range p.List.Elems {
+			s, err := c.expr(e)
+			if err != nil {
+				return "", err
+			}
+			elems[i] = s
+		}
+		return "[" + strings.Join(elems, ", ") + "]", nil
+	case p.Map != nil:
+		items := make([]string, len(p.Map.Items))
+		for i, m := range p.Map.Items {
+			k, err := c.expr(m.Key)
+			if err != nil {
+				return "", err
+			}
+			v, err := c.expr(m.Value)
+			if err != nil {
+				return "", err
+			}
+			items[i] = fmt.Sprintf("%s: %s", strings.Trim(k, "\""), v)
+		}
+		return "{" + strings.Join(items, ", ") + "}", nil
+	case p.Struct != nil:
+		fields := make([]string, len(p.Struct.Fields))
+		for i, f := range p.Struct.Fields {
+			v, err := c.expr(f.Value)
+			if err != nil {
+				return "", err
+			}
+			fields[i] = fmt.Sprintf("%s: %s", f.Name, v)
+		}
+		return "{" + strings.Join(fields, ", ") + "}", nil
+	case p.Group != nil:
+		v, err := c.expr(p.Group)
+		if err != nil {
+			return "", err
+		}
+		return "(" + v + ")", nil
+	case p.FunExpr != nil:
+		return c.funExpr(p.FunExpr)
+	case p.Match != nil:
+		return c.matchExpr(p.Match)
+	case p.Call != nil:
+		args := make([]string, len(p.Call.Args))
+		for i, a := range p.Call.Args {
+			s, err := c.expr(a)
+			if err != nil {
+				return "", err
+			}
+			args[i] = s
+		}
+		switch p.Call.Func {
+		case "print":
+			if len(args) == 1 {
+				return fmt.Sprintf("console.log(%s)", args[0]), nil
+			}
+			return fmt.Sprintf("console.log(%s)", strings.Join(args, ", ")), nil
+		case "append":
+			if len(args) == 2 {
+				return fmt.Sprintf("[...%s, %s]", args[0], args[1]), nil
+			}
+			return "", fmt.Errorf("append expects 2 args")
+		case "avg":
+			if len(args) == 1 {
+				return fmt.Sprintf("(%s.reduce((a,b)=>a+b,0)/%s.length)", args[0], args[0]), nil
+			}
+			return "", fmt.Errorf("avg expects 1 arg")
+		case "sum":
+			if len(args) == 1 {
+				return fmt.Sprintf("(%s.reduce((a,b)=>a+b,0))", args[0]), nil
+			}
+			return "", fmt.Errorf("sum expects 1 arg")
+		case "count":
+			if len(args) == 1 {
+				return fmt.Sprintf("%s.length", args[0]), nil
+			}
+			return "", fmt.Errorf("count expects 1 arg")
+		case "exists":
+			if len(args) == 1 {
+				return fmt.Sprintf("(%s.length > 0)", args[0]), nil
+			}
+			return "", fmt.Errorf("exists expects 1 arg")
+		case "len":
+			if len(args) == 1 {
+				return fmt.Sprintf("%s.length", args[0]), nil
+			}
+			return "", fmt.Errorf("len expects 1 arg")
+		case "values":
+			if len(args) == 1 {
+				return fmt.Sprintf("Object.values(%s)", args[0]), nil
+			}
+			return "", fmt.Errorf("values expects 1 arg")
+		case "contains":
+			if len(args) == 2 {
+				c.needContainsHelper = true
+				return fmt.Sprintf("contains(%s, %s)", args[0], args[1]), nil
+			}
+			return "", fmt.Errorf("contains expects 2 args")
+		case "str":
+			if len(args) == 1 {
+				return fmt.Sprintf("String(%s)", args[0]), nil
+			}
+			return "", fmt.Errorf("str expects 1 arg")
+		case "substring":
+			if len(args) == 3 {
+				return fmt.Sprintf("%s.substring(%s, %s)", args[0], args[1], args[2]), nil
+			}
+			return "", fmt.Errorf("substring expects 3 args")
+		case "now":
+			// performance.now() returns milliseconds as a float.
+			// Multiply by 1e6 so the result matches Go's time in
+			// nanoseconds used by the benchmarks.
+			return "performance.now() * 1000000", nil
+		case "json":
+			if len(args) == 1 {
+				return fmt.Sprintf("console.log(JSON.stringify(%s))", args[0]), nil
+			}
+			return "", fmt.Errorf("json expects 1 arg")
+		case "min":
+			if len(args) == 1 {
+				return fmt.Sprintf("Math.min(...%s)", args[0]), nil
+			}
+			return "", fmt.Errorf("min expects 1 arg")
+		case "max":
+			if len(args) == 1 {
+				return fmt.Sprintf("Math.max(...%s)", args[0]), nil
+			}
+			return "", fmt.Errorf("max expects 1 arg")
+		default:
+			return fmt.Sprintf("%s(%s)", p.Call.Func, strings.Join(args, ", ")), nil
+		}
+	case p.Query != nil:
+		return c.queryExpr(p.Query)
+	case p.If != nil:
+		return c.ifExpr(p.If)
+	case p.Selector != nil:
+		return strings.Join(append([]string{p.Selector.Root}, p.Selector.Tail...), "."), nil
+	}
+	return "", fmt.Errorf("unsupported expression at line %d", p.Pos.Line)
+}
+
+func isUnderscoreExpr(e *parser.Expr) bool {
+	if e == nil || len(e.Binary.Right) != 0 {
+		return false
+	}
+	u := e.Binary.Left
+	if len(u.Ops) != 0 {
+		return false
+	}
+	p := u.Value
+	if p == nil || len(p.Ops) != 0 || p.Target == nil || p.Target.Selector == nil {
+		return false
+	}
+	return p.Target.Selector.Root == "_" && len(p.Target.Selector.Tail) == 0
+}
---FILE---
@@ -0,0 +1,96 @@
+//go:build slow
+
+package tscode_test
+
+import (
+	"bytes"
+	"fmt"
+	"os"
+	"os/exec"
+	"path/filepath"
+	"strings"
+	"testing"
+
+	tscode "mochi/compiler/x/ts"
+	"mochi/parser"
+)
+
+func findRepoRoot(t *testing.T) string {
+	dir, err := os.Getwd()
+	if err != nil {
+		t.Fatal(err)
+	}
+	for i := 0; i < 10; i++ {
+		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
+			return dir
+		}
+		parent := filepath.Dir(dir)
+		if parent == dir {
+			break
+		}
+		dir = parent
+	}
+	t.Fatal("go.mod not found")
+	return ""
+}
+
+func writeError(dir, name, src string, err error) {
+	lines := strings.Split(src, "\n")
+	msg := err.Error()
+	line := 0
+	if idx := strings.Index(msg, ":"); idx != -1 {
+		fmt.Sscanf(msg[idx+1:], "%d", &line)
+	}
+	start := line - 2
+	if start < 0 {
+		start = 0
+	}
+	end := line + 1
+	if end > len(lines) {
+		end = len(lines)
+	}
+	ctx := strings.Join(lines[start:end], "\n")
+	os.WriteFile(filepath.Join(dir, name+".error"), []byte(fmt.Sprintf("line %d: %v\n%s", line, err, ctx)), 0644)
+}
+
+func TestCompilePrograms(t *testing.T) {
+	if _, err := exec.LookPath("deno"); err != nil {
+		t.Skip("deno not installed")
+	}
+	root := findRepoRoot(t)
+	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
+	files, err := filepath.Glob(pattern)
+	if err != nil {
+		t.Fatalf("glob error: %v", err)
+	}
+	outDir := filepath.Join(root, "tests", "machine", "x", "ts")
+	os.MkdirAll(outDir, 0755)
+	for _, src := range files {
+		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
+		t.Run(name, func(t *testing.T) {
+			data, err := os.ReadFile(src)
+			if err != nil {
+				t.Fatal(err)
+			}
+			prog, err := parser.ParseString(string(data))
+			if err != nil {
+				writeError(outDir, name, string(data), err)
+				return
+			}
+			code, err := tscode.New().Compile(prog)
+			if err != nil {
+				writeError(outDir, name, string(data), err)
+				return
+			}
+			srcFile := filepath.Join(outDir, name+".ts")
+			os.WriteFile(srcFile, code, 0644)
+			cmd := exec.Command("deno", "run", "--quiet", srcFile)
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				writeError(outDir, name, string(code), fmt.Errorf("run: %v\n%s", err, out))
+				return
+			}
+			os.WriteFile(filepath.Join(outDir, name+".out"), bytes.TrimSpace(out), 0644)
+		})
+	}
+}
---FILE---
@@ -0,0 +1,108 @@
+//go:build slow
+
+package tscode
+
+import (
+	"fmt"
+	"os"
+	"os/exec"
+	"path/filepath"
+	"runtime"
+)
+
+// EnsureDeno verifies that the Deno binary is installed and attempts to
+// install it if missing. It is safe to call from tests.
+func EnsureDeno() error { return ensureDeno() }
+
+func ensureDeno() error {
+	if _, err := exec.LookPath("deno"); err == nil {
+		return nil
+	}
+	fmt.Println("🦕 Installing Deno...")
+	if runtime.GOOS == "windows" {
+		if _, err := exec.LookPath("choco"); err == nil {
+			cmd := exec.Command("choco", "install", "-y", "deno")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			if err := cmd.Run(); err == nil {
+				return nil
+			}
+		} else if _, err := exec.LookPath("scoop"); err == nil {
+			cmd := exec.Command("scoop", "install", "deno")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			if err := cmd.Run(); err == nil {
+				return nil
+			}
+		}
+	}
+	home := os.Getenv("HOME")
+	if home == "" {
+		home = "/tmp"
+	}
+	installDir := filepath.Join(home, ".deno")
+	cmd := exec.Command("sh", "-c", fmt.Sprintf("curl -fsSL https://deno.land/install.sh | DENO_INSTALL=%s sh", installDir))
+	cmd.Stdout = os.Stdout
+	cmd.Stderr = os.Stderr
+	if err := cmd.Run(); err != nil {
+		return err
+	}
+	denoSrc := filepath.Join(installDir, "bin", "deno")
+	if _, err := os.Stat(denoSrc); err == nil {
+		if err := exec.Command("install", "-m", "755", denoSrc, "/usr/local/bin/deno").Run(); err == nil {
+			return nil
+		}
+		dest := filepath.Join(home, "bin", "deno")
+		if err := os.MkdirAll(filepath.Dir(dest), 0755); err == nil {
+			if err := os.Rename(denoSrc, dest); err == nil {
+				return nil
+			}
+		}
+	}
+	return fmt.Errorf("failed to install deno")
+}
+
+// EnsureFormatter verifies that either Deno or npx Prettier is available so
+// generated TypeScript can be formatted. It is safe to call from tests.
+func EnsureFormatter() error {
+	if err := ensureDeno(); err == nil {
+		return nil
+	}
+	if _, err := exec.LookPath("npx"); err == nil {
+		return nil
+	}
+	return fmt.Errorf("deno or npx not found")
+}
+
+// Ensure provides a simple entry point for other packages to verify
+// the TypeScript toolchain is available.
+func Ensure() error { return EnsureFormatter() }
+
+// EnsureTSLanguageServer installs the TypeScript language server if missing.
+// The implementation tries npm or pnpm.
+func EnsureTSLanguageServer() error {
+	if _, err := exec.LookPath("typescript-language-server"); err == nil {
+		return nil
+	}
+	installers := []struct {
+		bin  string
+		args []string
+	}{
+		{"npm", []string{"install", "-g", "typescript", "typescript-language-server"}},
+		{"pnpm", []string{"add", "-g", "typescript", "typescript-language-server"}},
+	}
+	for _, inst := range installers {
+		if _, err := exec.LookPath(inst.bin); err == nil {
+			fmt.Println("🦕 Installing TS language server via", inst.bin, "...")
+			cmd := exec.Command(inst.bin, inst.args...)
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			_ = cmd.Run()
+			break
+		}
+	}
+	if _, err := exec.LookPath("typescript-language-server"); err == nil {
+		return nil
+	}
+	return fmt.Errorf("typescript-language-server not found")
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description mentions backing up and restoring files, but the code implements a major refactoring with new test infrastructure, helper functions, runtime helpers, and comprehensive test suites that aren't mentioned.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While backup and restore actions are present, the PR includes extensive new test files, helper modules, runtime functions, and significant compiler refactoring that the description doesn't acknowledge.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The description accurately mentions backup and restore operations, but significantly understates the scope by omitting the extensive new test infrastructure, helper modules, runtime functions, and compiler refactoring that constitute the majority of changes.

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

The description only mentions backing up newer implementation and restoring archived files, but the code includes extensive new test suites (SubsetPrograms, GoldenOutput, LeetCodeExamples, TPCHQueries, etc.), new helper modules (helpers.go, infer.go, runtime.go), comprehensive runtime helper functions, and significant compiler refactoring that aren't mentioned in the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
