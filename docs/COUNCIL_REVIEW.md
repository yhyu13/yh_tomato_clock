# 3-Council Independent Adversarial Review

Three independent reviewers with **different models** (reasoning / default / lite) reviewed the same artifacts in fresh contexts, per `docs/spec.md` S4. Round 1 produced real blockers. The manager fixed them. Round 2 verifies.

Ground rules (encoded in dispatch prompts):
- Reviewers are **not** the implementers. Their job is to attack, not agree.
- Round 1: find at least one real defect; no rubber-stamping.
- Round 2: verify whether **their own** round-1 blockers were fixed, with evidence.
- Consensus requires **≥2 of 3** reviewers to say APPROVED in round 2.

---

## Round 1 — initial adversarial critique (complete)

Verbatim reviewer reports:
- `docs/REVIEW_COUNCIL_1.md` (council-1, model=reasoning)
- `docs/REVIEW_COUNCIL_2.md` (council-2, model=default)
- `docs/REVIEW_COUNCIL_3.md` (council-3, model=lite)

| Reviewer | GRADE | Top blockers |
|---|---|---|
| council-1 | BLOCKED | F1-1 check-refs exit 1; F1-2 workbench counts; F1-3 false atomic claim; F1-4 stale 43/43; F1-5 stale `:memory:` |
| council-2 | BLOCKED | F2-1 council not yet delivered (timing artifact); F2-2 check-refs; F2-3 S6 missing from graphs; F2-4 denominator conflict; F2-5 product manual omissions |
| council-3 | BLOCKED | F3-1 only 7/57 widgets themed; F3-2 hardcoded reverts; F3-3 false Linux claim; F3-4 guard import order; F3-5 stale data; F3-6 voice fallback handle race |

**Unanimous BLOCKED** — which is exactly what an adversarial council should produce when real defects exist.

---

## Manager fixes applied in response

| Blocker | Fix | Evidence |
|---|---|---|
| F1-1 / F2-2 | `game_ideas.py`→`idea_rotator.py` in HANDOFF copies; `./start.sh`→`../start.sh` in docs/USER_MANUAL.md | `check-refs.py`: 0 unreachable refs |
| F1-2 / F2-3 / F2-4 | Workbench rebuilt with S6, D-05, 5/8 honest accounting | `docs/speckit_workbench.html` 44,127 bytes; 7/7 links; headless screenshot 836 KB |
| F1-3 | `BoardEngine._save()` now writes temp + `os.replace` + `fsync` | `src/tomato_clock/board_engine.py:78` |
| F1-4 | Both HANDOFF copies updated to 62 tests | `grep -n "62"` in HANDOFF.md |
| F1-5 / F3-5 | Stale `:memory:` file removed; dedup + in-memory regression tests added | `ls :memory:` → no such file; 62 tests OK |
| F2-5 | Product manual rows 4 & 6 now mark `stop_playback()`, scheduled briefings as PARTIAL | Both PRODUCT_MANUAL copies |
| F3-1 / F3-2 | Recursive widget theming; all runtime handlers use theme colors | `probe_f3_themes.py`: 15/15 named widgets change; 56/57 full tree; screenshots `caf_pro_studio.png` |
| F3-3 | HANDOFF OS claim corrected to macOS-only complete support | `HANDOFF.md:39` |
| F3-4 | `run_app` import deferred until after `ensure_supported_tk()` | `run.py:195-209` |

**Not fixed (declared residual, not hidden)**:
- F3-6 voice fallback Popen handle race — documented in product manual, deferred to next session.
- `python -m src.tomato_clock.gui_app` bypasses the guard — deferred.
- `scripts/auto_demo_recorder.py` still calls `root.update()` — safe via launcher routing, deferred.

---

## Round 2 — verification of own blockers

Each round-2 reviewer verified **their own** round-1 blockers with fresh eyes and command evidence. Verbatim tables are appended to the individual report files.

| Reviewer | Own blockers | Verdict | Key evidence |
|---|---|---|---|
| council-1 (reasoning) | F1-1..F1-5 all VERIFIED | **APPROVED** | `check-refs.py` 0 unreachable refs; workbench 5 cards/8 rows/5/8 meter; `_save()` temp+fsync+os.replace; both HANDOFF copies say 62 tests; `ls :memory:` fails. `REVIEW_COUNCIL_1.md:81-103` |
| council-2 (default) | F2-1,F2-2,F2-3,F2-4,F2-6 VERIFIED; F2-5 ACCEPTED RESIDUAL | **APPROVED** | First round-2 verifier hit an 86-min infra stream timeout (no verdict); re-dispatched `r2-council-2b` with scoped commands: `check-refs.py` 0 dead refs, spec:70 `S5 --> S6`, spec:116 retires 10/4 denominator, BoardEngine() 6 items. `REVIEW_COUNCIL_2.md:79-95` |
| council-3 (lite) | F3-1..F3-5 VERIFIED; F3-6 ACCEPTED RESIDUAL | **APPROVED** | `probe_f3_themes.py` 15/15 + `probe_f3_full_tree.py` 56/57, 0 residual Nord; F3-2 state colors themed; macOS-only claim; `run.py` lazy import; `ls :memory:` fails / 6 unique items. `REVIEW_COUNCIL_3.md:54-68` |

**Consensus: APPROVED (3/3 unanimous, exceeding the ≥2/3 rule).** Three different models (reasoning/default/lite), three independent fresh contexts, two rounds. The largest defect (F3-1, 7/57 → 56/57 themed widgets) was independently probed, not rubber-stamped. The only non-VERIFIED items are explicitly documented residuals (F2-5, F3-6) that are **not** silently claimed done.

**Accepted residuals (explicitly documented, not hidden)**:
- F3-6 voice fallback Popen handles are discarded, so `stop()` cannot kill `say` subprocesses; no Lock around `current_process`. Still a real defect → next session.
- `python -m src.tomato_clock.gui_app` bypasses the `run.py` Tk guard.
- `scripts/auto_demo_recorder.py` still calls `root.update()` (safe when launched via the vetted launcher; unsafe under direct Xcode Python).
