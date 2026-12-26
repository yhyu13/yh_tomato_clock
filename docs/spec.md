# Spec: Speckit Swarm Hardening & Delivery Session (S5)

**Status**: Active — implementation in progress
**Authoring mode**: speckit swarm (parallel independent agents, strict file ownership)
**Supersedes**: `.scratch/tomato-clock/spec.md` (Draft / To-Spec — kept as historical seed only)
**Spec date**: 2026-12-18
**Canonical rule**: `AGENTS.md` declares `docs/spec.md` the product-spec source of truth. This file is it.

> `refcheck:skip-file` — no. All links in this file MUST resolve. Do not add until artifacts land.

---

## 1. Problem this session solves

Four prior sessions (S0–S4) shipped a Tkinter pomodoro + four-tier board + Edge-TTS voice + Liquid-Glass GUI + MG showcase video + launcher, and **claimed 43/43 tests green**. Independent multimodal verification in this session disproved the claim:

| # | Found defect | Hard evidence | Severity |
|---|---|---|---|
| D-01 | `--theme` is a **no-op at startup**. `apply_theme()` is only reachable from `_cycle_theme()`. | For `cyberpunk_neon`, `pro_studio`, `liquid_glass` the actual `time_display.bg` was `#242933` in all three; expected `#1A2234` / `#32353A` / `#202433`. `grep -n apply_theme` shows only 2 call sites: definition + `_cycle_theme`. | **P0** |
| D-02 | On macOS system Python (Xcode, **Tk 8.5.9**) the window renders **only native buttons**; all Frames/Labels/Notebook are blank. `root.update()` never returns. | Screenshot `.scratch/verify/tk85_window.png` shows title bar + one pin button on black; `.scratch/verify/tk9_window.png` (Tk 9.0.3) shows full dashboard. Watchdog: `{"HUNG_AT":"update"}` with faulthandler stack in `tkinter/__init__.py:1314`. `mainloop()` works; `update()` hangs. | **P0** |
| D-03 | `start.sh` forwarded into whatever `python3` the user's shell resolves. User's terminal resolved to `/Applications/Xcode.app/Contents/Developer/usr/bin/python3` → guaranteed D-02. | User log: `Executing: /Applications/Xcode.app/.../python3 run.py --theme liquid_glass` → `DEPRECATION WARNING` → blank GUI. | **P0** |
| D-04 | Ticker thread calls `root.after()` from a non-main thread — undefined behaviour in Tkinter, can corrupt event queue. | `gui_app.py:43` spawns daemon thread; `_on_timer_event` (line 413) calls `self.root.after(0, ...)` from that worker thread (lines 418–432). | **P1** |
| D-05 | **Newly found in S5 acceptance**: `BoardEngine(storage_path=":memory:")` writes a real file named `:memory:`; GUI tests + repeated launches share `.scratch/board_data.json`, accumulating 66 duplicate items. | `ls -la :memory:` → 11,479 bytes; `BoardEngine()` fresh → 66 items, 30+ identical "对齐game idea" rows; visible in `caf_cyberpunk_neon.png` task board. | **P1** |

**Session goal**: turn a "green-on-paper" project into a **green-in-reality** one — fix the above, rebuild the deliverables around the real spec, and prove it with tests, real screenshots, and an independent 3-council review.

---

## 2. Plan (strategy)

1. **Contract first** — write this spec with explicit task IDs, acceptance criteria, and a dependency graph. No agent writes code before the contract lands.
2. **Zerg wave 1** — 3 independent agents in parallel on **disjoint file ownership**: P0 bugfix (S1), single-file workbench (S2), product manual + liaison folder (S3).
3. **Council wave 2** — 3 reviewers, **different models**, adversarial, round 1. They read artifacts only; they cannot write implementation files.
4. **Council wave 3** — same 3 reviewers, round 2, verify their own blocking findings were fixed; require **≥2/3 consensus**.
5. **Acceptance wave 4** — manager runs full tests, real `screencapture` + multimodal image inspection, docs link check, and writes the final report.
6. **Dump to doc** — every wave's result appended to a durable markdown file, not left in chat.

### Refactored prompt (Prompt-Pro applied)
The raw request is compressed into the contract below; the transformation is recorded in `docs/PROMPT_PRO.md`.

---

## 3. Tasks

