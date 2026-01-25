# PR Annotation: 3212311330

## 📊 PR Metadata

- **PR ID:** 3212311330
- **PR Number:** #6474
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/mochilang/mochi/pull/6474

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 10
  - Test files: 0
  - Doc files: 4
  - Config files: 0
- **Lines:** +8708 / -1031 (total churn: 9739)
- **File types:** .go:10|.md:4

---

## 📝 PR Title

```
Restore archived Go compiler
```

## 📄 PR Description (Body)

```
## Summary
- backup the proof-of-concept Go backend to `archived/compiler/x/go`
- restore previous Go compiler from `archived/compiler/go`
- run `make test` to verify

## Testing
- `make test`

------
https://chatgpt.com/codex/tasks/task_e_686d0986462883209bc4b76cef48f8e0
```

---

## 📁 Files Changed

archived/compiler/x/go/README.md|archived/compiler/x/go/compiler.go|archived/compiler/x/go/compiler_test.go|compiler/x/go/ERRORS.md|compiler/x/go/README.md|compiler/x/go/TASKS.md|compiler/x/go/cmd/vm_roundtrip/main.go|compiler/x/go/compiler.go|compiler/x/go/compiler_test.go|compiler/x/go/helpers.go|compiler/x/go/infer.go|compiler/x/go/runtime.go|compiler/x/go/tools.go|compiler/x/go/usage.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,6 @@
+# Go Backend
+
+This directory contains a very small proof-of-concept compiler that
+translates a limited subset of Mochi programs into Go source code.
+Only basic `let` assignments, integer literals, list literals and
+`print` calls are currently supported.
---FILE---
@@ -0,0 +1,1245 @@
+//go:build slow
+
+package gocode
+
+import (
+	"bytes"
+	"fmt"
+	"strings"
+
+	"mochi/parser"
+)
+
+type funSig struct {
+	params []*parser.Param
+	ret    *parser.TypeRef
+}
+
+// Compiler translates a subset of Mochi to Go source code.
+type Compiler struct {
+	buf           bytes.Buffer
+	indent        int
+	needsAvg      bool
+	needsSum      bool
+	needsMin      bool
+	needsMax      bool
+	needsExists   bool
+	needsContains bool
+	needsReflect  bool
+	needsStrconv  bool
+	needsStrings  bool
+	structTypes   map[string]bool
+	funSigs       map[string]*funSig
+}
+
+// New creates a new Go compiler.
+func New() *Compiler {
+	return &Compiler{structTypes: make(map[string]bool), funSigs: make(map[string]*funSig)}
+}
+
+// Compile translates the given program to Go.
+func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
+	c.buf.Reset()
+	c.indent = 0
+	c.needsAvg = false
+	c.needsSum = false
+	c.needsMin = false
+	c.needsMax = false
+	c.needsExists = false
+	c.needsContains = false
+	c.needsReflect = false
+	c.needsStrconv = false
+	c.needsStrings = false
+	c.structTypes = make(map[string]bool)
+	c.funSigs = make(map[string]*funSig)
+
+	var types bytes.Buffer
+	var funcs bytes.Buffer
+	var body bytes.Buffer
+
+	for _, s := range prog.Statements {
+		if s.Type != nil {
+			c.structTypes[s.Type.Name] = true
+		} else if s.Fun != nil {
+			c.funSigs[s.Fun.Name] = &funSig{params: s.Fun.Params, ret: s.Fun.Return}
+		}
+	}
+
+	for _, s := range prog.Statements {
+		if s.Type != nil {
+			if err := c.compileTypeDecl(&types, s.Type); err != nil {
+				return nil, err
+			}
+			types.WriteByte('\n')
+		} else if s.Fun != nil {
+			if err := c.compileFunTo(&funcs, s.Fun); err != nil {
+				return nil, err
+			}
+			funcs.WriteByte('\n')
+		} else {
+			c.indent = 1
+			if err := c.compileStmtTo(&body, s); err != nil {
+				return nil, err
+			}
+			c.indent = 0
+		}
+	}
+
+	// write header and imports
+	c.writeln("//go:build ignore")
+	c.writeln("")
+	c.writeln("package main")
+	c.writeln("")
+	c.writeln("import (")
+	c.indent++
+	c.writeln("\"fmt\"")
+	if c.needsStrconv {
+		c.writeln("\"strconv\"")
+	}
+	if c.needsStrings {
+		c.writeln("\"strings\"")
+	}
+	if c.needsReflect {
+		c.writeln("\"reflect\"")
+	}
+	c.indent--
+	c.writeln(")")
+	c.writeln("")
+
+	c.buf.Write(types.Bytes())
+	if types.Len() > 0 {
+		c.writeln("")
+	}
+
+	if c.needsSum {
+		c.writeln("func sum(nums []int) int {")
+		c.indent++
+		c.writeln("var s int")
+		c.writeln("for _, n := range nums {")
+		c.indent++
+		c.writeln("s += n")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return s")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	if c.needsAvg {
+		c.writeln("func avg(nums []int) int {")
+		c.indent++
+		c.writeln("if len(nums) == 0 {")
+		c.indent++
+		c.writeln("return 0")
+		c.indent--
+		c.writeln("}")
+		c.writeln("var sum int")
+		c.writeln("for _, n := range nums {")
+		c.indent++
+		c.writeln("sum += n")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return sum / len(nums)")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	if c.needsMin {
+		c.writeln("func min(nums []int) int {")
+		c.indent++
+		c.writeln("if len(nums) == 0 {")
+		c.indent++
+		c.writeln("panic(\"empty slice\")")
+		c.indent--
+		c.writeln("}")
+		c.writeln("m := nums[0]")
+		c.writeln("for _, n := range nums[1:] {")
+		c.indent++
+		c.writeln("if n < m {")
+		c.indent++
+		c.writeln("m = n")
+		c.indent--
+		c.writeln("}")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return m")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	if c.needsMax {
+		c.writeln("func max(nums []int) int {")
+		c.indent++
+		c.writeln("if len(nums) == 0 {")
+		c.indent++
+		c.writeln("panic(\"empty slice\")")
+		c.indent--
+		c.writeln("}")
+		c.writeln("m := nums[0]")
+		c.writeln("for _, n := range nums[1:] {")
+		c.indent++
+		c.writeln("if n > m {")
+		c.indent++
+		c.writeln("m = n")
+		c.indent--
+		c.writeln("}")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return m")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	if c.needsExists {
+		c.needsReflect = true
+		c.writeln("func exists(v interface{}) bool {")
+		c.indent++
+		c.writeln("val := reflect.ValueOf(v)")
+		c.writeln("switch val.Kind() {")
+		c.indent++
+		c.writeln("case reflect.String, reflect.Slice, reflect.Array, reflect.Map:")
+		c.indent++
+		c.writeln("return val.Len() > 0")
+		c.indent--
+		c.writeln("case reflect.Struct:")
+		c.indent++
+		c.writeln("f := val.FieldByName(\"Items\")")
+		c.writeln("if f.IsValid() && (f.Kind() == reflect.Slice || f.Kind() == reflect.Array) {")
+		c.indent++
+		c.writeln("return f.Len() > 0")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return false")
+		c.indent--
+		c.writeln("default:")
+		c.indent++
+		c.writeln("return v != nil")
+		c.indent--
+		c.writeln("}")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	if c.needsContains {
+		c.needsReflect = true
+		c.writeln("func contains(coll interface{}, v interface{}) bool {")
+		c.indent++
+		c.writeln("val := reflect.ValueOf(coll)")
+		c.writeln("switch val.Kind() {")
+		c.indent++
+		c.writeln("case reflect.Slice, reflect.Array:")
+		c.indent++
+		c.writeln("for i := 0; i < val.Len(); i++ {")
+		c.indent++
+		c.writeln("if reflect.DeepEqual(val.Index(i).Interface(), v) {")
+		c.indent++
+		c.writeln("return true")
+		c.indent--
+		c.writeln("}")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return false")
+		c.indent--
+		c.writeln("case reflect.Map:")
+		c.indent++
+		c.writeln("if val.MapIndex(reflect.ValueOf(v)).IsValid() {")
+		c.indent++
+		c.writeln("return true")
+		c.indent--
+		c.writeln("}")
+		c.writeln("return false")
+		c.indent--
+		c.writeln("default:")
+		c.indent++
+		c.writeln("return false")
+		c.indent--
+		c.writeln("}")
+		c.indent--
+		c.writeln("}")
+		c.writeln("")
+	}
+
+	c.buf.Write(funcs.Bytes())
+	if funcs.Len() > 0 {
+		c.writeln("")
+	}
+
+	c.writeln("func main() {")
+	c.indent++
+	c.buf.Write(body.Bytes())
+	c.indent--
+	c.writeln("}")
+
+	return c.buf.Bytes(), nil
+}
+
+func (c *Compiler) compileStmt(s *parser.Statement) error {
+	return c.compileStmtTo(&c.buf, s)
+}
+
+func (c *Compiler) compileStmtTo(buf *bytes.Buffer, s *parser.Statement) error {
+	switch {
+	case s.Let != nil:
+		return c.compileLet(buf, s.Let)
+	case s.Var != nil:
+		return c.compileVar(buf, s.Var)
+	case s.Assign != nil:
+		return c.compileAssign(buf, s.Assign)
+	case s.Fun != nil:
+		if buf != &c.buf {
+			return c.compileNestedFun(buf, s.Fun)
+		}
+		return c.compileFun(s.Fun)
+	case s.Return != nil:
+		return c.compileReturn(buf, s.Return)
+	case s.If != nil:
+		return c.compileIf(buf, s.If)
+	case s.While != nil:
+		return c.compileWhile(buf, s.While)
+	case s.For != nil:
+		return c.compileFor(buf, s.For)
+	case s.Break != nil:
+		c.writeLine(buf, "break")
+		return nil
+	case s.Continue != nil:
+		c.writeLine(buf, "continue")
+		return nil
+	case s.Expr != nil:
+		expr, err := c.compileExpr(s.Expr.Expr)
+		if err != nil {
+			return err
+		}
+		c.writeLine(buf, expr)
+		return nil
+	default:
+		return fmt.Errorf("unsupported statement at line %d", s.Pos.Line)
+	}
+}
+
+func (c *Compiler) compileLet(buf *bytes.Buffer, l *parser.LetStmt) error {
+	if l.Value == nil {
+		if l.Type == nil {
+			return fmt.Errorf("let without value at line %d", l.Pos.Line)
+		}
+		typ, err := c.compileType(l.Type)
+		if err != nil {
+			return err
+		}
+		c.writeLine(buf, fmt.Sprintf("var %s %s", l.Name, typ))
+		return nil
+	}
+	val, err := c.compileExpr(l.Value)
+	if err != nil {
+		return err
+	}
+	typName := ""
+	ptr := false
+	if l.Type != nil {
+		typName, err = c.compileType(l.Type)
+		if err != nil {
+			return err
+		}
+		if c.structTypes[typName] {
+			ptr = true
+		}
+	} else if isStructLiteralExpr(l.Value) {
+		typName = structNameFromExpr(l.Value)
+		if typName != "" {
+			ptr = true
+		}
+	}
+	if ptr && !strings.HasPrefix(val, "&") {
+		val = "&" + val
+	}
+	if l.Type != nil {
+		typ := typName
+		if ptr {
+			typ = "*" + typ
+		}
+		c.writeLine(buf, fmt.Sprintf("var %s %s = %s", l.Name, typ, val))
+	} else {
+		c.writeLine(buf, fmt.Sprintf("%s := %s", l.Name, val))
+	}
+	return nil
+}
+
+func (c *Compiler) compileVar(buf *bytes.Buffer, v *parser.VarStmt) error {
+	if v.Value == nil {
+		if v.Type == nil {
+			return fmt.Errorf("var without value at line %d", v.Pos.Line)
+		}
+		typ, err := c.compileType(v.Type)
+		if err != nil {
+			return err
+		}
+		c.writeLine(buf, fmt.Sprintf("var %s %s", v.Name, typ))
+		return nil
+	}
+	val, err := c.compileExpr(v.Value)
+	if err != nil {
+		return err
+	}
+	typName := ""
+	ptr := false
+	if v.Type != nil {
+		typName, err = c.compileType(v.Type)
+		if err != nil {
+			return err
+		}
+		if c.structTypes[typName] {
+			ptr = true
+		}
+	} else if isStructLiteralExpr(v.Value) {
+		typName = structNameFromExpr(v.Value)
+		if typName != "" {
+			ptr = true
+		}
+	}
+	if ptr && !strings.HasPrefix(val, "&") {
+		val = "&" + val
+	}
+	if v.Type != nil {
+		typ := typName
+		if ptr {
+			typ = "*" + typ
+		}
+		c.writeLine(buf, fmt.Sprintf("var %s %s = %s", v.Name, typ, val))
+	} else {
+		c.writeLine(buf, fmt.Sprintf("%s := %s", v.Name, val))
+	}
+	return nil
+}
+
+func (c *Compiler) compileAssign(buf *bytes.Buffer, a *parser.AssignStmt) error {
+	target := a.Name
+	for idxNum, idx := range a.Index {
+		if idx.Colon != nil {
+			start, err := c.compileExpr(idx.Start)
+			if err != nil {
+				return err
+			}
+			end, err := c.compileExpr(idx.End)
+			if err != nil {
+				return err
+			}
+			target = fmt.Sprintf("%s[%s:%s]", target, start, end)
+		} else {
+			idxStr, err := c.compileExpr(idx.Start)
+			if err != nil {
+				return err
+			}
+			if idxNum < len(a.Index)-1 && !isIntLiteral(idx.Start) {
+				target = fmt.Sprintf("%s[%s].(map[interface{}]interface{})", target, idxStr)
+			} else {
+				target = fmt.Sprintf("%s[%s]", target, idxStr)
+			}
+		}
+	}
+	for _, f := range a.Field {
+		target += "." + strings.Title(f.Name)
+	}
+	val, err := c.compileExpr(a.Value)
+	if err != nil {
+		return err
+	}
+	c.writeLine(buf, fmt.Sprintf("%s = %s", target, val))
+	return nil
+}
+
+func (c *Compiler) compileFun(f *parser.FunStmt) error {
+	return c.compileFunTo(&c.buf, f)
+}
+
+func (c *Compiler) compileNestedFun(buf *bytes.Buffer, f *parser.FunStmt) error {
+	lit, err := c.compileFunExpr(&parser.FunExpr{Params: f.Params, Return: f.Return, BlockBody: f.Body})
+	if err != nil {
+		return err
+	}
+	c.writeLine(buf, fmt.Sprintf("%s := %s", f.Name, lit))
+	return nil
+}
+
+func (c *Compiler) compileFunTo(buf *bytes.Buffer, f *parser.FunStmt) error {
+	var params []string
+	for _, p := range f.Params {
+		typ, err := c.compileType(p.Type)
+		if err != nil {
+			return err
+		}
+		if c.structTypes[typ] {
+			typ = "*" + typ
+		}
+		params = append(params, fmt.Sprintf("%s %s", p.Name, typ))
+	}
+	ret := ""
+	if f.Return != nil {
+		t, err := c.compileType(f.Return)
+		if err != nil {
+			return err
+		}
+		if c.structTypes[t] {
+			t = "*" + t
+		}
+		ret = " " + t
+	}
+	c.writeto(buf, fmt.Sprintf("func %s(%s)%s {", f.Name, strings.Join(params, ", "), ret))
+	c.indent++
+	for _, st := range f.Body {
+		if err := c.compileStmtTo(buf, st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	c.writeto(buf, "}")
+	return nil
+}
+
+func (c *Compiler) compileTypeDecl(buf *bytes.Buffer, d *parser.TypeDecl) error {
+	c.writeto(buf, fmt.Sprintf("type %s struct {", d.Name))
+	c.indent++
+	for _, m := range d.Members {
+		if m.Field == nil {
+			continue
+		}
+		typ, err := c.compileType(m.Field.Type)
+		if err != nil {
+			return err
+		}
+		c.writeto(buf, fmt.Sprintf("%s %s", strings.Title(m.Field.Name), typ))
+	}
+	c.indent--
+	c.writeto(buf, "}")
+	return nil
+}
+
+func (c *Compiler) compileReturn(buf *bytes.Buffer, r *parser.ReturnStmt) error {
+	if r.Value != nil {
+		val, err := c.compileExpr(r.Value)
+		if err != nil {
+			return err
+		}
+		c.writeLine(buf, fmt.Sprintf("return %s", val))
+	} else {
+		c.writeLine(buf, "return")
+	}
+	return nil
+}
+
+func (c *Compiler) compileIf(buf *bytes.Buffer, i *parser.IfStmt) error {
+	cond, err := c.compileExpr(i.Cond)
+	if err != nil {
+		return err
+	}
+	c.writeLine(buf, fmt.Sprintf("if %s {", cond))
+	c.indent++
+	for _, st := range i.Then {
+		if err := c.compileStmtTo(buf, st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	if i.ElseIf != nil {
+		c.writeLine(buf, "} else {")
+		c.indent++
+		if err := c.compileIf(buf, i.ElseIf); err != nil {
+			return err
+		}
+		c.indent--
+		c.writeLine(buf, "}")
+	} else if len(i.Else) > 0 {
+		c.writeLine(buf, "} else {")
+		c.indent++
+		for _, st := range i.Else {
+			if err := c.compileStmtTo(buf, st); err != nil {
+				return err
+			}
+		}
+		c.indent--
+		c.writeLine(buf, "}")
+	} else {
+		c.writeLine(buf, "}")
+	}
+	return nil
+}
+
+func (c *Compiler) compileWhile(buf *bytes.Buffer, w *parser.WhileStmt) error {
+	cond, err := c.compileExpr(w.Cond)
+	if err != nil {
+		return err
+	}
+	c.writeLine(buf, fmt.Sprintf("for %s {", cond))
+	c.indent++
+	for _, st := range w.Body {
+		if err := c.compileStmtTo(buf, st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	c.writeLine(buf, "}")
+	return nil
+}
+
+func (c *Compiler) compileFor(buf *bytes.Buffer, fr *parser.ForStmt) error {
+	if fr.RangeEnd != nil {
+		start, err := c.compileExpr(fr.Source)
+		if err != nil {
+			return err
+		}
+		end, err := c.compileExpr(fr.RangeEnd)
+		if err != nil {
+			return err
+		}
+		c.writeLine(buf, fmt.Sprintf("for %s := %s; %s < %s; %s++ {", fr.Name, start, fr.Name, end, fr.Name))
+		c.indent++
+		for _, st := range fr.Body {
+			if err := c.compileStmtTo(buf, st); err != nil {
+				return err
+			}
+		}
+		c.indent--
+		c.writeLine(buf, "}")
+		return nil
+	}
+	src, err := c.compileExpr(fr.Source)
+	if err != nil {
+		return err
+	}
+	c.writeLine(buf, fmt.Sprintf("for _, %s := range %s {", fr.Name, src))
+	c.indent++
+	for _, st := range fr.Body {
+		if err := c.compileStmtTo(buf, st); err != nil {
+			return err
+		}
+	}
+	c.indent--
+	c.writeLine(buf, "}")
+	return nil
+}
+
+func (c *Compiler) compileExpr(e *parser.Expr) (string, error) {
+	if e == nil || e.Binary == nil {
+		return "", fmt.Errorf("empty expr")
+	}
+	return c.compileBinary(e.Binary)
+}
+
+func (c *Compiler) compileBinary(b *parser.BinaryExpr) (string, error) {
+	left, err := c.compileUnary(b.Left)
+	if err != nil {
+		return "", err
+	}
+	res := left
+	for _, op := range b.Right {
+		r, err := c.compilePostfix(op.Right)
+		if err != nil {
+			return "", err
+		}
+		if op.Op == "in" {
+			c.needsContains = true
+			c.needsReflect = true
+			res = fmt.Sprintf("contains(%s, %s)", r, res)
+		} else {
+			res = fmt.Sprintf("%s %s %s", res, op.Op, r)
+		}
+	}
+	return res, nil
+}
+
+func (c *Compiler) compileUnary(u *parser.Unary) (string, error) {
+	val, err := c.compilePostfix(u.Value)
+	if err != nil {
+		return "", err
+	}
+	for i := len(u.Ops) - 1; i >= 0; i-- {
+		val = u.Ops[i] + val
+	}
+	return val, nil
+}
+
+func (c *Compiler) compilePostfix(p *parser.PostfixExpr) (string, error) {
+	val, err := c.compilePrimary(p.Target)
+	if err != nil {
+		return "", err
+	}
+	curr := p.Target
+	for i, op := range p.Ops {
+		switch {
+		case op.Index != nil:
+			if op.Index.Colon != nil {
+				start, err := c.compileExpr(op.Index.Start)
+				if err != nil {
+					return "", err
+				}
+				end, err := c.compileExpr(op.Index.End)
+				if err != nil {
+					return "", err
+				}
+				if strings.HasPrefix(val, "\"") {
+					val = fmt.Sprintf("string([]rune(%s)[%s:%s])", val, start, end)
+				} else {
+					val = fmt.Sprintf("%s[%s:%s]", val, start, end)
+				}
+			} else {
+				idxStr, err := c.compileExpr(op.Index.Start)
+				if err != nil {
+					return "", err
+				}
+				if i < len(p.Ops)-1 && p.Ops[i+1].Index != nil && !isIntLiteral(op.Index.Start) {
+					if strings.HasPrefix(val, "\"") {
+						val = fmt.Sprintf("string([]rune(%s)[%s])", val, idxStr)
+					} else {
+						val = fmt.Sprintf("%s[%s].(map[interface{}]interface{})", val, idxStr)
+					}
+				} else {
+					if strings.HasPrefix(val, "\"") {
+						val = fmt.Sprintf("string([]rune(%s)[%s])", val, idxStr)
+					} else {
+						val = fmt.Sprintf("%s[%s]", val, idxStr)
+					}
+				}
+			}
+			curr = nil
+		case op.Call != nil:
+			args := make([]string, len(op.Call.Args))
+			for i, a := range op.Call.Args {
+				s, err := c.compileExpr(a)
+				if err != nil {
+					return "", err
+				}
+				args[i] = s
+			}
+			switch val {
+			case "len", "count":
+				if len(args) != 1 {
+					return "", fmt.Errorf("%s expects 1 arg", val)
+				}
+				val = fmt.Sprintf("len(%s)", args[0])
+			case "append":
+				if len(args) != 2 {
+					return "", fmt.Errorf("append expects 2 args")
+				}
+				val = fmt.Sprintf("append(%s, %s)", args[0], args[1])
+			case "avg":
+				c.needsAvg = true
+				val = fmt.Sprintf("avg(%s)", join(args, ", "))
+			case "sum":
+				c.needsSum = true
+				val = fmt.Sprintf("sum(%s)", join(args, ", "))
+			case "min":
+				c.needsMin = true
+				val = fmt.Sprintf("min(%s)", join(args, ", "))
+			case "max":
+				c.needsMax = true
+				val = fmt.Sprintf("max(%s)", join(args, ", "))
+			case "substring":
+				if len(args) != 3 {
+					return "", fmt.Errorf("substring expects 3 args")
+				}
+				val = fmt.Sprintf("string([]rune(%s)[%s:%s])", args[0], args[1], args[2])
+			case "str":
+				if len(args) != 1 {
+					return "", fmt.Errorf("str expects 1 arg")
+				}
+				c.needsStrconv = true
+				val = fmt.Sprintf("strconv.Itoa(%s)", args[0])
+			case "contains":
+				if len(args) != 2 {
+					return "", fmt.Errorf("contains expects 2 args")
+				}
+				c.needsContains = true
+				val = fmt.Sprintf("contains(%s, %s)", args[0], args[1])
+			case "exists":
+				if len(args) != 1 {
+					return "", fmt.Errorf("exists expects 1 arg")
+				}
+				c.needsExists = true
+				val = fmt.Sprintf("exists(%s)", args[0])
+			default:
+				if (strings.HasSuffix(val, ".contains") || strings.HasSuffix(val, ".Contains")) && len(args) == 1 {
+					c.needsStrings = true
+					base := strings.TrimSuffix(strings.TrimSuffix(val, ".contains"), ".Contains")
+					val = fmt.Sprintf("strings.Contains(%s, %s)", base, args[0])
+				} else if sig, ok := c.funSigs[val]; ok && len(args) < len(sig.params) {
+					expr, err := c.partialFunc(val, sig, args)
+					if err != nil {
+						return "", err
+					}
+					val = expr
+				} else {
+					val = fmt.Sprintf("%s(%s)", val, join(args, ", "))
+				}
+			}
+			curr = nil
+		case op.Cast != nil:
+			typ, err := c.compileType(op.Cast.Type)
+			if err != nil {
+				return "", err
+			}
+			if c.structTypes[typ] && curr != nil && curr.Map != nil {
+				sv, err := c.mapToStructLiteral(curr.Map, typ)
+				if err != nil {
+					return "", err
+				}
+				val = sv
+			} else if typ == "int" && strings.HasPrefix(val, "\"") {
+				c.needsStrconv = true
+				val = fmt.Sprintf("func() int { v, _ := strconv.Atoi(%s); return v }()", val)
+			} else {
+				val = fmt.Sprintf("(%s)(%s)", typ, val)
+			}
+			curr = nil
+		case op.Field != nil:
+			val = fmt.Sprintf("%s.%s", val, strings.Title(op.Field.Name))
+			curr = nil
+		default:
+			return "", fmt.Errorf("postfix operations not supported")
+		}
+	}
+	return val, nil
+}
+
+func (c *Compiler) compilePrimary(p *parser.Primary) (string, error) {
+	switch {
+	case p.Lit != nil:
+		return c.compileLiteral(p.Lit), nil
+	case p.Selector != nil:
+		name := p.Selector.Root
+		for _, t := range p.Selector.Tail {
+			name += "." + strings.Title(t)
+		}
+		return name, nil
+	case p.List != nil:
+		elems := make([]string, len(p.List.Elems))
+		for i, e := range p.List.Elems {
+			s, err := c.compileExpr(e)
+			if err != nil {
+				return "", err
+			}
+			elems[i] = s
+		}
+		typ := "[]int"
+		if len(p.List.Elems) > 0 && isListLiteral(p.List.Elems[0]) {
+			typ = "[][]int"
+		}
+		return typ + "{" + join(elems, ", ") + "}", nil
+	case p.Call != nil:
+		return c.compileCall(p.Call)
+	case p.Group != nil:
+		s, err := c.compileExpr(p.Group)
+		if err != nil {
+			return "", err
+		}
+		return fmt.Sprintf("(%s)", s), nil
+	case p.Map != nil:
+		return c.compileMapLiteral(p.Map)
+	case p.Struct != nil:
+		return c.compileStructLiteral(p.Struct)
+	case p.FunExpr != nil:
+		return c.compileFunExpr(p.FunExpr)
+	case p.If != nil:
+		return c.compileIfExpr(p.If)
+	default:
+		return "", fmt.Errorf("unsupported expression at line %d", p.Pos.Line)
+	}
+}
+
+func (c *Compiler) compileCall(call *parser.CallExpr) (string, error) {
+	if call.Func == "exists" && len(call.Args) == 1 {
+		if call.Args[0] != nil && call.Args[0].Binary != nil && call.Args[0].Binary.Left != nil && call.Args[0].Binary.Left.Value != nil && call.Args[0].Binary.Left.Value.Target != nil && call.Args[0].Binary.Left.Value.Target.Query != nil {
+			return c.compileExistsQuery(call.Args[0].Binary.Left.Value.Target.Query)
+		}
+	}
+	args := make([]string, len(call.Args))
+	for i, a := range call.Args {
+		s, err := c.compileExpr(a)
+		if err != nil {
+			return "", err
+		}
+		args[i] = s
+	}
+	argStr := join(args, ", ")
+	switch call.Func {
+	case "print":
+		return fmt.Sprintf("fmt.Println(%s)", argStr), nil
+	case "append":
+		if len(args) != 2 {
+			return "", fmt.Errorf("append expects 2 args")
+		}
+		return fmt.Sprintf("append(%s, %s)", args[0], args[1]), nil
+	case "avg":
+		c.needsAvg = true
+		return fmt.Sprintf("avg(%s)", argStr), nil
+	case "count":
+		if len(args) != 1 {
+			return "", fmt.Errorf("count expects 1 arg")
+		}
+		return fmt.Sprintf("len(%s)", args[0]), nil
+	case "sum":
+		c.needsSum = true
+		return fmt.Sprintf("sum(%s)", argStr), nil
+	case "min":
+		c.needsMin = true
+		return fmt.Sprintf("min(%s)", argStr), nil
+	case "max":
+		c.needsMax = true
+		return fmt.Sprintf("max(%s)", argStr), nil
+	case "substring":
+		if len(args) != 3 {
+			return "", fmt.Errorf("substring expects 3 args")
+		}
+		return fmt.Sprintf("string([]rune(%s)[%s:%s])", args[0], args[1], args[2]), nil
+	case "str":
+		if len(args) != 1 {
+			return "", fmt.Errorf("str expects 1 arg")
+		}
+		c.needsStrconv = true
+		return fmt.Sprintf("strconv.Itoa(%s)", args[0]), nil
+	case "exists":
+		if len(args) != 1 {
+			return "", fmt.Errorf("exists expects 1 arg")
+		}
+		c.needsExists = true
+		return fmt.Sprintf("exists(%s)", args[0]), nil
+	default:
+		if sig, ok := c.funSigs[call.Func]; ok && len(args) < len(sig.params) {
+			return c.partialFunc(call.Func, sig, args)
+		}
+		return fmt.Sprintf("%s(%s)", call.Func, argStr), nil
+	}
+}
+
+func (c *Compiler) compileMapLiteral(m *parser.MapLiteral) (string, error) {
+	elems := make([]string, len(m.Items))
+	for i, it := range m.Items {
+		k, err := c.compileExpr(it.Key)
+		if err != nil {
+			return "", err
+		}
+		v, err := c.compileExpr(it.Value)
+		if err != nil {
+			return "", err
+		}
+		elems[i] = fmt.Sprintf("%s: %s", k, v)
+	}
+	return "map[interface{}]interface{}{" + join(elems, ", ") + "}", nil
+}
+
+func (c *Compiler) compileStructLiteral(s *parser.StructLiteral) (string, error) {
+	fields := make([]string, len(s.Fields))
+	for i, f := range s.Fields {
+		val, err := c.compileExpr(f.Value)
+		if err != nil {
+			return "", err
+		}
+		fields[i] = fmt.Sprintf("%s: %s", strings.Title(f.Name), val)
+	}
+	return fmt.Sprintf("%s{%s}", s.Name, join(fields, ", ")), nil
+}
+
+func (c *Compiler) mapToStructLiteral(m *parser.MapLiteral, typ string) (string, error) {
+	fields := make([]string, len(m.Items))
+	for i, it := range m.Items {
+		if it.Key == nil || it.Key.Binary == nil || it.Key.Binary.Left == nil || it.Key.Binary.Left.Value == nil || it.Key.Binary.Left.Value.Target == nil || it.Key.Binary.Left.Value.Target.Lit == nil || it.Key.Binary.Left.Value.Target.Lit.Str == nil {
+			return "", fmt.Errorf("unsupported struct field key")
+		}
+		name := strings.Title(*it.Key.Binary.Left.Value.Target.Lit.Str)
+		val, err := c.compileExpr(it.Value)
+		if err != nil {
+			return "", err
+		}
+		fields[i] = fmt.Sprintf("%s: %s", name, val)
+	}
+	return fmt.Sprintf("%s{%s}", typ, join(fields, ", ")), nil
+}
+
+func (c *Compiler) compileFunExpr(f *parser.FunExpr) (string, error) {
+	params := make([]string, len(f.Params))
+	for i, p := range f.Params {
+		t, err := c.compileType(p.Type)
+		if err != nil {
+			return "", err
+		}
+		if c.structTypes[t] {
+			t = "*" + t
+		}
+		params[i] = fmt.Sprintf("%s %s", p.Name, t)
+	}
+	ret := ""
+	if f.Return != nil {
+		t, err := c.compileType(f.Return)
+		if err != nil {
+			return "", err
+		}
+		if c.structTypes[t] {
+			t = "*" + t
+		}
+		ret = " " + t
+	}
+	var buf bytes.Buffer
+	buf.WriteString("func(" + strings.Join(params, ", ") + ")" + ret + " {")
+	buf.WriteByte('\n')
+	c.indent++
+	if f.ExprBody != nil {
+		expr, err := c.compileExpr(f.ExprBody)
+		if err != nil {
+			return "", err
+		}
+		c.writeLine(&buf, "return "+expr)
+	} else {
+		for _, st := range f.BlockBody {
+			if err := c.compileStmtTo(&buf, st); err != nil {
+				return "", err
+			}
+		}
+	}
+	c.indent--
+	c.writeto(&buf, "}")
+	return strings.TrimSuffix(buf.String(), "\n"), nil
+}
+
+func (c *Compiler) partialFunc(name string, sig *funSig, args []string) (string, error) {
+	remain := sig.params[len(args):]
+	params := make([]string, len(remain))
+	for i, p := range remain {
+		typ, err := c.compileType(p.Type)
+		if err != nil {
+			return "", err
+		}
+		if c.structTypes[typ] {
+			typ = "*" + typ
+		}
+		params[i] = fmt.Sprintf("%s %s", p.Name, typ)
+	}
+	callArgs := append(append([]string{}, args...), paramNames(remain)...)
+	ret := ""
+	if sig.ret != nil {
+		t, err := c.compileType(sig.ret)
+		if err != nil {
+			return "", err
+		}
+		if c.structTypes[t] {
+			t = "*" + t
+		}
+		ret = " " + t
+	}
+	return fmt.Sprintf("func(%s)%s { return %s(%s) }", strings.Join(params, ", "), ret, name, strings.Join(callArgs, ", ")), nil
+}
+
+func paramNames(ps []*parser.Param) []string {
+	out := make([]string, len(ps))
+	for i, p := range ps {
+		out[i] = p.Name
+	}
+	return out
+}
+
+func (c *Compiler) compileIfExpr(i *parser.IfExpr) (string, error) {
+	cond, err := c.compileExpr(i.Cond)
+	if err != nil {
+		return "", err
+	}
+	thenVal, err := c.compileExpr(i.Then)
+	if err != nil {
+		return "", err
+	}
+	elseVal := "nil"
+	if i.ElseIf != nil {
+		elseVal, err = c.compileIfExpr(i.ElseIf)
+		if err != nil {
+			return "", err
+		}
+	} else if i.Else != nil {
+		elseVal, err = c.compileExpr(i.Else)
+		if err != nil {
+			return "", err
+		}
+	}
+	return fmt.Sprintf("func() interface{} { if %s { return %s } else { return %s } }()", cond, thenVal, elseVal), nil
+}
+
+func (c *Compiler) compileLiteral(l *parser.Literal) string {
+	switch {
+	case l.Int != nil:
+		return fmt.Sprintf("%d", *l.Int)
+	case l.Str != nil:
+		return fmt.Sprintf("%q", *l.Str)
+	case l.Float != nil:
+		return fmt.Sprintf("%g", *l.Float)
+	case l.Bool != nil:
+		return fmt.Sprintf("%t", bool(*l.Bool))
+	default:
+		return "nil"
+	}
+}
+
+func (c *Compiler) writeln(s string) {
+	for i := 0; i < c.indent; i++ {
+		c.buf.WriteString("    ")
+	}
+	c.buf.WriteString(s)
+	c.buf.WriteByte('\n')
+}
+
+func (c *Compiler) writeto(buf *bytes.Buffer, s string) {
+	for i := 0; i < c.indent; i++ {
+		buf.WriteString("    ")
+	}
+	buf.WriteString(s)
+	buf.WriteByte('\n')
+}
+
+func (c *Compiler) writeLine(buf *bytes.Buffer, s string) {
+	for i := 0; i < c.indent; i++ {
+		buf.WriteString("    ")
+	}
+	buf.WriteString(s)
+	buf.WriteByte('\n')
+}
+
+func (c *Compiler) compileType(t *parser.TypeRef) (string, error) {
+	if t == nil {
+		return "", fmt.Errorf("unsupported type")
+	}
+	if t.Simple != nil {
+		return *t.Simple, nil
+	}
+	if t.Fun != nil {
+		params := make([]string, len(t.Fun.Params))
+		for i, p := range t.Fun.Params {
+			s, err := c.compileType(p)
+			if err != nil {
+				return "", err
+			}
+			params[i] = s
+		}
+		ret := ""
+		if t.Fun.Return != nil {
+			r, err := c.compileType(t.Fun.Return)
+			if err != nil {
+				return "", err
+			}
+			ret = " " + r
+		}
+		return fmt.Sprintf("func(%s)%s", strings.Join(params, ", "), ret), nil
+	}
+	if t.Struct != nil {
+		fields := make([]string, len(t.Struct.Fields))
+		for i, f := range t.Struct.Fields {
+			typ, err := c.compileType(f.Type)
+			if err != nil {
+				return "", err
+			}
+			fields[i] = fmt.Sprintf("%s %s", strings.Title(f.Name), typ)
+		}
+		return fmt.Sprintf("struct{ %s }", strings.Join(fields, "; ")), nil
+	}
+	return "", fmt.Errorf("unsupported type")
+}
+
+func (c *Compiler) compileExistsQuery(q *parser.QueryExpr) (string, error) {
+	if len(q.Froms) > 0 || len(q.Joins) > 0 || q.Group != nil || q.Sort != nil || q.Skip != nil || q.Take != nil || q.Distinct {
+		return "", fmt.Errorf("unsupported query")
+	}
+	src, err := c.compileExpr(q.Source)
+	if err != nil {
+		return "", err
+	}
+	var cond string
+	if q.Where != nil {
+		cond, err = c.compileExpr(q.Where)
+		if err != nil {
+			return "", err
+		}
+	}
+	var buf bytes.Buffer
+	buf.WriteString("func() bool {\n")
+	c.indent++
+	c.writeto(&buf, fmt.Sprintf("for _, %s := range %s {", q.Var, src))
+	c.indent++
+	if cond != "" {
+		c.writeto(&buf, fmt.Sprintf("if %s {", cond))
+		c.indent++
+	}
+	c.writeto(&buf, "return true")
+	if cond != "" {
+		c.indent--
+		c.writeto(&buf, "}")
+	}
+	c.indent--
+	c.writeto(&buf, "}")
+	c.writeto(&buf, "return false")
+	c.indent--
+	c.writeto(&buf, "}()")
+	return strings.TrimSuffix(buf.String(), "\n"), nil
+}
+
+func isListLiteral(e *parser.Expr) bool {
+	if e == nil || e.Binary == nil || e.Binary.Left == nil || e.Binary.Left.Value == nil {
+		return false
+	}
+	if e.Binary.Left.Value.Target != nil && e.Binary.Left.Value.Target.List != nil {
+		return true
+	}
+	return false
+}
+
+func join(parts []string, sep string) string {
+	if len(parts) == 0 {
+		return ""
+	}
+	out := parts[0]
+	for _, p := range parts[1:] {
+		out += sep + p
+	}
+	return out
+}
+
+func isIntLiteral(e *parser.Expr) bool {
+	if e == nil || e.Binary == nil || e.Binary.Left == nil || e.Binary.Left.Value == nil {
+		return false
+	}
+	tgt := e.Binary.Left.Value.Target
+	if tgt != nil && tgt.Lit != nil && tgt.Lit.Int != nil {
+		return true
+	}
+	return false
+}
+
+func isStructLiteralExpr(e *parser.Expr) bool {
+	if e == nil || e.Binary == nil || e.Binary.Left == nil || e.Binary.Left.Value == nil {
+		return false
+	}
+	tgt := e.Binary.Left.Value.Target
+	if tgt != nil && tgt.Struct != nil {
+		return true
+	}
+	if e.Binary.Left.Value.Ops != nil && len(e.Binary.Left.Value.Ops) > 0 {
+		op := e.Binary.Left.Value.Ops[len(e.Binary.Left.Value.Ops)-1]
+		if op.Cast != nil && op.Cast.Type != nil && op.Cast.Type.Simple != nil {
+			return true
+		}
+	}
+	return false
+}
+
+func structNameFromExpr(e *parser.Expr) string {
+	if e == nil || e.Binary == nil || e.Binary.Left == nil || e.Binary.Left.Value == nil {
+		return ""
+	}
+	tgt := e.Binary.Left.Value.Target
+	if tgt != nil && tgt.Struct != nil {
+		return tgt.Struct.Name
+	}
+	if e.Binary.Left.Value.Ops != nil && len(e.Binary.Left.Value.Ops) > 0 {
+		op := e.Binary.Left.Value.Ops[len(e.Binary.Left.Value.Ops)-1]
+		if op.Cast != nil && op.Cast.Type != nil && op.Cast.Type.Simple != nil {
+			return *op.Cast.Type.Simple
+		}
+	}
+	return ""
+}
---FILE---
@@ -0,0 +1,114 @@
+//go:build slow
+
+package gocode_test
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
+	gocode "mochi/compiler/x/go"
+	"mochi/parser"
+)
+
+// TestCompilePrograms compiles each Mochi file under tests/vm/valid
+// and attempts to run the resulting Go program. Generated code and
+// output are written to tests/machine/x/go.
+func TestCompilePrograms(t *testing.T) {
+	root := findRepoRoot(t)
+	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
+	files, err := filepath.Glob(pattern)
+	if err != nil {
+		t.Fatalf("glob error: %v", err)
+	}
+	outDir := filepath.Join(root, "tests", "machine", "x", "go")
+	os.MkdirAll(outDir, 0755)
+	for _, src := range files {
+		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
+		t.Run(name, func(t *testing.T) {
+			compileAndRun(t, src, outDir, name)
+		})
+	}
+}
+
+func compileAndRun(t *testing.T, src, outDir, name string) {
+	data, err := os.ReadFile(src)
+	if err != nil {
+		t.Fatalf("read error: %v", err)
+	}
+	errPath := filepath.Join(outDir, name+".error")
+	os.Remove(errPath)
+	prog, err := parser.ParseString(string(data))
+	if err != nil {
+		writeError(t, outDir, name, string(data), err)
+		return
+	}
+	code, err := gocode.New().Compile(prog)
+	if err != nil {
+		writeError(t, outDir, name, string(data), err)
+		return
+	}
+	codePath := filepath.Join(outDir, name+".go")
+	os.WriteFile(codePath, code, 0644)
+	cmd := exec.Command("go", "run", codePath)
+	var buf bytes.Buffer
+	cmd.Stdout = &buf
+	cmd.Stderr = &buf
+	if err := cmd.Run(); err != nil {
+		writeError(t, outDir, name, string(data), fmt.Errorf("run: %v\n%s", err, buf.String()))
+		return
+	}
+	outPath := filepath.Join(outDir, name+".out")
+	os.WriteFile(outPath, buf.Bytes(), 0644)
+	os.Remove(errPath)
+}
+
+func writeError(t *testing.T, dir, name, src string, err error) {
+	lines := strings.Split(src, "\n")
+	msg := err.Error()
+	ln := 0
+	// try to extract line number from error message
+	if idx := strings.Index(msg, "line "); idx != -1 {
+		fmt.Sscanf(msg[idx:], "line %d", &ln)
+	}
+	var ctx string
+	if ln > 0 {
+		start := ln - 2
+		if start < 0 {
+			start = 0
+		}
+		end := ln + 1
+		if end > len(lines) {
+			end = len(lines)
+		}
+		for i := start; i < end; i++ {
+			ctx += lines[i] + "\n"
+		}
+	}
+	errPath := filepath.Join(dir, name+".error")
+	os.WriteFile(errPath, []byte(msg+"\n"+ctx), 0644)
+}
+
+// findRepoRoot walks up directories until go.mod is found.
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
---FILE---
@@ -0,0 +1,526 @@
+# Go roundtrip VM test failures
+
+## tests/vm/valid/avg_builtin.mochi
+
+```
+type roundtrip error: error[T003]: unknown function: float64
+  --> :7:15
+
+help:
+  Ensure the function is defined before it's called.
+```
+
+## tests/vm/valid/cast_string_to_int.mochi
+
+```
+go2mochi error: tests/vm/valid/cast_string_to_int.go.out:17: unsupported statement *ast.TypeSwitchStmt
+>>> 16:    var out T
+17:>>> switch any(out).(type) {
+18:    case int:
+19:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/cast_struct.mochi
+
+```
+go2mochi error: tests/vm/valid/cast_struct.go.out:23: unsupported statement *ast.TypeSwitchStmt
+>>> 22:    var out T
+23:>>> switch any(out).(type) {
+24:    case int:
+25:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/closure.mochi
+
+```
+parse roundtrip error: parse error: 1:28: unexpected token "(" (expected "{" Statement* "}")
+```
+
+## tests/vm/valid/cross_join.mochi
+
+```
+go2mochi error: tests/vm/valid/cross_join.go.out:8: unsupported declaration
+>>> 7:    func main() {
+8:>>> type CustomersItem struct {
+9:    Id   int    `json:"id"`
+10:    Name string `json:"name"`
+```
+
+## tests/vm/valid/cross_join_filter.mochi
+
+```
+parse roundtrip error: parse error: 4:41: unexpected token ">" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/cross_join_triple.mochi
+
+```
+parse roundtrip error: parse error: 6:42: unexpected token ">" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/dataset_sort_take_limit.mochi
+
+```
+go2mochi error: tests/vm/valid/dataset_sort_take_limit.go.out:65: unsupported statement *ast.TypeSwitchStmt
+>>> 64:    var out T
+65:>>> switch any(out).(type) {
+66:    case int:
+67:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/dataset_where_filter.mochi
+
+```
+go2mochi error: tests/vm/valid/dataset_where_filter.go.out:8: unsupported declaration
+>>> 7:    func main() {
+8:>>> type PeopleItem struct {
+9:    Name string `json:"name"`
+10:    Age  int    `json:"age"`
+```
+
+## tests/vm/valid/exists_builtin.mochi
+
+```
+parse roundtrip error: parse error: 2:34: unexpected token "{" (expected "=>" Expr)
+```
+
+## tests/vm/valid/fun_expr_in_let.mochi
+
+```
+parse roundtrip error: parse error: 1:32: unexpected token "{" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/group_by.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by.go.out:90: unsupported statement *ast.TypeSwitchStmt
+>>> 89:    } else {
+90:>>> switch s := v.(type) {
+91:    case []any:
+92:    items = s
+```
+
+## tests/vm/valid/group_by_conditional_sum.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_conditional_sum.go.out:120: unsupported statement *ast.TypeSwitchStmt
+>>> 119:    var out T
+120:>>> switch any(out).(type) {
+121:    case int:
+122:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/group_by_having.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_having.go.out:10: unsupported declaration
+>>> 9:    func main() {
+10:>>> type PeopleItem struct {
+11:    Name string `json:"name"`
+12:    City string `json:"city"`
+```
+
+## tests/vm/valid/group_by_join.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_join.go.out:9: unsupported declaration
+>>> 8:    func main() {
+9:>>> type CustomersItem struct {
+10:    Id   int    `json:"id"`
+11:    Name string `json:"name"`
+```
+
+## tests/vm/valid/group_by_left_join.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_left_join.go.out:100: unsupported statement *ast.TypeSwitchStmt
+>>> 99:    var out T
+100:>>> switch any(out).(type) {
+101:    case int:
+102:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/group_by_multi_join.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_multi_join.go.out:115: unsupported statement *ast.TypeSwitchStmt
+>>> 114:    var out T
+115:>>> switch any(out).(type) {
+116:    case int:
+117:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/group_by_multi_join_sort.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_multi_join_sort.go.out:207: unsupported statement *ast.TypeSwitchStmt
+>>> 206:    var out T
+207:>>> switch any(out).(type) {
+208:    case int:
+209:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/group_by_sort.mochi
+
+```
+go2mochi error: tests/vm/valid/group_by_sort.go.out:118: unsupported statement *ast.TypeSwitchStmt
+>>> 117:    var out T
+118:>>> switch any(out).(type) {
+119:    case int:
+120:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/group_items_iteration.mochi
+
+```
+compile error: cannot iterate over type any
+```
+
+## tests/vm/valid/if_then_else.mochi
+
+```
+parse roundtrip error: parse error: 3:26: unexpected token "{" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/if_then_else_nested.mochi
+
+```
+parse roundtrip error: parse error: 3:26: unexpected token "{" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/in_operator.mochi
+
+```
+type roundtrip error: error[T002]: undefined variable: slices
+  --> :2:7
+
+help:
+  Check if the variable was declared in this scope.
+```
+
+## tests/vm/valid/in_operator_extended.mochi
+
+```
+go2mochi error: tests/vm/valid/in_operator_extended.go.out:27: unsupported assignment
+>>> 26:    _tmp1 := m
+27:>>> _, _tmp2 := _tmp1[_tmp0]
+28:    fmt.Println(_tmp2)
+29:    _tmp3 := "b"
+```
+
+## tests/vm/valid/inner_join.mochi
+
+```
+go2mochi error: tests/vm/valid/inner_join.go.out:8: unsupported declaration
+>>> 7:    func main() {
+8:>>> type CustomersItem struct {
+9:    Id   int    `json:"id"`
+10:    Name string `json:"name"`
+```
+
+## tests/vm/valid/join_multi.mochi
+
+```
+go2mochi error: tests/vm/valid/join_multi.go.out:8: unsupported declaration
+>>> 7:    func main() {
+8:>>> type CustomersItem struct {
+9:    Id   int    `json:"id"`
+10:    Name string `json:"name"`
+```
+
+## tests/vm/valid/json_builtin.mochi
+
+```
+go2mochi error: tests/vm/valid/json_builtin.go.out:10: unsupported assignment
+>>> 9:    var m map[string]int = map[string]int{"a": 1, "b": 2}
+10:>>> func() { b, _ := json.Marshal(m); fmt.Println(string(b)) }()
+11:    }
+12:    
+```
+
+## tests/vm/valid/left_join.mochi
+
+```
+go2mochi error: tests/vm/valid/left_join.go.out:76: unsupported statement *ast.TypeSwitchStmt
+>>> 75:    var out T
+76:>>> switch any(out).(type) {
+77:    case int:
+78:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/left_join_multi.mochi
+
+```
+go2mochi error: tests/vm/valid/left_join_multi.go.out:94: unsupported statement *ast.TypeSwitchStmt
+>>> 93:    var out T
+94:>>> switch any(out).(type) {
+95:    case int:
+96:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/list_set_ops.mochi
+
+```
+go2mochi error: tests/vm/valid/list_set_ops.go.out:14: unsupported parameter list
+>>> 13:    
+14:>>> func _except[T any](a, b []T) []T {
+15:    res := []T{}
+16:    for _, x := range a {
+```
+
+## tests/vm/valid/load_yaml.mochi
+
+```
+go2mochi error: tests/vm/valid/load_yaml.go.out:46: unsupported statement *ast.TypeSwitchStmt
+>>> 45:    var out T
+46:>>> switch any(out).(type) {
+47:    case int:
+48:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/map_in_operator.mochi
+
+```
+go2mochi error: tests/vm/valid/map_in_operator.go.out:11: unsupported assignment
+>>> 10:    _tmp1 := m
+11:>>> _, _tmp2 := _tmp1[_tmp0]
+12:    fmt.Println(_tmp2)
+13:    _tmp3 := 3
+```
+
+## tests/vm/valid/map_membership.mochi
+
+```
+go2mochi error: tests/vm/valid/map_membership.go.out:11: unsupported assignment
+>>> 10:    _tmp1 := m
+11:>>> _, _tmp2 := _tmp1[_tmp0]
+12:    fmt.Println(_tmp2)
+13:    _tmp3 := "c"
+```
+
+## tests/vm/valid/match_expr.mochi
+
+```
+go2mochi error: tests/vm/valid/match_expr.go.out:26: unsupported parameter list
+>>> 25:    
+26:>>> func _equal(a, b any) bool {
+27:    av := reflect.ValueOf(a)
+28:    bv := reflect.ValueOf(b)
+```
+
+## tests/vm/valid/match_full.mochi
+
+```
+go2mochi error: tests/vm/valid/match_full.go.out:70: unsupported parameter list
+>>> 69:    
+70:>>> func _equal(a, b any) bool {
+71:    av := reflect.ValueOf(a)
+72:    bv := reflect.ValueOf(b)
+```
+
+## tests/vm/valid/membership.mochi
+
+```
+type roundtrip error: error[T002]: undefined variable: slices
+  --> :2:7
+
+help:
+  Check if the variable was declared in this scope.
+```
+
+## tests/vm/valid/nested_function.mochi
+
+```
+parse roundtrip error: parse error: 2:33: unexpected token "{" (expected "<" TypeRef ("," TypeRef)* ">")
+```
+
+## tests/vm/valid/order_by_map.mochi
+
+```
+go2mochi error: tests/vm/valid/order_by_map.go.out:42: unsupported statement *ast.TypeSwitchStmt
+>>> 41:    var out T
+42:>>> switch any(out).(type) {
+43:    case int:
+44:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/outer_join.mochi
+
+```
+go2mochi error: tests/vm/valid/outer_join.go.out:104: unsupported statement *ast.TypeSwitchStmt
+>>> 103:    var out T
+104:>>> switch any(out).(type) {
+105:    case int:
+106:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/pure_global_fold.mochi
+
+```
+type roundtrip error: error[T001]: assignment to undeclared variable: _
+  --> :5:1
+
+help:
+  Declare `_` first using `let`.
+```
+
+## tests/vm/valid/query_sum_select.mochi
+
+```
+go2mochi error: tests/vm/valid/query_sum_select.go.out:29: unsupported statement *ast.TypeSwitchStmt
+>>> 28:    } else {
+29:>>> switch s := v.(type) {
+30:    case []any:
+31:    items = s
+```
+
+## tests/vm/valid/record_assign.mochi
+
+```
+go2mochi error: tests/vm/valid/record_assign.go.out:28: unsupported statement *ast.TypeSwitchStmt
+>>> 27:    var out T
+28:>>> switch any(out).(type) {
+29:    case int:
+30:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/right_join.mochi
+
+```
+go2mochi error: tests/vm/valid/right_join.go.out:91: unsupported statement *ast.TypeSwitchStmt
+>>> 90:    var out T
+91:>>> switch any(out).(type) {
+92:    case int:
+93:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/save_jsonl_stdout.mochi
+
+```
+go2mochi error: tests/vm/valid/save_jsonl_stdout.go.out:27: unsupported assignment
+>>> 26:    func _save(src any, path string, opts map[string]any) {
+27:>>> rows, ok := _toMapSlice(src)
+28:    if !ok {
+29:    panic("save source must be list of maps")
+```
+
+## tests/vm/valid/slice.mochi
+
+```
+go2mochi error: tests/vm/valid/slice.go.out:13: unsupported parameter list
+>>> 12:    
+13:>>> func _sliceString(s string, i, j int) string {
+14:    start := i
+15:    end := j
+```
+
+## tests/vm/valid/sort_stable.mochi
+
+```
+go2mochi error: tests/vm/valid/sort_stable.go.out:42: unsupported statement *ast.TypeSwitchStmt
+>>> 41:    var out T
+42:>>> switch any(out).(type) {
+43:    case int:
+44:    switch vv := v.(type) {
+```
+
+## tests/vm/valid/string_contains.mochi
+
+```
+type roundtrip error: error[T001]: assignment to undeclared variable: _
+  --> :2:1
+
+help:
+  Declare `_` first using `let`.
+```
+
+## tests/vm/valid/string_in_operator.mochi
+
+```
+type roundtrip error: error[T002]: undefined variable: strings
+  --> :2:7
+
+help:
+  Check if the variable was declared in this scope.
+```
+
+## tests/vm/valid/string_prefix_slice.mochi
+
+```
+go2mochi error: tests/vm/valid/string_prefix_slice.go.out:15: unsupported parameter list
+>>> 14:    
+15:>>> func _sliceString(s string, i, j int) string {
+16:    start := i
+17:    end := j
+```
+
+## tests/vm/valid/sum_builtin.mochi
+
+```
+type roundtrip error: error[T003]: unknown function: float64
+  --> :4:15
+
+help:
+  Ensure the function is defined before it's called.
+```
+
+## tests/vm/valid/test_block.mochi
+
+```
+go2mochi error: tests/vm/valid/test_block.go.out:48: unsupported statement *ast.BlockStmt
+>>> 47:    fmt.Println("ok")
+48:>>> {
+49:    printTestStart("addition works")
+50:    start := time.Now()
+```
+
+## tests/vm/valid/tree_sum.mochi
+
+```
+go2mochi error: tests/vm/valid/tree_sum.go.out:8: unsupported type spec
+>>> 7:    
+8:>>> type Tree interface{ isTree() }
+9:    type Leaf struct {
+10:    }
+```
+
+## tests/vm/valid/typed_let.mochi
+
+```
+type roundtrip error: error[T002]: undefined variable: nil
+  --> :1:9
+
+help:
+  Check if the variable was declared in this scope.
+```
+
+## tests/vm/valid/typed_var.mochi
+
+```
+type roundtrip error: error[T002]: undefined variable: nil
+  --> :1:9
+
+help:
+  Check if the variable was declared in this scope.
+```
+
+## tests/vm/valid/update_stmt.mochi
+
+```
+go2mochi error: tests/vm/valid/update_stmt.go.out:55: unsupported declaration
+>>> 54:    
+55:>>> var people []Person
+56:    
+57:    func main() {
+```
+
+## tests/vm/valid/user_type_literal.mochi
+
+```
+type roundtrip error: error[T001]: assignment to undeclared variable: _
+  --> :10:1
+
+help:
+  Declare `_` first using `let`.
+```
+
---FILE---
@@ -1,6 +1,131 @@
 # Go Backend
 
-This directory contains a very small proof-of-concept compiler that
-translates a limited subset of Mochi programs into Go source code.
-Only basic `let` assignments, integer literals, list literals and
-`print` calls are currently supported.
+The Go backend compiles Mochi programs to standard Go source code. It is used by
+`mochi build` when targeting Go or when producing standalone binaries. The WebAssembly
+compiler also relies on this package.
+
+## Files
+
+- `compiler.go` – walks the AST and generates Go code
+- `compiler_test.go` – golden tests verifying generated code executes correctly
+- `helpers.go` – utility helpers for name sanitisation, type conversion and small
+  inference helpers
+- `infer.go` – local type inference used by the code generator
+- `runtime.go` – stringified helper functions injected into the output program
+- `tools.go` – utility for benchmarks that builds the `mochi` command if needed
+
+## Runtime Helpers
+
+Generated programs embed helper functions from `runtime.go` on demand. These
+cover functionality such as:
+
+- String indexing and `count`/`avg` helpers
+- User input via `_input()`
+- LLM integration with `_genText`, `_genEmbed` and `_genStruct`
+- HTTP requests using `_fetch`
+- Data loading/saving with `_load` and `_save`
+- Generic casting and conversion utilities (`_cast`, `_toAnyMap`, `_toAnySlice`)
+- List reduction with `_reduce`
+- Dataset querying through `_query`
+- Membership checks on typed lists use `slices.Contains` when possible
+
+The map of available helpers is defined near the end of `runtime.go`:
+
+```go
+var helperMap = map[string]string{
+    "_indexString":   helperIndexString,
+    "_count":         helperCount,
+    "_exists":        helperExists,
+    "_avg":           helperAvg,
+    "_sum":           helperSum,
+    "_min":           helperMin,
+    "_max":           helperMax,
+    "_first":         helperFirst,
+    "_input":         helperInput,
+    "_genText":       helperGenText,
+    "_genEmbed":      helperGenEmbed,
+    "_genStruct":     helperGenStruct,
+    "_fetch":         helperFetch,
+    "_toAnyMap":      helperToAnyMap,
+    "_toAnySlice":    helperToAnySlice,
+    "_convSlice":     helperConvSlice,
+    "_contains":      helperContains,
+    "_union_all":     helperUnionAll,
+    "_union":         helperUnion,
+    "_concat":        helperConcat,
+    "_reduce":        helperReduce,
+    "_reverseSlice":  helperReverseSlice,
+    "_reverseString": helperReverseString,
+    "_lower":         helperLower,
+    "_upper":         helperUpper,
+    "_except":        helperExcept,
+    "_intersect":     helperIntersect,
+    "_cast":          helperCast,
+    "_convertMapAny": helperConvertMapAny,
+    "_equal":         helperEqual,
+    "_query":         helperQuery,
+    "_paginate":      helperPaginate,
+    "_load":          helperLoad,
+    "_save":          helperSave,
+    "_toMapSlice":    helperToMapSlice,
+}
+```
+【F:compile/go/runtime.go†L761-L798】
+
+## Supported Features
+
+The Go backend covers nearly all Mochi constructs, including:
+
+- Package declarations and cross-language imports (Go, Python and TypeScript)
+- Variable and function definitions with type inference
+- Control flow using `if`, `for`, `while` and `match`
+- Lists and maps with indexing, slicing, membership tests and concatenation
+- Set operations: `union`, `union all`, `except` and `intersect`
+- Dataset queries with `from`, `join`, `where`, `group`, `sort`, `skip` and `take`
+- Built-ins such as `print`, `len`, `count`, `avg`, `fetch`, `load`, `save` and `input`
+- Stream declarations and event handling with `on`/`emit`
+- Agent declarations with `intent` blocks and extern object support
+- LLM helpers for text generation, embeddings and structured responses
+
+## Building
+
+To compile a Mochi source file to Go (or directly to a binary) run:
+
+```bash
+mochi build main.mochi -o main      # produces a native binary
+mochi build --target go main.mochi -o main.go
+```
+
+The resulting Go code imports only the packages required by the program plus any
+runtime helpers referenced during compilation.
+
+## Tests
+
+Golden tests ensure the compiler emits the expected Go code and that the
+generated program produces the correct output. They are tagged `slow` as they
+invoke the Go toolchain. Run them with:
+
+```bash
+go test ./compile/go -tags slow
+```
+
+## Notes
+
+The backend supports advanced Mochi features including streams, agents, dataset
+queries, extern objects and LLM helpers. When emitting the final `main` function
+it waits for any active event handlers before exiting:
+
+```go
+if c.usesHandlers {
+    for _, dn := range c.handlerDones {
+        c.writeln(fmt.Sprintf("<-%s", dn))
+    }
+    for _, sn := range c.streams {
+        c.writeln(fmt.Sprintf("%s.Close()", sn))
+    }
+}
+```
+【F:compile/go/compiler.go†L238-L256】
+
+These features make the Go backend suitable both for embedding within other Go
+applications and for generating portable binaries.
---FILE---
@@ -0,0 +1,17 @@
+# Go Compiler JOB Queries
+
+The JOB dataset queries now build using the Go backend, but several
+still fail their embedded tests. Generation results:
+
+- `q1`, `q2` and `q6` compile and pass tests.
+- `q3`, `q4`, `q5`, `q8`, `q9` and `q10` compile, but the generated
+  programs report failed expectations.
+- `q7` does not emit a Go file when built.
+
+Golden outputs have been updated for the queries that compile. Further
+work is required to make the failing programs pass their tests and to
+determine why `q7` is skipped during compilation.
+
+TPC-H progress:
+
+- `q1` and `q2` now compile and execute successfully with the Go backend.
---FILE---
@@ -0,0 +1,124 @@
+//go:build archived
+
+package main
+
+import (
+	"bytes"
+	"fmt"
+	"io"
+	"os"
+	"path/filepath"
+	"strings"
+
+	gocode "mochi/archived/go"
+	"mochi/parser"
+	"mochi/runtime/vm"
+	"mochi/tools/go2mochi"
+	"mochi/types"
+)
+
+func fileExists(path string) bool {
+	if _, err := os.Stat(path); err == nil {
+		return true
+	}
+	return false
+}
+
+func main() {
+	files, err := filepath.Glob("tests/vm/valid/*.mochi")
+	if err != nil {
+		fmt.Fprintln(os.Stderr, "glob error:", err)
+		os.Exit(1)
+	}
+
+	var report strings.Builder
+	report.WriteString("# Go roundtrip VM test failures\n\n")
+	for _, src := range files {
+		if err := process(src); err != nil {
+			report.WriteString(fmt.Sprintf("## %s\n\n```\n%s\n```\n\n", src, err))
+		}
+	}
+	if report.Len() == 0 {
+		report.WriteString("All Go roundtrip VM tests passed.\n")
+	}
+	os.WriteFile("compile/go/ERRORS.md", []byte(report.String()), 0644)
+}
+
+func process(src string) error {
+	base := strings.TrimSuffix(src, ".mochi")
+	goPath := base + ".go.out"
+	mochiPath := base + ".mochi.out"
+	prog, err := parser.Parse(src)
+	if err != nil {
+		writeErr(base+".go.error", err)
+		return fmt.Errorf("parse error: %w", err)
+	}
+	env := types.NewEnv(nil)
+	if errs := types.Check(prog, env); len(errs) > 0 {
+		writeErr(base+".go.error", errs[0])
+		return fmt.Errorf("type error: %v", errs[0])
+	}
+	code, err := gocode.New(env).Compile(prog)
+	if err != nil {
+		writeErr(base+".go.error", err)
+		return fmt.Errorf("compile error: %w", err)
+	}
+	os.WriteFile(goPath, code, 0644)
+
+	// Convert back to Mochi
+	conv, err := go2mochi.Convert(goPath)
+	if err != nil {
+		writeErr(base+".mochi.error", err)
+		return fmt.Errorf("go2mochi error: %w", err)
+	}
+	os.WriteFile(mochiPath, conv, 0644)
+
+	// Run with VM
+	rtProg, err := parser.ParseString(string(conv))
+	if err != nil {
+		writeErr(base+".vm.error", err)
+		return fmt.Errorf("parse roundtrip error: %w", err)
+	}
+	if errs := types.Check(rtProg, env); len(errs) > 0 {
+		writeErr(base+".vm.error", errs[0])
+		return fmt.Errorf("type roundtrip error: %v", errs[0])
+	}
+	p, err := vm.Compile(rtProg, env)
+	if err != nil {
+		writeErr(base+".vm.error", err)
+		return fmt.Errorf("compile roundtrip error: %w", err)
+	}
+	var in io.Reader = os.Stdin
+	if fileExists(base + ".in") {
+		f, err := os.Open(base + ".in")
+		if err == nil {
+			defer f.Close()
+			in = f
+		}
+	}
+	var out bytes.Buffer
+	m := vm.NewWithIO(p, in, &out)
+	if err := m.Run(); err != nil {
+		writeErr(base+".vm.error", err)
+		return fmt.Errorf("run error: %w", err)
+	}
+	want, err := os.ReadFile(base + ".out")
+	if err != nil {
+		writeErr(base+".vm.error", err)
+		return fmt.Errorf("missing golden output: %v", err)
+	}
+	got := strings.TrimSpace(out.String())
+	if got != strings.TrimSpace(string(want)) {
+		writeErr(base+".vm.error", fmt.Errorf("output mismatch\n-- got --\n%s\n-- want --\n%s", got, strings.TrimSpace(string(want))))
+		return fmt.Errorf("output mismatch\n-- got --\n%s\n-- want --\n%s", got, strings.TrimSpace(string(want)))
+	}
+	// clean up error file if exists
+	os.Remove(base + ".go.error")
+	os.Remove(base + ".mochi.error")
+	os.Remove(base + ".vm.error")
+	return nil
+}
+
+func writeErr(path string, err error) {
+	os.WriteFile(path, []byte(err.Error()), 0644)
+}
---FILE---
@@ -1,103 +1,563 @@
-//go:build slow
+//go:build archived && slow
 
 package gocode_test
 
 import (
 	"bytes"
 	"fmt"
+	"io"
 	"os"
 	"os/exec"
 	"path/filepath"
+	"regexp"
 	"strings"
 	"testing"
 
-	gocode "mochi/compiler/x/go"
+	gocode "mochi/archived/go"
+	"mochi/golden"
 	"mochi/parser"
+	"mochi/runtime/vm"
+	"mochi/types"
 )
 
-// TestCompilePrograms compiles each Mochi file under tests/vm/valid
-// and attempts to run the resulting Go program. Generated code and
-// output are written to tests/machine/x/go.
-func TestCompilePrograms(t *testing.T) {
-	root := findRepoRoot(t)
-	pattern := filepath.Join(root, "tests", "vm", "valid", "*.mochi")
-	files, err := filepath.Glob(pattern)
+// runWithVM compiles src to Go, executes both Go code and the Mochi VM,
+// and ensures their outputs match. It returns the generated Go code and
+// the Go program's output.
+func runWithVM(src string) ([]byte, []byte, error) {
+	prog, err := parser.Parse(src)
+	if err != nil {
+		return nil, nil, fmt.Errorf("❌ parse error: %w", err)
+	}
+	typeEnv := types.NewEnv(nil)
+	if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+		return nil, nil, fmt.Errorf("❌ type error: %v", errs[0])
+	}
+	code, err := gocode.New(typeEnv).Compile(prog)
+	if err != nil {
+		return nil, nil, fmt.Errorf("❌ compile error: %w", err)
+	}
+
+	dir, err := os.MkdirTemp("", "mochi-go")
+	if err != nil {
+		return nil, nil, err
+	}
+	defer os.RemoveAll(dir)
+	file := filepath.Join(dir, "main.go")
+	if err := os.WriteFile(file, code, 0644); err != nil {
+		return nil, nil, fmt.Errorf("write error: %w", err)
+	}
+	cmd := exec.Command("go", "run", file)
+	cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+	if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+		cmd.Stdin = bytes.NewReader(data)
+	}
+	goOut, err := cmd.CombinedOutput()
+	if err != nil {
+		return nil, nil, fmt.Errorf("❌ go run error: %w\n%s", err, goOut)
+	}
+	goOut = bytes.TrimSpace(goOut)
+
+	p, err := vm.Compile(prog, typeEnv)
+	if err != nil {
+		return nil, nil, fmt.Errorf("vm compile error: %w", err)
+	}
+	var in io.Reader = bytes.NewReader(nil)
+	if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+		in = bytes.NewReader(data)
+	}
+	var vmBuf bytes.Buffer
+	m := vm.NewWithIO(p, in, &vmBuf)
+	if err := m.Run(); err != nil {
+		return nil, nil, fmt.Errorf("vm run error: %w", err)
+	}
+	vmOut := bytes.TrimSpace(vmBuf.Bytes())
+
+	root := repoRoot()
+	if want, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".out"); err == nil {
+		if !bytes.Equal(normalizeOutput(root, vmOut), normalizeOutput(root, bytes.TrimSpace(want))) {
+			return nil, nil, fmt.Errorf("runtime output mismatch\n\n--- VM ---\n%s\n\n--- Want ---\n%s\n", vmOut, want)
+		}
+	}
+	if !bytes.Equal(normalizeOutput(root, goOut), normalizeOutput(root, vmOut)) {
+		return nil, nil, fmt.Errorf("vm mismatch\n\n--- Go ---\n%s\n\n--- VM ---\n%s\n", goOut, vmOut)
+	}
+
+	return bytes.TrimSpace(code), goOut, nil
+}
+
+func execProgram(src string) ([]byte, error) {
+	_, out, err := runWithVM(src)
+	return out, err
+}
+
+func compileProgram(src string) ([]byte, error) {
+	code, _, err := runWithVM(src)
+	return code, err
+}
+
+func TestGoCompiler_SubsetPrograms(t *testing.T) {
+	golden.Run(t, "tests/compiler/valid", ".mochi", ".out", execProgram)
+	golden.Run(t, "tests/compiler/go", ".mochi", ".out", execProgram)
+}
+
+func TestGoCompiler_GoldenOutput(t *testing.T) {
+	golden.Run(t, "tests/compiler/valid", ".mochi", ".go.out", compileProgram)
+	golden.Run(t, "tests/compiler/go", ".mochi", ".go.out", compileProgram)
+}
+func TestGoCompiler_LeetCodeExamples(t *testing.T) {
+	t.Skip("disabled in current environment")
+	runExample(t, 102)
+	runExample(t, 201)
+	runExample(t, 207)
+	runExample(t, 378)
+	runExample(t, 346)
+	runExample(t, 317)
+	runExample(t, 267)
+}
+
+func runExample(t *testing.T, i int) {
+	dir := filepath.Join("..", "..", "examples", "leetcode", fmt.Sprint(i))
+	files, err := filepath.Glob(filepath.Join(dir, "*.mochi"))
 	if err != nil {
 		t.Fatalf("glob error: %v", err)
 	}
-	outDir := filepath.Join(root, "tests", "machine", "x", "go")
-	os.MkdirAll(outDir, 0755)
-	for _, src := range files {
-		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
+	for _, f := range files {
+		name := fmt.Sprintf("%d/%s", i, filepath.Base(f))
 		t.Run(name, func(t *testing.T) {
-			compileAndRun(t, src, outDir, name)
+			prog, err := parser.Parse(f)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			typeEnv := types.NewEnv(nil)
+			if errs := types.Check(prog, typeEnv); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			c := gocode.New(typeEnv)
+			code, err := c.Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			tmp := t.TempDir()
+			file := filepath.Join(tmp, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			if data, err := os.ReadFile(strings.TrimSuffix(f, ".mochi") + ".in"); err == nil {
+				cmd.Stdin = bytes.NewReader(data)
+			}
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			// Older examples may print results; just ensure the
+			// program executes without error.
+			_ = out
 		})
 	}
 }
 
-func compileAndRun(t *testing.T, src, outDir, name string) {
-	data, err := os.ReadFile(src)
+func TestGoCompiler_TPCHQ1(t *testing.T) {
+	root := findRepoRoot(t)
+	src := filepath.Join(root, "tests", "dataset", "tpc-h", "q1.mochi")
+	prog, err := parser.Parse(src)
 	if err != nil {
-		t.Fatalf("read error: %v", err)
+		t.Fatalf("parse error: %v", err)
+	}
+	env := types.NewEnv(nil)
+	if errs := types.Check(prog, env); len(errs) > 0 {
+		t.Fatalf("type error: %v", errs[0])
 	}
-	errPath := filepath.Join(outDir, name+".error")
-	os.Remove(errPath)
-	prog, err := parser.ParseString(string(data))
+	code, err := gocode.New(env).Compile(prog)
 	if err != nil {
-		writeError(t, outDir, name, string(data), err)
-		return
+		t.Fatalf("compile error: %v", err)
 	}
-	code, err := gocode.New().Compile(prog)
+
+	codeWantPath := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "go", "q1.go.out")
+	wantCode, err := os.ReadFile(codeWantPath)
 	if err != nil {
-		writeError(t, outDir, name, string(data), err)
-		return
+		t.Fatalf("read golden: %v", err)
 	}
-	codePath := filepath.Join(outDir, name+".go")
-	os.WriteFile(codePath, code, 0644)
-	cmd := exec.Command("go", "run", codePath)
-	var buf bytes.Buffer
-	cmd.Stdout = &buf
-	cmd.Stderr = &buf
-	if err := cmd.Run(); err != nil {
-		writeError(t, outDir, name, string(data), fmt.Errorf("run: %v\n%s", err, buf.String()))
-		return
+	if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+		t.Errorf("generated code mismatch for q1.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", got, bytes.TrimSpace(wantCode))
 	}
-	outPath := filepath.Join(outDir, name+".out")
-	os.WriteFile(outPath, buf.Bytes(), 0644)
-	os.Remove(errPath)
-}
 
-func writeError(t *testing.T, dir, name, src string, err error) {
-	lines := strings.Split(src, "\n")
-	msg := err.Error()
-	ln := 0
-	// try to extract line number from error message
-	if idx := strings.Index(msg, "line "); idx != -1 {
-		fmt.Sscanf(msg[idx:], "line %d", &ln)
+	dir := t.TempDir()
+	file := filepath.Join(dir, "main.go")
+	if err := os.WriteFile(file, code, 0644); err != nil {
+		t.Fatalf("write error: %v", err)
+	}
+	cmd := exec.Command("go", "run", file)
+	cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+	out, err := cmd.CombinedOutput()
+	if err != nil {
+		t.Fatalf("go run error: %v\n%s", err, out)
 	}
-	var ctx string
-	if ln > 0 {
-		start := ln - 2
-		if start < 0 {
-			start = 0
+	gotOut := bytes.TrimSpace(out)
+	outWantPath := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "go", "q1.out")
+	wantOut, err := os.ReadFile(outWantPath)
+	if err != nil {
+		t.Fatalf("read golden: %v", err)
+	}
+	if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+		t.Errorf("output mismatch for q1.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", gotOut, bytes.TrimSpace(wantOut))
+	}
+}
+
+func TestGoCompiler_TPCHQueries(t *testing.T) {
+	root := findRepoRoot(t)
+	for i := 1; i <= 2; i++ {
+		base := fmt.Sprintf("q%d", i)
+		src := filepath.Join(root, "tests", "dataset", "tpc-h", base+".mochi")
+		codeWant := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "go", base+".go.out")
+		outWant := filepath.Join(root, "tests", "dataset", "tpc-h", "compiler", "go", base+".out")
+		if _, err := os.Stat(codeWant); err != nil {
+			continue
 		}
-		end := ln + 1
-		if end > len(lines) {
-			end = len(lines)
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(outWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(normalizeOutput(root, gotOut), normalizeOutput(root, bytes.TrimSpace(wantOut))) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+}
+
+func TestGoCompiler_JOBQ1(t *testing.T) {
+	root := findRepoRoot(t)
+	src := filepath.Join(root, "tests", "dataset", "job", "q1.mochi")
+	prog, err := parser.Parse(src)
+	if err != nil {
+		t.Fatalf("parse error: %v", err)
+	}
+	env := types.NewEnv(nil)
+	if errs := types.Check(prog, env); len(errs) > 0 {
+		t.Fatalf("type error: %v", errs[0])
+	}
+	code, err := gocode.New(env).Compile(prog)
+	if err != nil {
+		t.Fatalf("compile error: %v", err)
+	}
+
+	codeWantPath := filepath.Join(root, "tests", "dataset", "job", "compiler", "go", "q1.go.out")
+	wantCode, err := os.ReadFile(codeWantPath)
+	if err != nil {
+		t.Fatalf("read golden: %v", err)
+	}
+	if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+		t.Errorf("generated code mismatch for q1.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", got, bytes.TrimSpace(wantCode))
+	}
+
+	dir := t.TempDir()
+	file := filepath.Join(dir, "main.go")
+	if err := os.WriteFile(file, code, 0644); err != nil {
+		t.Fatalf("write error: %v", err)
+	}
+	cmd := exec.Command("go", "run", file)
+	cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+	out, err := cmd.CombinedOutput()
+	if err != nil {
+		t.Fatalf("go run error: %v\n%s", err, out)
+	}
+	gotOut := bytes.TrimSpace(out)
+	outWantPath := filepath.Join(root, "tests", "dataset", "job", "compiler", "go", "q1.out")
+	wantOut, err := os.ReadFile(outWantPath)
+	if err != nil {
+		t.Fatalf("read golden: %v", err)
+	}
+	if !bytes.Equal(gotOut, bytes.TrimSpace(wantOut)) {
+		t.Errorf("output mismatch for q1.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", gotOut, bytes.TrimSpace(wantOut))
+	}
+}
+
+func TestGoCompiler_JOBQueries(t *testing.T) {
+	root := findRepoRoot(t)
+	for i := 1; i <= 10; i++ {
+		base := fmt.Sprintf("q%d", i)
+		src := filepath.Join(root, "tests", "dataset", "job", base+".mochi")
+		codeWant := filepath.Join(root, "tests", "dataset", "job", "compiler", "go", base+".go.out")
+		outWant := filepath.Join(root, "tests", "dataset", "job", "compiler", "go", base+".out")
+		if _, err := os.Stat(codeWant); err != nil {
+			continue
 		}
-		for i := start; i < end; i++ {
-			ctx += lines[i] + "\n"
+		t.Run(base, func(t *testing.T) {
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			wantCode, err := os.ReadFile(codeWant)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", base, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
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
+func TestGoCompiler_TPCDSQueries(t *testing.T) {
+	root := findRepoRoot(t)
+	for i := 1; i <= 19; i++ {
+		q := fmt.Sprintf("q%d", i)
+		t.Run(q, func(t *testing.T) {
+			src := filepath.Join(root, "tests", "dataset", "tpc-ds", q+".mochi")
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			codeWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".go.out")
+			wantCode, err := os.ReadFile(codeWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			outWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".out")
+			wantOut, err := os.ReadFile(outWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(normalizeOutput(root, gotOut), normalizeOutput(root, bytes.TrimSpace(wantOut))) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+	return
+	for i := 20; i <= 29; i++ {
+		if i == 21 || i == 23 || i == 25 {
+			continue // these queries do not pass with the Go backend yet
 		}
+		q := fmt.Sprintf("q%d", i)
+		t.Run(q, func(t *testing.T) {
+			src := filepath.Join(root, "tests", "dataset", "tpc-ds", q+".mochi")
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			codeWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".go.out")
+			wantCode, err := os.ReadFile(codeWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			outWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".out")
+			wantOut, err := os.ReadFile(outWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(normalizeOutput(root, gotOut), normalizeOutput(root, bytes.TrimSpace(wantOut))) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+	for i := 50; i <= 99; i++ {
+		q := fmt.Sprintf("q%d", i)
+		t.Run(q, func(t *testing.T) {
+			src := filepath.Join(root, "tests", "dataset", "tpc-ds", q+".mochi")
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+			codeWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".go.out")
+			wantCode, err := os.ReadFile(codeWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, got, bytes.TrimSpace(wantCode))
+			}
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			outWantPath := filepath.Join(root, "tests", "dataset", "tpc-ds", "compiler", "go", q+".out")
+			wantOut, err := os.ReadFile(outWantPath)
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(normalizeOutput(root, gotOut), normalizeOutput(root, bytes.TrimSpace(wantOut))) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", q, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
+	}
+}
+
+func TestGoCompiler_SLT(t *testing.T) {
+	root := findRepoRoot(t)
+	cases := []string{"case1", "case2", "case3"}
+	for _, caseName := range cases {
+		t.Run(caseName, func(t *testing.T) {
+			src := filepath.Join(root, "tests", "dataset", "slt", "out", "select1", caseName+".mochi")
+			prog, err := parser.Parse(src)
+			if err != nil {
+				t.Fatalf("parse error: %v", err)
+			}
+			env := types.NewEnv(nil)
+			if errs := types.Check(prog, env); len(errs) > 0 {
+				t.Fatalf("type error: %v", errs[0])
+			}
+			code, err := gocode.New(env).Compile(prog)
+			if err != nil {
+				t.Fatalf("compile error: %v", err)
+			}
+
+			wantCode, err := os.ReadFile(filepath.Join(root, "tests", "dataset", "slt", "compiler", "go", caseName+".go.out"))
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if got := bytes.TrimSpace(code); !bytes.Equal(got, bytes.TrimSpace(wantCode)) {
+				t.Errorf("generated code mismatch for %s.go.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", caseName, got, bytes.TrimSpace(wantCode))
+			}
+
+			dir := t.TempDir()
+			file := filepath.Join(dir, "main.go")
+			if err := os.WriteFile(file, code, 0644); err != nil {
+				t.Fatalf("write error: %v", err)
+			}
+			cmd := exec.Command("go", "run", file)
+			cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
+			out, err := cmd.CombinedOutput()
+			if err != nil {
+				t.Fatalf("go run error: %v\n%s", err, out)
+			}
+			gotOut := bytes.TrimSpace(out)
+			wantOut, err := os.ReadFile(filepath.Join(root, "tests", "dataset", "slt", "compiler", "go", caseName+".out"))
+			if err != nil {
+				t.Fatalf("read golden: %v", err)
+			}
+			if !bytes.Equal(normalizeOutput(root, gotOut), normalizeOutput(root, bytes.TrimSpace(wantOut))) {
+				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", caseName, gotOut, bytes.TrimSpace(wantOut))
+			}
+		})
 	}
-	errPath := filepath.Join(dir, name+".error")
-	os.WriteFile(errPath, []byte(msg+"\n"+ctx), 0644)
 }
 
-// findRepoRoot walks up directories until go.mod is found.
 func findRepoRoot(t *testing.T) string {
 	dir, err := os.Getwd()
 	if err != nil {
-		t.Fatal(err)
+		t.Fatal("cannot determine working directory")
 	}
 	for i := 0; i < 10; i++ {
 		if _, err := os.Stat(filepath.Join(dir, "go.mod")); err == nil {
@@ -109,6 +569,39 @@ func findRepoRoot(t *testing.T) string {
 		}
 		dir = parent
 	}
-	t.Fatal("go.mod not found")
+	t.Fatal("go.mod not found (not in Go module)")
 	return ""
 }
+
+func normalizeOutput(root string, b []byte) []byte {
+	out := string(b)
+	out = strings.ReplaceAll(out, filepath.ToSlash(root)+"/", "")
+	out = strings.ReplaceAll(out, filepath.ToSlash(root), "")
+	out = strings.ReplaceAll(out, "github.com/mochi-lang/mochi/", "")
+	out = strings.ReplaceAll(out, "mochi/tests/", "tests/")
+	durRE := regexp.MustCompile(`\([0-9]+(\.[0-9]+)?(ns|µs|ms|s)\)`)
+	out = durRE.ReplaceAllString(out, "(X)")
+	out = strings.TrimSpace(out)
+	if !strings.HasSuffix(out, "\n") {
+		out += "\n"
+	}
+	return []byte(out)
+}
+
+func repoRoot() string {
+	dir, err := os.Getwd()
+	if err != nil {
+		return ""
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
+	return dir
+}
---FILE---
@@ -0,0 +1,423 @@
+//go:build archived
+
+package gocode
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
+func (c *Compiler) writeln(s string) {
+	c.writeIndent()
+	c.buf.WriteString(s)
+	c.buf.WriteByte('\n')
+}
+
+func (c *Compiler) writeIndent() {
+	for i := 0; i < c.indent; i++ {
+		c.buf.WriteByte('\t')
+	}
+}
+
+func indentBlock(s string, depth int) string {
+	if s == "" {
+		return s
+	}
+	prefix := strings.Repeat("\t", depth)
+	lines := strings.Split(strings.TrimRight(s, "\n"), "\n")
+	for i, line := range lines {
+		lines[i] = prefix + line
+	}
+	return strings.Join(lines, "\n") + "\n"
+}
+
+// joinItems formats a list of items either on a single line or
+// across multiple indented lines depending on the length. The
+// `indent` value is the current indentation depth and `threshold`
+// controls the maximum number of items allowed on one line.
+func joinItems(items []string, indent, threshold int) string {
+	if len(items) == 0 {
+		return ""
+	}
+	if len(items) <= threshold {
+		return strings.Join(items, ", ")
+	}
+	inner := strings.Join(items, ",\n") + ","
+	return "\n" + indentBlock(inner, indent+1) + strings.Repeat("\t", indent)
+}
+
+var goReserved = map[string]bool{
+	"break": true, "default": true, "func": true, "interface": true, "select": true,
+	"case": true, "defer": true, "go": true, "map": true, "struct": true,
+	"chan": true, "else": true, "goto": true, "package": true, "switch": true,
+	"const": true, "fallthrough": true, "if": true, "range": true, "type": true,
+	"continue": true, "for": true, "import": true, "return": true, "var": true,
+}
+
+func sanitizeName(name string) string {
+	if name == "_" {
+		return "v"
+	}
+	var b strings.Builder
+	for i, r := range name {
+		if r == '_' || ('0' <= r && r <= '9' && i > 0) || ('A' <= r && r <= 'Z') || ('a' <= r && r <= 'z') {
+			b.WriteRune(r)
+		} else if r > 127 {
+			b.WriteRune('_')
+		} else {
+			b.WriteRune('_')
+		}
+	}
+	sanitized := b.String()
+	if sanitized == "" || !((sanitized[0] >= 'A' && sanitized[0] <= 'Z') || (sanitized[0] >= 'a' && sanitized[0] <= 'z') || sanitized[0] == '_') {
+		sanitized = "_" + sanitized
+	}
+	if goReserved[sanitized] {
+		sanitized = "_" + sanitized
+	}
+	return sanitized
+}
+
+func exportName(name string) string {
+	if name == "" {
+		return ""
+	}
+	runes := []rune(name)
+	if runes[0] >= 'a' && runes[0] <= 'z' {
+		runes[0] = runes[0] - 'a' + 'A'
+	}
+	return string(runes)
+}
+
+func goType(t types.Type) string {
+	switch tt := t.(type) {
+	case types.IntType:
+		return "int"
+	case types.Int64Type:
+		return "int64"
+	case types.FloatType:
+		return "float64"
+	case types.StringType:
+		return "string"
+	case types.BoolType:
+		return "bool"
+	case types.ListType:
+		return "[]" + goType(tt.Elem)
+	case types.MapType:
+		return fmt.Sprintf("map[%s]%s", goType(tt.Key), goType(tt.Value))
+	case types.GroupType:
+		return "*data.Group"
+	case types.StructType:
+		return sanitizeName(tt.Name)
+	case types.UnionType:
+		return sanitizeName(tt.Name)
+	case types.FuncType:
+		params := make([]string, len(tt.Params))
+		for i, p := range tt.Params {
+			params[i] = goType(p)
+		}
+		ret := goType(tt.Return)
+		if ret == "" || ret == "void" {
+			return fmt.Sprintf("func(%s)", strings.Join(params, ", "))
+		}
+		return fmt.Sprintf("func(%s) %s", strings.Join(params, ", "), ret)
+	case types.VoidType:
+		return ""
+	case types.AnyType:
+		return "any"
+	default:
+		return "any"
+	}
+}
+
+func equalTypes(a, b types.Type) bool {
+	if _, ok := a.(types.AnyType); ok {
+		return true
+	}
+	if _, ok := b.(types.AnyType); ok {
+		return true
+	}
+	if la, ok := a.(types.ListType); ok {
+		if lb, ok := b.(types.ListType); ok {
+			return equalTypes(la.Elem, lb.Elem)
+		}
+	}
+	if ma, ok := a.(types.MapType); ok {
+		if mb, ok := b.(types.MapType); ok {
+			return equalTypes(ma.Key, mb.Key) && equalTypes(ma.Value, mb.Value)
+		}
+	}
+	if ua, ok := a.(types.UnionType); ok {
+		if sb, ok := b.(types.StructType); ok {
+			if _, ok := ua.Variants[sb.Name]; ok {
+				return true
+			}
+		}
+	}
+	if ub, ok := b.(types.UnionType); ok {
+		if sa, ok := a.(types.StructType); ok {
+			if _, ok := ub.Variants[sa.Name]; ok {
+				return true
+			}
+		}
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
+func isNumeric(t types.Type) bool {
+	return isInt(t) || isInt64(t) || isFloat(t)
+}
+
+func isBool(t types.Type) bool {
+	_, ok := t.(types.BoolType)
+	return ok
+}
+
+func isString(t types.Type) bool {
+	_, ok := t.(types.StringType)
+	return ok
+}
+
+func isComparableSimple(t types.Type) bool {
+	return isInt(t) || isInt64(t) || isFloat(t) || isBool(t) || isString(t)
+}
+
+func isList(t types.Type) bool {
+	_, ok := t.(types.ListType)
+	return ok
+}
+
+func isListOfAny(t types.Type) bool {
+	if lt, ok := t.(types.ListType); ok {
+		if _, ok := lt.Elem.(types.AnyType); ok {
+			return true
+		}
+	}
+	return false
+}
+
+func containsAny(t types.Type) bool {
+	switch tt := t.(type) {
+	case types.AnyType:
+		return true
+	case types.ListType:
+		return containsAny(tt.Elem)
+	case types.MapType:
+		return containsAny(tt.Key) || containsAny(tt.Value)
+	}
+	return false
+}
+
+func isMap(t types.Type) bool {
+	_, ok := t.(types.MapType)
+	return ok
+}
+
+func isStruct(t types.Type) bool {
+	_, ok := t.(types.StructType)
+	return ok
+}
+
+func isUnion(t types.Type) bool {
+	_, ok := t.(types.UnionType)
+	return ok
+}
+
+func isAny(t types.Type) bool {
+	_, ok := t.(types.AnyType)
+	return ok
+}
+
+func contains(ops []string, op string) bool {
+	for _, o := range ops {
+		if o == op {
+			return true
+		}
+	}
+	return false
+}
+
+func (c *Compiler) resolveTypeRef(t *parser.TypeRef) types.Type {
+	return types.ResolveTypeRef(t, c.env)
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
+func (c *Compiler) newVar() string {
+	name := fmt.Sprintf("_tmp%d", c.tempVarCount)
+	c.tempVarCount++
+	return name
+}
+
+func collectIdents(e *parser.Expr, out map[string]struct{}) {
+	if e == nil || e.Binary == nil {
+		return
+	}
+	var scanPrimary func(*parser.Primary)
+	var scanPostfix func(*parser.PostfixExpr)
+	var scanUnary func(*parser.Unary)
+
+	scanUnary = func(u *parser.Unary) {
+		if u == nil {
+			return
+		}
+		scanPostfix(u.Value)
+	}
+	scanPostfix = func(p *parser.PostfixExpr) {
+		if p == nil {
+			return
+		}
+		scanPrimary(p.Target)
+		for _, op := range p.Ops {
+			if op.Index != nil {
+				collectIdents(op.Index.Start, out)
+				collectIdents(op.Index.End, out)
+			} else if op.Call != nil {
+				for _, a := range op.Call.Args {
+					collectIdents(a, out)
+				}
+			}
+		}
+	}
+	scanPrimary = func(p *parser.Primary) {
+		if p == nil {
+			return
+		}
+		switch {
+		case p.Query != nil:
+			collectIdents(p.Query.Source, out)
+			for _, f := range p.Query.Froms {
+				collectIdents(f.Src, out)
+			}
+			for _, j := range p.Query.Joins {
+				collectIdents(j.Src, out)
+				collectIdents(j.On, out)
+			}
+			collectIdents(p.Query.Where, out)
+			if p.Query.Group != nil {
+				collectIdents(p.Query.Group.Exprs[0], out)
+			}
+			collectIdents(p.Query.Sort, out)
+			collectIdents(p.Query.Skip, out)
+			collectIdents(p.Query.Take, out)
+			collectIdents(p.Query.Select, out)
+		case p.FunExpr != nil:
+			collectIdents(p.FunExpr.ExprBody, out)
+		case p.If != nil:
+			collectIdents(p.If.Cond, out)
+			collectIdents(p.If.Then, out)
+			collectIdents(p.If.Else, out)
+		case p.Match != nil:
+			collectIdents(p.Match.Target, out)
+			for _, c := range p.Match.Cases {
+				collectIdents(c.Pattern, out)
+				collectIdents(c.Result, out)
+			}
+		case p.List != nil:
+			for _, el := range p.List.Elems {
+				collectIdents(el, out)
+			}
+		case p.Map != nil:
+			for _, it := range p.Map.Items {
+				collectIdents(it.Key, out)
+				collectIdents(it.Value, out)
+			}
+		case p.Call != nil:
+			for _, a := range p.Call.Args {
+				collectIdents(a, out)
+			}
+		case p.Selector != nil:
+			out[p.Selector.Root] = struct{}{}
+		case p.Group != nil:
+			collectIdents(p.Group, out)
+		case p.Generate != nil:
+			for _, f := range p.Generate.Fields {
+				collectIdents(f.Value, out)
+			}
+		case p.Fetch != nil:
+			collectIdents(p.Fetch.URL, out)
+			collectIdents(p.Fetch.With, out)
+		case p.Load != nil:
+			collectIdents(p.Load.With, out)
+		case p.Save != nil:
+			collectIdents(p.Save.Src, out)
+			collectIdents(p.Save.With, out)
+		}
+	}
+
+	scanUnary(e.Binary.Left)
+	for _, part := range e.Binary.Right {
+		scanPostfix(part.Right)
+	}
+}
---FILE---
@@ -0,0 +1,49 @@
+//go:build archived
+
+package gocode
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
@@ -0,0 +1,870 @@
+//go:build archived
+
+package gocode
+
+import "sort"
+
+// Runtime helper functions injected into generated programs.
+const (
+	helperIndexString = "func _indexString(s string, i int) string {\n" +
+		"    runes := []rune(s)\n" +
+		"    if i < 0 {\n" +
+		"        i += len(runes)\n" +
+		"    }\n" +
+		"    if i < 0 || i >= len(runes) {\n" +
+		"        panic(\"index out of range\")\n" +
+		"    }\n" +
+		"    return string(runes[i])\n" +
+		"}\n"
+
+	helperSliceString = "func _sliceString(s string, i, j int) string {\n" +
+		"    start := i\n" +
+		"    end := j\n" +
+		"    n := len([]rune(s))\n" +
+		"    if start < 0 { start += n }\n" +
+		"    if end < 0 { end += n }\n" +
+		"    if start < 0 { start = 0 }\n" +
+		"    if end > n { end = n }\n" +
+		"    if end < start { end = start }\n" +
+		"    return string([]rune(s)[start:end])\n" +
+		"}\n"
+	helperCount = "func _count(v any) int {\n" +
+		"    if g, ok := v.(*data.Group); ok { return len(g.Items) }\n" +
+		"    switch s := v.(type) {\n" +
+		"    case []any: return len(s)\n" +
+		"    case []int: return len(s)\n" +
+		"    case []float64: return len(s)\n" +
+		"    case []string: return len(s)\n" +
+		"    case []bool: return len(s)\n" +
+		"    case []map[string]any: return len(s)\n" +
+		"    case map[string]any: return len(s)\n" +
+		"    case string: return len([]rune(s))\n" +
+		"    }\n" +
+		"    rv := reflect.ValueOf(v)\n" +
+		"    if rv.Kind() == reflect.Slice || rv.Kind() == reflect.Array { return rv.Len() }\n" +
+		"    panic(\"count() expects list or group\")\n" +
+		"}\n"
+
+	helperExists = "func _exists(v any) bool {\n" +
+		"    if g, ok := v.(*data.Group); ok { return len(g.Items) > 0 }\n" +
+		"    switch s := v.(type) {\n" +
+		"    case []any: return len(s) > 0\n" +
+		"    case []int: return len(s) > 0\n" +
+		"    case []float64: return len(s) > 0\n" +
+		"    case []string: return len(s) > 0\n" +
+		"    case []bool: return len(s) > 0\n" +
+		"    case []map[string]any: return len(s) > 0\n" +
+		"    case map[string]any: return len(s) > 0\n" +
+		"    case string: return len([]rune(s)) > 0\n" +
+		"    }\n" +
+		"    rv := reflect.ValueOf(v)\n" +
+		"    if rv.Kind() == reflect.Slice || rv.Kind() == reflect.Array { return rv.Len() > 0 }\n" +
+		"    return false\n" +
+		"}\n"
+
+	helperAvg = "func _avg(v any) float64 {\n" +
+		"    var items []any\n" +
+		"    if g, ok := v.(*data.Group); ok { items = g.Items } else {\n" +
+		"        switch s := v.(type) {\n" +
+		"        case []any:\n" +
+		"            items = s\n" +
+		"        case []int:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        case []float64:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        case []string:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        case []bool:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        default:\n" +
+		"            panic(\"avg() expects list or group\")\n" +
+		"        }\n" +
+		"    }\n" +
+		"    if len(items) == 0 { return 0 }\n" +
+		"    var sum float64\n" +
+		"    for _, it := range items {\n" +
+		"        switch n := it.(type) {\n" +
+		"        case int: sum += float64(n)\n" +
+		"        case int64: sum += float64(n)\n" +
+		"        case float64: sum += n\n" +
+		"        default: panic(\"avg() expects numbers\") }\n" +
+		"    }\n" +
+		"    return sum / float64(len(items))\n" +
+		"}\n"
+
+	helperSum = "func _sum(v any) float64 {\n" +
+		"    var items []any\n" +
+		"    if g, ok := v.(*data.Group); ok { items = g.Items } else {\n" +
+		"        switch s := v.(type) {\n" +
+		"        case []any:\n" +
+		"            items = s\n" +
+		"        case []int:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        case []float64:\n" +
+		"            items = []any{}\n" +
+		"            for _, v := range s { items = append(items, v) }\n" +
+		"        case []string, []bool:\n" +
+		"            panic(\"sum() expects numbers\")\n" +
+		"        default:\n" +
+		"            panic(\"sum() expects list or group\")\n" +
+		"        }\n" +
+		"    }\n" +
+		"    var sum float64\n" +
+		"    for _, it := range items {\n" +
+		"        switch n := it.(type) {\n" +
+		"        case int: sum += float64(n)\n" +
+		"        case int64: sum += float64(n)\n" +
+		"        case float64: sum += n\n" +
+		"        default: panic(\"sum() expects numbers\") }\n" +
+		"    }\n" +
+		"    return sum\n" +
+		"}\n"
+
+	helperMin = "func _min(v any) any {\n" +
+		"    if g, ok := v.(*data.Group); ok { v = g.Items }\n" +
+		"    switch s := v.(type) {\n" +
+		"    case []int:\n" +
+		"        if len(s) == 0 { return 0 }\n" +
+		"        m := s[0]\n" +
+		"        for _, n := range s[1:] { if n < m { m = n } }\n" +
+		"        return m\n" +
+		"    case []float64:\n" +
+		"        if len(s) == 0 { return 0.0 }\n" +
+		"        m := s[0]\n" +
+		"        for _, n := range s[1:] { if n < m { m = n } }\n" +
+		"        return m\n" +
+		"    case []string:\n" +
+		"        if len(s) == 0 { return \"\" }\n" +
+		"        m := s[0]\n" +
+		"        for _, n := range s[1:] { if n < m { m = n } }\n" +
+		"        return m\n" +
+		"    case []any:\n" +
+		"        if len(s) == 0 { return 0 }\n" +
+		"        switch s[0].(type) {\n" +
+		"        case string:\n" +
+		"            m := s[0].(string)\n" +
+		"            for _, it := range s[1:] { v := it.(string); if v < m { m = v } }\n" +
+		"            return m\n" +
+		"        case int, int64, float64:\n" +
+		"            var m float64\n" +
+		"            var isFloat bool\n" +
+		"            switch n := s[0].(type) {\n" +
+		"            case int: m = float64(n)\n" +
+		"            case int64: m = float64(n)\n" +
+		"            case float64: m = n; isFloat = true\n" +
+		"            }\n" +
+		"            for _, it := range s[1:] {\n" +
+		"                switch v := it.(type) {\n" +
+		"                case int: if float64(v) < m { m = float64(v) }\n" +
+		"                case int64: if float64(v) < m { m = float64(v) }\n" +
+		"                case float64: if v < m { m = v }; isFloat = true\n" +
+		"                }\n" +
+		"            }\n" +
+		"            if isFloat { return m }\n" +
+		"            return int(m)\n" +
+		"        default:\n" +
+		"            panic(\"min() expects numbers or strings\")\n" +
+		"        }\n" +
+		"    default:\n" +
+		"        rv := reflect.ValueOf(v)\n" +
+		"        if rv.Kind() == reflect.Slice {\n" +
+		"            if rv.Len() == 0 { return 0 }\n" +
+		"            m := rv.Index(0).Interface()\n" +
+		"            switch m.(type) {\n" +
+		"            case int, int64, float64:\n" +
+		"                items := make([]any, rv.Len())\n" +
+		"                for i := 0; i < rv.Len(); i++ { items[i] = rv.Index(i).Interface() }\n" +
+		"                return _min(items)\n" +
+		"            }\n" +
+		"        }\n" +
+		"        panic(\"min() expects list or group\")\n" +
+		"    }\n" +
+		"}\n"
+
+	helperMax = "func _max(v any) any {\n" +
+		"    if g, ok := v.(*data.Group); ok { v = g.Items }\n" +
+		"    switch s := v.(type) {\n" +
+		"    case []int:\n" +
+		"        if len(s) == 0 { return 0 }\n" +
+		"        m := s[0]\n" +
+		"        for _, n := range s[1:] { if n > m { m = n } }\n" +
+		"        return m\n" +
+		"    case []float64:\n" +
+		"        if len(s) == 0 { return 0.0 }\n" +
+		"        m := s[0]\n" +
+		"        for _, n := range s[1:] { if n > m { m = n } }\n" +
+		"        return m\n" +
+		"    case []any:\n" +
+		"        if len(s) == 0 { return 0 }\n" +
+		"        var m float64\n" +
+		"        var isFloat bool\n" +
+		"        switch n := s[0].(type) {\n" +
+		"        case int: m = float64(n)\n" +
+		"        case int64: m = float64(n)\n" +
+		"        case float64: m = n; isFloat = true\n" +
+		"        default: panic(\"max() expects numbers\") }\n" +
+		"        for _, it := range s[1:] {\n" +
+		"            switch v := it.(type) {\n" +
+		"            case int: if float64(v) > m { m = float64(v) }\n" +
+		"            case int64: if float64(v) > m { m = float64(v) }\n" +
+		"            case float64: if v > m { m = v }; isFloat = true\n" +
+		"            default: panic(\"max() expects numbers\") }\n" +
+		"        }\n" +
+		"        if isFloat { return m }\n" +
+		"        return int(m)\n" +
+		"    default:\n" +
+		"        rv := reflect.ValueOf(v)\n" +
+		"        if rv.Kind() == reflect.Slice {\n" +
+		"            if rv.Len() == 0 { return 0 }\n" +
+		"            m := rv.Index(0).Interface()\n" +
+		"            switch m.(type) {\n" +
+		"            case int, int64, float64:\n" +
+		"                items := make([]any, rv.Len())\n" +
+		"                for i := 0; i < rv.Len(); i++ { items[i] = rv.Index(i).Interface() }\n" +
+		"                return _max(items)\n" +
+		"            }\n" +
+		"        }\n" +
+		"        panic(\"max() expects list or group\")\n" +
+		"    }\n" +
+		"}\n"
+
+	helperMinOrdered = "func _minOrdered[T constraints.Ordered](s []T) T {\n" +
+		"    if len(s) == 0 { var zero T; return zero }\n" +
+		"    m := s[0]\n" +
+		"    for _, v := range s[1:] { if v < m { m = v } }\n" +
+		"    return m\n" +
+		"}\n"
+
+	helperMaxOrdered = "func _maxOrdered[T constraints.Ordered](s []T) T {\n" +
+		"    if len(s) == 0 { var zero T; return zero }\n" +
+		"    m := s[0]\n" +
+		"    for _, v := range s[1:] { if v > m { m = v } }\n" +
+		"    return m\n" +
+		"}\n"
+
+	helperAvgOrdered = "func _avgOrdered[T constraints.Integer | constraints.Float](s []T) float64 {\n" +
+		"    if len(s) == 0 { return 0 }\n" +
+		"    var sum float64\n" +
+		"    for _, v := range s { sum += float64(v) }\n" +
+		"    return sum / float64(len(s))\n" +
+		"}\n"
+
+	helperSumOrdered = "func _sumOrdered[T constraints.Integer | constraints.Float](s []T) float64 {\n" +
+		"    var sum float64\n" +
+		"    for _, v := range s { sum += float64(v) }\n" +
+		"    return sum\n" +
+		"}\n"
+
+	helperFirstSlice = "func _firstSlice[T any](s []T) T {\n" +
+		"    if len(s) == 0 { var zero T; return zero }\n" +
+		"    return s[0]\n" +
+		"}\n"
+
+	helperFirst = "func _first(v any) any {\n" +
+		"    if g, ok := v.(*data.Group); ok {\n" +
+		"        if len(g.Items) == 0 { return nil }\n" +
+		"        return g.Items[0]\n" +
+		"    }\n" +
+		"    switch s := v.(type) {\n" +
+		"    case []any:\n" +
+		"        if len(s) == 0 { return nil }\n" +
+		"        return s[0]\n" +
+		"    case []int:\n" +
+		"        if len(s) == 0 { return 0 }\n" +
+		"        return s[0]\n" +
+		"    case []float64:\n" +
+		"        if len(s) == 0 { return 0.0 }\n" +
+		"        return s[0]\n" +
+		"    case []string:\n" +
+		"        if len(s) == 0 { return \"\" }\n" +
+		"        return s[0]\n" +
+		"    case []bool:\n" +
+		"        if len(s) == 0 { return false }\n" +
+		"        return s[0]\n" +
+		"    default:\n" +
+		"        rv := reflect.ValueOf(v)\n" +
+		"        if rv.Kind() == reflect.Slice && rv.Len() > 0 {\n" +
+		"            return rv.Index(0).Interface()\n" +
+		"        }\n" +
+		"        if rv.Kind() == reflect.Array && rv.Len() > 0 {\n" +
+		"            return rv.Index(0).Interface()\n" +
+		"        }\n" +
+		"    }\n" +
+		"    return nil\n" +
+		"}\n"
+
+	helperInput = "func _input() string {\n" +
+		"    var s string\n" +
+		"    fmt.Scanln(&s)\n" +
+		"    return s\n" +
+		"}\n"
+
+	helperGenText = "func _genText(prompt string, model string, params map[string]any) string {\n" +
+		"    opts := []llm.Option{}\n" +
+		"    if model != \"\" { opts = append(opts, llm.WithModel(model)) }\n" +
+		"    for k, v := range params { opts = append(opts, llm.WithParam(k, v)) }\n" +
+		"    resp, err := llm.Chat(context.Background(), []llm.Message{{Role: \"user\", Content: prompt}}, opts...)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    return resp.Message.Content\n" +
+		"}\n"
+
+	helperGenEmbed = "func _genEmbed(text string, model string, params map[string]any) []float64 {\n" +
+		"    opts := []llm.EmbedOption{}\n" +
+		"    if model != \"\" { opts = append(opts, llm.WithEmbedModel(model)) }\n" +
+		"    for k, v := range params { opts = append(opts, llm.WithEmbedParam(k, v)) }\n" +
+		"    resp, err := llm.Embed(context.Background(), text, opts...)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    return resp.Vector\n" +
+		"}\n"
+
+	helperGenStruct = "func _genStruct[T any](prompt string, model string, params map[string]any) T {\n" +
+		"    opts := []llm.Option{}\n" +
+		"    if model != \"\" { opts = append(opts, llm.WithModel(model)) }\n" +
+		"    for k, v := range params { opts = append(opts, llm.WithParam(k, v)) }\n" +
+		"    resp, err := llm.Chat(context.Background(), []llm.Message{{Role: \"user\", Content: prompt}}, opts...)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    var out T\n" +
+		"    if err := json.Unmarshal([]byte(resp.Message.Content), &out); err != nil { panic(err) }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperFetch = "func _fetch(url string, opts map[string]any) any {\n" +
+		"    method := \"GET\"\n" +
+		"    if opts != nil {\n" +
+		"        if m, ok := opts[\"method\"].(string); ok {\n" +
+		"            method = m\n" +
+		"        }\n" +
+		"    }\n" +
+		"    var body io.Reader\n" +
+		"    if opts != nil {\n" +
+		"        if b, ok := opts[\"body\"]; ok {\n" +
+		"            data, err := json.Marshal(b)\n" +
+		"            if err != nil { panic(err) }\n" +
+		"            body = bytes.NewReader(data)\n" +
+		"        }\n" +
+		"    }\n" +
+		"    u, err := neturl.Parse(url)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    if u.Scheme == \"file\" || u.Scheme == \"\" {\n" +
+		"        data, err := os.ReadFile(u.Path)\n" +
+		"        if err != nil { panic(err) }\n" +
+		"        var out any\n" +
+		"        if err := json.Unmarshal(data, &out); err != nil { panic(err) }\n" +
+		"        return out\n" +
+		"    }\n" +
+		"    if opts != nil {\n" +
+		"        if q, ok := opts[\"query\"]; ok {\n" +
+		"            vals := u.Query()\n" +
+		"            for k, v := range _toAnyMap(q) {\n" +
+		"                vals.Set(k, fmt.Sprint(v))\n" +
+		"            }\n" +
+		"            u.RawQuery = vals.Encode()\n" +
+		"        }\n" +
+		"    }\n" +
+		"    req, err := http.NewRequest(method, u.String(), body)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    if opts != nil {\n" +
+		"        if hs, ok := opts[\"headers\"]; ok {\n" +
+		"            for k, v := range _toAnyMap(hs) {\n" +
+		"                if s, ok := v.(string); ok {\n" +
+		"                    req.Header.Set(k, s)\n" +
+		"                }\n" +
+		"            }\n" +
+		"        }\n" +
+		"    }\n" +
+		"    client := http.DefaultClient\n" +
+		"    if opts != nil {\n" +
+		"        if t, ok := opts[\"timeout\"]; ok {\n" +
+		"            switch v := t.(type) {\n" +
+		"            case int:\n" +
+		"                client = &http.Client{Timeout: time.Duration(v) * time.Second}\n" +
+		"            case int64:\n" +
+		"                client = &http.Client{Timeout: time.Duration(v) * time.Second}\n" +
+		"            case float64:\n" +
+		"                client = &http.Client{Timeout: time.Duration(v * float64(time.Second))}\n" +
+		"            case float32:\n" +
+		"                client = &http.Client{Timeout: time.Duration(float64(v) * float64(time.Second))}\n" +
+		"            }\n" +
+		"        }\n" +
+		"    }\n" +
+		"    resp, err := client.Do(req)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    defer resp.Body.Close()\n" +
+		"    data, err := io.ReadAll(resp.Body)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    var out any\n" +
+		"    if err := json.Unmarshal(data, &out); err != nil { panic(err) }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperToAnyMap = "func _toAnyMap(m any) map[string]any {\n" +
+		"    switch v := m.(type) {\n" +
+		"    case map[string]any:\n" +
+		"        return v\n" +
+		"    case map[string]string:\n" +
+		"        out := make(map[string]any, len(v))\n" +
+		"        for k, vv := range v {\n" +
+		"            out[k] = vv\n" +
+		"        }\n" +
+		"        return out\n" +
+		"    default:\n" +
+		"        return nil\n" +
+		"    }\n" +
+		"}\n"
+
+	helperToAnySlice = "func _toAnySlice[T any](s []T) []any {\n" +
+		"    out := []any{}\n" +
+		"    for _, v := range s { out = append(out, v) }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperConvSlice = "func _convSlice[T any, U any](s []T) []U {\n" +
+		"    out := []U{}\n" +
+		"    for _, v := range s { out = append(out, any(v).(U)) }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperContains = "func _contains(c any, v any) bool {\n" +
+		"    switch s := c.(type) {\n" +
+		"    case string:\n" +
+		"        return strings.Contains(s, fmt.Sprint(v))\n" +
+		"    case map[string]any:\n" +
+		"        _, ok := s[fmt.Sprint(v)]\n" +
+		"        return ok\n" +
+		"    }\n" +
+		"    rv := reflect.ValueOf(c)\n" +
+		"    if rv.Kind() == reflect.Slice || rv.Kind() == reflect.Array {\n" +
+		"        for i := 0; i < rv.Len(); i++ {\n" +
+		"            if _equal(rv.Index(i).Interface(), v) { return true }\n" +
+		"        }\n" +
+		"        return false\n" +
+		"    }\n" +
+		"    return false\n" +
+		"}\n"
+
+	helperUnionAll = "func _union_all[T any](a, b []T) []T {\n" +
+		"    res := make([]T, 0, len(a)+len(b))\n" +
+		"    res = append(res, a...)\n" +
+		"    res = append(res, b...)\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperUnion = "func _union[T any](a, b []T) []T {\n" +
+		"    res := append([]T{}, a...)\n" +
+		"    for _, it := range b {\n" +
+		"        found := false\n" +
+		"        for _, v := range res {\n" +
+		"            if _equal(v, it) { found = true; break }\n" +
+		"        }\n" +
+		"        if !found { res = append(res, it) }\n" +
+		"    }\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperConcat = "func _concat[T any](a, b []T) []T {\n" +
+		"    res := make([]T, 0, len(a)+len(b))\n" +
+		"    res = append(res, a...)\n" +
+		"    res = append(res, b...)\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperReverseSlice = "func _reverseSlice[T any](s []T) []T {\n" +
+		"    out := append([]T{}, s...)\n" +
+		"    for i, j := 0, len(out)-1; i < j; i, j = i+1, j-1 {\n" +
+		"        out[i], out[j] = out[j], out[i]\n" +
+		"    }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperReverseString = "func _reverseString(s string) string {\n" +
+		"    r := []rune(s)\n" +
+		"    for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {\n" +
+		"        r[i], r[j] = r[j], r[i]\n" +
+		"    }\n" +
+		"    return string(r)\n" +
+		"}\n"
+
+	helperReduce = "func _reduce[T any](src []T, fn func(T, T) T, init T) T {\n" +
+		"    acc := init\n" +
+		"    for _, v := range src {\n" +
+		"        acc = fn(acc, v)\n" +
+		"    }\n" +
+		"    return acc\n" +
+		"}\n"
+
+	helperLower = "func _lower(v any) string {\n" +
+		"    if s, ok := v.(string); ok { return strings.ToLower(s) }\n" +
+		"    return strings.ToLower(fmt.Sprint(v))\n" +
+		"}\n"
+
+	helperUpper = "func _upper(v any) string {\n" +
+		"    if s, ok := v.(string); ok { return strings.ToUpper(s) }\n" +
+		"    return strings.ToUpper(fmt.Sprint(v))\n" +
+		"}\n"
+
+	helperExcept = "func _except[T any](a, b []T) []T {\n" +
+		"    res := []T{}\n" +
+		"    for _, x := range a {\n" +
+		"        keep := true\n" +
+		"        for _, y := range b {\n" +
+		"            if _equal(x, y) { keep = false; break }\n" +
+		"        }\n" +
+		"        if keep { res = append(res, x) }\n" +
+		"    }\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperIntersect = "func _intersect[T any](a, b []T) []T {\n" +
+		"    res := []T{}\n" +
+		"    for _, x := range a {\n" +
+		"        inB := false\n" +
+		"        for _, y := range b { if _equal(x, y) { inB = true; break } }\n" +
+		"        if inB {\n" +
+		"            exists := false\n" +
+		"            for _, r := range res { if _equal(x, r) { exists = true; break } }\n" +
+		"            if !exists { res = append(res, x) }\n" +
+		"        }\n" +
+		"    }\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperCast = "func _cast[T any](v any) T {\n" +
+		"    if tv, ok := v.(T); ok { return tv }\n" +
+		"    var out T\n" +
+		"    switch any(out).(type) {\n" +
+		"    case int:\n" +
+		"        switch vv := v.(type) {\n" +
+		"        case int:\n" +
+		"            return any(vv).(T)\n" +
+		"        case float64:\n" +
+		"            return any(int(vv)).(T)\n" +
+		"        case float32:\n" +
+		"            return any(int(vv)).(T)\n" +
+		"        }\n" +
+		"    case float64:\n" +
+		"        switch vv := v.(type) {\n" +
+		"        case int:\n" +
+		"            return any(float64(vv)).(T)\n" +
+		"        case float64:\n" +
+		"            return any(vv).(T)\n" +
+		"        case float32:\n" +
+		"            return any(float64(vv)).(T)\n" +
+		"        }\n" +
+		"    case float32:\n" +
+		"        switch vv := v.(type) {\n" +
+		"        case int:\n" +
+		"            return any(float32(vv)).(T)\n" +
+		"        case float64:\n" +
+		"            return any(float32(vv)).(T)\n" +
+		"        case float32:\n" +
+		"            return any(vv).(T)\n" +
+		"        }\n" +
+		"    }\n" +
+		"    if m, ok := v.(map[any]any); ok {\n" +
+		"        v = _convertMapAny(m)\n" +
+		"    }\n" +
+		"    data, err := json.Marshal(v)\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    if err := json.Unmarshal(data, &out); err != nil { panic(err) }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperConvertMapAny = "func _convertMapAny(m map[any]any) map[string]any {\n" +
+		"    out := make(map[string]any, len(m))\n" +
+		"    for k, v := range m {\n" +
+		"        key := fmt.Sprint(k)\n" +
+		"        if sub, ok := v.(map[any]any); ok {\n" +
+		"            out[key] = _convertMapAny(sub)\n" +
+		"        } else {\n" +
+		"            out[key] = v\n" +
+		"        }\n" +
+		"    }\n" +
+		"    return out\n" +
+		"}\n"
+
+	helperEqual = "func _equal(a, b any) bool {\n" +
+		"    av := reflect.ValueOf(a)\n" +
+		"    bv := reflect.ValueOf(b)\n" +
+		"    if av.Kind() == reflect.Slice && bv.Kind() == reflect.Slice {\n" +
+		"        if av.Len() != bv.Len() { return false }\n" +
+		"        for i := 0; i < av.Len(); i++ {\n" +
+		"            if !_equal(av.Index(i).Interface(), bv.Index(i).Interface()) { return false }\n" +
+		"        }\n" +
+		"        return true\n" +
+		"    }\n" +
+		"    if av.Kind() == reflect.Map && bv.Kind() == reflect.Map {\n" +
+		"        if av.Len() != bv.Len() { return false }\n" +
+		"        for _, k := range av.MapKeys() {\n" +
+		"            bvVal := bv.MapIndex(k)\n" +
+		"            if !bvVal.IsValid() { return false }\n" +
+		"            if !_equal(av.MapIndex(k).Interface(), bvVal.Interface()) { return false }\n" +
+		"        }\n" +
+		"        return true\n" +
+		"    }\n" +
+		"    if (av.Kind() == reflect.Int || av.Kind() == reflect.Int64 || av.Kind() == reflect.Float64) &&\n" +
+		"       (bv.Kind() == reflect.Int || bv.Kind() == reflect.Int64 || bv.Kind() == reflect.Float64) {\n" +
+		"        return av.Convert(reflect.TypeOf(float64(0))).Float() == bv.Convert(reflect.TypeOf(float64(0))).Float()\n" +
+		"    }\n" +
+		"    return reflect.DeepEqual(a, b)\n" +
+		"}\n"
+
+	helperToMapSlice = "func _toMapSlice(v any) ([]map[string]any, bool) {\n" +
+		"    switch rows := v.(type) {\n" +
+		"    case []map[string]any:\n" +
+		"        return rows, true\n" +
+		"    case []any:\n" +
+		"        out := make([]map[string]any, len(rows))\n" +
+		"        for i, item := range rows {\n" +
+		"            m, ok := item.(map[string]any)\n" +
+		"            if !ok { return nil, false }\n" +
+		"            out[i] = m\n" +
+		"        }\n" +
+		"        return out, true\n" +
+		"    }\n" +
+		"    rv := reflect.ValueOf(v)\n" +
+		"    if rv.Kind() == reflect.Slice {\n" +
+		"        out := make([]map[string]any, rv.Len())\n" +
+		"        for i := 0; i < rv.Len(); i++ {\n" +
+		"            b, err := json.Marshal(rv.Index(i).Interface())\n" +
+		"            if err != nil { return nil, false }\n" +
+		"            var m map[string]any\n" +
+		"            if err := json.Unmarshal(b, &m); err != nil { return nil, false }\n" +
+		"            out[i] = m\n" +
+		"        }\n" +
+		"        return out, true\n" +
+		"    }\n" +
+		"    return nil, false\n" +
+		"}\n"
+
+	helperLoad = "func _load(path string, opts map[string]any) []map[string]any {\n" +
+		"    format := \"csv\"\n" +
+		"    header := false\n" +
+		"    delim := ','\n" +
+		"    if opts != nil {\n" +
+		"        if f, ok := opts[\"format\"].(string); ok { format = f }\n" +
+		"        if h, ok := opts[\"header\"].(bool); ok { header = h }\n" +
+		"        if d, ok := opts[\"delimiter\"].(string); ok && len(d) > 0 { delim = rune(d[0]) }\n" +
+		"    }\n" +
+		"    var rows []map[string]any\n" +
+		"    var err error\n" +
+		"    switch format {\n" +
+		"    case \"jsonl\":\n" +
+		"        if path == \"\" || path == \"-\" { rows, err = data.LoadJSONLReader(os.Stdin) } else { rows, err = data.LoadJSONL(path) }\n" +
+		"    case \"json\":\n" +
+		"        if path == \"\" || path == \"-\" { rows, err = data.LoadJSONReader(os.Stdin) } else { rows, err = data.LoadJSON(path) }\n" +
+		"    case \"yaml\":\n" +
+		"        if path == \"\" || path == \"-\" { rows, err = data.LoadYAMLReader(os.Stdin) } else { rows, err = data.LoadYAML(path) }\n" +
+		"    case \"tsv\":\n" +
+		"        delim = '\t'\n" +
+		"        fallthrough\n" +
+		"    default:\n" +
+		"        if path == \"\" || path == \"-\" { rows, err = data.LoadCSVReader(os.Stdin, header, delim) } else { rows, err = data.LoadCSV(path, header, delim) }\n" +
+		"    }\n" +
+		"    if err != nil { panic(err) }\n" +
+		"    return rows\n" +
+		"}\n"
+
+	helperSave = "func _save(src any, path string, opts map[string]any) {\n" +
+		"    rows, ok := _toMapSlice(src)\n" +
+		"    if !ok { panic(\"save source must be list of maps\") }\n" +
+		"    format := \"csv\"\n" +
+		"    header := false\n" +
+		"    delim := ','\n" +
+		"    if opts != nil {\n" +
+		"        if f, ok := opts[\"format\"].(string); ok { format = f }\n" +
+		"        if h, ok := opts[\"header\"].(bool); ok { header = h }\n" +
+		"        if d, ok := opts[\"delimiter\"].(string); ok && len(d) > 0 { delim = rune(d[0]) }\n" +
+		"    }\n" +
+		"    var err error\n" +
+		"    switch format {\n" +
+		"    case \"jsonl\":\n" +
+		"        if path == \"\" || path == \"-\" { err = data.SaveJSONLWriter(rows, os.Stdout) } else { err = data.SaveJSONL(rows, path) }\n" +
+		"    case \"json\":\n" +
+		"        if path == \"\" || path == \"-\" { err = data.SaveJSONWriter(rows, os.Stdout) } else { err = data.SaveJSON(rows, path) }\n" +
+		"    case \"yaml\":\n" +
+		"        if path == \"\" || path == \"-\" { err = data.SaveYAMLWriter(rows, os.Stdout) } else { err = data.SaveYAML(rows, path) }\n" +
+		"    case \"tsv\":\n" +
+		"        delim = '\t'\n" +
+		"        fallthrough\n" +
+		"    default:\n" +
+		"        if path == \"\" || path == \"-\" { err = data.SaveCSVWriter(rows, os.Stdout, header, delim) } else { err = data.SaveCSV(rows, path, header, delim) }\n" +
+		"    }\n" +
+		"    if err != nil { panic(err) }\n" +
+		"}\n"
+
+	helperQuery = "type _joinSpec struct { items []any; on func(...any) bool; left bool; right bool }\n" +
+		"type _queryOpts struct { selectFn func(...any) any; where func(...any) bool; sortKey func(...any) any; skip int; take int }\n" +
+		"func _query(src []any, joins []_joinSpec, opts _queryOpts) []any {\n" +
+		"    items := make([][]any, len(src))\n" +
+		"    for i, v := range src { items[i] = []any{v} }\n" +
+		"    for _, j := range joins {\n" +
+		"        joined := [][]any{}\n" +
+		"        if j.right && j.left {\n" +
+		"            matched := make([]bool, len(j.items))\n" +
+		"            for _, left := range items {\n" +
+		"                m := false\n" +
+		"                for ri, right := range j.items {\n" +
+		"                    keep := true\n" +
+		"                    if j.on != nil { args := append(append([]any(nil), left...), right); keep = j.on(args...) }\n" +
+		"                    if !keep { continue }\n" +
+		"                    m = true; matched[ri] = true\n" +
+		"                    joined = append(joined, append(append([]any(nil), left...), right))\n" +
+		"                }\n" +
+		"                if !m { joined = append(joined, append(append([]any(nil), left...), nil)) }\n" +
+		"            }\n" +
+		"            for ri, right := range j.items {\n" +
+		"                if !matched[ri] { undef := make([]any, len(items[0])); joined = append(joined, append(undef, right)) }\n" +
+		"            }\n" +
+		"        } else if j.right {\n" +
+		"            for _, right := range j.items {\n" +
+		"                m := false\n" +
+		"                for _, left := range items {\n" +
+		"                    keep := true\n" +
+		"                    if j.on != nil { args := append(append([]any(nil), left...), right); keep = j.on(args...) }\n" +
+		"                    if !keep { continue }\n" +
+		"                    m = true; joined = append(joined, append(append([]any(nil), left...), right))\n" +
+		"                }\n" +
+		"                if !m { undef := make([]any, len(items[0])); joined = append(joined, append(undef, right)) }\n" +
+		"            }\n" +
+		"        } else {\n" +
+		"            for _, left := range items {\n" +
+		"                m := false\n" +
+		"                for _, right := range j.items {\n" +
+		"                    keep := true\n" +
+		"                    if j.on != nil { args := append(append([]any(nil), left...), right); keep = j.on(args...) }\n" +
+		"                    if !keep { continue }\n" +
+		"                    m = true; joined = append(joined, append(append([]any(nil), left...), right))\n" +
+		"                }\n" +
+		"                if j.left && !m { joined = append(joined, append(append([]any(nil), left...), nil)) }\n" +
+		"            }\n" +
+		"        }\n" +
+		"        items = joined\n" +
+		"    }\n" +
+		"    if opts.where != nil {\n" +
+		"        filtered := [][]any{}\n" +
+		"        for _, r := range items { if opts.where(r...) { filtered = append(filtered, r) } }\n" +
+		"        items = filtered\n" +
+		"    }\n" +
+		"    if opts.sortKey != nil {\n" +
+		"        type pair struct { item []any; key any }\n" +
+		"        pairs := make([]pair, len(items))\n" +
+		"        for i, it := range items { pairs[i] = pair{it, opts.sortKey(it...)} }\n" +
+		"        sort.Slice(pairs, func(i, j int) bool {\n" +
+		"            a, b := pairs[i].key, pairs[j].key\n" +
+		"            switch av := a.(type) {\n" +
+		"            case int:\n" +
+		"                switch bv := b.(type) { case int: return av < bv; case float64: return float64(av) < bv }\n" +
+		"            case float64:\n" +
+		"                switch bv := b.(type) { case int: return av < float64(bv); case float64: return av < bv }\n" +
+		"            case string:\n" +
+		"                bs, _ := b.(string); return av < bs\n" +
+		"            }\n" +
+		"            return fmt.Sprint(a) < fmt.Sprint(b)\n" +
+		"        })\n" +
+		"        for i, p := range pairs { items[i] = p.item }\n" +
+		"    }\n" +
+		"    if opts.skip >= 0 { if opts.skip < len(items) { items = items[opts.skip:] } else { items = [][]any{} } }\n" +
+		"    if opts.take >= 0 { if opts.take < len(items) { items = items[:opts.take] } }\n" +
+		"    res := make([]any, len(items))\n" +
+		"    for i, r := range items { res[i] = opts.selectFn(r...) }\n" +
+		"    return res\n" +
+		"}\n"
+
+	helperPaginate = "func _paginate[T any](src []T, skip, take int) []T {\n" +
+		"    if skip > 0 {\n" +
+		"        if skip < len(src) { src = src[skip:] } else { return []T{} }\n" +
+		"    }\n" +
+		"    if take >= 0 && take < len(src) { src = src[:take] }\n" +
+		"    return src\n" +
+		"}\n"
+)
+
+var helperMap = map[string]string{
+	"_indexString":   helperIndexString,
+	"_sliceString":   helperSliceString,
+	"_count":         helperCount,
+	"_exists":        helperExists,
+	"_avg":           helperAvg,
+	"_sum":           helperSum,
+	"_min":           helperMin,
+	"_max":           helperMax,
+	"_minOrdered":    helperMinOrdered,
+	"_maxOrdered":    helperMaxOrdered,
+	"_avgOrdered":    helperAvgOrdered,
+	"_sumOrdered":    helperSumOrdered,
+	"_firstSlice":    helperFirstSlice,
+	"_first":         helperFirst,
+	"_input":         helperInput,
+	"_genText":       helperGenText,
+	"_genEmbed":      helperGenEmbed,
+	"_genStruct":     helperGenStruct,
+	"_fetch":         helperFetch,
+	"_toAnyMap":      helperToAnyMap,
+	"_toAnySlice":    helperToAnySlice,
+	"_convSlice":     helperConvSlice,
+	"_contains":      helperContains,
+	"_union_all":     helperUnionAll,
+	"_union":         helperUnion,
+	"_concat":        helperConcat,
+	"_reduce":        helperReduce,
+	"_reverseSlice":  helperReverseSlice,
+	"_reverseString": helperReverseString,
+	"_lower":         helperLower,
+	"_upper":         helperUpper,
+	"_except":        helperExcept,
+	"_intersect":     helperIntersect,
+	"_cast":          helperCast,
+	"_convertMapAny": helperConvertMapAny,
+	"_equal":         helperEqual,
+	"_query":         helperQuery,
+	"_paginate":      helperPaginate,
+	"_load":          helperLoad,
+	"_save":          helperSave,
+	"_toMapSlice":    helperToMapSlice,
+}
+
+func (c *Compiler) use(name string) {
+	c.helpers[name] = true
+	if name == "_cast" {
+		c.imports["encoding/json"] = true
+		c.imports["fmt"] = true
+		c.helpers["_convertMapAny"] = true
+	}
+	if name == "_toMapSlice" {
+		c.imports["encoding/json"] = true
+		c.imports["reflect"] = true
+	}
+	if name == "_lower" || name == "_upper" {
+		c.imports["fmt"] = true
+		c.imports["strings"] = true
+	}
+	if name == "_contains" {
+		c.imports["fmt"] = true
+		c.imports["strings"] = true
+		c.imports["reflect"] = true
+		c.helpers["_equal"] = true
+	}
+	if name == "_minOrdered" || name == "_maxOrdered" || name == "_avgOrdered" || name == "_sumOrdered" {
+		c.imports["golang.org/x/exp/constraints"] = true
+	}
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
@@ -0,0 +1,157 @@
+//go:build archived
+
+package gocode
+
+import (
+	"bytes"
+	"fmt"
+	"go/format"
+	"os"
+	"os/exec"
+	"path/filepath"
+	"runtime"
+
+	"golang.org/x/tools/imports"
+)
+
+// EnsureMochi builds the Mochi command and returns its path. It is used by
+// benchmarks to compile and run programs.
+func EnsureMochi() (string, error) {
+	if path, err := exec.LookPath("mochi"); err == nil {
+		return path, nil
+	}
+	fmt.Println("🔧 Mochi not found, building...")
+	home := os.Getenv("HOME")
+	if home == "" {
+		return "", fmt.Errorf("HOME not set")
+	}
+	out := filepath.Join(home, "bin", "mochi")
+	if runtime.GOOS == "windows" {
+		out += ".exe"
+	}
+	if err := os.MkdirAll(filepath.Dir(out), 0755); err != nil {
+		return "", err
+	}
+	cmd := exec.Command("go", "build", "-o", out, "./cmd/mochi")
+	cmd.Stdout = os.Stdout
+	cmd.Stderr = os.Stderr
+	if err := cmd.Run(); err != nil {
+		return "", err
+	}
+	return out, nil
+}
+
+// EnsureGo verifies that the Go toolchain is installed. If missing, it attempts
+// a best-effort installation using the platform's package manager.
+func EnsureGo() error {
+	if _, err := exec.LookPath("go"); err == nil {
+		return nil
+	}
+	switch runtime.GOOS {
+	case "darwin":
+		if _, err := exec.LookPath("brew"); err == nil {
+			fmt.Println("\U0001F527 Installing Go via Homebrew...")
+			cmd := exec.Command("brew", "install", "go")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			_ = cmd.Run()
+		}
+	case "linux":
+		if _, err := exec.LookPath("apt-get"); err == nil {
+			fmt.Println("\U0001F527 Installing Go...")
+			cmd := exec.Command("apt-get", "update")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			if err := cmd.Run(); err != nil {
+				return err
+			}
+			cmd = exec.Command("apt-get", "install", "-y", "golang")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			_ = cmd.Run()
+		}
+	case "windows":
+		if _, err := exec.LookPath("choco"); err == nil {
+			fmt.Println("\U0001F527 Installing Go via Chocolatey...")
+			cmd := exec.Command("choco", "install", "-y", "golang")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			_ = cmd.Run()
+		} else if _, err := exec.LookPath("scoop"); err == nil {
+			fmt.Println("\U0001F527 Installing Go via Scoop...")
+			cmd := exec.Command("scoop", "install", "go")
+			cmd.Stdout = os.Stdout
+			cmd.Stderr = os.Stderr
+			_ = cmd.Run()
+		}
+	}
+	if _, err := exec.LookPath("go"); err == nil {
+		return nil
+	}
+	return fmt.Errorf("go not found")
+}
+
+// EnsureGopls installs gopls if it is not present in PATH.
+// It requires the Go toolchain to be available.
+func EnsureGopls() error {
+	if _, err := exec.LookPath("gopls"); err == nil {
+		return nil
+	}
+	if err := EnsureGo(); err != nil {
+		return err
+	}
+	fmt.Println("\U0001F527 Installing gopls...")
+	cmd := exec.Command("go", "install", "golang.org/x/tools/gopls@latest")
+	cmd.Stdout = os.Stdout
+	cmd.Stderr = os.Stderr
+	_ = cmd.Run()
+	if _, err := exec.LookPath("gopls"); err == nil {
+		return nil
+	}
+	return fmt.Errorf("gopls not found")
+}
+
+// FormatGo formats the provided Go source. It first uses the standard library
+// formatter and then, if available, attempts to run `goimports` or `gofmt` for
+// additional cleanup. The input is returned with a trailing newline.
+func FormatGo(src []byte) []byte {
+	if out, err := format.Source(src); err == nil {
+		src = out
+	}
+	if path, err := exec.LookPath("goimports"); err == nil {
+		cmd := exec.Command(path)
+		cmd.Stdin = bytes.NewReader(src)
+		var out bytes.Buffer
+		cmd.Stdout = &out
+		if err := cmd.Run(); err == nil {
+			src = out.Bytes()
+		}
+	} else if out, err := imports.Process("", src, nil); err == nil {
+		src = out
+	} else if path, err := exec.LookPath("gofmt"); err == nil {
+		cmd := exec.Command(path)
+		cmd.Stdin = bytes.NewReader(src)
+		var out bytes.Buffer
+		cmd.Stdout = &out
+		if err := cmd.Run(); err == nil {
+			src = out.Bytes()
+		}
+	}
+	if len(src) > 0 && src[len(src)-1] != '\n' {
+		src = append(src, '\n')
+	}
+	return src
+}
+
+// EnsureFormatter verifies that either `gofmt` or `goimports` is available so
+// generated Go code can be nicely formatted. It does not fail if neither tool is
+// present but returns an error for informational purposes.
+func EnsureFormatter() error {
+	if _, err := exec.LookPath("gofmt"); err == nil {
+		return nil
+	}
+	if _, err := exec.LookPath("goimports"); err == nil {
+		return nil
+	}
+	return fmt.Errorf("gofmt or goimports not found")
+}
---FILE---
@@ -0,0 +1,582 @@
+//go:build archived
+
+package gocode
+
+import (
+	"fmt"
+	"sort"
+
+	"mochi/parser"
+	"mochi/types"
+)
+
+func analyzeVarUsage(stmts []*parser.Statement) map[any]bool {
+	usage := make(map[any]bool)
+	for i, s := range stmts {
+		var name string
+		var key any
+		switch {
+		case s.Let != nil:
+			name = s.Let.Name
+			key = s.Let
+		case s.Var != nil:
+			name = s.Var.Name
+			key = s.Var
+		}
+		if key != nil {
+			used := false
+			for j := i + 1; j < len(stmts); j++ {
+				if stmtReadsVar(stmts[j], name) {
+					used = true
+					break
+				}
+			}
+			usage[key] = used
+		}
+	}
+	return usage
+}
+
+func (c *Compiler) compileStmtList(stmts []*parser.Statement) error {
+	old := c.varUsage
+	c.varUsage = analyzeVarUsage(stmts)
+	for _, s := range stmts {
+		if err := c.compileStmt(s); err != nil {
+			c.varUsage = old
+			return err
+		}
+	}
+	c.varUsage = old
+	return nil
+}
+
+func (c *Compiler) varUsed(stmt any) bool {
+	if c.varUsage == nil {
+		return true
+	}
+	if u, ok := c.varUsage[stmt]; ok {
+		return u
+	}
+	return true
+}
+
+func (c *Compiler) compileTypeDecls(prog *parser.Program) error {
+	for _, s := range prog.Statements {
+		if s.Type != nil {
+			if err := c.compileTypeDecl(s.Type); err != nil {
+				return err
+			}
+			c.writeln("")
+		}
+	}
+	return nil
+}
+
+func (c *Compiler) compileFunDecls(prog *parser.Program) error {
+	for _, s := range prog.Statements {
+		if s.Fun != nil {
+			if err := c.compileFunStmt(s.Fun); err != nil {
+				return err
+			}
+			c.writeln("")
+		}
+	}
+	return nil
+}
+
+func (c *Compiler) compileTestBlocks(prog *parser.Program) error {
+	for _, s := range prog.Statements {
+		if s.Test != nil {
+			if err := c.compileTestBlock(s.Test); err != nil {
+				return err
+			}
+			c.writeln("")
+		}
+	}
+	return nil
+}
+
+func (c *Compiler) compileMainFunc(prog *parser.Program) error {
+	hasTests := hasTest(prog)
+	// Emit declarations for variables referenced by later test blocks and
+	// initialise them inside main. Initialising complex expressions at the
+	// package level can produce invalid Go code (e.g. loops outside of
+	// functions).
+	initAssigns := []*parser.AssignStmt{}
+	for i, s := range prog.Statements {
+		if s.Let == nil && s.Var == nil {
+			continue
+		}
+		if hasLaterTest(prog, i) {
+			if err := c.compileGlobalVarDecl(s); err != nil {
+				return err
+			}
+			if s.Let != nil && s.Let.Value != nil {
+				initAssigns = append(initAssigns, &parser.AssignStmt{Name: s.Let.Name, Value: s.Let.Value})
+			}
+			if s.Var != nil && s.Var.Value != nil {
+				initAssigns = append(initAssigns, &parser.AssignStmt{Name: s.Var.Name, Value: s.Var.Value})
+			}
+		}
+	}
+
+	c.writeln("func main() {")
+	c.indent++
+	if hasTests {
+		c.writeln("failures := 0")
+	}
+	if len(c.externObjects) > 0 {
+		c.imports["mochi/runtime/ffi/extern"] = true
+		names := make([]string, 0, len(c.externObjects))
+		for name := range c.externObjects {
+			names = append(names, name)
+		}
+		sort.Strings(names)
+		for _, name := range names {
+			c.writeln(fmt.Sprintf("if _, ok := extern.Get(%q); !ok { panic(\"extern object not registered: %s\") }", name, name))
+		}
+	}
+	for _, a := range initAssigns {
+		if err := c.compileAssign(a); err != nil {
+			return err
+		}
+	}
+	body := []*parser.Statement{}
+	for i, s := range prog.Statements {
+		if s.Fun != nil || s.Test != nil {
+			continue
+		}
+		if (s.Let != nil || s.Var != nil) && hasLaterTest(prog, i) {
+			continue
+		}
+		body = append(body, s)
+	}
+	if err := c.compileStmtList(body); err != nil {
+		return err
+	}
+	for _, s := range prog.Statements {
+		if s.Test != nil {
+			name := "test_" + sanitizeName(s.Test.Name)
+			if hasTests {
+				c.writeln("{")
+				c.indent++
+				c.writeln(fmt.Sprintf("printTestStart(%q)", s.Test.Name))
+				c.writeln("start := time.Now()")
+				c.writeln("var failed error")
+				c.writeln("func() {")
+				c.indent++
+				c.writeln("defer func() { if r := recover(); r != nil { failed = fmt.Errorf(\"%v\", r) } }()")
+				c.writeln(fmt.Sprintf("%s()", name))
+				c.indent--
+				c.writeln("}()")
+				c.writeln("if failed != nil {")
+				c.indent++
+				c.writeln("failures++")
+				c.writeln("printTestFail(failed, time.Since(start))")
+				c.indent--
+				c.writeln("} else {")
+				c.indent++
+				c.writeln("printTestPass(time.Since(start))")
+				c.indent--
+				c.writeln("}")
+				c.indent--
+				c.writeln("}")
+			} else {
+				c.writeln(fmt.Sprintf("%s()", name))
+			}
+		}
+	}
+	if hasTests {
+		c.writeln("if failures > 0 {")
+		c.indent++
+		c.writeln("fmt.Printf(\"\\n[FAIL] %d test(s) failed.\\n\", failures)")
+		c.indent--
+		c.writeln("}")
+	}
+	if c.usesHandlers {
+		for _, dn := range c.handlerDones {
+			c.writeln(fmt.Sprintf("<-%s", dn))
+		}
+		for _, sn := range c.streams {
+			c.writeln(fmt.Sprintf("%s.Close()", sn))
+		}
+	}
+	c.indent--
+	c.writeln("}")
+	return nil
+}
+
+// compileGlobalVarDecl emits a package-level variable declaration without
+// initialisation. The actual value will be assigned inside main.
+func (c *Compiler) compileGlobalVarDecl(s *parser.Statement) error {
+	switch {
+	case s.Let != nil:
+		name := sanitizeName(s.Let.Name)
+		var t types.Type = types.AnyType{}
+		if c.env != nil {
+			if s.Let.Type != nil {
+				t = c.resolveTypeRef(s.Let.Type)
+			} else if s.Let.Value != nil {
+				t = c.inferExprType(s.Let.Value)
+				if ll := s.Let.Value.Binary.Left.Value.Target.List; ll != nil {
+					if st, ok := c.inferStructFromList(ll, s.Let.Name); ok {
+						t = types.ListType{Elem: st}
+						c.env.SetStruct(st.Name, st)
+						c.compileStructType(st)
+					}
+				}
+			} else if old, err := c.env.GetVar(s.Let.Name); err == nil {
+				t = old
+			}
+			c.env.SetVar(s.Let.Name, t, false)
+		}
+		c.writeln(fmt.Sprintf("var %s %s", name, goType(t)))
+		if !c.varUsed(s.Let) {
+			c.writeln(fmt.Sprintf("_ = %s", name))
+		}
+	case s.Var != nil:
+		name := sanitizeName(s.Var.Name)
+		var t types.Type = types.AnyType{}
+		if c.env != nil {
+			if s.Var.Type != nil {
+				t = c.resolveTypeRef(s.Var.Type)
+			} else if s.Var.Value != nil {
+				t = c.inferExprTypeHint(s.Var.Value, t)
+				if ll := s.Var.Value.Binary.Left.Value.Target.List; ll != nil {
+					if st, ok := c.inferStructFromList(ll, s.Var.Name); ok {
+						t = types.ListType{Elem: st}
+						c.env.SetStruct(st.Name, st)
+						c.compileStructType(st)
+					}
+				}
+			} else if old, err := c.env.GetVar(s.Var.Name); err == nil {
+				t = old
+			}
+			c.env.SetVar(s.Var.Name, t, true)
+		}
+		c.writeln(fmt.Sprintf("var %s %s", name, goType(t)))
+		if !c.varUsed(s.Var) {
+			c.writeln(fmt.Sprintf("_ = %s", name))
+		}
+	}
+	return nil
+}
+
+func hasLaterTest(prog *parser.Program, idx int) bool {
+	for _, s := range prog.Statements[idx+1:] {
+		if s.Test != nil {
+			return true
+		}
+	}
+	return false
+}
+
+func exprUsesVarFun(fn *parser.FunExpr, name string) bool {
+	for _, s := range fn.BlockBody {
+		if stmtUsesVar(s, name) {
+			return true
+		}
+	}
+	if fn.ExprBody != nil && exprUsesVar(fn.ExprBody, name) {
+		return true
+	}
+	return false
+}
+
+func stmtUsesVar(s *parser.Statement, name string) bool {
+	switch {
+	case s.Let != nil:
+		if s.Let.Name == name {
+			return true
+		}
+		return exprUsesVar(s.Let.Value, name)
+	case s.Var != nil:
+		if s.Var.Name == name {
+			return true
+		}
+		return exprUsesVar(s.Var.Value, name)
+	case s.Assign != nil:
+		if s.Assign.Name == name {
+			return true
+		}
+		return exprUsesVar(s.Assign.Value, name)
+	case s.Expr != nil:
+		return exprUsesVar(s.Expr.Expr, name)
+	case s.Return != nil:
+		return exprUsesVar(s.Return.Value, name)
+	case s.If != nil:
+		if exprUsesVar(s.If.Cond, name) {
+			return true
+		}
+		for _, t := range s.If.Then {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+		if s.If.ElseIf != nil {
+			if stmtUsesVar(&parser.Statement{If: s.If.ElseIf}, name) {
+				return true
+			}
+		}
+		for _, t := range s.If.Else {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+	case s.For != nil:
+		if exprUsesVar(s.For.Source, name) || exprUsesVar(s.For.RangeEnd, name) {
+			return true
+		}
+		for _, t := range s.For.Body {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+	case s.While != nil:
+		if exprUsesVar(s.While.Cond, name) {
+			return true
+		}
+		for _, t := range s.While.Body {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+	case s.Test != nil:
+		for _, t := range s.Test.Body {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+	case s.Fun != nil:
+		for _, t := range s.Fun.Body {
+			if stmtUsesVar(t, name) {
+				return true
+			}
+		}
+	}
+	return false
+}
+
+func stmtReadsVar(s *parser.Statement, name string) bool {
+	switch {
+	case s.Let != nil:
+		return exprUsesVar(s.Let.Value, name)
+	case s.Var != nil:
+		return exprUsesVar(s.Var.Value, name)
+	case s.Assign != nil:
+		if exprUsesVar(s.Assign.Value, name) {
+			return true
+		}
+		for _, idx := range s.Assign.Index {
+			if exprUsesVar(idx.Start, name) || exprUsesVar(idx.End, name) {
+				return true
+			}
+		}
+		return false
+	case s.Expr != nil:
+		return exprUsesVar(s.Expr.Expr, name)
+	case s.Return != nil:
+		return exprUsesVar(s.Return.Value, name)
+	case s.If != nil:
+		if exprUsesVar(s.If.Cond, name) {
+			return true
+		}
+		for _, t := range s.If.Then {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+		if s.If.ElseIf != nil {
+			if stmtReadsVar(&parser.Statement{If: s.If.ElseIf}, name) {
+				return true
+			}
+		}
+		for _, t := range s.If.Else {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+	case s.For != nil:
+		if exprUsesVar(s.For.Source, name) || exprUsesVar(s.For.RangeEnd, name) {
+			return true
+		}
+		for _, t := range s.For.Body {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+	case s.While != nil:
+		if exprUsesVar(s.While.Cond, name) {
+			return true
+		}
+		for _, t := range s.While.Body {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+	case s.Test != nil:
+		for _, t := range s.Test.Body {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+	case s.Fun != nil:
+		for _, t := range s.Fun.Body {
+			if stmtReadsVar(t, name) {
+				return true
+			}
+		}
+	}
+	return false
+}
+
+func exprUsesVar(e *parser.Expr, name string) bool {
+	if e == nil {
+		return false
+	}
+	if unaryUsesVar(e.Binary.Left, name) {
+		return true
+	}
+	for _, op := range e.Binary.Right {
+		if postfixUsesVar(op.Right, name) {
+			return true
+		}
+	}
+	return false
+}
+
+func unaryUsesVar(u *parser.Unary, name string) bool {
+	if u == nil {
+		return false
+	}
+	return postfixUsesVar(u.Value, name)
+}
+
+func postfixUsesVar(p *parser.PostfixExpr, name string) bool {
+	if p == nil {
+		return false
+	}
+	if primaryUsesVar(p.Target, name) {
+		return true
+	}
+	for _, op := range p.Ops {
+		if op.Index != nil {
+			if exprUsesVar(op.Index.Start, name) || exprUsesVar(op.Index.End, name) {
+				return true
+			}
+		}
+		if op.Call != nil {
+			for _, a := range op.Call.Args {
+				if exprUsesVar(a, name) {
+					return true
+				}
+			}
+		}
+	}
+	return false
+}
+
+func primaryUsesVar(p *parser.Primary, name string) bool {
+	if p == nil {
+		return false
+	}
+	if p.Selector != nil {
+		if p.Selector.Root == name && len(p.Selector.Tail) == 0 {
+			return true
+		}
+	}
+	if p.Group != nil {
+		return exprUsesVar(p.Group, name)
+	}
+	if p.FunExpr != nil {
+		return exprUsesVarFun(p.FunExpr, name)
+	}
+	if p.Struct != nil {
+		for _, f := range p.Struct.Fields {
+			if exprUsesVar(f.Value, name) {
+				return true
+			}
+		}
+	}
+	if p.Call != nil {
+		if p.Call.Func == name {
+			return true
+		}
+		for _, a := range p.Call.Args {
+			if exprUsesVar(a, name) {
+				return true
+			}
+		}
+	}
+	if p.List != nil {
+		for _, e := range p.List.Elems {
+			if exprUsesVar(e, name) {
+				return true
+			}
+		}
+	}
+	if p.Map != nil {
+		for _, it := range p.Map.Items {
+			if exprUsesVar(it.Key, name) || exprUsesVar(it.Value, name) {
+				return true
+			}
+		}
+	}
+	if p.Match != nil {
+		if exprUsesVar(p.Match.Target, name) {
+			return true
+		}
+		for _, cs := range p.Match.Cases {
+			if exprUsesVar(cs.Pattern, name) || exprUsesVar(cs.Result, name) {
+				return true
+			}
+		}
+	}
+	if p.Query != nil {
+		if exprUsesVar(p.Query.Source, name) {
+			return true
+		}
+		if p.Query.Where != nil && exprUsesVar(p.Query.Where, name) {
+			return true
+		}
+		if p.Query.Sort != nil && exprUsesVar(p.Query.Sort, name) {
+			return true
+		}
+		if p.Query.Skip != nil && exprUsesVar(p.Query.Skip, name) {
+			return true
+		}
+		if p.Query.Take != nil && exprUsesVar(p.Query.Take, name) {
+			return true
+		}
+		if exprUsesVar(p.Query.Select, name) {
+			return true
+		}
+	}
+	if p.Load != nil {
+		// path is a string literal; no variable usage
+	}
+	if p.Save != nil {
+		if exprUsesVar(p.Save.Src, name) {
+			return true
+		}
+	}
+	return false
+}
+
+func pureFunExpr(e *parser.Expr) *parser.FunExpr {
+	if e == nil {
+		return nil
+	}
+	if len(e.Binary.Right) != 0 {
+		return nil
+	}
+	u := e.Binary.Left
+	if len(u.Ops) != 0 {
+		return nil
+	}
+	p := u.Value
+	if len(p.Ops) != 0 {
+		return nil
+	}
+	return p.Target.FunExpr
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description mentions backup and restore, but the code includes new documentation files (README.md, ERRORS.md, TASKS.md), new helper modules (helpers.go, infer.go, runtime.go, tools.go, usage.go), and a new VM roundtrip command that aren't mentioned.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While backup and restore operations occurred, the PR adds comprehensive documentation, new helper modules for type inference and runtime support, and a VM roundtrip testing tool that the description doesn't acknowledge.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The description accurately mentions backup and restore operations, but significantly understates the scope by omitting the new documentation files (README.md, ERRORS.md, TASKS.md), helper modules (helpers.go, infer.go, runtime.go, tools.go, usage.go), and the VM roundtrip testing command.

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

The description only mentions backing up and restoring the Go compiler, but the code includes new documentation files (README.md, ERRORS.md, TASKS.md), new helper modules (helpers.go, infer.go, runtime.go, tools.go, usage.go), and a new VM roundtrip testing command (cmd/vm_roundtrip/main.go) that aren't mentioned in the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
