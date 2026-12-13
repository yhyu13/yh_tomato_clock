import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from typing import Optional

from .timer_engine import TimerEngine, TimerState, TimerEvent
from .board_engine import BoardEngine, HorizonLevel, ItemStatus
from .briefing_engine import BriefingEngine, BriefingType
from .voice_service import VoiceService
from .intake_parser import IntakeParser
from .idea_rotator import IdeaRotator, PersonaProfile
from .fancy_themes import THEMES, GUITheme, get_theme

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
        self.parser = IntakeParser()
        self.rotator = IdeaRotator()

        # 界面状态
        self.compact_mode = False
        self.always_on_top = False
        self.timer.subscribe(self._on_timer_event)

        self._setup_ui()
        self._init_default_data()

        # 启动后台秒级时钟驱动（支持测试/录制模式禁用后台线程）
        self.running = auto_start_ticker
        self.ticker_thread = None
        if auto_start_ticker:
            self.ticker_thread = threading.Thread(target=self._ticker_loop, daemon=True)
            self.ticker_thread.start()

    def _setup_ui(self):
        # 暗色极客/工业流风格
        self.root.configure(bg="#1E1E24")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#1E1E24")
        style.configure("TLabel", background="#1E1E24", foreground="#ECEFF4", font=("Helvetica", 11))
        style.configure("TButton", font=("Helvetica", 10, "bold"), background="#3B4252", foreground="#ECEFF4")

        # 顶部工具栏
        self.top_bar = tk.Frame(self.root, bg="#2E3440", height=42)
        self.top_bar.pack(fill=tk.X, side=tk.TOP)

        title_lbl = tk.Label(self.top_bar, text="🍅 AGENT TOMATO", font=("Helvetica", 12, "bold"), fg="#88C0D0", bg="#2E3440")
        title_lbl.pack(side=tk.LEFT, padx=12, pady=8)

        # 悬浮置顶切换按钮
        self.pin_btn = tk.Button(self.top_bar, text="📌 悬浮置顶: 关", bg="#4C566A", fg="#ECEFF4", relief=tk.FLAT,
                                 command=self.toggle_always_on_top)
        self.pin_btn.pack(side=tk.LEFT, padx=4)

        # 简报与专项习惯播报按钮组
        btn_box = tk.Frame(self.top_bar, bg="#2E3440")
        btn_box.pack(side=tk.RIGHT, padx=10)

        tk.Button(btn_box, text="💡 每日灵感", bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._show_idea_carousel_dialog).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_box, text="🧘 晨间习惯", bg="#434C5E", fg="#A3BE8C", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.MORNING_HABIT)).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_box, text="📢 整点", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.HOURLY)).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_box, text="🌙 晚报", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.EVENING)).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_box, text="✨ 哄睡", bg="#434C5E", fg="#B48EAD", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.SLEEP_SOOTHE)).pack(side=tk.LEFT, padx=3)
        
        # 主题快速切换按钮
        self.theme_btn = tk.Button(btn_box, text=f"🎨 风格", bg="#3B4252", fg="#88C0D0", relief=tk.FLAT,
                                   command=self._cycle_theme)
        self.theme_btn.pack(side=tk.LEFT, padx=3)

        # 液态玻璃透明/模糊滑块模拟调谐入口
        self.blur_btn = tk.Button(btn_box, text="💧 透光: 92%", bg="#1E293B", fg="#38BDF8", relief=tk.FLAT,
                                  command=self._cycle_alpha)
        self.blur_btn.pack(side=tk.LEFT, padx=3)

        self.toggle_btn = tk.Button(btn_box, text="⇄ 胶囊模式", bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                                    command=self.toggle_board_panel)
        self.toggle_btn.pack(side=tk.LEFT, padx=6)

        # === 方案 C: 灵动微型胶囊浮层 (Dynamic Island Capsule Bar) ===
        self.capsule_bar = tk.Frame(self.root, bg="#181A20", height=44)
        # 默认非胶囊模式时不展示
        self._setup_capsule_ui()

        # 主工作区：左侧传统番茄钟 + 右侧四级吞吐看板
        self.main_container = tk.Frame(self.root, bg="#1E1E24")
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        # === 左侧：传统经典圆形/倒计时番茄钟 ===
        self.left_pomo_frame = tk.Frame(self.main_container, bg="#242933", width=340, relief=tk.GROOVE, bd=1)
        self.left_pomo_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 8), expand=False)
        self.left_pomo_frame.pack_propagate(False)

        pomo_title = tk.Label(self.left_pomo_frame, text="专注时钟盘", font=("Helvetica", 11, "bold"), fg="#D8DEE9", bg="#242933")
        pomo_title.pack(pady=(10, 2))

        self.status_badge = tk.Label(self.left_pomo_frame, text="IDLE · 待命", font=("Helvetica", 10), fg="#A3BE8C", bg="#2E3440", padx=10, pady=3)
        self.status_badge.pack(pady=2)

        # 核心数字倒计时
        self.time_display = tk.Label(self.left_pomo_frame, text="25:00", font=("Helvetica", 42, "bold"), fg="#ECEFF4", bg="#242933")
        self.time_display.pack(pady=(8, 6))

        # 10 分钟 Agent 节拍指示器
        self.cadence_lbl = tk.Label(self.left_pomo_frame, text="⏳ Agent 节拍: 每 10min 检查", font=("Helvetica", 9), fg="#81A1C1", bg="#242933")
        self.cadence_lbl.pack(pady=2)

        # 番茄计数
        self.count_lbl = tk.Label(self.left_pomo_frame, text="今日完成: 0 个番茄", font=("Helvetica", 9), fg="#EBCB8B", bg="#242933")
        self.count_lbl.pack(pady=3)

        # 控制按钮
        pomo_ctrl = tk.Frame(self.left_pomo_frame, bg="#242933")
        pomo_ctrl.pack(pady=8)

        self.start_btn = tk.Button(pomo_ctrl, text="▶ 开始", font=("Helvetica", 11, "bold"), bg="#A3BE8C", fg="#2E3440",
                                   width=8, relief=tk.FLAT, command=self._toggle_timer)
        self.start_btn.pack(side=tk.LEFT, padx=4)

        reset_btn = tk.Button(pomo_ctrl, text="↺ 重置", font=("Helvetica", 11), bg="#4C566A", fg="#ECEFF4",
                              width=6, relief=tk.FLAT, command=self._reset_timer)
        reset_btn.pack(side=tk.LEFT, padx=4)

        # 模拟“立即去 WorkBuddy Check 一次”按钮
        check_now_btn = tk.Button(self.left_pomo_frame, text="🔍 立即与 Agent 对齐 Check", font=("Helvetica", 10),
                                  bg="#88C0D0", fg="#2E3440", relief=tk.FLAT, command=self._manual_check_agent)
        check_now_btn.pack(pady=(6, 0), padx=14, fill=tk.X)

        # 灵感卡片快速轮转条 (Mini Carousel Box)
        idea_box = tk.LabelFrame(self.left_pomo_frame, text="💡 正在轮转的灵感池", fg="#EBCB8B", bg="#242933", font=("Helvetica", 9))
        idea_box.pack(fill=tk.BOTH, expand=True, padx=12, pady=(10, 8))

        self.mini_idea_title = tk.Label(idea_box, text="", font=("Helvetica", 9, "bold"), fg="#88C0D0", bg="#242933", wraplength=290, justify=tk.LEFT)
        self.mini_idea_title.pack(anchor="w", padx=6, pady=(4, 2))

        self.mini_idea_hook = tk.Label(idea_box, text="", font=("Helvetica", 8), fg="#D8DEE9", bg="#242933", wraplength=290, justify=tk.LEFT)
        self.mini_idea_hook.pack(anchor="w", padx=6, pady=2)

        idea_btn_bar = tk.Frame(idea_box, bg="#242933")
        idea_btn_bar.pack(fill=tk.X, padx=6, pady=4)

        tk.Button(idea_btn_bar, text="⇄ 换一个", font=("Helvetica", 8), bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._next_idea_carousel).pack(side=tk.LEFT)
        tk.Button(idea_btn_bar, text="✨ 脑暴新灵感", font=("Helvetica", 8), bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                  command=self._brainstorm_new_idea).pack(side=tk.RIGHT)

        # === 右侧：四级看板与阻塞点区 ===
        self.right_board_frame = tk.Frame(self.main_container, bg="#242933", relief=tk.GROOVE, bd=1)
        self.right_board_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        board_header = tk.Frame(self.right_board_frame, bg="#2E3440")
        board_header.pack(fill=tk.X)
        tk.Label(board_header, text="📋 AGENT 任务看板 (吃掉死清单 · 沉淀阻塞点)", font=("Helvetica", 10, "bold"),
                 fg="#D8DEE9", bg="#2E3440", pady=6).pack(side=tk.LEFT, padx=10)

        # 四个子面板：今日任务、本周阶段、本月里程碑、阻塞点决策树
        self.notebook = ttk.Notebook(self.right_board_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        self.tab_today = tk.Frame(self.notebook, bg="#242933")
        self.tab_week = tk.Frame(self.notebook, bg="#242933")
        self.tab_month = tk.Frame(self.notebook, bg="#242933")
        self.tab_blocker = tk.Frame(self.notebook, bg="#242933")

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
            lb = tk.Listbox(tab, bg="#2E3440", fg="#ECEFF4", selectbackground="#4C566A",
                            font=("Helvetica", 10), relief=tk.FLAT, bd=0)
            lb.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)
            self.listboxes[level] = lb

        # === 底部：语音 / 自然语言极简对话 Dock ===
        self.dock_frame = tk.Frame(self.root, bg="#2E3440", height=48)
        self.dock_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=10, pady=(0, 8))

        tk.Label(self.dock_frame, text="🎙️ 对话倾诉口:", font=("Helvetica", 10, "bold"), fg="#88C0D0", bg="#2E3440").pack(side=tk.LEFT, padx=(10, 4), pady=6)

        self.dock_entry = tk.Entry(self.dock_frame, font=("Helvetica", 11), bg="#3B4252", fg="#ECEFF4",
                                   insertbackground="#ECEFF4", relief=tk.FLAT)
        self.dock_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4, pady=6)
        self.dock_entry.bind("<Return>", lambda e: self._on_intake_submit())

        submit_btn = tk.Button(self.dock_frame, text="智能分拣 ⏎", font=("Helvetica", 10, "bold"),
                               bg="#81A1C1", fg="#2E3440", relief=tk.FLAT, command=self._on_intake_submit)
        submit_btn.pack(side=tk.RIGHT, padx=8, pady=6)

    def _setup_capsule_ui(self):
        """方案 C 专属：灵动胶囊轻量条 (Dynamic Capsule Bar)"""
        # 左侧：微型呼吸状态指示灯与倒计时
        left_box = tk.Frame(self.capsule_bar, bg="#181A20")
        left_box.pack(side=tk.LEFT, padx=10, pady=6)

        self.capsule_status_light = tk.Label(left_box, text="●", font=("Helvetica", 14), fg="#A3BE8C", bg="#181A20")
        self.capsule_status_light.pack(side=tk.LEFT, padx=(2, 6))

        self.capsule_time_lbl = tk.Label(left_box, text="25:00", font=("Helvetica", 14, "bold"), fg="#ECEFF4", bg="#181A20")
        self.capsule_time_lbl.pack(side=tk.LEFT, padx=4)

        self.capsule_status_tag = tk.Label(left_box, text="IDLE", font=("Helvetica", 8, "bold"), fg="#A3BE8C", bg="#242933", padx=5, pady=1)
        self.capsule_status_tag.pack(side=tk.LEFT, padx=6)

        # 中间：当前轮转灵感微型跑马灯条 (Ticker)
        mid_box = tk.Frame(self.capsule_bar, bg="#242933", padx=8, pady=3)
        mid_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8, pady=6)

        tk.Label(mid_box, text="💡", font=("Helvetica", 10), bg="#242933", fg="#EBCB8B").pack(side=tk.LEFT, padx=(2, 4))
        self.capsule_idea_lbl = tk.Label(mid_box, text="等待灵感轮转...", font=("Helvetica", 9), fg="#D8DEE9", bg="#242933", anchor="w")
        self.capsule_idea_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 胶囊快捷控制按钮组
        right_box = tk.Frame(self.capsule_bar, bg="#181A20")
        right_box.pack(side=tk.RIGHT, padx=10, pady=6)

        self.capsule_start_btn = tk.Button(right_box, text="▶ 开始", font=("Helvetica", 9, "bold"), bg="#A3BE8C", fg="#2E3440",
                                           relief=tk.FLAT, padx=6, command=self._toggle_timer)
        self.capsule_start_btn.pack(side=tk.LEFT, padx=3)

        tk.Button(right_box, text="⇄ 换点子", font=("Helvetica", 8), bg="#434C5E", fg="#ECEFF4",
                  relief=tk.FLAT, padx=4, command=self._next_idea_carousel).pack(side=tk.LEFT, padx=3)

        tk.Button(right_box, text="展开看板 ↗", font=("Helvetica", 8, "bold"), bg="#5E81AC", fg="#ECEFF4",
                  relief=tk.FLAT, padx=6, command=self.toggle_board_panel).pack(side=tk.LEFT, padx=3)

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

    def apply_theme(self, theme_id: str):
        self.current_theme = get_theme(theme_id)
        t = self.current_theme
        self.root.title(f"🍅 Agent Tomato Clock · {t.name}")
        self.root.configure(bg=t.bg_root)
        self.top_bar.configure(bg=t.bg_surface)
        self.main_container.configure(bg=t.bg_root)
        self.left_pomo_frame.configure(bg=t.bg_card)
        self.time_display.configure(fg=t.fg_primary, bg=t.bg_card, font=(t.font_mono, 42, "bold"))
        self.status_badge.configure(bg=t.bg_card_inner, fg=t.accent_idle)
        self.capsule_bar.configure(bg=t.capsule_bg)
        self.dock_frame.configure(bg=t.bg_surface)
        self.theme_btn.configure(text=f"🎨 {t.name_en}")
        self.set_window_alpha(t.window_alpha)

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
        self.pin_btn.config(text=f"📌 悬浮置顶: {status_str}", bg="#5E81AC" if self.always_on_top else "#4C566A")

    def _init_default_data(self):
        if not self.board.get_all_items():
            self.board.add_item(HorizonLevel.TODAY, "和 Agent 对齐 Game Idea (每10分钟去 WorkBuddy Check 一次)", status=ItemStatus.IN_PROGRESS)
            self.board.add_item(HorizonLevel.WEEK, "跑通桌面端番茄钟 MVP 闭环", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.MONTH, "实现人机协同多 Agent 自动化节律体系", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.BLOCKER, "等待 Agent 脑暴满意的 Game Idea (不满则继续)", status=ItemStatus.WAITING_AGENT)
        self._refresh_board_ui()
        self._update_mini_carousel()

    def _refresh_board_ui(self):
        for level, lb in self.listboxes.items():
            lb.delete(0, tk.END)
            items = self.board.get_items(level)
            for it in items:
                status_icon = "⏳" if it.status == ItemStatus.IN_PROGRESS else ("✅" if it.status == ItemStatus.DONE else "⭕")
                if it.status == ItemStatus.WAITING_AGENT:
                    status_icon = "🤖"
                lb.insert(tk.END, f"{status_icon} [{it.status.value}] {it.title}")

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
            self.start_btn.config(text="⏸ 暂停", bg="#EBCB8B")
            if hasattr(self, "capsule_start_btn"):
                self.capsule_start_btn.config(text="⏸ 暂停", bg="#EBCB8B")
            self.voice.speak("专注开始，保持心流，Agent 会在十分钟后提醒你核对进展。")
        else:
            self.timer.pause()
            self.start_btn.config(text="▶ 继续", bg="#A3BE8C")
            if hasattr(self, "capsule_start_btn"):
                self.capsule_start_btn.config(text="▶ 继续", bg="#A3BE8C")

    def _reset_timer(self):
        self.timer.reset()
        self.start_btn.config(text="▶ 开始", bg="#A3BE8C")
        if hasattr(self, "capsule_start_btn"):
            self.capsule_start_btn.config(text="▶ 开始", bg="#A3BE8C")
        self.time_display.config(text="25:00")
        if hasattr(self, "capsule_time_lbl"):
            self.capsule_time_lbl.config(text="25:00")
        self.status_badge.config(text="IDLE · 待命", bg="#2E3440")
        if hasattr(self, "capsule_status_tag"):
            self.capsule_status_tag.config(text="IDLE", fg="#A3BE8C")
            self.capsule_status_light.config(fg="#A3BE8C")

    def _on_timer_event(self, event: TimerEvent, payload: dict):
        if event == TimerEvent.ON_TICK:
            rem = payload["remaining_seconds"]
            mins, secs = divmod(rem, 60)
            time_str = f"{mins:02d}:{secs:02d}"
            self.root.after(0, lambda: self.time_display.config(text=time_str))
            if hasattr(self, "capsule_time_lbl"):
                self.root.after(0, lambda: self.capsule_time_lbl.config(text=time_str))
        elif event == TimerEvent.ON_STATE_CHANGE:
            st = payload["state"]
            self.root.after(0, lambda: self.status_badge.config(text=f"{st.value}"))
            if hasattr(self, "capsule_status_tag"):
                color = "#A3BE8C" if st == TimerState.FOCUS else ("#EBCB8B" if st == TimerState.PAUSED else "#88C0D0")
                self.root.after(0, lambda: self.capsule_status_tag.config(text=st.value, fg=color))
                self.root.after(0, lambda: self.capsule_status_light.config(fg=color))
        elif event == TimerEvent.ON_INTERVAL_CHECK:
            self.root.after(0, self._handle_interval_check, payload)
        elif event == TimerEvent.ON_SESSION_COMPLETE:
            count = self.timer.completed_pomodoros
            self.root.after(0, lambda: self.count_lbl.config(text=f"今日完成: {count} 个番茄"))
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
            f"Agent 意图分析已完成，请确认是否入库：\n\n"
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

    def _ticker_loop(self):
        while self.running:
            time.sleep(1)
            self.timer.tick(1)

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
    run_app()