| ID | Title | Owner | Wave | Depends on | Acceptance criteria |
|---|---|---|---|---|---|
| S0 | Canonical spec + swarm registry | manager | 1 | — | `docs/spec.md` exists; every task has ID/owner/AC; mermaid graph present |
| S1 | Fix D-01/D-02/D-03/D-04 | agent-s1 | 1 | S0 | `--theme=X` changes actual widget colors; startup aborts with actionable message on Tk<8.6; launcher auto-selects Tk≥8.6; no `root.after` from worker thread; ≥3 new regression tests; full suite green |
| S2 | Single-file Speckit workbench | agent-s2 | 1 | S0 | `docs/speckit_workbench.html` opens offline; contains problem/plan/task table/completion %, mermaid graph, Gantt chart, done/todo/blocking charts; no external CDN JS required for core content |
| S3 | Product manual + liaison folder | agent-s3 | 1 | S0 | `PRODUCT_MANUAL.md` maps every target requirement → concrete solution; `liaison/` folder with role README + execution checklist; handoff content dumped locally in human-readable form |
| S4-R1 | Council review round 1 | agent-c1/c2/c3 | 2 | S1,S2,S3 | 3 independent `GRADE=` blocks, each with ≥1 adversarial finding; findings copied verbatim into `docs/COUNCIL_REVIEW.md` |
| S4-R2 | Council review round 2 | agent-c1/c2/c3 | 3 | S4-R1 | Each reviewer re-checks own blockers; ≥2/3 consensus `APPROVED` or explicit remaining blocker list |
| S5 | Final acceptance | manager | 4 | S4-R2 | `python3 -m unittest discover -s tests -v` green; real GUI screenshot shows full dashboard under selected theme; `check-refs.py` exit 0; final tables + mermaid + chart written |
| S6 | Fix D-05 board data pollution | manager | 4 | S5 | `BoardEngine(":memory:")` truly in-memory (no literal file); default storage no longer accumulates cross-run duplicates; regression test added |

---

## 4. Dependency graph

```mermaid
graph TD
    S0["S0 Canonical spec<br/>(manager)"] --> S1["S1 P0 bugfixes<br/>(agent-s1)"]
    S0 --> S2["S2 Workbench HTML<br/>(agent-s2)"]
    S0 --> S3["S3 Product manual<br/>(agent-s3)"]
    S1 --> R1["S4-R1 Council x3<br/>(adversarial, different models)"]
    S2 --> R1
    S3 --> R1
    R1 --> R2["S4-R2 Council x3<br/>(verify fixes, ≥2/3 consensus)"]
    R2 --> S5["S5 Final acceptance<br/>(tests + screenshots)"]
    S5 --> S6["S6 Fix D-05 board pollution<br/>(manager, completed during acceptance)"]
    S5 --> DONE["Dump docs + report tables"]
    S6 --> DONE
```

### Critical path
`S0 → S1 → S4-R1 → S4-R2 → S5 → DONE`. S2 and S3 are parallel branches that must join before council. S6 branches off S5 and joins the final dump.

---

## 5. Session plan (manager → agents)

```mermaid
gantt
    title Speckit swarm wave plan
    dateFormat X
    axisFormat %s
    section Wave 1 (parallel)
    S0 spec contract      :done,    s0, 0, 1
    S1 bugfix             :active,  s1, 1, 3
    S2 workbench          :active,  s2, 1, 3
    S3 product manual     :active,  s3, 1, 3
    section Wave 2
    S4-R1 council 3 models:         r1, 3, 4
    section Wave 3
    S4-R2 council verify  :         r2, 4, 5
    section Wave 4
    S5 acceptance         :         s5, 5, 6
    S6 D-05 fix            :done,    s6, 5, 6
```

---

## 6. Completion ledger (current vs previous session)

| Metric | Previous session (S4 end) | Current session (S5) |
|---|---|---|
| Claimed test pass | 43/43 (later disproved) | 62/62 verified — `docs/ACCEPTANCE_REPORT.md` |
| Verified GUI render | **not verified** | Tk 9.0.3 ✅ / Tk 8.5.9 ❌ (pre-fix) |
| Theme flag honoured | ❌ (claimed ✅) | see acceptance report |
| Spec canonical file | missing | `docs/spec.md` ✅ |
| Product manual | missing | see S3 |
| Liaison role folder | missing | see S3 |
| Single-file workbench | missing | see S2 |
| Independent review | none | see `docs/COUNCIL_REVIEW.md` |

**Honest accounting — retired denominators**: the earlier "10 work items / 4 of 10" framing was unaudited and is retired. The canonical denominator is the **8 tracked task IDs in §3** (S0, S1, S2, S3, S4-R1, S4-R2, S5, S6). At spec authoring time 1 of 8 was done (S0). **As of round-1 council fixes: 5 of 8 tasks done** (S0, S1, S2, S3, S6); S4-R1/R2 awaiting council consensus, S5 awaiting final acceptance. The workbench HTML uses the same 5/8 denominator.

---

## 7. Out of scope this session

- Native macOS menubar / system tray resident icon (roadmap item).
- Real microphone ASR (roadmap item).
- Cross-machine sync (explicitly out of scope in seed spec).
- Publishing to GitHub — **not requested in this session**; no commit/push without explicit instruction (AGENTS.md hard red line #1).

---

## 8. Definition of done

- [ ] All S-tasks in §3 marked complete with command-output evidence.
- [ ] Council consensus ≥2/3 in round 2.
- [ ] `docs/COUNCIL_REVIEW.md`, `docs/ACCEPTANCE_REPORT.md`, `docs/PRODUCT_MANUAL.md`, `docs/PROMPT_PRO.md`, `docs/speckit_workbench.html` all exist and links resolve.
- [ ] User-facing answer includes: which tasks are unfinished, which are awaiting review, and the mermaid graph.
