# YuHang-OpenLLMWiki 专家级研究档案与 yh_tomato_clock 细粒度对齐

> 文档类型：一手源码取证 + 认识论拆解 + 工程落地映射矩阵
> 研究对象：`yhyu13/YuHang-OpenLLMWiki`（只读克隆 `/tmp/YuHang-OpenLLMWiki`）
> 对齐对象：Yu Hang（仓库作者）与 `/Users/hangyu5/Documents/Gitrepo-AI/yh_tomato_clock`
> 编制日期：2026-12-26

---

## 1. 元信息与证据分级声明

### 1.1 源快照元数据（可核验事实，等级 1）

| 项 | 值 | 取证方式 |
|---|---|---|
| 源仓库 | `yhyu13/YuHang-OpenLLMWiki` | `[来源: 1-W/HANDOFF.md#L5]` |
| HEAD 完整 SHA | `fc6573db58223ba2b0b21ad4f4b2bf069b313b18` | `git rev-parse HEAD` |
| HEAD 提交信息 | `Fri Dec 18 15:15:16 2026 +0800 Yu Hang feat: add optional wiki-visualize architecture view and graphify placeholder` | `git log -1` |
| 非 `.git` 物理文件数 | 48（其中 Markdown 34 个） | `find . -path '*/.git' -prune -o -type f` |
| 总字节数 | 181,850 bytes | `wc -c` |
| CJK 字符数（本次实测） | 20,809 个（`@` 区间 `\u4e00-\u9fff`） | Python 全文逐字符统计 |
| 包版本 / 协议 | `version: 1.2.0`，`type: module`，MIT License | `[来源: 1-W/package.json:L2-L20]` |
| 派生 manifest 生成时间 | `2026-12-18T05:02:28.515Z`，`source_hash: sha256:861047a5640fa17557339c28d6c97c5b5d5746386ff9889e09d65b07a68d618d` | `[来源: 1-W/reports/derived/architecture/architecture.json]` |

**引用前缀约定**：下文 `W/` 指 `/tmp/YuHang-OpenLLMWiki/`，`P/` 指 `/Users/hangyu5/Documents/Gitrepo-AI/yh_tomato_clock/`。所有引用路径均已在编制时逐一核验存在；唯一被点名但不存在的路径是 `W/skills/walk-forward-predict/SKILL.md`，下文以「缺失」显式标注，不作为事实源引用。

### 1.2 证据分级（对齐本地 `truth-seeking-research` 等级体系）

本档案采用三级标注，与 `[来源: 2-P/.claude/skills/truth-seeking-research/SKILL.md#L27-L41]` 的 0–4 级体系兼容并作项目化收紧：

| 等级 | 定义 | 本档案中的典型对象 | 推理权重 |
|---|---|---|---|
| **等级 1** | 本地可直接执行/解析/复算的硬事实：源码逻辑、JSON 结构、文件行数、哈希、实测命令输出 | `bin/wiki-lint.mjs`、`schema.json`、`canonical-terms.json`、`generate-architecture.mjs`、各文件行数与 SHA | 可直接支持关于「代码实际做什么」的结论 |
| **等级 2** | 仓库内规范性一手文本，可核验「文档如此规定」，但规定本身不等于世界事实 | `AGENTS.md`、`agent.md`、`design.md`、`schema.md`、`.wikiignore`、`.obsidian/*.json` | 可支持关于「契约是什么」的结论，不可支持「契约已被现实验证」 |
| **等级 3** | 作者公开仓库的自述性成绩、历史回测评分、未来预测、第三方落地数量 | `README.md` 的 87.3% 成绩单、`raw/documents/walk-forward-backtest-*.md` 的 9 窗口评分、`conclusion/2027-*.md` 四条预测、`reports/visual-report.html` 的「V1.1.0 Verified」 | **仅供参考，未独立验证，不得当作已确证的工业事实或可复现的实验结论** |

**必须明示的降级声明**：
- **87.3% 回测准确率为等级 3，作者自报，仅供参考，非独立验证事实**。它同时出现在 `[来源: 3-W/README.md#L57-L69]`、`[来源: 3-W/raw/documents/walk-forward-backtest-full-2015-2026.md#L9-L21]`、`[来源: 3-W/HANDOFF.md#L18]`、`[来源: 3-W/reports/visual-report.html#L79]`。实测复算：9 个分数 `75,85,90,85,92,95,90,88,86` 之和为 786，算术平均为 `786/9 = 87.333…%`，即四舍五入后的 87.3% 是**等权算术平均**，而原文称「全周期综合加权平均准确率」却未给出任何权重定义 `[来源: 1-W/raw/documents/walk-forward-backtest-full-2015-2026.md:L21]`——措辞与算法不一致（等级 1 可核验）。
- **2027 年四大预测为等级 3，作者自报推断，仅供参考，非已发生事实**。`[来源: 3-W/conclusion/2027-hardware-rt-native-gaussians.md#L3-L34]`、`[来源: 3-W/conclusion/2027-microsecond-neural-gi-caching.md#L3-L34]`、`[来源: 3-W/conclusion/2027-topology-dynamic-neural-fluids.md#L3-L33]`、`[来源: 3-W/conclusion/2027-world-model-streaming-lod.md#L3-L33]` 的 `status` 均为 `solid`、`confidence` 均为 `high-inference`，但 `high-inference` 是作者自定义置信标签，不是外部基准验证结果；其 `falsification_condition` 与 `strongest_dissent` 字段是可核验的结构（等级 1/2），其预测内容本身是等级 3。
- **两份「铁律」文档的身份需区分**：`W/raw/documents/walk-forward-backtest-report.md` 与 `W/raw/documents/walk-forward-backtest-full-2015-2026.md` 是两份不同结构的回测叙述，前者 54 行、3 个回合、提出「三大不可逆底层铁律」`[来源: 3-W/raw/documents/walk-forward-backtest-report.md#L45-L54]`，后者 79 行、9 个窗口、给出 87.3% 成绩单 `[来源: 1-W/raw/documents/walk-forward-backtest-full-2015-2026.md:L1-L79]`。二者口径不同（3 轮 vs 9 窗口），不可混为同一份实验记录。
- **可复算的闸门实测**：在只读克隆中执行 `node bin/wiki-lint.mjs` 实际输出仅 3 行（`=== OpenLLM-Wiki 契约校验开始 ===`、`-----------------------------------------`、`[PASS] 校验 100% 通过！(错误: 0, 警告: 0)`），退出码 0（等级 1）。这与 `reports/visual-report.html` 中展示的 10 行「终端审计凭据」（含 5 条 `[CHECK]` 行、`6 实体正常`、`2 综合卡`、`100% 物理回溯`）不符 `[来源: 1-W/reports/visual-report.html:L346-L355]`；实际卡片数为 9 实体 / 3 综合卡 / 5 结论卡 `[来源: 1-W/reports/derived/architecture/architecture.json]`。因此大屏中的 terminal receipt 属于**过时或手工构造的展示文本**，不能作为等级 1 的执行证据（详见 §7.6、§12.2）。

### 1.3 源覆盖清单与缺口

已完整读取：根目录全部 10 个文件、`bin/wiki-lint.mjs` 与 `bin/wiki-lint.ps1`、`skills/wiki-visualize/` 全部 4 个文件、`raw/` 全部 5 个文件、`entity/` 全部 9 个文件、`synthesis/` 全部 3 个文件、`conclusion/` 全部 5 个文件、`reports/` 全部 6 个文件（含 `visual-report.html` 与 `derived/architecture/architecture.json`）、`.obsidian/` 3 个 JSON。

**无法读取（不存在）**：
1. `W/skills/walk-forward-predict/SKILL.md` —— 被 `README.md#L15-L16`、`HANDOFF.md#L22`、`HANDOFF.md#L36`、`reports/README.md#L9` 明确列为「固化通用 Agent Skill」，但在 HEAD `fc6573d` 的物理文件树中**不存在**。`skills/` 下仅有 `wiki-visualize/`。因此本档案 §8 对该技能的陈述严格限定为「文档如何描述它」（等级 3 自述）与「实际不存在」（等级 1 事实），不复原其不存在的步骤内容。
2. `.obsidian/workspace*` / `.obsidian/cache/` 被 `.wikiignore` 排除，本就未入库 `[来源: 1-W/.wikiignore:L3-L4]`。

---

## 2. 作者与定位：Yu Hang 的知识生产操作系统

### 2.1 从三份宪法文本推导认识论立场

仓库把 `AGENTS.md` 与 `agent.md` 设为**逐字节相同的两份文件**（`cmp` 结果一致，各 71 行），标题为「智能体操作宪法」，并宣称「任何在此仓库读写、编译或交互的智能体，必须完整遵从以下契约」`[来源: 2-W/AGENTS.md#L1-L3]`。这一双文件同名策略本身是典型的「防 Agent 找不到入口」冗余设计：无论 Agent 习惯读 `AGENTS.md`（Claude Code/Codex 约定）还是 `agent.md`，拿到的都是同一份最高指令。

作者给 Agent 的角色定位不是助手，而是**「知识库苏格拉底式管理员 (Dialectical Knowledge Curator)」**：「你不是一个讨好用户的助手，而是一个挑剔、理智、具备认识论审判能力的知识库守护者」；目标不是「记录尽可能多的信息」，而是「蒸馏、去噪、对抗式审问、滚动回测验证并维持概念拓扑的纯洁性」`[来源: 2-W/AGENTS.md#L7-L10]`。

四条 Prime Directives 构成可验证的认识论 DNA：

1. **零谄媚（Zero Sycophancy）**：「严禁输出任何形式的客套与赞美。遇到逻辑不自洽、概念混淆或前提漏洞，必须当面以最冷静客观的语言指出」`[来源: 2-W/AGENTS.md#L13-L14]`。注意它与本地 `truth-seeking-research` 的「事实不够就直说不够，不奉承，不把低可信度材料说成定论」`[来源: 2-P/.claude/skills/truth-seeking-research/SKILL.md#L13]` 是同一条原则的两种措辞。
2. **铁人辩护（Steel-man Principle）**：沉淀结论前不得打稻草人，必须为反方寻找最强逻辑支撑并写入 `strongest_dissent` 字段 `[来源: 2-W/AGENTS.md#L15-L16]`；该字段被 JSON Schema 与 lint 双重设为硬门槛 `[来源: 1-W/schema.json:L142-L145]`、`[来源: 1-W/bin/wiki-lint.mjs:L198-L200]`。
3. **概念奥卡姆剃刀（Conceptual Occam's Razor）**：禁止随意新建实体；若新现象可由现有实体组合准确描述，必须扩展现有卡片；命名必须先查 `canonical-terms.json` 以防同义词分裂 `[来源: 2-W/AGENTS.md#L17-L19]`。这与 `design.md` 否决 `connection/` 的动机同构：都是对「实体/关系数量增长」施加拓扑约束。
4. **只读领地红线（Raw Immutability）**：`raw/` 属人类主导资产，除人类显式 `reorganize` 指令外，Agent 严禁增删改名其中任何文件 `[来源: 2-W/AGENTS.md#L20-L21]`。该红线不仅写在文本里，还被 `bin/wiki-lint.mjs` 的 `checkRawImmutability()` 以 Git diff 方式机器执行 `[来源: 1-W/bin/wiki-lint.mjs:L68-L87]`。

### 2.2 反脆弱与可证伪：波普尔 + 滚动窗口的混血

`design.md` 明确其认识论来源：「科学哲学中的『波普尔可伪伪性』结合量化金融的『滚动时间窗口验证』」`[来源: 2-W/design.md#L11-L14]`，并给出ASCII闭环图：历史数据 `T-n..T` → 盲测推演 `T+1` 假说 → 对照真实历史 `T+1` → 命中则「强化实体置信度」，踩空则「偏差强制写回知识库（更新实体边界/降级旧结论）」`[来源: 2-W/design.md#L16-L29]`。`README.md` 将其概括为「从历史技术偏差中自我纠错迭代、并高置信度预测未来工业落地方案」`[来源: 3-W/README.md#L1-L4]`。

