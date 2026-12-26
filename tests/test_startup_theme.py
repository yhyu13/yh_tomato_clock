"""Regression tests for D-01: --theme was a no-op at startup.

Every theme must actually be applied to the widget tree by the time
AgentTomatoApp.__init__ returns, not only when the user clicks the theme button.
"""

import unittest

import tkinter as tk

from src.tomato_clock.fancy_themes import get_theme
from src.tomato_clock.gui_app import AgentTomatoApp


class TestStartupTheme(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()

    def tearDown(self):
        self.root.destroy()

    def _assert_theme_applied(self, theme_id: str) -> None:
        app = AgentTomatoApp(self.root, auto_start_ticker=False, theme_id=theme_id)
        theme = get_theme(theme_id)

        # time_display is the exact widget the P0 bug report measured.
        self.assertEqual(app.time_display.cget("bg"), theme.bg_card)
        self.assertEqual(app.left_pomo_frame.cget("bg"), theme.bg_card)
        self.assertEqual(self.root.cget("bg"), theme.bg_root)
        self.assertEqual(app.capsule_bar.cget("bg"), theme.capsule_bg)
        self.assertEqual(app.theme_btn.cget("text"), f"🎨 {theme.name_en}")

    def test_liquid_glass_applied_at_startup(self):
        self._assert_theme_applied("liquid_glass")

    def test_glassmorphic_island_applied_at_startup(self):
        self._assert_theme_applied("glassmorphic_island")

    def test_cyberpunk_neon_applied_at_startup(self):
        self._assert_theme_applied("cyberpunk_neon")

    def test_pro_studio_applied_at_startup(self):
        self._assert_theme_applied("pro_studio")


if __name__ == "__main__":
    unittest.main()
