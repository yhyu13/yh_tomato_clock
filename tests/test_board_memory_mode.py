"""Regression tests for spec D-05: in-memory storage and duplicate suppression."""
import os
import tempfile
import unittest

from src.tomato_clock.board_engine import BoardEngine, HorizonLevel, ItemStatus


class TestBoardMemoryMode(unittest.TestCase):
    def test_memory_path_creates_no_file(self):
        """`:memory:` must be a real in-memory mode, not a literal filename."""
        cwd = os.getcwd()
        sentinel = os.path.join(cwd, ":memory:")
        had_file = os.path.exists(sentinel)
        before = os.path.getsize(sentinel) if had_file else None

        engine = BoardEngine(storage_path=":memory:")
        engine.add_item(HorizonLevel.TODAY, "in-memory item")
        self.assertEqual(len(engine.get_all_items()), 1)

        after = os.path.getsize(sentinel) if os.path.exists(sentinel) else None
        self.assertEqual(after, before, ":memory: file changed — memory mode wrote to disk")

    def test_duplicate_title_same_level_is_suppressed(self):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tf:
            path = tf.name
        try:
            engine = BoardEngine(storage_path=path)
            first = engine.add_item(HorizonLevel.TODAY, "跟agent对齐game idea")
            second = engine.add_item(HorizonLevel.TODAY, "跟agent对齐game idea")
            self.assertEqual(first.id, second.id)
            self.assertEqual(len(engine.get_items(HorizonLevel.TODAY)), 1)
        finally:
            if os.path.exists(path):
                os.remove(path)

    def test_same_title_different_levels_are_allowed(self):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tf:
            path = tf.name
        try:
            engine = BoardEngine(storage_path=path)
            engine.add_item(HorizonLevel.TODAY, "同一目标")
            engine.add_item(HorizonLevel.WEEK, "同一目标")
            self.assertEqual(len(engine.get_all_items()), 2)
        finally:
            if os.path.exists(path):
                os.remove(path)


if __name__ == "__main__":
    unittest.main()
