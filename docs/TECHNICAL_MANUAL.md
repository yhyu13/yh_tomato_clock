# 🛠️ Agent Tomato Clock · 技术架构手册 (Technical Manual)

本文档面向全栈工程师与后续维护开发者，系统阐述软件架构、分层设计、核心算法、测试策略及扩展点。

---

## 一、系统架构与模块拓扑

本项目遵循标准分层与事件驱动架构，UI 层与业务逻辑完全解耦：

```
[ GUI App (tkinter / ttk) ] ◄── (多主题/液态玻璃) ─── [ Theme System (fancy_themes) ]
       │ 订阅事件 / 派发操作
       ▼
[ Timer Engine ] ◄── (10min 节拍) ───► [ Intake Parser (AST/Fuzzy 分拣) ]
       │                                         │
       ▼                                         ▼
[ Briefing Engine ] ◄─────────────────► [ Board Engine (四级看板持久化) ]
       │
       ▼
[ Voice Service (Edge-TTS + afplay + Mandarin Fallback) ]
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
- **双重容灾降级**: 若网络不可达或 Edge-TTS 服务故障，自动降级为系统原生普通话发音命令（针对 macOS 明确调用 `say -v Tingting`），彻底杜绝方言与未配置语音问题。

### 6. 主题引擎与液态毛玻璃渲染 (`src/tomato_clock/fancy_themes/`)
- **数据结构**: `GUITheme` 包含深浅背景色调、前景色系、状态色、高光反射颜色 (`glass_reflect_specular`)、窗口透明度参数 (`window_alpha`) 与毛玻璃模糊深度。
- **四款预设主题**:
  - `liquid_glass` (macOS 液态毛玻璃旗舰款)
  - `glassmorphic_island` (灵动海岛深色胶囊款)
  - `cyberpunk_neon` (赛博霓虹极光款)
  - `pro_studio` (专业炭黑录音棚款)
- **跨平台窗口特效适配**:
  - macOS 系统级透明：`wm_attributes("-alpha", alpha)` 与窗口无缝缩放。
  - Web & MG 视频渲染器：通过 CSS `backdrop-filter: blur(Npx)` 与次表面光漫射真实重现。

### 7. 灵动胶囊动态尺寸缩放机制
- 解决 Tkinter 窗口无法缩至最小限制以下的问题：
  - 进入全景模式：恢复 `root.minsize(380, 500)`，`geometry("920x660")`。
  - 进入胶囊模式：动态解除约束，设定 `root.minsize(320, 48)`，`geometry("640x52")`。

---

## 二、测试体系与质量门禁

项目践行严格测试先行原则，当前自动化测试用例共计 **43 项**，覆盖全部模块：

1. **测试用例分布**:
   - `test_timer_engine.py`: 专注/暂停/重置状态转换与 10 分钟边界条件。
   - `test_board_engine.py`: 四级看板 CRUD、阻塞状态联动。
   - `test_intake_parser.py`: 模糊输入分拣、时间抽取与意图契约。
   - `test_briefing_engine.py`: 晨间、整点、晚报及哄睡脚本渲染。
   - `test_voice_service.py`: Edge-TTS 缓存击中与系统发声降级。
   - `test_game_ideas.py`: 独立游戏点子轮转与采纳逻辑。
   - `test_liquid_glass.py`: 液态玻璃主题加载、透光调节与参数校验。

2. **门禁执行指令**:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
   **测试全量通过率指标必须保持在 100% (43/43 Passing)**。
