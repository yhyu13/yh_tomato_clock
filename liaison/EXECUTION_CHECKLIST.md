# 对接人执行清单 (Liaison Execution Checklist)

按阶段勾选。每一项都要留下可复核的证据（命令原文输出、截图路径、报告行号），不要只打勾。

---

## 0. 开工前

- [ ] 读完 `docs/spec.md`，尤其 §1（D-01..D-04 硬证据）、§3（S0–S5 任务与验收标准）、§7（非目标）。
- [ ] 读完 `PRODUCT_MANUAL.md`，理解「目标需求 → 解决方案对照表」的 10 行分别对应什么。
- [ ] 确认当前分支是 `main`：`git branch --show-current`。不是就停下，问用户，不自行切分支。
- [ ] 确认没有未提交的冲突改动：`git status --short`。有冲突或别人的半成品就停下上报，不动手清理。
- [ ] 确认自己只写 `liaison/` 下的文件；`PRODUCT_MANUAL.md` 与 `docs/HANDOFF.md` 由 agent 产出，对接人只读。

---

## 1. 每日

- [ ] 运行 `./start.sh --doctor`，**记录打印出的 Tk 版本**。低于 8.6（典型 8.5.9，Xcode Python）立即记阻塞，不继续验收。
- [ ] 运行全量测试 `python3 -m unittest discover -s tests -v`，记录通过数 / 失败数。失败数 > 0 不得报「可用」。
- [ ] 真实启动一次：`python3 run.py --theme liquid_glass`，确认窗口是完整仪表盘而非黑屏＋一个按钮；截图存 `.scratch/verify/`。
- [ ] 打开 `docs/speckit_workbench.html`（inline code，由 S2 产出），**记录页面显示的完成百分比**并与 `docs/spec.md` §6 的口径比对；不一致就记为问题。
- [ ] 把当天结果追加到下方「问题/阻塞记录表」，保持每日一行或一日多行。

---

## 2. 验收时

- [ ] 打开 `PRODUCT_MANUAL.md` §三「如何验收一个需求」，按步骤 0→8 顺序执行，不跳步。
- [ ] 对照 §一表格逐行点验：每行给出「通过 / 失败 / 阻塞」三选一，并写清证据路径。
- [ ] 主题专项必须截图肉眼比对（`--theme cyberpunk_neon`、`pro_studio`），不接受「grep 到 apply_theme 调用点」作为证据。
- [ ] 胶囊模式实测 `640×52` 收缩与恢复，并验证【悬浮置顶】跨窗口仍生效。
- [ ] 二次确认实测：Dock 输入测试句回车 → 弹确认卡片 → 点取消后看板不新增条目。
- [ ] 10 分钟节拍实测：开始专注后观察语音与确认框是否按时出现、是否只出现一次。
- [ ] 验收结论写入 `docs/ACCEPTANCE_REPORT.md`（inline code），不要留在聊天里。

---

## 3. 评审时

- [ ] 读 `docs/COUNCIL_REVIEW.md`（inline code，由 council 产出），逐条摘录三位 reviewer 的 `GRADE=` 与 blocker。
- [ ] 确认 round 2 是否达到 ≥2/3 `APPROVED` 共识；未达成则标记为「待修」，不放行。
- [ ] 把 blocker 原文（不要改写、不要润色成「安全可合并」）转给 agent manager，并附上自己的复现证据。
- [ ] **不自行批准**：对接人不代替 council 出评级，不把 `BLOCKED` 改写成 `SAFE_TO_MERGE`。
- [ ] reviewer 是独立上下文的 subagent；实现者不得给自己的产出评级 —— 发现违反即上报。

---

## 4. 交接时

- [ ] 确认以下文档存在且可打开：`PRODUCT_MANUAL.md`、`docs/PRODUCT_MANUAL.md`、`liaison/README.md`、本文件、`docs/spec.md`、`docs/PROMPT_PRO.md`、`docs/speckit_workbench.html`（inline code）、`docs/COUNCIL_REVIEW.md`（inline code）、`docs/ACCEPTANCE_REPORT.md`（inline code）。
- [ ] 把本次会话状态 dump 到 `docs/ACCEPTANCE_REPORT.md`（inline code）：任务编号、通过 / 失败数、证据路径、未决 blocker。
- [ ] 列出**未完成项**给下一场会话，明确每项：卡在哪、需要谁、最小下一步动作。
- [ ] 复查红线：没有 commit、没有 push、没有关 issue、没有改治理文件。
- [ ] 交接只交给用户；agent 之间不互相宣布「完成」。

---

## 5. 问题 / 阻塞记录表

模板（复制后逐行填写）：

| 日期 | 问题 | 证据 | 需要谁 | 状态 | 下次动作 |
|---|---|---|---|---|---|
| 2026-12-18 | 示例：Tk 8.5.9 下窗口黑屏 | `.scratch/verify/tk85_window.png`；`--doctor` 输出 8.5.9 | agent-s1 / 用户 | 阻塞 | 等 S1 启动守卫落地后用 Tk≥8.6 复验 |

填写约定：
- **证据**列写路径或命令原文输出，不写「我看到的」。
- **需要谁**写具体角色（agent-s1 / agent-s2 / council / 用户），不写「有人看看」。
- **状态**只用：待确认 / 阻塞 / 已转交 / 已验证 / 已关闭（「已关闭」只能由用户操作）。
- **下次动作**必须是可执行的下一步，不写「继续跟进」。

---

## 6. 硬红线（必须记住）

> 依据 `AGENTS.md`：**agent 不得自行关闭 issue / 不得自行 commit-push 未经用户明确指令。**

- 不经用户明确指令不 commit / push；禁止直推 main，禁止 force-push main，禁止 `git stash`。
- 先有 issue 号再开分支；PR 写 `Refs: #N`，禁用 `Closes/Fixes/Resolves`。
- issue 只由用户关闭；「关闭」权限不在 agent 或对接人手里。
- 一个文件一个写者；越界写入由 `ownership-check` 拦截。
- 测试结论一律用脚本标准输出原文，不得手工转录、不得把 `BLOCKED` 改写成 `SAFE_TO_MERGE`。
