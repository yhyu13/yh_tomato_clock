---
name: dead-list-triage
description: >
  触发：周期性日/周/月回顾、看板清理请求、或「清单太乱 / 吃掉死清单」场景，需要对超过 14 天未动的活跃条目做分诊时。
  不适用于：14 天内的活跃条目、无人值守自动归档、物理删除、或要求恢复已归档条目（当前无恢复入口）。
source: distilled from docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md §7 and §9
version: 1.0.0
---

# dead-list-triage · 死清单分诊与人审归档

## 结论

「吃掉死清单」不是删条目，而是**四步人审分诊**：

`find_dead_items(14 天) → 逐条呈现候选与理由 → 人类逐项裁决 → archive_item() + 复算清除率 + 导出快照`

唯一产品级成功指标是 `dead_list_stats()["clearance_rate"] = archived ÷ (archived + currently_dead)`；归档前必须有人在环，禁止静默或自动归档 `[来源: L1-src/tomato_clock/board_engine.py:L223-L241]`、`[来源: L2-docs/USER_DECISIONS.md（D-016）]`。

## 为什么（带证据）

- 本仓核心定位是「戴着传统番茄钟面具的轻量进度整理器（三合一），吃掉死清单」，而非单纯计时器；Cirillo 本人亦批评把整套方法压缩成「25 分钟 + 休息」的计时指令 `[来源: L2-docs/VISION.md（V-01）]`、`[来源: 3-Cirillo官网, 仅供参考]`。
- `BoardEngine.DEAD_AFTER_DAYS = 14`、`find_dead_items()` 排除 `DONE/REJECTED/ARCHIVED`、`archive_item()` 写入 `archived_at` 并落盘、`export_snapshot()` 输出本地 JSON 快照 `[来源: L1-src/tomato_clock/board_engine.py:L61,L174-L199,L201-L221,L243-L253]`。
- 从认知机制看，未决条目持续占据工作记忆（Zeigarnik 线索 + Leroy 注意力残留），但 Zeigarnik 效应的普适性已被 2025 元分析削弱，故此处只作**机制解释**，不作为效果承诺 `[来源: L2-Leroy2009]`、`[来源: 3-Zeigarnik1927及2025元分析, 仅供参考]`。
- 清单治理的失败模式是「只增不减」与「用批量归档刷指标」；因此归档要与清除率、快照同时出现，并保留可审计轨迹 `[来源: L2-docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md（§7.2）]`。

## 怎么防再犯（可断言的检查）

| 检查 | 断言 | 失败动作 |
|---|---|---|
| T1 候选口径 | 仅 `find_dead_items()` 返回的活跃条目；`DONE/REJECTED/ARCHIVED` 不入列 | 混入已完结条目 → 重算候选 |
| T2 口径诚实 | 明确说明当前实现以 `created_at` 判定，而非「最后触碰」 | 把现状称作未触碰追踪 → 立即更正 |
| T3 人在环 | 每条候选都有人类明确「归档 / 保留 / 改期」答复；未答复 = 保留 | 无人答复就调用 `archive_item()` → 停止 |
| T4 不做物理删除 | 归档只改 `ItemStatus.ARCHIVED` 并写 `archived_at` | 出现删除文件/条目 → 停止 |
| T5 指标复算 | 归档后重新调用 `dead_list_stats()`，并核对 `archived ÷ (archived + dead)` | 用番茄数或完成条数替代 → 改用清除率 |
| T6 快照留痕 | 清理结束后执行 `export_snapshot()` 生成 JSON 快照 | 无快照 → 补导出 |
| T7 已知限制 | 不宣称支持「逐条确认」或「ARCHIVED 恢复」（当前为批量确认、无恢复入口） | 超出实际能力承诺 → 更正 |

验收命令（已验证）：`python3 -m unittest discover -s tests`；改动文档后追加 `python3 scripts/check-refs.py --json <目标文件>`。

## 不调的情况

- 14 天内的活跃条目：直接推进，不做清理。
- 无人值守、批量静默归档或物理删除请求：拒绝执行并说明 D-007 人审边界。
- 需要恢复 `ARCHIVED` 条目：当前无恢复入口，先向用户说明缺口，不要手改 JSON 冒充功能。
- 仅做计时/bug 修复验收：走 `unittest` 与 `check-refs.py`，不需要清单分诊。
- 想把清除率当个人效率排名或团队绩效：指标仅用于自己「吃掉死清单」的吞吐复盘。

## 反模式（明确禁止）

- 不把 Dead-List 机制与源仓 `YuHang-OpenLLMWiki` 的年度回测、87.3% 自报准确率或神经渲染预测混写——那是方法附录，不是本产品域知识 `[来源: L2-docs/EXPERT_GLOSSARY.md（§3）]`。
- 不改 `docs/VISION.md` 与 `docs/USER_DECISIONS.md` 去迁就清理结果；两份为用户自有锁定文档。
