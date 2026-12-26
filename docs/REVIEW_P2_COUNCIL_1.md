# Council-P1 phase-2 adversarial review (round 1)

Reviewer: council-p1 (independent, did not implement any phase-2 change).
Canonical contract: `docs/SPEC_PHASE2.md`. Scope: NEW phase-2 changes only.

## Findings

### F-P1-1: Tk guard re-exec hijacks the demo recorder into `run.py` — B5 fix is non-functional on the exact Tk 8.5 target it claims to fix
- Severity: P1
- Evidence: `scripts/auto_demo_recorder.py:637-641` adds `ensure_supported_tk()` to `main()` (confirmed phase-2 addition via `git diff scripts/auto_demo_recorder.py`). `run.py:189-193` hardcodes the re-exec argv to `[interpreter, str(Path(__file__).resolve()), *sys.argv[1:]]` — `Path(__file__)` inside `run.py` is always `run.py`, never the recorder. Verbatim stub output:
  ```
  === Simulate unsupported Tk (8.5) + guard re-exec ===
  [tomato-clock] Tk 8.5 unsupported; re-executing with /fake/python3.13 (Tk 8.6).
  execve target argv: ['/fake/python3.13', '/Users/hangyu5/Documents/Gitrepo-AI/yh_tomato_clock/run.py']
  repo run.py path:  /Users/hangyu5/Documents/Gitrepo-AI/yh_tomato_clock/run.py
  RECORDER launched? False
  GUI run.py launched? True
  ```
  `tests/test_guard_integration.py:67-84` only AST-checks that `ensure_supported_tk()` appears in `main()`; it never exercises the re-exec path, so it passes while the behavior is broken.
- Why it matters: On macOS system Python (Tk 8.5.9) — precisely the environment B5 targets — `python scripts/auto_demo_recorder.py` calls the guard, `os.execve` replaces the process with `python run.py`, and `run.py:208-210` opens the interactive GUI (`run_app`) instead of recording any demo frame. The recorder never produces `frame_*.svg` / `demo_player.html` / `demo_manifest.json`. The user sees a GUI window and no demo artifacts. This is the "P3 residual 1" mislaunch, still present.
- Suggested fix: Pass the original entry point into the guard, e.g. `ensure_supported_tk(relaunch_argv=[sys.executable, os.path.abspath(__file__), *sys.argv[1:]])`, and have `run.py` honor it; in `auto_demo_recorder.py:main()` supply the recorder script path so re-exec resumes the recorder, not `run.py`. Add a test that patches `os.execve` and asserts the recorder path is in argv (not merely that `ensure_supported_tk()` is called).

### F-P1-2: `stop()` / `stop_playback()` return while the child process is still alive; no `wait()` or `kill()` fallback
- Severity: P2
- Evidence: `src/tomato_clock/voice_service.py:110-120` — `stop()` calls `process.terminate()` then clears `_active_processes` and returns; no `process.wait()`, no `kill()` after a grace period, and `_register_process` (`:33-35`) only prunes already-exited handles. Verbatim probe output:
  ```
  spawned pid 49214
  immediately after stop(): poll() = None (None means still alive)
  after 0.3s:          poll() = -15
  returncode = -15 | wait() = -15
  => stop() returned while process still alive; no wait()/kill() fallback in source
  ```
  `tests/test_voice_service.py:41-51,65-66,100-102` use `_FakeProcess` whose `terminate` is a `MagicMock`; they assert only that `terminate` was called, never that the process actually exited.
- Why it matters: The public contract `stop_playback()` (`:122-137`) promises "Stop all audio playback started by this service." In practice the SIGTERM is asynchronous — a `sleep 60` child was still alive (`poll() is None`) when `stop()` returned. A subsequent `speak()` (e.g. `_toggle_timer` at `gui_app.py:765`) can begin before the previous `say`/`afplay` dies, so two audio streams overlap. Dropping the `Popen` references without `wait()` also relies on `Popen.__del__` for reaping, leaving zombies if any traceback/observer retains a reference.
- Suggested fix: In `stop()`, after `terminate()`, call `wait(timeout=1)` per process; on `TimeoutExpired` call `kill()` then `wait()`. Wrap each in the existing `try/except`. Update `_FakeProcess` in tests to model `wait()` so the regression is caught.

