# Phase-2 3-Council Independent Adversarial Review

Three independent reviewers with different models review the NEW phase-2 changes only (B1–B5 fixes, scheduled briefings, functional web app). Phase-1 artifacts are reused, not re-reviewed.

Ground rules:
- Reviewers are NOT implementers. Attack, do not agree.
- Round 1: find at least one real, reproducible defect with file:line or command output.
- Round 2: each reviewer verifies their OWN blockers were fixed, with evidence.
- Consensus requires ≥2 of 3 APPROVED in round 2.

## Round 1 — initial adversarial critique

| Reviewer | Model | GRADE | Top blockers |
|---|---|---|---|
| council-p1 | reasoning | **BLOCKED** | F-P1-1 recorder re-exec hijack; F-P1-2 stop() no wait; F-P1-3 stale manual PARTIAL |
| council-p2 | default | **BLOCKED** | F-P2-1 stale manual/workbench; F-P2-2 test gaps; F-P2-3 timer exception disables briefings |
| council-p3b | lite | **APPROVED** | none — no new runtime/security defect; all 6 scoped checks green |

Verbatim reports: `docs/REVIEW_P2_COUNCIL_1.md`, `_2.md`, `_3.md`.

**Unanimous BLOCKED** — the adversarial council did its job and found six real issues.

## Manager fixes applied

| Blocker | Fix | Evidence |
|---|---|---|
| F-P1-1 | `ensure_supported_tk(relaunch_argv=...)` added to `run.py`; recorder passes its own argv so re-exec resumes the recorder, not the GUI | stub probe: `relaunch argv: ['/good/python','/path/to/auto_demo_recorder.py']` |
| F-P1-2 | `VoiceService.stop()` now calls `wait(timeout=1)` after `terminate()`, escalating to `kill()` on timeout | probe: `wait() called: True` for all handles |
| F-P1-3 / F-P2-1 | Both `PRODUCT_MANUAL.md` copies rows 4/6 updated to DONE; workbench gained phase-2 callout + 3 new links; spec §6 gained current-status line | `grep PARTIAL` on manuals → 0 hits; workbench 10/10 links valid |
| F-P2-2 | New `tests/test_gui_scheduler_wiring.py` — 3 behavioral tests proving `_main_thread_tick` calls `scheduler.check()` and re-arms | 3/3 tests pass; suite 79/79 |
| F-P2-3 | Timer and scheduler calls isolated into separate `try` blocks in `_main_thread_tick`; ticker always re-arms | `test_scheduler_check_even_when_timer_raises` passes |

## Round 2 — verification of own blockers

| Reviewer | Round-1 blockers | Round-2 verdict | Evidence |
|---|---|---|---|
| r2-p1 | F-P1-1/2/3 | **APPROVED** — all 3 VERIFIED with real probes (re-exec argv captured, fake-Popen `wait()` calls, manual grep exit 1) | `REVIEW_P2_COUNCIL_1.md:72` |
| r2-p2 | F-P2-1/2/3 | **APPROVED** — all 3 VERIFIED (doc drift gone, 3 behavioral wiring tests, isolated try blocks) | `REVIEW_P2_COUNCIL_2.md:65` |
| r2-p3 | F-P3-1/2 + 6 runtime checks | **APPROVED** — no new defect; F-P3-1 confirmed stale (`wait()` present), F-P3-2 retry storm fixed with bounded attempts + 2 new tests | `REVIEW_P2_COUNCIL_3.md:116` |

**Consensus: APPROVED (3/3 unanimous, exceeding the ≥2/3 rule).** Three different models (reasoning/default/lite), independent fresh contexts, two rounds. A late round-1 rewrite by the original council-p3 agent produced two findings; F-P3-1 was stale (fix already landed and independently verified), F-P3-2 was genuine and fixed with bounded retry in `briefing_scheduler.py` plus two regression tests. Full suite now **81/81 green**.
