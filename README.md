# 🍅 Agent Tomato Clock (智能节拍番茄钟)

> **Agent 时代的个人节拍器 · 吃掉死清单 · 沉淀阻塞点**  
> 一款融合了**传统极简番茄钟外形**、**四级任务吞吐看板**、**Edge-TTS 智能语音播报**、**每 10 分钟对齐一次 Agent 节拍**，以及 **macOS 液态毛玻璃 (Liquid Glass) 灵动微动胶囊** 的新一代跨平台桌面应用。

---

## 🌟 核心特性

- 🎯 **经典番茄钟 + 灵动微动胶囊**：保留大字倒计时与极简专注体验，支持一键窗口置顶（Always on Top），支持一键无缝折叠为 **灵动微动胶囊 (Dynamic Island 640×52)**，不遮挡工作区。
- 💧 **macOS 液态毛玻璃 (Liquid Glass) 主题系统**：
  - 默认旗舰主题，呈现通透毛玻璃拟态、高光反光边缘与环境光漫射。
  - 支持 `💧 透光` 一键循环切换（98%、92%、85%、78%）。
  - 支持 `🎨 风格` 快速切换（液态玻璃、灵动海岛、赛博霓虹、专业录音棚）。
- 📋 **吃掉传统死清单（三合一）**：内置日 (Tasklist)、周 (Phase)、月 (Milestone)、阻塞树 (Blockers) 四级看板，告别孤立便签。
- 🎙️ **对话倾诉口与 AST 模糊分拣**：随口打入一句话，系统自动识别任务类型（晨间习惯、工作专注、哄睡、Agent 协同）与时间节拍，弹窗供人类二次确认。
- 📢 **Edge-TTS 周期简报与生理节律**：
  - 整点小结、上午战报、午后指南、晚报盘点。
  - **晨间习惯提醒**（人体操作手册：温水代谢、远眺、脊椎拉伸、首要心流对齐）。
  - **夜间哄睡程序**（思维安全卸载、放下屏幕、平缓助眠引导）。
  - 完善的离线容灾降级（macOS 原生普通话 `say -v Tingting` 严密守护）。
- ⏳ **Agent 10 分钟对齐节拍器**：专注过程中，每 10 分钟自动语音提醒去 WorkBuddy Check 一次脑暴进展，满意沉淀，不满意继续探索。
- 💡 **Daily Idea Carousel 灵感池轮播**：面向独立游戏创作者的机制切片轮转（轻量 Roguelike + 模拟经营 MVP 闭环），并开放 DeepSeek 与知识库检索接入。
- 🎬 **MG 实机操作与宣传演示视频**：内置代码驱动的真实鼠标轨迹与交互演示视频播放器（位于 `docs/demo/mg_showcase_video.html`），开箱即视全功能端到端体验。

---

## 🧭 协作与治理入口（Home Repo + 业务仓双层机制）

- **本仓是业务仓**：只放产品代码、测试、发布与专属合并闸门；规则见 [AGENTS.md](AGENTS.md)。
- **Home 控制仓**：`yhyu13/yh_tomato_clock_home`（<https://github.com/yhyu13/yh_tomato_clock_home>），负责会话入口、跨仓路由、经验候选审批、交接回退与对齐汇报。
- **需求与方向真源**：GitHub Issues + 分诊标签（`needs-triage` / `ready-for-agent` / `ready-for-human` 等），不用未评审的 Markdown 愿景稿代替 issue。
- **提交流程**：Issue → 登记切片独占目录 → `feat/<slice>` worktree → PR（写 `Refs: #N`）→ 远端 6 项 CI（5 道治理闸门 + 单元测试）→ 本地 R1 `pre-merge-check.sh` → 合并。

---

## 🚀 快速开始

### 1. 快捷启动菜单 (一键列出所有优选命令)
```bash
./start.sh          # 交互式菜单：直接按数字选择启动主题、跑测试或看演示
./start.sh --list   # 查看所有优选命令与详细说明
```

### 2. 传统启动方式
```bash
# 启动液态玻璃旗舰款
python3 run.py

# 指定主题风格启动
python3 run.py --theme liquid_glass       # 液态毛玻璃
python3 run.py --theme cyberpunk_neon     # 赛博霓虹
python3 run.py --theme pro_studio         # 专业工作台
```

### 3. 运行测试
```bash
python3 -m unittest discover -s tests -v
```

---

## 🎬 实机操作视频与设计沙盒

- **MG 实机演示视频（模拟用户鼠标点击全功能）**: 直接在浏览器中打开 `docs/demo/mg_showcase_video.html`
- **液态毛玻璃实时调试 Studio**: 在浏览器中打开 `docs/demo/fancy_gui_studio.html`
- **全自动 CI 演示帧录制**: 运行 `python3 scripts/auto_demo_recorder.py`，查看 `docs/demo/demo_player.html`

---

## 📚 详细文档导航

- 📖 [用户使用手册 (USER_MANUAL.md)](USER_MANUAL.md) / [docs 副本](docs/USER_MANUAL.md)
- 🛠️ [技术架构手册 (TECHNICAL_MANUAL.md)](TECHNICAL_MANUAL.md) / [docs 副本](docs/TECHNICAL_MANUAL.md)
- 🤝 [交接与运维指南 (HANDOFF.md)](HANDOFF.md) / [docs 副本](docs/HANDOFF.md)
- 📊 [进度跟踪看板与提示词库 (WORKBENCH.md)](WORKBENCH.md)
- 📖 [领域词汇表 (GLOSSARY.md)](GLOSSARY.md)
- 🤖 [Agent 治理与门禁规范 (AGENTS.md)](AGENTS.md)
