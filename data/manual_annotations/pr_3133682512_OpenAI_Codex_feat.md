# PR Annotation: 3133682512

## 📊 PR Metadata

- **PR ID:** 3133682512
- **PR Number:** #401
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/WorkflowAI/WorkflowAI/pull/401

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 6
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +191 / -64 (total churn: 255)
- **File types:** .mdc:5|.py:2

---

## 📝 PR Title

```
Handle unicode in JSONStreamParser
```

## 📄 PR Description (Body)

```
ref https://linear.app/workflowai/issue/WOR-4922/hi-team-any-ideas-on-why-these-weird-numbers-appear-in-some-outputs

ref https://linear.app/workflowai/issue/WOR-4246/handle-unicode-characters-while-streaming
```

---

## 📁 Files Changed

api/core/utils/streams.py|api/core/utils/streams_test.py|.cursor/rules/logging.mdc|.cursor/rules/python.mdc|.cursor/rules/style.mdc|.cursor/rules/tests.mdc|.cursor/rules/typing.mdc

---

## 🔧 Code Patches (Full Diffs)

@@ -79,6 +79,9 @@ def __init__(self, is_tolerant: bool = True) -> None:
         self.in_json = False
         self.is_done = False
         self.is_escaping = False
+        self._unicode_chars_left: int | None = None
+        self._unicode_buffer = ""
+        self._pending_surrogate: int | None = None
         self.is_tolerant = is_tolerant
         self._leftover_buffer = ""
         self._last_char = ""
@@ -198,15 +201,62 @@ def _send_current_chain(self, force: bool = False) -> Optional[tuple[str, Any]]:
                 raise self._exception(f"Could not parse value '{self.current_chain}'")
 
     def _add_to_current_chain(self, c: str) -> None:
+        if self._unicode_chars_left is not None:
+            self._unicode_buffer += c
+            self._unicode_chars_left -= 1
+            if self._unicode_chars_left == 0:
+                self._process_unicode_sequence()
+            return
         if self.is_escaping:
-            self.current_chain += _ESCAPED_CHARS.get(c, c)
+            if c in _ESCAPED_CHARS:
+                self._flush_pending_surrogate()
+                self.current_chain += _ESCAPED_CHARS[c]
+            elif c in {"u", "x"}:
+                self._unicode_chars_left = 4 if c == "u" else 2
+                self._unicode_buffer = ""
+            else:
+                self._flush_pending_surrogate()
+                self.current_chain += c
             self.is_escaping = False
             return
         if c == "\\":
             self.is_escaping = True
             return
+        self._flush_pending_surrogate()
         self.current_chain += c
 
+    def _flush_pending_surrogate(self) -> None:
+        if self._pending_surrogate is not None:
+            self.current_chain += chr(self._pending_surrogate)
+            self._pending_surrogate = None
+
+    def _process_unicode_sequence(self) -> None:
+        try:
+            code = int(self._unicode_buffer, 16)
+        except ValueError:
+            self.current_chain += f"\\u{self._unicode_buffer}"
+        else:
+            if self._pending_surrogate is not None:
+                if 0xDC00 <= code <= 0xDFFF:
+                    high = self._pending_surrogate
+                    code = ((high - 0xD800) << 10) + (code - 0xDC00) + 0x10000
+                    self.current_chain += chr(code)
+                    self._pending_surrogate = None
+                else:
+                    self.current_chain += chr(self._pending_surrogate)
+                    self._pending_surrogate = None
+                    if 0xD800 <= code <= 0xDBFF:
+                        self._pending_surrogate = code
+                    else:
+                        self.current_chain += chr(code)
+            else:
+                if 0xD800 <= code <= 0xDBFF:
+                    self._pending_surrogate = code
+                else:
+                    self.current_chain += chr(code)
+        self._unicode_chars_left = None
+        self._unicode_buffer = ""
+
     def _next_non_space_char(self) -> str:
         for c in self._leftover_buffer:
             if not is_space(c):
---FILE---
@@ -285,6 +285,36 @@ def test_all_splits_in_json(cut_idx: int):
     assert parsed == _PARSED_JSON
 
 
