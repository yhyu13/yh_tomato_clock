# 番茄钟 × 效能软件专业知识档案：`yh_tomato_clock` 领域本体、机制与工程约束

> 档案定位：以 `yh_tomato_clock` 为**唯一主题**的领域专家档案，服务于 Prompt-Pro 方向纠偏契约 `[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L1-L12]`；`YuHang-OpenLLMWiki` 仅在 §11 作为**可迁移知识治理机制附录**出现，不构成产品域知识。
> 日期：2026-12-26 · 分支 `main`（不提交、不推送）· 事实口径：代码与用户自有文档优先，外部理论一律分级并标注「仅供参考」。

---

## 1. 主题锚定与证据分级声明

### 1.1 主题锚定：为什么上一份档案跑偏

上一份档案 `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md` 的 §1–8 以神经渲染 2015–2026 九窗口回测、`bin/wiki-lint.mjs` AST 契约、2027 预测结论卡为主题 `[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L10-L26]`、`[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L149-L156]`、`[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L228-L236]`；其蒸馏的 16 条术语全部落在知识编译治理层，番茄钟/效能域术语为 0 条 `[来源: L2-GLOSSARY.md:L33-L54]`、`[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L8]`。用户明确否决该方向：「我需要的是和我们这个番茄中和那个效能软件相关的 OpenLM Wiki 和所有的那些专业知识……感觉总结出来的是一些非常通用的一些专家知识，但我不知道那是什么主题的」`[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L9]`。契约给出的判定是**主题错位而非表述粒度不足**，采用方向为重建以本仓「番茄钟 × 效能软件」为唯一主题的知识体系，将源仓降级为方法附录 `[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L10-L12]`。

本档案因此刻意不重复旧档案 §1–8 的任何回测数字、技能架构或 lint 逐条拆解；§11 严格限定为 4 条治理机制的迁移与拒绝边界。**推断**：上一轮跑偏的结构性原因是把「用户同时在用两个仓库」误读为「两个仓库的领域内容应合并」，而用户真实意图是把 `YuHang-OpenLLMWiki` 的**治理方法**嫁接到 `yh_tomato_clock` 的**产品域知识**上；这一误读的直接代价是产出了一份对本仓日常使用零指导价值的通用档案。

### 1.2 证据分级表

| 等级 | 定义 | 本档案中的典型证据 | 允许的表述 |
|---|---|---|---|
| **L1** | 本仓可直接核验的源码、JSON、测试、命令输出 | `src/tomato_clock/*.py`、`tests/*.py`、`docs/spec.md` D-01..D-05、`docs/ACCEPTANCE_REPORT.md` 测试计数 | 可断言「代码实现为 / 测试断言为」，逐条附 `file:line` |
| **L2** | 同行评议论文与用户自有规范正本 | `docs/VISION.md` V-01..V-08、`docs/USER_DECISIONS.md` U-001..U-007 / D-001..D-016、`AGENTS.md`；Leroy (2009)、Gollwitzer (1999) | 可写「论文实证」「用户已裁定」，但仍区分实证与推断 |
| **L3，仅供参考** | 官网、作者自述、方法论书籍、二手转述 | Cirillo 官网、David Allen GTD 官网、Zeigarnik 1927 的通俗复述与 2025 元分析限制、Gloria Mark ~23m15s 的二次报道 | **必须附「仅供参考」**，不得作为已确立量化事实 |

分级依据为契约中的 0–4 级约定 `[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L40-L44]`。外部论文精确出处：Leroy, S. (2009). "Why Is It So Hard to Do My Work? The Challenge of Attention Residue When Switching Between Work Tasks." *Organizational Behavior and Human Decision Processes*, 109(2), 168–181, DOI 10.1016/j.obhdp.2009.04.002 `[来源: L2-Leroy2009]`；Gollwitzer, P. M. (1999). "Implementation Intentions: Strong Effects of Simple Plans." *American Psychologist*, 54(7), 493–503 `[来源: L2-Gollwitzer1999]`。方法官网：Cirillo 的 What Is the Pomodoro Technique 与 Francesco Cirillo 页 `[来源: L3-Cirillo官网, 仅供参考]`；GTD 官网五步法与 "amorphous blobs of undoability" 表述 `[来源: L3-GTD官网, 仅供参考]`。

### 1.3 明确不主张什么

1. **不主张任何「番茄钟提升 X%」的量化效果**；契约明令禁止编造无来源量化结论 `[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L44]`。
2. **不把 Zeigarnik 效应与 Gloria Mark 的 ~23m15s 恢复时间当作确立事实**：Zeigarnik (1927) 未完成任务记忆优势在 2025 年 *Nature Humanities and Social Sciences Communications* 元分析中被发现远不如最初宣称的普遍；~23m15s 属二次报道，两者均为 `[来源: L3-Zeigarnik1927及2025元分析, 仅供参考]`、`[来源: L3-GloriaMark二次报道, 仅供参考]`。
3. **不把 Cirillo 与 David Allen 的方法论表述升格为实验结论**；即便 Cirillo 本人也是方法论作者，其官网内容按 L3 处理。
4. **不把「推断」伪装为代码事实**：凡本档案基于代码结构做的产品机理解释，均显式标注「推断」，与「代码/日志记录什么」分离。
5. **不宣称未实现的能力已落地**：自动归档、中断记录、番茄数持久化统计、估算偏差台账、白噪音混音、本地 ASR、Obsidian/Notion 导出、跨机器同步，均在本档案对应章节标为缺口或明确不做。

---

## 2. 产品本体论：为什么「番茄钟是面具、进度整理器是产品」

### 2.1 用户自有裁定与代码事实

用户自有愿景 V-01 与决策 D-001 把产品身份锁死为「戴着传统番茄钟面具的轻量进度整理器（三合一），吃掉死清单」：进度整理器是产品，番茄钟是让吞吐变得有人性 familiarity 的面具 `[来源: L2-docs/VISION.md#V-01]`、`[来源: L2-docs/USER_DECISIONS.md#D-001]`。`AGENTS.md` §1 把同一句定位拆成可执行边界：一键在全功能看板与置顶极简悬浮窗切换、拒绝孤立便签并以日/周/月/阻塞树四级吞吐看板承载人机协作、模糊推断分类入库前必须人类弹窗二次确认、Edge-TTS 高清普通话优先并降级系统语音 `[来源: L2-AGENTS.md:L230-L236]`。

代码层三合一的物理落点是 `AgentTomatoApp.__init__`：`TimerEngine`、`BoardEngine`、`BriefingEngine`、`VoiceService`、`BriefingScheduler`、`IntakeParser`、`IdeaRotator` 在同一进程内一次装配，共享一个 1 秒主循环 `[来源: L1-src/tomato_clock/gui_app.py:L98-L137]`。计时器、看板、语音不是三个可独立售卖的功能，而是同一条「捕获 → 承诺 → 执行 → 复核 → 清理」流水线的三个感官面：计时器提供**时间边界**，看板提供**事实状态**，语音提供**低注意力占用的反馈通道**。**推断**：这正是「面具」隐喻的工程含义——用户以熟悉的 25:00 倒计时进入产品，真正被改变的是其清单的代谢方式。

### 2.2 Cirillo 本人的「Distortion」批评 [L3，仅供参考]

Cirillo 官网明确批评把番茄工作法简化为「工作 25 分钟然后休息」是一种扭曲（Distortion）；原文给出六个目标：估算努力、切断中断、保持计划/跟踪/记录/处理/可视化的节奏与每周时间表，并把方法拆成 plan / track / record / process / visualize 五阶段；其作者页进一步称「真正的生产力意味着工作更少而达成同样结果」`[来源: L3-Cirillo官网, 仅供参考]`。把这一 L3 表述与本仓 L1/L2 事实对照，可以发现高度同构但**不是同一件事**：

| Cirillo 五阶段 [L3，仅供参考] | `yh_tomato_clock` 的代码/决策落点 | 同构与差异 |
|---|---|---|
| Plan | `IntakeParser.parse()` 输出 `ParseResult` → `_on_intake_submit()` 弹窗确认 `[来源: L1-src/tomato_clock/intake_parser.py:L18-L71]`、`[来源: L1-src/tomato_clock/gui_app.py:L901-L936]` | 本仓多一道人审闸门，且计划对象是人机协同卡片而非纯个人待办 |
| Track | `TimerEngine.tick()` 累计 `elapsed_focus_seconds` 并每 10 分钟发 `ON_INTERVAL_CHECK` `[来源: L1-src/tomato_clock/timer_engine.py:L68-L93]` | 追踪节拍是 10 分钟而非仅 25 分钟终点 |
| Record | `BoardEngine.add_item()` / `update_status()` 持久化 `.scratch/board_data.json` `[来源: L1-src/tomato_clock/board_engine.py:L103-L139]` | 记录的是看板条目与状态，不是番茄数/估算偏差 |
| Process | `_handle_interval_check()` 满意沉淀 / 打回挂阻塞 `[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`；`_review_dead_items()` 死清单裁决 `[来源: L1-src/tomato_clock/gui_app.py:L739-L765]` | 「Process」在本仓被强化为**废弃物处理**与满意度裁决 |
| Visualize | `clearance_lbl` 与 web `#deadStat` 显示死清单清理率 `[来源: L1-src/tomato_clock/gui_app.py:L372-L377]`、`[来源: L1-docs/demo/tomato_clock_app.html:L509]` | 可视化的核心指标不是番茄数，而是 D-016 清除率 |

**推断**：Cirillo 反对「25/5 即全部」的立场恰好构成本仓定位的外部背书——但本仓比经典番茄法多走了两步：一是把计时器嵌进四级吞吐看板，二是把「删除/归档过期条目」提升为可度量的产品级目标（吃掉死清单）。因此若有人把本仓当作「一个 25 分钟倒计时 + 漂亮主题」，属于典型的层级误读。

### 2.3 三合一的交互经济学：为什么不是三个独立 App

**推断**：把计时器、看板与语音拆成三个产品，会在每一次「想开始工作」时引入三次应用切换与三次上下文重建，恰好放大小节 4.1 所述的注意力残留。`AgentTomatoApp` 把三者绑在同一进程、同一 1 秒主循环与同一套语义状态上，使一次用户动作能同时推进三条线：点「开始专注」触发 `TimerEngine.start()` → `ON_STATE_CHANGE` → `_sync_status_ui()` 更新状态徽标与按钮颜色 → `voice.speak()` 宣告进入心流 `[来源: L1-src/tomato_clock/gui_app.py:L816-L823]`、`[来源: L1-src/tomato_clock/gui_app.py:L645-L690]`；10 分钟整点触发 `ON_INTERVAL_CHECK` → 语音 + 人审弹窗 → 看板 `add_item()` 写 `DONE` 或 `WAITING_AGENT` `[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`；14 天过期触发人审归档 → `dead_list_stats()` → 看板与清除率标签同步刷新 `[来源: L1-src/tomato_clock/gui_app.py:L739-L765]`。这种「一次交互、多面同步」是三合一相对独立工具的结构性优势，也是为什么 `docs/VISION.md` 把「三合一」写进核心身份而非功能清单 `[来源: L2-docs/VISION.md:L60-L64]`。反面代价同样明确：单一进程意味着 Tk 版本、主线程事件队列与音频子进程管理成为全局单点故障，这正是 D-01..D-04 与 B1/B2 必须优先修掉的原因 `[来源: L2-docs/spec.md:L17-L23]`、`[来源: L2-docs/SPEC_PHASE2.md:L12-L17]`。

### 2.4 映射 `GLOSSARY.md` 既有 15 条基础术语（不重定义）

