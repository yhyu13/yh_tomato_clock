import os
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional

from .timer_engine import TimerEngine, TimerState, TimerEvent
from .board_engine import BoardEngine, HorizonLevel, ItemStatus
from .briefing_engine import BriefingEngine, BriefingType
from .briefing_scheduler import BriefingScheduler
from .voice_service import VoiceService
from .intake_parser import IntakeParser
from .idea_rotator import IdeaRotator, PersonaProfile
from .fancy_themes import THEMES, GUITheme, get_theme


def _lighten(hex_color: str, amount: float = 0.14) -> str:
    """Return a lighter tint of a #RRGGBB color for hover feedback."""
    try:
        h = hex_color.lstrip("#")
        if len(h) != 6:
            return hex_color
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        def lift(c):
            return min(255, int(c + (255 - c) * amount))
        return f"#{lift(r):02X}{lift(g):02X}{lift(b):02X}"
    except (ValueError, TypeError):
        return hex_color


class FlatButton(tk.Label):
    """A flat, themeable button that actually honors bg/fg on macOS.

    macOS Aqua forces native tk.Button widgets to render white regardless of
    their configured ``bg``. A tk.Label honors bg/fg faithfully, so this
    subclass gives us real dark-themed buttons while preserving the full
    ``.cget("bg")`` / ``.config(text=..., bg=...)`` API the theme engine and
    tests rely on.
    """

    def __init__(self, master=None, command=None, **kw):
        # Options that only tk.Button understands — drop them for the Label base.
        for key in ("overrelief", "takefocus", "disabledforeground",
                    "insertbackground", "selectbackground", "selectforeground"):
            kw.pop(key, None)
        super().__init__(master, **kw)
        self._command = command
        self._saved_colors = None
        self.configure(cursor="hand2")
        if command is not None:
            self.bind("<Button-1>", self._invoke)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)

    def _invoke(self, _event=None):
        if callable(self._command):
            self._command()

    def _on_enter(self, _event=None):
        try:
            self._saved_colors = (self.cget("bg"), self.cget("fg"))
            self.configure(bg=_lighten(self._saved_colors[0]))
        except tk.TclError:
            pass

    def _on_leave(self, _event=None):
        if self._saved_colors is None:
            return
        try:
            self.configure(bg=self._saved_colors[0], fg=self._saved_colors[1])
        except tk.TclError:
            pass
        self._saved_colors = None

    def invoke(self):
        """tk.Button-compatible invoke() used by tests/callers."""
        self._invoke()


def _font_family(theme: GUITheme, mono: bool = False) -> str:
    """Upgrade the theme's generic font names to their modern system variants.

    Tk can only name a family, not a CSS-style font stack, so this maps the
    theme's declared family to the sharpest native equivalent available on
    macOS/Windows/Linux. Themes still control the family — we just pick the
    crisp member of that family.
    """
    fam = theme.font_mono if mono else theme.font_display
    upgrades = {
        "Helvetica": "Helvetica Neue",
        "Courier": "Courier New",
        "Arial": "Arial",
        "Menlo": "Menlo",
        "Consolas": "Consolas",
    }
    return upgrades.get(fam, fam)