**「反脆弱」在代码/文本中的具体含义**（推断，基于 `[来源: 2-W/AGENTS.md#L43-L49]` 与 `[来源: 3-W/raw/documents/walk-forward-backtest-full-2015-2026.md#L9-L19]`）：不是抽象口号，而是三条确定性写回动作——踩空必须在关联 `entity/*.md` 追加「### 历史误区与失效案例」，把旧推论状态改为 `contested` 或 `archived`，并在综合报告中记录一条「推演校准法则 (Calibration Law)」。这一闭环使「错误」从需要隐藏的污点变为可索引、可复用的实体字段。实际落盘证据是 `W/entity/3d-gaussian-splatting.md#L22-L25` 的「### 历史误区与失效案例 (回测反馈写回)」三条（Window 6 / 7 / 9），与 `[来源: 3-W/HANDOFF.md#L18]`「在实体卡写回 3 大历史踩空误区」自述一致。

### 2.3 人机在环的边界划分

人机分工在三个层面被反复切分：**人类领地** = `raw/` 原始凭证与会话 dump `[来源: 2-W/AGENTS.md#L20-L21]`；**Agent 领地** = 基于 `raw/` 编译 `entity/` → `synthesis/` → `conclusion/` 的确定性状态机 `[来源: 2-W/AGENTS.md#L25-L32]`；**人类授权闸门** = `ALLOW_RAW_REORGANIZE=1` 环境变量豁免 `[来源: 1-W/bin/wiki-lint.mjs:L79-L83]`、Graphify 适配器启用前的人类明确目录授权 `[来源: 2-W/skills/wiki-visualize/adapters/graphify/README.md#L21-L29]`。

作者的工作方式还体现在 `HANDOFF.md` 的交付形态：交接日期、责任主体「Yu Hang & Cindy AI (Codex Lead)」、本地 Windows 主路径 `C:\Git-repo-AI\11_KnowledgeBase\YuHang-OpenLLMWiki`、已交付清单、核心文件索引表、下一步多智能体并行探索及候选落地仓库清单 `[来源: 3-W/HANDOFF.md#L1-L49]`。这是一份「人类定目标 + AI 执行 + 人类审阅再派下一轮」的协作台账；其中 `repo_scout_1` / `repo_scout_2` 两台 Orca Worker 的探查结果固化为 `reports/scouting-agent-architecture.md` 与 `reports/scouting-graphics-engineering.md`，两者均带 worker id 与探查日期 `[来源: 3-W/reports/scouting-agent-architecture.md#L3-L6]`、`[来源: 3-W/reports/scouting-graphics-engineering.md#L3-L6]`。

**定位结论（推断）**：Yu Hang 在此仓库中构建的不是一个「笔记软件配置」，而是一套**以 Markdown 为持久化格式、以 Node CLI 为宪法执行器、以 Obsidian Graph 为可视化前端、以前向回测为校准回路的个人/人机混合知识生产操作系统**。其可迁移价值不在神经渲染领域知识，而在「把认识论写成可执行契约」的工程手法。

---

## 3. 规范术语体系全解

### 3.1 `canonical-terms.json` 逐词表（等级 1，9 条，`version: 2`）

`canonical-terms.json` 的 `$comment` 声明其用途：「规范名词词库。Agent 在抽取 entity 时必须对照此表进行别名归一，防止同义词分裂」`[来源: 1-W/canonical-terms.json:L2-L3]`。9 个词条按 `category` 分布为 `architecture` 5、`concept` 3、`pattern` 1；`tool` 与 `problem` 虽在 schema 枚举中存在 `[来源: 1-W/schema.json:L18-L25]`，但词库中暂无条目。

| # | canonical | display | aliases（精确） | category | 物理实体卡 |
|---|---|---|---|---|---|
| 1 | `context-rot` | 上下文腐烂 (Context Rot) | 上下文退化、Context Degradation、注意力衰减、长上下文遗忘 | concept | `[来源: 2-W/entity/context-rot.md]` |
| 2 | `epistemic-drift` | 认知漂移 (Epistemic Drift) | 语义漂移、概念滑移、Semantic Drift | concept | `[来源: 2-W/entity/epistemic-drift.md]` |
| 3 | `retrieval-augmented-generation` | 检索增强生成 (RAG) | RAG、知识检索增强、向量检索增强 | architecture | `[来源: 2-W/entity/retrieval-augmented-generation.md]` |
| 4 | `implicit-neural-field` | 隐式神经辐射场 (Implicit Neural Field / NeRF) | NeRF、神经辐射场、体积隐式场、Coordinate-based MLP | architecture | `[来源: 2-W/entity/implicit-neural-field.md]` |
| 5 | `3d-gaussian-splatting` | 3D 高斯泼溅 (3D Gaussian Splatting / 3DGS) | 3DGS、高斯泼溅、Gaussian Splatting、显式高斯椭球 | architecture | `[来源: 2-W/entity/3d-gaussian-splatting.md]` |
| 6 | `hardware-rt-native-primitive` | 硬件光追原生神经基元 (Hardware-RT Native Neural Primitive) | RT-GS、硬件光追高斯、BVH Ray-Gaussian、Work Graphs Splatting | architecture | `[来源: 2-W/entity/hardware-rt-native-primitive.md]` |
| 7 | `topology-dynamic-splatting` | 拓扑动态神经流体 (Topology-Dynamic Neural Splatting) | 物理高斯、流体高斯、MPM-GS、PhysGaussian、非刚性拓扑高斯 | concept | `[来源: 2-W/entity/topology-dynamic-splatting.md]` |
| 8 | `neural-radiance-caching` | 神经辐射缓存 (Neural Radiance Caching / NRC) | NRC、实时神经间接光、神经全局光照缓存、Neural GI | architecture | `[来源: 2-W/entity/neural-radiance-caching.md]` |
| 9 | `world-model-neural-lod` | 世界模型神经动态 LOD (World Model Neural LOD) | 生成式超视距LOD、World Model LOD、神经远景投射 | pattern | `[来源: 2-W/entity/world-model-neural-lod.md]` |

逐词来源行号：1–3 见 `[来源: 1-W/canonical-terms.json:L5-L35]`，4–6 见 `[来源: 1-W/canonical-terms.json:L36-L68]`，7–9 见 `[来源: 1-W/canonical-terms.json:L69-L101]`。9 个 canonical 与 `entity/` 下 9 个文件名一一对应，无孤儿实体、无未登记实体（等级 1 交叉核验）。

### 3.2 术语治理的三个隐含机制

1. **别名归一的物理落点**：实体卡 `aliases` 字段并非与词库逐字一致（例如 `canonical-terms.json` 中 `context-rot` 有 4 个别名，而 `entity/context-rot.md#L4-L7` 只收 3 个、缺「长上下文遗忘」；`world-model-neural-lod` 词库别名「神经远景投射」，实体卡写「神经远景生成」`[来源: 1-W/entity/world-model-neural-lod.md:L5-L7]`）。**这是可核验的轻微漂移**：词库与实体卡之间不存在自动一致性校验（lint 不读 `canonical-terms.json`），「杜绝同义词分裂」目前依赖人工自律而非机器强制。
2. **状态词表跨三份文件统一**：`provisional` / `solid` / `contested` / `archived` 在 `[来源: 2-W/AGENTS.md#L53-L60]` 定义语义，在 `[来源: 1-W/schema.json:L33-L40]`、`L74-L81`、`L109-L116` 作为 enum 重复三次，在 `[来源: 1-W/bin/wiki-lint.mjs:L96]`、`L170` 部分硬编码。状态机语义为：`provisional` 单次会话、证据待强化；`solid` 经回测或交叉验证且经反例检验；`contested` 出现反例挑战；`archived` 已被明确推翻、过时或合并。当前 9 张实体卡中 `solid` 6 张、`provisional` 3 张（`hardware-rt-native-primitive`、`topology-dynamic-splatting`、`world-model-neural-lod`）`[来源: 1-W/entity/hardware-rt-native-primitive.md:L8]`、`[来源: 1-W/entity/topology-dynamic-splatting.md:L8]`、`[来源: 1-W/entity/world-model-neural-lod.md:L8]`；5 张结论卡全为 `solid` `[来源: 1-W/conclusion/2027-hardware-rt-native-gaussians.md:L4]` 等。
3. **本地项目术语对照**：`P/GLOSSARY.md#L5-L31` 维护 8 + 4 + 3 = 15 条番茄钟领域术语（番茄钟会话、周期轮询检查、周期检查锚点、时间颗粒度四级视图、周期节律报等），每条含「规范术语 / 英文标识符 / 领域定义 / 边界与反模式」四列，其「边界与反模式」列在功能上对应 OpenLLMWiki 实体卡的「边界与典型误区」`[来源: 2-W/schema.md#L36-L38]`。差异在于：本地 `GLOSSARY.md` 是**纯声明式表格、无 frontmatter、无机器校验、无别名归一 JSON**，而 OpenLLMWiki 有 `canonical-terms.json` + `aliases` + lint。

---

## 4. 知识编译 DAG：raw → entity → synthesis → conclusion

### 4.1 物理目录语义与读写边界

| 层 | 目录 | 语义 | Agent 权限 | 来源 |
|---|---|---|---|---|
| L0 | `raw/documents/`、`raw/sessions/` | 原始凭证、历史档案、完整 AI 会话 dump（命名 `YYYY-MM-DD-slug.md`） | **只读**（`ALLOW_RAW_REORGANIZE=1` 豁免） | `[来源: 2-W/AGENTS.md#L20-L21,L27]`、`[来源: 1-W/bin/wiki-lint.mjs:L68-L87]` |
| L1 | `entity/*.md` | 原子概念卡：属 + 种差定义、机制、边界与典型误区、关联实体、回测写回的历史误区 | 编译写入 | `[来源: 2-W/schema.md#L7-L43]`、`[来源: 2-W/AGENTS.md#L46-L47]` |
| L2 | `synthesis/*.md` | 中观论题 MOC（Map of Content）：3~7 实体交叉碰撞的系统张力、交互动力学、模式矩阵、衍生推论 | 编译写入 | `[来源: 2-W/schema.md#L47-L83]` |
| L3 | `conclusion/*.md` | 原子推论：「一文一主张」+ 证据溯源 + 证伪条件 + 铁人辩护 + 采纳代价 | 编译写入 | `[来源: 2-W/schema.md#L87-L127]` |
| 旁路 | `reports/derived/` | 只读派生产物，非事实源，带 `derived: true` / `do_not_edit: true` / `source_hash` | 只由生成器写 | `[来源: 2-W/AGENTS.md#L64-L71]`、`[来源: 1-W/skills/wiki-visualize/scripts/generate-architecture.mjs:L222-L229]` |

四步状态机在 `AGENTS.md` 中被写为确定性流水线：`[1. 摄入检验] → [2. 实体提纯与对齐] → [3. 论题综合映射] → [4. 批判性推论入库]`，触发条件是「人类将一段高质量会话转储至 `raw/sessions/YYYY-MM-DD-slug.md` 后」`[来源: 2-W/AGENTS.md#L25-L32]`。注意实际仓库中 `raw/sessions/` 仅 1 个文件 `[来源: 2-W/raw/sessions/2026-12-11-rag-vs-finetuning.md]`，`raw/documents/` 有 4 个文件（合计 5 个 raw 文件，与 architecture.json 的 `raw_files: 5` 一致 `[来源: 1-W/reports/derived/architecture/architecture.json]`）——也就是说 9 实体、3 综合、5 结论的编译规模与 5 份 raw 凭证并不成比例，部分实体/结论的溯源链并未真正落到具体 raw 行（详见 §7.6、§12.2）。

### 4.2 为什么否决 `connection/` 目录

`design.md#L3-L7` 给出三条否决理由，构成对「物理化所有两两关系」的明确反对：
1. **组合爆炸**：$N$ 个实体存在 $N(N-1)/2$ 种潜在连接，独立连接文件呈二次方激增；
2. **空心节点 (Stub Nodes)**：大部分两两连接文件只有一两句无实质信息的套话；
3. **图谱退化为毛球 (Hairball Graph)**：Obsidian Graph View 彻底丧失拓扑导航可读性。

替代方案是**「微观内嵌 + 宏观收敛」**：微观关联内嵌于实体正文的 `[[entity/xxx]]` 双链（如 `entity/3d-gaussian-splatting.md#L27-L30` 的前置起源/硬件合流/物理结合），宏观网络收敛为受控的 `synthesis/` 专题（限制 3~7 个实体）`[来源: 2-W/design.md#L7]`。`.obsidian/graph.json` 用 4 条 `colorGroups` 查询按路径给 `entity`（rgb 4901047）、`synthesis`（2981363）、`conclusion`（15024443）、`raw`（10046685）分层着色，配合 `useMarkdownLinks: false` 与 `showLineNumber: true` `[来源: 1-W/.obsidian/app.json]`，把「路径即层级」可视化。

