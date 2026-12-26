"""Regression tests for D-007 / D-011 / D-016 vision-closure features.

Covers:
- 14-day dead-list detection with injectable clock (no silent deletion of legacy items)
- human-confirmed archival to ItemStatus.ARCHIVED
- dead-list clearance rate (the product's chosen success metric)
- atomic local JSON snapshot export
- Tk GUI wiring (review button, export button, clearance label, archived hidden)
"""
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import tkinter as tk

from src.tomato_clock.board_engine import BoardEngine, BoardItem, HorizonLevel, ItemStatus
from src.tomato_clock.gui_app import AgentTomatoApp


NOW = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)


class TestDeadListPolicy(unittest.TestCase):
    def setUp(self):
        self.board = BoardEngine(":memory:")

    def test_add_item_stamps_created_at(self):
        item = self.board.add_item(HorizonLevel.TODAY, "fresh task")
        self.assertTrue(item.created_at)
        self.assertIsNotNone(BoardEngine._parse_timestamp(item.created_at))

    def test_find_dead_items_uses_injectable_clock(self):
        old = self.board.add_item(HorizonLevel.TODAY, "stale task")
        old.created_at = (NOW - timedelta(days=20)).isoformat()
        fresh = self.board.add_item(HorizonLevel.TODAY, "fresh task")
        fresh.created_at = (NOW - timedelta(days=2)).isoformat()
        self.board.add_item(HorizonLevel.WEEK, "legacy task")  # no created_at in data -> skip

        dead = self.board.find_dead_items(now=NOW)
        self.assertEqual([it.id for it in dead], [old.id])

    def test_completed_rejected_and_archived_are_not_dead(self):
        done = self.board.add_item(HorizonLevel.TODAY, "done", status=ItemStatus.DONE)
        rejected = self.board.add_item(HorizonLevel.TODAY, "rejected", status=ItemStatus.REJECTED)
        archived = self.board.add_item(HorizonLevel.TODAY, "archived", status=ItemStatus.ARCHIVED)
        for it in (done, rejected, archived):
            it.created_at = (NOW - timedelta(days=99)).isoformat()
        self.assertEqual(self.board.find_dead_items(now=NOW), [])

    def test_archive_dead_items_after_confirmation(self):
        stale = self.board.add_item(HorizonLevel.WEEK, "stale phase")
        stale.created_at = (NOW - timedelta(days=15)).isoformat()
        archived = self.board.archive_dead_items(now=NOW)
        self.assertEqual([it.id for it in archived], [stale.id])
        self.assertEqual(self.board.get_item(stale.id).status, ItemStatus.ARCHIVED)
        self.assertTrue(self.board.get_item(stale.id).archived_at)
        self.assertEqual(self.board.find_dead_items(now=NOW), [])

    def test_clearance_rate_math(self):
        self.assertEqual(self.board.dead_list_stats(now=NOW)["clearance_rate"], 1.0)
        dead = self.board.add_item(HorizonLevel.TODAY, "dead")
        dead.created_at = (NOW - timedelta(days=30)).isoformat()
        stats = self.board.dead_list_stats(now=NOW)
        self.assertEqual((stats["dead"], stats["archived"], stats["clearance_rate"]), (1, 0, 0.0))
        self.board.archive_item(dead.id)
        stats = self.board.dead_list_stats(now=NOW)
        self.assertEqual((stats["dead"], stats["archived"], stats["clearance_rate"]), (0, 1, 1.0))

    def test_export_snapshot_writes_atomic_json(self):
        self.board.add_item(HorizonLevel.TODAY, "snapshot task")
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "nested", "snapshot.json")
            self.assertEqual(self.board.export_snapshot(path), path)
            with open(path, encoding="utf-8") as f:
                payload = json.load(f)
            self.assertEqual(len(payload["items"]), 1)
            self.assertIn("clearance_rate", payload["stats"])
            self.assertTrue(payload["generated_at"])
            self.assertFalse(os.path.exists(path + ".tmp"))

    def test_from_dict_backward_compatible_without_archived_at(self):
        item = BoardItem.from_dict({
            "id": "abc", "level": "TODAY", "title": "legacy", "status": "PENDING",
            "created_at": "", "metadata": {},
        })
        self.assertEqual(item.archived_at, "")
        self.assertEqual(item.status, ItemStatus.PENDING)


class TestGuiDeadListWiring(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        with patch("src.tomato_clock.voice_service.VoiceService.speak", lambda *a, **k: None):
            self.app = AgentTomatoApp(self.root, auto_start_ticker=False)
        self.app.board = BoardEngine(":memory:")
        self.app._refresh_board_ui()

    def tearDown(self):
        self.app.running = False
        self.root.destroy()

    def test_clearance_label_shown(self):
        self.assertIn("死清单清理率", self.app.clearance_lbl.cget("text"))

    def test_review_dead_items_archives_after_user_confirms(self):
        stale = self.app.board.add_item(HorizonLevel.TODAY, "old dead item")
        stale.created_at = (datetime.now(timezone.utc) - timedelta(days=20)).isoformat()
        with patch("src.tomato_clock.gui_app.messagebox.askyesno", return_value=True):
            self.app._review_dead_items()
        self.assertEqual(self.app.board.get_item(stale.id).status, ItemStatus.ARCHIVED)
        self.assertEqual(self.app.listboxes[HorizonLevel.TODAY].size(), 0)

    def test_review_dead_items_keeps_items_when_user_declines(self):
        stale = self.app.board.add_item(HorizonLevel.TODAY, "old dead item")
        stale.created_at = (datetime.now(timezone.utc) - timedelta(days=20)).isoformat()
        with patch("src.tomato_clock.gui_app.messagebox.askyesno", return_value=False):
            self.app._review_dead_items()
        self.assertNotEqual(self.app.board.get_item(stale.id).status, ItemStatus.ARCHIVED)
        self.assertEqual(self.app.listboxes[HorizonLevel.TODAY].size(), 1)

    def test_export_snapshot_button_invokes_export(self):
        with patch("src.tomato_clock.gui_app.messagebox.showinfo") as info:
            with patch.object(self.app.board, "export_snapshot", return_value="snapshot.json"):
                self.app._export_snapshot()
        info.assert_called_once()


if __name__ == "__main__":
    unittest.main()
