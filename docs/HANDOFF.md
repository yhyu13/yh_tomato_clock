# 🤝 Agent Tomato Clock · 交接文档 (Handoff & Operations)

本文档旨在为接手本项目的工程师提供环境准备、架构要点、测试门禁、自动化演示视频制作及运维发布指南。

---

## 一、交付物全景资产

1. **核心应用程序与模块**:
   - `run.py`: 桌面端主入口，支持 `--theme` 参数指定四大主题启动。
   - `src/tomato_clock/gui_app.py`: Tkinter 高颜值主界面，支持液态玻璃、透光切换与灵动胶囊动态尺寸缩放。
   - `src/tomato_clock/fancy_themes/`: 模块化主题系统，内置 4 套主题与液态玻璃光学参数配置。
   - `src/tomato_clock/idea_rotator.py`: 独立游戏点子（Roguelike + 经营）轮转引擎。
   - `src/tomato_clock/voice_service.py`: Edge-TTS 高保真神经元普通话语音门面（macOS `say -v Tingting` 容灾兜底）。
   - `src/tomato_clock/timer_engine.py`: 10 分钟人机对齐节拍与番茄计时引擎。
   - `src/tomato_clock/board_engine.py`: 四级吞吐看板（今日/本周/本月/阻塞）。
   - `src/tomato_clock/intake_parser.py`: 自然语言与意图分拣器。
   - `src/tomato_clock/briefing_engine.py`: 晨间习惯/整点/晚报/哄睡简报生成器。
2. **文档资产**:
   - `README.md`: 项目概览与快速启动。
   - `USER_MANUAL.md` / `docs/USER_MANUAL.md`: 终端用户详尽操作手册。
   - `TECHNICAL_MANUAL.md` / `docs/TECHNICAL_MANUAL.md`: 系统架构与算法技术手册。
   - `HANDOFF.md` / `docs/HANDOFF.md`: 运维交接与发版指南。
   - `WORKBENCH.md`: 研发进度工作台（Done/Todo/Blocking）。
   - `GLOSSARY.md`: 专有名词对照表。
3. **交互演示与视频资产**:
   - `scripts/auto_demo_recorder.py`: CI 自动化动作回放与 SVG 帧截取器。
   - `docs/demo/mg_showcase_video.html`: **MG 实机操作与宣传演示视频播放器（含平滑鼠标移动与真机点击）**。
   - `docs/demo/demo_player.html`: 交互式操作帧播放器。
   - `docs/demo/fancy_gui_studio.html`: 液态毛玻璃参数实时调试沙盒（支持 4px-50px 模糊与透光调节）。
4. **自动化测试与门禁**:
   - `tests/`: 10 个核心测试套件，共计 62 项测试，通过率 100%（S5 实测 `Ran 62 tests ... OK`）。

---

## 二、运行环境与依赖说明

- **Python 版本**: 3.10+ (已在 Python 3.13 完整验证)
- **操作系统**: **macOS 为唯一完整支持平台**（`afplay` 播放、`say -v Tingting` 兜底、Tk 窗口透明与胶囊缩放均为 macOS 验证）。Linux/Windows 可启动 Tk 界面，但语音播放与原生透明特效无对应实现，属于已知限制（council F3-3）。
- **依赖库**:
  - `edge-tts`: 负责高质量云端神经元普通话语音合成。
  - `tkinter`: Python 标准图形库自带，无需额外依赖。
- **环境初始化**:
  ```bash
  pip install edge-tts
  ```

---

## 三、常用指令与日常维护

```bash
# 1. 启动桌面应用（默认旗舰 Liquid Glass 主题）
python3 run.py

# 2. 携带指定风格启动
python3 run.py --theme liquid_glass       # 液态玻璃
python3 run.py --theme glassmorphic_island # 灵动海岛
python3 run.py --theme cyberpunk_neon     # 赛博霓虹
python3 run.py --theme pro_studio         # 专业工作台

# 3. 运行完整自动化测试套件（发布前必跑）
python3 -m unittest discover -s tests -v

# 4. 生成最新自动化帧快照
python3 scripts/auto_demo_recorder.py
```

---

## 四、交接关键避坑指南 (Gotchas)

