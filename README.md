# 🍅 Agent Tomato Clock (智能节拍番茄钟)

> **Agent 时代的个人节拍器 · 吃掉死清单 · 沉淀阻塞点**  
> 一款融合了**传统极简番茄钟外形**、**四级任务吞吐看板**、**Edge-TTS 智能语音播报**与**每 10 分钟对齐一次 Agent 节拍**的跨平台桌面应用。

---

## 🌟 核心特性

- 🎯 **经典番茄钟 + 悬浮置顶**：保留大字倒计时与极简专注体验，支持一键窗口置顶（Always on Top）与一键折叠为极简小圆盘。
- 📋 **吃掉传统死清单（三合一）**：内置日 (Tasklist)、周 (Phase)、月 (Milestone)、阻塞树 (Blockers) 四级看板，告别孤立便签。
- 🎙️ **对话倾诉口与 AST 模糊分拣**：随口打入一句话，系统自动识别任务类型（晨间习惯、工作专注、哄睡、Agent 协同）与时间节拍，弹窗供人类二次确认。
- 📢 **Edge-TTS 周期简报与生理节律**：
  - 整点小结、上午战报、午后指南、晚报盘点。
  - **晨间习惯提醒**（人体操作手册：温水代谢、远眺、脊椎拉伸、首要心流对齐）。
  - **夜间哄睡程序**（思维安全卸载、放下屏幕、平缓助眠引导）。
- ⏳ **Agent 10 分钟对齐节拍器**：专注过程中，每 10 分钟自动语音提醒去 WorkBuddy Check 一次脑暴进展，满意沉淀，不满意继续探索。

---

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install edge-tts
```

### 2. 启动应用
```bash
python3 run.py
```

### 3. 运行测试
```bash
python3 -m unittest discover -s tests -v
```

---

## 📚 详细文档导航

- 📖 [用户使用手册 (USER_MANUAL.md)](USER_MANUAL.md)
- 🛠️ [技术架构手册 (TECHNICAL_MANUAL.md)](TECHNICAL_MANUAL.md)
- 🤝 [交接与运维指南 (HANDOFF.md)](HANDOFF.md)
- 📊 [进度跟踪看板与提示词库 (WORKBENCH.md)](WORKBENCH.md)
- 📖 [领域词汇表 (GLOSSARY.md)](GLOSSARY.md)
- 🤖 [Agent 治理与门禁规范 (AGENTS.md)](AGENTS.md)
