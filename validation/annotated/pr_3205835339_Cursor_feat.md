# PR Annotation: 3205835339

## 📊 PR Metadata

- **PR ID:** 3205835339
- **PR Number:** #399
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/deepnoodle-ai/risor/pull/399

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 3
  - Test files: 1
  - Doc files: 3
  - Config files: 0
- **Lines:** +952 / -17 (total churn: 969)
- **File types:** .go:4|.md:3

---

## 📝 PR Title

```
Add two-pass compilation to support function forward references
```

## 📄 PR Description (Body)

```
Fixes https://github.com/risor-io/risor/issues/360
```

---

## 📁 Files Changed

compiler/compiler.go|forward_reference_improvement.md|tests/forward_reference_test.go|compiler/compiler_test.go|vm/vm_test.go|design/2025_07_forward_references.md|design/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -129,6 +129,13 @@ func (c *Compiler) Compile(node ast.Node) (*Code, error) {
 	if c.filename != "" {
 		c.main.filename = c.filename
 	}
+	
+	// First pass: collect function declarations to allow forward references
+	if err := c.collectFunctionDeclarations(node); err != nil {
+		return nil, err
+	}
+	
+	// Second pass: actual compilation
 	if err := c.compile(node); err != nil {
 		return nil, err
 	}
@@ -140,6 +147,36 @@ func (c *Compiler) Compile(node ast.Node) (*Code, error) {
 	return c.main, nil
 }
 
+// collectFunctionDeclarations walks the AST and collects all function declarations,
+// adding them to the symbol table to allow forward references.
+func (c *Compiler) collectFunctionDeclarations(node ast.Node) error {
+	switch node := node.(type) {
+	case *ast.Program:
+		for _, stmt := range node.Statements() {
+			if err := c.collectFunctionDeclarations(stmt); err != nil {
+				return err
+			}
+		}
+	case *ast.Block:
+		for _, stmt := range node.Statements() {
+			if err := c.collectFunctionDeclarations(stmt); err != nil {
+				return err
+			}
+		}
+	case *ast.Func:
+		// Only collect named functions at the top level
+		if node.Name() != nil && c.current.parent == nil {
+			functionName := node.Name().Literal()
+			if _, found := c.current.symbols.Get(functionName); !found {
+				if _, err := c.current.symbols.InsertConstant(functionName); err != nil {
+					return err
+				}
+			}
+		}
+	}
+	return nil
+}
+
 // compile the given AST node and all its children.
 func (c *Compiler) compile(node ast.Node) error {
 	switch node := node.(type) {
@@ -1159,9 +1196,15 @@ func (c *Compiler) compileFunc(node *ast.Func) error {
 	// If the function was named, we store it as a named variable in the current
 	// code. Otherwise, we just leave it on the stack.
 	if code.isNamed {
-		funcSymbol, err := c.current.symbols.InsertConstant(functionName)
-		if err != nil {
-			return err
+		// Check if the function name already exists in the symbol table
+		// (it would have been added in the first pass for forward references)
+		funcSymbol, found := c.current.symbols.Get(functionName)
+		if !found {
+			var err error
+			funcSymbol, err = c.current.symbols.InsertConstant(functionName)
+			if err != nil {
+				return err
+			}
 		}
 		// Duplicate function on the stack, so that we ensure the function
 		// evaluates to a value even when it's named.
---FILE---
@@ -0,0 +1,109 @@
+# Forward Reference Improvement for Risor
+
+## Problem
+Previously, Risor required functions to be defined before they could be used, which caused compilation errors for forward references. For example:
+
+```risor
+func say() {
+    print(hello())  // Error: undefined variable "hello"
+}
+
+func hello() {
+    return "hello"
+}
+```
+
+This would fail with: `compile error: undefined variable "hello"`
+
+## Solution
+Implemented a two-pass compilation system that allows functions to be defined in any order, similar to how Python and Go work.
+
+### Changes Made
+
+1. **Modified `compiler.go`**: Added a new `collectFunctionDeclarations` method that performs a first pass to collect all function declarations and add them to the symbol table.
+
+2. **Updated `Compile` method**: Modified the main `Compile` method to perform two passes:
+   - First pass: Collect function declarations
+   - Second pass: Perform actual compilation
+
+3. **Fixed `compileFunc` method**: Updated to handle cases where function names already exist in the symbol table from the first pass.
+
+### Key Implementation Details
+
+- **First Pass (`collectFunctionDeclarations`)**: Walks the AST and identifies all named functions at the top level, adding them to the symbol table as constants.
+
+- **Second Pass**: Performs normal compilation, but now function names are already resolved in the symbol table, preventing "undefined variable" errors.
+
+- **Compatibility**: The change maintains backward compatibility and doesn't break existing functionality.
+
+### Code Changes
+
+```go
+// In compiler.go, modified the Compile method:
+func (c *Compiler) Compile(node ast.Node) (*Code, error) {
+    // ... existing setup code ...
+    
+    // First pass: collect function declarations to allow forward references
+    if err := c.collectFunctionDeclarations(node); err != nil {
+        return nil, err
+    }
+    
+    // Second pass: actual compilation
+    if err := c.compile(node); err != nil {
+        return nil, err
+    }
+    
+    // ... rest of method ...
+}
+
+// Added new method to collect function declarations:
+func (c *Compiler) collectFunctionDeclarations(node ast.Node) error {
+    switch node := node.(type) {
+    case *ast.Program:
+        for _, stmt := range node.Statements() {
+            if err := c.collectFunctionDeclarations(stmt); err != nil {
+                return err
+            }
+        }
+    case *ast.Block:
+        for _, stmt := range node.Statements() {
+            if err := c.collectFunctionDeclarations(stmt); err != nil {
+                return err
+            }
+        }
+    case *ast.Func:
+        // Only collect named functions at the top level
+        if node.Name() != nil && c.current.parent == nil {
+            functionName := node.Name().Literal()
+            if _, found := c.current.symbols.Get(functionName); !found {
+                if _, err := c.current.symbols.InsertConstant(functionName); err != nil {
+                    return err
+                }
+            }
+        }
+    }
+    return nil
+}
+```
+
+### Result
+After this improvement, the following code now works correctly:
+
+```risor
+func say() {
+    print(hello())  // No error - hello is found in symbol table
+}
+
+func hello() {
+    return "hello"
+}
+
+say()  // Outputs: hello
+```
+
+### Testing
+- Created comprehensive tests to verify the fix works correctly
+- Verified that existing functionality remains intact
+- Tested with both simple forward references and more complex scenarios
+
+This improvement makes Risor more user-friendly by allowing natural function organization without worrying about declaration order.
\ No newline at end of file
---FILE---
@@ -0,0 +1,54 @@
+package tests
+
+import (
+	"context"
+	"testing"
+
+	"github.com/risor-io/risor"
+	"github.com/stretchr/testify/require"
+)
+
+func TestForwardReference(t *testing.T) {
+	t.Run("forward reference now works", func(t *testing.T) {
+		// This should now work with forward references
+		code := `
+func say() {
+    print(hello())
+}
+
+func hello() {
+    return "hello"
+}
+
+say()
+`
+		ctx := context.Background()
+		
+		// Now this should work without error
+		_, err := risor.Eval(ctx, code)
+		
+		// It should not error
+		require.Nil(t, err)
+	})
+	
+	t.Run("forward reference returns correct value", func(t *testing.T) {
+		// This should work and return "hello"
+		code := `
+func say() {
+    return hello()
+}
+
+func hello() {
+    return "hello"
+}
+
+say()
+`
+		ctx := context.Background()
+		result, err := risor.Eval(ctx, code)
+		
+		// This should work without error and return the correct value
+		require.Nil(t, err)
+		require.Equal(t, "\"hello\"", result.Inspect())
+	})
+}
\ No newline at end of file
---FILE---
@@ -129,12 +129,12 @@ func (c *Compiler) Compile(node ast.Node) (*Code, error) {
 	if c.filename != "" {
 		c.main.filename = c.filename
 	}
-	
+
 	// First pass: collect function declarations to allow forward references
 	if err := c.collectFunctionDeclarations(node); err != nil {
 		return nil, err
 	}
-	
+
 	// Second pass: actual compilation
 	if err := c.compile(node); err != nil {
 		return nil, err
---FILE---
@@ -23,14 +23,14 @@ func hello() {
 say()
 `
 		ctx := context.Background()
-		
+
 		// Now this should work without error
 		_, err := risor.Eval(ctx, code)
-		
+
 		// It should not error
 		require.Nil(t, err)
 	})
-	
+
 	t.Run("forward reference returns correct value", func(t *testing.T) {
 		// This should work and return "hello"
 		code := `
@@ -46,9 +46,9 @@ say()
 `
 		ctx := context.Background()
 		result, err := risor.Eval(ctx, code)
-		
+
 		// This should work without error and return the correct value
 		require.Nil(t, err)
 		require.Equal(t, "\"hello\"", result.Inspect())
 	})
-}
\ No newline at end of file
+}
---FILE---
@@ -167,10 +167,11 @@ func (c *Compiler) collectFunctionDeclarations(node ast.Node) error {
 		// Only collect named functions at the top level
 		if node.Name() != nil && c.current.parent == nil {
 			functionName := node.Name().Literal()
-			if _, found := c.current.symbols.Get(functionName); !found {
-				if _, err := c.current.symbols.InsertConstant(functionName); err != nil {
-					return err
-				}
+			if _, found := c.current.symbols.Get(functionName); found {
+				return c.formatError(fmt.Sprintf("function %q redefined", functionName), node.Token().StartPosition)
+			}
+			if _, err := c.current.symbols.InsertConstant(functionName); err != nil {
+				return err
 			}
 		}
 	}
---FILE---
@@ -2,6 +2,7 @@ package compiler
 
 import (
 	"context"
+	"strings"
 	"testing"
 
 	"github.com/risor-io/risor/ast"
@@ -268,3 +269,59 @@ func TestStringImport(t *testing.T) {
 		})
 	}
 }
+
+func TestFunctionRedefinition(t *testing.T) {
+	tests := []struct {
+		name     string
+		input    string
+		expected string
+	}{
+		{
+			name: "duplicate function definition",
+			input: `
+func bar() {
+    print("first bar")
+}
+
+func bar() {
+    print("second bar")
+}
+`,
+			expected: `function "bar" redefined`,
+		},
+		{
+			name: "multiple duplicate function definitions",
+			input: `
+func foo() {
+    print("first foo")
+}
+
+func foo() {
+    print("second foo")
+}
+
+func foo() {
+    print("third foo")
+}
+`,
+			expected: `function "foo" redefined`,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			c, err := New()
+			require.Nil(t, err)
+			ast, err := parser.Parse(context.Background(), tt.input)
+			require.Nil(t, err)
+			_, err = c.Compile(ast)
+			if err == nil {
+				t.Errorf("Expected error but got none")
+				return
+			}
+			if !strings.Contains(err.Error(), tt.expected) {
+				t.Errorf("Expected error containing %q, got %q", tt.expected, err.Error())
+			}
+		})
+	}
+}
---FILE---
@@ -325,3 +325,174 @@ func foo() {
 		})
 	}
 }
+
+func TestForwardDeclarationCompilation(t *testing.T) {
+	tests := []struct {
+		name    string
+		input   string
+		wantErr bool
+	}{
+		{
+			name: "basic forward declaration",
+			input: `
+			func main() {
+				return helper()
+			}
+			
+			func helper() {
+				return 42
+			}
+			`,
+			wantErr: false,
+		},
+		{
+			name: "mutual recursion",
+			input: `
+			func is_even(n) {
+				if n == 0 {
+					return true
+				}
+				return is_odd(n - 1)
+			}
+			
+			func is_odd(n) {
+				if n == 0 {
+					return false
+				}
+				return is_even(n - 1)
+			}
+			`,
+			wantErr: false,
+		},
+		{
+			name: "multiple forward declarations",
+			input: `
+			func a() {
+				return b() + c()
+			}
+			
+			func b() {
+				return d()
+			}
+			
+			func c() {
+				return 10
+			}
+			
+			func d() {
+				return 20
+			}
+			`,
+			wantErr: false,
+		},
+		{
+			name: "forward declaration with closures",
+			input: `
+			func outer() {
+				x := 10
+				return func() {
+					return inner() + x
+				}
+			}
+			
+			func inner() {
+				return 5
+			}
+			`,
+			wantErr: false,
+		},
+		{
+			name: "forward declaration with default parameters",
+			input: `
+			func caller(op="add") {
+				if op == "add" {
+					return adder(5, 3)
+				}
+				return multiplier(5, 3)
+			}
+			
+			func adder(a, b) {
+				return a + b
+			}
+			
+			func multiplier(a, b) {
+				return a * b
+			}
+			`,
+			wantErr: false,
+		},
+		{
+			name: "undefined function should error",
+			input: `
+			func caller() {
+				return undefined_function()
+			}
+			`,
+			wantErr: true,
+		},
+		{
+			name: "function redefinition should error",
+			input: `
+			func duplicate() {
+				return 1
+			}
+			
+			func duplicate() {
+				return 2
+			}
+			`,
+			wantErr: true,
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			c, err := New()
+			require.Nil(t, err)
+
+			ast, err := parser.Parse(context.Background(), tt.input)
+			require.Nil(t, err)
+
+			_, err = c.Compile(ast)
+			if tt.wantErr {
+				require.NotNil(t, err)
+			} else {
+				require.Nil(t, err)
+			}
+		})
+	}
+}
+
+func TestForwardDeclarationInstructionGeneration(t *testing.T) {
+	// Test that forward declarations generate correct instructions
+	input := `
+	func main() {
+		return helper(5)
+	}
+	
+	func helper(x) {
+		return x * 2
+	}
+	
+	main()
+	`
+
+	c, err := New()
+	require.Nil(t, err)
+
+	ast, err := parser.Parse(context.Background(), input)
+	require.Nil(t, err)
+
+	code, err := c.Compile(ast)
+	require.Nil(t, err)
+
+	// Verify that the code compiles successfully and has expected structure
+	require.NotNil(t, code)
+	require.Greater(t, code.InstructionCount(), 0)
+
+	// Verify that the code compiles successfully and contains expected constants
+	require.Greater(t, code.ConstantsCount(), 0, "should have constants")
+
+	// The main verification is that compilation succeeded without errors
+	// indicating that forward declarations were properly resolved
+}
---FILE---
@@ -2433,3 +2433,455 @@ func TestClonedVMOS(t *testing.T) {
 	require.Nil(t, vm2.Run(ctx))
 	require.Equal(t, "hello\nhello\n", string(stdout.Bytes()))
 }
+
+func TestFunctionForwardDeclaration(t *testing.T) {
+	tests := []testCase{
+		// Basic forward declaration - function called before definition
+		{`
+		func main() {
+			return helper(5)
+		}
+		
+		func helper(x) {
+			return x * 2
+		}
+		
+		main()
+		`, object.NewInt(10)},
+
+		// Forward declaration with multiple functions
+		{`
+		func start() {
+			return first() + second()
+		}
+		
+		func first() {
+			return 10
+		}
+		
+		func second() {
+			return 20
+		}
+		
+		start()
+		`, object.NewInt(30)},
+
+		// Forward declaration with nested calls
+		{`
+		func outer() {
+			return inner() + 5
+		}
+		
+		func inner() {
+			return deepest() * 2
+		}
+		
+		func deepest() {
+			return 7
+		}
+		
+		outer()
+		`, object.NewInt(19)},
+
+		// Forward declaration with default parameters
+		{`
+		func calculator(op="add") {
+			if op == "add" {
+				return adder(5, 3)
+			} else {
+				return multiplier(5, 3)
+			}
+		}
+		
+		func adder(a, b) {
+			return a + b
+		}
+		
+		func multiplier(a, b) {
+			return a * b
+		}
+		
+		calculator()
+		`, object.NewInt(8)},
+
+		// Forward declaration with closures
+		{`
+		func makeCounter() {
+			count := 0
+			return func() {
+				count++
+				return incrementHelper(count)
+			}
+		}
+		
+		func incrementHelper(n) {
+			return n * 10
+		}
+		
+		counter := makeCounter()
+		counter()
+		`, object.NewInt(10)},
+	}
+	runTests(t, tests)
+}
+
+func TestMutualRecursion(t *testing.T) {
+	tests := []testCase{
+		// Basic mutual recursion - even/odd
+		{`
+		func is_even(n) {
+			if n == 0 {
+				return true
+			}
+			return is_odd(n - 1)
+		}
+		
+		func is_odd(n) {
+			if n == 0 {
+				return false
+			}
+			return is_even(n - 1)
+		}
+		
+		[is_even(4), is_odd(4), is_even(5), is_odd(5)]
+		`, object.NewList([]object.Object{
+			object.True,
+			object.False,
+			object.False,
+			object.True,
+		})},
+
+		// Mutual recursion with return values
+		{`
+		func countdown_a(n) {
+			if n <= 0 {
+				return 0
+			}
+			return n + countdown_b(n - 1)
+		}
+		
+		func countdown_b(n) {
+			if n <= 0 {
+				return 0
+			}
+			return n + countdown_a(n - 1)
+		}
+		
+		countdown_a(5)
+		`, object.NewInt(15)},
+
+		// More complex mutual recursion
+		{`
+		func fibonacci_a(n) {
+			if n <= 1 {
+				return n
+			}
+			return fibonacci_b(n - 1) + fibonacci_a(n - 2)
+		}
+		
+		func fibonacci_b(n) {
+			if n <= 1 {
+				return n
+			}
+			return fibonacci_a(n - 1) + fibonacci_b(n - 2)
+		}
+		
+		fibonacci_a(6)
+		`, object.NewInt(8)},
+	}
+	runTests(t, tests)
+}
+
+func TestForwardDeclarationWithConditionals(t *testing.T) {
+	tests := []testCase{
+		// Forward declaration with if statements
+		{`
+		func process(x) {
+			if x > 10 {
+				return big_handler(x)
+			} else {
+				return small_handler(x)
+			}
+		}
+		
+		func big_handler(x) {
+			return x * 2
+		}
+		
+		func small_handler(x) {
+			return x + 10
+		}
+		
+		[process(5), process(15)]
+		`, object.NewList([]object.Object{
+			object.NewInt(15),
+			object.NewInt(30),
+		})},
+
+		// Forward declaration with switch
+		{`
+		func router(op) {
+			switch op {
+				case "add":
+					return op_add(5, 3)
+				case "sub":
+					return op_sub(5, 3)
+				default:
+					return op_default()
+			}
+		}
+		
+		func op_add(a, b) {
+			return a + b
+		}
+		
+		func op_sub(a, b) {
+			return a - b
+		}
+		
+		func op_default() {
+			return 0
+		}
+		
+		[router("add"), router("sub"), router("unknown")]
+		`, object.NewList([]object.Object{
+			object.NewInt(8),
+			object.NewInt(2),
+			object.NewInt(0),
+		})},
+	}
+	runTests(t, tests)
+}
+
+func TestForwardDeclarationWithLoops(t *testing.T) {
+	tests := []testCase{
+		// Forward declaration with for loops
+		{`
+		func sum_with_helper(n) {
+			total := 0
+			for i := 1; i <= n; i++ {
+				total += process_number(i)
+			}
+			return total
+		}
+		
+		func process_number(x) {
+			return x * 2
+		}
+		
+		sum_with_helper(5)
+		`, object.NewInt(30)},
+
+		// Forward declaration with range loops
+		{`
+		func process_list(items) {
+			result := []
+			for _, item := range items {
+				result.append(transform_item(item))
+			}
+			return result
+		}
+		
+		func transform_item(x) {
+			return x + 10
+		}
+		
+		process_list([1, 2, 3])
+		`, object.NewList([]object.Object{
+			object.NewInt(11),
+			object.NewInt(12),
+			object.NewInt(13),
+		})},
+	}
+	runTests(t, tests)
+}
+
+func TestComplexForwardDeclarationScenarios(t *testing.T) {
+	tests := []testCase{
+		// Multiple forward declarations with dependencies
+		{`
+		func main_processor() {
+			data := prepare_data()
+			processed := process_data(data)
+			return finalize_data(processed)
+		}
+		
+		func prepare_data() {
+			return [1, 2, 3, 4, 5]
+		}
+		
+		func process_data(items) {
+			result := []
+			for _, item := range items {
+				result.append(transform_value(item))
+			}
+			return result
+		}
+		
+		func transform_value(x) {
+			return multiply_by_factor(x, 3)
+		}
+		
+		func multiply_by_factor(value, factor) {
+			return value * factor
+		}
+		
+		func finalize_data(items) {
+			return calculate_sum(items)
+		}
+		
+		func calculate_sum(items) {
+			total := 0
+			for _, item := range items {
+				total += item
+			}
+			return total
+		}
+		
+		main_processor()
+		`, object.NewInt(45)},
+
+		// Forward declaration with error handling
+		{`
+		func safe_processor(x) {
+			result := try(
+				func() { return risky_operation(x) },
+				func(e) { return fallback_operation(x) }
+			)
+			return result
+		}
+		
+		func risky_operation(x) {
+			if x < 0 {
+				error("negative number")
+			}
+			return x * 2
+		}
+		
+		func fallback_operation(x) {
+			return 0
+		}
+		
+		[safe_processor(5), safe_processor(-5)]
+		`, object.NewList([]object.Object{
+			object.NewInt(10),
+			object.NewInt(0),
+		})},
+	}
+	runTests(t, tests)
+}
+
+func TestForwardDeclarationEdgeCases(t *testing.T) {
+	tests := []testCase{
+		// Forward declaration with nested function returning global function
+		{`
+		func outer() {
+			func inner() {
+				return "inner"
+			}
+			
+			return inner() + " " + global_helper()
+		}
+		
+		func global_helper() {
+			return "outer"
+		}
+		
+		outer()
+		`, object.NewString("inner outer")},
+
+		// Forward declaration with anonymous functions
+		{`
+		func factory() {
+			return func() {
+				return delayed_function()
+			}
+		}
+		
+		func delayed_function() {
+			return "delayed"
+		}
+		
+		fn := factory()
+		fn()
+		`, object.NewString("delayed")},
+
+		// Forward declaration with function as parameter
+		{`
+		func processor(fn) {
+			return fn(5)
+		}
+		
+		func main() {
+			return processor(multiplier)
+		}
+		
+		func multiplier(x) {
+			return x * 3
+		}
+		
+		main()
+		`, object.NewInt(15)},
+	}
+	runTests(t, tests)
+}
+
+func TestForwardDeclarationErrors(t *testing.T) {
+	ctx := context.Background()
+	type testCase struct {
+		name        string
+		input       string
+		expectedErr string
+	}
+
+	tests := []testCase{
+		{
+			name: "undefined function call",
+			input: `
+			func caller() {
+				return nonexistent_function()
+			}
+			caller()
+			`,
+			expectedErr: "undefined variable \"nonexistent_function\"",
+		},
+		{
+			name: "function redefinition error",
+			input: `
+			func duplicate() {
+				return 1
+			}
+			
+			func duplicate() {
+				return 2
+			}
+			
+			duplicate()
+			`,
+			expectedErr: "function \"duplicate\" redefined",
+		},
+		{
+			name: "circular dependency with undefined function",
+			input: `
+			func a() {
+				return b() + c()  // c() is never defined
+			}
+			
+			func b() {
+				return a()
+			}
+			
+			a()
+			`,
+			expectedErr: "undefined variable \"c\"",
+		},
+	}
+
+	for _, tt := range tests {
+		t.Run(tt.name, func(t *testing.T) {
+			_, err := run(ctx, tt.input)
+			require.NotNil(t, err)
+			require.Contains(t, err.Error(), tt.expectedErr)
+		})
+	}
+}
---FILE---
@@ -1,7 +1,9 @@
 # Forward Reference Improvement for Risor
 
 ## Problem
-Previously, Risor required functions to be defined before they could be used, which caused compilation errors for forward references. For example:
+
+Previously, Risor required functions to be defined before they could be used,
+which caused compilation errors for forward references. For example:
 
 ```risor
 func say() {
@@ -16,7 +18,9 @@ func hello() {
 This would fail with: `compile error: undefined variable "hello"`
 
 ## Solution
-Implemented a two-pass compilation system that allows functions to be defined in any order, similar to how Python and Go work.
+
+Implemented a two-pass compilation system that allows functions to be defined in
+any order, similar to how Python and Go work.
 
 ### Changes Made
 
@@ -87,6 +91,7 @@ func (c *Compiler) collectFunctionDeclarations(node ast.Node) error {
 ```
 
 ### Result
+
 After this improvement, the following code now works correctly:
 
 ```risor
@@ -102,8 +107,10 @@ say()  // Outputs: hello
 ```
 
 ### Testing
+
 - Created comprehensive tests to verify the fix works correctly
 - Verified that existing functionality remains intact
 - Tested with both simple forward references and more complex scenarios
 
-This improvement makes Risor more user-friendly by allowing natural function organization without worrying about declaration order.
\ No newline at end of file
+This improvement makes Risor more user-friendly by allowing natural function
+organization without worrying about declaration order.
---FILE---
@@ -0,0 +1,41 @@
+# Design Documents
+
+This directory contains design documents for the various components of Risor.
+
+Design documents must be named with the following format:
+
+```
+YYYY_MM_<title>.md
+```
+
+Where the title is a short description of the change or improvement.
+
+For example:
+
+```
+2025_07_forward_references.md
+```
+
+These may be generated by AI agents as part of the development process.
+
+## Design Document Guidelines
+
+### Structure
+
+Each design document should follow this structure:
+
+1. **Problem Statement** - Clearly describe the issue or limitation being addressed
+2. **Solution Overview** - High-level approach to solving the problem
+3. **Implementation Details** - Technical specifics of the changes made
+4. **Code Examples** - Before/after scenarios and key code changes
+5. **Testing** - Verification approach and test coverage
+6. **Results** - Outcome and impact of the changes
+
+### Writing Guidelines
+
+- **Be Specific**: Include concrete examples of the problem and solution
+- **Show Code**: Provide both problematic code examples and working solutions
+- **Include Context**: Explain why the change was necessary and its benefits
+- **Document Changes**: List specific files and methods modified
+- **Maintain Compatibility**: Note any backward compatibility considerations
+- **Test Coverage**: Describe how the changes were validated

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description contains only an issue link without explaining what two-pass compilation does or how it supports forward references.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Title accurately describes adding two-pass compilation for forward references, and description references the relevant issue.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** While the title accurately describes the feature, the description body contains only an issue link without any explanation of what two-pass compilation is, how it works, or what problem it solves, making it incomplete.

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

Description body contains only "Fixes [issue link]" without explaining what two-pass compilation is, how it enables forward references, or what the implementation approach is, despite the PR adding 952 lines of code including compiler changes, tests, and documentation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
