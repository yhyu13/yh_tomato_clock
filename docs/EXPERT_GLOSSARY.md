# 术语分级证据附录 — 番茄钟与效能软件专业知识

> **定义正本**：`GLOSSARY.md` §「番茄钟与效能软件专业知识术语」（18 条）。
> **机器可读别名表**：`canonical-terms-expert.json`（18 canonical / 18 id / 54 唯一别名）。
> **领域研究档案**：`docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md`（13,884 CJK，12 章）。
> **方向纠偏契约**：`docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md`。
>
> 证据分级遵照 `.claude/skills/truth-seeking-research/SKILL.md`：等级 1 = 本仓可直接核验源码/JSON/测试；等级 2 = 同行评议论文与项目规范正本；等级 3 = 官网/作者自述/方法论书籍（**仅供参考**）。三者冲突时以 `GLOSSARY.md` 为准。

## 1. 18 条域术语的分级来源索引

| 规范术语 | 等级 | 主证据（本仓 / 外部） | 档案锚点 | 明确拒绝 |
|---|---|---|---|---|
| 不可中断承诺 | 1+3 | `src/tomato_clock/timer_engine.py`；Cirillo 官网 [L3，仅供参考] | §3.2 | 拒绝把「25 分钟」当不可修改的教条；时间盒长度可配置，承诺的是「本段不换任务」 |
| 强制休息门 | 1+3 | `src/tomato_clock/timer_engine.py`；`GLOSSARY.md` 短/长休息行 | §3.1–3.2 | 拒绝把休息当完成奖励或用「顺手回条消息」填充休息 |
| 时间盒切分 | 1+3 | `src/tomato_clock/timer_engine.py`；Cirillo 官网 [L3，仅供参考] | §3.2 | 拒绝把「估算番茄数」当绩效考核；仅用于个人计划与复盘 |
| 实施意图触发器 | 2+1 | Gollwitzer (1999) *American Psychologist* 54(7):493–503 [L2]；`src/tomato_clock/briefing_scheduler.py` | §3.2 | 拒绝「若↔则」写成不可观测的愿望；必须绑定具体时刻与动作 |
| 注意力残留缓冲 | 2 | Leroy (2009) *OBHDP* 109(2):168–181 [L2] | §4.1 | 拒绝把「23 分 15 秒恢复时长」当普适定律（属 L3 二次转述，仅供参考） |
| 就绪恢复线索 | 2+1 | Leroy (2009) *OBHDP* 109(2):168–181 [L2] 的切换前收尾原则；`src/tomato_clock/gui_app.py`（会话与简报状态切换）、`src/tomato_clock/briefing_engine.py`（简报生成）；`BoardItem` 无恢复线索字段 | §4.1 | 本仓当前**未实现**中断时的自动恢复笔记；不得宣称已具备 |
| 一键胶囊降载 | 1+2 | `WORKBENCH.md:L11`；`docs/VISION.md` D-005；`docs/demo/tomato_clock_app.html` | §4.2 | 拒绝自动隐藏看板；切换必须手动一键，避免丢失上下文 |
| 角色化主题映射 | 1+2 | `src/tomato_clock/fancy_themes/__init__.py`；`docs/USER_DECISIONS.md` D-003 / D-004 | §4.2 | 拒绝靠新增第 5 套主题解决注意力问题；四套已测试完整 |
| 免手语音通道 | 1+2 | `src/tomato_clock/voice_service.py`；`docs/USER_DECISIONS.md` D-009 | §4.3 / §8.4 | 拒绝把语音做成 30 分钟长篇播报；30–40 秒、可中断 |
| 主线程节拍守卫 | 1+2 | `src/tomato_clock/gui_app.py` 主线程 ticker；`docs/spec.md` D-04；`run.py` | §4.4 | 拒绝在工作线程调用 `root.after()` 或 `root.update()`（Tk 8.5.9 挂死） |
| 模糊摄入解析 | 1+2 | `src/tomato_clock/intake_parser.py`；`docs/USER_DECISIONS.md` D-008 | §5.2 | 拒绝把模糊分类结果直接入库；分类是候选，不是裁决 |
| 沉默非批准闸门 | 1+2 | `src/tomato_clock/gui_app.py`（`_on_intake_submit` 方法）；`docs/DECISIONS.md` Class B/C | §5.3 | 不是每步弹窗；A 类代码可决事项自主推进，B/C 类才停 |
| 死清单候选 | 1+2 | `src/tomato_clock/board_engine.py`（`DEAD_AFTER_DAYS`/`find_dead_items`）；`docs/USER_DECISIONS.md` D-007 | §7.1 | 当前实现以 `created_at` 判定，非「最后触碰」；不得把代码现状美化为已实现真正未触碰追踪 |
| 死清单清除率 | 1+2 | `src/tomato_clock/board_engine.py`；`docs/USER_DECISIONS.md` D-016 | §7.1–7.2 / §9.2 | 拒绝用番茄数或完成条数替代；亦不得靠批量归档操纵指标 |
| 人审归档 | 1+2 | `src/tomato_clock/board_engine.py`；`docs/USER_DECISIONS.md` D-007 | §7.1–7.2 | 拒绝自动删除或静默归档；归档前必须人类确认；当前无 `ARCHIVED` 恢复入口 |
| 阻塞点依赖语义 | 1+2 | `src/tomato_clock/board_engine.py`；`WORKBENCH.md:L42-L45` | §8.1 | 拒绝把阻塞树退化成又一个平铺待办；必须表达「卡在谁/什么上」 |
| 注入时钟节拍器 | 1+2 | `src/tomato_clock/briefing_scheduler.py`；`src/tomato_clock/briefing_engine.py`；`docs/USER_DECISIONS.md` D-010 | §8.2 | 拒绝依赖真实时钟的不可测调度；注入时钟 + once/day + 有界重试是硬约束 |
| 语音可中断降级链 | 1+2 | `src/tomato_clock/voice_service.py`；`docs/SPEC_PHASE2.md` B1/B2 | §8.3 | 拒绝丢弃 `say` 降级句柄；`stop_playback()` 必须能终止全链所有 Popen |