1. **Tkinter 窗口尺寸无法缩小至 52px 胶囊模式**:
   - *原因*: `root.minsize()` 若设为 `(380, 500)`，系统窗口管理器会拒绝 `root.geometry("640x52")`。
   - *解法*: 切入胶囊模式时必须先动态设置 `self.root.minsize(320, 48)`，切回全景时再恢复 `self.root.minsize(380, 500)`。
2. **macOS TTS 朗读为方言/粤语的问题**:
   - *原因*: 未指定语音时系统根据系统语言默认音色读取，部分 Mac 默认绑定粤语 Sin-ji。
   - *解法*: 兜底指令强制指定普通话音色 `say -v Tingting`。
3. **窗口居中与图层遮挡**:
   - *解法*: 在启动时计算屏幕中点，并执行 `root.lift()` 与 `root.focus_force()` 保证焦点唤醒。
4. **Tk 8.5 系统 Python 陷阱（D-02，本次会话新增）**:
   - *现象*: 用 Xcode 自带的 `/Applications/Xcode.app/Contents/Developer/usr/bin/python3`（Tk **8.5.9**）启动时，窗口只画出标题栏与原生按钮，所有 Frame/Label/Notebook 全黑；`root.update()` 永不返回（看门狗记录 `{"HUNG_AT":"update"}`，faulthandler 栈落在 `tkinter/__init__.py:1314`）。`mainloop()` 本身正常，挂死的是 `update()`。
   - *解法*: 启动前先 `python3 -c "import tkinter as tk; print(tk.TkVersion)"` 确认版本；用 `./start.sh --doctor` / launcher 自动选 Tk≥8.6 的解释器；S1 任务要求在启动路径加守卫，低版本直接给可操作报错而不是白屏（以验收报告为准，见 `docs/spec.md` §1 D-02）。
   - *证据*: `.scratch/verify/tk85_window.png`（坏）对照 `.scratch/verify/tk9_window.png`（好）。

---

## 五、后续演进蓝图 (Roadmap)

1. **Microphone 语音直录**: 接入本地麦克风监听与端侧语音识别。
2. **多端状态同步**: 与外部知识库（如 IMA、飞书、Obsidian）建立每日同步导出。
3. **系统托盘驻留**: 针对 macOS 状态栏或 Windows 托盘常驻图标。

---

## 六、本次会话新增交付物 (S5)

> 本节只加在本地副本 `docs/HANDOFF.md`，根 `HANDOFF.md` 保持不动。已确认落盘的写相对链接；尚未落盘（由兄弟 agent 并行产出）的写成行内代码，避免 dangling link 触发 `check-refs.py` 失败。本节不添加 `refcheck:skip-file`。

| 交付物 | 用途 | 刷新时状态 |
|---|---|---|
| [docs/spec.md](spec.md) | 本次会话规范正本：任务 S0–S5、验收标准、D-01..D-04 硬证据 | 已落盘 |
| [docs/PROMPT_PRO.md](PROMPT_PRO.md) | 原始诉求压缩为契约的改写记录 | 已落盘 |
| [PRODUCT_MANUAL.md](../PRODUCT_MANUAL.md) / [docs/PRODUCT_MANUAL.md](PRODUCT_MANUAL.md) | 目标需求 → 解决方案对照、人工验收步骤、已知限制 | 已落盘（S3） |
| [liaison/README.md](../liaison/README.md) / [liaison/EXECUTION_CHECKLIST.md](../liaison/EXECUTION_CHECKLIST.md) | 对接人角色说明与分阶段执行清单 | 已落盘（S3） |
| `docs/speckit_workbench.html` | 单文件工作台：问题/计划/任务表/完成率/依赖图/甘特图 | S2 产出，刷新时未落盘 |
| [docs/COUNCIL_REVIEW.md](COUNCIL_REVIEW.md) | council 独立评审结论与 blocker 原文 | 已落盘 |
| `docs/ACCEPTANCE_REPORT.md` | 最终验收报告：命令输出、真实截图、未完成项 | manager 在 S5 产出，刷新时未落盘 |

说明：`docs/COUNCIL_REVIEW.md` 在本副本刷新时已出现，故用相对链接；`docs/speckit_workbench.html` 与 `docs/ACCEPTANCE_REPORT.md` 仍未确认在盘，按约定写成行内代码，等文件落盘后再由 manager 统一改为链接。
