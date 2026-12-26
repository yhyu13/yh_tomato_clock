# Prompt-Pro: Expert Research & Distill Brief

> Status: applied contract for this session. Raw request → 5-slot executable brief → professional/critical-thinking execution prompt.
> Source skill: `.claude/skills/prompt-pro/SKILL.md`; distill discipline: `.claude/skills/skill-distill/SKILL.md`; evidence discipline: `.claude/skills/truth-seeking-research/SKILL.md`.

## 1. Grounding (read before writing the brief)

| Fact | Evidence |
|---|---|
| Project is on `main` with 13 modified + 17 untracked files | `git status --porcelain` |
| Baseline gate: `python3 -m unittest discover -s tests -v` must pass | `MEMORY.md` / project discipline |
| "yuhang open llm wiki template doc repo" = `yhyu13/YuHang-OpenLLMWiki` | `YuHang_AI_Repo_Vault/catalog/yuhang-openllmwiki.md`, `repos.json` |
| Authoritative source `yhyu13/YuHang-OpenLLMWiki` cloned read-only to a temp dir (HEAD `fc6573db58223ba2b0b21ad4f4b2bf069b313b18`, 181,850 bytes, 48 files, 34 MD, 17,242 Markdown-only CJK chars / 20,809 across all files) | `git clone --depth 1`, `wc -c`, Python char count |
| Existing local skills: `prompt-pro`, `skill-distill`, `truth-seeking-research`, `hackathon-pitch-pipeline` | `.claude/skills/` |
| "expert distill" maps to `skill-distill` + expert terminology extraction | `.claude/skills/skill-distill/SKILL.md` |
| Existing glossary owns canonical terms | `GLOSSARY.md` |
| No commit/push allowed without explicit instruction; no PR merge | `AGENTS.md` 硬红线 #1, R1–R5 |

## 2. Raw intents extracted (no intent lost)

| # | Raw instruction | Mapped handling |
|---|---|---|
| 1 | 开一个 subagent | Spawn `Agent` research subagent with self-contained task + paths + acceptance |
| 2 | 搜索至少 10000 字 | Mine authoritative repo corpus → produce ≥10,000 CJK chars dossier, measured by script |
| 3 | yuhang open llm wiki template doc repo | `yhyu13/YuHang-OpenLLMWiki` full corpus (README/AGENTS/design/schema/canonical-terms/raw/entity/synthesis/conclusion/skills/bin/reports) |
| 4 | 专家资料整理起来 | Structured expert dossier with graded citations to exact file paths, not paraphrased fluff |
| 5 | 和我细细相关 | Map every expert concept to Yu Hang's own workflow and this repo (`yh_tomato_clock`) — concrete reuse points, not generic summary |
| 6 | 用 expert distill 整理成这个 repo 会用到的 expert 术语和 skill | Four-gate skill-distill → `GLOSSARY.md` expert addendum + ≥1 executable `.claude/skills/<name>/SKILL.md` grounded in evidence |
| 7 | use prompt-pro to refactor this prompt | This document (5 slots + audit item) |
| 8 | then apply revised professional and critic thinking prompt | Execute the revised brief below + independent adversarial reviewer subagent on the outputs |
| 9 | use any skill | Explicitly load/apply `prompt-pro`, `skill-distill`, `truth-seeking-research` |

## 3. Five-slot executable brief (the applied version)