`GLOSSARY.md` 已有 15 条产品域基础术语：第一段 8 条为番茄钟会话、短休息、长休息、周期轮次、任务对齐工单、周期轮询检查、脑暴想法池、沉淀想法 `[来源: L2-GLOSSARY.md:L7-L14]`；Phase 2 段 4 条为对话/语音输入口、Agent 任务吞吐看板、周期检查锚点、时间颗粒度四级视图 `[来源: L2-GLOSSARY.md:L20-L23]`；Phase 3 段 3 条为语音播报合成、周期节律报、语音输入/转写通道 `[来源: L2-GLOSSARY.md:L29-L31]`。本档案**逐条沿用其定义与反模式，不作二次定义**，只在其上叠加机制解释与代码落点：例如「番茄钟会话」的反模式「中途被打断应重置或标记废弃」将在 §3 与 `reset()` 对照；「语音输入/转写通道」在本地 ASR 缺席时以 `dock_entry` 文本快捷输入降级，对应 `BLK-001` `[来源: L2-WORKBENCH.md:L43]`。§12 预告的 18 条候选域术语不与这 15 条重名，也不与 §「专家治理与知识编译术语」的 16 条通用治理术语重名 `[来源: L2-GLOSSARY.md:L33-L54]`。

---

## 3. 专注时间机制与计时状态机

### 3.1 状态机与事件的精确代码事实

`TimerState` 五态 `IDLE / FOCUS / SHORT_BREAK / LONG_BREAK / PAUSED` 与 `TimerEvent` 四事件 `ON_TICK / ON_STATE_CHANGE / ON_INTERVAL_CHECK / ON_SESSION_COMPLETE` 构成纯时间状态机 `[来源: L1-src/tomato_clock/timer_engine.py:L4-L15]`。`TimerEngine.__init__` 默认参数：`focus_minutes=25`、`short_break_minutes=5`、`long_break_minutes=15`、`interval_check_minutes=10`、`long_break_interval=4`；内部持有 `remaining_seconds`、`elapsed_focus_seconds`、`completed_pomodoros`、`last_checked_interval_block` 与 `_listeners` `[来源: L1-src/tomato_clock/timer_engine.py:L18-L38]`。观察者通过 `subscribe(callback)` 注册，`_emit()` 同步遍历派发 `[来源: L1-src/tomato_clock/timer_engine.py:L40-L47]`；GUI 仅订阅一次 `self.timer.subscribe(self._on_timer_event)` `[来源: L1-src/tomato_clock/gui_app.py:L120]`。

状态迁移：`start()` 只在 `IDLE/PAUSED` 生效，从 `PAUSED` 恢复时回到 `previous_state`（可恢复短休或长休，而非强行回到 FOCUS）；`pause()` 从三种运行态进入 `PAUSED` 并保存 `previous_state`；`reset()` 无条件下落 `IDLE`、把剩余秒数复位到 `focus_minutes * 60`，并清零 `elapsed_focus_seconds` 与 `last_checked_interval_block`，但**不清零 `completed_pomodoros`** `[来源: L1-src/tomato_clock/timer_engine.py:L49-L66]`。`tick(delta_seconds=1)` 对非运行态直接返回；在 FOCUS 态累计秒数并以整数块除法 `current_block = elapsed_focus_seconds // (interval_check_minutes * 60)` 检测跨块，只有 `current_block > last_checked_interval_block` 才发 `ON_INTERVAL_CHECK`，因此每个 10 分钟块最多触发一次；先发 `ON_TICK`，剩余为 0 时再调 `_complete_session()` `[来源: L1-src/tomato_clock/timer_engine.py:L68-L93]`。测试对该边界有硬断言：第 10 分钟 1 次、第 20 分钟累计 2 次、`elapsed_minutes` 分别为 10 与 20 `[来源: L1-tests/test_timer_engine.py:L35-L47]`。

`_complete_session()` 中，FOCUS 完成使 `completed_pomodoros += 1` 并派发含 `completed_pomodoros` 与 `session_type="FOCUS"` 的完成事件；随后按 `completed_pomodoros % long_break_interval == 0` 分流：每第 4 个进入 `LONG_BREAK`（15 分钟），其余进入 `SHORT_BREAK`（5 分钟）；休息态结束则回到 `IDLE` 并清零 `elapsed_focus_seconds` 与 `last_checked_interval_block` `[来源: L1-src/tomato_clock/timer_engine.py:L95-L116]`。测试断言首轮完成后状态为 `SHORT_BREAK`、剩余 `5 * 60`、`completed_pomodoros == 1` `[来源: L1-tests/test_timer_engine.py:L54-L59]`。`GLOSSARY.md` 将「长休息」定义为完成通常 4 个番茄后触发、不可手动跳过前置计数 `[来源: L2-GLOSSARY.md:L9]`；工程上「不可跳过」体现为 `LONG_BREAK` 只由 `_complete_session()` 的模 4 分支进入，GUI 未提供跳过休息的按钮 `[来源: L1-src/tomato_clock/gui_app.py:L324-L339]`。

### 3.2 不可中断承诺、强制休息与实施意图

**代码/日志记录什么**：所谓「不可中断」在代码中体现为状态机没有「中断」事件与「中断计数」字段，只有 `pause()` 冻结计时与 `reset()` 归零当前会话 `[来源: L1-src/tomato_clock/timer_engine.py:L55-L66]`；休息时长由 `_complete_session()` 强制写入 `remaining_seconds`，不提供用户配置或跳过入口 `[来源: L1-src/tomato_clock/timer_engine.py:L103-L111]`；GUI 在开始时播报「专注开始，保持心流，Agent 会在十分钟后提醒你核对进展」，完成时播报「恭喜完成一个番茄钟！稍事休息，准备迎接下一个阶段」`[来源: L1-src/tomato_clock/gui_app.py:L816-L823]`、`[来源: L1-src/tomato_clock/gui_app.py:L857-L860]`。

**推断（理论解释）**：Gollwitzer (1999) 的实施意图（implementation intentions）指出，把目标表述为「若情境 X，则执行行为 Y」的 if-then 计划能显著提高执行率并产生对竞争目标的屏蔽（goal shielding）`[来源: L2-Gollwitzer1999]`。本仓把这一机制工程化为两层 if-then：第一层是 `IntakeParser` 解析「每隔 N 分钟」→ 人审确认 → 写回 `timer.interval_check_minutes` 与 `cadence_lbl`，形成「若专注累计 N 分钟，则核对 Agent 进展」的显式触发规则 `[来源: L1-src/tomato_clock/gui_app.py:L930-L932]`；第二层是 `_handle_interval_check()` 的二元裁决「满意沉淀 / 不满意挂阻塞」`[来源: L1-src/tomato_clock/gui_app.py:L867-L887]`。25 分钟时间盒（timeboxing）的作用不是让人「更拼命」，而是把开放-ended 的工作压成有明确终点的承诺单元，降低启动时的决策成本；强制 5/15 分钟休息则把恢复从「靠自律」变成状态机的必经过渡。**必须说明**：本档案不主张已测得任何执行率提升，上述为机制层解释而非效果实证。

**四轮长休与周期轮次的持久化缺口**：`GLOSSARY.md` 要求周期轮次「计数值必须单调递增并持久化，退出应用后不可丢失」`[来源: L2-GLOSSARY.md:L10]`，但 `TimerEngine.completed_pomodoros` 是纯内存整数，`BoardEngine` 的 JSON 中也不含该字段 `[来源: L1-src/tomato_clock/timer_engine.py:L36]`、`[来源: L1-src/tomato_clock/board_engine.py:L96-L98]`。因此当前代码事实是**进程内每 4 轮触发长休，重启即归零**；这与词汇表要求之间存在未闭合的规范-实现落差，须在 §9 作为缺口计入。

### 3.3 状态-时长-事件契约表与「4 轮」的规范地位

把 `TimerEngine` 的公开行为压成一张契约表，可以看出休息强制性并非 UI 礼貌而是状态机不变式：

| 当前态 | 触发 | 下一态 | `remaining_seconds` | 派发事件 | 代码位置 |
|---|---|---|---|---|---|
| `IDLE` | `start()` | `FOCUS` | 保持 `25*60` | `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L49-L53]` |
| `FOCUS/SHORT_BREAK/LONG_BREAK` | `pause()` | `PAUSED`（记 `previous_state`） | 冻结 | `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L55-L59]` |
| `PAUSED` | `start()` | `previous_state` | 冻结值继续 | `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L49-L53]` |
| 任意态 | `reset()` | `IDLE` | `25*60` | `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L61-L66]` |
| `FOCUS` 且跨 10 分钟块 | `tick()` | 不变 | 递减 | `ON_INTERVAL_CHECK` + `ON_TICK` | `[来源: L1-src/tomato_clock/timer_engine.py:L77-L90]` |
| `FOCUS` 归零且 `completed_pomodoros % 4 != 0` | `_complete_session()` | `SHORT_BREAK` | `5*60` | `ON_SESSION_COMPLETE` + `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L97-L108]` |
| `FOCUS` 归零且 `% 4 == 0` | `_complete_session()` | `LONG_BREAK` | `15*60` | `ON_SESSION_COMPLETE` + `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L103-L105]` |
| `SHORT_BREAK/LONG_BREAK` 归零 | `_complete_session()` | `IDLE` | `25*60` | `ON_SESSION_COMPLETE` + `ON_STATE_CHANGE` | `[来源: L1-src/tomato_clock/timer_engine.py:L109-L116]` |

关于「4 轮长休」：`long_break_interval=4` 与 `long_break_minutes=15` 是 `TimerEngine.__init__` 的默认参数，GUI 实例化时只显式传入 `focus_minutes=25, short_break_minutes=5, interval_check_minutes=10`，长休相关两项沿用默认 `[来源: L1-src/tomato_clock/timer_engine.py:L18-L30]`、`[来源: L1-src/tomato_clock/gui_app.py:L107]`。`GLOSSARY.md` 把长休息表述为「完成一定数量（通常 4 个）番茄后触发……默认 15-30 分钟」`[来源: L2-GLOSSARY.md:L9]`。**推断**：4 这个数字在本仓没有实证或用户裁定依据，只是经典番茄法的默认惯例 `[来源: L3-Cirillo官网, 仅供参考]`；把它写成 4 轮而非 3 或 5 轮是**约定而非可证结论**，测试也只覆盖首轮进入 `SHORT_BREAK`，并未断言第 4 轮进入 `LONG_BREAK` `[来源: L1-tests/test_timer_engine.py:L54-L59]`。

### 3.4 中断处理的设计缺口（诚实写）

**代码/日志记录什么**：`TimerEngine` 无 `interrupt` / `interruption_count` / `abandoned` 字段，也无对应事件 `[来源: L1-src/tomato_clock/timer_engine.py:L4-L38]`；`BoardItem` 仅有 `id/level/title/status/created_at/metadata/archived_at`，无来源番茄会话 ID、无计划工时与实际工时 `[来源: L1-src/tomato_clock/board_engine.py:L23-L31]`；`gui_app.py` 中能造成会话中止的操作只有「暂停」（`_toggle_timer` 调用 `pause()`）与「重置」（`_reset_timer` 调用 `reset()`），两者都不记录原因、时刻或次数 `[来源: L1-src/tomato_clock/gui_app.py:L816-L837]`。10 分钟检查弹窗是计划内节拍，不是中断日志 `[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`。

**推断**：这与 Cirillo 官网强调的「cutting interruptions / record」目标 `[来源: L3-Cirillo官网, 仅供参考]` 及 `GLOSSARY.md`「中途被打断应重置或标记废弃」的反模式 `[来源: L2-GLOSSARY.md:L7]` 形成明显张力：本仓在**交互上**用胶囊与置顶降低被打断概率（§4），但在**数据上**完全没有「被打断了吗、为什么、几次」的记账能力。因此任何声称本仓能统计中断次数、中断来源或专注完整率的说法均无代码依据。可证伪的改进假设见 §12.2。

---

## 4. 注意力保护与认知负荷工程

### 4.1 注意力残留与「就绪恢复线索」

Leroy (2009) 在 *OBHDP* 的实验中提出**注意力残留（attention residue）**：当个体从任务 A 切换到任务 B 时，一部分认知资源仍停留在 A 上，且残留量与 A 的未完成感、切换情境有关，从而损害 B 的表现 `[来源: L2-Leroy2009]`。Zeigarnik (1927) 的未完成任务记忆优势常被用来解释这种未完成感，但 2025 年 *Nature Humanities and Social Sciences Communications* 的元分析指出其效应远不如经典叙述那样普遍，故只能 `[来源: L3-Zeigarnik1927及2025元分析, 仅供参考]`；Gloria Mark 关于频繁打断后需约 23m15s 才回到原任务的报道属二次转述，同样 `[来源: L3-GloriaMark二次报道, 仅供参考]`，不能用于推导本仓效果。

