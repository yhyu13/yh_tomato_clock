# AGENTS.md — yh_tomato_clock（业务仓）

本仓是 **Agent Tomato Clock** 业务仓：macOS 桌面番茄钟应用（Tkinter），含四级吞吐看板、Edge-TTS 语音简报、透光/胶囊窗口与灵感轮播。
本仓是**多 agent 并行协作**的业务仓，也是 Home 仓 `yh_tomato_clock_home`（https://github.com/yhyu13/yh_tomato_clock_home）路由下的一个独立 Git 业务仓；业务代码、测试与发布留在本仓，不在 Home 仓写业务代码。

## 与 Home 仓的边界

- **从 Home 仓启动**：跨仓任务、需要产品方向/优先级裁决、或不确定该改哪个仓时，先到 Home 仓 `yh_tomato_clock_home` 读其入口文件并通过路由校验后再进入本仓。
- **直接在本仓启动**：入口明确、只改本仓代码/测试的小任务，直接读本文档与下表即可，不强制绕 Home。
- **共享规则单一来源**：Home 仓管共享约定、仓库路由、候选经验审批、交接回退与对齐页；本仓管本仓专属测试/领域约束与 Git 合并闸门，两边不互相整份复制。

## 事实优先级与决策权限

文档冲突时：**当前代码与配置 > 本文件 > 已评审合入的 issue / PR > docs/ 下旧长文**。产品规格参考 `specs/` 与已确认 issue；未合入的草稿与备份分支文档不构成授权。

- **需求与产品方向真源**：带分诊标签的 **GitHub Issues**（`needs-triage` / `needs-info` / `ready-for-agent` / `ready-for-human` / `wontfix`）。没有 issue 编号/链接的功能任务视为不存在。
- **决策分级以 `docs/DECISIONS.md` 为准**：
  - Class **A**（仓内事实可判）：查代码/测试后决定，PR 中给出文件与行号依据。
  - Class **B**（缺仓外事实）：只问一轮最小问题集并停下，等答案后再动，沉默不等于批准。
  - Class **C**（产品/体验方向、阈值、优先级、范围边界）：agent 只给 2–3 个带代价的选项与推荐，**不得替用户拍板**，把选项写进 GitHub issue 并打 `ready-for-human` 标签交人类裁决。
  - **禁止把笼统授权扩大成方向代拍**：用户说「不用问我」「直接做完」「直到 100%」等，只豁免执行层确认，不把 Class C 变成 Class A；不得据此自封产品决策、不得把自定阈值/指标写进代码后宣称「愿景 100%」。用户要写下的愿景/决定，原文照录并标明来源 issue/评论，不由 agent 补写或改写。

## Read first

| 文件 | 内容 |
|---|---|
| [docs/GIT_WORKFLOW.md](docs/GIT_WORKFLOW.md) | issue → 切片 → worktree → PR → 独立评审 → 评级 → 合并 全流程与命令 |
| [docs/REVIEW.md](docs/REVIEW.md) | reviewer 检查清单、APPROVED 评论格式、绿黄红分级与授权 |
| [docs/TESTING.md](docs/TESTING.md) | 验证分级（L1 静态 / L2 行为 / L3 构建 / L4 真实环境） |
| [.agent-gate.conf](.agent-gate.conf) | 治理面路径、默认 issue、分支与工作树前缀 |

## 硬红线

1. **不经用户明确指令不 commit / push**；禁止直推 main，禁止 force-push main，禁止 `git stash`（跨 worktree 串扰）。
2. **先有 issue 号，再开分支**；一个 issue = 一个切片 = 一个 worktree = 一个分支 = 一个 PR。
3. **PR 写 `Refs: #N`，禁止 `Closes/Fixes/Resolves`**；issue 只由用户关。合并不等于完成。
4. **证据先于宣布完成**：完成必须有命令输出证明（退出码 / 测试摘要 / 文件清单），否则明确说未验证。禁止用「写了文件」替代「跑通验证」。
5. **不在 main 上直接改**；动手前 `git branch --show-current` 确认，不对就停下来。
6. **禁止入库**：密钥、用户数据、构建产物、机器特定绝对路径、`.workbuddy/`、`.scratch/`、日志与转储。
7. **一个文件一个写者**；并行 agent 按 issue 切片表的独占登记切分，越界由 `ownership-check` 拦。