class AgentTomatoApp:
    def __init__(self, root: tk.Tk, auto_start_ticker: bool = True, theme_id: str = "liquid_glass"):
        self.root = root
        self.current_theme: GUITheme = get_theme(theme_id)
        self.root.title(f"🍅 Agent Tomato Clock · {self.current_theme.name}")
        self.root.geometry("920x660")
        self.root.minsize(380, 500)

        # 核心引擎实例化
        self.timer = TimerEngine(focus_minutes=25, short_break_minutes=5, interval_check_minutes=10)
        self.board = BoardEngine()
        self.briefing = BriefingEngine(self.board)
        self.voice = VoiceService()
        # B3: auto-scheduled briefings (11:30 / 14:00 / 18:30) fire from the
        # main-thread tick, never from a worker thread.
        self.briefing_scheduler = BriefingScheduler(self.briefing, self.voice.speak)
        self.parser = IntakeParser()
        self.rotator = IdeaRotator()

        # 界面状态
        self.compact_mode = False
        self.always_on_top = False
        self.timer.subscribe(self._on_timer_event)

        self._setup_ui()
        self._init_default_data()

        # D-01: apply the requested theme to the fully built widget tree.
        # apply_theme() touches dock_frame/capsule_bar/theme_btn/blur_btn, all of
        # which are created in _setup_ui(), so this must come after it. It also
        # runs before any ticker callback is armed.
        self.apply_theme(theme_id)

        # D-04: the timer is driven by Tk's main loop via root.after(), never
        # from a worker thread. auto_start_ticker=False keeps tests/recorder
        # free of periodic callbacks.
        self.running = auto_start_ticker
        self._ticker_after_id = None
        if auto_start_ticker:
            self._schedule_tick()

    # ------------------------------------------------------------------
    # Role tagging helpers. Every widget records which GUITheme fields
    # provide its background/foreground so apply_theme() can re-theme the
    # *entire* tree instead of the lucky seven hardcoded widgets.
    # ------------------------------------------------------------------
    @staticmethod
    def _role(widget, bg_field, fg_field=None):
        widget._tm_role = (bg_field, fg_field)
        return widget

    def _hairline(self, parent, side=tk.BOTTOM):
        """A 1px themed divider — modern replacement for beveled borders."""
        line = self._role(tk.Frame(parent, height=1, bg="#2E3440", highlightthickness=0),
                          "border_color", None)
        line.pack(fill=tk.X, side=side)
        return line

    def _specular(self, parent):
        """A faint top-edge light strip that reads as a glass reflection.

        Tk has no alpha compositing, so we approximate the specular band with
        a single hairline in the theme's secondary accent rather than a gradient.
        """
        strip = self._role(tk.Frame(parent, height=2, bg="#38BDF8", highlightthickness=0),
                           "fg_secondary", None)
        strip.pack(fill=tk.X, side=tk.TOP)
        return strip

    @staticmethod
    def _rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
        """Draw a rounded rectangle on a Canvas (Tk has no rounded Frame)."""
        points = []
        r = radius
        # top edge
        points += [x1 + r, y1, x2 - r, y1]
        # top-right arc
        for a in range(0, 91, 15):
            import math
            rad = math.radians(a)
            points += [x2 - r + r * math.cos(rad), y1 + r * math.sin(rad)]
        # right edge
        points += [x2, y2 - r]
        # bottom-right arc
        for a in range(90, 181, 15):
            import math
            rad = math.radians(a)
            points += [x2 - r + r * math.cos(rad), y2 - r + r * math.sin(rad)]
        # bottom edge
        points += [x1 + r, y2]
        # bottom-left arc
        for a in range(180, 271, 15):
            import math
            rad = math.radians(a)
            points += [x1 + r + r * math.cos(rad), y2 - r + r * math.sin(rad)]
        # left edge
        points += [x1, y1 + r]
        # top-left arc
        for a in range(270, 361, 15):
            import math
            rad = math.radians(a)
            points += [x1 + r + r * math.cos(rad), y1 + r * math.sin(rad)]
        return canvas.create_polygon(points, smooth=True, **kwargs)

    def _setup_ui(self):
        # 暗色极客/工业流风格 — colors below are only construction defaults;
        # apply_theme() rewrites all of them from the active GUITheme.
        self.root.configure(bg="#1E1E24")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#1E1E24")
        style.configure("TLabel", background="#1E1E24", foreground="#ECEFF4", font=("Helvetica Neue", 11))
        style.configure("TButton", font=("Helvetica Neue", 10, "bold"), background="#3B4252", foreground="#ECEFF4")

        # 顶部工具栏 — slimmer, flatter, with a subtle bottom hairline.
        self.top_bar = self._role(tk.Frame(self.root, bg="#2E3440", height=52, highlightthickness=0), "bg_surface", "fg_primary")
        self.top_bar.pack(fill=tk.X, side=tk.TOP)
        self._hairline(self.root)  # under the toolbar

        title_lbl = self._role(tk.Label(self.top_bar, text="🍅  AGENT TOMATO", font=("Helvetica Neue", 15, "bold"),
                                        fg="#88C0D0", bg="#2E3440"), "bg_surface", "fg_secondary")
        title_lbl.pack(side=tk.LEFT, padx=16, pady=10)

        # 悬浮置顶切换按钮
        self.pin_btn = self._role(FlatButton(self.top_bar, text="📌 悬浮置顶: 关", bg="#4C566A", fg="#ECEFF4", relief=tk.FLAT,
                                 command=self.toggle_always_on_top), "@pin", "fg_primary")
        self.pin_btn.pack(side=tk.LEFT, padx=4)

        # 简报与专项习惯播报按钮组
        btn_box = self._role(tk.Frame(self.top_bar, bg="#2E3440"), "bg_surface", "fg_primary")
        btn_box.pack(side=tk.RIGHT, padx=10)

        self._role(FlatButton(btn_box, text="💡 每日灵感", bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._show_idea_carousel_dialog), "btn_primary", "btn_primary_fg").pack(side=tk.LEFT, padx=3)
        self._role(FlatButton(btn_box, text="🧘 晨间习惯", bg="#434C5E", fg="#A3BE8C", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.MORNING_HABIT)), "btn_secondary", "accent_break").pack(side=tk.LEFT, padx=3)
        self._role(FlatButton(btn_box, text="📢 整点", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.HOURLY)), "btn_secondary", "fg_primary").pack(side=tk.LEFT, padx=3)
        self._role(FlatButton(btn_box, text="🌙 晚报", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.EVENING)), "btn_secondary", "fg_primary").pack(side=tk.LEFT, padx=3)
        self._role(FlatButton(btn_box, text="✨ 哄睡", bg="#434C5E", fg="#B48EAD", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.SLEEP_SOOTHE)), "btn_secondary", "fg_secondary").pack(side=tk.LEFT, padx=3)

        # D-007 / D-011: human-in-the-loop dead-list review + local snapshot export
        self._role(FlatButton(btn_box, text="🧹 死清单", bg="#434C5E", fg="#EBCB8B", relief=tk.FLAT,
                  command=self._review_dead_items), "btn_secondary", "accent_idle").pack(side=tk.LEFT, padx=3)
        self._role(FlatButton(btn_box, text="📤 导出", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._export_snapshot), "btn_secondary", "fg_primary").pack(side=tk.LEFT, padx=3)

        # 主题快速切换按钮
        self.theme_btn = self._role(FlatButton(btn_box, text=f"🎨 风格", bg="#3B4252", fg="#88C0D0", relief=tk.FLAT,
                                   command=self._cycle_theme), "btn_secondary", "fg_secondary")
        self.theme_btn.pack(side=tk.LEFT, padx=3)

        # 液态玻璃透明/模糊滑块模拟调谐入口
        self.blur_btn = self._role(FlatButton(btn_box, text="💧 透光: 92%", bg="#1E293B", fg="#38BDF8", relief=tk.FLAT,
                                  command=self._cycle_alpha), "btn_secondary", "fg_secondary")
        self.blur_btn.pack(side=tk.LEFT, padx=3)

        self.toggle_btn = self._role(FlatButton(btn_box, text="⇄ 胶囊模式", bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                                    command=self.toggle_board_panel), "btn_primary", "btn_primary_fg")
        self.toggle_btn.pack(side=tk.LEFT, padx=6)

        # === 方案 C: 灵动微型胶囊浮层 (Dynamic Island Capsule Bar) ===
        self.capsule_bar = self._role(tk.Frame(self.root, bg="#181A20", height=44), "capsule_bg", "fg_primary")
        # 默认非胶囊模式时不展示
        self._setup_capsule_ui()

        # 主工作区：左侧传统番茄钟 + 右侧四级吞吐看板
        self.main_container = self._role(tk.Frame(self.root, bg="#1E1E24"), "bg_root", "fg_primary")
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        # === 左侧：现代番茄钟 + Canvas 环形进度 ===
        self.left_pomo_frame = self._role(
            tk.Frame(self.main_container, bg="#242933", width=340,
                     highlightthickness=1, highlightbackground="#38BDF8"),
            "bg_card", "fg_primary")
        self.left_pomo_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 8), expand=False)
        self.left_pomo_frame.pack_propagate(False)
        self._specular(self.left_pomo_frame)

        pomo_title = self._role(
            tk.Label(self.left_pomo_frame, text="FOCUS  ·  专注时钟盘",
                     font=("Helvetica Neue", 13, "bold"), fg="#D8DEE9", bg="#242933"),
            "bg_card", "fg_primary")
        pomo_title.pack(pady=(10, 2))

        self.status_badge = self._role(
            tk.Label(self.left_pomo_frame, text="IDLE · 待命",
                     font=("Helvetica Neue", 10, "bold"), fg="#A3BE8C",
                     bg="#2E3440", padx=14, pady=3),
            "bg_card_inner", "@status")
        self.status_badge.pack(pady=(1, 4))

        # Canvas 环形进度 — Tk 没有原生环形控件，用弧线模拟心流进度
        self.ring_canvas = self._role(
            tk.Canvas(self.left_pomo_frame, width=158, height=158, bg="#242933",
                      highlightthickness=0, bd=0), "bg_card", None)
        self.ring_canvas.pack(pady=(0, 0))
        self.ring_track = self.ring_canvas.create_arc(
            12, 12, 146, 146, start=90, extent=359.9,
            style=tk.ARC, width=7, outline="#2E3440")
        self.ring_progress = self.ring_canvas.create_arc(
            12, 12, 146, 146, start=90, extent=1,
            style=tk.ARC, width=7, outline="#38BDF8")
        # 数字标签嵌入 Canvas 中心，背景与卡片一致以融入环内
        self.time_display = self._role(
            tk.Label(self.ring_canvas, text="25:00",
                     font=("Menlo", 30, "bold"), fg="#ECEFF4", bg="#242933"),
            "bg_card", "fg_primary")
        self.ring_canvas.create_window(79, 79, window=self.time_display)

        # 10 分钟 Agent 节拍指示器
        self.cadence_lbl = self._role(
            tk.Label(self.left_pomo_frame, text="⏳ Agent 节拍: 每 10min 检查",
                     font=("Helvetica Neue", 10), fg="#81A1C1", bg="#242933"),
            "bg_card", "fg_secondary")
        self.cadence_lbl.pack(pady=(6, 2))

        # 番茄计数
        self.count_lbl = self._role(
            tk.Label(self.left_pomo_frame, text="今日完成: 0 个番茄",
                     font=("Helvetica Neue", 10), fg="#EBCB8B", bg="#242933"),
            "bg_card", "accent_idle")
        self.count_lbl.pack(pady=2)

        # 控制按钮
        pomo_ctrl = self._role(tk.Frame(self.left_pomo_frame, bg="#242933"), "bg_card", "fg_primary")
        pomo_ctrl.pack(pady=5)

        self.start_btn = self._role(FlatButton(pomo_ctrl, text="▶ 开始", font=("Helvetica", 11, "bold"), bg="#A3BE8C", fg="#2E3440",
                                   width=8, relief=tk.FLAT, command=self._toggle_timer), "@start", "btn_primary_fg")
        self.start_btn.pack(side=tk.LEFT, padx=4)

        reset_btn = self._role(FlatButton(pomo_ctrl, text="↺ 重置", font=("Helvetica", 11), bg="#4C566A", fg="#ECEFF4",
                              width=6, relief=tk.FLAT, command=self._reset_timer), "btn_secondary", "fg_primary")
        reset_btn.pack(side=tk.LEFT, padx=4)

        # 模拟“立即去 WorkBuddy Check 一次”按钮
        check_now_btn = self._role(FlatButton(self.left_pomo_frame, text="🔍 立即与 Agent 对齐 Check", font=("Helvetica", 10),
                                  bg="#88C0D0", fg="#2E3440", relief=tk.FLAT, command=self._manual_check_agent), "btn_primary", "btn_primary_fg")
        check_now_btn.pack(pady=(6, 0), padx=14, fill=tk.X)

        # 灵感卡片快速轮转条 (Mini Carousel Box)
        idea_box = self._role(tk.LabelFrame(self.left_pomo_frame, text="💡 正在轮转的灵感池", fg="#EBCB8B", bg="#242933", font=("Helvetica", 9)), "bg_card", "accent_idle")
        idea_box.pack(fill=tk.BOTH, expand=True, padx=12, pady=(10, 8))

        self.mini_idea_title = self._role(tk.Label(idea_box, text="", font=("Helvetica", 9, "bold"), fg="#88C0D0", bg="#242933", wraplength=290, justify=tk.LEFT), "bg_card", "fg_secondary")
        self.mini_idea_title.pack(anchor="w", padx=6, pady=(4, 2))

        self.mini_idea_hook = self._role(tk.Label(idea_box, text="", font=("Helvetica", 8), fg="#D8DEE9", bg="#242933", wraplength=290, justify=tk.LEFT), "bg_card", "fg_muted")
        self.mini_idea_hook.pack(anchor="w", padx=6, pady=2)

        idea_btn_bar = self._role(tk.Frame(idea_box, bg="#242933"), "bg_card", "fg_primary")
        idea_btn_bar.pack(fill=tk.X, padx=6, pady=4)

        self._role(FlatButton(idea_btn_bar, text="⇄ 换一个", font=("Helvetica", 8), bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._next_idea_carousel), "btn_secondary", "fg_primary").pack(side=tk.LEFT)
        self._role(FlatButton(idea_btn_bar, text="✨ 脑暴新灵感", font=("Helvetica", 8), bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._brainstorm_new_idea), "btn_primary", "btn_primary_fg").pack(side=tk.RIGHT)

        # === 右侧：四级看板与阻塞点区 ===
        self.right_board_frame = self._role(
            tk.Frame(self.main_container, bg="#242933",
                     highlightthickness=1, highlightbackground="#38BDF8"),
            "bg_card", "fg_primary")
        self.right_board_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self._specular(self.right_board_frame)

        board_header = self._role(tk.Frame(self.right_board_frame, bg="#2E3440"), "bg_surface", "fg_primary")
        board_header.pack(fill=tk.X)
        self._role(tk.Label(board_header, text="📋  AGENT 任务看板  ·  四级吞吐 · 沉淀阻塞点",
                 font=("Helvetica Neue", 11, "bold"),
                 fg="#D8DEE9", bg="#2E3440", pady=10), "bg_surface", "fg_primary").pack(side=tk.LEFT, padx=14)
        # D-016: live success metric — dead-list clearance rate.
        self.clearance_lbl = self._role(
            tk.Label(board_header, text="死清单清理率: 100%",
                     font=("Helvetica Neue", 9, "bold"), fg="#A3BE8C", bg="#2E3440"),
            "bg_surface", "fg_secondary")
        self.clearance_lbl.pack(side=tk.RIGHT, padx=14)
        self._hairline(self.right_board_frame, side=tk.TOP)

        # 四个子面板：今日任务、本周阶段、本月里程碑、阻塞点决策树
        self.notebook = ttk.Notebook(self.right_board_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        self.tab_today = self._role(tk.Frame(self.notebook, bg="#242933"), "bg_card", "fg_primary")
        self.tab_week = self._role(tk.Frame(self.notebook, bg="#242933"), "bg_card", "fg_primary")
        self.tab_month = self._role(tk.Frame(self.notebook, bg="#242933"), "bg_card", "fg_primary")
        self.tab_blocker = self._role(tk.Frame(self.notebook, bg="#242933"), "bg_card", "fg_primary")

        self.notebook.add(self.tab_today, text=" 今日 (Tasklist) ")
        self.notebook.add(self.tab_week, text=" 本周 (Phase) ")
        self.notebook.add(self.tab_month, text=" 本月 (Milestone) ")
        self.notebook.add(self.tab_blocker, text=" ⚠️ 阻塞树 ")

        self.listboxes = {}
        for level, tab in [
            (HorizonLevel.TODAY, self.tab_today),
            (HorizonLevel.WEEK, self.tab_week),
            (HorizonLevel.MONTH, self.tab_month),
            (HorizonLevel.BLOCKER, self.tab_blocker),
        ]:
            lb = self._role(tk.Listbox(tab, bg="#2E3440", fg="#ECEFF4", selectbackground="#4C566A",
                            font=("Helvetica Neue", 11), relief=tk.FLAT, bd=0,
                            activestyle="none", highlightthickness=0), "bg_card_inner", "fg_primary")
            lb.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)
            self.listboxes[level] = lb

        # === 底部：语音 / 自然语言极简对话 Dock ===
        self.dock_frame = self._role(tk.Frame(self.root, bg="#2E3440", height=56,
                                              highlightthickness=0), "bg_surface", "fg_primary")
        self.dock_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=10, pady=(0, 10))
        self._specular(self.dock_frame)

        self._role(tk.Label(self.dock_frame, text="🎙️  对话倾诉口", font=("Helvetica Neue", 11, "bold"),
                            fg="#88C0D0", bg="#2E3440"), "bg_surface", "fg_secondary").pack(side=tk.LEFT, padx=(14, 6), pady=10)

        self.dock_entry = self._role(tk.Entry(self.dock_frame, font=("Helvetica Neue", 12), bg="#3B4252", fg="#ECEFF4",
                                   insertbackground="#ECEFF4", relief=tk.FLAT, bd=0,
                                   highlightthickness=1), "bg_card_inner", "fg_primary")
        self.dock_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6, pady=10, ipady=4)
        self.dock_entry.bind("<Return>", lambda e: self._on_intake_submit())

        submit_btn = self._role(FlatButton(self.dock_frame, text="智能分拣  ⏎", font=("Helvetica Neue", 11, "bold"),
                               bg="#81A1C1", fg="#2E3440", relief=tk.FLAT,
                               padx=14, pady=4, command=self._on_intake_submit), "btn_primary", "btn_primary_fg")
        submit_btn.pack(side=tk.RIGHT, padx=10, pady=10)

    def _setup_capsule_ui(self):
        """方案 C 专属：灵动胶囊轻量条 (Dynamic Capsule Bar)"""
        # 左侧：微型呼吸状态指示灯与倒计时
        left_box = self._role(tk.Frame(self.capsule_bar, bg="#181A20"), "capsule_bg", "fg_primary")
        left_box.pack(side=tk.LEFT, padx=10, pady=6)

        self.capsule_status_light = self._role(tk.Label(left_box, text="●", font=("Helvetica", 14), fg="#A3BE8C", bg="#181A20"), "capsule_bg", "@status")
        self.capsule_status_light.pack(side=tk.LEFT, padx=(2, 6))

        self.capsule_time_lbl = self._role(tk.Label(left_box, text="25:00", font=("Helvetica", 14, "bold"), fg="#ECEFF4", bg="#181A20"), "capsule_bg", "fg_primary")
        self.capsule_time_lbl.pack(side=tk.LEFT, padx=4)

        self.capsule_status_tag = self._role(tk.Label(left_box, text="IDLE", font=("Helvetica", 8, "bold"), fg="#A3BE8C", bg="#242933", padx=5, pady=1), "capsule_pill_bg", "@status")
        self.capsule_status_tag.pack(side=tk.LEFT, padx=6)

        # 中间：当前轮转灵感微型跑马灯条 (Ticker)
        mid_box = self._role(tk.Frame(self.capsule_bar, bg="#242933", padx=8, pady=3), "capsule_pill_bg", "fg_primary")
        mid_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=6)

        self._role(tk.Label(mid_box, text="💡", font=("Helvetica", 10), bg="#242933", fg="#EBCB8B"), "capsule_pill_bg", "accent_idle").pack(side=tk.LEFT, padx=(2, 4))
        self.capsule_idea_lbl = self._role(tk.Label(mid_box, text="等待灵感轮转...", font=("Helvetica", 9), fg="#D8DEE9", bg="#242933", anchor="w"), "capsule_pill_bg", "capsule_accent")
        self.capsule_idea_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 胶囊快捷控制按钮组
        right_box = self._role(tk.Frame(self.capsule_bar, bg="#181A20"), "capsule_bg", "fg_primary")
        right_box.pack(side=tk.RIGHT, padx=10, pady=6)

        self.capsule_start_btn = self._role(FlatButton(right_box, text="▶ 开始", font=("Helvetica", 9, "bold"), bg="#A3BE8C", fg="#2E3440",
                                           relief=tk.FLAT, padx=6, command=self._toggle_timer), "@start", "btn_primary_fg")
        self.capsule_start_btn.pack(side=tk.LEFT, padx=3)

        self._role(FlatButton(right_box, text="⇄ 换点子", font=("Helvetica", 8), bg="#434C5E", fg="#ECEFF4",
                  relief=tk.FLAT, padx=4, command=self._next_idea_carousel), "btn_secondary", "fg_primary").pack(side=tk.LEFT, padx=3)

        self._role(FlatButton(right_box, text="展开看板 ↗", font=("Helvetica", 8, "bold"), bg="#5E81AC", fg="#ECEFF4",
                  relief=tk.FLAT, padx=6, command=self.toggle_board_panel), "btn_primary", "btn_primary_fg").pack(side=tk.LEFT, padx=3)

    def _update_mini_carousel(self):
        curr = self.rotator.current_idea()
        self.mini_idea_title.config(text=curr.title)
        self.mini_idea_hook.config(text=f"【玩法钩子】{curr.hook}")
        if hasattr(self, "capsule_idea_lbl"):
            self.capsule_idea_lbl.config(text=f"[{curr.genre}] {curr.title} · {curr.hook[:28]}...")

    def _next_idea_carousel(self):
        self.rotator.next_idea()
        self._update_mini_carousel()

    def _cycle_theme(self):
        theme_keys = list(THEMES.keys())
        idx = theme_keys.index(self.current_theme.id)
        next_key = theme_keys[(idx + 1) % len(theme_keys)]
        self.apply_theme(next_key)

    def _cycle_alpha(self):
        """支持用户在 100%、92%、85%、78% 四档液态玻璃透光度之间自由切换"""
        alphas = [0.98, 0.92, 0.85, 0.78]
        current_alpha = getattr(self, "current_alpha", self.current_theme.window_alpha)
        try:
            cur_idx = [round(a, 2) for a in alphas].index(round(current_alpha, 2))
            next_alpha = alphas[(cur_idx + 1) % len(alphas)]
        except ValueError:
            next_alpha = 0.92
        self.set_window_alpha(next_alpha)

    def set_window_alpha(self, alpha: float):
        self.current_alpha = max(0.5, min(1.0, alpha))
        try:
            self.root.wm_attributes("-alpha", self.current_alpha)
        except Exception:
            pass
        if hasattr(self, "blur_btn"):
            pct = int(self.current_alpha * 100)
            self.blur_btn.configure(text=f"💧 透光: {pct}%")

    # ------------------------------------------------------------------
    # Theme engine
    # ------------------------------------------------------------------
    def _status_color(self, state: TimerState) -> str:
        """Map a TimerState to a color drawn from the active theme.

        F3-2: the runtime handlers used to force #A3BE8C / #EBCB8B / #88C0D0
        onto status widgets, reverting the theme after Start/Pause/Reset.
        """
        t = self.current_theme
        if state == TimerState.FOCUS:
            return t.accent_focus
        if state in (TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            return t.accent_break
        # PAUSED and IDLE both use the neutral idle accent.
        return t.accent_idle

    def _start_color(self) -> str:
        t = self.current_theme
        st = self.timer.state
        if st in (TimerState.FOCUS, TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            return t.accent_idle        # pause affordance
        if st == TimerState.PAUSED:
            return t.accent_focus        # resume affordance
        return t.accent_break            # start affordance

    def _theme_field(self, field):
        """Resolve a role field name (or an @-prefixed dynamic field)."""
        if field is None:
            return None
        t = self.current_theme
        if field == "@status":
            return self._status_color(self.timer.state)
        if field == "@pin":
            return t.btn_primary_bg if self.always_on_top else t.btn_secondary_bg
        if field == "@start":
            return self._start_color()
        # Shorthand role names for the paired button fields.
        if field == "btn_primary":
            return t.btn_primary_bg
        if field == "btn_secondary":
            return t.btn_secondary_bg
        return getattr(t, field, None)

    @staticmethod
    def _safe_configure(widget, **options):
        """Configure all supported options; ignore options a class lacks."""
        try:
            widget.configure(**options)
            return
        except (tk.TclError, ValueError):
            pass
        for key, value in options.items():
            try:
                widget.configure(**{key: value})
            except (tk.TclError, ValueError):
                pass

    def _theme_widget(self, widget):
        role = getattr(widget, "_tm_role", None)
        if role:
            bg_field, fg_field = role
            bg = self._theme_field(bg_field)
            fg = self._theme_field(fg_field)
            t = self.current_theme
            options = {}
            if bg is not None:
                options["bg"] = bg
                options["activebackground"] = bg
            if fg is not None:
                options["fg"] = fg
                options["activeforeground"] = fg
                options["insertbackground"] = fg
            options["selectbackground"] = t.border_color
            options["selectforeground"] = t.bg_card_inner
            options["highlightbackground"] = (
                t.capsule_border if isinstance(bg_field, str) and bg_field.startswith("capsule")
                else t.border_color
            )
            self._safe_configure(widget, **options)

    def _walk_and_theme(self, widget):
        try:
            children = widget.winfo_children()
        except tk.TclError:
            return
        for child in children:
            self._theme_widget(child)
            self._walk_and_theme(child)

    def apply_theme(self, theme_id: str):
        self.current_theme = get_theme(theme_id)
        t = self.current_theme
        self.root.title(f"🍅 Agent Tomato Clock · {t.name}")
        self.root.configure(bg=t.bg_root)
        # Explicit base assignments kept for backwards compatibility; the
        # recursive role pass below then skins every remaining widget.
        self.top_bar.configure(bg=t.bg_surface)
        self.main_container.configure(bg=t.bg_root)
        self.left_pomo_frame.configure(bg=t.bg_card, highlightbackground=t.border_color)
        self.right_board_frame.configure(bg=t.bg_card, highlightbackground=t.border_color)
        self.time_display.configure(fg=t.fg_primary, bg=t.bg_card,
                                    font=(_font_family(t, mono=True), 30, "bold"))
        self.status_badge.configure(bg=t.bg_card_inner, fg=t.accent_idle)
        self.capsule_bar.configure(bg=t.capsule_bg)
        self.dock_frame.configure(bg=t.bg_surface)
        self.theme_btn.configure(text=f"🎨 {t.name_en}")

        # Canvas ring: track/progress colors follow the active theme.
        try:
            self.ring_canvas.configure(bg=t.bg_card)
            self.ring_canvas.itemconfigure(self.ring_track, outline=t.bg_card_inner)
            self.ring_canvas.itemconfigure(self.ring_progress, outline=t.border_color)
        except (tk.TclError, AttributeError):
            pass
        self._update_ring()

        # ttk widgets do not accept bg/fg directly — style them separately.
        try:
            style = ttk.Style()
            style.configure("TFrame", background=t.bg_root)
            style.configure("TLabel", background=t.bg_root, foreground=t.fg_primary,
                            font=(_font_family(t), 11))
            style.configure("TButton", background=t.btn_secondary_bg,
                            foreground=t.btn_secondary_fg,
                            font=(_font_family(t), 10, "bold"))
            style.configure("TNotebook", background=t.bg_card, borderwidth=0)
            style.configure("TNotebook.Tab", background=t.bg_surface,
                            foreground=t.fg_secondary, padding=[12, 6],
                            font=(_font_family(t), 10, "bold"))
            style.map("TNotebook.Tab",
                      background=[("selected", t.bg_card)],
                      foreground=[("selected", t.fg_primary)])
        except (tk.TclError, ValueError):
            pass

        # F3-1: walk the whole descendant tree and apply role-derived colors.
        self._walk_and_theme(self.root)

        # State-derived widgets must not be left at their IDLE role defaults.
        self._sync_status_ui()
        self.set_window_alpha(t.window_alpha)

    def _sync_button_states(self):
        st = self.timer.state
        if st in (TimerState.FOCUS, TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            text = "⏸ 暂停"
        elif st == TimerState.PAUSED:
            text = "▶ 继续"
        else:
            text = "▶ 开始"
        color = self._start_color()
        self.start_btn.config(text=text, bg=color, fg=self.current_theme.btn_primary_fg)
        if hasattr(self, "capsule_start_btn"):
            self.capsule_start_btn.config(text=text, bg=color, fg=self.current_theme.btn_primary_fg)

    def _update_ring(self):
        """Sweep the Canvas progress arc to reflect remaining focus time.

        The ring starts full at 25:00 and depletes clockwise. Color is derived
        from the timer state so it stays theme-consistent (F3-2).
        """
        if not hasattr(self, "ring_progress"):
            return
        try:
            total = self.timer.focus_minutes * 60
            remaining = self.timer.remaining_seconds
            fraction = max(0.0, min(1.0, remaining / total)) if total else 0.0
            self.ring_canvas.itemconfigure(
                self.ring_progress,
                extent=max(1.0, 359.9 * fraction),
                outline=self._status_color(self.timer.state))
        except (tk.TclError, AttributeError):
            pass

    def _sync_status_ui(self):
        """Single themed status updater used by events and handlers (F3-2)."""
        st = self.timer.state
        color = self._status_color(st)
        t = self.current_theme
        self.status_badge.config(bg=t.bg_card_inner, fg=color)
        if hasattr(self, "capsule_status_tag"):
            self.capsule_status_tag.config(text=st.value, fg=color, bg=t.capsule_pill_bg)
            self.capsule_status_light.config(fg=color, bg=t.capsule_bg)
        self._sync_button_states()
        if hasattr(self, "pin_btn"):
            self.pin_btn.config(bg=self._theme_field("@pin"))

    def _brainstorm_new_idea(self):
        # 模拟调用 DeepSeek/搜索知识库扩充点子池
        new_idea = self.rotator.generate_idea_slice(
            persona=PersonaProfile(),
            query_hint="迷宫典当 + 肉鸽黑市",
            mock_mode=True
        )
        self._update_mini_carousel()
        self.voice.speak(f"已为你脑暴新的点子切片：{new_idea.title}")
        messagebox.showinfo("💡 新灵感切片已生成", f"【标题】: {new_idea.title}\n\n【核心玩法】: {new_idea.hook}\n\n【MVP循环】:\n" + "\n".join(new_idea.mvp_loop))

    def _show_idea_carousel_dialog(self):
        curr = self.rotator.current_idea()
        msg = (
            f"【灵感详情】\n"
            f"标题: {curr.title}\n"
            f"品类: {curr.genre}\n"
            f"核心钩子: {curr.hook}\n"
            f"受众画像: {curr.audience_persona}\n\n"
            f"【MVP 三步闭环】:\n" + "\n".join(curr.mvp_loop) + "\n\n"
            f"状态: {curr.status}\n"
            f"你可以选择：\n"
            f"• 【满意】: 沉淀至今日任务或排期库\n"
            f"• 【下一个】: 轮转查看下一个 Idea"
        )
        res = messagebox.askyesno("💡 Game Idea 灵感切片", msg + "\n\n是否对这个灵感满意并沉淀？")
        if res:
            self.rotator.accept_current("满意并沉淀入库")
            self.board.add_item(HorizonLevel.TODAY, f"沉淀灵感: {curr.title}", status=ItemStatus.DONE)
            self._refresh_board_ui()
            self.voice.speak("灵感已安全沉淀至今日成果。")
        else:
            self._next_idea_carousel()

    def toggle_always_on_top(self):
        self.always_on_top = not self.always_on_top
        self.root.attributes("-topmost", self.always_on_top)
        status_str = "开" if self.always_on_top else "关"
        self.pin_btn.config(text=f"📌 悬浮置顶: {status_str}", bg=self._theme_field("@pin"))

    def _init_default_data(self):
        if not self.board.get_all_items():
            self.board.add_item(HorizonLevel.TODAY, "和 Agent 对齐 Game Idea (每10分钟去 WorkBuddy Check 一次)", status=ItemStatus.IN_PROGRESS)
            self.board.add_item(HorizonLevel.WEEK, "跑通桌面端番茄钟 MVP 闭环", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.MONTH, "实现人机协同多 Agent 自动化节律体系", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.BLOCKER, "等待 Agent 脑暴满意的 Game Idea (不满则继续)", status=ItemStatus.WAITING_AGENT)
        self._refresh_board_ui()
        self._update_mini_carousel()

    def _review_dead_items(self):
        """D-007: human-confirmed dead-list review (never silent deletion)."""
        from datetime import datetime
        stats = self.board.dead_list_stats()
        rate = int(stats["clearance_rate"] * 100)
        if hasattr(self, "clearance_lbl"):
            self.clearance_lbl.config(text=f"死清单清理率: {rate}%")
        dead = self.board.find_dead_items()
        if not dead:
            messagebox.showinfo(
                "🧹 死清单巡检",
                f"当前没有超过 {self.board.DEAD_AFTER_DAYS} 天未推进的死清单。\n"
                f"死清单清理率: {rate}%（已归档 {stats['archived']} 项）"
            )
            return
        listing = "\n".join(f"• [{it.level.value}] {it.title}" for it in dead[:12])
        more = f"\n… 另有 {len(dead) - 12} 项" if len(dead) > 12 else ""
        if messagebox.askyesno(
            "🧹 死清单裁决",
            f"以下 {len(dead)} 项已超过 {self.board.DEAD_AFTER_DAYS} 天未推进，是否确认归档？\n\n"
            f"{listing}{more}\n\n点击【是】归档（可恢复），【否】保持原状。"
        ):
            archived = self.board.archive_dead_items(now=datetime.now())
            self._refresh_board_ui()
            self.voice.speak(f"已归档 {len(archived)} 项死清单，死清单清理率 {rate}% 。")
        else:
            self._refresh_board_ui()

    def _export_snapshot(self):
        """D-011: one-click local JSON snapshot export (no cloud sync)."""
        from datetime import datetime
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(".scratch", "exports", f"tomato_snapshot_{stamp}.json")
        try:
            written = self.board.export_snapshot(path)
            messagebox.showinfo("📤 本地快照已导出", f"已写入本地文件：\n{written}")
        except OSError as exc:
            messagebox.showerror("📤 导出失败", f"无法写入快照：{exc}")

    def _refresh_board_ui(self):
        for level, lb in self.listboxes.items():
            lb.delete(0, tk.END)
            items = [it for it in self.board.get_items(level) if it.status != ItemStatus.ARCHIVED]
            for it in items:
                status_icon = "⏳" if it.status == ItemStatus.IN_PROGRESS else ("✅" if it.status == ItemStatus.DONE else "⭕")
                if it.status == ItemStatus.WAITING_AGENT:
                    status_icon = "🤖"
                lb.insert(tk.END, f"{status_icon} [{it.status.value}] {it.title}")
        if hasattr(self, "clearance_lbl"):
            stats = self.board.dead_list_stats()
            self.clearance_lbl.config(text=f"死清单清理率: {int(stats['clearance_rate'] * 100)}%")

    def toggle_board_panel(self):
        """支持在全景看板与微型灵动胶囊 (Dynamic Capsule) 之间自由折叠切换"""
        if self.compact_mode:
            # 退出胶囊模式，恢复全景大工作台
            self.capsule_bar.pack_forget()
            self.root.minsize(380, 500)
            self.top_bar.pack(fill=tk.X, side=tk.TOP)
            self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
            self.right_board_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
            self.dock_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=10, pady=(0, 8))
            self.toggle_btn.config(text="⇄ 胶囊模式")
            self.compact_mode = False
            self.root.geometry("920x660")
        else:
            # 进入方案 C: 灵动胶囊模式 (高度缩至 ~52px，屏幕零遮挡)
            self.main_container.pack_forget()
            self.dock_frame.pack_forget()
            self.top_bar.pack_forget()
            self.right_board_frame.pack_forget()
            self.capsule_bar.pack(fill=tk.BOTH, expand=True)
            self.toggle_btn.config(text="⇄ 展开全景")
            self.compact_mode = True
            self.root.minsize(320, 48)
            self.root.geometry("640x52")

    def _toggle_timer(self):
        if self.timer.state in (TimerState.IDLE, TimerState.PAUSED):
            self.timer.start()
            self._sync_status_ui()
            self.voice.speak("专注开始，保持心流，Agent 会在十分钟后提醒你核对进展。")
        else:
            self.timer.pause()
            self._sync_status_ui()

    def _reset_timer(self):
        self.timer.reset()
        self._sync_status_ui()
        self._update_ring()
        self.time_display.config(text="25:00")
        if hasattr(self, "capsule_time_lbl"):
            self.capsule_time_lbl.config(text="25:00")
        self.status_badge.config(text="IDLE · 待命", bg=self.current_theme.bg_card_inner,
                                 fg=self._status_color(TimerState.IDLE))
        if hasattr(self, "capsule_status_tag"):
            self.capsule_status_tag.config(text=TimerState.IDLE.value,
                                           fg=self._status_color(TimerState.IDLE))
            self.capsule_status_light.config(fg=self._status_color(TimerState.IDLE))

    def _on_timer_event(self, event: TimerEvent, payload: dict):
        # Timer events now arrive on Tk's main thread (see _main_thread_tick),
        # so widgets are updated directly. No root.after() is issued from a
        # worker thread any more.
        if event == TimerEvent.ON_TICK:
            rem = payload["remaining_seconds"]
            mins, secs = divmod(rem, 60)
            time_str = f"{mins:02d}:{secs:02d}"
            self.time_display.config(text=time_str)
            self._update_ring()
            if hasattr(self, "capsule_time_lbl"):
                self.capsule_time_lbl.config(text=time_str)
        elif event == TimerEvent.ON_STATE_CHANGE:
            st = payload["state"]
            self.status_badge.config(text=f"{st.value}")
            self._sync_status_ui()
        elif event == TimerEvent.ON_INTERVAL_CHECK:
            self._handle_interval_check(payload)
        elif event == TimerEvent.ON_SESSION_COMPLETE:
            count = self.timer.completed_pomodoros
            self.count_lbl.config(text=f"今日完成: {count} 个番茄")
            self.voice.speak("恭喜完成一个番茄钟！稍事休息，准备迎接下一个阶段。")

    def _handle_interval_check(self, payload: dict):
        elapsed = payload.get("elapsed_minutes", 10)
        curr = self.rotator.current_idea()
        self.voice.speak(f"节拍提醒：专注已进行 {elapsed} 分钟。请核对最新灵感切片：{curr.title}")
        
        prompt_text = (
            f"已专注 {elapsed} 分钟！\n\n"
            f"【Agent 最新切片】:\n{curr.title}\n"
            f"玩法钩子: {curr.hook}\n"
            f"受众画像: {curr.audience_persona}\n\n"
            f"请裁决：\n"
            f"- 点击【是】：满意，沉淀该想法并标记推进\n"
            f"- 点击【否】：不满意，通知 Agent 继续脑暴下一个"
        )
        res = messagebox.askyesno("🤖 Agent 协同节拍 (10min 检查)", prompt_text)
        if res:
            self.rotator.accept_current("10min对齐满意")
            self.board.add_item(HorizonLevel.TODAY, f"沉淀已认可灵感: {curr.title}", status=ItemStatus.DONE)
            self.voice.speak("太棒了！已为你沉淀该成果。")
        else:
            self.rotator.reject_current("10min对齐打回")
            self.rotator.next_idea()
            self._update_mini_carousel()
            self.board.add_item(HorizonLevel.BLOCKER, f"第{elapsed}分钟反馈打回，Agent 继续脑暴新 Idea", status=ItemStatus.WAITING_AGENT)
            self.voice.speak("已记录打回。已为你切换至下一个脑暴候选。")
        self._refresh_board_ui()

    def _manual_check_agent(self):
        self._handle_interval_check({"elapsed_minutes": 10})

    def trigger_briefing(self, brief_type: BriefingType):
        brief = self.briefing.generate_brief(
            brief_type,
            completed_pomodoros_hour=1 if self.timer.state == TimerState.FOCUS else 0,
            total_pomodoros_today=self.timer.completed_pomodoros
        )
        self.voice.speak(brief.spoken_script)
        messagebox.showinfo(brief.title, f"{brief.markdown_summary}\n\n🎙️ 语音播报文稿：\n{brief.spoken_script}")

    def _on_intake_submit(self):
        text = self.dock_entry.get().strip()
        if not text:
            return
        result = self.parser.parse(text)

        category_cn = {
            "MORNING_ROUTINE": "晨间习惯 · 人体操作手册",
            "SLEEP_ROUTINE": "夜间哄睡 · 放松助眠",
            "WORK_FOCUS": "日常工作专注",
            "AGENT_COLLAB": "Agent 协同与脑暴"
        }.get(result.category, "标准任务")

        confirm_msg = (
            f"Agent 意图分析已完成，请确认是否入库：\n"
            f"• 原始倾诉: {result.original_text}\n"
            f"• 提取标题: {result.clean_title}\n"
            f"• 智能识别类别: {category_cn}\n"
            f"• 建议看板归属: {result.suggested_level.value}\n"
            f"• 节拍器设定: 每 {result.interval_check_minutes or 10} 分钟检查一次\n\n"
            f"点击【确定】写入看板并应用节拍，点击【取消】重新编辑。"
        )

        if messagebox.askokcancel("🤖 Agent 任务智能分类确认", confirm_msg):
            item = self.board.add_item(result.suggested_level, result.clean_title, status=ItemStatus.IN_PROGRESS)
            
            if result.has_agent_blocker:
                self.board.add_item(HorizonLevel.BLOCKER, result.blocker_description, status=ItemStatus.WAITING_AGENT)

            if result.interval_check_minutes:
                self.timer.interval_check_minutes = result.interval_check_minutes
                self.cadence_lbl.config(text=f"⏳ Agent 节拍: 每 {result.interval_check_minutes}min 检查")

            self.dock_entry.delete(0, tk.END)
            self._refresh_board_ui()
            self.voice.speak("已确认分类，任务已归档至看板，节拍器已就绪。")

    def _schedule_tick(self):
        """Arm the next 1-second tick on Tk's main loop (never a worker thread)."""
        if not self.running:
            return
        try:
            self._ticker_after_id = self.root.after(1000, self._main_thread_tick)
        except Exception:
            # Tk interpreter already torn down (e.g. test tearDown).
            self.running = False
            self._ticker_after_id = None

    def _main_thread_tick(self):
        if not self.running:
            return
        # F-P2-3: isolate timer and scheduler failures. A transient listener
        # error must not permanently disable daily briefings; always re-arm
        # the ticker unless the Tk root itself is gone.
        try:
            self.timer.tick(1)
        except Exception:
            # A destroyed root or failing timer listener must not raise out of
            # the Tk callback. The scheduler still gets its chance below.
            pass
        try:
            self.briefing_scheduler.check()
        except Exception:
            pass
        self._schedule_tick()

def run_app(theme_id: str = "liquid_glass"):
    root = tk.Tk()
    app = AgentTomatoApp(root, theme_id=theme_id)
    
    # 窗口居中并前置显示，确保跨系统环境下窗口正常弹出在视野正中央
    root.update_idletasks()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    x = max(0, (sw - 920) // 2)
    y = max(0, (sh - 660) // 2)
    root.geometry(f"920x660+{x}+{y}")
    root.lift()
    root.focus_force()
    
    root.mainloop()

if __name__ == "__main__":
    # B4: route module execution through the same Tk guard as run.py
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from run import ensure_supported_tk
    ensure_supported_tk()
    run_app()
