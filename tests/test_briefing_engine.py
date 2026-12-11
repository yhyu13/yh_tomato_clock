import unittest
from datetime import datetime
from src.tomato_clock.board_engine import BoardEngine, HorizonLevel, ItemStatus
from src.tomato_clock.briefing_engine import BriefingEngine, BriefingType

class TestBriefingEngine(unittest.TestCase):
    def setUp(self):
        self.board = BoardEngine(storage_path=":memory:")
        self.briefing = BriefingEngine(self.board)

    def test_generate_hourly_briefing(self):
        self.board.add_item(HorizonLevel.TODAY, "每10分钟去workbuddy check一次 Game Idea", status=ItemStatus.IN_PROGRESS)
        self.board.add_item(HorizonLevel.BLOCKER, "等 Agent 产出下一轮 Game Idea 候选", status=ItemStatus.WAITING_AGENT)

        brief = self.briefing.generate_brief(
            BriefingType.HOURLY,
            completed_pomodoros_hour=1,
            total_pomodoros_today=3
        )

        self.assertIn("小时小结", brief.title)
        self.assertIn("Game Idea", brief.markdown_summary)
        self.assertIn("阻塞点", brief.spoken_script)
        self.assertTrue(len(brief.spoken_script) > 20)

    def test_generate_morning_and_evening_briefings(self):
        self.board.add_item(HorizonLevel.TODAY, "完成番茄钟代码", status=ItemStatus.DONE)
        
        morning_brief = self.briefing.generate_brief(BriefingType.MORNING)
        self.assertIn("上午", morning_brief.title)

        evening_brief = self.briefing.generate_brief(BriefingType.EVENING, total_pomodoros_today=8)
        self.assertIn("晚报", evening_brief.title)
        self.assertIn("8 个番茄", evening_brief.spoken_script)

if __name__ == "__main__":
    unittest.main()
