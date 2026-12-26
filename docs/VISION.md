# Vision — User-Owned

> **USER-OWNED DOCUMENT — LOCKED AS GENERATED (2026-12-26)**
> Once generated, this file may **only** be changed **on behalf of the user**: an explicit
> instruction in conversation, quoted verbatim with date and a `docs/USER_DECISIONS.md`
> decision ID. Agents MUST NOT unilaterally edit, reinterpret, "fix typos", or sync this
> file with code.
> Governance: [../AGENTS.md](../AGENTS.md) §"User-Owned Docs"; decision classes:
> [DECISIONS.md](DECISIONS.md).
>
> Grill instrument: [vision_user_decisions_grill.html](vision_user_decisions_grill.html).
> Every `Qxx` below maps 1:1 to a question in that single-file HTML.
> **Completion: 8 / 8 vision statements ruled, 16 / 16 decisions ruled (100%) under delegation U-007.**

---

## 0. Provenance & authority

| Field | Value |
|---|---|
| Generated | 2026-12-26 |
| Authority | User (this document is the user's vision, not the agent's) |
| Edit permission | **User only** — agents act as scribe on explicit user instruction |
| Delegation in force | **U-007**: "set goal just go finish all vision whatever they are until 100% no check with me" (2026-12-26) — record in [USER_DECISIONS.md](USER_DECISIONS.md) |
| Evidence baseline | Code + [spec.md](spec.md), [SPEC_PHASE2.md](SPEC_PHASE2.md), [ACCEPTANCE_REPORT.md](ACCEPTANCE_REPORT.md), [PRODUCT_MANUAL.md](PRODUCT_MANUAL.md), [../WORKBENCH.md](../WORKBENCH.md) |
| Status legend | `CONFIRMED BY USER` · `DECIDED (delegated)` (under U-007) · `PENDING USER RULING` |

**Why this file exists**: prior sessions repeatedly inferred product direction from code and
docs, then reworked it after the user corrected them (UI style, theme count, scope of the
"next feature"). This document separates *what the user actually wants* from *what the
agent built*, and locks the former.

---

## 1. Verified current state (facts, not decisions)

Code-verified facts as of 2026-12-26 (updated after the vision-gap implementation).

