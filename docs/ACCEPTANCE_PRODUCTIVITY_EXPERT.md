# Acceptance Report — 番茄钟与效能软件专业知识（方向纠偏）

> 契约：`docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md`。领域档案：`docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md`。术语正本：`GLOSSARY.md`。证据附录：`docs/EXPERT_GLOSSARY.md`。别名表：`canonical-terms-expert.json`。
> 独立评审：fresh-context 对抗 reviewer（未写任何文件），下面结论原样摘录，随后逐条修复。

## 1. 独立评审结论（原文摘录）

```
## Verdict
GRADE=YELLOW
BLOCKERS: 3

## Blockers (concrete, file:line + evidence + required fix)
B1 [P1] Invented AST mechanism in the canonical definition. `GLOSSARY.md:49` states「输入框用 AST 与自然语言模糊推断」and `canonical-terms-expert.json:81` propagates alias `"AST 摄入解析"`. Actual `src/tomato_clock/intake_parser.py:1-71` is pure `re` + keyword heuristics (`import re` at :1); the dossier itself says「正则+关键词启发式，**不是 AST**」(`docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md:152`) and rejects「伪 AST」(`:344`). Fix: rewrite definition as regex/keyword heuristic and replace the alias.

B2 [P2] Broken local path in graded evidence appendix. `docs/EXPERT_GLOSSARY.md:20` cites `demo/tomato_clock_app.html`; only `docs/demo/tomato_clock_app.html` exists. `check-refs.py --json docs/EXPERT_GLOSSARY.md` returns `problems: []` (blind spot). Fix: prefix `docs/`.

B3 [P2] Unverifiable L2 citation and mismatched code evidence. `docs/EXPERT_GLOSSARY.md:19` cites "Leroy & Glomb 后续研究思路 [L2，仅作机制参照]" with no year/title/DOI, absent from its own anchor `docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md:115-117`, and lists `src/tomato_clock/board_engine.py` although `BoardItem` (`:23-31`) has no resume-cue field. Fix: supply full bibliographic data or remove/downgrade; point to `gui_app.py:862-887` / `briefing_engine.py:106-126`.
```

**非阻塞发现（也已修复）**：
- `docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md:18`：「`src/tomato_clock/*.py` 共 10 个模块」实为 9 个顶层模块（含 `fancy_themes/__init__.py` 共 10 个 .py）。
- `GLOSSARY.md:55`：「注入时钟节拍器」把 10 分钟 Agent 节拍与 `BriefingScheduler` 混写；两条链应分开。
- `docs/EXPERT_GLOSSARY.md` 与 `GLOSSARY.md` 中 `demo/tomato_clock_app.html` 断链由 `check-refs.py` 漏检（因 `demo/` 不在仓根），已人工修正为 `docs/demo/tomato_clock_app.html`。

## 2. Blocker 处置（3/3 已修复）

| ID | 处置 | 证据 |
|---|---|---|
| B1 | **Fixed** — `GLOSSARY.md`「模糊摄入解析」改为「正则与关键词启发式」，并显式标注「本仓实现不是 AST 解析」；`canonical-terms-expert.json` 别名 `"AST 摄入解析"` → `"正则关键词摄入解析"`。 | `src/tomato_clock/intake_parser.py:1` `import re`；验收 P5 `bad_tokens=False` |
| B2 | **Fixed** — `docs/EXPERT_GLOSSARY.md` 改为 `docs/demo/tomato_clock_app.html`。 | `ls docs/demo/tomato_clock_app.html` 存在；验收 P5 |
| B3 | **Fixed** — 删除无法核验的「Leroy & Glomb 后续研究思路」，改引已核验的 Leroy (2009) *OBHDP* 109(2):168–181 [L2]；代码证据改为 `src/tomato_clock/gui_app.py` 与 `src/tomato_clock/briefing_engine.py`，并注明 `BoardItem` 无恢复线索字段。 | `docs/EXPERT_GLOSSARY.md:19`；领域档案 §4.1、§9.3 |

## 3. 逐条自检（含故意失败对照）

```
{"id": "P1", "status": "pass", "detail": "领域档案 CJK=13884 (>=10000)", "evidence": "bytes=84234,lines=402"}
{"id": "P2", "status": "pass", "detail": "12 章主题锚定", "evidence": "count=12"}
{"id": "P3", "status": "pass", "detail": "三向术语对齐 18/18/18 且与基础 15 条无重名", "evidence": "glossary=18,appendix=18,json=18,base=15"}
{"id": "P4", "status": "pass", "detail": "唯一 id 与唯一别名", "evidence": "ids=18,aliases=54"}
{"id": "P5", "status": "pass", "detail": "零伪 AST 与零断链路径", "evidence": "bad_tokens=False"}
{"id": "P6a", "status": "pass", "detail": "技能四道闸结构 .claude/skills/dead-list-triage/SKILL.md", "evidence": "lines=52"}
{"id": "P6b", "status": "pass", "detail": "技能四道闸结构 .claude/skills/tomato-throughput-review/SKILL.md", "evidence": "lines=51"}
{"id": "P7", "status": "fail", "detail": "【故意失败对照】断言 CJK>=99999 必须 fail", "evidence": "actual=13884"}
SUMMARY 7 pass / 1 fail (P7 expected fail)
```

P7 是**负向对照**：证明验收脚本会对不成立的断言报 `fail`，而不是恒为 `pass`。

## 4. 最终机判（命令输出原文）

```
$ python3 scripts/check-refs.py --json docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md docs/POMODORO_PRODUCTIVITY_EXPERT_DOSSIER.md GLOSSARY.md docs/EXPERT_GLOSSARY.md docs/ACCEPTANCE_PRODUCTIVITY_EXPERT.md .claude/skills/dead-list-triage/SKILL.md .claude/skills/tomato-throughput-review/SKILL.md
{
  "checked": 7,
  "problems": []
}
REFCHECK_EXIT=0
$ python3 -m unittest discover -s tests
UNITTEST_EXIT=0
Ran 92 tests in 0.763s
OK
```

## 5. 范围与省略

- **未触碰**：`docs/VISION.md`、`docs/USER_DECISIONS.md`、`AGENTS.md`、`src/`、`tests/`、`scripts/`、git 历史；未 commit / push / PR。
- **跳过**：Web 界面本轮无新增/改动，Playwright 不适用（现有 Web 伴随端由既有 Phase-2 验收覆盖）。
- **保留的上轮产物（不删除，但已降级）**：`docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md`、`docs/ACCEPTANCE_EXPERT_DISTILL.md`、`.claude/skills/falsifiable-claim-gate/`、`.claude/skills/deviation-writeback-loop/` —— 其 16 条通用治理术语已从 `GLOSSARY.md` 移至 `docs/EXPERT_GLOSSARY.md` §2 方法学附录，不再冒充产品域知识。

> 本输出由 AI 辅助整理，仅用于本仓领域知识梳理；外部 L3 来源均标注「仅供参考」，产品效果与用户行为结论待真实使用数据检验。
