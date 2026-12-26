import unittest
from datetime import datetime
from unittest.mock import Mock

from src.tomato_clock.board_engine import BoardEngine
from src.tomato_clock.briefing_engine import (
    BriefingEngine,
    BriefingType,
    SCHEDULED_BRIEFINGS,
)
from src.tomato_clock.briefing_scheduler import BriefingScheduler


class TestBriefingScheduler(unittest.TestCase):
    def setUp(self):
        self.board = BoardEngine(storage_path=":memory:")
        self.engine = BriefingEngine(self.board)
        self.speak = Mock()
        self.current = datetime(2026, 12, 20, 11, 30, 0)
        self.scheduler = BriefingScheduler(
            self.engine, self.speak, clock=lambda: self.current
        )

    def test_fires_morning_at_1130(self):
        self.current = datetime(2026, 12, 20, 11, 30, 0)

        fired = self.scheduler.check()

        self.assertEqual(fired, 1)
        self.speak.assert_called_once()
        expected = self.engine.generate_brief(BriefingType.MORNING).spoken_script
        self.assertEqual(self.speak.call_args.args[0], expected)
        key = (self.current.date(), (11, 30))
        self.assertIn(key, self.scheduler.fired_today)
        self.assertEqual(
            self.scheduler.fired_today[key].brief_type, BriefingType.MORNING
        )

    def test_no_duplicate_same_day(self):
        self.current = datetime(2026, 12, 20, 11, 30, 0)
        self.scheduler.check()
        self.current = datetime(2026, 12, 20, 11, 30, 30)  # still in window

        fired = self.scheduler.check()

        self.assertEqual(fired, 0)
        self.speak.assert_called_once()

    def test_resets_next_day(self):
        self.current = datetime(2026, 12, 20, 11, 30, 0)
        self.scheduler.check()
        self.current = datetime(2026, 12, 21, 11, 30, 0)
        fired = self.scheduler.check()

        self.assertEqual(fired, 1)
        self.assertEqual(self.speak.call_count, 2)
        self.assertIn((datetime(2026, 12, 20).date(), (11, 30)), self.scheduler.fired_today)
        self.assertIn((datetime(2026, 12, 21).date(), (11, 30)), self.scheduler.fired_today)

    def test_all_three_slots(self):
        self.assertIs(BriefingScheduler.SCHEDULE, SCHEDULED_BRIEFINGS)
        expected_types = [
            BriefingType.MORNING,
            BriefingType.NOON,
            BriefingType.EVENING,
        ]

        for (hour, minute), brief_type in SCHEDULED_BRIEFINGS.items():
            self.current = datetime(2026, 12, 20, hour, minute, 0)
            self.assertEqual(self.scheduler.check(), 1)
            self.assertEqual(
                self.scheduler.fired_today[(self.current.date(), (hour, minute))].brief_type,
                brief_type,
            )

        self.assertEqual(self.speak.call_count, 3)
        for index, brief_type in enumerate(expected_types):
            expected = self.engine.generate_brief(brief_type).spoken_script
            self.assertEqual(self.speak.call_args_list[index].args[0], expected)

    def test_no_fire_outside_window(self):
        self.current = datetime(2026, 12, 20, 11, 29, 59)  # before the slot
        self.assertEqual(self.scheduler.check(), 0)
        self.current = datetime(2026, 12, 20, 12, 0, 0)   # long after the slot

        fired = self.scheduler.check()

        self.assertEqual(fired, 0)
        self.speak.assert_not_called()
        self.assertEqual(self.scheduler.fired_today, {})

    def test_reset_clears_fired_state(self):
        self.current = datetime(2026, 12, 20, 11, 30, 0)
        self.scheduler.check()

        self.scheduler.reset()
        fired = self.scheduler.check()

        self.assertEqual(fired, 1)
        self.assertEqual(self.speak.call_count, 2)

    def test_window_is_configurable(self):
        self.current = datetime(2026, 12, 20, 11, 31, 30)
        late_speak = Mock()
        late = BriefingScheduler(
            self.engine, late_speak, clock=lambda: self.current, window_seconds=120
        )

        self.assertEqual(late.check(), 1)
        late_speak.assert_called_once()
        self.assertEqual(self.scheduler.check(), 0)  # default 60s window
        self.speak.assert_not_called()

    def test_accepts_speaker_object(self):
        class FakeVoiceService:
            def __init__(self):
                self.spoken = []

            def speak(self, text):
                self.spoken.append(text)

        voice = FakeVoiceService()
        scheduler = BriefingScheduler(
            self.engine, voice, clock=lambda: datetime(2026, 12, 20, 11, 30, 0)
        )

        self.assertEqual(scheduler.check(), 1)
        self.assertEqual(len(voice.spoken), 1)


    def test_speak_failure_retries_bounded_no_storm(self):
        """F-P3-2: a broken TTS must not be re-spawned on every 1s tick."""
        calls = []

        def always_fail(_script):
            calls.append(_script)
            raise RuntimeError("TTS boom")

        scheduler = BriefingScheduler(
            self.engine, always_fail, clock=lambda: datetime(2026, 12, 20, 11, 30, 0)
        )
        for _ in range(60):  # simulate a full minute of 1s GUI ticks
            try:
                scheduler.check()
            except RuntimeError:
                pass  # expected for the first max_attempts ticks only
        self.assertEqual(
            len(calls), 2,
            "a deterministic TTS failure should attempt at most max_attempts times",
        )
        # Slot is marked fired after the cap, so no further attempts at all.
        self.assertEqual(scheduler.check(), 0)

    def test_transient_failure_then_success_fires_once(self):
        """The original transient-retry intent is preserved."""
        calls = []

        def flaky(_script):
            calls.append(_script)
            if len(calls) == 1:
                raise RuntimeError("transient")

        scheduler = BriefingScheduler(
            self.engine, flaky, clock=lambda: datetime(2026, 12, 20, 11, 30, 0)
        )
        with self.assertRaises(RuntimeError):
            scheduler.check()
        self.assertEqual(scheduler.check(), 1)
        self.assertEqual(len(calls), 2)


if __name__ == "__main__":
    unittest.main()
