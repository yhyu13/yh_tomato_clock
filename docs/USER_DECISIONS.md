# User Decisions — User-Owned Register

> **USER-OWNED DOCUMENT — LOCKED AS GENERATED (2026-12-26)**
> Once generated, this file may **only** be changed **on behalf of the user**: an explicit
> instruction in conversation, quoted verbatim with date and decision ID, recorded in the
> change log below. Agents MUST NOT unilaterally edit, reinterpret, promote an OPEN item to
> DECIDED, or "clean up" wording. Silence is not approval ([DECISIONS.md](DECISIONS.md)).
> Governance: [../AGENTS.md](../AGENTS.md) §"User-Owned Docs".
>
> Grill instrument: [vision_user_decisions_grill.html](vision_user_decisions_grill.html).
> **Completion: 16 / 16 decisions ruled (100%) under blanket delegation U-007.**

---

## 0. Register rules

- **Status**: `DECIDED` (user ruled, verbatim quote recorded) · `DECIDED (delegated)` (user explicitly delegated decision authority to the agent, verbatim delegation quote recorded) · `OPEN` (awaiting user ruling)
- **Class** ([DECISIONS.md](DECISIONS.md)): `A` = repo-decidable · `B` = fact not in repo · `C` = product/experience direction, agent presents options and does not pick
- **Quote integrity**: only exact user wording is placed in `Verbatim user ruling`. Where the current context holds only a session summary, the entry is marked `[summary — exact wording not retained]` and MUST NOT be presented as a verbatim quote. For delegated rulings, the exact delegation quote is recorded once under `U-007` and referenced by each row; no per-question user quote is fabricated.
- **Silence is not approval**: an `OPEN` row stays `OPEN` unless an explicit delegation covers it.

---

## 1. Confirmed user decisions (historical, already ruled)

| ID | Topic | Class | Status | Verbatim user ruling | Date / source | Effect |
|---|---|---|---|---|---|---|
| U-001 | UI modernization + theme switching | C | `DECIDED` | "UI UX was old and outdated. I should have allow you to created more modern UI, like the liquid glass one. Remember there are three themes that I can change, that I can switch between among them.Are you using them or not? You should have been using them already." | 2026-12-18, user message | Drove liquid-glass restyle + recursive full-widget theming; 3-vs-4 theme discrepancy resolved in D-003 |
| U-002 | Scope of that UI pass | C | `DECIDED` | "Restyle Tk app only." `[summary — choice selected in UI; exact wording not retained]` | 2026-12-18, user choice | UI restyle targeted the Tk app, not only the web mockup |
| U-003 | Align before fixing/building | C | `DECIDED` | "fix all known bugs and finish next phase feature, first align with my vision(what are they) if not clear, stop and grill withe me" | 2026-12-19, user message | Session stopped and clarified scope before implementation |
| U-004 | Phase-2 scope | C | `DECIDED` | Fix all five B1–B5 + close PARTIAL gaps + build a real functional web app + reuse existing artifacts + 3-council × 2 rounds `[summary — exact wording not retained]` | 2026-12-20, user choice | [SPEC_PHASE2.md](SPEC_PHASE2.md) P1–P6; 7/7 done, 81/81 tests, 3/3 APPROVED |
| U-005 | No commit/push | A | `DECIDED` | Governance red line #1 in [../AGENTS.md](../AGENTS.md): "不经用户明确指令不 commit / push" | standing project rule | All Phase-1/2 changes remain uncommitted on `main` |
| U-006 | Lock vision & decision docs | C | `DECIDED` | "now generate vision and user decision md these md once generated can only be changed on behalf of user, you should write this down in the agent md" | 2026-12-26, user message | [../AGENTS.md](../AGENTS.md) §"User-Owned Docs"; [VISION.md](VISION.md) and this register are locked |
| **U-007** | **Blanket delegation to finish the vision to 100%** | **C** | **`DECIDED`** | **"set goal just go finish all vision whatever they are until 100% no check with me"** | **2026-12-26, user message** | **Explicitly authorizes the agent to decide all 16 OPEN rulings on the user's behalf and implement every in-scope vision gap without further check-ins. Governing authority for D-001..D-016.** |

---

## 2. Decisions ruled under delegation U-007 (16 / 16 — 100%)

Each row's `Settled by` is the agent acting **on behalf of the user** under `U-007`; the authority
quote is U-007's verbatim text above, not a fabricated per-question user quote. `Rationale` cites
the repo fact that settles the choice, so every ruling is auditable.