**推断**：本仓的注意力保护并非「屏蔽一切通知」，而是**降低切换的上下文重建成本**，即让每次回到工作台时都有一条 `ready-to-resume` 线索。代码落点有三类：其一，`_handle_interval_check()` 在 10 分钟点把当前 `GameIdea` 的标题、玩法钩子与受众画像一并推到确认框，并把裁决结果直接写成看板条目或阻塞点，避免用户事后回忆「刚才在想什么」`[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`；其二，`capsule_bar` 的中间跑马灯 `capsule_idea_lbl` 常驻显示 `[genre] title · hook[:28]`，与倒计时和状态灯并置 `[来源: L1-src/tomato_clock/gui_app.py:L442-L448]`、`[来源: L1-src/tomato_clock/gui_app.py:L464-L469]`；其三，晚间模板 `SLEEP_SOOTHE` 把「今日工作已安全结项封存」说出口，晨间 `MORNING_HABIT` 引导「明确本日唯一最重要的必达事项」，构成跨日的思维卸载与再挂载 `[来源: L1-src/tomato_clock/briefing_engine.py:L106-L126]`。这与 `WORKBENCH.md` 模板 3「将未完成任务打包挂入明日待办」的方向一致 `[来源: L2-WORKBENCH.md:L70-L76]`。

### 4.2 640×52 灵动胶囊、置顶与角色化主题

核心形态由 `toggle_board_panel()` 控制：全景态 `root.minsize(380, 500)` + `geometry("920x660")`，胶囊态先 `root.minsize(320, 48)` 再 `geometry("640x52")`，并把 `main_container`、`dock_frame`、`top_bar` 全部 `pack_forget()`，只留 `capsule_bar` `[来源: L1-src/tomato_clock/gui_app.py:L791-L814]`。`PRODUCT_MANUAL.md` §四第 3 条解释了这一顺序的工程必然性：Tk 窗口不能小于 `minsize`，若不先降 `minsize`，`geometry("640x52")` 会被窗口管理器拒绝 `[来源: L2-PRODUCT_MANUAL.md:L89]`。置顶由 `toggle_always_on_top()` 切换 `root.attributes("-topmost", ...)`，并把 `@pin` 角色颜色随状态重算 `[来源: L1-src/tomato_clock/gui_app.py:L724-L728]`、`[来源: L1-src/tomato_clock/gui_app.py:L535-L536]`。决策 D-005 明确保留**手动一键切换**而非自动隐身 `[来源: L2-docs/USER_DECISIONS.md#D-005]`；V-04 把它定义为常驻存在感 `[来源: L2-docs/VISION.md#V-04]`。**推断**：手动而非自动，避免「程序替我决定何时该被看见」本身成为一种新中断；640×52 的窄条把 IDE/浏览器让给主任务，同时保留倒计时、灵感线索、开始/换点子/展开三个高频动作 `[来源: L1-src/tomato_clock/gui_app.py:L427-L462]`。

四套主题 `liquid_glass`、`glassmorphic_island`、`cyberpunk_neon`、`pro_studio` 由 `GUITheme` 数据类定义，包含 30 余个颜色/字体/圆角/透明度/模糊半径字段，其中 `liquid_glass` 为默认旗舰，D-003 保留全部 4 套、D-004 锁定默认 `liquid_glass` `[来源: L1-src/tomato_clock/fancy_themes/__init__.py:L9-L174]`、`[来源: L2-docs/USER_DECISIONS.md#D-003]`、`[来源: L2-docs/USER_DECISIONS.md#D-004]`。角色化主题的实现不是硬编码换色：`_role(widget, bg_field, fg_field)` 把每个控件标注为 `GUITheme` 字段或 `@status`/`@pin`/`@start` 动态角色，`apply_theme()` 递归 `_walk_and_theme(self.root)` 遍历整棵控件树，再叠加 `ttk.Style` 与 `_sync_status_ui()` `[来源: L1-src/tomato_clock/gui_app.py:L144-L147]`、`[来源: L1-src/tomato_clock/gui_app.py:L592-L643]`。`_cycle_alpha()` 在 `0.98/0.92/0.85/0.78` 四档透光度循环并调用 `wm_attributes("-alpha", ...)` `[来源: L1-src/tomato_clock/gui_app.py:L481-L500]`。实测显示主题覆盖由最初仅 7/57 个控件修到 56/57（第 57 个是经 `ttk.Style` 着色的 `ttk.Notebook`）`[来源: L2-docs/ACCEPTANCE_REPORT.md:L81-L89]`。**推断**：对注意力保护而言，主题并非纯装饰——高对比 `cyberpunk_neon` 与低刺激 `pro_studio` 让用户可按当前认知负荷选视觉噪声水平，且角色化着色保证状态变化（FOCUS/BREAK/IDLE）始终通过同一套语义色表达，减少重新学习成本。

`FlatButton(tk.Label)` 是 macOS Aqua 下的关键适配：原生 `tk.Button` 在 macOS 上无视 `bg` 强制白色，导致深色主题失真，故改用 `tk.Label` 子类并绑定 `<Button-1>`、`<Enter>`、`<Leave>` 实现扁平按钮与 hover 提亮 `[来源: L1-src/tomato_clock/gui_app.py:L30-L76]`。这是「主题不破坏注意力」的隐性前提。

**角色化主题的语义色契约与边界**：四套主题虽色相迥异，但共享同一组角色字段，因而状态语义跨主题稳定——`accent_focus` / `accent_break` / `accent_idle` 分别驱动 `_status_color()` 在 `FOCUS` / 两种休息 / `PAUSED|IDLE` 下的颜色，`@start` 按当前态在「开始（break 色）/暂停（idle 色）/继续（focus 色）」间切换 `[来源: L1-src/tomato_clock/gui_app.py:L505-L544]`。具体色值：`liquid_glass` 为 `#0284C7/#10B981/#F59E0B`（`bg_card=#202433`），`glassmorphic_island` 为 `#6366F1/#34D399/#FBBF24`（`#222636`），`cyberpunk_neon` 为 `#00F0FF/#10B981/#F59E0B`（`#1A2234`），`pro_studio` 为 `#FFA657/#7EE787/#D29922`（`#32353A`）；`window_alpha` 依次 `0.92/0.94/0.96/0.98`，`backdrop_blur_px` 依次 `30/24/16/8` `[来源: L1-src/tomato_clock/fancy_themes/__init__.py:L43-L170]`。**代码/日志记录什么**：测试只断言主题 id、默认主题、透光度档位与四套主题控件实际背景色，没有 WCAG 对比度计算或色盲可辨性检验 `[来源: L1-tests/test_liquid_glass.py:L17-L36]`、`[来源: L1-tests/test_startup_theme.py:L22-L43]`。`bg_card` 上的 `accent_idle=#F59E0B` 与 `accent_break=#10B981` 在深色底上对比度良好，但 `cyberpunk_neon` 的 `fg_primary=#00F0FF` 与 `accent_focus=#00F0FF` 完全同色，状态区分主要靠徽标文字与位置；这属于**未经可访问性验证的设计取舍**，不宣称满足无障碍标准。

### 4.3 语音免手操作

`VoiceService.speak(text, non_blocking=True)` 默认派生 daemon 线程执行 `speak_sync()`，不阻塞 Tk 事件循环 `[来源: L1-src/tomato_clock/voice_service.py:L50-L57]`；音频播放交给 macOS `/usr/bin/afplay`，`stop_playback()` 可随时中断 `[来源: L1-src/tomato_clock/voice_service.py:L98-L148]`。这使得 10 分钟节拍、整点报与晨/晚程序可以在用户视线不离开编辑器的情况下完成 `[来源: L2-docs/VISION.md#V-07]`。**推断**：听觉通道把「查看看板」这一需要任务切换的动作，降级为「听一句并决定是否动作」，正是针对 Leroy 所述残留成本的补偿设计。

### 4.4 主线程 ticker 与 Tk≥8.6 守卫：注意力保护的工程前提

D-01..D-04 是 `docs/spec.md` §1 记录的四个实证缺陷 `[来源: L2-docs/spec.md:L17-L23]`：D-01 启动时 `--theme` 空转，`apply_theme()` 只由 `_cycle_theme()` 可达，三种主题实测 `time_display.bg` 全是 `#242933`；D-02 macOS Xcode Python 的 Tk 8.5.9 下 `root.update()` 永不返回，窗口只画原生按钮、其余全黑，看门狗记录 `{"HUNG_AT":"update"}`；D-03 `start.sh` 跟随 shell 的 `python3`，命中 Xcode 解释器；D-04 ticker 工作线程调 `root.after()`，属 Tkinter 未定义行为。

修复后的工程事实：`run.py` 设 `MIN_TK=(8,6)`，`ensure_supported_tk()` 在导入 GUI 之前探测当前解释器，不合格时经 `select_interpreter()` 顺序探测候选解释器（含 Homebrew、WorkBuddy 托管 Python），以 `os.execve` 加 `TOMATO_TK_REEXEC=1` 哨兵重入；无法找到则用 `unsupported_message()` 输出可操作错误并 `SystemExit(1)` `[来源: L1-run.py:L33-L35]`、`[来源: L1-run.py:L73-L92]`、`[来源: L1-run.py:L147-L199]`、`[来源: L1-run.py:L202-L215]`。`start.sh` 在 shell 层独立探测同样的候选并 `exec` 同一个已验证解释器给 `scripts/launcher.py` `[来源: L1-start.sh:L5-L7]`、`[来源: L1-start.sh:L42-L75]`。`gui_app.py` 的 `__main__` 也先调 `ensure_supported_tk()` 再 `run_app()`，堵住 `-m` 绕过 `[来源: L1-src/tomato_clock/gui_app.py:L983-L989]`。主线程改造把计时与调度统一到 `root.after(1000, self._main_thread_tick)`，`_on_timer_event()` 直接更新控件、不再从工作线程发 `root.after()`；`_main_thread_tick()` 对 `timer.tick(1)` 与 `briefing_scheduler.check()` 分别 try/except 隔离并总是重新 arm，避免一次监听器异常永久停掉每日简报 `[来源: L1-src/tomato_clock/gui_app.py:L839-L842]`、`[来源: L1-src/tomato_clock/gui_app.py:L938-L965]`。回归证据：`tests/test_startup_theme.py` 4 条（四主题逐套断言控件实际 `bg`）、`tests/test_tk_guard.py` 12 条、`tests/test_gui_scheduler_wiring.py` 3 条，`--doctor` 实测 `Tk version: 9.0 / VERDICT: PASS` `[来源: L2-docs/ACCEPTANCE_REPORT.md:L25-L40]`、`[来源: L1-tests/test_startup_theme.py:L22-L43]`、`[来源: L1-tests/test_tk_guard.py:L16-L24]`。

**推断**：这四项修复是「注意力保护」的**工程前提而非附带优化**。一个白屏、主题失效或事件队列被跨线程调用损坏的窗口，本身就是最高成本的注意力中断；`PRODUCT_MANUAL.md` §四明确要求用真实截图而非 `grep apply_theme` 验收主题参数，正是对「纸面绿、实际坏」的纠偏 `[来源: L2-PRODUCT_MANUAL.md:L78]`、`[来源: L2-PRODUCT_MANUAL.md:L87-L91]`。

---

## 5. 任务捕获、厘清与人机在环

### 5.1 GTD 五步对照本仓捕获链路 [L3，仅供参考]

David Allen 的 GTD 五步为 CAPTURE / CLARIFY / ORGANIZE / REFLECT / ENGAGE，并把未厘清的承诺形容为 "amorphous blobs of undoability"（一堆无法执行的模糊团块）`[来源: L3-GTD官网, 仅供参考]`。用这一 L3 框架观察本仓，可以看到一条**短而闭环**的实现：