| Area | What exists now | Evidence |
|---|---|---|
| Core positioning | "戴着传统番茄钟面具的轻量进度整理器（三合一），吃掉死清单" — timer + board + voice in one | `.workbuddy/memory/MEMORY.md`, [PRODUCT_MANUAL.md](PRODUCT_MANUAL.md) |
| Desktop app | Python Tkinter app, macOS Tk≥8.6 guard, auto-select Tk 9.0 interpreter, `FlatButton` for Aqua, main-thread ticker | [../src/tomato_clock/gui_app.py](../src/tomato_clock/gui_app.py), [../run.py](../run.py), [../start.sh](../start.sh) |
| Themes | **4** switchable themes: `liquid_glass`, `glassmorphic_island`, `cyberpunk_neon`, `pro_studio`; recursive role-based theming of 56/57 widgets + `ttk.Style` | [../src/tomato_clock/gui_app.py](../src/tomato_clock/gui_app.py), [demo/tomato_clock_app.html](demo/tomato_clock_app.html) |
| Form factor | Full dashboard ↔ 640×52 Dynamic-Island capsule, always-on-top toggle | [../WORKBENCH.md](../WORKBENCH.md), [demo/tomato_clock_app.html](demo/tomato_clock_app.html) |
| Board | Four tiers: 日 Tasklist / 周 Phase / 月 Milestone / 阻塞树 Blocker; in-memory `":memory:"` mode, dedup, atomic save | [../src/tomato_clock/board_engine.py](../src/tomato_clock/board_engine.py) |
| **Dead-list policy** | Active items untouched **14 days** are flagged dead; human-confirmed archival to `ARCHIVED`; dead-list clearance rate tracked; one-click JSON snapshot export | [../src/tomato_clock/board_engine.py](../src/tomato_clock/board_engine.py), [../src/tomato_clock/gui_app.py](../src/tomato_clock/gui_app.py), [demo/tomato_clock_app.html](demo/tomato_clock_app.html) |
| Intake | AST / natural-language fuzzy classification + mandatory human confirmation popup before storing | [../WORKBENCH.md](../WORKBENCH.md), [PRODUCT_MANUAL.md](PRODUCT_MANUAL.md) |
| Voice | `edge-tts` (zh-CN) → macOS `afplay` → system `say` fallback; tracked Popen handles, `RLock`, `stop_playback()` | [../src/tomato_clock/voice_service.py](../src/tomato_clock/voice_service.py) |
| Scheduled briefings | 11:30 morning / 14:00 noon / 18:30 evening + hourly + 10-min agent sync; injectable clock, once/day, bounded retry | [../src/tomato_clock/briefing_engine.py](../src/tomato_clock/briefing_engine.py), [../src/tomato_clock/briefing_scheduler.py](../src/tomato_clock/briefing_scheduler.py) |
| Functional web app | Single offline HTML, real countdown, 4-tier board with `localStorage` namespace `yh_tomato_clock.webapp.v1`, capsule toggle, 4 real-blur themes, XSS-safe `textContent`, dead-list review + clearance rate + export | [demo/tomato_clock_app.html](demo/tomato_clock_app.html) |
| Delivery gates | Phase 1: 8/8 tasks, 62/62 tests, 3/3 council APPROVED · Phase 2: 7/7 tasks, 81/81 tests, 3/3 council APPROVED, Playwright 10/10, `check-refs` 0 unreachable · Vision closure: 8/8 + 16/16 + new regression tests | [spec.md](spec.md), [SPEC_PHASE2.md](SPEC_PHASE2.md), [ACCEPTANCE_REPORT.md](ACCEPTANCE_REPORT.md) |
| Governance | No commit/push without explicit user instruction; macOS-only full support; all changes currently uncommitted on `main` | [../AGENTS.md](../AGENTS.md), [../HANDOFF.md](../HANDOFF.md) |

---

## 2. Vision statements (all ruled — 100%)

### V-01 · Core identity
- **Status**: `DECIDED (delegated)` · Grill: **Q01** · Decision: **D-001**
- **Vision**: "A lightweight progress organizer wearing a traditional Pomodoro mask —
  three-in-one timer, board and voice, built to eat dead lists." The progress organizer is
  the product; the Pomodoro timer is the familiar mask that makes throughput humane.
- **Authority**: U-007 verbatim in [USER_DECISIONS.md](USER_DECISIONS.md); rationale:
  `.workbuddy/memory/MEMORY.md`, [../AGENTS.md](../AGENTS.md) §1.

### V-02 · Primary surface
- **Status**: `DECIDED (delegated)` · Grill: **Q02** · Decision: **D-002**
- **Vision**: Tk desktop app is the canonical daily surface; the functional web app is an
  additive companion, never a replacement.
- **Authority**: U-007; rationale: U-002 + [SPEC_PHASE2.md](SPEC_PHASE2.md) §7.

### V-03 · Theme system
- **Status**: `CONFIRMED BY USER (direction)` + `DECIDED (delegated on count/default)` · Grill: **Q03**, **Q04** · Decisions: **D-003**, **D-004**
- **Confirmed direction (verbatim)**: "UI UX was old and outdated. I should have allow you to
  created more modern UI, like the liquid glass one. Remember there are three themes that I
  can change, that I can switch between among them.Are you using them or not? You should
  have been using them already."
- **Resolution of 3-vs-4**: keep all **4** tested themes (`liquid_glass`,
  `glassmorphic_island`, `cyberpunk_neon`, `pro_studio`) — satisfies "≥3 switchable"; default
  stays `liquid_glass`.
- **Authority**: U-007; rationale: `tests/test_startup_theme.py`, U-001.

