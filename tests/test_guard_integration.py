"""Integration guards for B4 (module entry) and B5 (demo recorder).

AST/source inspection only -- no GUI is launched by these tests.
"""

import ast
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


def _parse(relative_path):
    source = (ROOT_DIR / relative_path).read_text(encoding="utf-8")
    return ast.parse(source, filename=relative_path)


class TestModuleEntryCallsGuard(unittest.TestCase):
    def test_module_entry_calls_guard(self):
        """B4: gui_app __main__ must import and call the guard before run_app."""
        tree = _parse("src/tomato_clock/gui_app.py")
        main_block = None
        for node in tree.body:
            if (isinstance(node, ast.If)
                    and isinstance(node.test, ast.Compare)
                    and isinstance(node.test.left, ast.Name)
                    and node.test.left.id == "__name__"):
                main_block = node
                break
        self.assertIsNotNone(main_block, "gui_app.py has no __main__ block")

        imports_guard = any(
            isinstance(n, ast.ImportFrom)
            and n.module == "run"
            and any(a.name == "ensure_supported_tk" for a in n.names)
            for stmt in main_block.body
            for n in ast.walk(stmt)
        )
        self.assertTrue(imports_guard, "__main__ must import ensure_supported_tk from run")

        guard_calls = []
        run_calls = []
        for stmt in main_block.body:
            for node in ast.walk(stmt):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    if node.func.id == "ensure_supported_tk":
                        guard_calls.append(node.lineno)
                    elif node.func.id == "run_app":
                        run_calls.append(node.lineno)
        self.assertTrue(guard_calls, "__main__ block does not call ensure_supported_tk()")
        self.assertTrue(run_calls, "__main__ block does not call run_app()")
        self.assertLess(guard_calls[0], run_calls[0],
                        "ensure_supported_tk() must be called before run_app()")


class TestRecorderHasNoRootUpdate(unittest.TestCase):
    def test_recorder_has_no_root_update(self):
        """B5: the recorder must never call .update() (it hangs on Tk 8.5)."""
        tree = _parse("scripts/auto_demo_recorder.py")
        for node in ast.walk(tree):
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "update"):
                self.fail(f"auto_demo_recorder.py:{node.lineno} calls .update()")


class TestRecorderGuardsTk(unittest.TestCase):
    def test_recorder_guards_tk(self):
        """B5: recorder main() must call ensure_supported_tk()."""
        tree = _parse("scripts/auto_demo_recorder.py")
        main_fn = None
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name == "main":
                main_fn = node
                break
        self.assertIsNotNone(main_fn, "auto_demo_recorder.py has no main()")
        guard_calls = [
            node.lineno
            for node in ast.walk(main_fn)
            if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "ensure_supported_tk")
        ]
        self.assertTrue(guard_calls, "main() does not call ensure_supported_tk()")


if __name__ == "__main__":
    unittest.main()