**Miller's Law 的机器化**：`schema.json` 把 `synthesis.entities` 设为 `minItems: 3, maxItems: 7` `[来源: 1-W/schema.json:L66-L73]`；`schema.md` 明确「3 至 7 个实体交叉、碰撞、博弈」`[来源: 2-W/schema.md#L49]`；lint 对 `<3` 只报 WARN、对 `>7` 报 ERROR 并要求「拆解为父子 MOC 专题」`[来源: 1-W/bin/wiki-lint.mjs:L155-L159]`；派生视图生成器则对 `<3` 与 `>7` 一律 ERROR 退出 1 `[来源: 1-W/skills/wiki-visualize/scripts/generate-architecture.mjs:L204-L206]`。**推断**：这一「下限软、上限硬」的不对称设计，反映作者真正要防的是 MOC 退化为全量目录（认知过载），而不是惩罚小型专题。

### 4.3 Frontmatter 契约逐字段对照

| 卡片类型 | 必填字段（schema.json） | 可选/扩展 | 正文必需结构（schema.md） |
|---|---|---|---|
| `entity` | `type`(const entity), `category`(5 枚举), `status`(4 枚举), `created`, `updated` `[来源: 1-W/schema.json:L5-L48]` | `aliases: string[]` `[来源: 1-W/schema.json:L27-L32]` | `# 实体名称`、`### 定义`、`### 核心机制与特征`、`### 边界与典型误区`、`### 关联实体`；回测踩空卡追加 `### 历史误区与失效案例` `[来源: 2-W/schema.md#L25-L43]`、`[来源: 2-W/AGENTS.md#L47]` |
| `synthesis` | `type`, `topic`(minLength 2), `entities`(3~7), `status`, `updated` `[来源: 1-W/schema.json:L49-L86]` | — | `# 论题名称`、`### 核心张力与权衡`、`### 交互动力学分析`、`### 模式矩阵 / 方案对比`、`### 衍生原子推论` `[来源: 2-W/schema.md#L65-L83]` |
| `conclusion` | `type`, `claim`(min5/max50), `status`, `confidence`(3 枚举), `evidence_sources`(≥1), `related_entities`(≥1), `falsification_condition`(min10), `strongest_dissent`(min10), `updated` `[来源: 1-W/schema.json:L87-L150]` | — | `# 结论标题`、`### 核心主张声明`、`### 论证链条`（经验现象/机制演绎/备选解释排除）、`### 证伪条件与失效边界`、`### 铁人反方论据`、`### 采纳代价与代偿` `[来源: 2-W/schema.md#L108-L127]` |

**规格内冲突（等级 1 可核验）**：`claim` 长度在三处定义不同——`schema.md#L95` 说「不超过 35 个字」，`schema.json#L104-L108` 设 `minLength: 5, maxLength: 50`，`bin/wiki-lint.mjs#L186-L190` 设 `<5` 报 ERROR、`>60` 报 WARN（且用的是 `String.length` 即 UTF-16 码元，不是「字」）。实际 4 张 2027 结论卡中最长的 `claim`（`2027-microsecond-neural-gi-caching.md#L3`）约 45 字符（不含引号），落在 schema.json 限内但已超过 schema.md 的 35 字表述。此外 `schema.json` 从未被 `wiki-lint.mjs` 加载或解析，它是文档契约而非可执行契约。

---

## 5. 前向滚动回测协议（Walk-Forward Backtesting）

### 5.1 零未来窥探与样本外盲测

协议的第一铁律是「严格阻断未来信息穿越 (No Look-Ahead Bias)」：利用 $T$ 年前数据推演 $T+1$ 年时，Agent 的上下文必须被严格切断在 $T$ 年底，严禁窥探 $\ge T+1$ 年的任何技术成果或论文 `[来源: 2-W/AGENTS.md#L40-L41]`。`raw/documents/walk-forward-backtest-full-2015-2026.md#L3` 与 `raw/documents/walk-forward-backtest-report.md#L3` 均复述「仅允许使用 $\le T$ 年底的历史事实，输出盲测推论，再与真实历史 Ground Truth 对照，评分并把偏差强制写回知识库」。`reports/visual-report.html#L103` 把准确率走势标为「样本外盲测 (Out-of-Sample)」。

**关键取证区分**：仓库中**没有**任何脚本、日志或时间戳证据能独立证明当时的上下文真的被截断在 $T$ 年底；「零未来窥探」在等级 1 意义上只是文本声明与 `raw/` 的 Ground Truth 档案结构，属于等级 3 自述流程约束。回测的「输入事实切片」与「Agent 推论」「事实对照」三段式写在 Markdown 里 `[来源: 3-W/raw/documents/walk-forward-backtest-full-2015-2026.md#L27-L79]`，这种事后可编辑的文本形态本身不具备防篡改能力（推断）。

### 5.2 Ground Truth 对抗检验与 9 窗口成绩单

9 个窗口的输入截止年、盲测目标年、命中路径、踩空项、评分、写回动作均列于 `[来源: 3-W/raw/documents/walk-forward-backtest-full-2015-2026.md#L9-L19]`，并在 `[来源: 3-W/reports/visual-report.html#L223-L295]` 以 9 行 HTML 表格复现，两份文本逐项一致：

| 窗口 | 截止 → 目标 | 评分 | 核心命中（自述） | 核心踩空（自述） | 写回动作（自述） |
|---|---|---|---|---|---|
| W1 | 2017 → 2018 | 75% | 体素网格必被抛弃、点云与连续隐式几何萌芽 | 低估全连接网络直接拟合 3D 几何场 | 否决「几何表达必须依赖显式图元」 |
| W2 | 2018 → 2019 | 85% | 坐标 MLP 连续距离场 (DeepSDF/OccNet) | 未预见单层表面步进在半透明/毛发失效 | entity 补充单层深度步进局限性 |
| W3 | 2019 → 2020 | 90% | 光学体绘制 + 坐标场 (NeRF) | 严重低估 Raymarching 算力开销 | 校准法则 1：硬件局部性优先 |
| W4 | 2020 → 2021 | 85% | 空间八叉树与张量分解 (PlenOctrees) | 忽视预计算存储体积爆炸 | 标记全显式网格预计算不可行 |
| W5 | 2021 → 2022 | 92% | 多分辨率哈希网格 (Instant-NGP) 与圆锥反走样 | 未预见体绘制无法与硬件光栅化合流 | 标记体渲染管线冲突为核心死穴 |
| W6 | 2022 → 2023 | 95% | 可微瓦片光栅化显式基元 (3DGS) | 未预见大视角移动伪影与走样 | 校准法则 2：显式基元代偿显存带宽 |
| W7 | 2023 → 2024 | 90% | 锚点压缩、2DGS 法线重构、抗走样 | 未解决非刚性流体撕裂破面 | 静态高斯扩展流体标记 `contested` |
| W8 | 2024 → 2025 | 88% | 连续介质力学绑定 (MPM-GS) 与神经漫反射解耦 | 低估动态多光源重光照显存带宽尖峰 | 补充高斯全局光照带宽边界 |
| W9 | 2025 → 2026 | 86% | 硬件光追原生求交试验与 UE Nanite 合流 | 工业工具链发版周期长 | 引入 18–24 个月落地迟滞因子 |

以上全部为**作者自报等级 3，仅供参考**。可核验的等级 1 事实仅包括：评分序列算术平均为 87.333…%；`reports/visual-report.html#L130-L153` 的 SVG 折线 9 个坐标点 `(90,145)…(810,90)` 与 `L156-L199` 的标签数值一一对应上述 9 个百分比；`W/raw/documents/walk-forward-backtest-report.md` 另有一套 3 回合（2020 / 2023 / 三大铁律）叙述，与 9 窗口表并非同一结构。

### 5.3 Miss 偏差写回的反脆弱闭环

偏差写回有三层落点 `[来源: 2-W/AGENTS.md#L43-L49]`：
- **实体层**：`entity/3d-gaussian-splatting.md#L22-L25` 实存 3 条「历史误区与失效案例 (回测反馈写回)」，分别绑定 Window 6（膨胀变形）、Window 7（流体剪切穿帮）、Window 9（>1000 万高斯软件基数排序显存带宽墙）。这是全仓唯一实际落盘了「历史误区」小节的实体卡，其余 8 张实体卡没有该小节（等级 1 交叉核验）。
- **状态层**：规则要求把被推翻/严重偏差的旧推论状态降级为 `contested` 或 `archived` `[来源: 2-W/AGENTS.md#L48]`；但当前 5 张 `conclusion/*.md` 全部仍为 `status: solid` `[来源: 1-W/conclusion/2027-hardware-rt-native-gaussians.md:L4]`、`[来源: 1-W/conclusion/2027-microsecond-neural-gi-caching.md:L4]`、`[来源: 1-W/conclusion/2027-topology-dynamic-neural-fluids.md:L4]`、`[来源: 1-W/conclusion/2027-world-model-streaming-lod.md:L4]`、`[来源: 1-W/conclusion/attention-decay-in-long-context.md:L4]`，没有任何 `contested` 或 `archived` 实例。**推断**：降级规则在文本上存在、在现有数据中未被演示，9 窗口中标注的「标记 contested」等动作未落实到任何结论卡。
- **规则层（校准法则）**：两份具体文本可见：`Calibration Law 1`（体积隐式表示缺 Early-Z 与空间局部性，算力开销被采样点线性放大）`[来源: 3-W/raw/documents/walk-forward-backtest-report.md#L21-L22]`；`Calibration Law 2`（显式基元空间换时间，离散非结构化必然导致显存带宽过载与反走样危机）`[来源: 3-W/raw/documents/walk-forward-backtest-report.md#L40-L41]`；以及「三大不可逆底层铁律」硬件原生性、工业管线合流、物理连续性 `[来源: 3-W/raw/documents/walk-forward-backtest-report.md#L47-L54]`。

### 5.4 与波普尔证伪、铁人辩护的关系

波普尔贡献的是**结论的准入条件**：每张结论卡必须声明 `falsification_condition`（「陈述在何种具体条件发生变化时，此结论彻底失效」`[来源: 2-W/schema.md#L102]`），lint 以长度 ≥10 强制 `[来源: 1-W/bin/wiki-lint.mjs#L193-L195]`。铁人辩护贡献的是**结论的对称性约束**：必须为反方构造最强论据而非稻草人 `[来源: 2-W/AGENTS.md#L15-L16]`，lint 以 `strongest_dissent` 长度 ≥10 强制 `[来源: 1-W/bin/wiki-lint.mjs#L198-L200]`。

二者的工程差别（推断）：证伪条件面向**未来的外部世界**（若显存带宽翻倍且软件排序 <0.2ms 则推论失效 `[来源: 3-W/conclusion/2027-hardware-rt-native-gaussians.md#L12]`），铁人辩护面向**当下的论证内部**（BVH 遍历重启导致着色器发散与缓存击穿，能效未必优于瓦片光栅化 `[来源: 3-W/conclusion/2027-hardware-rt-native-gaussians.md#L13]`）。滚动回测则把这两者接入时间序列：既检验过去的命中/踩空，又用踩空重写实体边界，从而让面向 2027 的预测带有「被历史校准过」的置信标签。

---

## 6. 案例深读：神经渲染 2015–2026 回测与 2027 四大预测结论卡

### 6.1 证据档案的三层结构

`raw/` 的 5 个文件按用途分为三类：
- **历史真值**：`raw/documents/neural-rendering-history-2015-2023.md`（34 行）分三阶段——前 NeRF 时代体素 $O(N^3)$ 显存诅咒锁死 $64^3$/$128^3`[L9-L11]`、DeepSDF/OccNet/SRN 坐标 MLP 突破 `[L12-L14]`、NeRF 体绘制 + Instant-NGP + Mip-NeRF 360 `[L20-L26]`、3DGS 显式瓦片光栅化 100+ FPS 与四大遗留瓶颈 `[L32-L34]`；`raw/documents/neural-rendering-state-2024-2026.md`（20 行）记 Scaffold-GS/Octree-GS 10~20 倍压缩、2DGS、GPU RT Core 转向 `[L9-L12]`，PhysGaussian/MPM-GS 与 PBR 逆分解 `[L14-L16]`，UE 5.6+/Unity 半透明 Alpha Blending 与 Nanite Early-Z 管线冲突、阴影与 G-Buffer 缺失 `[L18-L20]`。
- **回测记录**：前述两份 backtest 文档。
- **会话实录**：`raw/sessions/2026-12-11-rag-vs-finetuning.md`（18 行），yuhang 与 Cindy AI 关于「1M/2M 上下文为何仍需 RAG」的对话，提出信噪比稀释、Lost in the Middle、认知漂移三因 `[来源: 2-W/raw/sessions/2026-12-11-rag-vs-finetuning.md#L11-L18]`。