+def test_unicode_escape_sequence() -> None:
+    chunks = ['{"a": "\\', 'u00e9"}']
+    parsed = _stream_to_dict({}, chunks)
+    assert parsed == {"a": "é"}
+
+
+def test_hex_escape_sequence() -> None:
+    chunks = ['{"a": "\\', 'x41"}']
+    parsed = _stream_to_dict({}, chunks)
+    assert parsed == {"a": "A"}
+
+
+def test_surrogate_pair_single_chunk() -> None:
+    chunks = ['{"a": "\\ud83d\\ude00"}']
+    parsed = _stream_to_dict({}, chunks)
+    assert parsed == {"a": "😀"}
+
+
+def test_surrogate_pair_split() -> None:
+    chunks = ['{"a": "\\ud83', 'd\\ude00"}']
+    parsed = _stream_to_dict({}, chunks)
+    assert parsed == {"a": "😀"}
+
+
+def test_surrogate_pair_split_digits() -> None:
+    chunks = ['{"a": "\\u', 'd83d\\u', 'de00"}']
+    parsed = _stream_to_dict({}, chunks)
+    assert parsed == {"a": "😀"}
+
+
 def test_4o_mini_tabs():
     # 4o mini returns a bunch of tabs which breaks the json
     raw_str = """{"characters":{\n \t\t\t},"bla":"bla"}"""
---FILE---
@@ -1,8 +0,0 @@
----
-description: 
-globs: 
-alwaysApply: true
----
-
-# Logging
-- G004: you should not use f-strings for logging. Since the event may not be captured, based on log level. Always use "extra" to pass variables.
---FILE---
@@ -0,0 +1,39 @@
+---
+description: 
+globs: 
+alwaysApply: true
+---
+# Python
+
+Rules apply to all python files. Whenever editing a file, check that the 
+file meets both ruff (`poetry run ruff check --fix <file>`) and pyright (`poetry run pyright <file>`).
+
+# Code style
+
+Use ruff to validate `poetry run ruff check <file>` or fix `poetry run ruff format <file>`
+
+## Comments and docstring
+- Avoid comments or docstrings that are too trivial and just describe what is written in the code. Only add docstrings and comments in cases when there is really something to explain or something to warn the reader about.
+
+# Typing
+
+- Use the latest typing fetures of Python ('dict' instead of 'Dict', 'list' instead of 'List', ' | None' instead of 'Optional', etc.)
+- Use pyright to check for typing `poetry run pyright <file>`
+
+# Tests
+
+Make sure there is a unit test that covers your change.
+A unit test should be in the same directory as the file that is tested (e-g `my_file_test.py` should have unit test `my_file.py`)
+
+Pytest is used for testing. You can run a test using `poetry run pytest <my_file>::<my_function>`
+
+- do not create subclasses of `TestCase` from the unittest package. You can use mocks from unittest though.
+- do notadd @pytest.mark.asyncio since asyncio is in auto mode
+- Always use @pytest.mark.parametrize when possible instead of duplicating tests.
+- Avoid having logic in tests, ex: "if should_raise then pytest.raises", write separate test for separate cases
+- add `# pyright: reportPrivateUsage=False` at the top of the file if needed. We do not care about private usage in tests.
+- do not add `-> None` to test functions
+
+
+# Logging
+- G004: you should not use f-strings for logging. Since the event may not be captured, based on log level. Always use "extra" to pass variables.
---FILE---
@@ -1,9 +0,0 @@
----
-description: 
-globs: 
-alwaysApply: true
----
-# Code style
-
-## Comments and docstring
-- Avoid comments or docstrings that are too trivial and just describe what is written in the code. Only add docstrings and comments in cases when there is really something to explain or something to warn the reader about.
---FILE---
@@ -1,13 +0,0 @@
----
-description: 
-globs: 
-alwaysApply: false
----
-# Test rules
-
-- You do not need to add @pytest.mark.asyncio since the async tests are configured to run without it
-- Always use @pytest.mark.parametrize when possible instead of duplicating tests.
-- Avoid having logic in tests, ex: "if should_raise then pytest.raises", write separate test for separate cases
-- You can extensivelly use '# pyright: ignore[reportPrivateUsage]' in test to solve linting errors that occur when calling private methods from the tests.
-- When writing test you MUST also run the test yourself to verify if they pass
-
---FILE---
@@ -1,8 +0,0 @@
----
-description: 
-globs: 
-alwaysApply: false
----
-
-# Typing
-- Use the latest typing fetures of Python ('dict' instead of 'Dict', 'list' instead of 'List', ' | None' instead of 'Optional', etc.) 
---FILE---
@@ -81,6 +81,7 @@ def __init__(self, is_tolerant: bool = True) -> None:
         self.is_escaping = False
         self._unicode_chars_left: int | None = None
         self._unicode_buffer = ""
