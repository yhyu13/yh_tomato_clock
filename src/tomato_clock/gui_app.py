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

class AgentTomatoApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🍅 Agent Tomato Clock · 智能节拍与吞吐番茄钟")
        self.root.geometry("880x620")
        self.root.minsize(420, 520)

        # 核心引擎实例化
        self.timer = TimerEngine(focus_minutes=25, short_break_minutes=5, interval_check_minutes=10)
        self.board = BoardEngine()
        self.briefing = BriefingEngine(self.board)
        self.voice = VoiceService()
        self.parser = IntakeParser()

        # 界面状态
        self.compact_mode = False
        self.timer.subscribe(self._on_timer_event)

        self._setup_ui()
        self._init_default_data()

        # 启动后台秒级时钟驱动
        self.running = True
        self.ticker_thread = threading.Thread(target=self._ticker_loop, daemon=True)
        self.ticker_thread.start()

    def _setup_ui(self):
        # 整体暗色/护眼工业风格调
        self.root.configure(bg="#1E1E24")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#1E1E24")
        style.configure("TLabel", background="#1E1E24", foreground="#ECEFF4", font=("Helvetica", 11))
        style.configure("TButton", font=("Helvetica", 10, "bold"), background="#3B4252", foreground="#ECEFF4")

        # 顶部工具栏
        top_bar = tk.Frame(self.root, bg="#2E3440", height=42)
        top_bar.pack(fill=tk.X, side=tk.TOP)

        title_lbl = tk.Label(top_bar, text="🍅 AGENT TOMATO CLOCK", font=("Helvetica", 13, "bold"), fg="#88C0D0", bg="#2E3440")
        title_lbl.pack(side=tk.LEFT, padx=16, pady=8)

        # 简报快速触发按钮组
        btn_box = tk.Frame(top_bar, bg="#2E3440")
        btn_box.pack(side=tk.RIGHT, padx=12)

        tk.Button(btn_box, text="📢 整点小结", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.HOURLY)).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_box, text="🌅 上午报", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.MORNING)).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_box, text="🌙 晚报盘点", bg="#434C5E", fg="#ECEFF4", relief=tk.FLAT,
                  command=lambda: self.trigger_briefing(BriefingType.EVENING)).pack(side=tk.LEFT, padx=4)
        
        self.toggle_btn = tk.Button(btn_box, text="⇄ 折叠看板", bg="#5E81AC", fg="#ECEFF4", relief=tk.FLAT,
                                    command=self.toggle_board_panel)
        self.toggle_btn.pack(side=tk.LEFT, padx=8)

        # 主工作区：左侧传统番茄钟 + 右侧四级吞吐看板
        self.main_container = tk.Frame(self.root, bg="#1E1E24")
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)

        # === 左侧：传统经典圆形/倒计时番茄钟 ===
        self.left_pomo_frame = tk.Frame(self.main_container, bg="#242933", width=340, relief=tk.GROOVE, bd=1)
        self.left_pomo_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 8), expand=False)
        self.left_pomo_frame.pack_propagate(False)

        pomo_title = tk.Label(self.left_pomo_frame, text="专注节拍盘", font=("Helvetica", 12, "bold"), fg="#D8DEE9", bg="#242933")
        pomo_title.pack(pady=(16, 6))

        self.status_badge = tk.Label(self.left_pomo_frame, text="IDLE · 等待开工", font=("Helvetica", 10), fg="#A3BE8C", bg="#2E3440", padx=10, pady=4)
        self.status_badge.pack(pady=4)

        # 核心数字倒计时
        self.time_display = tk.Label(self.left_pomo_frame, text="25:00", font=("Helvetica", 44, "bold"), fg="#ECEFF4", bg="#242933")
        self.time_display.pack(pady=(16, 12))

        # 10 分钟 Agent 节拍指示器
        self.cadence_lbl = tk.Label(self.left_pomo_frame, text="⏳ Agent 节拍: 每 10min 检查一次", font=("Helvetica", 9), fg="#81A1C1", bg="#242933")
        self.cadence_lbl.pack(pady=4)

        # 番茄计数
        self.count_lbl = tk.Label(self.left_pomo_frame, text="今日完成: 0 个番茄", font=("Helvetica", 10), fg="#EBCB8B", bg="#242933")
        self.count_lbl.pack(pady=8)

        # 控制按钮
        pomo_ctrl = tk.Frame(self.left_pomo_frame, bg="#242933")
        pomo_ctrl.pack(pady=12)

        self.start_btn = tk.Button(pomo_ctrl, text="▶ 开始专注", font=("Helvetica", 11, "bold"), bg="#A3BE8C", fg="#2E3440",
                                   width=10, relief=tk.FLAT, command=self._toggle_timer)
        self.start_btn.pack(side=tk.LEFT, padx=6)

        reset_btn = tk.Button(pomo_ctrl, text="↺ 重置", font=("Helvetica", 11), bg="#4C566A", fg="#ECEFF4",
                              width=8, relief=tk.FLAT, command=self._reset_timer)
        reset_btn.pack(side=tk.LEFT, padx=6)

        # 模拟“立即去 WorkBuddy Check 一次”按钮
        check_now_btn = tk.Button(self.left_pomo_frame, text="🔍 立即与 Agent 对齐 Check", font=("Helvetica", 10),
                                  bg="#88C0D0", fg="#2E3440", relief=tk.FLAT, command=self._manual_check_agent)
        check_now_btn.pack(pady=(12, 0), padx=20, fill=tk.X)

        # === 右侧：四级看板与阻塞点区 ===
        self.right_board_frame = tk.Frame(self.main_container, bg="#242933", relief=tk.GROOVE, bd=1)
        self.right_board_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        board_header = tk.Frame(self.right_board_frame, bg="#2E3440")
        board_header.pack(fill=tk.X)
        tk.Label(board_header, text="📋 AGENT 任务看板 (吃掉死清单 · 沉淀阻塞点)", font=("Helvetica", 11, "bold"),
                 fg="#D8DEE9", bg="#2E3440", pady=8).pack(side=tk.LEFT, padx=12)

        # 四个子面板：今日任务、本周阶段、本月里程碑、阻塞点决策树
        self.notebook = ttk.Notebook(self.right_board_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self.tab_today = tk.Frame(self.notebook, bg="#242933")
        self.tab_week = tk.Frame(self.notebook, bg="#242933")
        self.tab_month = tk.Frame(self.notebook, bg="#242933")
        self.tab_blocker = tk.Frame(self.notebook, bg="#242933")

        self.notebook.add(self.tab_today, text=" 今日任务 (Tasklist) ")
        self.notebook.add(self.tab_week, text=" 本周阶段 (Phase) ")
        self.notebook.add(self.tab_month, text=" 本月目标 (Milestone) ")
        self.notebook.add(self.tab_blocker, text=" ⚠️ 阻塞点与决策树 ")

        self.listboxes = {}
        for level, tab in [
            (HorizonLevel.TODAY, self.tab_today),
            (HorizonLevel.WEEK, self.tab_week),
            (HorizonLevel.MONTH, self.tab_month),
            (HorizonLevel.BLOCKER, self.tab_blocker),
        ]:
            lb = tk.Listbox(tab, bg="#2E3440", fg="#ECEFF4", selectbackground="#4C566A",
                            font=("Helvetica", 10), relief=tk.FLAT, bd=0)
            lb.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)
            self.listboxes[level] = lb

        # === 底部：语音 / 自然语言极简对话 Dock ===
        dock_frame = tk.Frame(self.root, bg="#2E3440", height=48)
        dock_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=12, pady=(0, 10))

        tk.Label(dock_frame, text="🎙️ 对话倾诉口:", font=("Helvetica", 10, "bold"), fg="#88C0D0", bg="#2E3440").pack(side=tk.LEFT, padx=(12, 6), pady=8)

        self.dock_entry = tk.Entry(dock_frame, font=("Helvetica", 11), bg="#3B4252", fg="#ECEFF4",
                                   insertbackground="#ECEFF4", relief=tk.FLAT)
        self.dock_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6, pady=8)
        self.dock_entry.bind("<Return>", lambda e: self._on_intake_submit())

        submit_btn = tk.Button(dock_frame, text="整理分拣 ⏎", font=("Helvetica", 10, "bold"),
                               bg="#81A1C1", fg="#2E3440", relief=tk.FLAT, command=self._on_intake_submit)
        submit_btn.pack(side=tk.RIGHT, padx=10, pady=8)

    def _init_default_data(self):
        # 若看板为空，初始化用户原始需求作为样板
        if not self.board.get_all_items():
            self.board.add_item(HorizonLevel.TODAY, "和 Agent 对齐 Game Idea (每10分钟去 WorkBuddy Check 一次)", status=ItemStatus.IN_PROGRESS)
            self.board.add_item(HorizonLevel.WEEK, "跑通桌面端番茄钟 MVP 闭环", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.MONTH, "实现人机协同多 Agent 自动化节律体系", status=ItemStatus.PENDING)
            self.board.add_item(HorizonLevel.BLOCKER, "等待 Agent 脑暴满意的 Game Idea (不满则继续)", status=ItemStatus.WAITING_AGENT)
        self._refresh_board_ui()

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
        if self.compact_mode:
            self.right_board_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
            self.toggle_btn.config(text="⇄ 折叠看板")
            self.compact_mode = False
            self.root.geometry("880x620")
        else:
            self.right_board_frame.pack_forget()
            self.toggle_btn.config(text="⇄ 展开看板")
            self.compact_mode = True
            self.root.geometry("380x560")

    def _toggle_timer(self):
        if self.timer.state in (TimerState.IDLE, TimerState.PAUSED):
            self.timer.start()
            self.start_btn.config(text="⏸ 暂停", bg="#EBCB8B")
            self.voice.speak("专注开始，保持心流，Agent 会在十分钟后提醒你核对进展。")
        else:
            self.timer.pause()
            self.start_btn.config(text="▶ 继续", bg="#A3BE8C")

    def _reset_timer(self):
        self.timer.reset()
        self.start_btn.config(text="▶ 开始专注", bg="#A3BE8C")
        self.time_display.config(text="25:00")
        self.status_badge.config(text="IDLE · 等待开工", bg="#2E3440")

    def _on_timer_event(self, event: TimerEvent, payload: dict):
        if event == TimerEvent.ON_TICK:
            rem = payload["remaining_seconds"]
            mins, secs = divmod(rem, 60)
            self.root.after(0, lambda: self.time_display.config(text=f"{mins:02d}:{secs:02d}"))
        elif event == TimerEvent.ON_STATE_CHANGE:
            st = payload["state"]
            self.root.after(0, lambda: self.status_badge.config(text=f"{st.value}"))
        elif event == TimerEvent.ON_INTERVAL_CHECK:
            # 10 分钟锚点事件！
            self.root.after(0, self._handle_interval_check, payload)
        elif event == TimerEvent.ON_SESSION_COMPLETE:
            count = self.timer.completed_pomodoros
            self.root.after(0, lambda: self.count_lbl.config(text=f"今日完成: {count} 个番茄"))
            self.voice.speak("恭喜完成一个番茄钟！稍事休息，准备迎接下一个阶段。")

    def _handle_interval_check(self, payload: dict):
        elapsed = payload.get("elapsed_minutes", 10)
        self.voice.speak(f"节拍提醒：专注已进行 {elapsed} 分钟。请看一眼 WorkBuddy，对齐最新的创意或任务。")
        # 弹窗询问满意度
        res = messagebox.askyesno(
            "🤖 Agent 协同节拍 (10min 检查)",
            f"已专注 {elapsed} 分钟！\n\n请前往 WorkBuddy 检查 Agent 当前产出：\n对当下的结果满意吗？\n\n- 点击【是】：沉淀该想法并标记推进\n- 点击【否】：通知 Agent 继续脑暴"
        )
        if res:
            self.board.add_item(HorizonLevel.TODAY, f"沉淀已认可的成果 (第{elapsed}分钟对齐)", status=ItemStatus.DONE)
            self.voice.speak("太棒了！已为你沉淀该成果。")
        else:
            self.board.add_item(HorizonLevel.BLOCKER, f"第{elapsed}分钟反馈不满意，Agent 继续探索中", status=ItemStatus.WAITING_AGENT)
            self.voice.speak("已记录。Agent 会继续深度脑暴与探索。")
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
        messagebox.showinfo(brief.title, f"{brief.markdown_summary}\n\n🎙️ 口播解说：\n{brief.spoken_script}")

    def _on_intake_submit(self):
        text = self.dock_entry.get().strip()
        if not text:
            return
        result = self.parser.parse(text)
        item = self.board.add_item(result.suggested_level, result.clean_title, status=ItemStatus.IN_PROGRESS)
        
        if result.has_agent_blocker:
            self.board.add_item(HorizonLevel.BLOCKER, result.blocker_description, status=ItemStatus.WAITING_AGENT)

        if result.interval_check_minutes:
            self.timer.interval_check_minutes = result.interval_check_minutes
            self.cadence_lbl.config(text=f"⏳ Agent 节拍: 每 {result.interval_check_minutes}min 检查一次")

        self.dock_entry.delete(0, tk.END)
        self._refresh_board_ui()
        self.voice.speak(f"已为你整理并归入看板，节拍器已就绪。")

    def _ticker_loop(self):
        while self.running:
            time.sleep(1)
            self.timer.tick(1)

def run_app():
    root = tk.Tk()
    app = AgentTomatoApp(root)
    root.mainloop()

if __name__ == "__main__":
    run_app()
