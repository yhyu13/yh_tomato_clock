# Prompt-Pro: Refactored session prompt

The user's raw request was a long, high-entropy, multi-intent prompt. Applying Prompt-Pro means converting it into a contract an agent swarm can execute deterministically: **one canonical spec, unique task IDs, explicit owners, disjoint file ownership, verifiable acceptance criteria, and a definition of done.**

## 1. Raw intents extracted (no intent lost)

| # | Raw instruction | Mapped to |
|---|---|---|
| 1 | "speckit swarm it, even zerg it" | `docs/spec.md` §2 — 3 agents in wave 1, 3 reviewers in waves 2/3 |
| 2 | "更新spec如果必要，新建spec如果必要" | Created canonical `docs/spec.md`; seed `.scratch/tomato-clock/spec.md` retained as history |
| 3 | "read previous handoff manuals" | Read `HANDOFF.md`, `TECHNICAL_MANUAL.md`, `USER_MANUAL.md` before authoring |
| 4 | "自我验收，用所有可能方法，测试，playwright，截图等等" | S5 acceptance: unittest + real `screencapture` + multimodal `ViewImage` + link check |
| 5 | "自我review一遍当前spec" | Manager self-review §6 ledger + council review |
| 6 | "当前会话spec impl所有" | S1/S2/S3 implementation |
| 7 | "满足所有task了吗？没完成的列出来" | Final answer §"未完成 tasks" |
| 8 | "还有没有进入review的task吗" | Final answer §"待 review tasks" |
| 9 | "多用subagent并行加速" | Parallel Agent calls with strict ownership |
| 10 | "当前会话spec要解决什么问题，plan，task，完成度几成几，上一次几成几，状态表格" | `docs/spec.md` §1/§2/§3/§6 |
| 11 | "spec依赖关系图mermaid" | `docs/spec.md` §4 mermaid graph + inline visual |
| 12 | "建议多少个session，先开哪几个并行，第二步，第三步... agent manager指挥" | `docs/spec.md` §5 gantt + manager dispatch |
| 13 | "chart展示推进计划并推进" | Gantt mermaid + visual chart widget |
| 14 | "3 council 独立agent review 不同模型 至少两轮" | S4-R1 + S4-R2 with different `model` params |
| 15 | "有进展就dump to doc" | Every wave writes a durable doc |
| 16 | "3 council reviewer adversarial critic against your everything using different model" | Reviewers instructed to attack, not agree |
| 17 | "handoff product manual or technical manual or both doc dump to local" | S3 writes both manuals locally |
| 18 | "list done todo blocking questions in charts" | Workbench HTML + acceptance report charts |
| 19 | "single html workbench arch diagram可视化spec进度" | S2 `docs/speckit_workbench.html` |
| 20 | "use prompt-pro to refactor my prompt, then apply" | This file |
| 21 | "需要一个产品手册，专门对接目标需求和解决方案" | S3 `PRODUCT_MANUAL.md` requirements→solutions map |
| 22 | "需要一个对接角色文件夹，放对接人的执行项" | S3 `liaison/` folder |

## 2. Refactored master prompt (the applied version)

> You are the spec manager. Canonical contract is `docs/spec.md`.
> **Wave 1**: spawn agent-s1 (owns `src/tomato_clock/gui_app.py`, `run.py`, `start.sh`, `tests/`), agent-s2 (owns `docs/speckit_workbench.html`), agent-s3 (owns `PRODUCT_MANUAL.md`, `liaison/`, `docs/` manual copies) — all in one parallel block.
> **Wave 2**: spawn 3 reviewers with `model=reasoning`, `model=default`, `model=lite`; each must produce ≥1 adversarial finding and a `GRADE=` block; write verbatim to `docs/COUNCIL_REVIEW.md`.
> **Wave 3**: re-spawn same 3 reviewers to verify their own blockers; require ≥2/3 consensus.
> **Wave 4**: manager runs full tests + screenshot + link check; writes `docs/ACCEPTANCE_REPORT.md`.
> **Never** commit/push without explicit user instruction. **Never** let two agents write the same file.

## 3. Why this refactor matters

The original prompt contained 22 intents in one paragraph. Without Prompt-Pro, an agent typically executes 3–4, declares victory, and the rest silently vanish. The contract makes every intent a task with an ID, an owner, and a verifiable AC — so "did we satisfy all tasks?" becomes a table lookup, not a guess.

---

## 4. Prompt-Pro v3 — Vision & User-Decision Grill Session (2026-12-26)

### 4.1 Raw intents extracted (no intent lost)