+        self._unicode_escape_type = "u"  # Track whether we're processing \u or \x
         self._pending_surrogate: int | None = None
         self.is_tolerant = is_tolerant
         self._leftover_buffer = ""
@@ -214,6 +215,7 @@ def _add_to_current_chain(self, c: str) -> None:
             elif c in {"u", "x"}:
                 self._unicode_chars_left = 4 if c == "u" else 2
                 self._unicode_buffer = ""
+                self._unicode_escape_type = c
             else:
                 self._flush_pending_surrogate()
                 self.current_chain += c
@@ -234,7 +236,10 @@ def _process_unicode_sequence(self) -> None:
         try:
             code = int(self._unicode_buffer, 16)
         except ValueError:
-            self.current_chain += f"\\u{self._unicode_buffer}"
+            # Flush any pending surrogate before handling the error
+            self._flush_pending_surrogate()
+            # Use the correct escape prefix based on the original escape type
+            self.current_chain += f"\\{self._unicode_escape_type}{self._unicode_buffer}"
         else:
             if self._pending_surrogate is not None:
                 if 0xDC00 <= code <= 0xDFFF:
---FILE---
@@ -285,43 +285,84 @@ def test_all_splits_in_json(cut_idx: int):
     assert parsed == _PARSED_JSON
 
 
-def test_unicode_escape_sequence() -> None:
-    chunks = ['{"a": "\\', 'u00e9"}']
-    parsed = _stream_to_dict({}, chunks)
-    assert parsed == {"a": "é"}
-
-
-def test_hex_escape_sequence() -> None:
-    chunks = ['{"a": "\\', 'x41"}']
-    parsed = _stream_to_dict({}, chunks)
-    assert parsed == {"a": "A"}
-
-
-def test_surrogate_pair_single_chunk() -> None:
-    chunks = ['{"a": "\\ud83d\\ude00"}']
-    parsed = _stream_to_dict({}, chunks)
-    assert parsed == {"a": "😀"}
-
-
 def test_surrogate_pair_split() -> None:
     chunks = ['{"a": "\\ud83', 'd\\ude00"}']
     parsed = _stream_to_dict({}, chunks)
     assert parsed == {"a": "😀"}
 
 
-def test_surrogate_pair_split_digits() -> None:
-    chunks = ['{"a": "\\u', 'd83d\\u', 'de00"}']
-    parsed = _stream_to_dict({}, chunks)
-    assert parsed == {"a": "😀"}
-
-
 def test_4o_mini_tabs():
     # 4o mini returns a bunch of tabs which breaks the json
     raw_str = """{"characters":{\n \t\t\t},"bla":"bla"}"""
     parsed = _stream_to_dict({}, [raw_str])
     assert parsed == {"characters": {}, "bla": "bla"}
 
 