### F-P1-3: Product manual still advertises B2/B3 as PARTIAL/"not implemented" — phase-2 spec explicitly requires these markers be updated
- Severity: P2
- Evidence: `docs/SPEC_PHASE2.md:84` — "Product manual PARTIAL markers (rows 4, 6) must be updated to reflect actual delivery once P1/P2 land." Yet `PRODUCT_MANUAL.md:40` and `docs/PRODUCT_MANUAL.md:40` still say "`stop_playback()` 公开接口未提供（当前为内部 `stop()`）… PARTIAL", and `:42` still says "11:30/14:00/18:30 目前仅为 `BriefingType` 枚举注释，尚未实现自动定时触发… **自动定时为 PARTIAL / 未实现**". The code now provides both (`voice_service.py:122-137`, `briefing_scheduler.py:40-146`, `gui_app.py:112,899-904`).
- Why it matters: The canonical contract's own residual-closure requirement is unmet. Any user or downstream agent reading the manual will conclude the public stop API and the scheduled briefings do not exist and will not use them — the exact opposite of the delivered behavior. This is a false negative status claim in a governance-facing document.
- Suggested fix: Update rows 4 and 6 in both `PRODUCT_MANUAL.md` and `docs/PRODUCT_MANUAL.md` to state that `stop_playback()` is public and the three daily slots are auto-fired by `BriefingScheduler` from `AgentTomatoApp._main_thread_tick`, citing the new files/tests.

## Checks performed

- Read `docs/SPEC_PHASE2.md` in full; used it as the canonical contract and honored strict file ownership (only this review file written; no source/spec/manual/other-reviewer edits, no commit/push).
- Ran `python3 -m unittest tests.test_voice_service tests.test_briefing_scheduler tests.test_guard_integration -v` — all 16 tests pass. Confirmed the manager's tests are too shallow for F-P1-1 and F-P1-2.
- Voice (B1/B2): inspected `_active_processes`, `_lock` (RLock), `_spawn()` (spawn+register under one lock, so no spawn/unregistered race), `stop()`, `stop_playback()`. Confirmed `stop_playback()` delegates to `stop()`. Confirmed all Popen handles (fallback `say` and `afplay`) are registered. Found F-P1-2 (async terminate / no wait). No spawn-registration race found — the nested RLock in `_spawn`→`_register_process` correctly prevents `stop()` interleaving.
- Scheduler (B3): inspected `briefing_scheduler.py`, `briefing_engine.py` `SCHEDULED_BRIEFINGS` (`:18-22`: 11:30→MORNING, 14:00→NOON, 18:30→EVENING), `tests/test_briefing_scheduler.py`. Verified the 60s window: at 11:31:30 elapsed=90s >60s so it does NOT fire — this is intentional, explicitly asserted by `test_window_is_configurable` (`:102-112`), not a defect. `fired_today` is keyed by `(current.date(), slot)` so next-day reset works (`test_resets_next_day`). No DST double-fire: naive local `datetime.now()` + date-keyed markers give "once per local calendar day" as specified.
- Manager integration: verified `_main_thread_tick` (`gui_app.py:894-910`) calls `self.briefing_scheduler.check()` AFTER `self.timer.tick(1)` in the SAME `try` block. `TimerEngine.tick` early-returns when IDLE (`timer_engine.py:69-70`) but that does NOT skip the scheduler call — I explicitly checked this suspected bug and it is NOT present. The scheduler is wrapped in its own `try/except Exception: pass` so a TTS failure cannot kill the timer loop. Scheduler uses `datetime.now()` (real clock) as intended; no test injected clock in production.
- Guard (B4/B5): inspected `gui_app.py:928-934` `__main__` block — it inserts repo root into `sys.path`, imports `ensure_supported_tk`, calls it before `run_app()`. Verified via `tests/test_guard_integration.py` AST checks. Found F-P1-1 in the shared re-exec path. Verified `scripts/auto_demo_recorder.py:_safe_ui_pump` (`:31-45`) contains zero `.update()` calls (only `update_idletasks()` and bounded `after_idle()`), so the direct B5 hang is fixed — but the re-exec mislaunch defeats it on Tk 8.5.
- Web app: ran the manager's `node .scratch/verify/test_webapp.mjs` — verbatim output: timer 25:00→24:58, add_task visible, persistence survived_reload, theme liquid_glass→cyberpunk_neon (#0284C7→#00F0FF), capsule collapsed=true. Ran an additional inline Playwright probe: XSS payload `<img src=x onerror="window.__XSS=1">ALERTME` rendered as literal text (`globalSet:false`, `imgCount:0` — safe, uses `textContent`); delete task 1→0; theme `pro_studio` persisted across reload (`themeAfter:"pro_studio"`, `bodyTheme:"pro_studio"`); capsule expand true→false. No web-app defect found. Note: `escapeHtml()` at `tomato_clock_app.html:663` is defined but never called (grep count 1); this is dead code, not an exploitable XSS, so not raised as a blocker.
- Docs: `docs/SPEC_PHASE2.md` completion ledger (`:63-72`) is honest at authoring time ("1 of 7 tasks"), but `PRODUCT_MANUAL.md` rows 4/6 are stale — F-P1-3.

