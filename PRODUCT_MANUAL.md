# Agent Tomato Clock · 产品需求—解决方案对照手册 (Product Manual)

这份文档回答一个问题：**当初要的东西，到底交付了什么，怎么证明它真的能用。**

它不是代码清单，也不是按钮说明书，而是一份给人看的交接文档。S0–S4 曾把「43/43 测试全绿」写进结论，本次会话（S5）的独立多模态核验推翻了它（证据见 `docs/spec.md` §1 的 D-01..D-04）。本手册把「需求 → 实现 → 落点 → 验收 → 真实状态」摆在同一张表里，避免再次出现「纸面绿、实际坏」。

## 目的

- 让产品负责人能逐条核对：我的需求落地了吗，证据在哪。
- 让对接人知道每条需求该点哪里、看什么、怎么判定通过。
- 让新工程师按图索骥找到代码落点，而不是靠猜或靠 grep。

## 读者

| 你是谁 | 重点读哪里 |
|---|---|
| 产品负责人 / 需求提出方 | 「目标需求 → 解决方案对照表」「非目标」「当前状态」列 |
| 对接人（liaison） | 「如何验收一个需求」「已知限制与避坑」，并配合 `liaison/EXECUTION_CHECKLIST.md` |
| 新工程师 | 先读本手册建立全局图，再按「代码/文档落点」列跳到技术手册和源码 |

## 阅读顺序

1. 本手册 —— 为什么做 → 做了什么 → 状态如何。
2. `USER_MANUAL.md` —— 终端用户怎么点。
3. `TECHNICAL_MANUAL.md` —— 内部怎么跑。
4. `docs/spec.md` —— 本次会话的契约、任务编号与缺陷硬证据。
5. `HANDOFF.md` / `docs/HANDOFF.md` —— 环境、运维、发布与避坑。

---

## 一、目标需求 → 解决方案对照表

下表逐条对应 seed spec（`.scratch/tomato-clock/spec.md`）提出的目标需求、对齐后的规范（`docs/spec.md`）以及现有交付物。「当前状态」按本次会话的诚实结论填写，不沿用上一轮的「全部完成」说法。