### 6.2 四张 2027 结论卡的结构化解剖

四张卡共享完全一致的**七段式骨架**：Frontmatter（`claim` / `status: solid` / `confidence: high-inference` / `evidence_sources` / `related_entities` / `falsification_condition` / `strongest_dissent` / `updated`）→ `# 标题` → `### 核心主张声明` → `### 论证链条`（1. 经验现象 / 2. 机制演绎 / 3. 备选方案排除）→ `### 证伪条件与失效边界`（正文重述并常比 frontmatter 多一个替代失效场景）→ `### 铁人反方论据`（正文比 frontmatter 更具体地给出机理反驳）→ `### 采纳代价与代偿`。

| 结论卡 | 原子主张（摘要） | 关联实体 | 证伪条件（要点） | 铁人反方（要点） | 采纳代价 |
|---|---|---|---|---|---|
| `conclusion/2027-hardware-rt-native-gaussians.md` | 主流 GPU RT Core 原生求交神经椭球，终结软件基数排序 | `hardware-rt-native-primitive`、`3d-gaussian-splatting` `[L9-L11]` | 显存带宽翻倍且排序 <0.2ms，或专用光栅化 ASIC 爆发 `[L12]` | BVH $O(\log N)$ 树查找重启引发着色器发散与缓存击穿 `[L13]`；Any-hit Shader 破坏 Early-Hit `[L31]` | 重烘焙 BVH，放弃旧卡通用着色器兼容 `[L34]` |
| `conclusion/2027-microsecond-neural-gi-caching.md` | 剥离高阶球谐，转向微秒级 NRC 实现动态 PBR 漫反射 | `neural-radiance-caching`、`hardware-rt-native-primitive` `[L9-L11]` | 移动端单像素全路径追踪硬件 <5W `[L12]`；或全动态多弹射 120 FPS `[L28]` | 小网络高频阴影低通模糊抹杀接触硬阴影 `[L13]`；时间拖影与带宽尖峰 `[L31]` | 固定 Tensor Core 算力预算做逐帧在线微调 `[L34]` |
| `conclusion/2027-topology-dynamic-neural-fluids.md` | MPM 与高斯生命周期动态分裂绑定的实时流体落地商业引擎 | `topology-dynamic-splatting`、`3d-gaussian-splatting` `[L8-L10]` | Neural SDF 实时提取 >120 FPS 零伪影 `[L11]`；或 Marching Cubes <1ms 零噪波 `[L27]` | 剧烈剪切分裂产生针状闪烁，难达 3A 验收 `[L12]`；水面高光「珍珠散落感」 `[L30]` | 显存维护八叉树邻域搜索与时间步进积分 `[L33]` |
| `conclusion/2027-world-model-streaming-lod.md` | 开放世界引擎 >1000m 超远景改由端侧视频世界模型流式投射 | `world-model-neural-lod`、`hardware-rt-native-primitive` `[L8-L10]` | 万亿面几何零开销直通 SSD/虚拟内存加载 `[L11]`；或 PCI-E 6/7 使读取成本趋零 `[L27]` | 几何幻觉与时空闪烁，狙击镜拉近穿帮 `[L12]`；无法提供精确 Raycast Hit `[L30]` | 破坏单一确定性渲染管线，需混合合成 `[L33]` |

全部四卡均为**等级 3 作者自报预测，仅供参考**，不代表 2027 年实际工业事实。其可复用价值在**结构而非主张**：每张卡的 `falsification_condition` 都给出可量化阈值（0.2ms、5W、120 FPS、1ms、>1000m），`strongest_dissent` 都给出物理机制级反证而非泛泛质疑，`采纳代价` 都指出必须付出的系统资源（BVH 重建、Tensor Core 预算、八叉树显存、混合管线）。这三点正是本地 `skill-distill` 四道闸中「有判断 / 有证据 / 有边界」的模板化实现 `[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L18-L29]`。

### 6.3 第五张结论卡与两条 MOC 线索

除四张 2027 卡外，`conclusion/attention-decay-in-long-context.md` 是知识库自身方法论的元结论：「长上下文不能完全替代 RAG，直塞文档会导致注意力熵增与事实召回衰减」`[L3]`，关联 `context-rot` 与 `epistemic-drift` `[L8-L10]`，由 `synthesis/long-context-epistemology.md#L30-L31` 衍生。三张 synthesis 的完整映射：`long-context-epistemology` 3 实体 → 1 结论；`neural-physics-and-relighting` 4 实体 → 2 结论；`neural-primitive-hardware-evolution` 4 实体 → 2 结论。各 synthesis 均含「核心张力与权衡」与「模式矩阵 / 方案对比」表，但只有 `long-context-epistemology.md#L19-L21` 含 schema 要求的「交互动力学分析」小节，其余两张缺该小节（等级 1 核验；lint 不检查正文小节，故不报错）。

### 6.4 两份探查报告：把同一套编译协议套回 Yu Hang 本机仓库群