| GTD 步骤 [L3，仅供参考] | `yh_tomato_clock` 落点 | 代码事实与边界 |
|---|---|---|
| CAPTURE | 底部 `dock_entry` + `<Return>` 与「智能分拣 ⏎」按钮 `[来源: L1-src/tomato_clock/gui_app.py:L407-L425]` | 单输入框，拒绝重型聊天流；种子规格已排除重型聊天历史 `[来源: L2-PRODUCT_MANUAL.md:L61]` |
| CLARIFY | `IntakeParser.parse()` 抽标题、层级、类别、检查节拍与阻塞描述 `[来源: L1-src/tomato_clock/intake_parser.py:L18-L71]` | 正则+关键词启发式，**不是 AST**；输出是 `suggested_*` 建议而非既定事实 |
| 人审闸门 | `_on_intake_submit()` 的 `messagebox.askokcancel` `[来源: L1-src/tomato_clock/gui_app.py:L914-L936]` | D-008 强制弹窗；取消不写库、不清空输入框 `[来源: L2-docs/USER_DECISIONS.md#D-008]` |
| ORGANIZE | 确认后写 `board.add_item(suggested_level, clean_title, IN_PROGRESS)`；若有 agent 意图再写 `BLOCKER/WAITING_AGENT`；若解析出间隔则改 `timer.interval_check_minutes` `[来源: L1-src/tomato_clock/gui_app.py:L924-L936]` | 自动联动看板与节拍器，但**不自动建本周/本月层级** |
| REFLECT / ENGAGE | 10 分钟 `_handle_interval_check()`、`BriefingScheduler` 三档简报、`IdeaRotator` 满意/不满意裁决 `[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py:L97-L150]` | 反思被嵌进计时节拍而非单独「每周回顾」界面 |

### 5.2 模糊分类器的实际能力边界

`IntakeParser` 的规则是可逐行核验的确定性逻辑：层级由关键词决定（「本月/每月/里程碑/milestone」→ `MONTH`，「本周/每周/phase/阶段」→ `WEEK`，否则 `TODAY`）；节拍由 `每(?:隔)?\s*(\d+)\s*分钟` 抽取；类别在 `WORK_FOCUS`（默认 25 分钟）、`MORNING_ROUTINE`（关键词命中「早起/晨间/温水/拉伸/人体操作手册/脊椎/深呼吸/唤醒」，建议 10 分钟）、`SLEEP_ROUTINE`（「睡前/睡觉/哄睡/助眠/放松/晚间冥想/放下手机」，建议 15 分钟）、`AGENT_COLLAB`（「agent/workbuddy/brainstorm/脑暴/idea/对齐/check」）间择一；含 agent 意图时生成阻塞描述，`brainstorm/脑暴` 对应「等待 Agent 持续产出与 brainstorm 创意」，否则「等待与 Agent 对齐阶段性成果」；最后剥离「今日任务/本周任务/阶段：/milestone」等前缀得到 `clean_title` `[来源: L1-src/tomato_clock/intake_parser.py:L23-L71]`。测试断言「跟agent对齐game idea，每隔10分钟去workbuddy check一次」解析为 `TODAY` + `interval_check_minutes=10` + `has_agent_blocker=True` + 含 brainstorm 的阻塞描述，以及「本周/本月」前缀的层级识别与三类意图分类 `[来源: L1-tests/test_intake_parser.py:L14-L28]`、`[来源: L1-tests/test_new_specs.py:L17-L27]`、`[来源: L1-tests/test_gui_integration.py:L24-L26]`。

**代码/日志记录什么**：`suggested_focus_duration`（10/15/25）被计算出来但 `_on_intake_submit()` 并未把它写回 `timer.focus_minutes`；确认弹窗中「节拍器设定：每 {result.interval_check_minutes or 10} 分钟检查一次」显示的默认值 10 与实际写回条件 `if result.interval_check_minutes` 也不完全一致——未解析出间隔时弹窗会说「每 10 分钟」，但代码不会修改 `timer` `[来源: L1-src/tomato_clock/intake_parser.py:L15]`、`[来源: L1-src/tomato_clock/gui_app.py:L920]`、`[来源: L1-src/tomato_clock/gui_app.py:L930-L932]`。这是诚实记录的实现细节，不作为已实现能力宣传。

### 5.3 「沉默不等于批准」是防清单污染机制

`docs/USER_DECISIONS.md` 在文件头与 §0 两次写明「Silence is not approval」，规定 `OPEN` 项不得由沉默升格为 `DECIDED` `[来源: L2-docs/USER_DECISIONS.md:L7]`、`[来源: L2-docs/USER_DECISIONS.md:L20]`；`AGENTS.md` §User-Owned Docs 禁止 agent 把 `OPEN/PENDING` 推断为已决定 `[来源: L2-AGENTS.md:L22-L31]`；`docs/DECISIONS.md` 四条硬规则第 4 条同样锁定「Silence is not approval」`[来源: L2-docs/DECISIONS.md:L26]`。V-06/D-008 把同一条治理原则下沉到产品输入口：模糊推断的分类**始终**需要人类弹窗二次确认 `[来源: L2-docs/VISION.md#V-06]`、`[来源: L2-docs/USER_DECISIONS.md#D-008]`。

**推断（为什么这对效能软件特别关键）**：效能软件的失败模式不是「存不进去」，而是**存得太容易**：随口倾诉若被静默自动归类，会持续把错误层级、错误阻塞与错误节拍灌入看板，几周后看板变成比原始死清单更脏的「机器生成的死清单」，直接破坏 D-016 清除率的可信度。弹窗把一次廉价的正则猜测升级为一次有成本的人类确认，等价于给清单入口加了背压；这与 `docs/DECISIONS.md` 把 C 类（产品/体验方向）留在人类手中的理由同构 `[来源: L2-docs/DECISIONS.md:L7-L27]`。代价是录入摩擦，因此只对**不可由代码判定**的类别与层级设闸，A 类代码可决事项仍自主推进。

### 5.4 想法池轮播与 Accepted Idea 的 MVP 三步闭环

`IdeaRotator` 以 `.scratch/game_ideas.json` 持久化 `GameIdea` 列表，缺省播种 4 条轻量 Roguelike + 模拟经营切片，每条包含 `hook`（一句话抓手）、`audience_persona` 与恰好 3 步的 `mvp_loop` `[来源: L1-src/tomato_clock/idea_rotator.py:L7-L82]`。轮转由 `current_idea()` / `next_idea()` 取模实现；`accept_current()` 把状态置 `ACCEPTED` 并写 `user_feedback`，`reject_current()` 置 `REJECTED` 并写反馈；`generate_idea_slice()` 在 `mock_mode=True` 下离线确定性生成带 3 步 MVP 的候选，标题与钩子由 `query_hint` 与 `PersonaProfile` 拼装，并标注 `source="DeepSeek/Agent 灵感引擎"` `[来源: L1-src/tomato_clock/idea_rotator.py:L84-L180]`。测试断言初始 ≥3 条、轮转产生不同 id、采纳后重载状态为 `ACCEPTED` 且反馈留存、新生成切片 `mvp_loop` 长度为 3 `[来源: L1-tests/test_idea_rotator.py:L19-L44]`。

在 GUI 中，`_handle_interval_check()` 把「满意 → `accept_current("10min对齐满意")` + 向 `TODAY` 写一条 `DONE` 沉淀任务」与「不满意 → `reject_current("10min对齐打回")` + `next_idea()` + 向 `BLOCKER` 写 `WAITING_AGENT`」连成人机在环闭环 `[来源: L1-src/tomato_clock/gui_app.py:L877-L887]`。这正是 `GLOSSARY.md` 中「脑暴想法池（未经 Accepted 不得进入正式任务规格）」与「沉淀想法（须具备标题、核心玩法机制、受众分析与可落地 MVP 切片）」两条定义的代码化 `[来源: L2-GLOSSARY.md:L13-L14]`。`WORKBENCH.md` 模板 1 要求 Agent「每次输出控制在 200 字以内，等待我的满意度裁决」「满意整理为可执行 User Story；不满意调整方向继续探索」`[来源: L2-WORKBENCH.md:L52-L60]`——**推断**：200 字上限与 3 步 MVP 共同构成对「清单污染」的第二道防线，使候选创意在进入正式规格前保持可丢弃、可比较的小颗粒度。

---

## 6. 四级时间颗粒度与吞吐看板

### 6.1 数据结构与持久化代码事实

`HorizonLevel` 四值：`TODAY`（今日任务 Tasklist）、`WEEK`（本周阶段 Phase）、`MONTH`（本月里程碑 Milestone）、`BLOCKER`（阻塞点与待决策事项 Decision Tree / Blocker）；`ItemStatus` 六值：`PENDING / IN_PROGRESS / WAITING_AGENT / DONE / REJECTED / ARCHIVED`，其中 `ARCHIVED` 为 D-007 人审死清单归档引入 `[来源: L1-src/tomato_clock/board_engine.py:L9-L21]`。`BoardItem` 为 dataclass，含 `id`、`level`、`title`、`status`、`created_at`（UTC ISO-8601）、`metadata`、`archived_at`，`to_dict()/from_dict()` 负责枚举序列化 `[来源: L1-src/tomato_clock/board_engine.py:L23-L49]`。

`BoardEngine.__init__` 默认 `.scratch/board_data.json`，并把 `storage_path=":memory:"` 特判为真内存模式 `_in_memory=True`，`_load()` 与 `_save()` 直接返回而不触碰磁盘 `[来源: L1-src/tomato_clock/board_engine.py:L60-L91]`。这是对 D-05 的修复：此前传 `":memory:"` 会在仓根写出一个 11,479 字节、名为 `:memory:` 的真实文件，且 GUI 重灌默认数据导致 `.scratch/board_data.json` 累积 66 条、其中 30+ 条重复的「对齐game idea」`[来源: L2-docs/spec.md:L23]`、`[来源: L2-docs/ACCEPTANCE_REPORT.md:L54-L79]`。`add_item()` 对同 `(level, title)` 返回既有条目而非新建，进一步阻止重复污染；`update_status()` 变更状态并触发保存 `[来源: L1-src/tomato_clock/board_engine.py:L103-L139]`。`tests/test_board_memory_mode.py` 断言内存模式不写文件、重复 `add_item` 返回同一 `id` `[来源: L1-tests/test_board_memory_mode.py:L19-L44]`。

原子保存 `_save()` 采用「写 `.tmp` → `flush` + `os.fsync` → `os.replace`」，源自 council 发现 F1-3：直接截断写入在崩溃后会留下半截 JSON，而 `os.replace` 在 POSIX/Windows 上保证读者只看到完整快照 `[来源: L1-src/tomato_clock/board_engine.py:L83-L101]`。`export_snapshot()` 复用同一原子模式，额外写入 `generated_at` 与 `stats` `[来源: L1-src/tomato_clock/board_engine.py:L243-L261]`。GUI 的 `_refresh_board_ui()` 在四级 `Listbox` 中过滤掉 `ARCHIVED` 条目，并附状态图标（⏳ `IN_PROGRESS` / ✅ `DONE` / 🤖 `WAITING_AGENT` / ⭕ 其他），随后刷新清理率标签 `[来源: L1-src/tomato_clock/gui_app.py:L778-L789]`。

### 6.2 与 GTD 高度层级 [L3，仅供参考] 的同构与差异

GTD 官网以「50,000ft（人生/愿景）→ 10,000ft（领域与职责）→ 跑道高度（具体可执行下一步）」描述视角高度 `[来源: L3-GTD官网, 仅供参考]`。本仓四级与之**方向同构、语义不同**：`MONTH/Milestone` 近似中高空目标，`WEEK/Phase` 近似阶段成果，`TODAY/Tasklist` 近似跑道动作，而 `BLOCKER` 不是 GTD 标准高度层，而是**专门的依赖与待决策队列**。差异有三：第一，GTD 的五步是个人承诺处理流程，本仓四级模型的每一层都可挂人机协同的 `WAITING_AGENT` 状态，且由 `get_active_blockers()` 单独抽取所有 `level == BLOCKER` 且 `status != DONE` 的条目供简报播报 `[来源: L1-src/tomato_clock/board_engine.py:L147-L151]`；第二，本仓缺少 GTD 式的「每周回顾」独立视图，反思被压缩到 10 分钟节拍与 11:30/14:00/18:30 简报；第三，`HorizonLevel` 的层级**没有自动向上汇总或父子关系字段**——`BoardItem` 只有扁平的 `level` 枚举与自由文本 `metadata`，因此「日任务完成是否推进了周阶段」无法由代码判定 `[来源: L1-src/tomato_clock/board_engine.py:L23-L31]`。

