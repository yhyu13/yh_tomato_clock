import unittest
import tempfile
import os
from src.tomato_clock.board_engine import BoardEngine, HorizonLevel, ItemStatus

class TestBoardEngine(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.temp_file.close()
        self.engine = BoardEngine(storage_path=self.temp_file.name)

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_add_item_across_horizons(self):
        item_today = self.engine.add_item(HorizonLevel.TODAY, "每10分钟去workbuddy check一次 Game Idea")
        item_week = self.engine.add_item(HorizonLevel.WEEK, "交付番茄钟第一版垂直切片")
        item_month = self.engine.add_item(HorizonLevel.MONTH, "跑通人机协同闭环产品MVP")
        item_blocker = self.engine.add_item(HorizonLevel.BLOCKER, "等 Agent 产出下一轮 Game Idea 候选", status=ItemStatus.WAITING_AGENT)

        self.assertEqual(len(self.engine.get_items(HorizonLevel.TODAY)), 1)
        self.assertEqual(len(self.engine.get_items(HorizonLevel.WEEK)), 1)
        self.assertEqual(len(self.engine.get_items(HorizonLevel.MONTH)), 1)
        self.assertEqual(len(self.engine.get_active_blockers()), 1)

    def test_update_status_and_persistence(self):
        item = self.engine.add_item(HorizonLevel.TODAY, "测试任务A")
        self.assertEqual(item.status, ItemStatus.PENDING)

        self.engine.update_status(item.id, ItemStatus.DONE)
        self.assertEqual(self.engine.get_item(item.id).status, ItemStatus.DONE)

        # 重新加载同一个存储文件，测试持久化完整性
        new_engine = BoardEngine(storage_path=self.temp_file.name)
        reloaded_item = new_engine.get_item(item.id)
        self.assertIsNotNone(reloaded_item)
        self.assertEqual(reloaded_item.status, ItemStatus.DONE)

if __name__ == "__main__":
    unittest.main()
