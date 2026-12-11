import unittest
from src.tomato_clock.intake_parser import IntakeParser
from src.tomato_clock.board_engine import HorizonLevel
from src.tomato_clock.briefing_engine import BriefingEngine, BriefingType
from src.tomato_clock.board_engine import BoardEngine

class TestNewSpecs(unittest.TestCase):
    def setUp(self):
        self.parser = IntakeParser()
        self.board = BoardEngine(storage_path=":memory:")
        self.briefing = BriefingEngine(self.board)

    def test_fuzzy_ast_intake_categorization(self):
        """测试从模糊自然语言自动生成建议任务与类别，供人确认"""
        # 晨间习惯
        r_morning = self.parser.parse("早起喝一杯温水，伸展脊椎5分钟")
        self.assertEqual(r_morning.category, "MORNING_ROUTINE")
        self.assertEqual(r_morning.suggested_level, HorizonLevel.TODAY)

        # 夜间哄睡
        r_sleep = self.parser.parse("睡前放下手机，白噪音放松助眠")
        self.assertEqual(r_sleep.category, "SLEEP_ROUTINE")

        # 普通工作
        r_work = self.parser.parse("给客户发报价单，每15分钟检查一次邮件")
        self.assertEqual(r_work.category, "WORK_FOCUS")
        self.assertEqual(r_work.interval_check_minutes, 15)

    def test_morning_and_evening_special_briefings(self):
        """测试晨间人体操作手册提醒与夜间哄睡播报"""
        brief_morning = self.briefing.generate_brief(BriefingType.MORNING_HABIT)
        self.assertIn("人体操作手册", brief_morning.title)
        self.assertIn("饮水", brief_morning.spoken_script)

        brief_sleep = self.briefing.generate_brief(BriefingType.SLEEP_SOOTHE)
        self.assertIn("哄睡", brief_sleep.title)
        self.assertIn("卸下", brief_sleep.spoken_script)

if __name__ == "__main__":
    unittest.main()
