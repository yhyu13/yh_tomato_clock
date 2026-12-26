---
name: falsifiable-claim-gate
description: >
  触发：在定稿任何前瞻判断、预测、产品/架构方向、决策建议或结论卡之前，为每条主张补齐
  可量化证伪条件、反方最强论据与采纳代价，防止「把假设写成完成」和「谄媚附和」。
  不适用于：纯代码修复、已冻结 spec 的实现、机械排版与格式整理。
source: distilled from YuHang-OpenLLMWiki (fc6573db) via docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md
version: 1.0.0
---

# falsifiable-claim-gate · 可证伪主张闸门

## 结论

凡涉及「未来会怎样 / 该选 A 还是 B / 这个方案可行」的判断，定稿前每条主张必须同时带三项：

1. **证伪条件**（`falsification_condition`）：什么**可观测、可检查**的证据出现时，本主张必须撤回或降级；
2. **铁人反方辩护**（`strongest_dissent`）：以最强、最公平的方式写出反方论据，禁止稻草人；
3. **采纳代价与代偿**（`adoption_cost`）：采纳该主张要付出什么、靠什么补偿。

三项缺一，视为未完成，不得宣布定稿。

## 为什么（带证据）

- 源仓 `W/bin/wiki-lint.mjs:L193-L200` 把 `falsification_condition` 与 `strongest_dissent` 设为结论卡硬门槛，并把两者以字段级校验钉死，而不是靠 reviewer 自觉 `[来源: 1-W/bin/wiki-lint.mjs:L193-L200]`。
- 源仓 `W/AGENTS.md:L8-L20,L51-L60` 将「零谄媚 + 铁人辩护」写入 Agent 宪法，目的是阻断凭空脑洞与迎合 `[来源: 2-W/AGENTS.md:L8-L20,L51-L60]`；本仓 `P/docs/DECISIONS.md:L17-L19` 则把「Do not demote C to A because the answer seems obvious」列为最高产返工源 `[来源: 2-P/docs/DECISIONS.md:L17-L19]`。
- 源仓自身也暴露了形式主义反例：用 10 字符长度阈值代替语义可检查，以及 `W/bin/wiki-lint.mjs:L212` 丢弃 `#L` 行号锚点导致物理反链失效 `[来源: 1-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§12.2]`。因此本 skill 判**语义可检查**，不判字数。
- 分级口径继承 `P/.claude/skills/truth-seeking-research/SKILL.md:L27-L53`：等级 ≥3 的自述必须附「仅供参考」，作者自报的 87.3% 不得当作已验证事实 `[来源: 2-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§12.1]`。

## 怎么防再犯（可断言的那一步）

在写入判断类文档 / 决策表 / 验收槽时，逐条跑下面三问；任一答不出就补写或降级：

| 检查 | 断言 | 失败动作 |
|---|---|---|
| C1 证伪性 | 每条判断存在一条可执行的观测条件（命令退出码 / 数值阈值 / 真实设备结果 / 明确时间点），而非「效果不好」 | 补写可检查条件；写不出 → 标为假设或 Class C 待决，不写成完成 |
| C2 反方 | 存在反方最强论据，且不是 strawman | 补写；若反方无解，降级或改选方案 |
| C3 代价 | 写明采纳代价与代偿 | 补齐；无代价的选项通常是漏想了 |
| C4 等级 | 每条核心依据标注 `[来源: 等级-标识]`，等级 ≥3 附「仅供参考」 | 补分级或补 0–2 级交叉验证 |
| C5 可达性 | 引用路径通过 `python3 scripts/check-refs.py --json <目标文件>` 且 `problems` 为空 | 修断链 / 越界行号 / 失效锚点 |

独立 reviewer 在 `GRADE=` 块中逐条判定（`P/docs/REVIEW.md:L52`）；实现者不得给自己的判断类文档出评级（`AGENTS.md` §独立评审 FR-608）。

## 不调的情况

- 纯代码修复、已有失败测试的定位与修复：以 `python3 -m unittest discover -s tests -v` 退出码为准，不套三字段。
- 已冻结 spec 的实现执行、机械排版、翻译、格式整理。
- 一次性进度流水账（写进 `WORKBENCH.md` 或日报，不进知识层）。
- 番茄钟 10 分钟检查中的主观满意度裁决：可直接记录「满意/不满意」，但**不得**据此计算准确率或自动升格为不变量（源仓年度回测的 Ground Truth 在本仓不存在，见 `P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§12.3`）。

## 反模式（明确禁止迁移）

- 不复制 `W/skills/walk-forward-predict/SKILL.md`：该路径在 HEAD `fc6573d` 物理缺席 `[来源: 2-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§8.1]`。
- 不复制 9 窗口评分表、87.3% 准确率、2027 四大预测。
- 不复制 10 字符长度阈值与手工转录的 `[CHECK]` 终端凭据。