`HANDOFF.md#L43-L49` 记录 Yu Hang 在交付后启动 Cindy Orca 团队（`m5p1xgpa5tz2tdqxrr5dvakm`），创建 `repo_scout_1` 与 `repo_scout_2` 两名 Worker 并行扫描 `C:\Git-repo-AI\` 仓库群，寻找适合套用模板的落地场景。两份结果 `reports/scouting-agent-architecture.md`（77 行，探查日期 2026-12-11，Worker id `eeqik9kklw8ufw2d84re9zfd`）与 `reports/scouting-graphics-engineering.md`（91 行，同日，Worker id `fjk04ig54yj3dwb577ad80dt`）不是泛泛清单，而是**「raw 映射 → entity 提炼 → synthesis 张力 → 回测验证点 → 2027 推演」五段式**的完整演练，正好验证 §4 的编译 DAG 可跨领域复用。

**第一分册（知识库/学习/Agent 架构类，6 个工程）**：覆盖 `yuhang_prompt`（用例驱动判分 v1: 25/45 → v3.1: 43/45）、`AI_KnowledgeBase/AI_And_Game`（日更情报 Cron Pipeline，强制一句话可证伪论题与量化指标）、`AIAgentLearning`（ReAct/Reflexion/MCP + FDE 方法论）、`AI_Tutor-LearnerTown`（Three.js + 声明式蓝图，26 SPEC 与 22 个 Bug 台账）、`Kimi_Agent_ProtocolOS`（Huberman 818KB 原始文本 + WorkBuddy SQLite/jsonl 导出）、`CS2680-Courseware`（哈佛 2026 秋季教材镜像与 8 份 Slides）`[来源: 3-W/reports/scouting-agent-architecture.md#L11-L17]`。据此给出 `raw/documents/` 6 个子目录与 `raw/sessions/` 3 个子目录的映射蓝图 `[L21-L33]`、8 大候选实体（如 `agent-harness-loop`、`prompt-regression-testing`、`falsifiable-market-thesis`、`runtime-budget-gate`）`[L37-L46]`、2 个 synthesis（5 实体与 4 实体，均落在 3~7 区间）`[L50-L60]`、4 个回测验证点（含「提示词字数与依从性呈倒 U 型，59 行跌至 33/44、精简至 40 行达 43/45，把『冗余规则为负资产』写回知识库」`[L68]`）以及 2 条 2027 结论方案 `[L73-L76]`。

**第二分册（图形学/渲染/引擎/实验工程，6 个工程）**：覆盖 `DDGI-ReSTIR-Neural-Lesson`（14 教案、15 万+字、60+ 自测题）、`5_RenderDoc`（RenderDocMCP 六门禁自动化、RenderDocSAM 选区分割）、`UE5_Training_MCP`（Qwen3.5 0.8B/2B/4B LoRA 微调与评测）、`TapNow`、`self-driving-lab-for-phage-therapy`（DBTL 闭环与故障正交分类）、`8_Game`（`DOOM3_AINative` / `VibeGames` / `mini-browser-games` / `OpenGame`）`[来源: 3-W/reports/scouting-graphics-engineering.md#L11-L20]`。产出 10 大候选实体、3 个 synthesis（4 / 4 / 3 实体，`realtime-gi-trilemma`、`geometry-vs-compute-paradigm`、`domain-small-model-eval-crisis`）`[L40-L71]`、4 个回测验证点（其中 2025→2026 实测给出「0.8B 小模型在真实引擎编译下语法错误率达 37.9%，确立垂直小模型容量瓶颈法则」`[L83]`），以及 3 条 2027 工业落地推演 `[L87-L91]`。

**档案级观察（等级 1 + 推断）**：这两份报告是**提案而非已编译入库**——其提出的 18 个实体、5 个 synthesis 与 7 条 2027 结论在 `entity/`（9 张）、`synthesis/`（3 张）、`conclusion/`（5 张）中**均不存在**，即探查产物停留在 `reports/` 而未回流 canonical 层。这与 §1.3、§12.2 的「自述层与实现层脱节」是同一模式：**Yu Hang 的工作流擅长生成高质量结构化提案，但把提案真正编译进知识库与把机制落盘成校验代码是两件不同的事**。对 `yh_tomato_clock` 的启示（推断）：本仓 `.agent/inbox/` 人审合入通道的设计恰恰补上了这一「提案 → 正本」的断链，不应为了追求知识库体量而跳过人审直接批量生成卡片。

---

## 7. 刚性机器闸门：`bin/wiki-lint.mjs` AST 契约逐条拆解

### 7.1 先纠正一个命名：它不是 AST 解析器

`README.md#L19-L20` 称其为「基于 AST 静态分析」，`HANDOFF.md#L15`、`L37` 亦称「AST 级自动化检查工具」「静态 AST 分析与行号物理反链有效性检查 CLI」。但读取实际源码可见：全文件 235 行，仅导入 `fs`、`path`、`child_process` `[来源: 1-W/bin/wiki-lint.mjs:L7-L9]`，**没有任何 YAML/Markdown AST 库**；`parseFrontmatter()` 是 36 行手写行扫描 + 正则 `[来源: 1-W/bin/wiki-lint.mjs:L30-L65]`：用 `/^---\r?\n([\s\S]*?)\r?\n---/` 截取 frontmatter `[L31]`，逐行 `trim()` 并跳过空行与 `#` 注释 `[L38-L39]`，遇 `- ` 开头归入 `currentKey` 数组 `[L42-L47]`，否则按第一个 `:` 切分键值，值空则置 `[]`、`[a,b]` 则 split、其余去引号 `[L49-L62]`，返回 `{ frontmatter, body }` `[L64]`。

**等级 1 结论**：所谓「AST 契约」实际是**轻量正则 + 逐行键值解析 + 字符串包含判断**。它能拦的与不能拦的必须分清（见 §7.6）。这一命名落差本身是 `truth-seeking-research` 意义上的「文档写得比事实更乐观」，也是本档案坚持读源码而非读 README 的直接理由。

### 7.2 全局结构与退出语义

`ROOT = path.resolve(process.cwd())` `[L11]`，全局计数器 `errors` / `warnings` `[L12-L13]`，三色日志 `logError`（`[ERROR]` 红色、errors++）`[L15-L18]`、`logWarning`（`[WARN]` 黄色、warnings++）`[L20-L23]`、`logSuccess`（`[PASS]` 绿色）`[L25-L27]`。主流程按序调用 `checkRawImmutability()` → `checkEntities()` → `checkSynthesis()` → `checkConclusions()` `[L222-L226]`；`errors === 0` 时打印 `[PASS] 校验 100% 通过！(错误: 0, 警告: ${warnings})` 并 `process.exit(0)`，否则打印 `[FAILED] 校验未通过，发现 ${errors} 处阻断性违规，请按 schema.md 修复！` 并 `process.exit(1)` `[L229-L234]`。**关键语义**：警告不阻断退出码，只有 `logError` 影响退出码；且四个检查函数在每个目录不存在时直接 `return`（`[L70-L72]`、`[L92]`、`[L130]`、`[L167]`），因此一个空仓库也能「100% 通过」。

### 7.3 检查 1：`checkRawImmutability()`（L68–L87）

1. 若 `ROOT/.git` 不存在直接返回，注释说明「非 git 仓库或未初始化时不拦截」`[L69-L72]`；
2. 执行 `git diff --name-only HEAD` 与 `git diff --cached --name-only`（`stdio: ['pipe','pipe','ignore']` 抑制 stderr）`[L74-L75]`，合并两表并过滤 `f.startsWith('raw/')` `[L76-L77]`；
3. 若存在 `raw/` 变更且 `process.env.ALLOW_RAW_REORGANIZE` 未设置，对每个文件报 `logError`：「raw/ 目录为人类所有领地，未经授权禁止 Agent 篡改！(设置 ALLOW_RAW_REORGANIZE=1 可豁免)」`[L79-L83]`；
4. `try/catch` 吞掉异常，注释为「忽略未提交或空分支的异常」`[L84-L86]`。

**防止什么**：把「人类领地只读」从口号变成提交前可阻断的门禁，对应 `AGENTS.md#L20-L21`。
**绕过面（等级 1 推断）**：只检查已跟踪文件的 unstaged/staged diff；**不检查 `raw/` 下的未跟踪新文件、删除后未暂存、或子模块/符号链接**；`catch` 吞异常意味着 Git 报错时静默放行；`ALLOW_RAW_REORGANIZE` 只要设为任意真值字符串即豁免。

### 7.4 检查 2：`checkEntities()`（L90–L125）

对 `entity/*.md` 每个文件 `[L94]`：
- `parseFrontmatter` 返回 `null` → ERROR「缺少 YAML Frontmatter」并 `continue` `[L103-L106]`；
- `frontmatter.type !== 'entity'` → ERROR `[L109-L111]`；
- `category` 不在 `['concept','architecture','pattern','tool','problem']` → ERROR `[L95,L112-L114]`；
- `status` 不在 `['provisional','solid','contested','archived']` → ERROR `[L96,L115-L117]`；
- `created` 或 `updated` 缺失 → ERROR `[L118-L120]`；
- 正文既不含 `### 定义` 也不含 `### Definition` → **WARN**（建议而非阻断）`[L121-L123]`。

**不检查**：`aliases` 是否与 `canonical-terms.json` 对齐、`### 边界与典型误区` / `### 关联实体` 是否存在、`[[entity/...]]` 双链目标是否存在、日期格式是否合法。因此 `AGENTS.md#L19` 的「杜绝同义词分裂」在 lint 层无强制力。

### 7.5 检查 3：`checkSynthesis()`（L128–L162）

对 `synthesis/*.md` `[L132]`：
- 缺 Frontmatter → ERROR `[L139-L142]`；
- `type !== 'synthesis'` → ERROR `[L145-L147]`；
- `!frontmatter.topic` → ERROR「缺少 topic 论题字段」`[L148-L150]`；
- `entities` 非数组 → ERROR `[L151-L153]`；
- `entities.length < 3` → **WARN**「关联实体过少……推荐 3~7 个」`[L155-L156]`；
- `entities.length > 7` → **ERROR**「违反 Miller's Law：关联实体过多 (${n} 个 > 7)。必须拆解为父子 MOC 专题！」`[L157-L159]`。

**不检查**：`entities` 数组中每个 `[[entity/xxx]]` 是否指向真实存在的实体卡、是否重复、`status` / `updated` 是否合规。实体引用存在性这项校验被放在了可选外挂 `generate-architecture.mjs` 中 `[来源: 1-W/skills/wiki-visualize/scripts/generate-architecture.mjs:L200-L206]`，而 `AGENTS.md#L66` 明确「核心 `wiki-lint` 不依赖任何可选外挂」——即**核心闸门放过了悬空实体引用，只有生成架构视图时才会拦**。

### 7.6 检查 4：`checkConclusions()`（L165–L220，最严格）

对 `conclusion/*.md` `[L169]`，`validConfidence = ['fact','high-inference','hypothesis']` `[L170]`：
1. 缺 Frontmatter → ERROR `[L177-L180]`；
2. `type !== 'conclusion'` → ERROR `[L183-L185]`；
3. `!claim || claim.length < 5` → ERROR「缺少有效 claim 单一主张声明 (至少 5 字符)」；`claim.length > 60` → **WARN**「可能违反单一原子主张原则」`[L186-L190]`；
4. `!falsification_condition || length < 10` → ERROR「缺少有效的 falsification_condition（可伪伪性失效条件缺失，不可作为硬认知入库！）」`[L193-L195]`；
5. `!strongest_dissent || length < 10` → ERROR「缺少有效的 strongest_dissent（必须记录反方最强辩护论据 Steel-man！）」`[L198-L200]`；
6. `confidence` 不在三枚举 → ERROR `[L202-L204]`；
7. `evidence_sources` 非数组或空 → ERROR「必须包含至少一个指向 raw/ 的证据溯源链」`[L207-L209]`；否则逐条 `ev.replace(/[\[\]"']/g,'').split('#')[0].trim()` 剥掉 `[[` `]]` 引号与 `#` 锚点，拼 `path.join(ROOT, clean)`，用 `fs.existsSync` 检查**文件存在性**，不存在则 ERROR「证据链断裂：引用的原始证据文件不存在 -> ${clean}」`[L211-L217]`。

**这是全仓最接近「证据链闭环」的代码，但有三个可核验的硬缺口**：
- **不校验行号**：`split('#')[0]` 直接丢弃 `#L45-L78` 锚点 `[L212]`，所以「行号物理反链有效性」`HANDOFF.md#L37` 与 `visual-report.html#L352` 的「100% 物理回溯」均无代码实现。而实测所有结论卡引用的行号范围均超出目标文件真实行数：`raw/sessions/2026-12-11-rag-vs-finetuning.md` 仅 18 行，却被 `conclusion/attention-decay-in-long-context.md#L7,L22` 引用 `#L45-L78`；`raw/documents/neural-rendering-state-2024-2026.md` 仅 20 行，却被引用 `#L30-L45`、`#L50-L70`、`#L70-L85`、`#L90-L130`；`raw/documents/walk-forward-backtest-report.md` 仅 54 行，却被引用 `#L65-L85`、`#L75-L85` `wc -l` 实测。**也就是说，所有证据行号锚点都是断的，而 lint 仍报 0 Errors 0 Warnings**（等级 1）。
- **不检查 `related_entities`、`status`、`updated`**，尽管三者在 `schema.json#L89-L99` 中为 required。
- **不要求 `evidence_sources` 真的以 `raw/` 开头**：错误信息说「指向 raw/」，代码只做 `fs.existsSync`，指向任意存在文件即可通过。

### 7.7 与本地项目机判体系的对照

`P/scripts/check-refs.py` 恰好补上了 OpenLLMWiki 缺失的那一环：它解析 Markdown 链接、行内代码路径、正文裸路径三类引用，并明确「`file:line` 形式 → 额外校验行号不超出文件行数」「md 目标的 `#锚点` → 校验目标文件里确实有该标题」`[来源: 1-P/scripts/check-refs.py#L14-L32]`；且已接入 `pr-gate` 第 5 闸门，与 `AGENTS.md§1.5` 的「可达性机器必查 / 内容相符独立 reviewer / 跨正本口径评审回路」三层归属配套 `[来源: 2-P/AGENTS.md#§1.5 文档引用的检查归属（分级声明）]`。**推断**：把 `wiki-lint.mjs` 的行号锚点校验思想与 `check-refs.py` 的成熟实现结合，是两端最直接的互惠点（详见 §10、§11）。

### 7.8 CLI 封装与入口契约

`package.json` 定义三条脚本：`lint` → `node bin/wiki-lint.mjs`、`visualize:architecture` → `node skills/wiki-visualize/scripts/generate-architecture.mjs`、`visualize:architecture:check` → 同脚本加 `--check` `[来源: 1-W/package.json:L6-L10]`；`type: module` 决定 `.mjs` 与 ESM import `[L5]`。`bin/wiki-lint.ps1` 仅有 5 行：声明 `param([switch]$Strict)`（**该参数未被使用**）、`$ErrorActionPreference = "Stop"`、调用 `node "$PSScriptRoot/wiki-lint.mjs"`、`exit $LASTEXITCODE` `[来源: 1-W/bin/wiki-lint.ps1:L1-L5]`——即 Windows 封装只是把 Node 退出码原样透传，没有额外校验逻辑；`$Strict` 是死参数。三条入口把「核心闸门」与「可选派生视图」在命令层彻底分开，呼应 `AGENTS.md#L66`「不属于核心编译链」的声明。

---

## 8. Agent Skill 架构：`walk-forward-predict` 与 `wiki-visualize`

### 8.1 `walk-forward-predict`：被文档反复引用、但物理缺席的技能

`README.md#L15-L16` 描述它「将『事实切片 → 样本外盲测 → 真值审计计分 → 偏差写回失效级联』的方法论固化为通用 Agent Skill，可直接复用于其他技术与行业知识库」；`HANDOFF.md#L22` 称「抽象出通用 Agent Skill：`skills/walk-forward-predict/SKILL.md`」，`HANDOFF.md#L36` 将其列入核心文件索引表；`reports/README.md#L9` 亦列之。但 HEAD `fc6573d` 的 `skills/` 目录只有 `wiki-visualize/` 一个子目录（等级 1 文件树实测）。

**取证结论**：`W/skills/walk-forward-predict/SKILL.md` **不存在**。因此本档案不臆造其 recall conditions、steps 或 boundaries；只能记录「文档声称其流程为四段式」（等级 3 自述）与「实际未入库」（等级 1 事实）之间的落差。这与 `visual-report.html` 的伪造终端凭据、`claim` 三处长度冲突共同构成「自述层与实现层脱节」的一组证据（详见 §12.2）。

### 8.2 `wiki-visualize`：可选派生视图外挂的完整设计

`skills/wiki-visualize/SKILL.md`（87 行）的 frontmatter `description` 写成召回条件而非内容摘要：「Optional derived-view addon for YuHang-OpenLLMWiki. Generate a self-contained architecture diagram and manifest from canonical entity/synthesis/conclusion cards without becoming a second source of truth. Graphify adapter is a placeholder until explicitly enabled.」`[来源: 2-W/skills/wiki-visualize/SKILL.md#L1-L4]`。这与本地 `skill-distill` 要求「`description` 写成**召回条件**（『什么时候该用』），不是内容摘要」`[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L34]` 是同一种 skill 工程规范。

**何时使用 / 不适用** `[来源: 2-W/skills/wiki-visualize/SKILL.md#L12-L22]`：
- 适用：看编译架构图与回测写回闭环；从现有卡片实时派生知识拓扑（synthesis → entity、conclusion → entity）；生成离线自包含 HTML 给人类或手机端；检查视图是否过期（`source_hash` 不一致）。
- 不适用：把图当事实源；用图替代 `wiki-lint`、证据反链、证伪条件或前向回测；默认全量扫描大型代码仓（属 Graphify 未来职责，需单独授权）。

**输入输出契约与强制边界** `[来源: 2-W/skills/wiki-visualize/SKILL.md#L48-L69]`：
- 只读输入 `design.md`、`schema.md`、`entity/`、`synthesis/`、`conclusion/`；`raw/` 只做题数统计与路径清单哈希，**不把正文读进图**（`generate-architecture.mjs#L149-L150` 对 `raw/` 路径只 `hash.update('path-only')`）；
- 输出必须在 `reports/derived/<view>/`，manifest 带 `derived: true`、`do_not_edit: true`、`source_hash`、`generator_version`；
- 图上节点只能引用存在的 canonical ID；发现缺失 entity、证据文件或 synthesis 超出 3–7 实体时**直接 exit 1** `[L200-L220]`；
- 禁止反向污染：不得从视图自动写回 canonical 卡片或 `raw/`；canonical 变更后必须重生成，`--check` 返回非零即表示过期。

**生成器实现要点**（`generate-architecture.mjs`，452 行）：
- 参数 `--root` / `--out` / `--check` / `--help`，默认根目录由 `__dirname` 上溯三级 `[L9-L24]`；`GENERATOR_VERSION = '1.0.0'` `[L10]`；
- 复用与 lint 同构的手写 `parseFrontmatter` `[L44-L73]`；`normalizeId()` 剥 `[[` `]]`、别名 `|`、锚点 `#` 与 `.md` `[L75-L82]`；`normalizeRef()` 对证据引用补 `.md` `[L84-L91]`；
- `collectCanonicalFiles()` 收集 `design.md`、`schema.md`、三层卡片及 `raw/` 全路径 `[L129-L143]`；`computeSourceHash()` 以 sha256 逐文件 `rel + '\0' + 内容 + '\0'` 累加，`raw/` 用 `'path-only'` 占位 `[L145-L157]`；
- `buildModel()` 构造 `schema: 'wiki-visualize/architecture/v1'` 模型并做双向引用校验：synthesis 的 `entities` 全部在 `entityIds` 内且数量 3–7（**上下界均 ERROR**），conclusion 的 `related_entities` 全部存在、`evidence_sources` 文件存在 `[L159-L241]`；
- `renderPipelineSvg()` 画 raw → entity → synthesis → conclusion 四段管线 + 一条虚线回测反馈弧（标签明确写「偏差写回 entity 历史误区，并将失效 conclusion 降级为 contested / archived」）`[L243-L283]`；`renderGraphSvg()` 画三列节点与贝塞尔连线 `[L285-L353]`；`renderHtml()` 内联 CSS + SVG、零外网依赖 `[L377-L423]`；
- `--check` 模式不改写文件，只比对 `OUT_JSON` 与 `OUT_HTML` 是否存在、`generator_version` 是否相等、`saved.source_hash !== model.source_hash` 则报「stale」并 exit 1 `[L427-L443]`。默认模式写 `architecture.json` 与 `index.html` `[L445-L451]`。

**配置与 Graphify 占位**：`config.json` 顶层 `addon: "wiki-visualize"`, `optional: true`, `core_dependency: false` `[来源: 1-W/skills/wiki-visualize/config.json:L2-L5]`；`views.architecture` 为 `enabled: true, status: "implemented"`，`views.graphify` 为 `enabled: false, status: "placeholder"` 且 `note: "No CLI dependency yet. Must not become source of truth."` `[L7-L31]`。`adapters/graphify/README.md` 规定其未来唯一角色是「大型源码仓的只读证据定位器」：输入须人类明确授权具体目录、不以整个 `raw/` 为默认范围；输出到 `reports/derived/graphify/<timestamp>/`；仅用 `explain / path / query` 辅助定位；任何发现必须回到正常编译流程补齐 `source_file:line` 证据、`falsification_condition`、`strongest_dissent` 后才能入库；`INFERRED` / `AMBIGUOUS` 边不得等同事实结论 `[来源: 2-W/skills/wiki-visualize/adapters/graphify/README.md#L9-L17]`。启用前 5 项检查清单见 `[L21-L29]`。

**与其他三个 Skill 的手法规律（推断）**：`wiki-visualize` 把「派生视图不得成为第二事实源」写进 manifest 字段（`derived: true`、`do_not_edit: true`）和 `--check` 的哈希闸门，这与本地 `hackathon-pitch-pipeline` 的「正本单一化」「状态标记防把假设写成完成」`[来源: 2-P/.claude/skills/hackathon-pitch-pipeline/SKILL.md#L47-L72]` 是同一治理模式在不同介质（Markdown 知识库 vs 路演文档）上的实现。

---

## 9. 与 Yu Hang 个人工作方式的细粒度对齐

### 9.1 共享的认识论 DNA（证据支持，非泛泛类比）

| 维度 | OpenLLMWiki 侧 | yh_tomato_clock 侧 | 共同点 |
|---|---|---|---|
| 反谄媚 / 求真优先 | 「你不是一个讨好用户的助手」；严禁客套与赞美 `[来源: 2-W/AGENTS.md#L9,L13-L14]` | 「回答以求真为最高目标。事实不够就直说不够，不奉承」`[来源: 2-P/.claude/skills/truth-seeking-research/SKILL.md#L13]` | 同一认识论立场 |
| 证据分级与引用 | 等级 1/2/3 + 来源路径逐条标注（本档案方法论）；`evidence_sources` 必须溯源 `[来源: 2-W/schema.md#L98-L99]` | 0–4 级可信度表 + `[来源: 等级-标识]` + 「等级 ≥3 必须附『仅供参考』」+「禁止心算，非平凡计算用脚本完成」`[来源: 2-P/.claude/skills/truth-seeking-research/SKILL.md#L27-L54]` | 分级引用 + 脚本复算 |
| 独立对抗评审 | 铁人辩护 `strongest_dissent` 硬门槛 `[来源: 1-W/bin/wiki-lint.mjs#L198-L200]` | 3 council 不同模型独立 subagent 攻击、≥1 adversarial finding、≥2/3 共识 `[来源: 2-P/docs/spec.md#L33-L35]`、`[来源: 2-P/docs/PROMPT_PRO.md#L36-L37]`、`[来源: 2-P/AGENTS.md#独立评审（FR-608）]` | 反方必须结构化留痕 |
| 机器闸门先于宣布完成 | `wiki-lint.mjs` exit 0/1 + `visualize:architecture:check` `[来源: 1-W/package.json#L6-L10]` | 「证据先于宣布完成：完成必须有命令输出证明」`[来源: 2-P/AGENTS.md#硬红线]`；R1 `pre-merge-check.sh`、`check-refs.py`、`pr-grade.sh` `[来源: 2-P/AGENTS.md#R1 合并前的冲突与基线检查]、[来源: 2-P/AGENTS.md#§1.5 文档引用的检查归属（分级声明）]` | 口号必须编译成退出码 |
| 只读领地 / 所有权 | `raw/` 人类领地 + `ALLOW_RAW_REORGANIZE` `[来源: 1-W/bin/wiki-lint.mjs#L68-L87]` | 一个文件一个写者 + `ownership-check` + 禁止 agent 直接编辑 `AGENTS.md` 与 memory/core 保留区、改走 `.agent/inbox/` `[来源: 2-P/AGENTS.md#硬红线]、[来源: 2-P/AGENTS.md#沉淀纪律]` | 写权限按领地物理隔离 |
| 正本单一化 | 派生视图 `derived: true` / `do_not_edit: true` / 禁止反向污染 `[来源: 2-W/skills/wiki-visualize/SKILL.md#L64-L69]` | 「每个决策只留一份正本，其他文档引用它，不复制它」`[来源: 2-P/.claude/skills/hackathon-pitch-pipeline/SKILL.md#L63-L72]`；`docs/spec.md` 为产品规格正本 `[来源: 2-P/AGENTS.md#事实优先级]` | 一份正本 + 只读派生 |
| 术语防漂移 | `canonical-terms.json` + 概念奥卡姆剃刀 `[来源: 1-W/canonical-terms.json#L2-L3]`、`[来源: 2-W/AGENTS.md#L17-L19]` | `GLOSSARY.md`「术语一经敲定即作为共享语言，禁止随意改动或指代不清」`[来源: 2-P/GLOSSARY.md#L3]` | 共享词汇表 + 边界反模式 |

### 9.2 Prompt-Pro / skill-distill 与知识编译 DAG 的同构与差异

`prompt-pro` 的五槽位（目标 / 验收 / 范围「动什么 + 不动什么」/ 约束 / 输出）+ 审计类追加「该说的没说」`[来源: 2-P/.claude/skills/prompt-pro/SKILL.md#L24-L34]`，与 `docs/PROMPT_PRO_EXPERT_DISTILL.md` 中为该档案生成的五槽位契约 `[来源: 2-P/docs/PROMPT_PRO_EXPERT_DISTILL.md#L33-L43]` 形成「任务级前置编译器」。与 OpenLLMWiki 的「会话级后置编译器」（`AGENTS.md§二` 四步流水线）对照：

- **同构**：`prompt-pro` 第 2 步「先看真实系统，再写提纲……grounding 的成本高于提纲本身」`[来源: 2-P/.claude/skills/prompt-pro/SKILL.md#L21-L22]` 对应 OpenLLMWiki 的 `raw/` 只读凭证领地；五槽位的「范围：动什么 + 不动什么」对应 `raw/` 只读红线；「审计类任务额外加一条：该说的没说」对应本节 §1.2 的自报降级声明。`skill-distill` 四道闸（可复用 / 有判断 / 有证据 / 有边界）`[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L18-L29]` 与结论卡的 `falsification_condition` + `strongest_dissent` + `evidence_sources` 三件套是同一「准入门槛」思想。
- **具体差异（推断）**：`prompt-pro` 是**执行前**把高熵请求压成契约，产物是「提纲」（输入而非交付物，`SKILL.md#L14`）；OpenLLMWiki 是**执行后**把高熵会话蒸馏成卡片，产物即知识库本身（交付物）。`skill-distill` 的四段式经验写法是「结论 → 为什么（带证据）→ 怎么防再犯（可断言的那一步）」`[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L38-L40]`，与结论卡六段式相比少了「铁人反方」与「采纳代价」，但多了「可断言的那一步」的机器可执行导向。

### 9.3 决议层、记忆层与人审裁决

`docs/DECISIONS.md` 把决策分三类：A 代码可判定（答案在仓内，PR 写一行 `file:line`）、B 仓外事实（只问**一轮**最小问题集然后停）、C 产品/体验方向（给 2–3 个选项+推荐，交给人类，不得代选），并立四条硬规则「不得把 C 降级成 A」「一轮问题」「问题必须能用artifact回答」「沉默不是批准」`[来源: 2-P/docs/DECISIONS.md#L7-L27]`。这与 `AGENTS.md§三`「踩空必须写回、命中维持 `solid`」形成有趣的**判决权对照**：OpenLLMWiki 里「历史真值」是外部 Ground Truth，Agent 据以自纠结论状态；`yh_tomato_clock` 里 B/C 类问题的最终裁决权留在人类，Agent 不得自纠或默许。两者共享「没有授权就不许替人做判断」的底线。

记忆层 `memory/invariants.md` 与 `memory/symptom-routing.md` 的设计纪律高度精炼：前者「一条规则 = 规则 + 为什么 + 怎么检查」，「Fewer and sharper beats complete. Fifteen bullets is already a lot」`[来源: 2-P/memory/invariants.md#L3-L20]`；后者「一行一个用户原话症状 → 3~5 个文件，按可能性排序」「同 PR 加行」「删过期行」「不预填猜测」`[来源: 2-P/memory/symptom-routing.md#L3-L21]`。**实况核验**：两份文件截至当前仍只含模板示例条目（分别是 `findMany` 软删除与 `login redirects to the wrong page`），尚未填入番茄钟真实规则 `[来源: 1-P/memory/invariants.md#L24-L26]`、`[来源: 1-P/memory/symptom-routing.md#L25-L26]`；沉淀出口通过 `P/AGENTS.md#沉淀纪律` 的 `.agent/inbox/` 人审合入通道约束。这与 OpenLLMWiki「实体卡仅 1 张真正写回历史误区、结论卡 0 张降级」形成镜像：**两仓都建立了优雅的沉淀机制，但真实数据的填充度都远低于机制设计**（等级 1 推断）。

### 9.4 10 分钟检查、语音播报与「吃掉死清单」的认识论解读

`P/GLOSSARY.md` 定义「周期轮询检查 (Polling Check)」为「每隔固定时间（如 10 分钟）主动触发与 WorkBuddy / Agent 对齐检查的行为」，反模式是「禁止无反馈盲跑」`[L12]`；「周期检查锚点 (10min)」是「提醒与状态刷新触发器」，「不是繁琐的中转代理」`[L22]`；「时间颗粒度四级视图」为日(Tasklist)/周(Phase)/月(Milestone)/决策树与阻塞点 `[L23]`；「周期节律报」拒绝流水账，须指出完成度、关键进展与阻塞项，篇幅适配 30–40 秒语音 `[L30]`。实现层对应 `src/tomato_clock/briefing_scheduler.py`（`BriefingScheduler.check()` 定时判定）、`briefing_engine.py`（`BriefingEngine.generate_brief()`）、`voice_service.py`（Edge-TTS 主链 + macOS `say -v Tingting` 降级）、`gui_app.py:_handle_interval_check()`（10 分钟间隔检查）、`idea_rotator.py`（`accept_current()` / `reject_current()` 灵感池满意度裁决）、`board_engine.py`（`HorizonLevel` / `ItemStatus` / `get_active_blockers()`）。

**「和我细细相关」的深层对齐（推断）**：OpenLLMWiki 的「偏差强制写回」在时间序列尺度上运行（年度窗口 W1–W9 → 改实体与规则）；`yh_tomato_clock` 的「10 分钟检查 + 满意沉淀 / 不满意继续脑暴」是**同一反脆弱闭环在 10 分钟尺度上的运行**——`src/tomato_clock/idea_rotator.py` 的 `accept_current` / `reject_current` 就是人类给出的 Ground Truth，而「吃掉死清单」`[来源: 2-P/AGENTS.md#1. 软件交付边界与核心定位]` 与 `design.md#L4-L6` 否决 `connection/` 的动机一致：拒绝制造大量空心、无反馈的孤岛条目（无论是孤立便签还是空心两两连接文件）。语音播报（`edge-tts` + `afplay` + `say -v Tingting` 容灾 `[来源: 2-P/AGENTS.md#1. 软件交付边界与核心定位]`、`[来源: 2-P/WORKBENCH.md#L18]`）则相当于把「知识库审计大屏」换成了**低注意力占用的听觉通道**，把「人审裁决」嵌进日常节拍而非额外打开一个 Obsidian 窗口。

**必须说明的差异**：OpenLLMWiki 的 Ground Truth 是**不可由人类随意改写的外部历史**（`raw/` 只读）；番茄钟的 Ground Truth 是**人类当下的满意度裁决**（可能随心情、精力波动），不存在客观的 87.3% 计分口径。因此把「回测准确率」直接搬到计时器会犯范畴错误（详见 §10、§12）。

---

## 10. 与 yh_tomato_clock 的可落地映射矩阵

### 10.1 先说清楚三重结构性缺口（等级 1 实测）

在谈映射前必须诚实声明：`yh_tomato_clock` **没有 Obsidian vault**（无 `.obsidian/`、无双链 `[[...]]` 知识库）、**没有 Node CLI**（清单仅见 `scripts/*.py`、`scripts/*.sh`、`run.py`、`start.sh`，无 `package.json`、无 `.mjs` 运行入口）、**没有时间序列 Ground-Truth 表**（`src/tomato_clock/` 的持久化仅是 `.scratch/board_data.json`、`.scratch/game_ideas.json` 两处 JSON 状态 `[来源: 1-P/src/tomato_clock/board_engine.py:L58]`、`[来源: 1-P/src/tomato_clock/idea_rotator.py:L85]`，无按时间戳切片的历史真值台账）。因此**不存在任何「开箱即搬」的源码级复用**；可迁移的只有契约设计、字段语义与闸门思想。

### 10.2 映射矩阵

| 源概念（精确路径） | 目标文件 / 模块 / 工作流 | 采纳成本 | 边界 | 明确不要复制什么 |
|---|---|---|---|---|
| `canonical-terms.json` + 别名归一 `[来源: 1-W/canonical-terms.json:L2-L3]` | `P/GLOSSARY.md` 追加专家术语区（不覆盖现有 15 行）；可由 `P/scripts/check-refs.py` 扩展术语一致性检查 | 低（0.5–1 天，新增 JSON + 校验规则） | 术语仅限人机协作与知识治理层，不得改动番茄钟会话/短休息等既有行 | 不复制 9 个神经渲染词条及其英文别名表；不引入 Obsidian `aliases` 双链消歧 |
| `entity` / `synthesis` / `conclusion` 三层卡片与 frontmatter `[来源: 2-W/schema.md#L7-L127]` | 拟新增 `docs/EXPERT_GLOSSARY.md`（术语卡载体）+ 已存在 `P/docs/DECISIONS.md`（裁决载体）+ 拟新增 docs/knowledge 目录（如采纳） | 中（1–2 天，需定 schema + 模板） | 建议仅在 `docs/` 内做 Markdown 卡片，不改造 `src/tomato_clock/` 运行态 | 不复制 `synthesis.entities` 3~7 硬约束（本仓无 MOC 图谱需求）；不复制 `### 采纳代价与代偿` 以外的渲染大屏 |
| `status` 四态机 `provisional/solid/contested/archived` `[来源: 2-W/AGENTS.md#L53-L60]` | `P/docs/DECISIONS.md` 的 A/B/C 决策表 + `P/.agent/inbox/` 的 `confidence: verified|suspected` `[来源: 2-P/AGENTS.md#沉淀纪律]` | 低（映射语义，不新增文件） | `B/C` 类未决项永不自动升 `solid`；`silence is not approval` `[来源: 2-P/docs/DECISIONS.md#L26]` 优先 | 不复制「回测命中即自动维持 solid」的自动化升级逻辑（本仓无客观回测） |
| `falsification_condition` + `strongest_dissent` 硬门槛 `[来源: 1-W/bin/wiki-lint.mjs#L193-L200]` | `P/docs/PROMPT_PRO_EXPERT_DISTILL.md` 的验收槽 + `P/docs/spec.md` 任务 AC 列 + `P/.claude/skills/hackathon-pitch-pipeline/SKILL.md` 的独立评审回路 | 低（把两个字段写进验收模板） | 仅用于「前瞻/判断类」文档，代码 bug 修复仍以测试退出码为准 | 不复制 10 字符长度阈值的形式主义（应判语义可检查，而非字数） |
| `evidence_sources` 溯源反链 `[来源: 2-W/schema.md#L98-L99]` | `P/scripts/check-refs.py` 已实现「`file:line` 行号不越界 + md 锚点存在」`[来源: 1-P/scripts/check-refs.py#L29-L32]`；扩展到新文档即可 | **极低（已存在）** | 只查可达性，不查内容相符（内容相符由独立 reviewer，`AGENTS.md§1.5`） | **不复制 `wiki-lint.mjs:L212` 丢弃 `#` 锚点的做法**；这是源仓的缺陷而非特性 |
| `raw/` 只读红线 + `ALLOW_RAW_REORGANIZE` `[来源: 1-W/bin/wiki-lint.mjs#L68-L87]` | `P/AGENTS.md#沉淀纪律`「禁止 agent 直接编辑本文件与 memory/core/」+ `.agent/inbox/` 人审合入 + `R5` 红级治理面 `.agent-gate.conf` `[来源: 1-P/.agent-gate.conf#L1-L14]` | **极低（已存在且更强）** | 本地治理面比源仓更细（区分绿/黄/红级、10 分钟 TTL、独立评审） | 不复制 `ALLOW_RAW_REORGANIZE` 环境变量后门；本地用「用户明确指令」而非 env 开关 |
| `checkRawImmutability` / `checkEntities` / `checkSynthesis` / `checkConclusions` 四函数闸门 `[来源: 1-W/bin/wiki-lint.mjs:L68-L220]` | `P/scripts/pre-merge-check.sh`、`P/scripts/pr-grade.sh`、`P/scripts/check-refs.py`、`P/.github/workflows/pr-gate.yml` | **极低（已存在且更完备）** | 本地 R1 四步检查 + R1.1 TTL 10 分钟 `[来源: 2-P/AGENTS.md#R1 合并前的冲突与基线检查]` 已覆盖并超出源仓 | 不复制「目录不存在即 return、空仓 100% 通过」的宽松语义 |
| 派生视图只读 + `source_hash` 过期检查 `[来源: 1-W/skills/wiki-visualize/scripts/generate-architecture.mjs#L145-L157,L427-L443]` | `P/docs/speckit_workbench.html`、`P/docs/demo/mg_showcase_video.html` 等单文件 HTML 的「生成物不得当正本」纪律；可加生成时间戳 + 源文档哈希 | 低（复用 sha256 思路，Python 实现） | 仅用于离线展示页，不回写 `docs/spec.md` 与 `GLOSSARY.md` | 不复制 Node/ESM 生成器与 `reports/derived/` 目录结构；不复制 Graphify placeholder |
| 回测写回闭环（Miss → 实体历史误区 + 降级 + 校准法则）`[来源: 2-W/AGENTS.md#L43-L49]` | `P/memory/symptom-routing.md`（症状→文件）+ `P/memory/invariants.md`（规则+为什么+怎么检查）+ `P/.agent/inbox/` 人审合入 | 中（需先真正填充两份空模板，再定义「10 分钟检查的踩空写回」格式） | 本仓的「踩空」= 用户不满意/测试失败/独立评审阻塞项，非年度技术真值 | **不复制 9 窗口评分表与 87.3% 准确率数字**；不引入「加权平均」这类无权重的统计口径 |
| `walk-forward-predict` 四段式（仅文档自述）`[来源: 3-W/README.md#L15-L16]` | 对照 `P/.claude/skills/truth-seeking-research/SKILL.md`（分级引用）+ `P/docs/PROMPT_PRO_EXPERT_DISTILL.md`（五槽位契约） | 低（概念层对照，不新建技能） | 源技能物理缺失，不可作为可执行模板 | 不臆造不存在的 `SKILL.md` 内容；不复制「年度盲测」流程 |
| `reports/visual-report.html` 自包含离线大屏 `[来源: 1-W/reports/visual-report.html#L1-L364]` | `P/docs/speckit_workbench.html`、`P/docs/demo/mg_showcase_video.html`（已存在同类单文件 HTML 实践） | **极低（模式已存在）** | 展示层：**必须从真实命令输出生成**，不得手写「终端凭据」 | **不复制硬编码的 `[CHECK]` 终端收据与 87.3% 折线** `[来源: 1-W/reports/visual-report.html#L79,L346-L355]` |
| 语音/10 分钟检查/吃死清单（本地侧反哺源仓） | `P/src/tomato_clock/briefing_scheduler.py`、`voice_service.py`、`board_engine.py` | 反向（本仓 → 源仓无对应物） | 属本地独有产品能力，源仓无听觉通道与节拍器 | 源仓无 `raw/` 语音采集，不要为了对齐而给 Obsidian 加 TTS |

### 10.3 模块级接地（本地代码事实）

- `src/tomato_clock/timer_engine.py`（`TimerEngine`、`TimerState`、`TimerEvent`、`tick()`、`_complete_session()`）：纯时间状态机，与 OpenLLMWiki 的 `status` 生命周期无任何同构关系，**不要强行映射**。
- `src/tomato_clock/board_engine.py`（`HorizonLevel`、`ItemStatus`、`BoardItem`、`get_active_blockers()`）：四级看板与阻塞树，功能上对应「反脆弱闭环的待写回队列」，但目前无状态迁移审计日志。
- `src/tomato_clock/intake_parser.py`（`IntakeParser.parse()`）：模糊分类入口，对应 `raw/sessions/` 的「摄入检验」环节；其输出经 `gui_app.py:_on_intake_submit()` 弹窗供人二次确认 `[来源: 1-P/src/tomato_clock/gui_app.py:L846]`，对应 `docs/DECISIONS.md` 的 B/C 类人审裁决。
- `src/tomato_clock/idea_rotator.py`（`accept_current()` / `reject_current()`）：人类满意度 Ground Truth 的采集点，是最接近「前向回测对照」的现存机制。
- `src/tomato_clock/briefing_engine.py` / `briefing_scheduler.py` / `voice_service.py`：把「审计结论」编译成 30–40 秒语音节律报 `[来源: 2-P/GLOSSARY.md#L30]`，对应 OpenLLMWiki 的可视化大屏但走得更快、更轻。
- 测试面 `tests/` 共 18 个文件（含 `test_board_engine.py`、`test_guard_integration.py`、`levels/` 契约相关 `test_levels_modules.py` 等）：本地已有可执行验证基线 `python3 -m unittest discover -s tests -v` `[来源: 2-P/README.md#L48-L50]`，强度高于源仓的 `wiki-lint.mjs`。

---

## 11. 反脆弱迁移方案：直接搬 / 需改造 / 明确拒绝

### 11.1 直接搬（零或近零基础设施，只搬契约语义）

1. **证据分级与「仅供参考」硬标注**：将 `[来源: 1-W/bin/wiki-lint.mjs:L212]` 的教训与 `truth-seeking-research` 合并，规定凡等级 ≥3 的自述必须附「仅供参考」，且**不得把作者自报数字当作已验证事实** `[来源: 2-P/.claude/skills/truth-seeking-research/SKILL.md#L29,L52-L53]`。
2. **结论卡双字段**：把 `falsification_condition`（何时彻底失效）与 `strongest_dissent`（反方最强论据）复制到 `docs/spec.md` 的任务 AC、`docs/DECISIONS.md` 的方向选项与 `PROMPT_PRO_EXPERT_DISTILL.md` 的验收槽；要求可检查阈值而非形容词。
3. **派生视图只读三件套**：`derived: true` / `do_not_edit: true` / `source_hash` 的语义，用于本地 `docs/speckit_workbench.html` 与 `docs/demo/` 的单文件 HTML，明确「改知识改正本、展示页重生成」。
4. **反空心跳脱**:把 `design.md#L4-L6` 的三条否决理由（组合爆炸 / 空心节点 / 毛球图）作为「不吃死清单」文档侧的理论支撑，写进专家术语条目，防止后续会话给 `docs/` 增加大量两两关系文件。

### 11.2 需改造（保留认识论，换掉实现介质）

1. **规范术语词库 → `docs/EXPERT_GLOSSARY.md` + `canonical-terms-expert.json`**：沿用 `GLOSSARY.md` 现有四列（规范术语/英文标识符/领域定义/边界与反模式），新增 `aliases` 与 `source` 列，且每条带精确来源路径（如 `[来源: 1-W/canonical-terms.json:L2-L3]`）。建议术语名（**候选，供后续 distill 步骤裁决，非已落地**）：
   - `evidence-grade`（证据分级）— 区分可核验代码/规范文本/自述主张；
   - `falsification-condition`（证伪条件）— 陈述失效的可量化边界；
   - `steel-man-dissent`（铁人反方辩护）— 反方最强论据，禁稻草人；
   - `derived-view`（只读派生视图）— 带 `source_hash` 的非事实源产物；
   - `raw-immutability`（原始凭证只读）— 人类领地写权限红线；
   - `deviation-writeback`（偏差写回）— 踩空反向更新实体/不变量/症状路由；
   - `calibration-law`（推演校准法则）— 从踩空抽象出的可复用规则；
   - `conceptual-occam`（概念奥卡姆剃刀）— 优先扩展现有卡而非新建实体；
   - `single-atomic-claim`（单一原子主张）— 一文一主张；
   - `moc-degree-bound`（MOC 拓扑度 3~7）— 控制认知负载上限（仅作参考原则，不硬套本仓）；
   - `no-look-ahead`（零未来窥探）— 仅用于未来真有时间序列数据时；
   - `anti-sycophancy`（零谄媚）— 对面漏洞当面指出。
2. **回测协议 → 10 分钟检查的「满意度写回」轻量版**：保留「事实切片 → 盲测推论 → Ground Truth 对照 → 偏差写回」四段式骨架，把时间窗从「年」缩到「10 分钟」，把 Ground Truth 从「历史论文」换成「人类裁决 + 单元测试退出码 + 独立 reviewer 阻塞项」。写回目标是 `memory/symptom-routing.md` 与 `memory/invariants.md`（先填充其空模板），经 `.agent/inbox/` 人审合入。**必须显式声明**：这是类比迁移，不是可量化准确率的回测。
3. **`wiki-lint.mjs` → Python 扩展 `scripts/check-refs.py`**：不引入 Node；把 `evidence_sources` 的路径存在性 + 行号不越界、frontmatter 必填字段与枚举值检查用 Python 实现，复用 `check-refs.py` 已有的 `--all --json` 与退出码 0/1/2 契约 `[来源: 1-P/scripts/check-refs.py#L10-L15]`。**必须修复源仓三个缺陷**：校验 `#L` 行号范围、校验 `canonical-terms.json` 一致性、空目录不得直接 PASS。
4. **可选派生视图 → Python 单文件 HTML 生成器 + 哈希过期检查**：源仓 `generate-architecture.mjs` 的 `--check` 语义值得搬，但实现应改为 Python（与 `scripts/auto_demo_recorder.py` 同栈），输出哈希写进 HTML 注释，避免引入 `package.json` 与 ESM 工具链。

### 11.3 明确拒绝（不搬，并写明理由）

| 拒绝项 | 理由 |
|---|---|
| `W/skills/walk-forward-predict/SKILL.md` | 物理不存在，无法作为可执行模板；按 `skill-distill`「未验证的命令写进 skill」红线拒绝 `[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L45]` |
| 9 窗口 2015–2026 评分表与 87.3% 准确率 | 等级 3 自报、无权重定义、无独立复现；且本仓无时间序列真值表 |
| 2027 四条神经渲染预测 | 领域无关 + 等级 3 自报 |
| `bin/wiki-lint.mjs` 源码、`package.json`、`.obsidian/` | 本仓无 Node CLI、无 Obsidian vault；引入只为对齐而新增的运行时属于负资产 |
| `skills/wiki-visualize/adapters/graphify/` | 明确 placeholder，`enabled: false`，不调用外部 CLI、不发语义外发 `[来源: 2-W/skills/wiki-visualize/config.json#L25-L31]` |
| `reports/visual-report.html` 的终端凭据文本 | 与实际 lint 输出不符、卡片数过时、行号锚点全断；拒绝对任何「手工转录的 PASS 收据」做证据 |
| `synthesis.entities` 3~7 硬闸门与 `claim ≤35 字` | 本仓没有 MOC 图谱；且该长度约束在三份源文件中已经互相冲突（§4.3） |

### 11.4 后续 distill 步骤的 Skill 候选（三段式，未落地）

按 `skill-distill` 四道闸与「≤150 行、召回条件 description、结论→为什么(证据)→怎么防再犯、「不调的情况」」`[来源: 2-P/.claude/skills/skill-distill/SKILL.md#L31-L45]` 提出两个候选，供后续独立裁决：

1. **候选 A：`falsifiable-claim-gate`** — 召回条件：「写任何前瞻判断、预测、产品方向或结论卡时，在定稿前为每个主张补齐可量化证伪条件与铁人反方论据；不适用于纯代码改动与已冻结 spec 的实现」。结论：每条判断必须带 `失效条件 + 反方最强论据 + 采纳代价`。为什么：源仓 `bin/wiki-lint.mjs#L193-L200` 把两者设为硬门槛，本地 `P/docs/PROMPT_PRO_EXPERT_DISTILL.md:L43` 与 `P/docs/DECISIONS.md:L17-L19` 亦以「把假设写成完成 / C 降级为 A」为高发返工源。怎么防再犯：在 `check-refs.py` 增加字段检查 + 独立 reviewer 用 `GRADE=` 块逐条判定。
2. **候选 B：`deviation-writeback-loop`** — 召回条件：「10 分钟检查、独立评审或测试给出不满意/阻塞结论后，准备收工或汇报时，把踩空写回可复用记忆而不是只改当次产物」。结论：踩空必须落到 `memory/symptom-routing.md`（症状→文件）或 `memory/invariants.md`（规则+为什么+怎么检查），经 `.agent/inbox/` 人审合入。为什么：源仓 `AGENTS.md#L43-L49` 反脆弱闭环与本地 `P/memory/symptom-routing.md:L15-L21`「同 PR 加行、删过期行、不预填猜测」同构。怎么防再犯：把「本次踩空是否写回」列进 `WORKBENCH.md` 每轮收尾检查项；不调的情况：纯一次性进度记录、无复发机制的偶发环境故障。

---

## 12. 风险、盲区与可证伪假设

### 12.1 本档案自身的可证伪假设

| # | 假设 | 什么证据会推翻它 |
|---|---|---|
| H1 | 87.3% 是作者自报的等权算术平均，非独立验证的预测准确率 | 作者公开带时间戳的逐窗口盲测输入快照与第三方评分脚本，且独立于事后编辑的 Markdown |
| H2 | `W/skills/walk-forward-predict/SKILL.md` 在 HEAD `fc6573d` 不存在 | 在该 SHA 的 `git ls-tree -r HEAD` 中出现该路径 |
| H3 | `visual-report.html` 中的终端凭据与实际 `wiki-lint.mjs` 输出不符 | 实际运行输出包含 `[CHECK]` 5 行与 `6 实体正常`、`2 综合卡` |
| H4 | 所有结论卡的 `#L` 证据行号锚点均越界 | 任一 raw 文件的真实行数 ≥ 所引用行号上界（实测最大 79 行 vs 引用最大 `#L130`） |
| H5 | 把「年度回测 + 87.3%」直接套到 25 分钟番茄钟会犯范畴错误 | 本仓出现按时间切片、带不可篡改外部 Ground Truth 的客观准确率评估体系 |

### 12.2 源仓的六个可核验盲区（全部等级 1/2 取证）

1. **「AST」名不副实**：`parseFrontmatter()` 是正则 + 行扫描 `[来源: 1-W/bin/wiki-lint.mjs:L30-L65]`，无 AST 库；无法处理嵌套 YAML、多行字符串、带冒号的值内含引号等情形。
2. **行号反链完全失效**：`L212` 的 `split('#')[0]` 丢弃 `#L` 锚点，而 5 张结论卡引用的 7 处唯一 `#L` 锚点全部越界（raw 文件分别仅 18/20/54 行）。因此「证据行号物理反链」`[来源: 3-W/HANDOFF.md#L37]` 与「100% 物理回溯」`[来源: 1-W/reports/visual-report.html#L352]` 均为不实展示。
3. **展示层与实现层脱节**：`visual-report.html#L346-L355` 的手工终端凭据含不存在的 `[CHECK]` 行、过时的 `6 实体正常` / `2 综合卡`（实际 9/3），且徽章写「V1.1.0 Verified」`[L71]`；而 `package.json#L4` 版本为 `1.2.0`。
4. **规范三处自相矛盾**：`claim` 上限在 `schema.md#L95`（35 字）、`schema.json#L106`（50 字符）、`wiki-lint.mjs#L188`（60 字符 WARN）不一致；`canonical-terms.json` 与实体卡 `aliases` 有细微漂移；`schema.json` 未被 lint 加载。
5. **自称固化的技能缺席**：`skills/walk-forward-predict/SKILL.md` 被 4 处文档引用却不在仓库中；`reports/README.md#L9` 仍指向它。
6. **反脆弱闭环的降级面未落盘**：9 窗口自述多次「标记 contested」「否决假设」，但 5 张结论卡全为 `solid`、0 张 `contested/archived`；9 张实体卡中仅 1 张含「历史误区与失效案例」小节。

### 12.3 若把这套机制套到 25 分钟番茄钟会失败的地方

- **Ground Truth 不可得**：神经渲染有 SIGGRAPH/CVPR 的公开里程碑作为外部真值；番茄钟的「满意/不满意」是人类主观裁决，同一机制切片在不同日期可能得到相反判定，**无法计算稳定准确率**，强行计分会诱导谄媚或自欺。
- **样本量与时间尺度错配**：9 个年度窗口已属小样本；10 分钟一次检查一天可产生数十条裁决，若每条都写回 `memory/invariants.md`，会直接违反「Fewer and sharper beats complete. Fifteen bullets is already a lot」`[来源: 2-P/memory/invariants.md#L19-L20]`，把不变量文件变成噪声。
- **机器闸门保护对象不同**：`wiki-lint.mjs` 保护的是 Markdown 卡片之间的语义契约；`yh_tomato_clock` 的真实风险在 Tk 版本兼容性、非主线程 `root.after()`、`:memory:` 落盘成真实文件等运行态缺陷 `[来源: 2-P/docs/spec.md#L17-L23]`，这些必须由 `python3 -m unittest discover -s tests -v` 与真实截图验证，Markdown 层的 lint 无法替代。
- **「零未来窥探」无对应物**：计时器不存在需要阻断 $\ge T+1$ 年信息的预测任务；把它硬塞进 `TimerEngine` 只会增加无意义复杂度。

### 12.4 最终判断（等级 2/3 分层）

**可确证（等级 1）**：Yu Hang 的 `YuHang-OpenLLMWiki` 在契约设计上确实把「零谄媚、铁人辩护、只读领地、偏差写回、派生视图只读」写成了物理目录 + JSON Schema + Node 可执行闸门，且 `node bin/wiki-lint.mjs` 在当前 HEAD 退出 0；同时，源码取证推翻了「AST 静态分析」「行号物理反链 100%」「终端凭据」三项自述，并证实一个被四处引用的技能文件缺失。

**仅供参考（等级 3）**：87.3% 回测准确率、9 窗口命中判定、三大铁律与 2027 四大预测均为作者自报，未独立验证，本档案不将其作为工业事实采信。

**推断**：对 `yh_tomato_clock` 而言，真正值得继承的是**「把认识论写成可执行契约 + 派生视图不得成为第二事实源 + 踩空写回可复用记忆」**这三件事；而本地仓在机器闸门（R1/R1.1/R5、check-refs.py、独立评审）上已经比源仓更严密，因此迁移方向应是**用本地 Python 闸门补全源仓暴露出的行号/术语/空目录漏洞**，而非反向引入 Obsidian 与 Node 工具链。

---

> 本输出由 AI 辅助生成，仅用于信息整理与研究参考，不构成专业意见或决策依据。


