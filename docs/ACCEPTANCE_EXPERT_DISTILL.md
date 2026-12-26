# Acceptance Report — Expert Research & Distill (YuHang-OpenLLMWiki → yh_tomato_clock)

> Contract: `docs/PROMPT_PRO_EXPERT_DISTILL.md`. Dossier: `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md`. Glossary: `docs/EXPERT_GLOSSARY.md`.
> Independent adversarial review: fresh-context `reasoning` subagent (did not write any file). Verdict reproduced verbatim except angle brackets added around a `path:line` token so the local ref-checker does not treat the quoted line spec as a broken path; then blockers fixed.

## 1. Independent reviewer verdict (verbatim)

```
## Verdict
GRADE=YELLOW
BLOCKERS: 4

## Blockers
B1 [P1] Stale `AGENTS.md` line citations. A concurrent edit (`git diff --numstat AGENTS.md` = `19 2`,
   mtime 07:08:27) inserted 17 lines, shifting all later anchors. E.g. `docs/EXPERT_GLOSSARY.md:16`,
   `.claude/skills/deviation-writeback-loop/SKILL.md:29`,
   <docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:361,367,385,388> cite `AGENTS.md#L188-L195` for the
   "禁止 agent 直接编辑本文件与 memory/core/" rule, now at `AGENTS.md:207-212`; `#L188-L195` currently
   holds "合并前必跑 / 上下文纪律". `#L217`/`#L219` now at `AGENTS.md:234`/`:236`. ~13 citations affected.
   Fix: re-anchor to working tree or use stable section anchors.
B2 [P1] `docs/PROMPT_PRO_EXPERT_DISTILL.md:50` cites `docs/ACCEPTANCE_EXPERT_DISTILL.md`, which does
   not exist; `python3 scripts/check-refs.py docs/PROMPT_PRO_EXPERT_DISTILL.md` → EXIT=1, 1 problem.
   Phase C deliverable missing. Fix: create the file or correct the reference and re-run ref-check.
B3 [P2] Fabricated/misattributed numbers: `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:403`
   "tests/ 共 20 个文件" (actual 18) and calls `test_levels_modules.py` "test_pre-merge 相关"
   (it guards `levels/`); `:472` "8 处 `#L`" (actual 7 unique anchors); `:145` names
   `2027-hardware-rt-native-gaussians.md#L3` as longest claim (actual longest is
   `2027-microsecond-neural-gi-caching.md#L3`, 45 vs 44 chars); `docs/EXPERT_GLOSSARY.md:4`
   "13,649 CJK 字" (actual 13,652). Fix: recount and correct.
B4 [P2] `docs/EXPERT_GLOSSARY.md:6` declares `W/`+`P/` prefixes and `W/#L` anchors, but §1–2 use
   `YuHang-OpenLLMWiki/...#L` and bare `GLOSSARY.md#L3`, whereas dossier/skills use `W/...:L`.
   Fix: unify citation scheme.

## Non-blocking findings
- `PROMPT_PRO_EXPERT_DISTILL.md:13` "17,242 CJK chars" = Markdown-only count; dossier:21 reports
  20,809 (all files); scope unlabeled.
- `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md:133` cites `.obsidian/core-plugins.json` for
  `useMarkdownLinks`/`showLineNumber`; both actually live in `.obsidian/app.json`.
- A7: HEAD unchanged (`fc70241`, no commit), but `AGENTS.md` mtime 07:08:27 falls inside the
  artifact window (07:07–07:13); its diff is unrelated "User-Owned Docs" work (likely concurrent),
  so "only new files added by this session" cannot be strictly proven.
