---
name: deviation-writeback-loop
description: >
  触发：10 分钟检查、独立评审或测试给出「不满意 / 阻塞 / 失败」结论后，准备收工或汇报时，
  把踩空原因写回可复用记忆层，而不是只修当次产物。
  不适用于：一次性进度记录、无复发机制的偶发环境故障、尚未经人审的猜测。
source: distilled from YuHang-OpenLLMWiki (fc6573db) via docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md
version: 1.0.0
---

# deviation-writeback-loop · 踩空写回闭环

## 结论

每次真实踩空（测试失败、用户不满意、独立 reviewer 阻塞项）必须走完四步：

`事实切片 → 盲测推论 → Ground Truth 对照 → 偏差写回`

写回目标只有两处，且须经人审合入：

- **症状路由**：`memory/symptom-routing.md` —— 用用户自己的话记「症状 → 打开哪些文件」；
- **核心不变量**：`memory/invariants.md` —— 记「规则 + 为什么 + 怎么检查」。

不确定或单次偶发 → 进 `.agent/inbox/<date>-<short>.md` 待审，禁止预填猜测进正本。

## 为什么（带证据）

- 源仓 `W/AGENTS.md:L43-L49` 规定回测 Miss 必须强制写回实体卡「历史误区」与规则层，形成「错误反哺系统」的反脆弱闭环 `[来源: 2-W/AGENTS.md:L43-L49]`；但源仓自身降级：5 张结论卡全为 `solid`、0 张 `contested/archived`，9 张实体卡仅 1 张含失效案例小节 `[来源: 1-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§12.2]`。这说明**只写口号不落盘**是这套机制最常见的失败方式。
- 本仓已有同构且更强的落盘点：`P/memory/symptom-routing.md:L9-L21`「同 PR 加行、3–5 个文件、删过期行、Never pre-fill guesses」，以及 `P/AGENTS.md#沉淀纪律` 禁止 agent 直接编辑 `AGENTS.md` 与 memory/core 保留区、改走 `.agent/inbox/` `[来源: 2-P/memory/symptom-routing.md:L9-L21]`。
- 本仓的 Ground Truth 是**人类裁决 + 单元测试退出码 + 独立 reviewer 阻塞项**，时间窗从「年」缩到「10 分钟」，不是年度技术真值 `[来源: 2-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§11.2]`。

## 怎么防再犯（可断言的那一步）

收工前逐条核对：

| 检查 | 断言 | 失败动作 |
|---|---|---|
| W1 事实 | 踩空有可指回的证据：命令输出 / 退出码 / 用户原话 / reviewer 阻塞编号 | 无证据 → 标注「未验证」，不写回 |
| W2 分流 | 可复现且指向具体文件 → 写 symptom-routing；可抽象成规则且可检查 → 写 invariants；只有线索 → `.agent/inbox/` | 三处都不落 → 本次踩空等于白踩 |
| W3 粒度 | 症状行 1 行、文件 3–5 个、按用户原话；不变量带「怎么检查」 | 超范围 → 拆条或降级为 inbox |
| W4 卫生 | 删掉指向已删除代码的过期行；不预填猜测 | 违反 → 回滚本次新增行 |
| W5 人审 | 未获得明确指令前，不直接编辑 `AGENTS.md`、`.agent-gate.conf`、memory/core 保留区 | 涉及治理面 → 只写 inbox 并提请人审 |
| W6 不淹没 | 每轮最多写回 1–2 条；写不出可复用机制就明确写「本次不写回」及理由 | 防止把不变量文件变成噪声 |

验收命令（只用已验证命令）：`python3 -m unittest discover -s tests -v`；新增文档再跑 `python3 scripts/check-refs.py --json <目标文件>`。

## 不调的情况

- 纯一次性进度记录（写 `WORKBENCH.md`，不是记忆层）。
- 无复发机制的偶发环境故障（如单次网络抖动已由 `voice_service.py` 降级处理）。
- 主观满意度波动：同一机制切片在不同日期得到相反裁决，**不得**量化成准确率或抽象成不变量 `[来源: 2-P/docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md#§12.3]`。
- 没有真实 Ground Truth 时禁止「为写回而写回」——那会制造伪知识。

## 反模式（明确禁止迁移）

- 不复制源仓 `ALLOW_RAW_REORGANIZE` 环境变量后门：本仓以「用户明确指令」为唯一开关。
- 不复制「回测命中即自动维持 solid」的自动升级逻辑。
- 不把 10 分钟一次的检查逐条写进 `memory/invariants.md`；本仓不变量文件强调「Fewer and sharper」。