| # | 用户目标需求 | 交付解决方案 | 代码/文档落点 | 验收方式 | 当前状态 |
|---|---|---|---|---|---|
| 1 | 悬浮与极简：窗口能常驻最前，并能收缩成不挡 IDE / 浏览器的灵动胶囊 | 全景时 `root.minsize(380, 500)`；切胶囊动态改 `root.minsize(320, 48)` 并设 `geometry("640x52")`；`root.attributes("-topmost", ...)` 控制置顶 | `src/tomato_clock/gui_app.py`；`USER_MANUAL.md` §一.1；`TECHNICAL_MANUAL.md` §一.7 | 启动后点【胶囊模式】窗口缩为细长条，点回恢复全景；开启【悬浮置顶】后切到其他窗口仍不被遮挡 | 已实现；待 S5 实证复验 |
| 2 | 四级吞吐看板吃掉死清单（今日 / 本周 / 本月 / 阻塞） | `BoardEngine` 用 `HorizonLevel`（`TODAY`/`WEEK`/`MONTH`）加 `BLOCKER` 阻塞树，JSON 原子持久化，提供 `get_active_blockers()` | `src/tomato_clock/board_engine.py`；`tests/test_board_engine.py`；`TECHNICAL_MANUAL.md` §一.2 | 右侧看板可见今日、本周、本月、阻塞四栏；新增条目后重启程序条目仍在 | 已实现；待 S5 实证复验 |
| 3 | 人机在环二次确认（AST 模糊 intake） | `IntakeParser` 用正则/词法抽取节拍、层级与意图，输出 `ParseResult`；GUI 在 `messagebox` 弹窗确认后才原子提交入库 | `src/tomato_clock/intake_parser.py`；`src/tomato_clock/gui_app.py`；`USER_MANUAL.md` §二.1 | 底部 Dock 输入「跟 agent 对齐 game idea，每隔 10 分钟 check 一次」回车 → 弹出确认卡片；点确定才写入看板并设 10 分钟节拍，点取消不写入 | 已实现；待 S5 实证复验 |
| 4 | Edge-TTS 高质量普通话播报 | `VoiceService` 调 `edge-tts` 合成 `zh-CN-XiaoxiaoNeural`，按文本 MD5 缓存，macOS 用 `afplay` 非阻塞播放；异常时降级 `say -v Tingting`。**已修复**：公开 `stop_playback()` 已提供；所有 Popen 句柄（含降级 `say`）由 `RLock` 保护并统一登记，`stop()` 终止后 `wait()` 回收（超时 `kill()`），不再残留重叠音频 | `src/tomato_clock/voice_service.py`；`tests/test_voice_service.py`；`TECHNICAL_MANUAL.md` §一.5 | 触发一次简报能听到普通话；点停止后音频立即停且无重叠 | 已实现（phase-2 B1+B2 修复并验证） |
| 5 | 每 10 分钟对齐 Agent 节拍 | `TimerEngine` 状态机 `IDLE→FOCUS→SHORT_BREAK/LONG_BREAK/PAUSED`，用 `elapsed // (interval*60)` 整数块除法发 `ON_INTERVAL_CHECK`，每个时间块只触发一次 | `src/tomato_clock/timer_engine.py`；`tests/test_timer_engine.py`；`TECHNICAL_MANUAL.md` §一.1 | 点【开始专注】后第 10 分钟弹对齐确认框并发语音；持续 tick 不重复弹同一块 | 已实现；待 S5 实证复验 |
| 6 | 晨间习惯 / 夜间哄睡 | `BriefingEngine` 模板 `MORNING_HABIT`（补水、光照、脊椎拉伸）与 `SLEEP_SOOTHE`（思维卸载、放松引导），另有 `HOURLY`/`MORNING`/`NOON`/`EVENING`。**已实现**：`BriefingScheduler` 由 `AgentTomatoApp._main_thread_tick` 每秒驱动，11:30→上午报、14:00→午后报、18:30→晚报，每天每档只触发一次（可注入时钟测试） | `src/tomato_clock/briefing_engine.py`；`src/tomato_clock/briefing_scheduler.py`；`tests/test_briefing_scheduler.py`；`USER_MANUAL.md` §二.4–5 | 点【晨间习惯】播补水拉伸指引；点【哄睡】播减压助眠指引；到 11:30/14:00/18:30 自动播报且不重复 | 手动播报 + 自动定时均已实现（phase-2 B3 修复并验证） |
| 7 | Game Idea 轮转 | `IdeaRotator` 轮转 Roguelike＋经营机制切片（`GameIdea.hook` 一句话抓手），带 DeepSeek / Agent 灵感 hook；采纳转今日任务，不满意挂阻塞 | `src/tomato_clock/idea_rotator.py`；`tests/test_game_ideas.py`；`WORKBENCH.md` | 点【换一批灵感】列表内容变化；点【采纳此灵感】生成今日任务并语音通知 | 已实现；待 S5 实证复验 |
| 8 | Liquid Glass 主题与透光 | `fancy_themes` 四套预设（`liquid_glass`/`glassmorphic_island`/`cyberpunk_neon`/`pro_studio`）；`wm_attributes("-alpha", alpha)` 透光；`--theme` 启动参数 | `src/tomato_clock/fancy_themes/__init__.py`；`src/tomato_clock/gui_app.py`；`scripts/launcher.py`；`tests/test_liquid_glass.py` | `python3 run.py --theme cyberpunk_neon` 启动后控件背景色确实变为主题色（不是固定 `#242933`）；点【透光】循环 98/92/85/78% | 已交付但 D-01 启动参数失效；S1 已在启动路径补 `apply_theme()` 调用，待截图复验 |
| 9 | 自动化演示与发布证据 | `auto_demo_recorder.py` 回放动作并截 SVG 帧；`demo_player.html` 帧播放器；`mg_showcase_video.html` MG 实机演示 | `scripts/auto_demo_recorder.py`；`docs/demo/demo_player.html`；`docs/demo/mg_showcase_video.html` | 浏览器离线打开两个 HTML 能播放；运行 recorder 能刷新 `docs/demo/frame_*.svg` | 已交付；待复验 |
| 10 | 本次会话修复 D-01..D-04 | 见 `docs/spec.md` §1：D-01 启动时没调 `apply_theme()` → S1 在启动路径补调用；D-02 Tk 8.5 的 `update()` 挂死 → 启动检测 Tk<8.6 直接报可操作错误；D-03 launcher 跟随 shell 的 `python3` → 自动选 Tk≥8.6 解释器；D-04 工作线程调 `root.after()` → 改由 Tk 主循环驱动。附 ≥3 条新回归测试 | `docs/spec.md` §1；S1 任务；`docs/ACCEPTANCE_REPORT.md`（inline code） | 见下文「如何验收一个需求」步骤 5–7；以 `docs/ACCEPTANCE_REPORT.md` 与 council ≥2/3 共识为准 | S1 修复中，待 council 评审 + S5 验收 |

> 状态口径：本表只认「命令输出 + 真实截图」为证据。上一轮宣称的 43/43 已被推翻，故统一标为「待复验」，直到 `docs/ACCEPTANCE_REPORT.md` 落盘为止。

---

## 二、非目标（本次明确不做）

来自 `docs/spec.md` §7：

1. macOS 原生菜单栏 / 系统托盘常驻图标（roadmap 项）。
2. 真实麦克风 ASR（roadmap 项）。
3. 跨机器同步（seed spec 已明确排除）。
4. 发布到 GitHub —— 本次会话未要求；没有用户明确指令不 commit / push（AGENTS.md 硬红线 #1）。

