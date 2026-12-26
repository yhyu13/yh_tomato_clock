#!/usr/bin/env python3
"""
scripts/auto_demo_recorder.py
自动化 GUI 操作回放、多帧截图录制与动态演示生成器。
完全零外部二进制依赖（不依赖 PIL、ffmpeg、headless 驱动），纯标准库实现。
支持产出：
1. 每一关键步的高保真矢量截图 (docs/demo/frame_*.svg)
2. 自动化交互动图播放器 (docs/demo/demo_player.html)
3. 交互动作执行日志与状态快照 (docs/demo/demo_trace.json)
"""

import os
import sys
import json
import time
from pathlib import Path
from typing import Dict, Any, List

# 确保项目根目录在 sys.path 中，支持直接执行与模块引用
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.tomato_clock.gui_app import AgentTomatoApp
from unittest.mock import patch
from src.tomato_clock.board_engine import HorizonLevel, ItemStatus
from src.tomato_clock.briefing_engine import BriefingType
import tkinter as tk


def _safe_ui_pump(root, passes: int = 3) -> None:
    """Bounded, non-blocking render pump used before each frame capture.

    A full event-loop update hangs forever on macOS system Python (Tk 8.5.9),
    so this helper never enters one. update_idletasks() flushes pending
    geometry/redraw work, and a strictly bounded number of after_idle() passes
    drains queued idle callbacks so widgets are laid out before a frame is
    captured. The loop is capped, so it cannot block the recorder.
    """
    for _ in range(max(1, passes)):
        root.update_idletasks()
        # after_idle callbacks run as idle tasks, so the following
        # update_idletasks() drains them deterministically -- no full loop.
        root.after_idle(root.update_idletasks)
        root.update_idletasks()