## R1 合并前的冲突与基线检查

任何 PR 合并进主线前（脚本、网页界面、人工代执行都算），按顺序完成 4 步，缺一不可：

```bash
bash scripts/pre-merge-check.sh origin/<pr-branch> main
```

1. **主线脏检查**：`git -C <main-worktree> status --porcelain`，staged / unstaged / untracked 三类分别计数。脏文件 ≥ 1 个即判 `BLOCKED`。
2. **非破坏性冲突试算**：`git merge-tree --write-tree --messages <base> <pr-branch>`。
3. **基线包含检查**：`git merge-base --is-ancestor <base> <pr-branch>`。
4. **本地与远端同步检查**：`git fetch` 后比对本地 main 与 origin/main。

四项全过、冲突 0 处、脏文件 0 个 → `SAFE_TO_MERGE`；任一不满足 → `BLOCKED` 并停止合并。

### R1.1 结论的时效性与真实性

`SAFE_TO_MERGE` 是**某一时刻的快照**：必须贴脚本原文并带 `CHECK_TIMESTAMP` 与 `MAIN_HEAD`；**TTL = 10 分钟**；主线新提交、工作树变脏、PR 新 push、远端 main 更新均使其立即失效，须重跑。禁止把 `BLOCKED` 改写成 `SAFE_TO_MERGE`。

### R1.2 明确禁止的动作

`--no-verify`；`git checkout --`；`git restore .`；`git reset --hard`；`git stash`；`git clean`；强推（`--force` / `--force-with-lease`）；先合再补检查；丢弃或回滚任何未提交改动。处理旧工作现场一律先建备份分支推送远端（如 `backup/pre-home-20261226`），再切干净基线。

## R2 默认分支与停止条件

开始写任何文件之前，MUST 执行 `git branch --show-current` 与 `git rev-parse --show-toplevel`。
当前 checkout 不是默认分支、且 user 本次请求没有明确指出 branch 或 worktree 时，停止写操作并向 user 说明，不自行切分支硬写。

## R3 Issue 纪律

**关闭 issue**：MUST NOT 自行关闭，除非 user 在当前对话中明确给出关闭许可。PR 使用 `Refs: #N`。

**进度更新**：以下 5 类事件每触发 1 类，至少发 1 条 issue 进度评论：1) 开工（切片拆分、worktree 与分支）；2) 每完成 1 个可验证切片；3) 遇到阻塞；4) 提交 PR；5) 测试结论（失败数 > 0 不得报完成）。

## R4 单 issue 多切片 多 worktree

1 个 issue = 1 个目标，可拆多个独立可交付切片；每切片 = 1 次 `git worktree add` + 1 个 `feat/<slice>` 分支 + 1 个 PR。
**文件所有权登记**（机读格式，逐字照写）：

```
- `<slice>` → `<独占目录或文件1>`、`<独占目录2>`
```

切片分支名 `feat/<slice>` 中的 `<slice>` 必须与 issue 切片表左列一致；改动文件必须全部落在登记目录内，否则 CI `ownership-check` 退出非 0。用 `scripts/new-slice.sh` 建切片 worktree。

## R5 合并分级与授权

合并前除 R1 外还要完成评级（`scripts/pr-grade.sh`）：

| 等级 | 判定 | 批准主体 | merge 执行 |
|---|---|---|---|
| 绿 GREEN | 机判 8 项全过且独立 reviewer 无异议 | reviewer subagent 即可 | 满足分支保护后可合并 |
| 黄 YELLOW | 命中任一黄级条目 | user（人） | user 批准后在 PR 留批准引用再合并 |
| 红 RED | 命中任一红级条目 | admin 账号 | **仅 admin 执行；agent 禁止执行合并** |