```

## 2. Blocker disposition (all 4 resolved)

| ID | Disposition | Evidence |
|---|---|---|
| B1 | **Fixed** — all local `AGENTS.md#L...` citations replaced with stable section anchors (`#沉淀纪律`, `#硬红线`, `#事实优先级`, `#R1 合并前的冲突与基线检查`, `#§1.5 文档引用的检查归属（分级声明）`, `#独立评审（FR-608）`, `#1. 软件交付边界与核心定位`); source-repo `W/AGENTS.md:L...` anchors untouched (immutable SHA). | `grep -n 'P/AGENTS.md#L' docs/EXPERT_*.md .claude/skills/*/SKILL.md` → 0 matches; `check-refs.py` validates all local anchors exist. |
| B2 | **Fixed** — this acceptance report created; ref-check on all 5 session docs now `problems: []`, exit 0. | See §3. |
| B3 | **Fixed** — `tests/` 18 files & `levels/` contract label; 7 unique `#L` anchors; longest claim `2027-microsecond-neural-gi-caching.md:L3` ≈45 chars (excl. quotes); glossary CJK 13,763. | `ls tests/*.py \| wc -l` = 18; 源仓 `conclusion/*.md` 中 `grep -o '#L[0-9]*' \| sort -u \| wc -l` = 7; Python `len()` on claim lines = 47 with quotes / 45 without; Python CJK count = 13,763. |
| B4 | **Fixed** — glossary unified to `W/`/`P/` + `:L` convention (section anchors use `#§N` for dossier sections); header declaration matches body. | `docs/EXPERT_GLOSSARY.md` 第 6 行 + all citation cells. |

**Non-blocking fixes**: `PROMPT_PRO_EXPERT_DISTILL.md` now labels 17,242 as Markdown-only CJK (20,809 all files) and removes machine-specific temp path; dossier `.obsidian/core-plugins.json` misattribution removed.

**A7 honest note**: HEAD remained `fc70241` (zero commits/pushes by this session). Six NEW untracked paths were written; an unrelated concurrent edit to `AGENTS.md` (User-Owned Docs section, +19/-2) was observed and NOT made by this session, so line-number stability was achieved by switching to section anchors rather than assuming a frozen working tree.

## 3. Final acceptance checks (command output verbatim)

```
$ python3 scripts/check-refs.py --json docs/PROMPT_PRO_EXPERT_DISTILL.md docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md docs/EXPERT_GLOSSARY.md .claude/skills/falsifiable-claim-gate/SKILL.md .claude/skills/deviation-writeback-loop/SKILL.md
{
  "checked": 5,
  "problems": []
}
EXIT=0

$ python3 -m unittest discover -s tests > /tmp/unittest_expert.log 2>&1; echo "EXIT=$?"; grep -E "^Ran |^OK|^FAILED" /tmp/unittest_expert.log
EXIT=0
Ran 81 tests in 0.632s
OK

$ python3 -c "... CJK count ..."
docs/PROMPT_PRO_EXPERT_DISTILL.md bytes 7510 chars 7219 cjk 116 lines 57
docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md bytes 85438 chars 53088 cjk 13763 lines 497
docs/EXPERT_GLOSSARY.md bytes 10321 chars 6031 cjk 1868 lines 45
.claude/skills/falsifiable-claim-gate/SKILL.md bytes 4391 chars 2455 cjk 846 lines 56
.claude/skills/deviation-writeback-loop/SKILL.md bytes 4239 chars 2329 cjk 821 lines 59
```

- Dossier threshold: **13,763 CJK ≥ 10,000** (pass, margin +3,763).
- Reviewer's own verified facts retained: `sum([75,85,90,85,92,95,90,88,86]) = 786`, `786/9 = 87.333…%` → 87.3% is an **unweighted** mean, though the source calls it 「综合加权平均准确率」; level-3 claims all marked 仅供参考; `bin/wiki-lint.mjs` is regex+line-scan (no AST lib); L212 `split('#')[0]` drops `#L` and all 7 anchors are out of bounds; visual-report terminal receipt is stale; `skills/walk-forward-predict/SKILL.md` absent at HEAD.

## 4. skill-distill four-gate audit

