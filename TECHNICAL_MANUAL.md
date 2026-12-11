# 🛠️ Agent Tomato Clock · 技术架构手册 (Technical Manual)

本文档面向全栈工程师与后续维护开发者，系统阐述软件架构、分层设计、核心算法、测试策略及扩展点。

---

## 一、系统架构与模块拓扑

本项目遵循标准分层与事件驱动架构，UI 层与业务逻辑完全解耦：

```
[ GUI App (tkinter / ttk) ]
       │ 订阅事件 / 派发操作
       ▼
[ Timer Engine ] ◄── (10min 节拍) ───► [ Intake Parser (AST/Fuzzy 分拣) ]
       │                                         │
       ▼                                         ▼
[ Briefing Engine ] ◄─────────────────► [ Board Engine (四级看板持久化) ]
       │
       ▼
[ Voice Service (Edge-TTS + afplay) ]
```

### 1. 计时与节拍引擎 (`src/tomato_clock/timer_engine.py`)
- **状态机**: `IDLE` -> `FOCUS` -> `SHORT_BREAK` -> `LONG_BREAK` / `PAUSED`。
- **观察者模式**: 通过 `subscribe(callback)` 广播 `ON_TICK`, `ON_STATE_CHANGE`, `ON_INTERVAL_CHECK`, `ON_SESSION_COMPLETE`。
- **节拍锚点算法**: 在 `FOCUS` 态累计专注秒数，通过整数块除法 `elapsed // (interval * 60)` 保证每个时间块仅单次、精准触发一次检查事件。

### 2. 四级看板与阻塞点管理 (`src/tomato_clock/board_engine.py`)
- **数据结构**: `BoardItem`（含 `id`, `level`, `title`, `status`, `metadata`）。
- **层级定义**:
  - `TODAY`: 今日任务 (Tasklist)
  - `WEEK`: 本周阶段 (Phase)
  - `MONTH`: 本月目标 (Milestone)
  - `BLOCKER`: 阻塞树与等待外部依赖事项 (Blockers)
- **存储驱动**: 本地轻量 JSON 持久化（原子读写），支持无盘测试环境内存模式。

### 3. 自然语言分拣器 (`src/tomato_clock/intake_parser.py`)
- **正则表达式 + 词法规则**:
  - 自动识别“每隔 X 分钟”、“每 X 分钟”并绑定节拍器。
  - 提取多粒度时间前缀与多领域意图（`MORNING_ROUTINE`, `SLEEP_ROUTINE`, `WORK_FOCUS`, `AGENT_COLLAB`）。
  - 输出 `ParseResult` 契约，供 GUI 在弹窗确认后原子提交。

### 4. 周期节律简报生成器 (`src/tomato_clock/briefing_engine.py`)
- **简报流水线**: 接收看板实时快照，聚合成结构化 Markdown 卡片与 30-40 秒 Edge-TTS 口播脚本。
- **模板集**:
  - `HOURLY`: 过去 1 小时番茄数、当前攻坚项、当前阻塞数。
  - `MORNING` / `NOON` / `EVENING`: 上午成果、午后开工指引、晚间收官盘点。
  - `MORNING_HABIT`: 人体操作手册（水盐代谢、光照校准、脊椎拉伸）。
  - `SLEEP_SOOTHE`: 心理减压助眠（思维卸载、放松引导）。

### 5. 语音发声门面 (`src/tomato_clock/voice_service.py`)
- **合成层**: 调用 `edge-tts` 异步 API，生成微软神经元普通话音频（默认 `zh-CN-XiaoxiaoNeural`），以文本 MD5 哈希建立本地文件缓存。
- **播放层**: 针对 macOS 调用原生 `/usr/bin/afplay` 实现非阻塞音频硬件回放，防止主界面卡顿。
- **容灾降级**: 若网络异常或 Edge-TTS 报错，静默降级为系统原生 `say` 命令。

---

## 二、测试体系与质量门禁

项目集成 36 项自动化单元与集成测试，覆盖率涵盖底层引擎到 UI 交互：
- **契约测试**: 验证治理结构规范与记忆层出口。
- **边界测试**: 10 分钟整秒事件触发、持久化读写、自然语言提取边界。
- **UI 冒烟与交互测试**: 模拟输入提交、弹窗确认拦截、置顶与折叠状态切换。

运行测试命令：
```bash
python3 -m unittest discover -s tests -v
```