### 6.3 为什么拒绝平铺死清单

`GLOSSARY.md`「时间颗粒度四级视图」的反模式写明「拒绝平铺乱滚的死清单，通过结构化层级清晰呈现当前路线」`[来源: L2-GLOSSARY.md:L23]`；`AGENTS.md` §1 以「彻底吃掉死清单」定位该看板 `[来源: L2-AGENTS.md:L234]`；D-006 裁定保留四级 `[来源: L2-docs/USER_DECISIONS.md#D-006]`。**推断**：平铺清单的失效不是容量问题而是**决策成本问题**——当所有承诺处于同一高度，用户每次打开都必须重新判断「哪条是今天唯一该做的」，这本身就是注意力残留的温床（§4.1）；四级视图把「是什么层级」前置到入库阶段（§5.2）并在 UI 上物理分页（`ttk.Notebook` 四标签 `[来源: L1-src/tomato_clock/gui_app.py:L380-L405]`），从而把每次打开后的选择空间压到一个时间层。但必须诚实指出：由于缺少父子关联，四级目前是**四个分页的桶**而非严格的任务分解树；「结构化层级」的实现强度弱于其修辞。

---

### 6.4 看板数据卫生：去重、原子性与测试可复现性

D-05 之所以被 `docs/spec.md` 列为 P1，不只是因为多出了 30 行重复条目，而是**重复条目直接污染 D-016 的分子与分母**：`dead_list_stats()` 统计的是 `items` 字典中的条目数，同一任务若因每次启动重灌而被复制 30 份，就会制造 30 条同时跨 14 天的死清单候选，使清除率与「看板到底有多少真承诺」同时失真 `[来源: L1-src/tomato_clock/board_engine.py:L233-L241]`、`[来源: L2-docs/ACCEPTANCE_REPORT.md:L54-L79]`。修复由三处协同构成：`_in_memory` 真内存开关消除测试与真实数据互串；`add_item()` 按 `(level, title)` 去重保证幂等；`_save()` 的 `fsync + os.replace` 保证进程被强杀时 `.scratch/board_data.json` 仍是完整 JSON 而非半截文件 `[来源: L1-src/tomato_clock/board_engine.py:L60-L67]`、`[来源: L1-src/tomato_clock/board_engine.py:L103-L132]`、`[来源: L1-src/tomato_clock/board_engine.py:L83-L101]`。`tests/test_board_engine.py` 断言四级 CRUD 与重启重载、`tests/test_board_memory_mode.py` 断言内存模式不落盘与去重返回同一 `id`、`tests/test_dead_list_policy.py` 断言快照导出后无 `.tmp` 残留 `[来源: L1-tests/test_board_engine.py:L22-L38]`、`[来源: L1-tests/test_board_memory_mode.py:L19-L44]`、`[来源: L1-tests/test_dead_list_policy.py:L76-L82]`。**推断**：在效能软件里，「数据卫生」不是后台工程洁癖，而是**指标可信度的前置条件**——一个会自己复制任务的看板，不可能诚实地度量自己吃掉了多少死清单。

## 7. 「吃掉死清单」：本仓的核心差异化专业知识

### 7.1 代码事实逐条核验

D-007 裁定「active items untouched for 14 days are flagged as dead; user confirms before archiving (`ARCHIVED`)」，D-016 定义清除率 = `archived ÷ (archived + currently dead)` `[来源: L2-docs/USER_DECISIONS.md#D-007]`、`[来源: L2-docs/USER_DECISIONS.md#D-016]`；V-05 将清除率定为产品成功指标 `[来源: L2-docs/VISION.md#V-05]`。代码落点全部在 `BoardEngine` 与 GUI：

- `DEAD_AFTER_DAYS = 14` 为类常量 `[来源: L1-src/tomato_clock/board_engine.py:L61]`。
- `find_dead_items(dead_after_days=14, now=None)` 过滤掉 `DONE / REJECTED / ARCHIVED`，用 `_parse_timestamp()` 解析 `created_at`（缺省 timezone 视为 UTC，缺字段或非法值返回 `None` 并**故意不判死**，以保护历史遗留数据），保留 `created < now - timedelta(days=dead_after_days)` 的条目并按 `created_at` 排序；`now` 可注入以支持确定性测试 `[来源: L1-src/tomato_clock/board_engine.py:L159-L199]`。
- `archive_item(item_id)` 把单条置 `ARCHIVED` 并写 `archived_at`；`archive_dead_items()` 遍历 `find_dead_items()` 逐条调用 `archive_item()` 并返回归档列表 `[来源: L1-src/tomato_clock/board_engine.py:L201-L221]`。
- `dead_list_stats()` 返回 `dead`、`archived`、`total`、`clearance_rate`，分母为 `dead + archived`，分母为 0 时返回 `1.0` `[来源: L1-src/tomato_clock/board_engine.py:L223-L241]`。
- `export_snapshot()` 把全量条目与 `stats` 写入本地 JSON `[来源: L1-src/tomato_clock/board_engine.py:L243-L261]`。
- GUI `_review_dead_items()` 先刷新 `clearance_lbl`，无候选则弹 `showinfo`；有候选则展示前 12 条（超出部分仅显示「…另有 N 项」），用 `messagebox.askyesno` 一次性请求确认，确认后调 `archive_dead_items(now=datetime.now())`、刷新看板并语音播报「已归档 N 项死清单，死清单清理率 R%」；拒绝则保持原状 `[来源: L1-src/tomato_clock/gui_app.py:L739-L765]`。Web 伴随端有 `#deadStat` 与 `🧹 巡检死清单` 对应能力 `[来源: L1-docs/demo/tomato_clock_app.html:L509]`、`[来源: L1-docs/demo/tomato_clock_app.html:L935-L937]`。测试覆盖无时间戳条目不判死、14 天边界、归档后 `archived_at` 与统计值、快照不含 `.tmp` 残留、GUI 确认与拒绝两条路径 `[来源: L1-tests/test_dead_list_policy.py:L32-L128]`。

**必须精确指出的三处代码事实与未实现部分**（不得脑补）：

1. **没有自动归档**。`find_dead_items()` 只是查询，`archive_item()` / `archive_dead_items()` 只在 GUI 人审确认后被调用；`_main_thread_tick()` 每秒仅做 `timer.tick(1)` 与 `briefing_scheduler.check()`，不调用任何死清单巡检 `[来源: L1-src/tomato_clock/gui_app.py:L949-L965]`。
2. **「untouched」在代码中其实是「自创建起未达标」**。`BoardItem` 没有 `updated_at` / `last_touched_at` 字段，`find_dead_items()` 比较的是 `created_at`；因此一条 15 天前创建、昨天仍在推进的 `IN_PROGRESS` 任务也会被判为死清单候选 `[来源: L1-src/tomato_clock/board_engine.py:L193-L199]`、`[来源: L1-src/tomato_clock/board_engine.py:L23-L31]`。
3. **D-007 的「逐条人审」在 GUI 中是批量确认**。弹窗列出最多 12 条并一次性询问「是否确认归档」，`messagebox.askyesno` 无逐条勾选；超过 12 条时剩余条目只以计数出现。此外 `dead_list_stats()` 在全空看板返回 100%，且「可恢复」在弹窗文案中声明 `[来源: L1-src/tomato_clock/gui_app.py:L754-L763]`、`[来源: L1-src/tomato_clock/board_engine.py:L233-L241]`，但代码中**没有 `restore_item()` 或回收站视图**，归档只能通过手工改 JSON 逆向——这是文案与实现的实质落差。

### 7.2 为什么「删除/归档」比「新增」更需要产品机制

**推断（认知债、清单疲劳与决策瘫痪）**：新增一条待办只产生一个微小的承诺，而删除一条旧待办需要回答「它是不是真的不要了、放弃它是否意味着之前的判断错了、将来会不会需要」，这一裁决携带**认知债（cognitive debt）**；当过期条目不断堆积，清单长度本身制造清单疲劳，用户开始用「滚动跳过」而非逐条评估来应对，最终进入决策瘫痪——每一条未决项都在重复索取注意力，却都不产生行动。GTD 所谓 "amorphous blobs of undoability" 正是这种状态 `[来源: L3-GTD官网, 仅供参考]`。本仓的差异化专业知识在于：**不把「清理」当作用户自发的好习惯，而把它做成有阈值、有候选集、有确认闸门、有单一公开指标的系统机制**。14 天阈值把模糊的「好久没动」变成可检查的日期比较；`ARCHIVED` 而非物理删除保留心理安全感与数据可追溯；清除率把「吃掉死清单」从口号变成可观测数值 `[来源: L1-src/tomato_clock/board_engine.py:L61]`、`[来源: L1-src/tomato_clock/board_engine.py:L201-L241]`、`[来源: L2-docs/USER_DECISIONS.md#D-016]`。

同时必须指出清除率作为指标的**可操纵性**：由于分母是 `archived + currently_dead`，批量归档能把 `dead` 迅速降为 0、使比率跳到 1.0，而新增任务在 14 天内不计入 `dead`；因此它度量的是「过期候选的处理彻底度」，**不是**「产出价值」或「任务完成率」。这一点与 D-016 把清除率定为「唯一已落地的产品级成功指标」的事实并列陈述，不夸大其含义 `[来源: L2-docs/USER_DECISIONS.md#D-016]`。

---

## 8. 阻塞树与人机协作调度

### 8.1 阻塞点的依赖语义

`HorizonLevel.BLOCKER` 是四类层级之一，`ItemStatus.WAITING_AGENT` 表达「等待外部 Agent 产出」的依赖关系；`get_active_blockers()` 只按 `level == BLOCKER and status != DONE` 过滤，意味着 `WAITING_AGENT`、`PENDING`、`IN_PROGRESS`、`REJECTED`、`ARCHIVED` 都会被算作「活跃阻塞」——代码并未按状态细分依赖类型 `[来源: L1-src/tomato_clock/board_engine.py:L13]`、`[来源: L1-src/tomato_clock/board_engine.py:L15-L21]`、`[来源: L1-src/tomato_clock/board_engine.py:L147-L151]`。阻塞条目有三个产生源：`_init_default_data()` 播种「等待 Agent 脑暴满意的 Game Idea」`[来源: L1-src/tomato_clock/gui_app.py:L730-L736]`；`_on_intake_submit()` 在解析到 agent 意图时写 `blocker_description` `[来源: L1-src/tomato_clock/gui_app.py:L927-L928]`；`_handle_interval_check()` 在用户点「否」时写「第 N 分钟反馈打回，Agent 继续脑暴新 Idea」`[来源: L1-src/tomato_clock/gui_app.py:L881-L886]`。

**推断**：本仓阻塞树的「树」目前是修辞性的。`BoardItem` 没有 `depends_on` / `parent_id` / `blocked_item_id` 字段，无法表达「A 因等待 B 而阻塞，B 又依赖 C」的传递依赖；它实质是一张**按依赖语义标记的等待队列**。其真正价值在于把「我卡住了」从情绪状态变为可被简报朗读、可被 10 分钟检查刷新的显式对象，从而避免等待期反复回到清单里重建上下文。

### 8.2 简报引擎与注入时钟调度器

