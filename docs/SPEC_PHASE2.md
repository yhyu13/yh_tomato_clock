# Phase-2 Spec — Fix All Known Bugs + Next Feature

_Authoritative contract for this session. Ground rules: AGENTS.md remains in force; no commit/push; reuse existing artifacts (update, do not re-author). Phase-1 spec (`docs/spec.md`) is 8/8 complete and 3/3 council APPROVED — this addendum covers only NEW work._

Date: 2026-12-20
Branch: `main`

## 1. Problem — what this phase solves

Alignment confirmed with user: fix all five documented residual bugs (B1–B5) and implement the next feature, which the user defined as **both** closing the two PARTIAL spec gaps (B2, B3) and building a functional liquid-glass web app.

| ID | Problem | Evidence | Severity |
|---|---|---|---|
| B1 | `VoiceService` discards fallback `say` Popen handles; `stop()` only kills `afplay`'s `current_process`; no Lock around `current_process` → concurrent `speak()` races, fallback speech cannot be stopped. | council F3-6; `voice_service.py:40,44,63,67,79,84-90` | P1 real defect |
| B2 | Seed spec promises public `stop_playback()`; only internal `stop()` exists. | `PRODUCT_MANUAL.md:40`; council F2-5 | P1 PARTIAL |
| B3 | Seed spec promises auto-scheduled 11:30/14:00/18:30 briefings; only `BriefingType` enum comments exist — no scheduler. | `briefing_engine.py:8-10`; `PRODUCT_MANUAL.md:42`; council F2-5 | P1 PARTIAL |
| B4 | `python -m src.tomato_clock.gui_app` bypasses the `run.py` Tk guard (guard is in `main()` only). | `gui_app.py` `__main__` block; ACCEPTANCE §7 | P2 deferred |
| B5 | `scripts/auto_demo_recorder.py` calls `root.update()` at :42 and :344 — hangs forever under Tk 8.5.9. | ACCEPTANCE §7 | P2 deferred |
| F-WEB | The only "modern liquid glass" artifact is a static HTML mockup (`docs/demo/fancy_gui_studio.html`, 22 KB) — timer/board are fake, no persistence. User approved building the real functional app. | user decision this session | feature |

## 2. Plan

1. **S0 (this doc)** — canonical contract, task registry, DAG, honest ledger.
2. **Wave 1 (parallel, disjoint file ownership)**: P1 voice (B1+B2), P2 scheduler (B3), P3 guard+recorder (B4+B5), P4 web app.
3. **Wave 2**: 3-council round 1 (different models) — adversarial critique of NEW changes only.
4. **Wave 3**: manager fixes every blocker with evidence.
5. **Wave 4**: 3-council round 2 — each verifies own blockers; ≥2/3 APPROVED required.
6. **Wave 5**: final self-acceptance — full unittest suite, Playwright screenshots of the web app, real Tk screenshots, `check-refs.py`, `--doctor`, doc updates.

## 3. Task registry

| ID | Title | Owner | Wave | Depends | Acceptance criteria |
|---|---|---|---|---|---|
| S0 | Phase-2 spec | manager | 0 | — | This file exists with B1-B5, tasks P0-P6, DAG, ledger |
| P1 | Voice B1+B2 | agent-p1 | 1 | S0 | `stop_playback()` public; all Popen handles tracked & killed by `stop()`; Lock protects mutations; regression tests prove before/after |
| P2 | Scheduled briefings B3 | agent-p2 | 1 | S0 | Real 11:30/14:00/18:30 schedule, injectable clock, fires once/day, tests with fake clock; main-thread integration |
| P3 | Guard B4 + recorder B5 | agent-p3 | 1 | S0 | `python -m src.tomato_clock.gui_app` guard verified; zero `root.update()` in recorder; tests pass |
| P4 | Functional web app | agent-p4 | 1 | S0 | Single HTML, real countdown, 4-level board + localStorage, capsule toggle, 4 themes, Playwright screenshot proof |
| P5 | Council R1 | council-1/2/3 | 2 | P1,P2,P3,P4 | 3 independent GRADE blocks, ≥1 real finding each |
| P6 | Fix blockers + Council R2 + acceptance | manager + council | 3-5 | P5 | All blockers fixed; ≥2/3 APPROVED; full gates green; docs updated |

## 4. Dependency graph (mermaid)

```mermaid
graph TD
    S0["S0 Phase-2 spec"] --> P1["P1 voice B1+B2"] & P2["P2 schedule B3"] & P3["P3 guard B4 + recorder B5"] & P4["P4 functional web app"]
    P1 & P2 & P3 & P4 --> R1["P5 council R1 x3<br/>adversarial"]
    R1 --> FIX["manager fixes blockers"]
    FIX --> R2["P6 council R2 x3<br/>verify own blockers"]
    R2 --> ACC["final acceptance<br/>tests + Playwright + screenshots"]
```

## 5. Wave plan (session scheduling)

| Wave | Parallel sessions | Gate before next |
|---|---|---|
| 1 | S0 done; P1, P2, P3, P4 in parallel | all four deliverables land, tests green |
| 2 | council-1 + council-2 + council-3 (different models) | unanimous BLOCKED or real findings |
| 3 | manager fixes | every blocker has evidence |
| 4 | council R1/R2 reviewers (fresh contexts) | ≥2/3 APPROVED |
| 5 | manager acceptance + doc updates | all gates green |

## 6. Completion ledger (honest)

| Metric | Previous session end | This session start |
|---|---|---|
| Phase-1 tasks | 8/8 done, 3/3 APPROVED | unchanged |
| Known bugs fixed | 0 of 5 | 0 of 5 (target 5/5) |
| Next feature | none | none (target: both PARTIAL gaps + web app) |
| New spec | n/a | S0 authored |

**Completion at authoring: 1 of 7 tasks (S0 only ≈ 1.5/10).**

**Current status (final): 7 of 7 tasks complete.** All five bugs B1–B5 fixed with regression tests (**81/81 green**), both PARTIAL features delivered, functional web app built and Playwright-verified. Council round 1 returned three BLOCKED reports (F-P1-1..3, F-P2-1..3), plus a late F-P3-1/F-P3-2 rewrite; all real blockers were fixed with evidence. Council round 2: **3/3 unanimous APPROVED**. Final gates: 81/81 tests, check-refs 0 unreachable, `--doctor` PASS, real Tk + web-app screenshots verified. See `docs/COUNCIL_REVIEW_PHASE2.md` and the acceptance report appendix in `docs/ACCEPTANCE_REPORT.md`.

## 7. Non-goals

- No commit/push (AGENTS.md hard red line #1).
- No governance file edits (`AGENTS.md`, `.agent-gate.conf`, `.github/**`, `scripts/pre-merge-check.sh`, `scripts/new-slice.sh`).
- No re-authoring of phase-1 workbench/manuals — update them only.
- No replacement of the Tk app — web app is additive.

## 8. Residuals carried in (must be closed or explicitly re-declared)

- `docs/ACCEPTANCE_REPORT.md` §7 lists all five residuals; this spec converts them to tasks P1–P3.
- Product manual PARTIAL markers (rows 4, 6) must be updated to reflect actual delivery once P1/P2 land.
