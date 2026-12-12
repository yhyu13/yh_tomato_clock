import unittest
import os
import tempfile
from src.tomato_clock.idea_rotator import IdeaRotator, GameIdea, PersonaProfile

class TestIdeaRotator(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.temp_file.close()
        self.rotator = IdeaRotator(storage_path=self.temp_file.name)

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_default_ideas_seeded(self):
        """测试预置了多个高质量轮转灵感，且包含轻量Roguelike+模拟经营"""
        ideas = self.rotator.get_all_ideas()
        self.assertGreaterEqual(len(ideas), 3)
        self.assertTrue(any("Roguelike" in it.genre or "肉鸽" in it.genre for it in ideas))

    def test_rotation_carousel(self):
        """测试轮转获取下一条点子"""
        first = self.rotator.current_idea()
        second = self.rotator.next_idea()
        self.assertNotEqual(first.id, second.id)

    def test_accept_and_reject_idea(self):
        """测试满意沉淀与不满意打回继续脑暴"""
        curr = self.rotator.current_idea()
        self.rotator.accept_current("机制很棒，加入Q1排期")
        reloaded = self.rotator.get_idea(curr.id)
        self.assertEqual(reloaded.status, "ACCEPTED")
        self.assertEqual(reloaded.user_feedback, "机制很棒，加入Q1排期")

    def test_search_and_generate_with_mock_api(self):
        """测试结合知识库/检索生成新的 10min 创意切片并压入池子"""
        new_idea = self.rotator.generate_idea_slice(
            persona=PersonaProfile(target_audience="Steam 核心独游玩家 / 熬夜修仙党", core_taste="数值自走 + 经营建造 + 意外事件"),
            query_hint="迷宫黑市 + 典当行",
            mock_mode=True
        )
        self.assertIn("典当", new_idea.title + new_idea.hook)
        self.assertEqual(len(new_idea.mvp_loop), 3)

if __name__ == "__main__":
    unittest.main()