### V-04 · Form factor & presence
- **Status**: `DECIDED (delegated)` · Grill: **Q05** · Decision: **D-005**
- **Vision**: manual one-click switch between full dashboard and 640×52 always-on-top capsule.
- **Authority**: U-007; rationale: [../AGENTS.md](../AGENTS.md) §1, `toggle_board_panel()`.

### V-05 · "Eat dead lists" mechanics
- **Status**: `DECIDED (delegated)` · Grill: **Q06**, **Q07** · Decisions: **D-006**, **D-007**
- **Vision**: keep the 4-tier throughput board (Day / Week / Month / Blocker). An active item
  untouched for **14 days** is a "dead list" candidate; the user reviews the candidate list
  and explicitly confirms archival to `ARCHIVED` (human-in-the-loop, never silent deletion).
  The **dead-list clearance rate** is the product's success metric.
- **Authority**: U-007; rationale: [../AGENTS.md](../AGENTS.md) §1 + implemented in
  `BoardEngine`, Tk GUI, and web app.

### V-06 · Human-in-the-loop classification
- **Status**: `DECIDED (delegated)` · Grill: **Q08** · Decision: **D-008**
- **Vision**: fuzzy intake classification (晨间习惯 / 工作专注 / 哄睡 / Agent 协同) always
  requires mandatory human confirmation before storage.
- **Authority**: U-007; rationale: [../AGENTS.md](../AGENTS.md) §1, `_on_intake_submit()`.

### V-07 · Voice & temporal rhythm
- **Status**: `DECIDED (delegated)` · Grill: **Q09**, **Q10** · Decisions: **D-009**, **D-010**
- **Vision**: Edge-TTS Mandarin → macOS `afplay` → system `say` fallback with full
  `stop_playback()`; 11:30 / 14:00 / 18:30 briefings + hourly summary + 10-minute agent
  check-in beat stay as implemented.
- **Authority**: U-007; rationale: `.workbuddy/memory/MEMORY.md`, `briefing_scheduler.py`.

### V-08 · Boundary of the product
- **Status**: `DECIDED (delegated)` · Grill: **Q11**, **Q12**, **Q14**, **Q16** · Decisions: **D-011**, **D-012**, **D-014**, **D-016**
- **Vision**: local-first single-user macOS app + additive offline web app; optional one-click
  JSON snapshot export, **no cloud sync**; macOS-only full support; success metric = dead-list
  clearance rate. Ranked future roadmap (outside current vision scope): 1) white-noise / TTS
  mixer, 2) local ASR microphone, 3) Obsidian / Notion export.
- **Authority**: U-007; rationale: [spec.md](spec.md) §7, [../HANDOFF.md](../HANDOFF.md),
  [../WORKBENCH.md](../WORKBENCH.md).

---

## 3. Completion accounting

| Item | Count | Status |
|---|---|---|
| Vision statements V-01..V-08 ruled | 8 / 8 | 100% |
| Decisions D-001..D-016 ruled | 16 / 16 | 100% |
| Grill questions Q01..Q16 answered | 16 / 16 | 100% (delegated under U-007) |
| In-scope implementation gaps closed | 3 / 3 | 100% (dead-list review, clearance metric, snapshot export) |
| `PENDING USER RULING` / `OPEN` remaining | 0 | — |

---

## 4. How this document changes

Only on explicit user instruction (or a further delegation like U-007), quoted verbatim with
date + decision ID in [USER_DECISIONS.md](USER_DECISIONS.md) and the change log below. The
grill HTML remains available if the user ever wants to override a delegated ruling.

---

## 5. Change log (scribe entries only)

| Date | Decision ID | User's verbatim instruction | Sections changed | Scribe |
|---|---|---|---|---|
| 2026-12-26 | U-006 | "now generate vision and user decision md these md once generated can only be changed on behalf of user, you should write this down in the agent md" | Initial generation | agent (user-authorized) |
| 2026-12-26 | U-007 | "set goal just go finish all vision whatever they are until 100% no check with me" | §0 delegation; §1 dead-list policy row; §2 V-01..V-08 all ruled; §3 completion accounting 100% | agent (scribe on behalf of user, U-007) |