`BriefingEngine.generate_brief(brief_type, completed_pomodoros_hour=0, total_pomodoros_today=0)` 读取 `TODAY` 条的 `DONE` 集与 `IN_PROGRESS/PENDING` 集以及 `get_active_blockers()`，为 6 种 `BriefingType` 各产出 `BriefingContent(title, markdown_summary, spoken_script)` `[来源: L1-src/tomato_clock/briefing_engine.py:L6-L40]`。六种模板：`HOURLY` 报过去一小时番茄数、今日累计、最多 3 条进行中、最多 2 条阻塞；`MORNING`（11:30）报上午搞定项数并建议中午前收尾首项；`NOON`（14:00）指定下午第一重点与关键卡点数；`EVENING`（18:30）盘点达成、总计与遗留阻塞；`MORNING_HABIT` 为饮水 300ml、自然光、脊椎拉伸、唯一首要心流；`SLEEP_SOOTHE` 为思维卸载、关屏、4-7-8 呼吸与明日交接 `[来源: L1-src/tomato_clock/briefing_engine.py:L46-L126]`。`SCHEDULED_BRIEFINGS` 是 `(11,30)→MORNING`、`(14,0)→NOON`、`(18,30)→EVENING` 的单一事实源，调度器直接导入而不复制时间 `[来源: L1-src/tomato_clock/briefing_engine.py:L18-L22]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py:L44]`。

`BriefingScheduler` 不创建线程、不 sleep、不使用真实定时器，由宿主主线程每秒调用 `check()` `[来源: L1-src/tomato_clock/briefing_scheduler.py:L1-L6]`。核心机制：`clock` 可注入（默认 `datetime.now`），`fired_today` 以 `(local date, (hour, minute))` 为键保证每天每档至多成功一次；`window_seconds=60` 容许迟到 60 秒内补触发；`max_attempts=2` 且有 `_attempts` 计数，解决 B3 修复后 council 发现 F-P3-2 的重试风暴（每秒 tick 会在窗口内反复生成语音），达到上限后即使失败也标记 `fired_today`，保证不重复骚扰；仅有在窗口内且 `_speak` 成功时才写入 `fired_today` `[来源: L1-src/tomato_clock/briefing_scheduler.py:L46-L95]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py:L117-L150]`。测试用假时钟验证 11:30/14:00/18:30 三档、跨日重置、窗口外不触发、失败重试上限与 `SCHEDULE is SCHEDULED_BRIEFINGS` 同源性 `[来源: L1-tests/test_briefing_scheduler.py:L29-L169]`。10 分钟 Agent 节拍则是**另一条独立链路**：`TimerEngine` 的 `ON_INTERVAL_CHECK` → `gui_app.py:_handle_interval_check()`，而非 `BriefingScheduler` 的绝对时钟 `[来源: L1-src/tomato_clock/timer_engine.py:L77-L85]`、`[来源: L1-src/tomato_clock/gui_app.py:L855-L856]`。**推断**：这一「相对专注时钟 + 绝对壁钟」双节拍设计，使 10 分钟检查只在真专注时响、11:30/14:00/18:30 简报无论是否开计时都响，各司其职。

### 8.3 语音服务：降级链与可中断性

`VoiceService` 默认音色 `zh-CN-XiaoxiaoNeural`，音频目录 `.scratch/audio`，以 `md5(text)[:12]` 生成缓存文件名 `tts_<hash>.mp3` `[来源: L1-src/tomato_clock/voice_service.py:L14-L27]`、`[来源: L1-src/tomato_clock/voice_service.py:L75-L77]`。主链为 `edge_tts.Communicate` 生成 mp3 → macOS `afplay` 非阻塞播放；三条降级路径：无 `edge_tts` 包 → `say -v Tingting` → `say`；在线合成抛异常 → `say -v Tingting` → `say`；`afplay` 不存在 `FileNotFoundError` → `say -v Tingting` `[来源: L1-src/tomato_clock/voice_service.py:L63-L108]`。`PRODUCT_MANUAL.md` §四第 4 条解释 `-v Tingting` 不能省略：macOS 未指定音色会按系统语言回退到粤语 Sin-ji `[来源: L2-PRODUCT_MANUAL.md:L90]`。

B1+B2 修复的可中断性实现：`_active_processes` 登记**所有** Popen 句柄（含降级 `say`），`_lock = threading.RLock()` 保护 `_spawn()` 里「Popen + 注册」的原子性，避免并发 `stop()` 插在两者之间泄露未跟踪进程；`stop()` 在锁内对存活句柄 `terminate()` → `wait(timeout=1)` → 超时 `kill()` + 再 `wait()`，随后清空列表与 `current_process`；`stop_playback()` 为规范公开 API，`stop()` 保留为兼容别名 `[来源: L1-src/tomato_clock/voice_service.py:L22-L48]`、`[来源: L1-src/tomato_clock/voice_service.py:L110-L148]`。测试断言降级 `say` 进程同样在 `_active_processes` 中、可被 `stop_playback()` 终止，且多次并发生成进程全部被跟踪回收 `[来源: L1-tests/test_voice_service.py:L45-L102]`。

### 8.4 调度器的失败语义与「不骚扰」约束

`BriefingScheduler.check()` 的异常契约值得单独拆解，因为它直接决定语音通道是帮助还是骚扰：若 `generate_brief()` 或 `_speak` 抛异常，异常会向调用方传播，但 `fired_today` 在达到 `max_attempts=2` 之前**不标记**，因此窗口内下一秒 tick 可重试一次瞬时 TTS 失败；一旦第 2 次仍失败，`fired_today[key] = brief` 被写入，之后当天不再尝试，从而把「网络抖动时连播两遍」与「确定性失败时每秒重试 60 次」两种故障模式都封住 `[来源: L1-src/tomato_clock/briefing_scheduler.py:L131-L149]`。上层 `_main_thread_tick()` 再包一层 `try/except` 吞掉调度器异常并继续 `_schedule_tick()`，保证单个Speaker故障不会停掉 1 秒主循环与后续档位 `[来源: L1-src/tomato_clock/gui_app.py:L949-L965]`。`window_seconds=60` 意味着错过 11:30 整点 61 秒的档位将被永久跳过而非补播，这是对「过时信息不如不播」的显式取舍 `[来源: L1-src/tomato_clock/briefing_scheduler.py:L62-L63]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py:L124-L129]`。测试对异常传播后重试与 `fired_today` 幂等均有断言 `[来源: L1-tests/test_briefing_scheduler.py:L160-L169]`。**推断**：这种「有界重试 + 失败静默 + 窗口过期即放弃」的失败语义，是语音播报能长期留在桌面而不被用户关掉的关键；无界重试的提醒系统在第二次失败时就已经变成噪声源。

### 8.5 语音播报的效能交互设计与三套 Prompt Pro 模板

`GLOSSARY.md` 对「周期节律报」规定了产品级交互规范：拒绝流水账罗列，必须指出完成度、关键进展与阻塞项，篇幅适配 **30–40 秒**语音播放 `[来源: L2-GLOSSARY.md:L30]`。**推断**：这一约束对应认知负荷工程的三条原则——**免视**（听觉通道不抢视线，§4.3）、**可中断**（`stop_playback()` 让播报服从人而非反过来）、**非流水账**（30–40 秒的容量上限强迫只播「完成度 + 进展 + 阻塞」三类决策相关信息，而非逐条念清单）。

`WORKBENCH.md` §2 提供三套面向番茄钟与 Agent 协同的 Prompt Pro 模板，与引擎模板形成「人工深度版 / 本地固定版」的分工：模板 1「头脑风暴与周期检查指令」要求以资深独立游戏制作人视角每 10 分钟给 1 组高胜率核心机制切片（含 Hook、受众画像与 MVP 玩法）、每次 ≤200 字、等待满意度裁决，对应 `IdeaRotator` + `_handle_interval_check()` `[来源: L2-WORKBENCH.md:L52-L60]`；模板 2「晨间唤醒与人体操作手册执行」要求饮水、拉伸、梳理今日唯一第一优先心流任务，输出适合 30 秒朗读的短文由 Edge-TTS 播报，对应 `MORNING_HABIT` `[来源: L2-WORKBENCH.md:L62-L68]`、`[来源: L1-src/tomato_clock/briefing_engine.py:L106-L115]`；模板 3「夜间收官与哄睡减压指令」要求总结今日完成、把未完成打包挂入明日待办、关闭屏幕并做 3 次深呼吸，对应 `SLEEP_SOOTHE` `[来源: L2-WORKBENCH.md:L70-L76]`、`[来源: L1-src/tomato_clock/briefing_engine.py:L117-L126]`。

**诚实缺口**：自动调度路径 `BriefingScheduler.check()` 调用 `self._engine.generate_brief(brief_type)` 时未传番茄数参数，因此三档自动简报中的 `completed_pomodoros_hour` 与 `total_pomodoros_today` 恒为默认 `0`；手动 `trigger_briefing()` 则传 `completed_pomodoros_hour=1 if FOCUS else 0`（一个占位式布尔值）与 `total_pomodoros_today=self.timer.completed_pomodoros`（进程内累计）`[来源: L1-src/tomato_clock/briefing_scheduler.py:L138]`、`[来源: L1-src/tomato_clock/gui_app.py:L892-L899]`。故 11:30/14:00/18:30 自动播报中的「累计专注 0 个番茄」并非真实统计，而是未接线参数的结果。

---

## 9. 反馈闭环与进度度量

### 9.1 反馈闭环的四条回路

本仓的反馈不是单一「日报」，而是四条尺度不同的回路：**10 分钟回路**（`ON_INTERVAL_CHECK` → 语音 + 二元裁决 → 写 `TODAY/DONE` 或 `BLOCKER/WAITING_AGENT`）`[来源: L1-src/tomato_clock/gui_app.py:L862-L887]`；**每小时回路**（`HOURLY` 模板，设计上报过去一小时番茄数、推进中任务、当前阻塞）`[来源: L1-src/tomato_clock/briefing_engine.py:L46-L68]`；**日/周/月回路**（`MORNING` 11:30、`NOON` 14:00、`EVENING` 18:30 与 `BoardEngine` 的 `TODAY/WEEK/MONTH` 四级视图）`[来源: L1-src/tomato_clock/briefing_engine.py:L18-L22]`、`[来源: L1-src/tomato_clock/board_engine.py:L9-L13]`；**死清单回路**（14 天阈值 → 巡检 → 人审归档 → 清除率刷新）`[来源: L1-src/tomato_clock/gui_app.py:L739-L765]`。四者共同构成一个「短周期促行动、长周期看方向、清理周期控熵」的节律系统。

### 9.2 唯一已落地的产品级成功指标

D-016 明确把**死清单清除率 = archived ÷ (archived + currently dead)** 定为产品成功指标，理由是直接操作核心定位「吃掉死清单」，并可由 `dead_list_stats()` 计算、在 Tk `clearance_lbl` 与 web `#deadStat` 呈现 `[来源: L2-docs/USER_DECISIONS.md#D-016]`、`[来源: L1-src/tomato_clock/board_engine.py:L223-L241]`、`[来源: L1-src/tomato_clock/gui_app.py:L372-L377]`、`[来源: L1-docs/demo/tomato_clock_app.html:L935-L937]`。这是当前**唯一**从用户决策下沉到引擎、GUI 与伴随端三层的产品级量化指标。其口径边界已在 §7.2 指出：衡量过期候选的处理彻底度，非产出价值，且空看板默认 100%、批量归档可快速拉满。

### 9.3 估算偏差记录与统计缺口（诚实写）

Cirillo 官网把「effort estimation」列为方法核心目标之一，强调计划与实际的对照 `[来源: L3-Cirillo官网, 仅供参考]`。本仓的**代码事实**是：

1. **没有番茄数的持久化统计**。`completed_pomodoros` 仅是 `TimerEngine` 的内存计数器 `[来源: L1-src/tomato_clock/timer_engine.py:L36]`；`BoardItem` 与 JSON 快照均无番茄字段 `[来源: L1-src/tomato_clock/board_engine.py:L23-L31]`、`[来源: L1-src/tomato_clock/board_engine.py:L251-L255]`。
2. **没有中断次数统计**。§3.3 已述，状态机无中断事件与计数。
3. **没有估算偏差台账**。`BoardItem.metadata` 虽是自由字典，但 `add_item()` 不写入 `estimated_pomodoros` / `actual_pomodoros` / `estimate_error`，GUI 也无填报入口 `[来源: L1-src/tomato_clock/board_engine.py:L103-L132]`、`[来源: L1-src/tomato_clock/gui_app.py:L901-L936]`。
4. **简报中的番茄数是未接线的占位/内存值**，见 §8.4。

