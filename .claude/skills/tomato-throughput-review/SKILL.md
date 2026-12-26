---
name: tomato-throughput-review
description: >
  触发：10 分钟检查锚点、每小时小结、11:30/14:00/18:30 定时简报、晨间唤醒或夜间收官，需要把四级看板与计时状态转为 30–40 秒语音/文本吞吐复盘时。
  不适用于：纯代码修复验收、无真实看板数据、把番茄数当 KPI、或要求统计中断次数/估算偏差（当前未实现）。
source: distilled from docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md §3, §4, §8, §9
version: 1.0.0
---

# tomato-throughput-review · 番茄钟吞吐与节拍复盘

## 结论

每次节拍复盘按固定三段输出，适配 30–40 秒语音播报：

`完成度（本段推进了什么） → 关键进展（日/周/月哪一级动了多少） → 阻塞与下一步（卡在谁/什么上、下一段只守哪一件事）`

简报是**决策触发器**，不是流水账；由 `briefing_engine.py` 生成内容、`briefing_scheduler.py` 注入时钟按时触发、`voice_service.py` 按 `edge-tts → afplay → say` 降级播报且可被 `stop_playback()` 中断 `[来源: L1-src/tomato_clock/briefing_engine.py]`、`[来源: L1-src/tomato_clock/briefing_scheduler.py]`、`[来源: L1-src/tomato_clock/voice_service.py]`。

## 为什么（带证据）

- 简报节奏已被用户裁定：11:30 / 14:00 / 18:30 由 `BriefingScheduler` 注入时钟、once/day、有界重试地触发；每小时小结与 10 分钟 Agent 节拍由 `TimerEngine` / 简报链路分别发出，两条链分工明确且测试可复现 `[来源: L2-docs/USER_DECISIONS.md（D-010）]`、`[来源: L1-tests/test_briefing_scheduler.py]`。
- `WORKBENCH.md` 的 Prompt Pro 模板库给出了三套人声场景：晨间唤醒 + 人体操作手册、25 分钟/10 分钟周期检查、夜间收官与哄睡减压，均要求 30 秒可朗读 `[来源: L2-WORKBENCH.md:L48-L70]`。
- 认知依据：未完成任务切换会产生注意力残留，切换前留下「就绪恢复线索」可减轻损耗；if-then 实施意图把动作绑定到具体时刻与线索，降低启动阻力 `[来源: L2-Leroy2009]`、`[来源: L2-Gollwitzer1999]`。
- 本仓当前**没有**中断记录与估算偏差的持久化台账，定时简报的番茄数为占位/内存值；因此复盘只陈述代码已支持的字段，不得编造统计 `[来源: L2-docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md（§9.3）]`。

## 怎么防再犯（可断言的检查）

| 检查 | 断言 | 失败动作 |
|---|---|---|
| R1 三段齐备 | 完成度 / 关键进展 / 阻塞与下一步三段都存在 | 缺任一段 → 补齐再播报 |
| R2 篇幅 | 朗读稿 30–40 秒量级（约 90–130 汉字），无长句堆叠 | 超长 → 只留最重要的一条阻塞与下一步 |
| R3 层级对齐 | 日 Tasklist / 周 Phase / 月 Milestone / 阻塞树按 `HorizonLevel` 取值，不混报 | 出现非法层级 → 重读看板 |
| R4 阻塞优先 | 有活跃阻塞时必须在末段点名 `get_active_blockers()` 结果 | 跳过阻塞 → 重写末段 |
| R5 不编造数字 | 不报未实现的中断次数、估算偏差或持久化番茄总数；番茄数仅取当前内存/占位值并标明口径 | 出现无来源统计 → 删除该数字 |
| R6 可中断 | 播报句柄由 `RLock` 保护、`stop_playback()` 可终止全链 | 出现不可中断的降级语音 → 按 `SPEC_PHASE2.md` B1/B2 修复 |
| R7 不骚扰 | 注入时钟、once/day、失败有界重试；同一时刻不重复触发 | 重复播报 → 停并核对调度器 |

验收命令（已验证）：`python3 -m unittest discover -s tests`；改动文档后追加 `python3 scripts/check-refs.py --json <目标文件>`。

## 不调的情况

- 纯代码修复、单测验收或文档检查：不需要番茄钟吞吐复盘。
- 用户要求「统计这个月被打断几次 / 估算准不准」：当前无台账，先说明缺口，不要拿内存值冒充。
- 把番茄数、完成条数当成产品级 KPI：本仓 D-016 已裁定成功指标为死清单清除率 `[来源: L2-docs/USER_DECISIONS.md（D-016）]`。
- 需要自动隐藏看板或自动归档条目：违反 D-005 / D-007 的人审与手动切换边界。

## 反模式（明确禁止）

- 不复述源仓「87.3% 准确率」「9 窗口回测」或 2027 神经渲染预测；那属于方法附录且等级 3 仅供参考 `[来源: L2-docs/EXPERT_GLOSSARY.md（§3）]`。
- 不在工作线程调用 `root.after()`，不使用 `root.update()`（Tk 8.5.9 挂死）；节拍必须在主线程 `[来源: L1-docs/spec.md（D-04）]`。
