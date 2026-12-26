"""Unit tests for the D-02/D-03 Tk version guard and interpreter selection.

No GUI is launched here: subprocesses and tkinter reads are mocked.
"""

import ast
import unittest
from pathlib import Path
from unittest.mock import patch

import run


class TestTkVersionDecision(unittest.TestCase):
    def test_is_supported_tk(self):
        self.assertFalse(run.is_supported_tk("8.5.9"))
        self.assertFalse(run.is_supported_tk("8.5"))
        self.assertFalse(run.is_supported_tk(8.5))
        self.assertTrue(run.is_supported_tk("8.6.12"))
        self.assertTrue(run.is_supported_tk("8.6"))
        self.assertTrue(run.is_supported_tk("9.0.3"))
        self.assertTrue(run.is_supported_tk(9.0))
        self.assertFalse(run.is_supported_tk("not-a-version"))
        self.assertFalse(run.is_supported_tk(None))

    def test_parse_tk_version(self):
        self.assertEqual(run.parse_tk_version("8.5.9"), (8, 5))
        self.assertEqual(run.parse_tk_version(9.0), (9, 0))
        self.assertIsNone(run.parse_tk_version("garbage"))


class TestCandidateSelection(unittest.TestCase):
    def test_candidate_interpreters_with_mocks(self):
        wb_python = "/Users/fake/.workbuddy/binaries/python/versions/3.13.9/bin/python3"
        with patch.object(run.sys, "executable", "/venv/bin/python"), \
             patch.object(run.shutil, "which", return_value="/usr/bin/python3"), \
             patch.object(run.glob, "glob", return_value=[wb_python]), \
             patch.object(run.Path, "home", return_value=Path("/Users/fake")):
            candidates = run.candidate_interpreters()

        self.assertEqual(candidates[0], "/venv/bin/python")
        self.assertEqual(candidates[1], "/usr/bin/python3")
        self.assertIn("/opt/homebrew/bin/python3", candidates)
        self.assertIn("/usr/local/bin/python3", candidates)
        self.assertIn(wb_python, candidates)
        self.assertEqual(len(candidates), len(set(candidates)))

    def test_candidate_interpreters_dedupes(self):
        with patch.object(run.sys, "executable", "/same/python"), \
             patch.object(run.shutil, "which", return_value="/same/python"), \
             patch.object(run.glob, "glob", return_value=[]):
            candidates = run.candidate_interpreters()
        self.assertEqual(candidates.count("/same/python"), 1)

    def test_select_interpreter_skips_unsupported(self):
        versions = {"/bad/python": 8.5, "/missing": None, "/good/python": 8.6}

        def prober(path):
            return versions.get(path)

        result = run.select_interpreter(
            candidates=["/bad/python", "/missing", "/good/python"],
            prober=prober,
        )
        self.assertEqual(result, ("/good/python", 8.6))

    def test_select_interpreter_returns_none_when_no_candidate_works(self):
        result = run.select_interpreter(candidates=["/bad"], prober=lambda _: 8.5)
        self.assertEqual(result, (None, None))

    def test_select_interpreter_short_circuits_when_current_is_good(self):
        def prober(_):
            self.fail("prober must not run when the current interpreter is supported")

        result = run.select_interpreter(
            candidates=["/other"],
            prober=prober,
            current_interpreter="/current/python",
            current_tk_version="9.0.3",
        )
        self.assertEqual(result, ("/current/python", "9.0.3"))


class TestReexecGuard(unittest.TestCase):
    def test_noop_when_current_tk_supported(self):
        with patch.object(run, "current_tk_version", return_value="9.0.3"), \
             patch.object(run.os, "execve") as mock_exec:
            self.assertIsNone(run.ensure_supported_tk())
        mock_exec.assert_not_called()

    def test_sentinel_prevents_reexec_loop(self):
        with patch.object(run, "current_tk_version", return_value="8.5.9"), \
             patch.dict(run.os.environ, {run.REEXEC_SENTINEL: "1"}), \
             patch.object(run.os, "execve") as mock_exec:
            with self.assertRaises(SystemExit) as ctx:
                run.ensure_supported_tk()
        self.assertEqual(ctx.exception.code, 1)
        mock_exec.assert_not_called()

    def test_reexec_sets_sentinel_and_uses_selected_interpreter(self):
        with patch.object(run, "current_tk_version", return_value="8.5.9"), \
             patch.dict(run.os.environ, {run.REEXEC_SENTINEL: "0"}), \
             patch.object(run, "select_interpreter", return_value=("/good/python", 9.0)), \
             patch.object(run.os, "execve") as mock_exec:
            run.ensure_supported_tk()

        args = mock_exec.call_args.args
        self.assertEqual(args[0], "/good/python")
        self.assertEqual(args[1][0], "/good/python")
        self.assertEqual(args[2][run.REEXEC_SENTINEL], "1")
        self.assertEqual(args[2]["TK_SILENCE_DEPRECATION"], "1")

    def test_no_good_interpreter_exits_actionably(self):
        with patch.object(run, "current_tk_version", return_value="8.5.9"), \
             patch.dict(run.os.environ, {run.REEXEC_SENTINEL: "0"}), \
             patch.object(run, "select_interpreter", return_value=(None, None)), \
             patch.object(run.os, "execve") as mock_exec:
            with self.assertRaises(SystemExit) as ctx:
                run.ensure_supported_tk()
        self.assertEqual(ctx.exception.code, 1)
        mock_exec.assert_not_called()


class TestStartupHasNoUpdateCall(unittest.TestCase):
    def test_no_root_update_in_startup_path(self):
        """D-02: root.update() hangs on Tk 8.5; only update_idletasks() is safe."""
        root_dir = Path(run.__file__).resolve().parent
        for rel in ("run.py", "src/tomato_clock/gui_app.py"):
            source = (root_dir / rel).read_text(encoding="utf-8")
            tree = ast.parse(source, filename=rel)
            for node in ast.walk(tree):
                if (isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "update"):
                    self.fail(f"{rel}:{node.lineno} calls .update() in the startup path")


if __name__ == "__main__":
    unittest.main()
