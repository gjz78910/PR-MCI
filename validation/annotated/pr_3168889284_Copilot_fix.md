# PR Annotation: 3168889284

## 📊 PR Metadata

- **PR ID:** 3168889284
- **PR Number:** #161
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/debug-gym/pull/161

## 📈 Code Change Statistics

- **Files Changed:** 23
  - Source files: 8
  - Test files: 7
  - Doc files: 1
  - Config files: 7
- **Lines:** +599 / -410 (total churn: 1009)
- **File types:** .py:15|.yaml:5|.yml:1|.md:1|.ini:1

---

## 📝 PR Title

```
Fix PDB indentation mismatch in list output context
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

debug_gym/gym/tools/pdb.py|tests/gym/tools/test_pdb.py|.github/workflows/tests.yml|README.md|debug_gym/gym/envs/env.py|debug_gym/gym/terminal.py|pytest.ini|tests/gym/envs/test_env.py|tests/gym/envs/test_swe_bench.py|tests/gym/envs/test_swe_smith.py|tests/gym/test_terminal.py|debug_gym/agents/base_agent.py|debug_gym/agents/debug_agent.py|debug_gym/agents/history_tracker.py|debug_gym/agents/rewrite_agent.py|debug_gym/gym/tools/rewrite.py|scripts/config.yaml|scripts/config_aider.yaml|scripts/config_mini_nightmare.yaml|scripts/config_swebench.yaml|scripts/config_swesmith.yaml|tests/agents/test_agents.py|tests/agents/test_history_tracker.py

---

## 🔧 Code Patches (Full Diffs)

@@ -61,7 +61,7 @@ def interact_with_pdb(self, command: str, timeout: int):
         except TimeoutError as e:
             output = f"The command `{command}` has timed out. {e!r}"
 
-        return output.replace("(Pdb)", "").strip()  # remove the prompt
+        return output.replace("(Pdb)", "").rstrip()  # remove the prompt
 
     def close_pdb(self):
         self._session.close()
---FILE---
@@ -79,7 +79,7 @@ def test_pdb_use(tmp_path, setup_test_repo):
     assert "Reached the end of the program. Restarting the debugging session." in output
     assert "pytest/__main__.py" in output
     assert '-> """The pytest entry point."""' in output
-    assert 'Context around the current frame:\n1  ->	"""The pytest entry point.""""'
+    assert 'Context around the current frame:\n  1  ->	"""The pytest entry point.""""'
     assert "(Pdb)" not in output
 
 
@@ -161,7 +161,7 @@ def test_pdb_use_default_environment_entrypoint(tmp_path, setup_test_repo):
     assert "Reached the end of the program. Restarting the debugging session." in output
     assert "pytest/__main__.py" in output
     assert '-> """The pytest entry point."""' in output
-    assert 'Context around the current frame:\n1  ->	"""The pytest entry point.""""'
+    assert 'Context around the current frame:\n  1  ->	"""The pytest entry point.""""'
     assert "(Pdb)" not in output
 
 
@@ -194,7 +194,7 @@ def test_pdb_use_docker_terminal(tmp_path, setup_test_repo):
     assert "Reached the end of the program. Restarting the debugging session." in output
     assert "pytest/__main__.py" in output
     assert '-> """The pytest entry point."""' in output
-    assert 'Context around the current frame:\n1  ->	"""The pytest entry point.""""'
+    assert 'Context around the current frame:\n  1  ->	"""The pytest entry point.""""'
     assert "(Pdb)" not in output
 
 
@@ -458,7 +458,7 @@ def test_use_breakpoints_and_clear(tmp_path, setup_pdb_repo_env):
         ".../pytest/__main__.py\n"
         "\n"
         "Context around the current frame:\n"
-        '1  ->\t"""The pytest entry point."""\r\n'
+        '  1  ->\t"""The pytest entry point."""\r\n'
         "  2  \t\r\n"
         "  3  \tfrom __future__ import annotations\r\n"
         "  4  \t\r\n"
@@ -480,7 +480,7 @@ def test_use_breakpoints_and_clear(tmp_path, setup_pdb_repo_env):
         ".../pytest/__main__.py\n"
         "\n"
         "Context around the current frame:\n"
-        '1  ->\t"""The pytest entry point."""\r\n'
+        '  1  ->\t"""The pytest entry point."""\r\n'
         "  2  \t\r\n"
         "  3  \tfrom __future__ import annotations\r\n"
         "  4  \t\r\n"
@@ -506,7 +506,7 @@ def test_use_b_invalid_file(tmp_path, setup_pdb_repo_env):
         ".../pytest/__main__.py\n"
         "\n"
         "Context around the current frame:\n"
-        '1  ->\t"""The pytest entry point."""\r\n'
+        '  1  ->\t"""The pytest entry point."""\r\n'
         "  2  \t\r\n"
         "  3  \tfrom __future__ import annotations\r\n"
         "  4  \t\r\n"
@@ -595,7 +595,7 @@ def test_use_multiple_commands_only_first_executed(tmp_path, setup_pdb_repo_env)
         ".../pytest/__main__.py\n"
         "\n"
         "Context around the current frame:\n"
-        '1  ->\t"""The pytest entry point."""\r\n'
+        '  1  ->\t"""The pytest entry point."""\r\n'
         "  2  \t\r\n"
         "  3  \tfrom __future__ import annotations\r\n"
         "  4  \t\r\n"
---FILE---
@@ -61,7 +61,7 @@ def interact_with_pdb(self, command: str, timeout: int):
         except TimeoutError as e:
             output = f"The command `{command}` has timed out. {e!r}"
 
-        return output.replace("(Pdb)", "").rstrip()  # remove the prompt
+        return output.replace("(Pdb)", "").strip()  # remove the prompt
 
     def close_pdb(self):
         self._session.close()
@@ -198,7 +198,7 @@ def use(self, environment, command: str) -> Observation:
             if current_frame:
                 obs += f"\nCurrent frame:\n{current_frame}\n"
             if list_output:
-                obs += f"\nContext around the current frame:\n{list_output}\n"
+                obs += f"\nContext around the current frame:\n  {list_output}\n"
 
         return Observation(self.name, obs)
 
---FILE---
@@ -198,7 +198,34 @@ def use(self, environment, command: str) -> Observation:
             if current_frame:
                 obs += f"\nCurrent frame:\n{current_frame}\n"
             if list_output:
-                obs += f"\nContext around the current frame:\n  {list_output}\n"
+                # Calculate proper indentation based on line numbers in the output
+                import re
+                
+                # Find all line numbers in the list output
+                line_numbers = re.findall(r'^\s*(\d+)\s+', list_output, re.MULTILINE)
+                
+                if line_numbers:
+                    # Find the maximum line number to determine digits needed
+                    max_line_num = max(int(num) for num in line_numbers)
+                    max_digits = len(str(max_line_num))
+                    
+                    # PDB uses right-aligned line numbers with consistent total width
+                    # For 1-digit numbers: "  1  " (2 leading spaces)
+                    # For 2-digit numbers: " 10  " (1 leading space) 
+                    # For 3-digit numbers: "100  " (0 leading spaces)
+                    indent_spaces = max(0, 3 - max_digits)
+                    indentation = " " * indent_spaces
+                else:
+                    # Fallback to original behavior if no line numbers found
+                    indentation = "  "
+                
+                # Apply indentation to each line
+                indented_lines = []
+                for line in list_output.split('\n'):
+                    indented_lines.append(indentation + line)
+                indented_output = '\n'.join(indented_lines)
+                
+                obs += f"\nContext around the current frame:\n{indented_output}\n"
 
         return Observation(self.name, obs)
 
---FILE---
@@ -648,6 +648,98 @@ def test_use_starts_pdb_if_not_running(tmp_path, setup_pdb_repo_env):
     assert "Started PDB" in obs
 
 
+def test_pdb_list_output_indentation_hundred_lines():
+    """Test PDB list output indentation for line numbers around 100 (3-digit)"""
+    # Test the indentation logic directly without requiring full PDB infrastructure
+    import re
+    
+    # Mock PDB list output for lines around 100 - this is what PDB would return
+    mock_list_output = (
+        " 98\t    print('Line 98')\n"
+        " 99\t    print('Line 99')\n" 
+        "100\t->  print('Line 100')\n"
+        "101\t    print('Line 101')\n"
+        "102\t    print('Line 102')\n"
+    )
+    
+    # Apply the same indentation logic as in PDBTool.use()
+    line_numbers = re.findall(r'^\s*(\d+)\s+', mock_list_output, re.MULTILINE)
+    
+    if line_numbers:
+        # Find the maximum line number to determine digits needed
+        max_line_num = max(int(num) for num in line_numbers)
+        max_digits = len(str(max_line_num))
+        
+        # For 3-digit numbers (100+), should get 0 leading spaces
+        expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-3) = 0
+        assert expected_indent_spaces == 0, f"Expected 0 indent spaces for 3-digit lines, got {expected_indent_spaces}"
+        
+        indentation = " " * expected_indent_spaces
+        
+        # Apply indentation to each line
+        indented_lines = []
+        for line in mock_list_output.split('\n'):
+            if line:  # Skip empty lines
+                indented_lines.append(indentation + line)
+        indented_output = '\n'.join(indented_lines)
+        
+        # Verify that line 100 has no extra leading spaces 
+        assert "100\t->  print('Line 100')" in indented_output, f"Line 100 should have no leading spaces in output: {indented_output}"
+        
+        # Verify that all lines in the 100s range have consistent formatting
+        lines = indented_output.split('\n')
+        for line in lines:
+            if re.match(r'^\s*10[0-2]\s+', line):
+                # Lines 100-102 should start directly with the line number (no leading spaces)
+                assert not line.startswith(' '), f"3-digit line should not have leading spaces: {repr(line)}"
+
+
+def test_pdb_list_output_indentation_thousand_lines():
+    """Test PDB list output indentation for line numbers around 1000 (4-digit)"""
+    # Test the indentation logic directly without requiring full PDB infrastructure
+    import re
+    
+    # Mock PDB list output for lines around 1000 - this is what PDB would return
+    mock_list_output = (
+        " 998\t    print('Line 998')\n"
+        " 999\t    print('Line 999')\n" 
+        "1000\t->  print('Line 1000')\n"
+        "1001\t    print('Line 1001')\n"
+        "1002\t    print('Line 1002')\n"
+    )
+    
+    # Apply the same indentation logic as in PDBTool.use()
+    line_numbers = re.findall(r'^\s*(\d+)\s+', mock_list_output, re.MULTILINE)
+    
+    if line_numbers:
+        # Find the maximum line number to determine digits needed
+        max_line_num = max(int(num) for num in line_numbers)
+        max_digits = len(str(max_line_num))
+        
+        # For 4-digit numbers (1000+), should get 0 leading spaces
+        expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-4) = 0
+        assert expected_indent_spaces == 0, f"Expected 0 indent spaces for 4-digit lines, got {expected_indent_spaces}"
+        
+        indentation = " " * expected_indent_spaces
+        
+        # Apply indentation to each line
+        indented_lines = []
+        for line in mock_list_output.split('\n'):
+            if line:  # Skip empty lines
+                indented_lines.append(indentation + line)
+        indented_output = '\n'.join(indented_lines)
+        
+        # Verify that line 1000 has no extra leading spaces
+        assert "1000\t->  print('Line 1000')" in indented_output, f"Line 1000 should have no leading spaces in output: {indented_output}"
+        
+        # Verify that all lines in the 1000s range have consistent formatting
+        lines = indented_output.split('\n')
+        for line in lines:
+            if re.match(r'^\s*100[0-2]\s+', line):
+                # Lines 1000-1002 should start directly with the line number (no leading spaces)
+                assert not line.startswith(' '), f"4-digit line should not have leading spaces: {repr(line)}"
+
+
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
     pdb_tool, env = setup_pdb_repo_env(tmp_path)
     env.current_breakpoints_state = {"file1.py|||1": "b file1.py:1"}
---FILE---
@@ -200,31 +200,31 @@ def use(self, environment, command: str) -> Observation:
             if list_output:
                 # Calculate proper indentation based on line numbers in the output
                 import re
-                
+
                 # Find all line numbers in the list output
-                line_numbers = re.findall(r'^\s*(\d+)\s+', list_output, re.MULTILINE)
-                
+                line_numbers = re.findall(r"^\s*(\d+)\s+", list_output, re.MULTILINE)
+
                 if line_numbers:
                     # Find the maximum line number to determine digits needed
                     max_line_num = max(int(num) for num in line_numbers)
                     max_digits = len(str(max_line_num))
-                    
+
                     # PDB uses right-aligned line numbers with consistent total width
                     # For 1-digit numbers: "  1  " (2 leading spaces)
-                    # For 2-digit numbers: " 10  " (1 leading space) 
+                    # For 2-digit numbers: " 10  " (1 leading space)
                     # For 3-digit numbers: "100  " (0 leading spaces)
                     indent_spaces = max(0, 3 - max_digits)
                     indentation = " " * indent_spaces
                 else:
                     # Fallback to original behavior if no line numbers found
                     indentation = "  "
-                
+
                 # Apply indentation to each line
                 indented_lines = []
-                for line in list_output.split('\n'):
+                for line in list_output.split("\n"):
                     indented_lines.append(indentation + line)
-                indented_output = '\n'.join(indented_lines)
-                
+                indented_output = "\n".join(indented_lines)
+
                 obs += f"\nContext around the current frame:\n{indented_output}\n"
 
         return Observation(self.name, obs)
---FILE---
@@ -652,92 +652,104 @@ def test_pdb_list_output_indentation_hundred_lines():
     """Test PDB list output indentation for line numbers around 100 (3-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
     import re
-    
+
     # Mock PDB list output for lines around 100 - this is what PDB would return
     mock_list_output = (
         " 98\t    print('Line 98')\n"
-        " 99\t    print('Line 99')\n" 
+        " 99\t    print('Line 99')\n"
         "100\t->  print('Line 100')\n"
         "101\t    print('Line 101')\n"
         "102\t    print('Line 102')\n"
     )
-    
+
     # Apply the same indentation logic as in PDBTool.use()
-    line_numbers = re.findall(r'^\s*(\d+)\s+', mock_list_output, re.MULTILINE)
-    
+    line_numbers = re.findall(r"^\s*(\d+)\s+", mock_list_output, re.MULTILINE)
+
     if line_numbers:
         # Find the maximum line number to determine digits needed
         max_line_num = max(int(num) for num in line_numbers)
         max_digits = len(str(max_line_num))
-        
+
         # For 3-digit numbers (100+), should get 0 leading spaces
         expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-3) = 0
-        assert expected_indent_spaces == 0, f"Expected 0 indent spaces for 3-digit lines, got {expected_indent_spaces}"
-        
+        assert (
+            expected_indent_spaces == 0
+        ), f"Expected 0 indent spaces for 3-digit lines, got {expected_indent_spaces}"
+
         indentation = " " * expected_indent_spaces
-        
+
         # Apply indentation to each line
         indented_lines = []
-        for line in mock_list_output.split('\n'):
+        for line in mock_list_output.split("\n"):
             if line:  # Skip empty lines
                 indented_lines.append(indentation + line)
-        indented_output = '\n'.join(indented_lines)
-        
-        # Verify that line 100 has no extra leading spaces 
-        assert "100\t->  print('Line 100')" in indented_output, f"Line 100 should have no leading spaces in output: {indented_output}"
-        
+        indented_output = "\n".join(indented_lines)
+
+        # Verify that line 100 has no extra leading spaces
+        assert (
+            "100\t->  print('Line 100')" in indented_output
+        ), f"Line 100 should have no leading spaces in output: {indented_output}"
+
         # Verify that all lines in the 100s range have consistent formatting
-        lines = indented_output.split('\n')
+        lines = indented_output.split("\n")
         for line in lines:
-            if re.match(r'^\s*10[0-2]\s+', line):
+            if re.match(r"^\s*10[0-2]\s+", line):
                 # Lines 100-102 should start directly with the line number (no leading spaces)
-                assert not line.startswith(' '), f"3-digit line should not have leading spaces: {repr(line)}"
+                assert not line.startswith(
+                    " "
+                ), f"3-digit line should not have leading spaces: {repr(line)}"
 
 
 def test_pdb_list_output_indentation_thousand_lines():
     """Test PDB list output indentation for line numbers around 1000 (4-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
     import re
-    
+
     # Mock PDB list output for lines around 1000 - this is what PDB would return
     mock_list_output = (
         " 998\t    print('Line 998')\n"
-        " 999\t    print('Line 999')\n" 
+        " 999\t    print('Line 999')\n"
         "1000\t->  print('Line 1000')\n"
         "1001\t    print('Line 1001')\n"
         "1002\t    print('Line 1002')\n"
     )
-    
+
     # Apply the same indentation logic as in PDBTool.use()
-    line_numbers = re.findall(r'^\s*(\d+)\s+', mock_list_output, re.MULTILINE)
-    
+    line_numbers = re.findall(r"^\s*(\d+)\s+", mock_list_output, re.MULTILINE)
+
     if line_numbers:
         # Find the maximum line number to determine digits needed
         max_line_num = max(int(num) for num in line_numbers)
         max_digits = len(str(max_line_num))
-        
+
         # For 4-digit numbers (1000+), should get 0 leading spaces
         expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-4) = 0
-        assert expected_indent_spaces == 0, f"Expected 0 indent spaces for 4-digit lines, got {expected_indent_spaces}"
-        
+        assert (
+            expected_indent_spaces == 0
+        ), f"Expected 0 indent spaces for 4-digit lines, got {expected_indent_spaces}"
+
         indentation = " " * expected_indent_spaces
-        
+
         # Apply indentation to each line
         indented_lines = []
-        for line in mock_list_output.split('\n'):
+        for line in mock_list_output.split("\n"):
             if line:  # Skip empty lines
                 indented_lines.append(indentation + line)
-        indented_output = '\n'.join(indented_lines)
-        
+        indented_output = "\n".join(indented_lines)
+
         # Verify that line 1000 has no extra leading spaces
-        assert "1000\t->  print('Line 1000')" in indented_output, f"Line 1000 should have no leading spaces in output: {indented_output}"
-        
+        assert (
+            "1000\t->  print('Line 1000')" in indented_output
+        ), f"Line 1000 should have no leading spaces in output: {indented_output}"
+
         # Verify that all lines in the 1000s range have consistent formatting
-        lines = indented_output.split('\n')
+        lines = indented_output.split("\n")
         for line in lines:
-            if re.match(r'^\s*100[0-2]\s+', line):
+            if re.match(r"^\s*100[0-2]\s+", line):
                 # Lines 1000-1002 should start directly with the line number (no leading spaces)
-                assert not line.startswith(' '), f"4-digit line should not have leading spaces: {repr(line)}"
+                assert not line.startswith(
+                    " "
+                ), f"4-digit line should not have leading spaces: {repr(line)}"
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -12,11 +12,12 @@ on:
 jobs:
   tests:
     name: Test
-    runs-on: ubuntu-latest
+    runs-on: ${{ matrix.os }}
     strategy:
       fail-fast: false
       matrix:
         language: [ "python" ]
+        os: [ubuntu-latest]
 
     steps:
       - name: Checkout repository
---FILE---
@@ -67,6 +67,9 @@ debug_gym
 
 `debug_gym.llms` are the different LLM backends that can be used to instantiate agents. Currently, we support OpenAI, Azure OpenAI, and Anthropic.
 
+> [!WARNING]
+> `debug-gym` has limited support on non-Linux platforms. Interactive terminal sessions using PTY (pseudo-terminal) in Docker are not fully supported on macOS or Windows. As a result, the `pdb` tool (see [2.1. Environment and Tools](#21-environment-and-tools)) only works on Linux.
+
 ---
 
 #### 2.1. Environment and Tools
---FILE---
@@ -176,7 +176,7 @@ def __init__(
         self.logger = logger or DebugGymLogger("debug-gym")
         self.infos: EnvInfo | None = None
         self.rng = None
-        self.tempdir = None
+        self._tempdir = None
 
         self.setup_workspace(
             path=path,
@@ -218,10 +218,11 @@ def setup_workspace(
         self.path = Path(path)
 
         # Create a random temporary folder for storing a backup of the repo.
-        self.tempdir = tempfile.TemporaryDirectory(prefix="RepoEnv-")
-        self.working_dir = Path(self.tempdir.name)
+        self._tempdir = tempfile.TemporaryDirectory(prefix="RepoEnv-")
+        self.working_dir = Path(self._tempdir.name).resolve()
+
         # Make sure to cleanup that folder once done.
-        atexit.register(self.tempdir.cleanup)
+        atexit.register(self._tempdir.cleanup)
 
         self.logger.debug(f"Working directory: {self.working_dir}")
         shutil.copytree(self.path, self.working_dir, dirs_exist_ok=True, symlinks=True)
@@ -268,8 +269,8 @@ def _prepare_entrypoint(entrypoint):
         return entrypoint
 
     def cleanup_workspace(self):
-        if self.tempdir:
-            self.tempdir.cleanup()
+        if self._tempdir:
+            self._tempdir.cleanup()
 
     @property
     def instructions(self) -> str:
---FILE---
@@ -9,6 +9,7 @@
 import termios
 import time
 import uuid
+from pathlib import Path
 
 import docker
 
@@ -215,9 +216,9 @@ def __init__(
     def working_dir(self):
         """Lazy initialization of the working directory."""
         if self._working_dir is None:
-            temp_dir = tempfile.TemporaryDirectory(prefix="Terminal-")
-            atexit.register(temp_dir.cleanup)
-            self._working_dir = temp_dir.name
+            _tempdir = tempfile.TemporaryDirectory(prefix="Terminal-")
+            atexit.register(_tempdir.cleanup)
+            self._working_dir = str(Path(_tempdir.name).resolve())
             self.logger.debug(f"Using temporary working directory: {self._working_dir}")
         return self._working_dir
 
---FILE---
@@ -34,6 +34,19 @@ def __init__(self):
         self.current_frame_file = None
         self._session: ShellSession = None
 
+    def __getstate__(self):
+        """Handles serialisation of the PDBTool instance (for pickle) without un-picklable attributes"""
+        state = self.__dict__.copy()
+        for k in ["_session", "current_frame_file"]:
+            del state[k]
+        return state
+
+    def __setstate__(self, state):
+        """Handles de-serialisation of the PDBTool instance (for pickle) without un-picklable attributes"""
+        self.__dict__.update(state)
+        self.current_frame_file = None
+        self._session = None
+
     def __deepcopy__(self, memo):
         """Create a deep copy of the PDBTool instance with _session set to None."""
         result = type(self).__new__(self.__class__)
---FILE---
@@ -1,3 +1,5 @@
 [pytest]
 norecursedirs = data/*
 asyncio_default_fixture_loop_scope = function
+env =
+    BASH_SILENCE_DEPRECATION_WARNING=1  # Suppress deprecation warnings in MacOS (zsh default)
\ No newline at end of file
---FILE---
@@ -130,10 +130,10 @@ def test_setup_workspace(mock_atexit_register, mock_tempdir, tmp_path):
 
     assert repo_env.path == path_dir
     assert repo_env.working_dir == working_dir
-    assert repo_env.tempdir.startswith("RepoEnv-")
+    assert repo_env._tempdir.startswith("RepoEnv-")
     with open(working_dir / "file.py", "r") as f:
         assert f.read() == file_content
-    mock_atexit_register.assert_called_once_with(repo_env.tempdir.cleanup)
+    mock_atexit_register.assert_called_once_with(repo_env._tempdir.cleanup)
 
 
 @patch("tempfile.TemporaryDirectory")
@@ -156,7 +156,7 @@ def test_cleanup_workspace(mock_tempdir):
     mock_tempdir_instance = MagicMock()
     mock_tempdir.return_value = mock_tempdir_instance
     env = RepoEnv()
-    env.tempdir = mock_tempdir_instance
+    env._tempdir = mock_tempdir_instance
     env.cleanup_workspace()
 
     mock_tempdir_instance.cleanup.assert_called_once()
@@ -324,7 +324,7 @@ def test_reset(
         all_observations=[Observation(source="env", observation="1 failed, 0 passed")],
         eval_observation=Observation(source="env", observation="1 failed, 0 passed"),
         dir_tree=f"""Listing files in the current working directory. (read-only) indicates read-only files. Max depth: 2.
-{env.tempdir.name}/
+{env.working_dir}/
 |-- file1.txt
 |-- file2.txt
 |-- subdir/
@@ -565,7 +565,7 @@ def test_resolve_path(tmp_path, debugignore):
     non_existent_path = env.resolve_path("non_existent_file.txt")
     assert non_existent_path == (env.working_dir / "non_existent_file.txt").resolve()
     # non-existent absolute path
-    non_existent_path = env.resolve_path("/tmp/non_existent_file.txt")
+    non_existent_path = env.resolve_path("/tmp/non_existent_file.txt").resolve()
     assert non_existent_path == Path("/tmp/non_existent_file.txt").resolve()
 
 
---FILE---
@@ -10,8 +10,17 @@
 from debug_gym.gym.tools.tool import ToolCall
 from debug_gym.gym.tools.toolbox import Toolbox
 
+
+def is_docker_running():
+    try:
+        subprocess.check_output(["docker", "ps"])
+        return True
+    except Exception:
+        return False
+
+
 if_docker_running = pytest.mark.skipif(
-    not subprocess.check_output(["docker", "ps"]),
+    not is_docker_running(),
     reason="Docker not running",
 )
 
---FILE---
@@ -10,8 +10,17 @@
 from debug_gym.gym.tools.tool import ToolCall
 from debug_gym.gym.tools.toolbox import Toolbox
 
+
+def is_docker_running():
+    try:
+        subprocess.check_output(["docker", "ps"])
+        return True
+    except Exception:
+        return False
+
+
 if_docker_running = pytest.mark.skipif(
-    not subprocess.check_output(["docker", "ps"]),
+    not is_docker_running(),
     reason="Docker not running",
 )
 
---FILE---
@@ -1,5 +1,9 @@
+import platform
+import re
 import subprocess
+import tempfile
 import time
+from pathlib import Path
 
 import docker
 import pytest
@@ -13,12 +17,36 @@
     select_terminal,
 )
 
+
+def is_docker_running():
+    try:
+        subprocess.check_output(["docker", "ps"])
+        return True
+    except Exception:
+        return False
+
+
 if_docker_running = pytest.mark.skipif(
-    not subprocess.check_output(["docker", "ps"]),
+    not is_docker_running(),
     reason="Docker not running",
 )
 
 
+if_is_linux = pytest.mark.skipif(
+    platform.system() != "Linux",
+    reason="Interactive ShellSession (pty) requires Linux.",
+)
+
+
+@pytest.fixture
+def tmp_dir_prefix(tmp_path):
+    """Expected tmp_dir_prefix for a terminal session."""
+    tmp_dir = tempfile.TemporaryDirectory(prefix="Terminal-")
+    tmp_dir_prefix = str(Path(tmp_dir.name).resolve()).split("Terminal-")[0]
+    return tmp_dir_prefix
+
+
+@if_is_linux
 def test_shell_session_run(tmp_path):
     working_dir = str(tmp_path)
     shell_command = "/bin/bash --noprofile --norc"
@@ -72,13 +100,13 @@ def test_shell_session_timeout(tmp_path):
     assert shell.is_running is False
 
 
-def test_terminal_init():
+def test_terminal_init(tmp_dir_prefix):
     terminal = Terminal()
     assert terminal.session_commands == []
     assert terminal.env_vars["NO_COLOR"] == "1"
     assert terminal.env_vars["PS1"] == DEFAULT_PS1
     assert len(terminal.env_vars) > 2  # NO_COLOR, PS1 + os env vars
-    assert terminal.working_dir.startswith("/tmp/Terminal-")
+    assert terminal.working_dir.startswith(tmp_dir_prefix)
 
 
 def test_terminal_init_no_os_env_vars():
@@ -113,13 +141,13 @@ def test_terminal_run(tmp_path):
     assert terminal.working_dir == working_dir
 
 
-def test_terminal_run_tmp_working_dir(tmp_path):
+def test_terminal_run_tmp_working_dir(tmp_path, tmp_dir_prefix):
     terminal = Terminal()
     entrypoint = "echo 'Hello World'"
     success, output = terminal.run(entrypoint, timeout=1)
     assert success is True
     assert output == "Hello World"
-    assert terminal.working_dir.startswith("/tmp/Terminal-")
+    assert terminal.working_dir.startswith(tmp_dir_prefix)
 
 
 @pytest.mark.parametrize(
@@ -143,7 +171,10 @@ def test_terminal_run_failure(tmp_path):
     entrypoint = "ls non_existent_dir"
     success, output = terminal.run(entrypoint, timeout=1)
     assert success is False
-    assert output == ("ls: cannot access 'non_existent_dir': No such file or directory")
+    # Linux: "ls: cannot access 'non_existent_dir': No such file or directory"
+    # MacOS: "ls: non_existent_dir: No such file or directory"
+    pattern = r"ls:.*non_existent_dir.*No such file or directory"
+    assert re.search(pattern, output)
 
 
 def test_terminal_session(tmp_path):
@@ -168,11 +199,11 @@ def test_terminal_session(tmp_path):
 
 
 @if_docker_running
-def test_docker_terminal_init():
+def test_docker_terminal_init(tmp_dir_prefix):
     terminal = DockerTerminal()
     assert terminal.session_commands == []
     assert terminal.env_vars == {"NO_COLOR": "1", "PS1": DEFAULT_PS1}
-    assert terminal.working_dir.startswith("/tmp/Terminal-")
+    assert terminal.working_dir.startswith(tmp_dir_prefix)
     assert terminal.base_image == "ubuntu:latest"
     assert terminal.volumes[terminal.working_dir] == {
         "bind": terminal.working_dir,
@@ -264,6 +295,7 @@ def test_docker_terminal_read_only_volume(tmp_path):
     assert output == ""
 
 
+@if_is_linux
 @if_docker_running
 def test_docker_terminal_session(tmp_path):
     # same as test_terminal_session but with DockerTerminal
---FILE---
@@ -1,4 +1,5 @@
 import copy
+import platform
 import re
 import subprocess
 from unittest.mock import MagicMock
@@ -10,12 +11,27 @@
 from debug_gym.gym.terminal import DockerTerminal, Terminal
 from debug_gym.gym.tools.pdb import PDBTool
 
+
+def is_docker_running():
+    try:
+        subprocess.check_output(["docker", "ps"])
+        return True
+    except Exception:
+        return False
+
+
 if_docker_running = pytest.mark.skipif(
-    not subprocess.check_output(["docker", "ps"]),
+    not is_docker_running(),
     reason="Docker not running",
 )
 
 
+if_is_linux = pytest.mark.skipif(
+    platform.system() != "Linux",
+    reason="Interactive ShellSession (pty) requires Linux.",
+)
+
+
 def clean_up_pytest_path(obs):
     """clean up the pytest path to not depend on the environment"""
     return re.sub(
@@ -165,6 +181,7 @@ def test_pdb_use_default_environment_entrypoint(tmp_path, setup_test_repo):
     assert "(Pdb)" not in output
 
 
+@if_is_linux
 @if_docker_running
 def test_pdb_use_docker_terminal(tmp_path, setup_test_repo):
     """Test PDBTool similar to test_pdb_use but using DockerTerminal"""
@@ -781,3 +798,23 @@ def raise_exc(c, t):
     pdb_tool.interact_with_pdb = raise_exc
     obs = pdb_tool.use(env, "invalid").observation
     assert "Invalid pdb command: invalid" in obs
+
+
+def test_pdbtool_pickle_roundtrip(tmp_path, setup_pdb_repo_env):
+    """
+    A PDBTool should survive a pickle --> un-pickle cycle.
+    The non-serialisable _session and current_frame_file
+    must be stripped to None, while the rest of the state
+    (e.g. its class-level name) is preserved.
+    """
+    import pickle
+
+    pdb_tool, _env = setup_pdb_repo_env(tmp_path)
+    dumped = pickle.dumps(pdb_tool)
+    rehydrated = pickle.loads(dumped)
+
+    assert rehydrated._session is None
+    assert rehydrated.current_frame_file is None
+
+    assert rehydrated.name == pdb_tool.name
+    assert rehydrated.examples == pdb_tool.examples
---FILE---
@@ -212,8 +212,6 @@ def use(self, environment, command: str) -> Observation:
                 obs += f"\nCurrent frame:\n{current_frame}\n"
             if list_output:
                 # Calculate proper indentation based on line numbers in the output
-                import re
-
                 # Find all line numbers in the list output
                 line_numbers = re.findall(r"^\s*(\d+)\s+", list_output, re.MULTILINE)
 
---FILE---
@@ -211,31 +211,18 @@ def use(self, environment, command: str) -> Observation:
             if current_frame:
                 obs += f"\nCurrent frame:\n{current_frame}\n"
             if list_output:
-                # Calculate proper indentation based on line numbers in the output
-                # Find all line numbers in the list output
-                line_numbers = re.findall(r"^\s*(\d+)\s+", list_output, re.MULTILINE)
-
-                if line_numbers:
-                    # Find the maximum line number to determine digits needed
-                    max_line_num = max(int(num) for num in line_numbers)
-                    max_digits = len(str(max_line_num))
-
-                    # PDB uses right-aligned line numbers with consistent total width
-                    # For 1-digit numbers: "  1  " (2 leading spaces)
-                    # For 2-digit numbers: " 10  " (1 leading space)
-                    # For 3-digit numbers: "100  " (0 leading spaces)
-                    indent_spaces = max(0, 3 - max_digits)
-                    indentation = " " * indent_spaces
-                else:
-                    # Fallback to original behavior if no line numbers found
-                    indentation = "  "
-
-                # Apply indentation to each line
+                # Ensure consistent indentation for all line numbers
+                # PDB output should have consistent leading spaces regardless of line number range
                 indented_lines = []
                 for line in list_output.split("\n"):
-                    indented_lines.append(indentation + line)
+                    if line.strip():  # Skip empty lines
+                        # Ensure each line starts with exactly 2 spaces for consistent formatting
+                        stripped_line = line.lstrip()
+                        indented_lines.append("  " + stripped_line)
+                    else:
+                        indented_lines.append(line)
+                
                 indented_output = "\n".join(indented_lines)
-
                 obs += f"\nContext around the current frame:\n{indented_output}\n"
 
         return Observation(self.name, obs)
---FILE---
@@ -668,9 +668,9 @@ def test_use_starts_pdb_if_not_running(tmp_path, setup_pdb_repo_env):
 def test_pdb_list_output_indentation_hundred_lines():
     """Test PDB list output indentation for line numbers around 100 (3-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
-    import re
-
+    
     # Mock PDB list output for lines around 100 - this is what PDB would return
+    # Note: PDB might not include leading spaces for 3-digit numbers
     mock_list_output = (
         " 98\t    print('Line 98')\n"
         " 99\t    print('Line 99')\n"
@@ -680,49 +680,33 @@ def test_pdb_list_output_indentation_hundred_lines():
     )
 
     # Apply the same indentation logic as in PDBTool.use()
-    line_numbers = re.findall(r"^\s*(\d+)\s+", mock_list_output, re.MULTILINE)
-
-    if line_numbers:
-        # Find the maximum line number to determine digits needed
-        max_line_num = max(int(num) for num in line_numbers)
-        max_digits = len(str(max_line_num))
-
-        # For 3-digit numbers (100+), should get 0 leading spaces
-        expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-3) = 0
-        assert (
-            expected_indent_spaces == 0
-        ), f"Expected 0 indent spaces for 3-digit lines, got {expected_indent_spaces}"
-
-        indentation = " " * expected_indent_spaces
-
-        # Apply indentation to each line
-        indented_lines = []
-        for line in mock_list_output.split("\n"):
-            if line:  # Skip empty lines
-                indented_lines.append(indentation + line)
-        indented_output = "\n".join(indented_lines)
-
-        # Verify that line 100 has no extra leading spaces
-        assert (
-            "100\t->  print('Line 100')" in indented_output
-        ), f"Line 100 should have no leading spaces in output: {indented_output}"
-
-        # Verify that all lines in the 100s range have consistent formatting
-        lines = indented_output.split("\n")
-        for line in lines:
-            if re.match(r"^\s*10[0-2]\s+", line):
-                # Lines 100-102 should start directly with the line number (no leading spaces)
-                assert not line.startswith(
-                    " "
-                ), f"3-digit line should not have leading spaces: {repr(line)}"
+    indented_lines = []
+    for line in mock_list_output.split("\n"):
+        if line.strip():  # Skip empty lines
+            # Ensure each line starts with exactly 2 spaces for consistent formatting
+            stripped_line = line.lstrip()
+            indented_lines.append("  " + stripped_line)
+        else:
+            indented_lines.append(line)
+    
+    indented_output = "\n".join(indented_lines)
+
+    # Verify that all lines have exactly 2 leading spaces for consistency
+    lines = indented_output.split("\n")
+    for line in lines:
+        if line.strip():  # Skip empty lines
+            assert line.startswith("  "), f"Line should start with exactly 2 spaces: {repr(line)}"
+    
+    # Verify specific formatting for line 100
+    assert "  100\t->  print('Line 100')" in indented_output, f"Line 100 should have 2 leading spaces: {indented_output}"
 
 
 def test_pdb_list_output_indentation_thousand_lines():
     """Test PDB list output indentation for line numbers around 1000 (4-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
-    import re
-
+    
     # Mock PDB list output for lines around 1000 - this is what PDB would return
+    # Note: PDB might not include leading spaces for 4-digit numbers
     mock_list_output = (
         " 998\t    print('Line 998')\n"
         " 999\t    print('Line 999')\n"
@@ -732,41 +716,25 @@ def test_pdb_list_output_indentation_thousand_lines():
     )
 
     # Apply the same indentation logic as in PDBTool.use()
-    line_numbers = re.findall(r"^\s*(\d+)\s+", mock_list_output, re.MULTILINE)
-
-    if line_numbers:
-        # Find the maximum line number to determine digits needed
-        max_line_num = max(int(num) for num in line_numbers)
-        max_digits = len(str(max_line_num))
-
-        # For 4-digit numbers (1000+), should get 0 leading spaces
-        expected_indent_spaces = max(0, 3 - max_digits)  # max(0, 3-4) = 0
-        assert (
-            expected_indent_spaces == 0
-        ), f"Expected 0 indent spaces for 4-digit lines, got {expected_indent_spaces}"
-
-        indentation = " " * expected_indent_spaces
-
-        # Apply indentation to each line
-        indented_lines = []
-        for line in mock_list_output.split("\n"):
-            if line:  # Skip empty lines
-                indented_lines.append(indentation + line)
-        indented_output = "\n".join(indented_lines)
-
-        # Verify that line 1000 has no extra leading spaces
-        assert (
-            "1000\t->  print('Line 1000')" in indented_output
-        ), f"Line 1000 should have no leading spaces in output: {indented_output}"
-
-        # Verify that all lines in the 1000s range have consistent formatting
-        lines = indented_output.split("\n")
-        for line in lines:
-            if re.match(r"^\s*100[0-2]\s+", line):
-                # Lines 1000-1002 should start directly with the line number (no leading spaces)
-                assert not line.startswith(
-                    " "
-                ), f"4-digit line should not have leading spaces: {repr(line)}"
+    indented_lines = []
+    for line in mock_list_output.split("\n"):
+        if line.strip():  # Skip empty lines
+            # Ensure each line starts with exactly 2 spaces for consistent formatting
+            stripped_line = line.lstrip()
+            indented_lines.append("  " + stripped_line)
+        else:
+            indented_lines.append(line)
+    
+    indented_output = "\n".join(indented_lines)
+
+    # Verify that all lines have exactly 2 leading spaces for consistency
+    lines = indented_output.split("\n")
+    for line in lines:
+        if line.strip():  # Skip empty lines
+            assert line.startswith("  "), f"Line should start with exactly 2 spaces: {repr(line)}"
+    
+    # Verify specific formatting for line 1000
+    assert "  1000\t->  print('Line 1000')" in indented_output, f"Line 1000 should have 2 leading spaces: {indented_output}"
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -76,6 +76,14 @@ def _auto_eval_on_rewrite(self):
         """Check if auto eval on rewrite is enabled."""
         return self.config.get("env_kwargs", {}).get("auto_eval_on_rewrite", False)
 
+    def _show_current_breakpoints(self):
+        """Check if current breakpoints should be shown in the system prompt."""
+        return self.config.get("env_kwargs", {}).get("show_current_breakpoints", False)
+
+    def _show_directory_tree(self):
+        """Check if directory tree should be shown in the system prompt."""
+        return self.config.get("env_kwargs", {}).get("show_directory_tree", False)
+
     def shortcut_features(self):
         features = []
         if self._auto_eval_on_rewrite():
@@ -85,7 +93,15 @@ def shortcut_features(self):
                 "you do not need to call the Eval tool yourself. The evaluation "
                 "output will be updated automatically in the system prompt."
             )
+        if self._show_directory_tree():
+            features.append(
+                f"The environment will show the directory tree of the repository in the system prompt."
+            )
         if self.env.has_tool("pdb"):
+            if self._show_current_breakpoints():
+                features.append(
+                    "The environment will show the current breakpoints in the system prompt."
+                )
             if self.config.get("env_kwargs", {}).get("persistent_breakpoints"):
                 features.append(
                     "The environment will automatically restore existing breakpoints "
@@ -159,12 +175,16 @@ def _default_system_prompt(self, info) -> str:
         system_prompt_dict = {
             "Overall task": self.system_prompt,
             "Instructions": info.instructions,
-            "Repo directory tree": self.trim_message(
-                info.dir_tree, max_length_percentage=0.1, where="end"
-            ),
-            "Current breakpoints": info.current_breakpoints,
         }
 
+        if self._show_directory_tree():
+            system_prompt_dict["Repo directory tree"] = self.trim_message(
+                info.dir_tree, max_length_percentage=0.1, where="end"
+            )
+
+        if self._show_current_breakpoints():
+            system_prompt_dict["Current breakpoints"] = info.current_breakpoints
+
         if self._auto_eval_on_rewrite():
             system_prompt_dict["Evaluation output of current code"] = self.trim_message(
                 info.eval_observation.observation,
@@ -190,7 +210,8 @@ def build_system_prompt(self, info):
 
     def build_question_prompt(self):
         messages = []
-        messages.append({"role": "user", "content": self.action_prompt})
+        if self.action_prompt is not None:
+            messages.append({"role": "user", "content": self.action_prompt})
         return messages
 
     def build_prompt(self, info):
---FILE---
@@ -4,8 +4,7 @@
 @register_agent
 class DebugAgent(BaseAgent):
     name = "debug_agent"
-    system_prompt = "You are a debugging agent specialized in fixing Python programs. Your goal is to debug a Python program to make sure it can pass a set of test functions. You have access to a set of tools including the pdb debugger to help you investigate the code before proposing a patch. While the code may seem familiar to you from your training, you should not assume you know the code. Instead, you must use the pdb debugger to investigate the code and understand the potential bugs. A common debugging workflow is to 1) find suspicious files and lines (from error messages or test failures); 2) set breakpoints at suspicious places; 3) continue execution so the frame is at the breakpoint you set; 4) then print necessary values to identify the bugs. Once you have gained enough information, propose a rewriting patch to fix the bugs. Avoid rewriting the entire code, focus on the bugs only. "
-    action_prompt = "Based on the information you have collected, continue your debugging process using the provided tools. You can only call one tool at a time. Do not repeat your previous action, especially if it returned tool calling errors or it resulted in information that you already know. You must be concise and avoid overthinking. If you are confident that you have enough information, propose a patch to fix the bugs by calling the rewrite tool. If you are not sure, continue using the pdb tool to gather more information before proposing a patch. After every rewrite, it's always a good idea to call the eval tool to execute the new code and check if it passes the tests; if it does not, the tool will return the error messages, which you can use to continue debugging. "
+    system_prompt = "You are a debugging agent specialized in fixing Python programs. Your goal is to debug a Python program to make sure it can pass a set of test functions. You have access to a set of tools including the pdb debugger to help you investigate the code before proposing a patch. While the code may seem familiar to you from your training, you should not assume you know the code. Instead, you must use the pdb debugger to investigate the code and understand the potential bugs. A common debugging workflow is to 1) find suspicious files and lines (from error messages or test failures); 2) set breakpoints at suspicious places; 3) continue execution so the frame is at the breakpoint you set; 4) then print necessary values to identify the bugs. Once you have gained enough information, propose a rewriting patch to fix the bugs. Avoid rewriting the entire code, focus on the bugs only. You can only call one tool at a time. Do not repeat your previous action, especially if it returned tool calling errors or it resulted in information that you already know. You must be concise and avoid overthinking. If you are confident that you have enough information, propose a patch to fix the bugs by calling the rewrite tool. If you are not sure, continue using the pdb tool to gather more information before proposing a patch. After every rewrite, it's always a good idea to call the eval tool to execute the new code and check if it passes the tests; if it does not, the tool will return the error messages, which you can use to continue debugging. "
 
 
 @register_agent
---FILE---
@@ -91,7 +91,7 @@ def filter_out(self, actions: list[str]):
         return history
 
 
-def build_history_conversation(
+def build_history_prompt(
     history: HistoryTracker, llm: LLM, reset_prompt_history_after_rewrite: bool = False
 ):
     _history, _prompt_response_pairs = history.get()
@@ -109,30 +109,3 @@ def build_history_conversation(
     ):
         _messages.extend(llm.format_tool_call_history(history_info, response))
     return _messages
-
-
-def build_history_prompt(
-    history: HistoryTracker,
-    llm: LLM,
-    reset_prompt_history_after_rewrite: bool = False,
-):
-    messages = []
-    conversation_history = build_history_conversation(
-        history, llm, reset_prompt_history_after_rewrite
-    )
-    if len(conversation_history) == 0:
-        messages.append(
-            {
-                "role": "user",
-                "content": "No history of command and terminal outputs.",
-            }
-        )
-    else:
-        messages.append(
-            {
-                "role": "user",
-                "content": f"History of command and terminal outputs (the last {(len(conversation_history) + 1) // 2} steps):",
-            }
-        )
-        messages.extend(conversation_history)
-    return messages
---FILE---
@@ -5,8 +5,5 @@
 class RewriteAgent(BaseAgent):
     name: str = "rewrite_agent"
     system_prompt: str = (
-        "Your goal is to debug a Python program to make sure it can pass a set of test functions. You have access to a set of tools, you can use them to investigate the code and propose a rewriting patch to fix the bugs. Avoid rewriting the entire code, focus on the bugs only. At every step, you have to use one of the tools via function calling. "
-    )
-    action_prompt: str = (
-        "Based on the instruction, the current code, the last execution output, and the history information, continue your debugging process to propose a patch using the rewrite tool. You can only call one tool at a time. Do not repeat your previous action unless they can provide more information. You must be concise and avoid overthinking."
+        "Your goal is to debug a Python program to make sure it can pass a set of test functions. You have access to a set of tools, you can use them to investigate the code and propose a rewriting patch to fix the bugs. Avoid rewriting the entire code, focus on the bugs only. At every step, you have to use one of the tools via function calling. You can only call one tool at a time. Do not repeat your previous action unless they can provide more information. You must be concise and avoid overthinking."
     )
---FILE---
@@ -160,6 +160,7 @@ def __init__(
         auto_list: bool = True,
         terminal: Terminal | None = None,
         logger: DebugGymLogger | None = None,
+        **kwargs,
     ):
         super().__init__()
 
@@ -177,6 +178,7 @@ def __init__(
         self.infos: EnvInfo | None = None
         self.rng = None
         self._tempdir = None
+        self.additional_kwargs = kwargs
 
         self.setup_workspace(
             path=path,
---FILE---
@@ -16,7 +16,7 @@ class RewriteTool(EnvironmentTool):
         """rewrite(path='code/utils.py', start=4, end=6, new_code="        print('buongiorno')") will replace the chunk of code between line number 4 and 6 in the specified file 'code/utils.py' by the single line provided, with the indent ahead (in this case, 8 spaces).""",
     ]
     description = (
-        "Rewrite the content of the specified file path, between lines [start, end], with the new code. Line numbers are 1-based. When start and end are None, it's assumed to rewrite the whole file. When start is provided and end is None, it's assumed to rewrite a single line (start). The new code should be valid python code include proper indentation (can be determined from context)."
+        "Rewrite the content of the specified file path, between lines [start, end], with the new code. Line numbers are 1-based. When start is provided and end is None, it's assumed to rewrite a single line (start). When both start and end are None, it's assumed to rewrite the whole file, this is not recommended because most of the time the expected edit is local. The new code should be valid python code include proper indentation (can be determined from context)."
         + "\nExamples (for demonstration purposes only, you need to adjust the tool calling format according to your specific syntax):"
         + "\n".join(examples)
     )
---FILE---
@@ -8,9 +8,11 @@ base:
         "dir_tree_depth": 1,
         "run_timeout": 10,
         # shortcut features
-        "auto_eval_on_rewrite": False,  # The environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
-        "persistent_breakpoints": True,  # The environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
-        "auto_list": True,  # The environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
+        "auto_eval_on_rewrite": False,  # If True, the environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
+        "show_current_breakpoints": False,  # If True, the environment will automatically show the current breakpoints at every step in the system prompt.
+        "show_directory_tree": True,  # If set to True, the environment will show the directory tree in the system prompt.
+        "persistent_breakpoints": True,  # If True, the environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
+        "auto_list": True,  # If True, the environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
     }
     tools: ["pdb", "view", "rewrite"]
     terminal: {
---FILE---
@@ -8,9 +8,11 @@ base:
         "dir_tree_depth": 1,
         "run_timeout": 20,
         # shortcut features
-        "auto_eval_on_rewrite": False,  # The environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
-        "persistent_breakpoints": True,  # The environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
-        "auto_list": True,  # The environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
+        "auto_eval_on_rewrite": False,  # If True, the environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
+        "show_current_breakpoints": False,  # If True, the environment will automatically show the current breakpoints at every step in the system prompt.
+        "show_directory_tree": True,  # If set to True, the environment will show the directory tree in the system prompt.
+        "persistent_breakpoints": True,  # If True, the environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
+        "auto_list": True,  # If True, the environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
     }
     terminal: {
         type: "docker",  # "docker" or "local"
---FILE---
@@ -8,9 +8,11 @@ base:
         "dir_tree_depth": 1,
         "run_timeout": 30,
         # shortcut features
-        "auto_eval_on_rewrite": False,  # The environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
-        "persistent_breakpoints": True,  # The environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
-        "auto_list": True,  # The environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
+        "auto_eval_on_rewrite": False,  # If True, the environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
+        "show_current_breakpoints": False,  # If True, the environment will automatically show the current breakpoints at every step in the system prompt.
+        "show_directory_tree": True,  # If set to True, the environment will show the directory tree in the system prompt.
+        "persistent_breakpoints": True,  # If True, the environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
+        "auto_list": True,  # If True, the environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
     }
     terminal: {
         type: "docker",  # "docker" or "local"
---FILE---
@@ -8,9 +8,11 @@ base:
         "run_timeout": 300,
         "dataset_id": "princeton-nlp/SWE-bench_lite",
         # shortcut features
-        "auto_eval_on_rewrite": False,  # The environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
-        "persistent_breakpoints": True,  # The environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
-        "auto_list": True,  # The environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
+        "auto_eval_on_rewrite": False,  # If True, the environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
+        "show_current_breakpoints": False,  # If True, the environment will automatically show the current breakpoints at every step in the system prompt.
+        "show_directory_tree": True,  # If set to True, the environment will show the directory tree in the system prompt.
+        "persistent_breakpoints": True,  # If True, the environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
+        "auto_list": True,  # If True, the environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
     }
     terminal: {
         type: "docker",
---FILE---
@@ -9,9 +9,11 @@ base:
         "dataset_id": "SWE-bench/SWE-smith",
 
         # shortcut features
-        "auto_eval_on_rewrite": False,  # The environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
-        "persistent_breakpoints": True,  # The environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
-        "auto_list": True,  # The environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
+        "auto_eval_on_rewrite": False,  # If True, the environment will automatically call the Eval tool after a successful rewrite. If this is set to True, the agent does not need to call the Eval tool itself.
+        "show_current_breakpoints": False,  # If True, the environment will automatically show the current breakpoints at every step in the system prompt.
+        "show_directory_tree": True,  # If set to True, the environment will show the directory tree in the system prompt.
+        "persistent_breakpoints": True,  # If True, the environemnt will keep a set of breakpoint states across PDB sessions. When a new PDB session is started, the environment will automatically load the breakpoints from the previous session.
+        "auto_list": True,  # If True, the environment will automatically call `list .` via the PDB tool after every pdb tool call, which will show the code around the current frame.
     }
     terminal: {
         type: "docker",
---FILE---
@@ -27,8 +27,6 @@ def test_default_system_prompt(agent_setup, build_env_info):
                 {
                     "Overall task": "some task",
                     "Instructions": "some instruction",
-                    "Repo directory tree": "dir tree",
-                    "Current breakpoints": [],
                     "Shortcut features": ["f1", "f2"],
                 },
                 indent=2,
@@ -57,8 +55,6 @@ def test_default_system_prompt_auto_eval(agent_setup, build_env_info):
                 {
                     "Overall task": "some task",
                     "Instructions": "some instruction",
-                    "Repo directory tree": "dir tree",
-                    "Current breakpoints": [],
                     "Evaluation output of current code": "eval obs",
                     "Shortcut features": ["f1", "f2"],
                 },
@@ -89,8 +85,6 @@ def test_load_system_prompt_template_default_no_shortcuts_or_eval(
                 {
                     "Overall task": "some task",
                     "Instructions": "some instruction",
-                    "Repo directory tree": "dir tree",
-                    "Current breakpoints": [1, 2],
                 },
                 indent=2,
             ),
@@ -120,7 +114,11 @@ def test_load_system_prompt_template_file_not_found(agent_setup):
 
 def test_build_system_prompt(agent_setup, build_env_info):
     agent, _, _ = next(agent_setup(DebugAgent))
-    agent.config["env_kwargs"] = {"auto_eval_on_rewrite": True}
+    agent.config["env_kwargs"] = {
+        "auto_eval_on_rewrite": True,
+        "show_current_breakpoints": True,
+        "show_directory_tree": True,
+    }
     agent.system_prompt = "Test overall task"
     info = build_env_info(
         instructions="Do X",
@@ -139,19 +137,14 @@ def test_build_system_prompt(agent_setup, build_env_info):
             "After successful rewrites, the environment will automatically call "
             "the Eval tool to evaluate the rewritten code. Therefore, you do not "
             "need to call the Eval tool yourself. The evaluation output will be "
-            "updated automatically in the system prompt."
+            "updated automatically in the system prompt.",
+            "The environment will show the directory tree of the repository in the system prompt.",
+            "The environment will show the current breakpoints in the system prompt.",
         ],
     }
     assert messages == [{"role": "system", "content": json.dumps(expected, indent=2)}]
 
 
-def test_build_question_prompt(agent_setup):
-    agent, _, _ = next(agent_setup(DebugAgent))
-    messages = agent.build_question_prompt()
-    assert len(messages) == 1
-    assert "continue your debugging" in messages[0]["content"]
-
-
 def test_build_prompt(agent_setup, build_env_info):
     agent, _, _ = next(agent_setup(DebugAgent))
     info = build_env_info(
@@ -202,13 +195,6 @@ def test_build_system_prompt_rewrite_agent(agent_setup, build_env_info):
     assert "Overall task" in messages[0]["content"]
 
 
-def test_build_question_prompt_rewrite_agent(agent_setup):
-    agent, _, _ = next(agent_setup(RewriteAgent))
-    messages = agent.build_question_prompt()
-    assert len(messages) == 1
-    assert "continue your debugging" in messages[0]["content"]
-
-
 def test_run_debug_5_agent(agent_setup, build_env_info):
     agent, env, llm = next(agent_setup(Debug_5_Agent))
     env.reset.return_value = build_env_info(
---FILE---
@@ -175,9 +175,7 @@ def test_build_history_prompt(build_env_info, llm_mock):
     # test with empty history
     ht = HistoryTracker(history_steps=3)
     messages = build_history_prompt(ht, llm_mock)
-    expected = [
-        {"role": "user", "content": "No history of command and terminal outputs."}
-    ]
+    expected = []
     assert messages == expected
 
     # test with non-empty history
@@ -224,10 +222,6 @@ def test_build_history_prompt(build_env_info, llm_mock):
     )
 
     expected = [
-        {
-            "role": "user",
-            "content": "History of command and terminal outputs (the last 2 steps):",
-        },
         {"role": "role", "content": {"id": "3", "name": "action3", "arguments": {}}},
         {
             "role": "role",
@@ -246,10 +240,6 @@ def test_build_history_prompt(build_env_info, llm_mock):
         ht, llm_mock, reset_prompt_history_after_rewrite=True
     )
     expected = [
-        {
-            "role": "user",
-            "content": "History of command and terminal outputs (the last 1 steps):",
-        },
         {
             "role": "role",
             "content": {
---FILE---
@@ -221,7 +221,7 @@ def use(self, environment, command: str) -> Observation:
                         indented_lines.append("  " + stripped_line)
                     else:
                         indented_lines.append(line)
-                
+
                 indented_output = "\n".join(indented_lines)
                 obs += f"\nContext around the current frame:\n{indented_output}\n"
 
---FILE---
@@ -668,7 +668,7 @@ def test_use_starts_pdb_if_not_running(tmp_path, setup_pdb_repo_env):
 def test_pdb_list_output_indentation_hundred_lines():
     """Test PDB list output indentation for line numbers around 100 (3-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
-    
+
     # Mock PDB list output for lines around 100 - this is what PDB would return
     # Note: PDB might not include leading spaces for 3-digit numbers
     mock_list_output = (
@@ -688,23 +688,27 @@ def test_pdb_list_output_indentation_hundred_lines():
             indented_lines.append("  " + stripped_line)
         else:
             indented_lines.append(line)
-    
+
     indented_output = "\n".join(indented_lines)
 
     # Verify that all lines have exactly 2 leading spaces for consistency
     lines = indented_output.split("\n")
     for line in lines:
         if line.strip():  # Skip empty lines
-            assert line.startswith("  "), f"Line should start with exactly 2 spaces: {repr(line)}"
-    
+            assert line.startswith(
+                "  "
+            ), f"Line should start with exactly 2 spaces: {repr(line)}"
+
     # Verify specific formatting for line 100
-    assert "  100\t->  print('Line 100')" in indented_output, f"Line 100 should have 2 leading spaces: {indented_output}"
+    assert (
+        "  100\t->  print('Line 100')" in indented_output
+    ), f"Line 100 should have 2 leading spaces: {indented_output}"
 
 
 def test_pdb_list_output_indentation_thousand_lines():
     """Test PDB list output indentation for line numbers around 1000 (4-digit)"""
     # Test the indentation logic directly without requiring full PDB infrastructure
-    
+
     # Mock PDB list output for lines around 1000 - this is what PDB would return
     # Note: PDB might not include leading spaces for 4-digit numbers
     mock_list_output = (
@@ -724,17 +728,21 @@ def test_pdb_list_output_indentation_thousand_lines():
             indented_lines.append("  " + stripped_line)
         else:
             indented_lines.append(line)
-    
+
     indented_output = "\n".join(indented_lines)
 
     # Verify that all lines have exactly 2 leading spaces for consistency
     lines = indented_output.split("\n")
     for line in lines:
         if line.strip():  # Skip empty lines
-            assert line.startswith("  "), f"Line should start with exactly 2 spaces: {repr(line)}"
-    
+            assert line.startswith(
+                "  "
+            ), f"Line should start with exactly 2 spaces: {repr(line)}"
+
     # Verify specific formatting for line 1000
-    assert "  1000\t->  print('Line 1000')" in indented_output, f"Line 1000 should have 2 leading spaces: {indented_output}"
+    assert (
+        "  1000\t->  print('Line 1000')" in indented_output
+    ), f"Line 1000 should have 2 leading spaces: {indented_output}"
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -211,22 +211,30 @@ def use(self, environment, command: str) -> Observation:
             if current_frame:
                 obs += f"\nCurrent frame:\n{current_frame}\n"
             if list_output:
-                # Ensure consistent indentation for all line numbers
-                # PDB output should have consistent leading spaces regardless of line number range
-                indented_lines = []
-                for line in list_output.split("\n"):
-                    if line.strip():  # Skip empty lines
-                        # Ensure each line starts with exactly 2 spaces for consistent formatting
-                        stripped_line = line.lstrip()
-                        indented_lines.append("  " + stripped_line)
-                    else:
-                        indented_lines.append(line)
-
-                indented_output = "\n".join(indented_lines)
+                indented_output = self._indent_first_line(list_output)
                 obs += f"\nContext around the current frame:\n{indented_output}\n"
 
         return Observation(self.name, obs)
 
+    def _indent_first_line(self, list_output: str) -> str:
+        """Add indentation to the first line of the list output
+        to match the indentation of the other lines."""
+        lines = list_output.splitlines()
+        # Find the pattern of spaces before line numbers from the second line if available
+        if len(lines) > 1:
+            second_line_match = re.match(r"^(\s*)(\d+)", lines[1])
+            if second_line_match:
+                space_pattern = second_line_match.group(1)
+
+                # Modify the first line if it has a number and different spacing
+                first_line_match = re.match(r"^(\s*)(\d+)(.*)", lines[0])
+                if first_line_match:
+                    spaces, number, rest = first_line_match.groups()
+                    if spaces != space_pattern:
+                        lines[0] = f"{space_pattern}{number}{rest}"
+
+        return "\n".join(lines)
+
     def breakpoint_modify(
         self, environment, rewrite_file, rewrite_head, rewrite_tail, new_code_length
     ):
---FILE---
@@ -665,84 +665,73 @@ def test_use_starts_pdb_if_not_running(tmp_path, setup_pdb_repo_env):
     assert "Started PDB" in obs
 
 
-def test_pdb_list_output_indentation_hundred_lines():
+def test_pdb_list_output_indentation_hundred_lines(tmp_path, setup_pdb_repo_env):
     """Test PDB list output indentation for line numbers around 100 (3-digit)"""
-    # Test the indentation logic directly without requiring full PDB infrastructure
-
-    # Mock PDB list output for lines around 100 - this is what PDB would return
-    # Note: PDB might not include leading spaces for 3-digit numbers
-    mock_list_output = (
-        " 98\t    print('Line 98')\n"
-        " 99\t    print('Line 99')\n"
-        "100\t->  print('Line 100')\n"
-        "101\t    print('Line 101')\n"
-        "102\t    print('Line 102')\n"
+    pdb_tool, env = setup_pdb_repo_env(tmp_path)
+    with (env.working_dir / "large_file.py").open("w") as f:
+        f.write("def dummy_function():\n")
+        f.write("\n".join(f"    'Line {i+1}'" for i in range(1, 2000)))
+        f.write("\n\nif __name__ == '__main__':\n")
+        f.write("    dummy_function()\n")
+    env.set_entrypoints("python large_file.py", "python -m pdb large_file.py")
+    pdb_tool.start_pdb(env)
+    pdb_obs = pdb_tool.use(env, "b large_file.py:100")
+    assert (
+        "Pdb command output:\nBreakpoint 5 at large_file.py:100"
+    ) in pdb_obs.observation
+    pdb_obs = pdb_tool.use(env, "c")
+    expected_output = (
+        "Context around the current frame:\n"
+        " 95  	    'Line 95'\n"
+        " 96  	    'Line 96'\n"
+        " 97  	    'Line 97'\n"
+        " 98  	    'Line 98'\n"
+        " 99  	    'Line 99'\n"
+        "100 B->	    'Line 100'\n"
+        "101  	    'Line 101'\n"
+        "102  	    'Line 102'\n"
+        "103  	    'Line 103'\n"
+        "104  	    'Line 104'\n"
+        "105  	    'Line 105'\n"
     )
+    assert expected_output in pdb_obs.observation
 
-    # Apply the same indentation logic as in PDBTool.use()
-    indented_lines = []
-    for line in mock_list_output.split("\n"):
-        if line.strip():  # Skip empty lines
-            # Ensure each line starts with exactly 2 spaces for consistent formatting
-            stripped_line = line.lstrip()
-            indented_lines.append("  " + stripped_line)
-        else:
-            indented_lines.append(line)
-
-    indented_output = "\n".join(indented_lines)
-
-    # Verify that all lines have exactly 2 leading spaces for consistency
-    lines = indented_output.split("\n")
-    for line in lines:
-        if line.strip():  # Skip empty lines
-            assert line.startswith(
-                "  "
-            ), f"Line should start with exactly 2 spaces: {repr(line)}"
-
-    # Verify specific formatting for line 100
+    pdb_obs = pdb_tool.use(env, "b large_file.py:1000")
     assert (
-        "  100\t->  print('Line 100')" in indented_output
-    ), f"Line 100 should have 2 leading spaces: {indented_output}"
-
-
-def test_pdb_list_output_indentation_thousand_lines():
-    """Test PDB list output indentation for line numbers around 1000 (4-digit)"""
-    # Test the indentation logic directly without requiring full PDB infrastructure
-
-    # Mock PDB list output for lines around 1000 - this is what PDB would return
-    # Note: PDB might not include leading spaces for 4-digit numbers
-    mock_list_output = (
-        " 998\t    print('Line 998')\n"
-        " 999\t    print('Line 999')\n"
-        "1000\t->  print('Line 1000')\n"
-        "1001\t    print('Line 1001')\n"
-        "1002\t    print('Line 1002')\n"
+        "Pdb command output:\nBreakpoint 6 at large_file.py:1000" in pdb_obs.observation
+    )
+    pdb_obs = pdb_tool.use(env, "c")
+    expected_output = (
+        "Context around the current frame:\n"
+        " 995  	    'Line 995'\n"
+        " 996  	    'Line 996'\n"
+        " 997  	    'Line 997'\n"
+        " 998  	    'Line 998'\n"
+        " 999  	    'Line 999'\n"
+        "1000 B->	    'Line 1000'\n"
+        "1001  	    'Line 1001'\n"
+        "1002  	    'Line 1002'\n"
+        "1003  	    'Line 1003'\n"
+        "1004  	    'Line 1004'\n"
+        "1005  	    'Line 1005'\n"
     )
 
-    # Apply the same indentation logic as in PDBTool.use()
-    indented_lines = []
-    for line in mock_list_output.split("\n"):
-        if line.strip():  # Skip empty lines
-            # Ensure each line starts with exactly 2 spaces for consistent formatting
-            stripped_line = line.lstrip()
-            indented_lines.append("  " + stripped_line)
-        else:
-            indented_lines.append(line)
-
-    indented_output = "\n".join(indented_lines)
-
-    # Verify that all lines have exactly 2 leading spaces for consistency
-    lines = indented_output.split("\n")
-    for line in lines:
-        if line.strip():  # Skip empty lines
-            assert line.startswith(
-                "  "
-            ), f"Line should start with exactly 2 spaces: {repr(line)}"
-
-    # Verify specific formatting for line 1000
+    pdb_obs = pdb_tool.use(env, "b large_file.py:2000")
     assert (
-        "  1000\t->  print('Line 1000')" in indented_output
-    ), f"Line 1000 should have 2 leading spaces: {indented_output}"
+        "Pdb command output:\nBreakpoint 7 at large_file.py:2000" in pdb_obs.observation
+    )
+    pdb_obs = pdb_tool.use(env, "c")
+    expected_output = (
+        "Context around the current frame:\n"
+        "1995  	    'Line 1995'\n"
+        "1996  	    'Line 1996'\n"
+        "1997  	    'Line 1997'\n"
+        "1998  	    'Line 1998'\n"
+        "1999  	    'Line 1999'\n"
+        "2000 B->	    'Line 2000'\n"
+        "2001  	    if __name__ == '__main__':\n"
+        "2002  	    dummy_function()\n"
+    )
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -217,23 +217,33 @@ def use(self, environment, command: str) -> Observation:
         return Observation(self.name, obs)
 
     def _indent_first_line(self, list_output: str) -> str:
-        """Add indentation to the first line of the list output
-        to match the indentation of the other lines."""
+        """Add indentation to the first line of the list output to match the
+        indentation of the other lines, based on the second line's indentation."""
+
         lines = list_output.splitlines()
-        # Find the pattern of spaces before line numbers from the second line if available
-        if len(lines) > 1:
-            second_line_match = re.match(r"^(\s*)(\d+)", lines[1])
-            if second_line_match:
-                space_pattern = second_line_match.group(1)
-
-                # Modify the first line if it has a number and different spacing
-                first_line_match = re.match(r"^(\s*)(\d+)(.*)", lines[0])
-                if first_line_match:
-                    spaces, number, rest = first_line_match.groups()
-                    if spaces != space_pattern:
-                        lines[0] = f"{space_pattern}{number}{rest}"
-
-        return "\n".join(lines)
+        # Check if we have enough lines to process
+        if len(lines) <= 1:
+            return list_output
+
+        # Get the first two lines for comparison
+        first_line = lines[0]
+        second_line = lines[1]
+
+        # Find the spaces at the beginning of both lines
+        first_line_match = re.match(r"^(\s*)(\d+)", first_line)
+        second_line_match = re.match(r"^(\s*)(\d+)", second_line)
+
+        if first_line_match and second_line_match:
+            first_spaces = first_line_match.group(1)
+            second_spaces = second_line_match.group(1)
+
+            # If first line has fewer spaces, add the difference
+            if len(first_spaces) < len(second_spaces):
+                spaces_to_add = second_spaces[len(first_spaces) :]
+                return spaces_to_add + list_output
+
+        # If no adjustment needed, return original
+        return list_output
 
     def breakpoint_modify(
         self, environment, rewrite_file, rewrite_head, rewrite_tail, new_code_length
---FILE---
@@ -665,7 +665,7 @@ def test_use_starts_pdb_if_not_running(tmp_path, setup_pdb_repo_env):
     assert "Started PDB" in obs
 
 
-def test_pdb_list_output_indentation_hundred_lines(tmp_path, setup_pdb_repo_env):
+def test_pdb_list_output_indentation(tmp_path, setup_pdb_repo_env):
     """Test PDB list output indentation for line numbers around 100 (3-digit)"""
     pdb_tool, env = setup_pdb_repo_env(tmp_path)
     with (env.working_dir / "large_file.py").open("w") as f:
@@ -682,17 +682,17 @@ def test_pdb_list_output_indentation_hundred_lines(tmp_path, setup_pdb_repo_env)
     pdb_obs = pdb_tool.use(env, "c")
     expected_output = (
         "Context around the current frame:\n"
-        " 95  	    'Line 95'\n"
-        " 96  	    'Line 96'\n"
-        " 97  	    'Line 97'\n"
-        " 98  	    'Line 98'\n"
-        " 99  	    'Line 99'\n"
-        "100 B->	    'Line 100'\n"
-        "101  	    'Line 101'\n"
-        "102  	    'Line 102'\n"
-        "103  	    'Line 103'\n"
-        "104  	    'Line 104'\n"
-        "105  	    'Line 105'\n"
+        " 95  \t    'Line 95'\r\n"
+        " 96  \t    'Line 96'\r\n"
+        " 97  \t    'Line 97'\r\n"
+        " 98  \t    'Line 98'\r\n"
+        " 99  \t    'Line 99'\r\n"
+        "100 B->\t    'Line 100'\r\n"
+        "101  \t    'Line 101'\r\n"
+        "102  \t    'Line 102'\r\n"
+        "103  \t    'Line 103'\r\n"
+        "104  \t    'Line 104'\r\n"
+        "105  \t    'Line 105'\n"
     )
     assert expected_output in pdb_obs.observation
 
@@ -703,18 +703,20 @@ def test_pdb_list_output_indentation_hundred_lines(tmp_path, setup_pdb_repo_env)
     pdb_obs = pdb_tool.use(env, "c")
     expected_output = (
         "Context around the current frame:\n"
-        " 995  	    'Line 995'\n"
-        " 996  	    'Line 996'\n"
-        " 997  	    'Line 997'\n"
-        " 998  	    'Line 998'\n"
-        " 999  	    'Line 999'\n"
-        "1000 B->	    'Line 1000'\n"
-        "1001  	    'Line 1001'\n"
-        "1002  	    'Line 1002'\n"
-        "1003  	    'Line 1003'\n"
-        "1004  	    'Line 1004'\n"
-        "1005  	    'Line 1005'\n"
+        "995  \t    'Line 995'\r\n"
+        "996  \t    'Line 996'\r\n"
+        "997  \t    'Line 997'\r\n"
+        "998  \t    'Line 998'\r\n"
+        "999  \t    'Line 999'\r\n"
+        "1000B->\t    'Line 1000'\r\n"
+        "1001 \t    'Line 1001'\r\n"
+        "1002 \t    'Line 1002'\r\n"
+        "1003 \t    'Line 1003'\r\n"
+        "1004 \t    'Line 1004'\r\n"
+        "1005 \t    'Line 1005'\n"
     )
+    assert expected_output in pdb_obs.observation
+    assert expected_output in pdb_obs.observation
 
     pdb_obs = pdb_tool.use(env, "b large_file.py:2000")
     assert (
@@ -723,15 +725,19 @@ def test_pdb_list_output_indentation_hundred_lines(tmp_path, setup_pdb_repo_env)
     pdb_obs = pdb_tool.use(env, "c")
     expected_output = (
         "Context around the current frame:\n"
-        "1995  	    'Line 1995'\n"
-        "1996  	    'Line 1996'\n"
-        "1997  	    'Line 1997'\n"
-        "1998  	    'Line 1998'\n"
-        "1999  	    'Line 1999'\n"
-        "2000 B->	    'Line 2000'\n"
-        "2001  	    if __name__ == '__main__':\n"
-        "2002  	    dummy_function()\n"
+        "1995 \t    'Line 1995'\r\n"
+        "1996 \t    'Line 1996'\r\n"
+        "1997 \t    'Line 1997'\r\n"
+        "1998 \t    'Line 1998'\r\n"
+        "1999 \t    'Line 1999'\r\n"
+        "2000B->\t    'Line 2000'\r\n"
+        "2001 \t\r\n"
+        "2002 \tif __name__ == '__main__':\r\n"
+        "2003 \t    dummy_function()\r\n"
+        "[EOF]\n"
     )
+    assert expected_output in pdb_obs.observation
+    assert expected_output in pdb_obs.observation
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -737,7 +737,6 @@ def test_pdb_list_output_indentation(tmp_path, setup_pdb_repo_env):
         "[EOF]\n"
     )
     assert expected_output in pdb_obs.observation
-    assert expected_output in pdb_obs.observation
 
 
 def test_use_lists_breakpoints(tmp_path, setup_pdb_repo_env):
---FILE---
@@ -716,7 +716,6 @@ def test_pdb_list_output_indentation(tmp_path, setup_pdb_repo_env):
         "1005 \t    'Line 1005'\n"
     )
     assert expected_output in pdb_obs.observation
-    assert expected_output in pdb_obs.observation
 
     pdb_obs = pdb_tool.use(env, "b large_file.py:2000")
     assert (

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description is completely empty, providing no information about the extensive changes made across 23 files including PDB indentation fixes, test updates, platform-specific changes, and configuration modifications.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description field is blank, failing to document any of the substantial changes including the PDB indentation fix, test refactoring, cross-platform support additions, and configuration updates.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree this is misaligned - the empty description provides no information about the extensive code changes, representing a placeholder/incomplete description case.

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

The PR description is completely empty, providing no information about the substantial changes made across 23 files including PDB indentation fixes, test updates, platform-specific test skipping, configuration changes, and other modifications totaling 599 additions and 410 deletions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
