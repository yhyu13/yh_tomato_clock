# 对接人（Liaison）角色说明

这个文件夹放**对接人自己的执行项**，不放实现代码，也不放 agent 的产出物。

## 对接人是谁

对接人是** bridging product intent and the agent swarm 的那个人** —— 一边连着产品负责人（需求方、用户），一边连着并行干活的 agent 集群。本会话里就是坐在电脑前、能点 GUI、能跑命令、能把「我觉得不对」翻译成可执行问题的那位人类。

agent 能写代码、能跑测试、能出报告，但它们不能替你确认「这真的是我想要的东西」，也不能替你承担发布决定。对接人就是补上这一环。

## 对接人拥有什么

- **需求翻译权**：把口语化的目标拆成可验收条目，对应到 `PRODUCT_MANUAL.md` 的对照表。
- **验收执行权**：按 `PRODUCT_MANUAL.md` §三的步骤真实点验，记录通过 / 失败 / 阻塞。
- **问题上报权**：把 blocker 连同证据（截图、命令输出）转给 agent manager，要求修复或澄清。
- **状态汇总权**：把每阶段结果写进 `docs/ACCEPTANCE_REPORT.md`（inline code），供用户做最终决定。
- **本文件夹的写入权**：`liaison/README.md`（本文件）与 `liaison/EXECUTION_CHECKLIST.md`。

## 对接人不做什么

- **不写代码**：不直接改 `src/`、不调参数、不「顺手修一下」。发现 bug 就报，修复归 S1 等实现 agent。
- **不 merge / 不 commit / 不 push**：没有用户明确指令，任何版本库写操作都不做（AGENTS.md 硬红线 #1）。
- **不自行关闭 issue**：issue 只由用户关闭，PR 只写 `Refs: #N`，禁用 `Closes/Fixes/Resolves`。
- **不自行批准评审**：评审结论由 council 出，≥2/3 共识由流程判定；对接人只转达，不自批。
- **不改治理文件**：`AGENTS.md`、`docs/spec.md`、`.agent-gate.conf` 等对本角色只读。

## 怎么用这个文件夹

1. 开工前读 `liaison/EXECUTION_CHECKLIST.md` 的「开工前」段，确认分支与工作区干净。
2. 每天按「每日」段跑 doctor、全量测试，并记录 GUI 真实渲染状态与完成率。
3. 验收时打开 `PRODUCT_MANUAL.md` §三，逐条走「如何验收一个需求」，把结果回填到清单末尾的问题表。
4. 评审时读 `docs/COUNCIL_REVIEW.md`，只转达 blocker，不替 council 改结论。
5. 交接时按「交接时」段确认文档齐全、dump 状态、列出未完成项给下一场会话。

本文件夹不存截图原件 —— 证据统一放 `.scratch/verify/`，报告统一放 `docs/ACCEPTANCE_REPORT.md`（inline code），这里只放「该做什么」和「卡在哪」。

---

## 交接给对接人的一页纸

> **一句话**：你是需求方和 agent 集群之间唯一的人肉确认层，负责「说清要什么、看真东西、报真问题」，不负责写和merge。

- **先确认环境**：`./start.sh --doctor` 打印 Tk 版本；8.5.9 直接判阻塞，不往下验。
- **再确认质量**：`python3 -m unittest discover -s tests -v` 全绿才继续；上一轮的 43/43 已被推翻，别信旧结论。
- **然后看真界面**：`python3 run.py --theme liquid_glass` 必须出完整仪表盘；只有标题栏＋一个按钮就是 D-02 复现。
- **主题要截图比对**：`--theme cyberpunk_neon` / `pro_studio` 必须肉眼看出颜色不同；grep 调用点不算验收。
- **对照表逐条走**：`PRODUCT_MANUAL.md` §一是唯一的需求清单，10 行每行都要有结论。
- **卡住就记证据**：日期、现象、截图路径、需要谁、状态、下次动作 —— 填 `EXECUTION_CHECKLIST.md` 末尾的表格。
- **红线记牢**：不写代码、不自行 commit/push、不关 issue、不自批评审。