## GRADE=
GRADE=BLOCKED
BLOCKERS=F-P1-1,F-P1-2,F-P1-3
SUMMARY=Recorder guard re-execs into run.py (GUI) instead of the recorder on Tk 8.5 (P1); stop() returns before child death with no wait() (P2); product manual still claims B2/B3 are PARTIAL (P2).

## Round 2 — verification

Verifier: r2-p1 (independent round-2 verifier; did not implement any fix). Scope: verify only council-p1's own round-1 blockers (F-P1-1/2/3) with command evidence. Ownership: this file only; no source/spec/manual edits, no commit/push.

| Blocker | Verdict | Evidence |
|---|---|---|
| F-P1-1 | VERIFIED | Scoped stub (`run.current_tk_version='8.5.9'`, `run.select_interpreter` -> `('/good/python','8.6')`, `run.os.execve` captured) -> `execve argv: ['/good/python', '/path/to/auto_demo_recorder.py']`; `assert 'auto_demo_recorder.py' in argv[1]` PASS. `run.py:197` honors `relaunch_argv`; `scripts/auto_demo_recorder.py:644` `ensure_supported_tk(relaunch_argv=[_sys.executable, __file__, *_sys.argv[1:]])` passes recorder's own path. |
| F-P1-2 | VERIFIED | `grep -n 'wait(timeout'` -> `voice_service.py:124,127`. Fake-Popen probe: live handles h1/h2 `wait_calls=[1]`, `terminated=True`; already-dead handle skipped (`wait_calls=[]`). TimeoutExpired escalation probe: `wait_calls=[1,1]`, `killed=True` -> kill()+second wait() confirmed. |
| F-P1-3 | VERIFIED | `grep -n 'PARTIAL\|未提供\|尚未实现' PRODUCT_MANUAL.md docs/PRODUCT_MANUAL.md` -> exit 1 (zero hits). Both manuals rows 4/6 (`:40,:42`) now read "已实现（phase-2 B1+B2 修复并验证）" / "手动播报 + 自动定时均已实现（phase-2 B3 修复并验证）", cite `stop_playback()` public API and `BriefingScheduler` 11:30/14:00/18:30. |

Bonus: `python3 -m unittest discover -s tests 2>&1 | grep -E '^Ran |^OK'` -> `Ran 79 tests` / `OK` (79/79 green).

## GRADE=
GRADE=APPROVED
BLOCKERS=NONE
SUMMARY=All three round-1 blockers (F-P1-1 re-exec hijack, F-P1-2 stop() no wait, F-P1-3 stale manual) independently reproduced as fixed with command evidence; suite 79/79 OK. r2-p1 APPROVED.