| # | Raw instruction | Mapped to | Status |
|---|---|---|---|
| 1 | "generate vision and user decision md" | `docs/VISION.md`, `docs/USER_DECISIONS.md` | generated with evidence + OPEN slots |
| 2 | "these md once generated can only be changed on behalf of user" | `AGENTS.md` §"User-Owned Docs" + lock banner in both MDs | enforced |
| 3 | "you should write this down in the agent md" | `AGENTS.md` amendment (explicit user authorization overrides the usual no-self-edit rule) | done |
| 4 | "grill with me into these docs" | 16 grilling questions Q01–Q16 mapped to V-01..V-08 / D-001..D-008; answers flow into the two docs only on user's behalf | awaiting user |
| 5 | "single HTML to show me examples like what we have done now" | `docs/vision_user_decisions_grill.html` §"What we have done now" — live 4-theme countdown, capsule toggle, 4-tier board, voice/briefing cards, evidence strip | done |
| 6 | "ask me questions and let me pick answers or fill in my own answers" | Same HTML §"Grill Station": clickable options + free-text override + explicit "leave OPEN" + autosave + Markdown/JSON export | done |
| 7 | "use prompt-pro to refactor my prompt, then apply prompt-pro" | This §4 contract, applied to V1–V5 below | done |
| 8 | "use any skill" | Skills evaluated: `article-writer` (article/HTML but wrong genre), `ddc-hackathon`/`rdk-docs`/`forum-post` (unrelated domain), `library` (cloud workspace, not requested). Applied project's own Prompt-Pro methodology + `docs/DECISIONS.md` A/B/C class discipline as the governing skill. | done |

### 4.2 Refactored master prompt (the applied version)

