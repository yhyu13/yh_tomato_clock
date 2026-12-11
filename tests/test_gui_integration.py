import unittest
import tkinter as tk
from src.tomato_clock.gui_app import AgentTomatoApp
from src.tomato_clock.board_engine import HorizonLevel

class TestGUIIntegration(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.app = AgentTomatoApp(self.root)

    def tearDown(self):
        self.app.running = False
        self.root.destroy()

    def test_gui_intake_entry_and_submission(self):
        # 模拟在对话 Dock 中输入语音/文本
        self.app.dock_entry.insert(0, "跟agent对齐game idea，每隔10分钟去workbuddy check一次")
        self.app._on_intake_submit()

        # 检查是否成功分拣入今日任务与节拍器
        today_items = self.app.board.get_items(HorizonLevel.TODAY)
        self.assertTrue(any("对齐game idea" in item.title for item in today_items))
        self.assertEqual(self.app.timer.interval_check_minutes, 10)

    def test_toggle_compact_mode(self):
        # 初始非紧凑
        self.assertFalse(self.app.compact_mode)
        # 点击折叠
        self.app.toggle_board_panel()
        self.assertTrue(self.app.compact_mode)
        # 再次展开
        self.app.toggle_board_panel()
        self.assertFalse(self.app.compact_mode)

if __name__ == "__main__":
    unittest.main()