| ID | Grill Q | Topic | Class | Status | Chosen ruling | Rationale (repo evidence) | Settled by |
|---|---|---|---|---|---|---|---|
| D-001 | Q01 | Product identity | C | `DECIDED (delegated)` | **Keep: Pomodoro is the mask, progress organizer is the product** | `.workbuddy/memory/MEMORY.md` core positioning; [../AGENTS.md](../AGENTS.md) §1 "吃掉死清单" | agent on behalf of user, U-007 |
| D-002 | Q02 | Canonical surface | C | `DECIDED (delegated)` | **Tk desktop is primary; functional web app is a companion** | U-002 "Restyle Tk app only"; [SPEC_PHASE2.md](SPEC_PHASE2.md) §7 "No replacement of the Tk app — web app is additive" | agent on behalf of user, U-007 |
| D-003 | Q03 | Theme count (3 vs 4) | B/C | `DECIDED (delegated)` | **Keep all 4 themes (satisfies "≥3 switchable themes")** | 4 complete tested themes in `src/tomato_clock/fancy_themes/__init__.py`, `tests/test_startup_theme.py` (4 tests), 56/57 widgets themed; removing one would break tests and discard shipped work | agent on behalf of user, U-007 |
| D-004 | Q04 | Default theme | C | `DECIDED (delegated)` | **`liquid_glass`** | U-001 names liquid glass explicitly; `WORKBENCH.md` calls it the flagship default; already the default in `run.py` and GUI | agent on behalf of user, U-007 |
| D-005 | Q05 | Capsule behaviour | C | `DECIDED (delegated)` | **Keep manual one-click toggle** | [../AGENTS.md](../AGENTS.md) §1 "一键在全功能看板与置顶极简悬浮窗之间无缝切换"; implemented in `toggle_board_panel()` | agent on behalf of user, U-007 |
| D-006 | Q06 | Board depth | C | `DECIDED (delegated)` | **Keep 4 tiers (Day / Week / Month / Blocker)** | [../AGENTS.md](../AGENTS.md) §1 defines the four-tier throughput board as core positioning; `HorizonLevel` enum | agent on behalf of user, U-007 |
| D-007 | Q07 | "Eat dead lists" policy | C | `DECIDED (delegated)` | **Prompt for per-item human review: active items untouched for 14 days are flagged as dead; user confirms before archiving (`ARCHIVED`)** | Preserves human-in-the-loop ([../AGENTS.md](../AGENTS.md) §1) while closing the real gap that no expiry policy existed; implemented in `BoardEngine` + Tk GUI + web app | agent on behalf of user, U-007 |
| D-008 | Q08 | Human-in-the-loop classification | C | `DECIDED (delegated)` | **Keep mandatory confirmation popup** | [../AGENTS.md](../AGENTS.md) §1 "入库前必须经人类弹窗二次确认"; implemented in `_on_intake_submit()` | agent on behalf of user, U-007 |
| D-009 | Q09 | Voice engine priority | C | `DECIDED (delegated)` | **Keep Edge-TTS → `afplay` → system `say` fallback** | `.workbuddy/memory/MEMORY.md` voice discipline; `VoiceService` + `stop_playback()` verified 81/81 | agent on behalf of user, U-007 |
| D-010 | Q10 | Scheduled briefings | C | `DECIDED (delegated)` | **Keep 11:30 / 14:00 / 18:30 + hourly + 10-min agent beat** | `briefing_engine.py` + `briefing_scheduler.py` + `tests/test_briefing_scheduler.py` (10 tests), 3/3 council APPROVED | agent on behalf of user, U-007 |
| D-011 | Q11 | Storage & export | C | `DECIDED (delegated)` | **Local-first + optional one-click JSON snapshot export (no cloud sync)** | [spec.md](spec.md) §7 "Cross-machine sync (explicitly out of scope in seed spec)"; `BoardEngine.export_snapshot()` + GUI/web export close the convenience gap without adding sync risk | agent on behalf of user, U-007 |
| D-012 | Q12 | Platform boundary | B/C | `DECIDED (delegated)` | **Keep macOS-only full support** | [../HANDOFF.md](../HANDOFF.md) and `run.py` Tk≥8.6 guard; other platforms fail fast with an actionable message | agent on behalf of user, U-007 |
| D-013 | Q13 | Autonomy & review gates | C | `DECIDED (delegated)` | **Keep no auto-commit + 3-council × 2 per phase** | U-005 and [../AGENTS.md](../AGENTS.md) hard red line #1; council practice proven in [ACCEPTANCE_REPORT.md](ACCEPTANCE_REPORT.md) | agent on behalf of user, U-007 |
| D-014 | Q14 | Next feature priority | C | `DECIDED (delegated)` | **Ranked roadmap (outside current vision scope): 1) white-noise / TTS mixer, 2) local ASR microphone, 3) Obsidian / Notion export** | [../WORKBENCH.md](../WORKBENCH.md) Todo; ranking recorded as direction only, not committed as current-vision scope | agent on behalf of user, U-007 |
| D-015 | Q15 | Lock scope of user-owned docs | C | `DECIDED (delegated)` | **Confirm: lock only [VISION.md](VISION.md) and [USER_DECISIONS.md](USER_DECISIONS.md)** | [../AGENTS.md](../AGENTS.md) §"User-Owned Docs" already scoped exactly to these two files | agent on behalf of user, U-007 |
| D-016 | Q16 | Success metric | C | `DECIDED (delegated)` | **Dead-list clearance rate = archived ÷ (archived + currently dead), i.e. how effectively "dead lists" are eaten** | Directly operationalizes core positioning "吃掉死清单"; measurable via `BoardEngine.dead_list_stats()` and surfaced in GUI + web app | agent on behalf of user, U-007 |

---

## 3. Scribe workflow (how a ruling gets recorded)

1. User submits answers exported from [vision_user_decisions_grill.html](vision_user_decisions_grill.html), writes them in chat, or explicitly delegates (U-007).
2. Agent MAY edit this file **only on the user's explicit behalf**, recording the verbatim authorizing instruction, its date, and a decision ID in the change log.
3. Delegated rulings MUST cite the concrete repo fact that settles each choice; no per-question user quote is fabricated.
4. Unanswered rows without a delegation remain `OPEN` — never inferred from code, tests, or silence.

---

## 4. Change log (scribe entries only)

| Date | Decision ID | User's verbatim instruction | Rows changed | Scribe |
|---|---|---|---|---|
| 2026-12-26 | U-006 | "now generate vision and user decision md these md once generated can only be changed on behalf of user, you should write this down in the agent md" | Initial generation; §1 U-001..U-006, §2 D-001..D-016 (OPEN) | agent (user-authorized) |
| 2026-12-26 | U-007 | "set goal just go finish all vision whatever they are until 100% no check with me" | §1 U-007 added; §2 D-001..D-016 resolved to `DECIDED (delegated)`; completion 16/16 (100%) | agent (scribe on behalf of user, U-007) |
