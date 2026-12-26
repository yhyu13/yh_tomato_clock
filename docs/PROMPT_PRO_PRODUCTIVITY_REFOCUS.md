# Prompt-Pro 重构执行契约：番茄钟与效能软件专业知识（方向纠偏）

> 依据：`.claude/skills/prompt-pro/SKILL.md` 与 `docs/PROMPT_PRO.md`。
> 日期：2026-12-26。分支：`main`（不提交、不推送）。

## 0. 方向纠偏（前提检查，必须先说）

- **现象**：上一轮产出 `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md` 与 `GLOSSARY.md` §「专家治理与知识编译术语」的 16 条术语中，**0 条**属于番茄钟/效能软件域；档案 §1–8 主题是神经渲染 2015–2026 回测与 `bin/wiki-lint.mjs` 检查逻辑。
- **用户原话**：「我需要的是和我们这个番茄中和那个效能软件相关的 OpenLM Wiki 和所有的那些专业知识，你总结的是哪些东西？感觉总结出来的是一些非常通用的一些专家知识，但我不知道那是什么主题的，就觉得非常奇怪。需要根据我的这定，给你定的这个方向继续走。」
- **判断**：这是**主题错位**，不是表述不够细。`YuHang-OpenLLMWiki` 的领域内容是神经渲染技术预测，与本仓产品域无关；它唯一可迁移的是知识治理机制。
- **备选方向**：仅保留旧档案 §9–12、删除 §1–8（代价：仍没有效能软件专业知识，不满足用户要求）——**已否决，保留一行以便审计**。
- **采用方向**：以 `yh_tomato_clock` 的「番茄钟 × 效能软件」为**唯一主题**，重建领域专业知识体系；`YuHang-OpenLLMWiki` 降级为「可迁移机制附录」。

## 1. 五槽任务包

| 槽 | 内容 |
|---|---|
| **输入** | 用户自有正本 `docs/VISION.md`、`docs/USER_DECISIONS.md`（只读）；`AGENTS.md`、`GLOSSARY.md`、`WORKBENCH.md`、`PRODUCT_MANUAL.md`、`USER_MANUAL.md`、`docs/spec.md`、`docs/SPEC_PHASE2.md`；`src/tomato_clock/*.py` 9 个顶层模块（含 `fancy_themes/__init__.py` 共 10 个 .py）；`tests/*.py`；外部权威来源（Leroy 2009 OBHDP、Gollwitzer 1999 American Psychologist、Cirillo 官网、GTD 官网）；`YuHang-OpenLLMWiki` 仅取方法层作附录 |
| **输出** | ① `docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md`（≥10,000 CJK，主题锚死本产品域）；② `GLOSSARY.md` 新增 §「番茄钟与效能软件专业知识术语」（18 条域术语，不与原有 15 条重复），旧 16 条通用治理术语移至 `docs/EXPERT_GLOSSARY.md` 附录；③ `canonical-terms-expert.json` 重建为 18 条域术语别名表；④ 2 个产品域 skill：`.claude/skills/dead-list-triage/SKILL.md`、`.claude/skills/tomato-throughput-review/SKILL.md`；⑤ `docs/ACCEPTANCE_PRODUCTIVITY_EXPERT.md` |
| **验收命令** | `python3 -c "<CJK≥10000 + 主题命中率>"`；`python3 scripts/check-refs.py --json <全部新增/改动文件>` EXIT=0；`python3 -m unittest discover -s tests` EXIT=0；三向术语对齐脚本 `ALIGNMENT=PASS`；故意失败用例证明验收脚本能报 fail |
| **不碰** | `docs/VISION.md`、`docs/USER_DECISIONS.md`、`AGENTS.md`、`src/`、`tests/`、`scripts/`、`.workbuddy/`、git 历史；不 commit / push / PR |
| **失败预案** | ①外部理论证据不足 → 降级为本仓代码+规格（等级 1/2）主证，外部理论一律标「等级 3 仅供参考」；②引用漂移 → `check-refs.py` 机判拦截，改用稳定章节锚点；③主题再跑偏 → 机判每条术语/章节对本仓模块关键词的命中率，<100% 即重写 |

## 2. 审计项（用户原意图逐条映射）

| # | 原始意图 | 本轮落点 |
|---|---|---|
| 1 | 和番茄钟相关 | 档案 §2–4、§10；术语含时间盒/中断/休息节律 |
| 2 | 和效能软件相关 | 档案 §5–9；术语含捕获厘清、四级吞吐、死清单、阻塞树、播报节拍 |
| 3 | OpenLM Wiki 相关知识 | 档案 §11 严格限定为「4 条可迁移机制 + 明确拒绝清单」，不再冒充产品域知识 |
| 4 | 所有专业知识 | 档案覆盖专注机制、认知负荷、任务捕获、时间颗粒度、清单治理、阻塞调度、反馈复盘、交互与工程约束 |
| 5 | 细细相关于「我」与本仓 | 每章给出 `src/tomato_clock/*.py`、`docs/VISION.md` D-001..D-016、`WORKBENCH.md` 的逐项映射与代码行号 |
| 6 | expert 术语 | `GLOSSARY.md` 正本 + `canonical-terms-expert.json` 机读别名 + `docs/EXPERT_GLOSSARY.md` 分级证据 |
| 7 | skill | 2 个产品域 skill，四道闸（可复用/有判断/有证据/有边界）全过、≤150 行 |
| 8 | Prompt-Pro + 批判性思维 | 本契约 + 独立 reviewer 对抗评审 + 证据分级与「仅供参考」标注 |
| 9 | 方向纠偏 | §0 显式记录错位证据、备选与代价 |

## 3. 来源与证据分级约定

遵循 `.claude/skills/truth-seeking-research/SKILL.md`：等级 1 = 本仓可直接核验源码/JSON/测试；等级 2 = 同行评议论文与项目规范正本；等级 3 = 官网/作者自述/方法论书籍（**仅供参考**）；等级 4 = 线索。

- 本仓能力事实：**等级 1/2**，逐条引用 `src/tomato_clock/*.py` 与用户自有文档。
- 外部理论：Leroy (2009) *OBHDP* 109(2):168–181（注意力残留）、Gollwitzer (1999) *American Psychologist* 54(7):493–503（实施意图）为**等级 2**；Cirillo 官网与 *The Pomodoro Technique*、David Allen *GTD* 官网五步法为**等级 3，仅供参考**。
- 禁止编造「番茄钟提升 X%」等无来源量化结论；Zeigarnik 效应的 2025 元分析限制须一并注明。