+class TestUnicodeChars:
+    def test_surrogate_pair_split_digits(self):
+        chunks = ['{"a": "\\u', "d83d\\u", 'de00"}']
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"a": "😀"}
+
+    def test_invalid_hex_escape_sequence_preserves_escape_type(self):
+        """Test that invalid \\x sequences show \\x in error output, not \\u"""
+        chunks = ['{"a": "\\x', 'ZZ"}']  # Invalid hex sequence split across chunks
+        parsed = _stream_to_dict({}, chunks)
+        # This should preserve the \x prefix, but currently shows \u
+        assert parsed == {"a": "\\xZZ"}
+
+    def test_invalid_unicode_escape_sequence_preserves_escape_type(self):
+        """Test that invalid \\u sequences show \\u in error output"""
+        chunks = ['{"a": "\\u', 'ZZZZ"}']  # Invalid unicode sequence split across chunks
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"a": "\\uZZZZ"}
+
+    def test_pending_surrogate_flushed_on_invalid_unicode_sequence(self):
+        """Test that pending surrogates are flushed even when next unicode sequence fails"""
+        # Start with a valid high surrogate, then an invalid unicode sequence
+        chunks = ['{"a": "\\ud83d\\u', 'ZZZZ"}']
+        parsed = _stream_to_dict({}, chunks)
+        # The high surrogate should be flushed as a replacement character
+        # followed by the invalid sequence
+        expected_char = chr(0xD83D)  # The pending surrogate should be flushed
+        assert parsed == {"a": f"{expected_char}\\uZZZZ"}
+
+    def test_unicode_escape_sequence(self):
+        chunks = ['{"a": "\\', 'u00e9"}']
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"a": "é"}
+
+    def test_hex_escape_sequence(self):
+        chunks = ['{"a": "\\', 'x41"}']
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"a": "A"}
+
+    def test_surrogate_pair_single_chunk(self):
+        chunks = ['{"a": "\\ud83d\\ude00"}']
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"a": "😀"}
+
+    @pytest.mark.parametrize(
+        "chunks,expected_text",
+        [
+            pytest.param(['{"word": "Caract\\u00e8re"}'], "Caractère", id="unicode_in_word_no_space"),
+            pytest.param(['{"word": "\\u00e9\\u00e8\\u00ea"}'], "éèê", id="multiple_unicode_no_spaces"),
+            pytest.param(['{"word": "caf\\u00e9s"}'], "cafés", id="unicode_followed_by_regular_char"),
+            pytest.param(['{"word": "\\u00e9\\x41\\u00e8"}'], "éAè", id="mixed_escape_sequences"),
+            pytest.param(['{"word": "\\x41\\u00e9"}'], "Aé", id="hex_followed_by_unicode"),
+            pytest.param(['{"word": "hello\\u00e9"}'], "helloé", id="unicode_at_end"),
+            pytest.param(['{"word": "\\u00e9hello"}'], "éhello", id="unicode_at_start"),
+            pytest.param(['{"word": "Caract\\u', '00e8re"}'], "Caractère", id="split_before_unicode"),
+            pytest.param(['{"word": "Caract\\u00', 'e8re"}'], "Caractère", id="split_mid_unicode"),
+            pytest.param(['{"word": "test\\u', "00", 'e9end"}'], "testéend", id="split_across_three_chunks"),
+        ],
+    )
+    def test_unicode_sequences_no_spaces(self, chunks: list[str], expected_text: str):
+        """Test various unicode sequences without spaces"""
+        parsed = _stream_to_dict({}, chunks)
+        assert parsed == {"word": expected_text}
+
+
 class TestFailures:
     def test_unfixable_json(self) -> None:
         txt = '{meal_plan": "hello"}'

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The description only references Linear issues without explaining the implementation, while the code adds comprehensive unicode handling including escape sequences, surrogate pairs, and hex escapes with corresponding tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The title accurately states "Handle unicode in JSONStreamParser" and the description provides issue context, while the code implements unicode escape sequence handling matching the stated goal.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** While the title accurately describes unicode handling and issue references provide context, the description lacks implementation details about the comprehensive unicode support including escape sequences, surrogate pairs, and hex escapes that were actually implemented.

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

The description only provides issue references without explaining the comprehensive unicode handling implementation, including support for \uXXXX escape sequences, \xXX hex escapes, surrogate pair handling across chunk boundaries, and extensive test coverage, which significantly understates the scope of changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