**推断（可证伪的改进假设，非已实现功能）**：H-A 若把 `estimated_pomodoros` 与每次 `ON_SESSION_COMPLETE` 的 `actual_pomodoros` 以 `item_id` 关联持久化，则用户对「任务要几个番茄」的估算偏差可在 2–4 周内收敛；**推翻条件**：连续 4 周记录后偏差分布无下降趋势，或用户根本不填写估算值。H-B 若显式记录 `pause()` / `reset()` 的触发时刻与归因标签（内部中断 / 外部打断 / 任务完成提前退出），则「中断次数」可作为注意力保护效果的代理指标；**推翻条件**：记录本身显著增加操作摩擦导致用户绕过计时器，或归因标签在 2 周内缺失率 >50%。H-C 若把 `find_dead_items()` 的判死基准从 `created_at` 改为 `max(created_at, last_touched_at)` 并保留 `last_touched_at`，则可消除「活跃但老任务被误判」；**推翻条件**：真实使用数据显示被误判比例 <5%，且引入时间戳维护的复杂度高于收益。三项均为**假设，不是本仓现有能力**。

---

### 9.4 为什么拒绝以番茄数作为产品级 KPI

**推断**：市面上多数计时类应用把「累计番茄数」或「连续打卡天数」做成主指标，但这类指标与本仓的产品本体论存在结构性冲突。第一，`TimerEngine.completed_pomodoros` 度量的是**计时器走完 25 分钟的次数**，不证明任务推进，更不证明过期承诺被处理 `[来源: L1-src/tomato_clock/timer_engine.py:L36]`、`[来源: L1-src/tomato_clock/timer_engine.py:L95-L102]`；第二，番茄数天然奖励「挑容易的任务凑数」，与 Cirillo 官网强调的 effort estimation 与 cutting interruptions 目标相反 `[来源: L3-Cirillo官网, 仅供参考]`；第三，番茄数高而死清单不降，恰好是「忙碌但吞吐停滞」的典型症状。D-016 选择死清单清除率而非番茄数，本质是把成功定义从**投入量**改为**承诺库的代谢率** `[来源: L2-docs/USER_DECISIONS.md#D-016]`。这一选择的代价是冷启动期看板为空时清除率显示 100%、且指标可被批量归档推高（§7.2）；因此在可证伪假设 H4 中明确列出了它的失效条件。若要补足而不背弃本体论，更合理的下一指标是「14 天内 `DONE` 条目数 / 新增条目数」或「估算偏差收敛曲线」，但两者当前均未实现，不得写成本仓已有能力。

## 10. 效能软件的本地优先与工程约束

### 10.1 本地优先、快照与边界

D-011 裁定「local-first + optional one-click JSON snapshot export (no cloud sync)」，直接依据 `docs/spec.md` §7 与种子规格中「跨机器同步明确排除」的边界 `[来源: L2-docs/USER_DECISIONS.md#D-011]`、`[来源: L2-docs/spec.md:L120-L125]`。代码事实：看板默认落在 `.scratch/board_data.json`，想法池落在 `.scratch/game_ideas.json`，TTS 缓存落在 `.scratch/audio`，快照导出到 `.scratch/exports/tomato_snapshot_<YYYYMMDD_HHMMSS>.json`，全为本机文件系统，无网络上传代码 `[来源: L1-src/tomato_clock/board_engine.py:L63]`、`[来源: L1-src/tomato_clock/idea_rotator.py:L85]`、`[来源: L1-src/tomato_clock/voice_service.py:L17]`、`[来源: L1-src/tomato_clock/gui_app.py:L767-L776]`。唯一出网点是 `edge_tts.Communicate` 合成语音，失败即降级本地 `say` `[来源: L1-src/tomato_clock/voice_service.py:L79-L96]`。**推断**：对效能软件而言，本地优先不是部署偏好而是**信任前提**——任务清单与死清单包含个人承诺与放弃决策，一旦绑定云同步，用户会本能地减少「诚实标记死亡」的意愿，反而削弱核心机制；一键 JSON 快照在零服务依赖下提供了可迁移性与灾备出口。

原子性方面的不均衡须诚实记录：`BoardEngine._save()` 与 `export_snapshot()` 用 `fsync + os.replace` `[来源: L1-src/tomato_clock/board_engine.py:L83-L101]`、`[来源: L1-src/tomato_clock/board_engine.py:L243-L261]`，而 `IdeaRotator._save()` 仍是直接 `open(..., "w")` + `json.dump`，无临时文件替换 `[来源: L1-src/tomato_clock/idea_rotator.py:L105-L110]`。

### 10.2 macOS-only 与 Tk≥8.6

D-012 保持「macOS-only full support」，其他平台以可操作错误快速失败 `[来源: L2-docs/USER_DECISIONS.md#D-012]`；`start.sh` 与 `run.py` 的解释器探测、Tk≥8.6 守卫、`FlatButton` 对 Aqua 的适配、`afplay`/`say -v Tingting` 降级链共同构成这一平台契约 `[来源: L1-start.sh:L42-L75]`、`[来源: L1-run.py:L147-L199]`、`[来源: L1-src/tomato_clock/gui_app.py:L30-L38]`、`[来源: L1-src/tomato_clock/voice_service.py:L98-L108]`。`AGENTS.md` 硬红线 #6 同时禁止入库密钥、用户数据、构建产物与机器特定绝对路径 `[来源: L2-AGENTS.md:L54]`。

### 10.3 Web 伴随端与派生定位

D-002 锁定 Tk 桌面为日常正本、功能 web 端为**叠加伴随而非替代** `[来源: L2-docs/USER_DECISIONS.md#D-002]`、`[来源: L2-docs/VISION.md#V-02]`、`[来源: L2-docs/SPEC_PHASE2.md:L81]`。单文件 `docs/demo/tomato_clock_app.html` 具备真实倒计时、四级看板、`localStorage` 命名空间 `yh_tomato_clock.webapp.v1`、胶囊切换、4 主题、死清单巡检与清除率、快照导出；其存储层全程 `try/catch` 加内存回退，以应对 Safari `file://` 下 `localStorage` 被禁用 `[来源: L2-docs/VISION.md:L50]`、`[来源: L1-docs/demo/tomato_clock_app.html:L594-L618]`。XSS 安全方面，任务文本、倒计时、状态徽标、清理率与空态提示均通过 `textContent` 写入，唯一 `innerHTML` 用法是 `el.boardList.innerHTML = ''` 清空容器，不构成注入面 `[来源: L1-docs/demo/tomato_clock_app.html:L741-L749]`、`[来源: L1-docs/demo/tomato_clock_app.html:L825-L860]`、`[来源: L1-docs/demo/tomato_clock_app.html:L935-L937]`。测试与验收笔记明确 web 端计时器状态**故意不跨刷新持久化**，任务与主题持久化 `[来源: L2-docs/ACCEPTANCE_REPORT.md:L119]`。**推断**：伴随端与桌面端不共享存储且互不回写，从物理上防止「两个事实源」漂移，这正是 D-002「additive, never a replacement」的工程落实。

### 10.4 L0–L5 自治分级与绿黄红叠加如何服务「人机在环」

`docs/LEVELS.md` 把 Agent 自治度分为 L0（只读规划）、L1（本地改与本地测试）、L2（推分支开草稿 PR 附证据）、L3（仅合并全绿范围内 PR）、L4（有界自主修复）、L5（提出治理变更建议），默认启用 L0–L3，L4–L5 文档化但禁用直到 owner 显式开启；叠加的绿/黄/红风险分级分别对应「自动化验收完整可免人批」「证据不全或触碰共享正本需一次人类决定」「治理/权限/冲突风险禁止 Agent 合并、等 admin 决定」`[来源: L2-docs/LEVELS.md:L6]`、`[来源: L2-docs/LEVELS.md:L16-L38]`。`docs/DECISIONS.md` 的 A/B/C 决议类与 `AGENTS.md` R5 绿黄红评级进一步把「能不能做」与「能不能替人决定」解耦 `[来源: L2-docs/DECISIONS.md:L3-L13]`、`[来源: L2-AGENTS.md:L133-L154]`；治理面路径由 `.agent-gate.conf` 的 `GOV_PATHS_RE` 锁定，改动即红级 `[来源: L1-.agent-gate.conf:L10-L11]`。

**推断（与本产品域的关系）**：这套分级是「人机在环」在**开发侧**的同构实现，与产品侧 `_on_intake_submit()` 弹窗、`_review_dead_items()` 归档确认构成双层保护：L0–L3 允许 Agent 自主推进机械性工作（对应 A 类），而 L4–L5 与黄/红级强制回到人类（对应 B/C 类与「沉默不等于批准」）。`docs/LEVELS.md` 第 40–48 行规定 Agent 不得自我提级、超限必须停并开异常 issue `[来源: L2-docs/LEVELS.md:L40-L48]`，这与 `GLOSSARY.md`「未答复视为未批准」是同一条边界的不同表述。

### 10.5 19 个测试文件构成的证据基线

`tests/` 下 19 个文件可按产品域分为四组，**92 条测试全绿**是截至 2026-12-26 的最新已记录基线（81 条 + `tests/test_dead_list_policy.py` 新增 11 条），早先的 43/43 与 `TECHNICAL_MANUAL.md` §二所载「43/43」均已过时，不可再引为当前口径 `[来源: L2-docs/ACCEPTANCE_REPORT.md:L138-L144]`、`[来源: L2-TECHNICAL_MANUAL.md:L75-L92]`：

| 组 | 测试文件 | 守护的产品域不变量 |
|---|---|---|
| 时间与节律 | `test_timer_engine.py`、`test_briefing_engine.py`、`test_briefing_scheduler.py`、`test_gui_scheduler_wiring.py` | 10 分钟块单次触发、首轮 5 分钟短休、三档时钟注入与 once/day、GUI 主线程接线 `[来源: L1-tests/test_timer_engine.py:L35-L59]`、`[来源: L1-tests/test_briefing_scheduler.py:L29-L112]`、`[来源: L1-tests/test_gui_scheduler_wiring.py:L31-L53]` |
| 看板与死清单 | `test_board_engine.py`、`test_board_memory_mode.py`、`test_dead_list_policy.py` | 四级 CRUD、`:memory:` 真内存与去重、14 天阈值、人审归档、清除率、快照原子性 `[来源: L1-tests/test_board_memory_mode.py:L19-L44]`、`[来源: L1-tests/test_dead_list_policy.py:L43-L128]` |
| 捕获与交互 | `test_intake_parser.py`、`test_new_specs.py`、`test_idea_rotator.py`、`test_gui_integration.py`、`test_liquid_glass.py`、`test_startup_theme.py` | 类别/节拍/阻塞解析、200 字外本地 MVP 三步切片、弹窗确认、胶囊与置顶、四主题实际着色 `[来源: L1-tests/test_intake_parser.py:L14-L28]`、`[来源: L1-tests/test_idea_rotator.py:L19-L44]`、`[来源: L1-tests/test_gui_integration.py:L24-L40]` |
| 语音与工程闸门 | `test_voice_service.py`、`test_tk_guard.py`、`test_guard_integration.py`、`test_levels_modules.py`、`test_template_contracts.py`、`test_exception_inbox.py` | 降级 `say` 进程可停止、Tk≥8.6 守卫与 re-exec 哨兵、L0–L5 模块契约、治理正本条款 `[来源: L1-tests/test_voice_service.py:L45-L102]`、`[来源: L1-tests/test_tk_guard.py:L16-L24]`、`[来源: L1-tests/test_guard_integration.py:L30-L52]` |

**推断**：这套基线的意义在于把「注意力保护」这类软性体验目标翻译成了可回归的硬断言——主题是否真的变更了控件背景、TTS 失败是否真的可停止、内存模式是否真的不写盘，全部以退出码而非口述保证。它与 `AGENTS.md` 硬红线 #4「证据先于宣布完成」构成同一条纪律 `[来源: L2-AGENTS.md:L52]`。

---

## 11. OpenLLMWiki 的可迁移机制（严格限定为方法附录，不是产品域知识）