## 2. 方法学附录：上一轮 16 条通用治理术语（非产品域）

> 上一轮误将下列 16 条升格为产品术语正本。经用户反馈纠偏，现**降级保留**为知识治理方法附录；它们来自 `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md` 与 `YuHang-OpenLLMWiki`，**不是**番茄钟/效能软件专业知识，也不再列入 `GLOSSARY.md` 或 `canonical-terms-expert.json`。其中「人审裁决」等 4 条可迁移机制已在产品域档案 §11 重新落地为域内语义。

| 规范术语 | 英文标识 / 缩写 | 定义 | 边界与反模式 |
|---|---|---|---|
| 证据分级 | `evidence-grade` / Evidence Grading | 对每个引用标注 0–4 级可信度：0 数学、1 法条/财报/源码契约、2 权威文献/规范、3 官网与自述、4 线索；等级 ≥3 必须附「仅供参考」，核心依据全落在 0–2 级才允许写「高确定性」。 | 不是给观点贴「我觉得可信」的标签；不得把作者自报准确率升格为已验证事实；同级冲突取更新更严谨者，高低级冲突取高等级。 |
| 证伪条件 | `falsification-condition` / Popperian Boundary | 一条判断在何种**可观测、可检查**的证据出现时必须被推翻或降级；写前瞻/预测/方向结论时的必填字段。 | 不得写「效果不好就调整」这类不可证伪的形容词；不套用源仓 10 字符长度形式主义，应判语义可检查；纯代码修复以测试退出码为准。 |
| 铁人反方辩护 | `steel-man-dissent` / Strongest Dissent | 在给出结论前，以最强、最公平的方式重构反方论据并写入文档，禁止稻草人化对手。 | 不是凑一句「也有缺点」；不得用贬低版反方来抬高己方；与「零谄媚」配套，但不是对人挑刺，而是对主张找漏洞。 |
| 零谄媚 | `anti-sycophancy` / Zero Sycophancy | 面对用户或源文档的错误，当面给出证据与漏洞，不以附和换取顺畅对话。 | 不是无礼反驳；必须配可核验依据（文件/命令/错误码），否则降级为意见争吵。 |
| 只读原始凭证 | `raw-immutability` / Human Territory | 原始记录（人类证据、会话 dump、历史真值）为只读领地；Agent 不得改写或重排以迁就结论，确需调整须走明确授权。 | 不是「禁止读」；不得复制源仓 `ALLOW_RAW_REORGANIZE` 环境变量后门——本仓以「用户明确指令」为唯一开关。 |
| 偏差写回 | `deviation-writeback` / Antifragile Writeback | 当推论被现实证伪（测试失败、用户不满意、独立评审阻塞项）时，把偏差原因写回可复用记忆层，而不只修当次产物。 | 不等于流水账日志；不得把单次偶发环境故障抽象成不变量；必须经人审合入。 |
| 推演校准法则 | `calibration-law` | 从多次偏差写回中抽象出的可复用判断规则，用于提高下一次推演命中率；必须带失效边界。 | 不是从 1 次踩空归纳出的通则；无客观 Ground Truth 的主观裁决不得量化为「准确率」。 |
| 只读派生视图 | `derived-view` / Derived, Do-Not-Edit | 由正本生成的展示产物，带派生标记；正本变更即重生成，展示页永不作为第二事实源。 | 不得手改派生页后当作证据；不得复制手工转录的终端凭据当检查结论。 |
| 单一原子主张 | `single-atomic-claim` | 一张结论卡/一条裁决只承载一个可独立判定真假的断言，便于定位失效与写回。 | 不是把文档切碎成无数空心卡片；不得为凑原子化新建两两关系文件。 |
| 概念奥卡姆剃刀 | `conceptual-occam` | 新信息优先并入已有实体卡并扩展其边界，只有出现不可归并的系统张力时才新建概念节点。 | 不等于拒绝新增术语；不得用「看起来差不多」把两个机制混为一个词条。 |
| 反空心连接 | `anti-hollow-link` / No `connection/` | 拒绝建立无内容的实体两两关系目录（O(N²) 组合爆炸、空心卡片、毛球图），改用实体内嵌双链 + 少量专题 MOC 承载系统张力。 | 不适用于本仓的理由是「无 MOC 图谱需求」，而非禁止文档互链；互链仍需 `scripts/check-refs.py` 可达。 |
| 规范词库归一 | `canonical-term-normalization` | 抽取概念时对照规范词库把别名、同义词、旧称折叠到唯一 canonical 标识，防止同义词分裂成多个实体。 | 不得机械照搬源仓 9 个神经渲染词条；本仓归一对象为产品域术语。 |
| 可达性闸门 | `reachability-gate` | 机器检查文档引用的路径存在、`file:line` 行号不越界、md 锚点存在，退出码 0/1/2；本仓由 `scripts/check-refs.py` 承担。 | 只查可达性，**不查内容相符与跨正本口径**（后者由独立 reviewer 负责）。 |
| 状态四态机 | `status-four-state` / provisional·solid·contested·archived | 知识卡/决策的可信状态：暂定、确证、存疑、归档；未决项永不自动升为确证。 | 沉默非批准优先于任何自动升级；本仓无客观年度回测，禁止「命中即自动确证」。 |
| 零未来窥探 | `no-look-ahead` / Walk-Forward | 推演 T+1 时严格阻断 T+1 及之后的事实，仅用截止 T 的输入接受历史真值盲测；偏差强制写回。 | **本仓当前不适用**：番茄钟无按时间切片的历史真值台账，硬套年度回测会犯范畴错误。 |
| 人审裁决 | `human-in-the-loop-verdict` / Silence Is Not Approval | 模糊推断、类别归属、方向选择等不可由代码判定的事项，入库或执行前必须经人类二次确认；未答复视为未批准。 | 不是每步都弹窗；A 类代码可决事项应自主推进，B/C 类才停；产品域落地见「沉默非批准闸门」。 |

## 3. 明确拒绝进入产品术语正本的内容

1. `YuHang-OpenLLMWiki` 的 9 个神经渲染术语（如 `3D Gaussian Splatting`、`Neural Rendering`）与 2027 技术预测——与本仓产品域无关。
2. 「87.3% 回测准确率」「9 窗口成绩单」——作者自报（等级 3，仅供参考），且实为 `786/9` 等权算术平均，非加权准确率。
3. 源仓 `bin/wiki-lint.mjs` 的 10 字符主张上限、`split('#')[0]` 丢弃 `#L` 锚点、`ALLOW_RAW_REORGANIZE` 后门——形式主义或有缺陷，明确拒绝。
4. 把「番茄钟提升 X% 效率」类无来源量化结论写成专业术语定义；本仓效应结论待真实使用数据检验（见产品域档案 §12.1 可证伪假设 H1–H6）。

> 本附录由 AI 辅助整理，仅用于本仓领域知识梳理；外部 L3 来源均标注「仅供参考」。