- **黄级**：触碰共享正本但已登记为本切片独占；reviewer 非阻塞意见；需人工目验验收命令；新类型改动未被机判覆盖。
- **红级**：修改治理面文件未授权（`.agent-gate.conf` 的 `GOV_PATHS_RE` 内，含 `AGENTS.md`、`.github/`、`scripts/pre-merge-check.sh` 等）；文件所有权越界 ≥ 1；强推 / `--no-verify` / 篡改检查记录；diff 命中密钥；删除或重命名既有正本；reviewer 判定安全或正确性风险。
- 硬约束：R5 不豁免 R1~R4；等级只升不降；评级后新 push 评级失效。双账号 reviewer 凭据未配置前，不得伪造非作者 approval；不具备 reviewer token 时在 PR 中如实声明「非作者 review 未配置」。

## §1.5 文档引用的检查归属

- **可达性（机器必查）**：`scripts/check-refs.py`（支持全仓与 `--pr` 模式）。退出码非 0 即失败。
- **内容相符 / 跨正本口径**：由独立 reviewer 兜底，机判读不出语义。
- `.refcheck-ignore` 只登记外部仓路径与已批准待产出物料，不得用来掩盖真实漂移。

## 独立评审（FR-608）

- reviewer 必须是**独立上下文**的 subagent（fresh context），不复用实现者会话；**验证者不得是实现者**，实现者不得给自己的 PR 出评级。
- 给 reviewer **可检查的标准**（具体 AC 与复跑命令），不给「好不好」。reviewer 只读，不改文件。
- 每轮只修阻塞项；reviewer 产出 `GRADE=` 块写进 PR 评论。

## 验证基线（真实命令）

- 局部变更：`python3 -m unittest discover -s tests`（基线 43 项全过；缺包时先 `python3 -m pip install edge-tts`）
- 跨模块或交付前：`python3 scripts/check-refs.py` + `bash scripts/pr-grade.sh --selftest`
- 主流程变更（桌面 GUI）：macOS 本机运行 `./start.sh` 或 `python3 run.py` 做真实窗口目验，截图放 `.workbuddy/` 下（gitignored），在 PR 写明「L4 已目验 / 未目验」。
- **合并前必跑**：`bash scripts/pre-merge-check.sh origin/<pr-branch> main`（R1），完整输出贴进 PR 正文第 5 小节。

## 上下文纪律

- 不整读未变的文件；重读用 offset/limit。测试全量输出写 `.workbuddy/` 下日志，只看 tail（≤40 行）+ 立即捕获退出码。
- 先 `git diff --stat`，只展开在审文件的全量 diff；输出预计 >200 行写临时文件再按需读片段。

## 项目特定约束

- 核心定位：一键在完整看板与置顶极简悬浮胶囊之间切换；四级吞吐看板（日/周/月/阻塞）承载「吃掉死清单」；模糊输入分类入库前必须经人类弹窗二次确认；语音优先 `edge-tts` 高清普通话，异常降级系统本地语音。
- 代码主包在 `src/` 下的 `tomato_clock` 包内；入口为根目录 `run.py` 与 `start.sh`。测试在 `tests/`，GUI 测试会真实实例化 `tk.Tk()`，无显示环境须用 macOS 窗口会话或 `xvfb-run`。
- 语音实现位于 `src/tomato_clock/voice_service.py`；本地看板数据写入 `.scratch/` 目录，禁止把用户数据文件提交入库。
- 领域词汇以 [GLOSSARY.md](GLOSSARY.md) 为准；提示词模板见 [WORKBENCH.md](WORKBENCH.md)；与既有架构决策冲突时在 PR 中显式写出冲突与理由。

## 沉淀纪律

- **禁止 agent 未经人类确认直接改写本文件或共享规则**；学到的坑、约定、事实先写候选经验或 `.agent/` 下的收件箱文件，由人审阅后合入。
- 记忆层与沉淀出口见 [memory/README.md](memory/README.md)：症状路由写 [memory/symptom-routing.md](memory/symptom-routing.md)，核心不变量写 [memory/invariants.md](memory/invariants.md)。候选经验只能标 candidate，批准由人完成。

## 语言

代码、注释、commit message 用英文；文档保持本仓既有中文风格一致；commit 标题严格使用 `type(scope): subject`（≤72 字符）+ 正文 `Refs: #N`；与用户交流用中文。
