import unittest
import tkinter as tk
from src.tomato_clock.gui_app import AgentTomatoApp
from src.tomato_clock.fancy_themes import THEMES, get_theme

class TestLiquidGlassTheme(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.app = AgentTomatoApp(self.root, auto_start_ticker=False, theme_id="liquid_glass")

    def tearDown(self):
        self.root.destroy()

    def test_liquid_glass_theme_defaults(self):
        """测试液态玻璃主题为默认主题并具有正确的属性配置"""
        theme = get_theme("liquid_glass")
        self.assertEqual(theme.id, "liquid_glass")
        self.assertTrue(theme.window_alpha > 0.8)
        self.assertEqual(theme.backdrop_blur_px, 30)
        self.assertEqual(self.app.current_theme.id, "liquid_glass")

    def test_alpha_cycling_and_setting(self):
        """测试液态玻璃透光度调节功能"""
        self.app.set_window_alpha(0.85)
        self.assertAlmostEqual(self.app.current_alpha, 0.85)
        self.assertEqual(self.app.blur_btn.cget("text"), "💧 透光: 85%")

        # 测试循环切换
        self.app._cycle_alpha()
        self.assertAlmostEqual(self.app.current_alpha, 0.78)

    def test_all_four_themes_switchable(self):
        """测试四大主题均可平滑应用"""
        for tid in ["liquid_glass", "glassmorphic_island", "cyberpunk_neon", "pro_studio"]:
            self.app.apply_theme(tid)
            self.assertEqual(self.app.current_theme.id, tid)

if __name__ == "__main__":
    unittest.main()
