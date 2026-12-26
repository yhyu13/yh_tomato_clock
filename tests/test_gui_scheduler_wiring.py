"""Regression tests for the GUI -> BriefingScheduler integration.

F-P2-2: the committed suite had no behavioral proof that AgentTomatoApp calls
scheduler.check() from the main-thread tick. F-P2-3: a timer exception used to
permanently disable briefings; these tests pin both behaviors.
"""
import unittest
from unittest.mock import MagicMock, patch

import tkinter as tk

from src.tomato_clock.gui_app import AgentTomatoApp


class TestGuiSchedulerWiring(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        with patch("src.tomato_clock.voice_service.VoiceService.speak", lambda *a, **k: None):
            self.app = AgentTomatoApp(self.root, auto_start_ticker=False)

    def tearDown(self):
        self.app.running = False
        self.root.destroy()

    def test_tick_calls_scheduler_check(self):
        """A normal tick must check the schedule and re-arm the ticker."""
        self.app.briefing_scheduler = MagicMock()
        self.app.running = True
        with patch.object(self.app, "_schedule_tick") as rearm:
            self.app._main_thread_tick()
        self.app.briefing_scheduler.check.assert_called_once_with()
        rearm.assert_called_once_with()

    def test_scheduler_check_even_when_timer_raises(self):
        """F-P2-3: a timer exception must not disable scheduled briefings."""
        self.app.briefing_scheduler = MagicMock()
        self.app.running = True
        with patch.object(self.app.timer, "tick", side_effect=RuntimeError("boom")):
            with patch.object(self.app, "_schedule_tick") as rearm:
                self.app._main_thread_tick()
        self.app.briefing_scheduler.check.assert_called_once_with()
        rearm.assert_called_once_with()
        self.assertTrue(self.app.running)

    def test_timer_exception_does_not_stop_scheduler_forever(self):
        """Two consecutive failing ticks still check the schedule twice."""
        self.app.briefing_scheduler = MagicMock()
        self.app.running = True
        with patch.object(self.app.timer, "tick", side_effect=RuntimeError("boom")):
            with patch.object(self.app, "_schedule_tick"):
                self.app._main_thread_tick()
                self.app._main_thread_tick()
        self.assertEqual(self.app.briefing_scheduler.check.call_count, 2)


if __name__ == "__main__":
    unittest.main()
