# Feature Specification: Agent 时代的个人番茄钟 (Agent Pomodoro Tracker)

**Status**: Draft (To-Spec)  
**Methodology**: TEMPLATE-GOVERNANCE + Speckit + Matt Pocock TDD  
**Scope**: 传统番茄钟外形 + 四级吞吐看板 + 10分钟节拍器 + 智能简报(每小时/上午/中午/晚报) + Edge-TTS 语音提醒

---

## 1. 问题陈述与用户目标 (Problem Statement)
传统番茄钟仅有 25/5 分钟死板倒计时；传统看板堆满死清单。在 Agent 协作时代：
- 人类需要一个节奏发生器（番茄钟），处理与 Agent 异步协作的节拍（如：让 Agent 脑暴，自己每隔 10 分钟去 Check 一次）；
- 人类希望像对助手说话一样，通过语音或打字把想法随口倒给番茄钟，由系统整理吞吐成：**今日任务 (Tasklist)、本周阶段 (Phase)、本月里程碑 (Milestone)、阻塞点与决策树 (Decision Tree & Blockers)**；
- 番茄钟具备真正的 Agent 主动关怀与汇报能力：在关键时间节点（每小时、上午报 11:30、中午报 14:00、晚间结项报 18:30）自动汇总整理并用 **Edge-TTS** 生成语音播报，让用户闭着眼也能听取当前进度。

---

## 2. 核心模块与公开契约 (Modules & Architecture)

### 2.1 计时与节拍器核心 (`core.timer_engine`)
- **职责**: 管理专注(25m)、短休(5m)、长休(15m)状态，并支持**周期检查锚点 (Polling Anchor, 默认 10m)**。
- **公开接口**:
  - `start()`, `pause()`, `reset()`
  - `tick(delta_seconds)`: 驱动时间更新，产生事件 `ON_TICK`, `ON_INTERVAL_CHECK` (每10分钟), `ON_SESSION_COMPLETE`。
  - `state`: 当前状态枚举 (`IDLE`, `FOCUS`, `SHORT_BREAK`, `LONG_BREAK`)。

### 2.2 四级吞吐看板与阻塞点管理器 (`core.board_engine`)
- **职责**: 维护层级任务状态与持久化。
- **层级结构**:
  - `today`: 今日清单（含与番茄钟绑定的主动任务）
  - `week`: 本周阶段 (Phase)
  - `month`: 本月里程碑 (Milestone)
  - `blockers`: 决策树分叉与待决策/待对齐阻塞点（如：“等 Agent 产出下一轮 Game Idea”）
- **公开接口**:
  - `add_item(level, title, metadata)`
  - `update_status(item_id, status)` (PENDING / IN_PROGRESS / WAITING_AGENT / DONE / REJECTED)
  - `get_active_blockers()`: 获取当前卡点

### 2.3 周期节律简报生成器 (`core.briefing_engine`)
- **职责**: 聚合当前时间段内的看板变更，生成精炼自然的播报文本。
- **简报类型**:
  - `HOURLY`: 过去一小时番茄钟完成数、正在推进的今日任务、当前阻塞点。
  - `MORNING` (上午阶段小结): 上午专注成果，午休规划。
  - `NOON` (午间复工提醒): 下午攻坚重点与 Agent 进展核对。
  - `EVENING` (晚报/今日收官): 今日番茄总数、达成里程碑、遗留阻塞点。
- **公开接口**:
  - `generate_brief(brief_type, now_datetime) -> BriefingContent` (包含 `summary_text`, `spoken_script`)

### 2.4 语音服务门面 (`core.voice_service`)
- **职责**: TTS 合成与底层音频回放（优先 macOS 原生 `afplay`，零外部环境破损风险）。
- **技术实现**:
  - 核心接入 `edge-tts`（已就绪），支持自然中文语音（如 `zh-CN-XiaoxiaoNeural` / `zh-CN-YunjianNeural`）。
  - 合成 `.mp3` 缓存于 `.scratch/audio/`，通过非阻塞后台线程调用 `afplay` 播放。
- **公开接口**:
  - `speak(text: str, non_blocking: bool = True) -> Future`
  - `stop_playback()`

### 2.5 自然语言分拣器 (`core.intake_parser`)
- **职责**: 将一段文字（来自文本框或 ASR 结果）解析为四级看板结构化增量。
- **规则与模式**:
  - 提取时间指示词（今天/今天要做 -> Today；这周/本周 -> Week Phase；这个月 -> Milestone）。
  - 提取节拍器指令（如 “每10分钟看一次” -> 设置 `check_interval=10m` 并绑定到当前番茄钟）。
  - 提取阻塞依赖（如 “等agent脑暴” -> 标记为 `WAITING_AGENT` 阻塞状态）。

---

## 3. 测试决策与缝隙规划 (TDD Seams)

| 缝隙 (Seam) | 能抓住什么 | 会漏掉什么 |
|---|---|---|
| **缝隙 1: 计时与节拍引擎** (`test_timer_engine.py`) | 倒计时准确性、状态转换、10分钟检查事件精准发射、时间打断与恢复 | 真实的 GUI 刷新渲染延迟 |
| **缝隙 2: 四级看板与阻塞点管理** (`test_board_engine.py`) | 增删改查、层级归属、阻塞状态标记、持久化文件读写不丢失 | UI 界面拖拽与排版美化 |
| **缝隙 3: 节律简报生成算法** (`test_briefing_engine.py`) | 每小时/早/中/晚报的数据统计真实性、无数据时的优雅措辞、话术结构 | TTS 生成语音的语调断句自然度 |
| **缝隙 4: 自然语言输入分拣器** (`test_intake_parser.py`) | 关键字提取、10分钟节拍解析、层级分类归位、阻塞语义识别 | 极端模糊语无伦次的口语歧义 |
| **缝隙 5: Edge-TTS 语音服务契约** (`test_voice_service.py`) | 文本过滤、参数拼装、离线/异常降级处理、音频播放命令构造 | 扬声器硬件损坏或静音设置 |

---

## 4. 范围外事项 (Out of Scope)
- ❌ 搭建长篇重型 Chatbot 聊天历史流（保持极简 Dock，拒绝把番茄钟变成聊天窗口）。
- ❌ 引入数百兆的重量级本地大模型依赖（保持秒开轻量，ASR 与 LLM 解析设计为插拔式适配器）。
- ❌ 跨机器局域网群控（本阶段聚焦单机桌面个人 Agent 协同体验）。