seed spec §4 另外排除：重型聊天历史流、数百兆本地大模型依赖、跨机器局域网群控。这些都不是「没做完」，而是「不做」，不要当缺陷报。

---

## 三、如何验收一个需求

对接人按顺序做，全程不需要读代码。每步都留证据（命令原文输出或截图），写进 `docs/ACCEPTANCE_REPORT.md`（inline code）。

1. **确认环境**：在仓库根目录执行
   ```bash
   python3 -c "import tkinter as tk; print(tk.TkVersion)"
   ./start.sh --doctor
   ```
   期望 Tk ≥ 8.6（理想为 9.0.3）。若打印 8.5.9（Xcode 自带 Python），**不要继续验收**，直接记阻塞：这是 D-02 的必现环境。
2. **跑全量测试**：`python3 -m unittest discover -s tests -v`，记录通过数与失败数。失败数 > 0 不得进入下一步。
3. **确认主界面真的渲染出来**：`python3 run.py --theme liquid_glass`，窗口应显示完整仪表盘（番茄盘面＋四栏看板＋底部 Dock）。若只有标题栏和一个置顶按钮、其余全黑，说明 D-02 未修好，截图留证并记阻塞。
4. **按表逐条点验**：对照第一节表格选中一行，严格照「验收方式」列操作；把结果（通过 / 失败 / 证据路径）回填到验收报告。
5. **主题启动参数专项（D-01）**：分别执行 `python3 run.py --theme cyberpunk_neon` 和 `python3 run.py --theme pro_studio`，用 `screencapture` 截图并**肉眼比对控件实际背景色**。只 `grep apply_theme` 不算验收 —— D-01 当初就是靠 grep 误判为已修。
6. **胶囊与置顶（第 1 行）**：点【胶囊模式】确认尺寸收缩；点【悬浮置顶】后切到其他应用，确认本窗口仍在最前。
7. **二次确认与节拍（第 3、5 行）**：在 Dock 输入测试句并回车，确认弹窗出现且取消后不入库；开始专注后观察第 10 分钟的语音与确认框。
8. **汇总**：把通过 / 失败 / 阻塞条数写进 `docs/ACCEPTANCE_REPORT.md`（inline code）， blockers 转给 agent manager，由用户决定是否放行；对接人不自行批准。

---

## 四、已知限制与避坑

1. **Tk 8.5 系统 Python 陷阱（D-02）**：Xcode 的 `/Applications/.../python3` 带 Tk 8.5.9，`root.update()` 永不返回（看门狗记录 `{"HUNG_AT":"update"}`），窗口只画原生按钮、其余全黑。用 `./start.sh` 的 doctor / launcher 选 Tk≥8.6 解释器；S1 已加启动守卫，遇到低版本应给出可操作报错而不是白屏。对照截图：`.scratch/verify/tk85_window.png`（坏）与 `.scratch/verify/tk9_window.png`（好）。
2. **主题启动参数空转（D-01）**：S1 之前 `apply_theme()` 只能从【风格切换】按钮到达，`--theme` 三个主题实测背景色全是 `#242933`。S1 已在启动路径补调用，但必须按上文步骤 5 用真实截图复验，不能只看调用点。
3. **胶囊模式 minsize**：Tk 窗口不能小于 `minsize`，若不先设 `root.minsize(320, 48)`，`geometry("640x52")` 会被窗口管理器拒绝；切回全景要恢复 `root.minsize(380, 500)`。
4. **粤语 TTS**：macOS 未指定音色时会按系统语言回退到粤语 Sin-ji。兜底命令必须写死 `say -v Tingting`，不要省略 `-v`。
5. **跨线程调用（D-04）**：不得在工作线程里调 `root.after()`（Tkinter 未定义行为，可能损坏事件队列）。计时事件统一由 Tk 主循环驱动。

---

## 五、与 USER_MANUAL / TECHNICAL_MANUAL 的分工

| 文档 | 回答什么问题 | 你不该在这里找什么 |
|---|---|---|
| 本手册 `PRODUCT_MANUAL.md` | WHY → WHAT：为什么有这条需求、交付了什么、状态如何、怎么验收 | 逐个按钮的点击路径；类的内部算法 |
| `USER_MANUAL.md` | HOW-TO-CLICK：终端用户按什么按钮、走什么场景 | 需求来源与验收证据；架构细节 |
| `TECHNICAL_MANUAL.md` | HOW-IT-WORKS：分层、状态机、事件总线、测试策略 | 需求背景；验收流程 |

补充分工：`HANDOFF.md` / `docs/HANDOFF.md` 管环境与运维；`docs/spec.md` 是本次会话的契约与缺陷证据源；`liaison/` 放对接人的执行项。四者互不替代。