| Slot | Content |
|---|---|
| **目标** | Compile a ≥10,000-CJK-char expert dossier from `yhyu13/YuHang-OpenLLMWiki`, map it tightly to Yu Hang / `yh_tomato_clock`, then distill reusable expert terminology and executable skills into this repo. |
| **验收** | (a) Dossier ≥10,000 CJK chars (script-measured, source files cited); (b) ≥12 expert terms with definition/boundary/anti-pattern + source citation; (c) ≥1 new skill passing all 4 distill gates, ≤150 lines, with 结论→为什么(证据)→怎么防再犯; (d) ≥1 adversarial review round with blockers fixed or explicitly rejected; (e) `python3 -m unittest discover -s tests -v` passes; (f) ref-check / link check on newly written docs passes; (g) zero commit/push. |
| **范围** | **动**：new files under `docs/` (brief, dossier, acceptance report), appended/added expert glossary addendum, new `.claude/skills/` entries. **不动**：any existing modified/untracked tracked file, `AGENTS.md`, `.agent-gate.conf`, `scripts/`, `src/`, `tests/`, git history. |
| **约束** | No commit/push/PR/merge. Never two agents writing the same file. Use `/tmp/YuHang-OpenLLMWiki` as read-only authoritative corpus; cite exact `path:section`. Grade sources per `truth-seeking-research` (repo self-description = level 3, "仅供参考"; code/schema = level 1–2 verifiable fact). No fabricated numbers/links. Distill skill only if it passes 4 gates (可复用/有判断/有证据/有边界). |
| **输出** | Local files in this repo + `present_files` for the dossier, glossary addendum, and skill; final reply summarizes key findings and verification numbers. |

**审计项（该说的没说）**: The source repo is the author's own public template and its 87.3% backtest accuracy is a self-reported claim (level 3, 仅供参考), not independently verified truth; the dossier MUST state this explicitly and MUST NOT present backtest hits as established industrial fact. Also, `yh_tomato_clock` has no Obsidian vault, no Node CLI, and no time-series ground-truth table — so the dossier must separate "directly adoptable" from "requires new infrastructure" rather than implying drop-in reuse.

## 4. Revised professional & critical-thinking execution prompt

> You are an expert researcher and distillation engineer for `yh_tomato_clock`.
> **Phase R (research subagent, fresh context)**: read `/tmp/YuHang-OpenLLMWiki` completely (README, AGENTS.md, agent.md, design.md, schema.md/schema.json, canonical-terms.json, HANDOFF.md, all `raw/`, `entity/`, `synthesis/`, `conclusion/`, `skills/`, `bin/wiki-lint.mjs`, `reports/`). Produce `docs/EXPERT_DOSSIER_YUHANG_OPENLLMWIKI.md` with ≥10,000 CJK chars: (1) canonical term system, (2) knowledge compilation DAG, (3) walk-forward backtesting + Popperian falsification protocol, (4) AST wiki-lint contract, (5) skill architecture, (6) cross-reference to Yu Hang's personal operating patterns, (7) concrete mapping onto `yh_tomato_clock` modules/docs/workflows with adoption cost and boundaries. Cite exact repo paths for every factual claim; mark self-reported claims as level 3 / 仅供参考; never fabricate.
> **Phase D (distill, main)**: run `skill-distill` four gates on the dossier. Add expert terms to `docs/EXPERT_GLOSSARY.md` (compatible with `GLOSSARY.md` schema, no overwrite of existing rows) and create ≥1 executable `.claude/skills/<kebab-case>/SKILL.md` (≤150 lines, recall-condition description, 三段式, explicit "不调的情况").
> **Phase C (critical review, independent subagent, different model)**: attack the dossier and distilled artifacts for factual drift, over-claiming, missing boundaries, non-reusable or evidence-free skills, and false "closely related" mapping; require ≥1 concrete blocker and a parseable verdict. Fix blockers or explicitly reject with reasons; write `docs/ACCEPTANCE_EXPERT_DISTILL.md`.
> **Hard constraints**: never commit/push; never write another agent's file; run full unittest gate before declaring done.

## 5. Assumptions & skipped slots

- **Assumptions**: "和我细细相关" interpreted as Yu Hang (repo owner) + `yh_tomato_clock` concrete workflow, not generic LLM wiki theory. "expert distall" interpreted as `skill-distill` + expert terminology curation. "至少10000字" interpreted as ≥10,000 CJK characters in the compiled dossier (target ≥12,000 for margin).
- **Skipped**: branch / PR / squash-merge path from `skill-distill` §四 — intentionally skipped because `AGENTS.md` 硬红线 #1 forbids commit/push without explicit user instruction; artifacts are delivered as uncommitted local files.