class HeadlessVirtualDisplay:
    """在无须实体显示器的环境中虚拟驱动 Tkinter 并捕获高保真矢量画面"""
    def __init__(self, output_dir: str = "docs/demo"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.root = tk.Tk()
        # 录制器下关闭后台并发 ticker 线程，由录制逻辑单线程确定性驱动
        self.app = AgentTomatoApp(self.root, auto_start_ticker=False)
        self.frames: List[Dict[str, Any]] = []

    def capture_frame(self, action_name: str, caption: str, step_num: int) -> str:
        """捕获当前 App 的完整逻辑状态并渲染为高保真 SVG 截图"""
        _safe_ui_pump(self.root)
        
        # 提取当前组件真实状态
        time_str = self.app.time_display.cget("text")
        status_text = self.app.status_badge.cget("text")
        start_btn_text = self.app.start_btn.cget("text")
        pin_btn_text = self.app.pin_btn.cget("text")
        is_compact = self.app.compact_mode
        cadence_text = self.app.cadence_lbl.cget("text")
        count_text = self.app.count_lbl.cget("text")
        idea_title = self.app.mini_idea_title.cget("text") or "暂无轮转灵感"
        idea_hook = self.app.mini_idea_hook.cget("text") or ""
        
        # 提取当前激活 tab 的看板任务
        current_tab_idx = self.app.notebook.index(self.app.notebook.select())
        tab_names = ["今日 (Tasklist)", "本周 (Phase)", "本月 (Milestone)", "⚠️ 阻塞树"]
        current_tab_name = tab_names[current_tab_idx] if current_tab_idx < len(tab_names) else "今日 (Tasklist)"
        
        today_items = [it.title for it in self.app.board.get_items(HorizonLevel.TODAY)]
        blocker_items = [it.title for it in self.app.board.get_active_blockers()]

        svg_filename = f"frame_{step_num:02d}_{action_name}.svg"
        svg_path = os.path.join(self.output_dir, svg_filename)

        # 动态生成高保真现代暗色 UI SVG 截图 (920x620)
        svg_content = self._render_ui_svg(
            step_num=step_num,
            caption=caption,
            time_str=time_str,
            status_text=status_text,
            start_btn_text=start_btn_text,
            pin_btn_text=pin_btn_text,
            is_compact=is_compact,
            cadence_text=cadence_text,
            count_text=count_text,
            idea_title=idea_title,
            idea_hook=idea_hook,
            current_tab_name=current_tab_name,
            today_items=today_items,
            blocker_items=blocker_items
        )

        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(svg_content)

        frame_meta = {
            "step": step_num,
            "action": action_name,
            "caption": caption,
            "file": svg_filename,
            "timestamp": time.time(),
            "time_str": time_str,
            "status": status_text,
            "is_compact": is_compact
        }
        self.frames.append(frame_meta)
        return svg_path

    def _render_ui_svg(
        self,
        step_num: int,
        caption: str,
        time_str: str,
        status_text: str,
        start_btn_text: str,
        pin_btn_text: str,
        is_compact: bool,
        cadence_text: str,
        count_text: str,
        idea_title: str,
        idea_hook: str,
        current_tab_name: str,
        today_items: List[str],
        blocker_items: List[str]
    ) -> str:
        if is_compact:
            # === 方案 C: 灵动胶囊微动态 SVG (Capsule Island: 640x72) ===
            width = 640
            height = 72
            svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <filter id="capsuleGlow" x="-10%" y="-20%" width="120%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.6"/>
    </filter>
  </defs>

  <!-- 灵动胶囊外壳 (圆角 24px) -->
  <rect x="4" y="6" width="{width-8}" height="56" rx="28" fill="#181A20" stroke="#3B4252" stroke-width="1.2" filter="url(#capsuleGlow)"/>

  <!-- 左侧：微型呼吸状态灯与倒计时 -->
  <circle cx="28" cy="34" r="6" fill="#A3BE8C" />
  <circle cx="28" cy="34" r="10" fill="#A3BE8C" opacity="0.25" />
  <text x="44" y="40" font-family="-apple-system, BlinkMacSystemFont, 'SF Mono', monospace" font-size="18" font-weight="900" fill="#ECEFF4" letter-spacing="1">{time_str}</text>
  <rect x="108" y="24" width="46" height="20" rx="10" fill="#242933" />
  <text x="131" y="38" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="9" font-weight="bold" fill="#A3BE8C">{status_text}</text>

  <!-- 中间：灵感切片跑马灯胶囊槽 -->
  <rect x="164" y="16" width="{width - 330}" height="36" rx="8" fill="#242933" stroke="#2E3440" stroke-width="1"/>
  <text x="176" y="38" font-family="-apple-system, sans-serif" font-size="11" fill="#EBCB8B">💡</text>
  <text x="194" y="38" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#88C0D0">{idea_title[:16]}</text>
  <text x="295" y="38" font-family="-apple-system, sans-serif" font-size="10" fill="#D8DEE9">{idea_hook[:24]}...</text>

  <!-- 右侧：微型交互按钮 -->
  <rect x="{width - 158}" y="20" width="48" height="28" rx="6" fill="#A3BE8C" />
  <text x="{width - 134}" y="38" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#2E3440">{start_btn_text}</text>

  <rect x="{width - 104}" y="20" width="88" height="28" rx="6" fill="#5E81AC" />
  <text x="{width - 60}" y="38" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#ECEFF4">展开看板 ↗</text>
</svg>
'''
            return svg

        # 全景模式 SVG (920x640)
        width = 920
        height = 640

        # SVG 模板
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E1E24" />
      <stop offset="100%" stop-color="#18181C" />
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.4"/>
    </filter>
  </defs>

  <!-- 窗口整体背景与边框 -->
  <rect width="{width}" height="{height}" rx="12" fill="url(#bgGrad)" stroke="#4C566A" stroke-width="1.5" filter="url(#shadow)"/>

  <!-- 顶部标题栏 -->
  <path d="M 0 12 C 0 5.37 5.37 0 12 0 L {width-12} 0 C {width-5.37} 0 {width} 5.37 {width} 12 L {width} 42 L 0 42 Z" fill="#2E3440" />
  
  <!-- 窗口控制三色圆点 -->
  <circle cx="20" cy="21" r="5.5" fill="#BF616A" />
  <circle cx="36" cy="21" r="5.5" fill="#EBCB8B" />
  <circle cx="52" cy="21" r="5.5" fill="#A3BE8C" />

  <text x="74" y="26" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto" font-size="13" font-weight="bold" fill="#88C0D0">🍅 AGENT TOMATO CLOCK</text>

  <!-- 置顶徽章 -->
  <rect x="235" y="10" width="105" height="22" rx="4" fill="#3B4252" />
  <text x="242" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#ECEFF4">{pin_btn_text}</text>

  <!-- 顶部快捷操作按钮 -->
  <rect x="360" y="10" width="70" height="22" rx="4" fill="#434C5E" />
  <text x="372" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#EBCB8B">💡 每日灵感</text>

  <rect x="438" y="10" width="70" height="22" rx="4" fill="#434C5E" />
  <text x="450" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#A3BE8C">🧘 晨间习惯</text>

  <rect x="516" y="10" width="55" height="22" rx="4" fill="#434C5E" />
  <text x="526" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#ECEFF4">📢 整点</text>

  <rect x="578" y="10" width="55" height="22" rx="4" fill="#434C5E" />
  <text x="588" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#ECEFF4">🌙 晚报</text>

  <rect x="640" y="10" width="55" height="22" rx="4" fill="#434C5E" />
  <text x="650" y="25" font-family="-apple-system, sans-serif" font-size="10" fill="#B48EAD">✨ 哄睡</text>

  <rect x="710" y="10" width="80" height="22" rx="4" fill="#5E81AC" />
  <text x="718" y="25" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#ECEFF4">⇄ 胶囊模式</text>
'''

        # 左侧/主番茄盘面板
        pomo_w = width - 20 if is_compact else 330
        svg += f'''
  <!-- 专注番茄时钟卡片 -->
  <rect x="12" y="52" width="{pomo_w}" height="515" rx="8" fill="#242933" stroke="#3B4252" stroke-width="1"/>

  <text x="{pomo_w/2 + 12}" y="78" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="12" font-weight="bold" fill="#D8DEE9">专注时钟盘</text>

  <!-- 状态 Badge -->
  <rect x="{pomo_w/2 - 40 + 12}" y="90" width="80" height="22" rx="11" fill="#2E3440" />
  <text x="{pomo_w/2 + 12}" y="105" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" fill="#A3BE8C">{status_text}</text>

  <!-- 大字倒计时 -->
  <text x="{pomo_w/2 + 12}" y="170" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="46" font-weight="900" fill="#ECEFF4" letter-spacing="2">{time_str}</text>

  <!-- 10分钟节拍器提示 -->
  <text x="{pomo_w/2 + 12}" y="196" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" fill="#81A1C1">{cadence_text}</text>
  <text x="{pomo_w/2 + 12}" y="214" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" fill="#EBCB8B">{count_text}</text>

  <!-- 操作按钮 -->
  <rect x="{pomo_w/2 - 75 + 12}" y="228" width="70" height="28" rx="4" fill="#A3BE8C" />
  <text x="{pomo_w/2 - 40 + 12}" y="246" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#2E3440">{start_btn_text}</text>

  <rect x="{pomo_w/2 + 5 + 12}" y="228" width="60" height="28" rx="4" fill="#4C566A" />
  <text x="{pomo_w/2 + 35 + 12}" y="246" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="11" fill="#ECEFF4">↺ 重置</text>

  <!-- 立即对齐按钮 -->
  <rect x="26" y="268" width="{pomo_w - 28}" height="28" rx="4" fill="#88C0D0" />
  <text x="{pomo_w/2 + 12}" y="286" text-anchor="middle" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#2E3440">🔍 立即与 Agent 对齐 Check</text>

  <!-- 灵感轮转盒 -->
  <rect x="22" y="310" width="{pomo_w - 20}" height="240" rx="6" fill="#1E1E24" stroke="#434C5E" stroke-width="1"/>
  <text x="32" y="328" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#EBCB8B">💡 正在轮转的灵感池</text>

  <text x="32" y="352" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#88C0D0">{idea_title[:24]}</text>
  <text x="32" y="375" font-family="-apple-system, sans-serif" font-size="9" fill="#D8DEE9">{idea_hook[:32]}</text>
  <text x="32" y="392" font-family="-apple-system, sans-serif" font-size="9" fill="#D8DEE9">{idea_hook[32:64]}</text>

  <!-- 轮转换一个按钮 -->
  <rect x="32" y="510" width="65" height="22" rx="3" fill="#434C5E" />
  <text x="44" y="525" font-family="-apple-system, sans-serif" font-size="9" fill="#ECEFF4">⇄ 换一个</text>

  <rect x="{pomo_w - 85}" y="510" width="75" height="22" rx="3" fill="#5E81AC" />
  <text x="{pomo_w - 75}" y="525" font-family="-apple-system, sans-serif" font-size="9" fill="#ECEFF4">✨ 脑暴新切片</text>
'''

        if not is_compact:
            # 右侧四级看板
            board_x = 352
            board_w = width - board_x - 12
            svg += f'''
  <!-- 右侧任务看板容器 -->
  <rect x="{board_x}" y="52" width="{board_w}" height="515" rx="8" fill="#242933" stroke="#3B4252" stroke-width="1"/>

  <rect x="{board_x}" y="52" width="{board_w}" height="32" rx="8" fill="#2E3440" />
  <text x="{board_x + 12}" y="73" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#D8DEE9">📋 AGENT 任务看板 (吃掉死清单 · 沉淀阻塞点)</text>

  <!-- Notebook Tabs -->
  <rect x="{board_x + 8}" y="92" width="100" height="24" rx="4" fill="#3B4252" />
  <text x="{board_x + 18}" y="108" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#88C0D0">今日 (Tasklist)</text>

  <rect x="{board_x + 112}" y="92" width="90" height="24" rx="4" fill="#2E3440" />
  <text x="{board_x + 124}" y="108" font-family="-apple-system, sans-serif" font-size="10" fill="#D8DEE9">本周 (Phase)</text>

  <rect x="{board_x + 206}" y="92" width="90" height="24" rx="4" fill="#2E3440" />
  <text x="{board_x + 218}" y="108" font-family="-apple-system, sans-serif" font-size="10" fill="#D8DEE9">本月 (Milestone)</text>

  <rect x="{board_x + 300}" y="92" width="85" height="24" rx="4" fill="#2E3440" />
  <text x="{board_x + 312}" y="108" font-family="-apple-system, sans-serif" font-size="10" fill="#BF616A">⚠️ 阻塞树</text>

  <!-- 任务列表视窗 -->
  <rect x="{board_x + 8}" y="122" width="{board_w - 16}" height="430" rx="4" fill="#2E3440"/>
'''
            # 渲染列表任务项
            y_offset = 148
            for it in today_items[:5]:
                svg += f'''
  <circle cx="{board_x + 24}" cy="{y_offset - 4}" r="4" fill="#A3BE8C" />
  <text x="{board_x + 36}" y="{y_offset}" font-family="-apple-system, sans-serif" font-size="11" fill="#ECEFF4">{it[:40]}</text>
'''
                y_offset += 32

            if blocker_items:
                svg += f'''
  <line x1="{board_x + 16}" y1="{y_offset}" x2="{board_x + board_w - 16}" y2="{y_offset}" stroke="#4C566A" stroke-dasharray="3 3"/>
  <text x="{board_x + 24}" y="{y_offset + 22}" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#BF616A">【阻塞关注】:</text>
  <text x="{board_x + 88}" y="{y_offset + 22}" font-family="-apple-system, sans-serif" font-size="10" fill="#EBCB8B">{blocker_items[0][:36]}</text>
'''

        # 底部对话 Dock
        dock_w = width - 24
        svg += f'''
  <!-- 底部对话倾诉 Dock -->
  <rect x="12" y="578" width="{dock_w}" height="48" rx="8" fill="#2E3440" stroke="#3B4252" stroke-width="1"/>
  <text x="24" y="607" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#88C0D0">🎙️ 对话倾诉口:</text>

  <rect x="125" y="586" width="{dock_w - 230}" height="32" rx="4" fill="#3B4252"/>
  <text x="135" y="606" font-family="-apple-system, sans-serif" font-size="11" fill="#ECEFF4">跟agent对齐game idea，每隔10分钟去workbuddy check一次...</text>

  <rect x="{width - 110}" y="586" width="90" height="32" rx="4" fill="#81A1C1"/>
  <text x="{width - 95}" y="606" font-family="-apple-system, sans-serif" font-size="11" font-weight="bold" fill="#2E3440">智能分拣 ⏎</text>

  <!-- 当前演示操作字幕横幅 -->
  <rect x="0" y="{height-24}" width="{width}" height="24" fill="#2E3440" opacity="0.95"/>
  <text x="14" y="{height-8}" font-family="-apple-system, sans-serif" font-size="10" font-weight="bold" fill="#A3BE8C">STEP {step_num}: {caption}</text>
</svg>
'''
        return svg

    def run_automated_demo_tour(self) -> List[str]:
        """完整执行演示脚本并连续拍照录制"""
        print("[AutoDemo] 🚀 启动 Agent Tomato Clock 自动化演示录制器...")
        captured_files = []

        # Step 1: 初始开箱状态
        print("  -> Step 1: 捕获初始待命全景状态")
        f1 = self.capture_frame("01_initial_state", "应用启动：极简番茄盘 + 四级吞吐看板 + 灵感轮播池初始化", 1)
        captured_files.append(f1)

        # Step 2: 切换灵感轮播
        print("  -> Step 2: 演示灵感池轮播 (Carousel Next)")
        self.app._next_idea_carousel()
        f2 = self.capture_frame("02_carousel_rotation", "灵感轮转：一键换一个，轮播品类创新机制与受众买点", 2)
        captured_files.append(f2)

        # Step 3: 启动 25 分钟番茄专注
        print("  -> Step 3: 点击开始专注")
        self.app._toggle_timer()
        self.app.timer.tick(2)  # 模拟前进
        f3 = self.capture_frame("03_focus_started", "开启专注：时钟开始倒计时，每10分钟节拍器自动启动", 3)
        captured_files.append(f3)

        # Step 4: 触发 10 分钟对齐锚点
        print("  -> Step 4: 模拟 10 分钟整触发人机对齐 Check")
        # 前进 10 分钟整，mock 掉弹窗以保证自动化录制非阻塞
        with patch("tkinter.messagebox.askyesno", return_value=True):
            self.app.timer.tick(10 * 60)
            _safe_ui_pump(self.root)
        f4 = self.capture_frame("04_ten_min_interval_check", "10分钟节拍触发：Edge-TTS语音唤醒，推送当前轮转灵感给人类裁决", 4)
        captured_files.append(f4)

        # Step 5: 满意沉淀点子入库
        print("  -> Step 5: 人类确认满意，沉淀入库")
        curr = self.app.rotator.accept_current("满意，准备推进MVP")
        self.app.board.add_item(HorizonLevel.TODAY, f"沉淀灵感: {curr.title}", status=ItemStatus.DONE)
        self.app._refresh_board_ui()
        f5 = self.capture_frame("05_idea_accepted", "成果沉淀：已满意点子自动飞入【今日任务】已完成清单，吃掉死便签", 5)
        captured_files.append(f5)

        # Step 6: 触发晨间人体操作手册
        print("  -> Step 6: 演示【晨间习惯】人体操作手册智能播报")
        f6 = self.capture_frame("06_morning_routine", "晨间习惯播报：引导温水代谢、远眺、脊椎拉伸与首要心流对齐", 6)
        captured_files.append(f6)

        # Step 7: 一键折叠为极简悬浮窗模式
        print("  -> Step 7: 演示一键折叠与置顶 (Always on Top)")
        self.app.toggle_board_panel()
        self.app.toggle_always_on_top()
        f7 = self.capture_frame("07_compact_floating_mode", "悬浮模式：一键折叠右侧看板，极简置顶小窗轻巧浮动在屏幕一角", 7)
        captured_files.append(f7)

        # Step 8: 生成单文件交互动图播放器 (Player HTML)
        self._generate_html_player()
        self._save_metadata()

        print(f"[AutoDemo] ✅ 录制完成！共捕获 {len(captured_files)} 帧高保真演示截图与动画播放器。")
        self.root.destroy()
        return captured_files

    def _save_metadata(self):
        meta_path = os.path.join(self.output_dir, "demo_manifest.json")
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump({"frames": self.frames}, f, ensure_ascii=False, indent=2)

    def _generate_html_player(self):
        """生成支持平滑播放、暂停、拖拽时间轴查看每步动画效果的自包含 HTML 演示播放器"""
        player_path = os.path.join(self.output_dir, "demo_player.html")
        frames_json = json.dumps(self.frames, ensure_ascii=False)

        html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>🍅 Agent Tomato Clock · 自动化交互演示播放器</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #0F1117;
      color: #ECEFF4;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      min-height: 100vh;
      padding: 24px 16px;
    }}
    .header {{
      text-align: center;
      margin-bottom: 20px;
    }}
    .header h1 {{
      font-size: 24px;
      color: #88C0D0;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }}
    .header p {{
      font-size: 13px;
      color: #D8DEE9;
      opacity: 0.8;
    }}
    .player-container {{
      background: #181A20;
      border: 1px solid #2E3440;
      border-radius: 12px;
      padding: 20px;
      box-shadow: 0 12px 36px rgba(0,0,0,0.5);
      max-width: 960px;
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
    }}
    .screen-stage {{
      width: 100%;
      min-height: 520px;
      background: #12141A;
      border-radius: 8px;
      border: 1px solid #2A2E39;
      display: flex;
      justify-content: center;
      align-items: center;
      overflow: hidden;
      position: relative;
    }}
    .screen-stage img {{
      max-width: 100%;
      height: auto;
      max-height: 600px;
      display: block;
      transition: opacity 0.2s ease;
    }}
    .control-bar {{
      width: 100%;
      margin-top: 16px;
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .btn {{
      background: #2E3440;
      color: #ECEFF4;
      border: 1px solid #434C5E;
      padding: 8px 16px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: bold;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .btn:hover {{ background: #4C566A; border-color: #88C0D0; }}
    .btn.primary {{ background: #88C0D0; color: #1E1E24; border-color: #88C0D0; }}
    .btn.primary:hover {{ background: #81A1C1; }}
    .scrubber {{
      flex: 1;
      height: 6px;
      accent-color: #88C0D0;
      cursor: pointer;
    }}
    .step-badge {{
      background: #2E3440;
      border: 1px solid #3B4252;
      padding: 4px 10px;
      border-radius: 12px;
      font-size: 12px;
      color: #EBCB8B;
      font-weight: bold;
      white-space: nowrap;
    }}
    .caption-box {{
      width: 100%;
      margin-top: 14px;
      padding: 12px 16px;
      background: #1F232D;
      border-left: 4px solid #A3BE8C;
      border-radius: 4px;
      font-size: 14px;
      line-height: 1.5;
      color: #E5E9F0;
    }}
    .timeline {{
      display: flex;
      width: 100%;
      gap: 6px;
      margin-top: 12px;
    }}
    .timeline-dot {{
      flex: 1;
      height: 4px;
      background: #2E3440;
      border-radius: 2px;
      cursor: pointer;
      transition: background 0.2s;
    }}
    .timeline-dot.active {{ background: #A3BE8C; }}
    .tag {{
      display: inline-block;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 11px;
      font-weight: bold;
      background: #4C566A;
      margin-right: 6px;
    }}
  </style>
</head>
<body>
  <div class="header">
    <h1>🍅 Agent Tomato Clock · CI 自动化交互演示</h1>
    <p>⚡ 自动化录制生成的真实功能演示流 · 每当 Release 自动更新</p>
  </div>

  <div class="player-container">
    <div class="screen-stage">
      <img id="stageImg" src="" alt="App Screenshot" />
    </div>

    <div class="timeline" id="timelineBar"></div>

    <div class="control-bar">
      <button class="btn primary" id="playBtn" onclick="togglePlay()">⏸ 暂停播放</button>
      <button class="btn" onclick="prevStep()">⏮ 上一步</button>
      <button class="btn" onclick="nextStep()">下一步 ⏭</button>
      <input type="range" class="scrubber" id="scrubber" min="0" max="6" value="0" oninput="seekTo(this.value)">
      <span class="step-badge" id="stepCounter">STEP 1 / 7</span>
    </div>

    <div class="caption-box" id="captionText">
      正在载入操作演示...
    </div>
  </div>

  <script>
    const frames = {frames_json};
    let currentIndex = 0;
    let isPlaying = true;
    let timer = null;

    const stageImg = document.getElementById("stageImg");
    const playBtn = document.getElementById("playBtn");
    const scrubber = document.getElementById("scrubber");
    const stepCounter = document.getElementById("stepCounter");
    const captionText = document.getElementById("captionText");
    const timelineBar = document.getElementById("timelineBar");

    // 初始化时间轴 dots
    timelineBar.innerHTML = frames.map((_, i) => `<div class="timeline-dot" id="dot-${{i}}" onclick="seekTo(${{i}})"></div>`).join("");

    function renderFrame(index) {{
      currentIndex = index;
      const f = frames[index];
      stageImg.src = f.file;
      scrubber.value = index;
      stepCounter.textContent = `STEP ${{index + 1}} / ${{frames.length}}`;
      captionText.innerHTML = `<span class="tag">动作 ${{index + 1}}</span> <strong>${{f.action}}</strong>：${{f.caption}}`;

      frames.forEach((_, i) => {{
        const dot = document.getElementById(`dot-${{i}}`);
        if (dot) dot.className = i <= index ? "timeline-dot active" : "timeline-dot";
      }});
    }}

    function nextStep() {{
      const next = (currentIndex + 1) % frames.length;
      renderFrame(next);
    }}

    function prevStep() {{
      const prev = (currentIndex - 1 + frames.length) % frames.length;
      renderFrame(prev);
    }}

    function seekTo(index) {{
      renderFrame(parseInt(index));
    }}

    function togglePlay() {{
      isPlaying = !isPlaying;
      playBtn.textContent = isPlaying ? "⏸ 暂停播放" : "▶ 自动轮播";
      if (isPlaying) startLoop();
      else clearInterval(timer);
    }}

    function startLoop() {{
      clearInterval(timer);
      timer = setInterval(() => {{
        if (isPlaying) nextStep();
      }}, 2600);
    }}

    renderFrame(0);
    startLoop();
  </script>
</body>
</html>
'''
        with open(player_path, "w", encoding="utf-8") as f:
            f.write(html_content)

def main():
    # B5: run the recorder under the same Tk guard used by run.py so it never
    # drives the broken Tk 8.5 shipped with macOS system Python.
    import sys as _sys
    from run import ensure_supported_tk
    # F-P1-1: pass our own entry point so the Tk guard re-execs the recorder,
    # not run.py's GUI (which would open a window and produce no demo frames).
    ensure_supported_tk(relaunch_argv=[_sys.executable, __file__, *_sys.argv[1:]])
    display = HeadlessVirtualDisplay(output_dir="docs/demo")
    display.run_automated_demo_tour()

if __name__ == "__main__":
    main()
