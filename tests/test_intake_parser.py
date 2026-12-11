import unittest
from src.tomato_clock.intake_parser import IntakeParser
from src.tomato_clock.board_engine import HorizonLevel, ItemStatus

class TestIntakeParser(unittest.TestCase):
    def setUp(self):
        self.parser = IntakeParser()

    def test_parse_user_query_with_10min_and_agent(self):
        """测试用户原始提示词的精准意图解析与分拣"""
        text = "跟agent对齐game idea，每隔10分钟去workbuddy check一次，满意的记下来，否则继续brainstorm"
        result = self.parser.parse(text)

        self.assertEqual(result.suggested_level, HorizonLevel.TODAY)
        self.assertEqual(result.interval_check_minutes, 10)
        self.assertIn("对齐game idea", result.clean_title)
        self.assertTrue(result.has_agent_blocker)
        self.assertIn("brainstorm", result.blocker_description)

    def test_parse_weekly_phase(self):
        text = "本周任务阶段：完成番茄钟前端界面重构"
        result = self.parser.parse(text)
        self.assertEqual(result.suggested_level, HorizonLevel.WEEK)

    def test_parse_monthly_milestone(self):
        text = "本月任务里程碑：发布 1.0 版本并在内网推广"
        result = self.parser.parse(text)
        self.assertEqual(result.suggested_level, HorizonLevel.MONTH)

if __name__ == "__main__":
    unittest.main()