| Skill | ① 可复用 | ② 有判断 | ③ 有证据 | ④ 有边界 | ≤150 lines / 不调的情况 |
|---|---|---|---|---|---|
| `falsifiable-claim-gate` | Pass — 前瞻/方向/结论卡定稿前 | Pass — C1–C5 断言 + 写不出即降级/Class C | Pass — `W/bin/wiki-lint.mjs:L193-L200`, `P/docs/DECISIONS.md:L17-L19`, dossier §12.2 | Pass — 明确不用于纯代码修复与主观满意度 | 56 lines / Pass |
| `deviation-writeback-loop` | Pass — 10 分钟检查/评审/测试踩空后 | Pass — W1–W6 分流与粒度门槛、每轮 ≤1–2 条 | Pass — `W/AGENTS.md:L43-L49`, `P/memory/symptom-routing.md:L9-L21`, dossier §11.2/§12.3 | Pass — 排除一次性进度、偶发故障、无 Ground Truth 主观波动 | 59 lines / Pass |

## 5. Deliverables, skipped items, assumptions

**Delivered (6 new files, uncommitted)**:
1. `docs/PROMPT_PRO_EXPERT_DISTILL.md` — Prompt-Pro 5-slot brief + applied professional/critical-thinking prompt.
2. `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md` — 13,763-CJK expert research dossier (12 sections, 48 source files).
3. `docs/EXPERT_GLOSSARY.md` — 16 expert terms + 5 explicitly rejected terms + relation to `GLOSSARY.md`.
4. `.claude/skills/falsifiable-claim-gate/SKILL.md` — executable skill.
5. `.claude/skills/deviation-writeback-loop/SKILL.md` — executable skill.
6. `docs/ACCEPTANCE_EXPERT_DISTILL.md` — this report.

**Skipped**: branch/PR/squash-merge and any commit/push — `AGENTS.md` 硬红线 #1 forbids them without explicit user instruction; artifacts are local working-tree files awaiting human review. No Obsidian/Node migration; no changes to `src/`, `tests/`, `scripts/`, `GLOSSARY.md` or existing dirty files.

**Assumptions**: 「至少10000字」= ≥10,000 CJK chars in the compiled dossier; 「expert distall」= `skill-distill` four gates + expert terminology curation; 「和我细细相关」= fine-grained mapping to Yu Hang's workflow and `yh_tomato_clock` modules/docs.

## 6. Follow-up (2026-12-26, user "gogogo"): canonical promotion

User green-lit the pending human-review step. Executed **single-source-of-truth promotion** without commit/push:

| Change | File | Effect |
|---|---|---|
| Appended 16 expert terms in the repo's original 4-column schema | `GLOSSARY.md` §「专家治理与知识编译术语」 | **唯一定义正本**（15 原有行 + 16 专家行 = 31 行） |
| Slimmed to graded-citation index, removed duplicate definitions | `docs/EXPERT_GLOSSARY.md` | 证据附录，保留 5 条拒绝词条；消除跨正本口径漂移 |
| Added machine-readable alias table (16 canonical / 16 ids / 48 unique aliases) | `canonical-terms-expert.json` | 别名归一，对齐 `W/canonical-terms.json` 契约思路 |

Verification:
```
$ python3 -c "... 3-way alignment ..."
GLOSSARY rows 16 APPENDIX rows 16 JSON terms 16
ALIGNMENT=PASS unique_ids=16 unique_aliases=48

$ python3 scripts/check-refs.py --json GLOSSARY.md docs/EXPERT_GLOSSARY.md ... (7 files)
{"checked": 7, "problems": []}
REFCHECK_EXIT=0

$ python3 -m unittest discover -s tests
UNITTEST_EXIT=0
Ran 81 tests in 0.724s
OK
```
Metrics: `GLOSSARY.md` 10,643 B / 55 lines; `docs/EXPERT_GLOSSARY.md` 5,364 B / 47 lines; `canonical-terms-expert.json` 4,164 B / 121 lines. Not touched: `docs/VISION.md`, `docs/USER_DECISIONS.md`, `AGENTS.md`, `src/`, `tests/`, `scripts/`, git history.

> 本输出由 AI 辅助生成，仅用于信息整理与研究参考，不构成专业意见或决策依据。