> You are the spec manager and user-advocate. Canonical governance is `AGENTS.md`; decision classes are `docs/DECISIONS.md`; evidence baseline is `docs/spec.md` + `docs/SPEC_PHASE2.md` + `docs/ACCEPTANCE_REPORT.md`.
>
> **V1 (contract)**: append the Prompt-Pro v3 intent→artifact contract to `docs/PROMPT_PRO.md`. Owns: `docs/PROMPT_PRO.md`.
> **V2 (user-owned docs)**: generate `docs/VISION.md` and `docs/USER_DECISIONS.md`. Seed ONLY with code/doc-verified facts and verbatim prior user decisions; every unresolved direction item MUST be `PENDING USER RULING` with a Q-ID, never silently decided by the agent. Owns: those two files.
> **V3 (governance lock)**: amend `AGENTS.md` with the user-owned-doc lock rule — edit allowed ONLY on explicit user instruction, quoting the user's words + date + decision ID; no unilateral edits, typo fixes, or code-sync. Owns: `AGENTS.md` (explicit user authorization for this one amendment).
> **V4 (grill instrument)**: build `docs/vision_user_decisions_grill.html`, offline single-file, zero external CDN, showing real current-state examples (live timer + 4 themes + capsule + 4-tier board + voice/briefings + evidence), followed by Q01–Q16 with pick-an-option OR write-your-own OR leave-OPEN, localStorage autosave, and Markdown/JSON export. Owns: that HTML.
> **V5 (validation)**: `python3 -m unittest discover -s tests -v` green; `scripts/check-refs.py` exit 0; HTML structural check; present the HTML first and the two user-owned docs alongside.
>
> **Hard rules**: never commit/push (AGENTS.md #1); never write speculative user decisions into the two locked docs; never let two writers touch one file; every OPEN item stays explicitly OPEN until the user rules.

### 4.3 Why this refactor matters

A raw "generate docs + grill me + single HTML + prompt-pro" prompt invites an agent to produce a nice-looking questionnaire and declare the vision "done" — quietly deciding product direction on the user's behalf. The contract separates **verified facts** (from code), **confirmed historical user decisions** (verbatim quotes), and **OPEN rulings** (Q01–Q16), and locks the two documents so only the user can move an item from OPEN to DECIDED.

---

## 5. Prompt-Pro v4 — Blanket delegation to 100% (2026-12-26)

### 5.1 Raw intent

> "set goal just go finish all vision whatever they are until 100% no check with me"

### 5.2 Refactored contract (applied)

| Task | Owner | Deliverable | AC |
|---|---|---|---|
| V6 | scribe | `docs/USER_DECISIONS.md` §1 `U-007` + §2 D-001..D-016 | Verbatim delegation quote + date + ID; all 16 rows `DECIDED (delegated)` with repo-grounded rationale; no fabricated per-question user quotes |
| V7 | scribe | `docs/VISION.md` V-01..V-08 | All 8 statements ruled; 0 `PENDING USER RULING`; completion accounting 100% |
| V8 | engineer | `src/tomato_clock/board_engine.py`, `gui_app.py`, `docs/demo/tomato_clock_app.html`, `tests/test_dead_list_policy.py` | Dead-list policy (14-day review → `ARCHIVED`), clearance-rate metric, one-click JSON snapshot; ≥10 new regression tests; full suite green |
| V9 | scribe | `docs/vision_user_decisions_grill.html`, `docs/PROMPT_PRO.md`, `docs/ACCEPTANCE_REPORT.md` §8 | Grill defaults seeded with delegated rulings (user can override); acceptance evidence appended; check-refs 0 |

### 5.3 Governance note

The two locked documents were **not** edited unilaterally: `U-007` is the user's explicit
in-conversation instruction, quoted verbatim, authorizing the agent to act on the user's
behalf. Quote integrity is preserved by referencing `U-007` as the single authority for all
16 delegated rows instead of inventing 16 separate user quotes. No check-ins were performed
per the user's instruction; no commit/push (AGENTS.md red line #1).

---

## 6. Prompt-Pro v5 — Adversarial decision & vision critique (2026-12-26)

### 6.1 Raw request (verbatim)

> "我说到目前为止的话，你有没有什么我们有些决定，包括 Vision 有疑问的，你都在一个 single HTML 里面提。use prompt-pro to refactor this prompt, then apply revised professional and critic thinking prompt, use any skill"

### 6.2 Five-slot executable brief (applied)

| Slot | Content |
|---|---|
| **目标** | Audit every decision made so far (`U-001..U-007`, `D-001..D-016`) and every vision statement (`V-01..V-08`) with professional adversarial scrutiny; concentrate **all** genuine doubts into **one** offline single-file HTML for the user to rule on. |
| **验收** | One offline HTML with zero external CDN; every doubt carries C1 falsification condition, C2 strongest dissent, C3 adoption cost, C4 graded evidence, C5 reachable citation; ≥3 independent fresh-context reviewers; `check-refs.py` exit 0; `node --check` JS OK; `python3 -m unittest discover -s tests` 92/92; SHA-256 of `docs/VISION.md` and `docs/USER_DECISIONS.md` unchanged before/after; no commit/push. |
| **范围** | **Write**: `docs/PROMPT_PRO.md` §6, `docs/vision_decision_critique.html`. **Read-only**: `docs/VISION.md`, `docs/USER_DECISIONS.md`, `AGENTS.md`, `docs/DECISIONS.md`, `docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md`, `docs/ACCEPTANCE_REPORT.md`, `src/`, `tests/`, `.claude/skills/*`. All doubts live in the single HTML — no second question document. |
| **约束** | User-owned docs are locked — never edit them; never convert a doubt into a decision without user ruling; reviewer independence FR-608 (fresh context, implementer cannot self-grade); apply `falsifiable-claim-gate` (C1–C5) + `truth-seeking-research` (graded citations, no flattery, scripted math); no commit/push (AGENTS.md #1). |
| **输出** | Single HTML (primary deliverable) + concise chat summary + this contract entry. |

### 6.3 Audit-specific "what's left unsaid" (该说的没说)

The contract explicitly asks reviewers to flag where documentation is **more assertive than the
evidence**, not only where it is missing. Starting hypotheses to attack (NOT conclusions):
- `U-007` blanket delegation vs. `docs/DECISIONS.md` rule "Do not demote C to A because the answer seems obvious" and "one round of questions only" — is a blanket "no check with me" compatible with Class C product direction?
- 14-day dead-list threshold, `liquid_glass` default, "4 themes ≥ 3", macOS-only, and "dead-list clearance rate" as success metric have **no empirical validation** in the repo; rationale is documentary consistency, not user data.
- `dead_list_stats()` returns `1.0` when there are zero dead items and zero archived items — a system that never reviews anything reports a perfect 100% score.
- Acceptance claims "100% vision" while `docs/PROMPT_PRO_PRODUCTIVITY_REFOCUS.md` (same date) declares a domain-knowledge refocus whose deliverables are not yet landed, and `WORKBENCH.md` Todo items remain open.
- Prior user correction ("Remember there are three themes") was resolved by keeping 4 on documentary grounds; the user's own wording was never reconciled.

### 6.4 Skills applied

`.claude/skills/prompt-pro/SKILL.md` (5-slot brief + grounding first) ·
`.claude/skills/falsifiable-claim-gate/SKILL.md` (C1–C5) ·
`.claude/skills/truth-seeking-research/SKILL.md` (graded evidence, no flattery) ·
`AGENTS.md` §独立评审 FR-608 (independent reviewer subagents, fresh context) ·
expert `09-python全栈工程师` (engineering evidence discipline).