> 边界声明：本章**只谈知识治理方法**，不谈神经渲染、回测分数或预测结论；源仓 `YuHang-OpenLLMWiki` 的领域内容与本仓产品域无关 `[来源: L2-docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:L10-L12]`。以下 4 条逐条给出「本域落地位置 + 明确拒绝什么」。

### 11.1 机制一：人审裁决（silence is not approval）

源仓宪法要求零谄媚、以最强反方论据写入 `strongest_dissent`，并把 `raw/` 设为人类主导只读领地，除显式指令外禁止 Agent 增删重命名 `[来源: L3-/tmp/YuHang-OpenLLMWiki/AGENTS.md:L9-L21]`。**本域落地位置**：`docs/USER_DECISIONS.md` 的沉默非批准规则 `[来源: L2-docs/USER_DECISIONS.md:L7]`、`docs/DECISIONS.md` A/B/C 分类与四条硬规则 `[来源: L2-docs/DECISIONS.md:L7-L27]`、产品输入口 `_on_intake_submit()` 弹窗 `[来源: L1-src/tomato_clock/gui_app.py:L924]`、死清单 `_review_dead_items()` 归档确认 `[来源: L1-src/tomato_clock/gui_app.py:L756]`。**明确拒绝**：拒绝 `ALLOW_RAW_REORGANIZE` 环境变量后门 `[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L379-L395]`；本仓唯一开关是用户的明确指令，写在 `docs/USER_DECISIONS.md` change log 中，不引入 env 旁路。也拒绝把「用户 14 天没点巡检」解释为同意自动归档。

### 11.2 机制二：偏差写回

源仓协议规定滚动回测踩空后必须把偏差写回 `entity/*.md` 的「历史误区与失效案例」、降级旧结论为 `contested/archived`，并记录「推演校准法则」`[来源: L3-/tmp/YuHang-OpenLLMWiki/AGENTS.md:L43-L49]`。**本域落地位置**：本仓「踩空」的等价物是测试失败、独立 council 阻塞项、用户不满意，落点为 `memory/symptom-routing.md`、`memory/invariants.md` 与 `.agent/inbox/` 人审合入通道，以及 `AGENTS.md#沉淀纪律` `[来源: L2-AGENTS.md:L205-L212]`；产品侧则对应 `_handle_interval_check()` 点「否」→ 写 `BLOCKER/WAITING_AGENT` 并 `next_idea()` `[来源: L1-src/tomato_clock/gui_app.py:L881-L886]`。**明确拒绝**：拒绝 9 窗口回测表与 87.3% 自报准确率 `[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L435-L445]`，拒绝把年度 Ground Truth 与「命中即维持 solid」的自动化升级塞进 25 分钟计时器——番茄钟的裁决是当下满意度，无客观年度真值。

### 11.3 机制三：派生视图只读

源仓 `wiki-visualize` 外挂明确「只读派生、禁止回写、过期即重生成」，视图不得成为第二事实源，且 `graphify` 适配器为 `enabled: false` 的 placeholder `[来源: L3-/tmp/YuHang-OpenLLMWiki/AGENTS.md:L64-L71]`。**本域落地位置**：`docs/speckit_workbench.html`、`docs/demo/tomato_clock_app.html`、`docs/demo/mg_showcase_video.html` 作为展示/伴随产物，正本仍是 `docs/spec.md`、`docs/VISION.md`、`docs/USER_DECISIONS.md` 与 `src/`；`AGENTS.md#事实优先级` 规定「用户自有文档 > 当前代码 > 本文件 > docs/ 下旧长文」`[来源: L2-AGENTS.md:L16-L20]`。**明确拒绝**：拒绝在展示页手改「终端凭据 PASS 收据」或把 web 端 localStorage 当作看板正本；`docs/ACCEPTANCE_REPORT.md` 要求命令原文输出或真实截图 `[来源: L2-docs/ACCEPTANCE_REPORT.md:L3]`。

### 11.4 机制四：规范词库归一 / 可达性闸门

源仓以 `canonical-terms.json` 把别名折叠到唯一 canonical 标识 `[来源: L3-/tmp/YuHang-OpenLLMWiki/AGENTS.md:L17-L19]`。**本域落地位置**：`GLOSSARY.md` 是术语定义正本并要求「禁止随意改动或指代不清」`[来源: L2-GLOSSARY.md:L3]`；`scripts/check-refs.py` 把可达性变成机判——区分 Markdown 链接、行内代码路径与裸路径，校验 `file:line` 不越界、md `#锚点` 存在，退出码 `0=全部可达 / 1=有不可达 / 2=用法错误`，并已接入 `pr-gate` 第 5 闸门 `[来源: L1-scripts/check-refs.py:L8-L29]`、`[来源: L2-AGENTS.md:L156-L170]`。**明确拒绝**：拒绝源仓 `bin/wiki-lint.mjs` 所谓「AST」的伪 AST 正则检查与 `L212` 丢弃 `:L` 行号锚点的缺陷 `[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L228-L235]`、`[来源: L2-docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:L468-L475]`；本仓 Python 实现保留并校验 `#` 锚点与行号上界。**明确判断**：本仓 R1（主线脏检查 + `merge-tree` 冲突试算 + 基线包含 + 本地/远端同步）、R1.1（`CHECK_TIMESTAMP` + `MAIN_HEAD` 同源、TTL 10 分钟、新提交/脏树/新 push 立即失效）、R5（绿/黄/红评级与只升不降、独立 reviewer 不得自评）与 `check-refs.py` 在机器闸门上**已强于源仓** `[来源: L2-AGENTS.md:L57-L84]`、`[来源: L2-AGENTS.md:L133-L177]`。因此迁移方向是用本仓 Python 闸门补强，而非引入 Node CLI 与 `.obsidian/`。

---

## 12. 可证伪假设、盲区与后续 18 条域术语索引

### 12.1 本档案自身的可证伪假设

| # | 假设 | 什么证据出现即推翻 |
|---|---|---|
| H1 | 本仓的真实产品价值集中在「吃掉死清单」而非 25 分钟倒计时 | 用户访谈或行为日志显示关闭死清单巡检后留存与主观满意度无变化，而仅保留计时/主题即足够 |
| H2 | 640×52 胶囊 + 置顶 + 四主题 + 语音共同降低切换上下文成本 | 真实使用中出现「因胶囊太窄而频繁展开看板」或「语音播报被普遍静音/立刻 `stop_playback()`」的观察证据 |
| H3 | 人审弹窗是防清单污染的有效背压而非纯摩擦 | 用户大量取消弹窗并转向绕过 `dock_entry` 直接手改 JSON，或误分类率在取消样本中并不高于确认样本 |
| H4 | D-016 清除率可作为「吃掉死清单」的可操作代理指标 | 出现清除率长期 100% 但看板实际再次堆积过期条目的实例（说明指标被批量归档操纵） |
| H5 | L0–L5 + 绿黄红 + 沉默非批准在产品侧与开发侧构成一致的人机在环 | 开发侧出现 Agent 自行把 C 类方向降级为 A 类并合入的记录，或产品侧出现未经确认自动改状态的代码路径 |
| H6 | §11 的四条治理机制可迁移且不会把源仓领域内容带进本仓 | 后续术语/档案再次出现神经渲染回测、87.3%、9 窗口等与番茄钟无关的条目 |

### 12.2 六个产品域缺口（诚实列出）

1. **中断记录缺失**：`TimerEngine` 无中断事件、原因与计数，`pause()/reset()` 不记账 `[来源: L1-src/tomato_clock/timer_engine.py:L4-L66]`、`[来源: L1-src/tomato_clock/gui_app.py:L816-L837]`。
2. **估算偏差统计缺失**：无 `estimated/actual pomodoros` 字段与持久化台账，简报番茄数为占位/内存值 `[来源: L1-src/tomato_clock/board_engine.py:L23-L31]`、`[来源: L1-src/tomato_clock/gui_app.py:L892-L899]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py:L138]`。
3. **白噪音混音未实现**：`WORKBENCH.md` Todo 第 3 项，D-014 排第 1 位 roadmap，属当前愿景范围之外 `[来源: L2-WORKBENCH.md:L38]`、`[来源: L2-docs/USER_DECISIONS.md#D-014]`。
4. **本地 ASR 未实现**：Todo 第 1 项、D-014 第 2 位；`BLK-001` 明确在无麦克风权限时以文本 Dock 降级 `[来源: L2-WORKBENCH.md:L36]`、`[来源: L2-WORKBENCH.md:L43]`、`[来源: L2-docs/USER_DECISIONS.md#D-014]`。
5. **Obsidian / Notion 导出未实现**：Todo 第 2 项、D-014 第 3 位；当前仅有通用 JSON 快照 `[来源: L2-WORKBENCH.md:L37]`、`[来源: L2-docs/USER_DECISIONS.md#D-011]`。
6. **跨机器同步明确不做**：种子规格与 `docs/spec.md` §7、`PRODUCT_MANUAL.md` §二共同排除，不是缺陷 `[来源: L2-docs/spec.md:L124]`、`[来源: L2-PRODUCT_MANUAL.md:L58]`。

附带技术债（非六个域缺口之列，供后续排期）：`completed_pomodoros` 未按 `GLOSSARY.md:L10` 持久化；`find_dead_items()` 以 `created_at` 代替「未触碰」；`ARCHIVED` 无恢复入口；`_review_dead_items()` 为批量确认而非逐条；`IdeaRotator._save()` 非原子写 `[来源: L1-src/tomato_clock/idea_rotator.py:L105-L110]`。

### 12.3 即将蒸馏的 18 条域术语候选名称（不与既有 15 条重复）

下列 18 条为本档案对应的**候选术语名**，供后续 Prompt-Pro 契约中的 `GLOSSARY.md` 增补与 `canonical-terms-expert.json` 重建裁决；此处仅列名称与锚点，不作为已生效正本术语：

| # | 候选规范术语 | 英文标识 | 档案锚点 |
|---|---|---|---|
| 1 | 不可中断承诺 | Uninterrupted Commitment | §3.2 |
| 2 | 强制休息门 | Mandatory Break Gate | §3.1–3.2 |
| 3 | 时间盒切分 | Timebox Slicing | §3.2 |
| 4 | 实施意图触发器 | Implementation-Intention Trigger | §3.2 |
| 5 | 注意力残留缓冲 | Attention-Residue Buffer | §4.1 |
| 6 | 就绪恢复线索 | Ready-to-Resume Cue | §4.1 |
| 7 | 一键胶囊降载 | Capsule Load-Shedding | §4.2 |
| 8 | 角色化主题映射 | Role-Based Theme Mapping | §4.2 |
| 9 | 免手语音通道 | Hands-Free Voice Channel | §4.3 / §8.4 |
| 10 | 主线程节拍守卫 | Main-Thread Tick Guard | §4.4 |
| 11 | 模糊摄入解析 | Fuzzy Intake Parsing | §5.2 |
| 12 | 沉默非批准闸门 | Silence-Is-Not-Approval Gate | §5.3 |
| 13 | 死清单候选 | Dead-List Candidate | §7.1 |
| 14 | 死清单清除率 | Dead-List Clearance Rate | §7.1–7.2 / §9.2 |
| 15 | 人审归档 | Human-Confirmed Archival | §7.1–7.2 |
| 16 | 阻塞点依赖语义 | Blocker Dependency Semantics | §8.1 |
| 17 | 注入时钟节拍器 | Clock-Injectable Scheduler | §8.2 |
| 18 | 语音可中断降级链 | Interruptible Voice Fallback Chain | §8.3 |

与 `GLOSSARY.md` 既有 15 条基础术语（`番茄钟会话`、`短休息`、`长休息`、`周期轮次`、`任务对齐工单`、`周期轮询检查`、`脑暴想法池`、`沉淀想法`、`对话/语音输入口`、`Agent 任务吞吐看板`、`周期检查锚点`、`时间颗粒度四级视图`、`语音播报合成`、`周期节律报`、`语音输入/转写通道`）及 16 条治理术语均无重名 `[来源: L2-GLOSSARY.md:L7-L54]`。

---

> 本档案由 AI 辅助整理，仅用于本仓领域知识梳理；外部 L3 来源均标注「仅供参考」，产品效果与用户行为结论待真实使用数据检验。
