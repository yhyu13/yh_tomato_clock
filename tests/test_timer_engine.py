import unittest
from src.tomato_clock.timer_engine import TimerEngine, TimerState, TimerEvent

class TestTimerEngine(unittest.TestCase):
    def setUp(self):
        # 默认 25 分钟专注，5 分钟短休，15 分钟长休，10 分钟检查节拍
        self.engine = TimerEngine(
            focus_minutes=25,
            short_break_minutes=5,
            long_break_minutes=15,
            interval_check_minutes=10
        )
        self.events = []
        self.engine.subscribe(lambda event, payload: self.events.append((event, payload)))

    def test_initial_state(self):
        self.assertEqual(self.engine.state, TimerState.IDLE)
        self.assertEqual(self.engine.remaining_seconds, 25 * 60)

    def test_start_and_tick_focus_session(self):
        self.engine.start()
        self.assertEqual(self.engine.state, TimerState.FOCUS)
        
        # 前进 60 秒
        self.engine.tick(60)
        self.assertEqual(self.engine.remaining_seconds, (25 * 60) - 60)

    def test_interval_check_event_triggered_at_10_minutes(self):
        """测试每 10 分钟精准触发 ON_INTERVAL_CHECK 事件（用于去 check agent）"""
        self.engine.start()
        
        # 前进 9 分钟 (540 秒) - 不应触发
        self.engine.tick(9 * 60)
        check_events = [e for e in self.events if e[0] == TimerEvent.ON_INTERVAL_CHECK]
        self.assertEqual(len(check_events), 0)

        # 再前进 1 分钟 (达到 10 分钟整) - 必须触发一次
        self.engine.tick(60)
        check_events = [e for e in self.events if e[0] == TimerEvent.ON_INTERVAL_CHECK]
        self.assertEqual(len(check_events), 1)
        self.assertEqual(check_events[0][1]["elapsed_minutes"], 10)

        # 再前进 10 分钟 (达到 20 分钟整) - 必须再触发一次
        self.engine.tick(10 * 60)
        check_events = [e for e in self.events if e[0] == TimerEvent.ON_INTERVAL_CHECK]
        self.assertEqual(len(check_events), 2)
        self.assertEqual(check_events[1][1]["elapsed_minutes"], 20)

    def test_focus_completion_transitions_to_short_break(self):
        """测试 25 分钟专注完成后自动过渡到短休息并计数"""
        self.engine.start()
        self.engine.tick(25 * 60)
        
        self.assertEqual(self.engine.completed_pomodoros, 1)
        self.assertEqual(self.engine.state, TimerState.SHORT_BREAK)
        self.assertEqual(self.engine.remaining_seconds, 5 * 60)
        
        complete_events = [e for e in self.events if e[0] == TimerEvent.ON_SESSION_COMPLETE]
        self.assertEqual(len(complete_events), 1)

if __name__ == "__main__":
    unittest.main()
