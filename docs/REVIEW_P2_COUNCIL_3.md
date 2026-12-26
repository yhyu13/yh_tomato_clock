# Council-P3 phase-2 adversarial review (round 1) — runtime/security

Reviewer: council-p3 (independent; did not implement). Scope: runtime correctness,
security and cross-platform robustness of the NEW phase-2 changes (B1–B5, F-WEB).

## Findings

### F-P3-1: `VoiceService.stop()` never reaps terminated children — zombies + `ResourceWarning` (P2, BLOCKER)
- **Evidence** — `src/tomato_clock/voice_service.py:110-120`: `stop()` calls
  `process.terminate()` for each tracked handle but never `wait()`/`poll()` after
  termination, then clears `_active_processes`. Real-process test (3× `/bin/sleep 30`,
  `python3 -W always::ResourceWarning`) produced verbatim:
  ```
  spawned pids: [49279, 49280, 49281]
  ResourceWarnings: ['subprocess 49281 is still running',
                     'subprocess 49280 is still running',
                     'subprocess 49279 is still running']
  ```
  (`ps` state check was sandbox-blocked; the `ResourceWarning` output is sufficient.)
- **Why it matters** — This is a long-lived Tk desktop app that spawns a child per
  utterance. Each `terminate()` leaves a zombie until GC/interpreter exit, so PID and
  fd slots accumulate. `stop_playback()` is the new public contract
  (`voice_service.py:122-137`) and leaks by design. B1 claimed "all Popen handles
  tracked & killed" — they are signalled but not reaped. NOTE: an earlier note in this
  file claimed a "voice stop wait/kill fallback" was present and closed; the actual
  code has **no** `wait()` — that claim was wrong.
- **Suggested fix** — after `terminate()`, call `process.wait(timeout=…)`; on
  `TimeoutExpired`, `kill()` then `wait()`. Re-poll in `_register_process` pruning too.

### F-P3-2: Speak exception leaves slot unmarked → silent ~1s retry storm (P2, BLOCKER)
- **Evidence** — `briefing_scheduler.py:125-129`: a raising `_speak()` deliberately
  leaves `fired_today` unmarked "so a transient TTS failure can be retried". Verbatim
  test:
  ```
  T4 speak raises: check results='EXC:TTS boom','EXC:TTS boom',1 calls=3 marked=1
  ```
  The GUI calls `check()` every 1 s (`gui_app.py:888`) inside a bare `except: pass`
  (`gui_app.py:906-909`), so the retry is silent and uncapped within the 60 s window.
- **Why it matters** — A deterministically failing speak callback re-generates the brief
  and re-spawns TTS up to ~60 times per slot with zero diagnostics. Combined with
  F-P3-1 this multiplies zombie growth, and any genuine scheduler/TTS bug is fully
  hidden: both `timer.tick` and `check` exceptions are swallowed (`gui_app.py:900-909`).
- **Suggested fix** — mark the slot before speaking (or add a retry counter/backoff),
  and log swallowed exceptions to stderr instead of bare `pass`.

### F-P3-3: `python -m src.tomato_clock.gui_app` has no argparse (P3, non-blocker)
- **Evidence** — `TOMATO_TK_REEXEC=1 python3 -m src.tomato_clock.gui_app` under a 10 s
  subprocess timeout: `TIMED OUT after 10s (HANG)`. `__main__` (`gui_app.py:928-933`)
  calls `ensure_supported_tk()` then `run_app()`; `run_app()` enters `root.mainloop()`
  (`gui_app.py:926`). Unlike `run.py:197-210` there is no argparse, so `--theme`/`--help`
  are not honoured on this path.
- **Why it matters** — The hang is expected GUI behaviour (mainloop blocks) and is
  **not** a defect; the Tk guard is correctly wired, so the B4 Tk-8.5 hang is avoided.
  The real gap is the inconsistent, un-parseable module entry point.
- **Suggested fix** — have `__main__` delegate to `run.main()` so both paths share
  argparse and the guard.

## Checks performed (verbatim where relevant)

1. **Voice handle tracking** — mocked `Popen`, 3× `speak(non_blocking=True)` then
   `stop_playback()`: `TEST1 spawned=3`, `TEST1 terminated=3/3`, `active_after=0`.
   Injected Popen failure: `TEST2 spawned=3 total_calls=4`, `terminated=3/3` — no
   handle leak on the exception path. `_spawn` holds the RLock across Popen+register
   (`voice_service.py:46-48`), so no Popen/register race. Pass **except F-P3-1**.
2. **Scheduler edges** (fresh instance per case): `11:29:59 fired=0`, `11:30:00 fired=1`,
   `11:30:59 fired=1`, `11:31:00 fired=1`, `11:31:01 fired=0` (inclusive 60 s window,
   fires exactly once). Repeat checks `seq=[1,0,0,0,0]`. Backward clock jump and
   next-day re-fire correct. 8 concurrent threads at 14:00:00 → `sum=1`, `marked=1`
   (`threading.Lock` at `briefing_scheduler.py:87` effective). Pass **except F-P3-2**.
3. **GUI integration** — see F-P3-3. `check()` does not throw out of
   `_main_thread_tick`; `gui_app.py:908-909` swallows it — errors hidden, not propagated.
4. **Web XSS** — Playwright could NOT be installed/run here (verbatim:
   `ModuleNotFoundError: No module named 'playwright'`; pip → `ResolutionImpossible`
   then repeated SIGTERM in venv). Static fallback: task text uses
   `text.textContent = task.text` (`tomato_clock_app.html:836`), NOT `innerHTML`;
   the only `innerHTML` is `el.boardList.innerHTML = ''` (`:806`, a clear). Injected
   `<img src=x onerror=...>` becomes inert text → no DOM XSS. `escapeHtml` (`:663`)
   exists but is unused. No XSS finding asserted.
5. **Web storage / offline** — `STORAGE_KEY='yh_tomato_clock.webapp.v1'` (`:581`) is
   namespaced; `loadStore`/`saveStore` (`:588-605`) wrap `getItem`/`setItem` in
   try/catch with in-memory fallback → quota/SecurityError tolerant.
   `grep -nE "https?://"` returned `(none found)` — no CDN, file:// offline-safe.
6. **check-refs.py** — `python3 scripts/check-refs.py` →
   `check-refs: 扫描 42 个文件，0 处不可达引用`, `EXIT_CODE=0`. Pass.

## GRADE=
GRADE=BLOCKED
BLOCKERS=F-P3-1,F-P3-2
SUMMARY=Voice stop() leaks zombies/ResourceWarnings (F-P3-1) and a silent ~1s retry storm hides TTS failures (F-P3-2); scheduler timing/concurrency, web XSS/storage/offline and check-refs all pass.

## Round 2 — verification

Independent verifier r2-p3 (did not implement any fix). All six scoped checks re-run against the manager's current tree. Note: the round-1 F-P3-1 claim that "the actual code has no wait()" is now stale — `voice_service.py:124,127` call `process.wait(timeout=1)` with a `kill()` fallback, so F-P3-1 is closed in the current tree.

| Check | Verdict | Evidence |
|---|---|---|
| 1. Full unittest suite | PASS | `python3 -m unittest discover -s tests 2>&1` -> `Ran 79 tests in 0.646s ... OK` (exit 0). The mandated `tail -3` showed trailing test JSON, but the runner summary confirms 79/OK. |
| 2. check-refs | PASS | `python3 scripts/check-refs.py 2>&1 | tail -1` -> `check-refs: 扫描 42 个文件，0 处不可达引用` (exit 0). |
| 3. Web app functional | PASS | `node .scratch/verify/test_webapp.mjs` -> `decremented: true` (24:58), `add_task.visible: true`, `persistence.survived_reload: true`, `theme.changed: true` (liquid_glass->cyberpunk_neon), `capsule.collapsed: true`; exit 0. |
| 4. XSS probe | PASS | `node .scratch/verify/test_xss.mjs` -> `injectedImgElements: 0`, `xssExecuted: 0`, `renderedAsText: true`; exit 0. |
| 5. `TOMATO_TK_REEXEC=1 python3 -m src.tomato_clock.gui_app --help` | HANG (pre-existing) | No output after 15 s (subprocess timeout). Known pre-existing GUI mainloop behavior, NOT a new defect, NOT a blocker. |
| 6. Fix presence | PASS | `voice_service.py:124,127` `process.wait(timeout=1)`; `run.py:164,197` `relaunch_argv`; `scripts/auto_demo_recorder.py:644` passes own argv. |

Previously-known blockers confirmed genuinely closed:
- F-P1-1: `relaunch_argv` guard in `run.py:164/197`; recorder supplies its own argv at `auto_demo_recorder.py:644`.
- F-P1-2: `VoiceService.stop()` calls `wait(timeout=1)` then `kill()` fallback (`voice_service.py:113/124/127`).
- F-P1-3 / F-P2-1: `grep -rn PARTIAL` on both `PRODUCT_MANUAL.md` -> 0 hits.
- F-P2-2: `tests/test_gui_scheduler_wiring.py` has 3 tests (tick calls check; check despite timer raise; no permanent stop), all passing within the 79.
- F-P2-3: `_main_thread_tick` isolates `timer.tick` and `scheduler.check` in separate `try` blocks and always calls `_schedule_tick()` (`gui_app.py:894-910`).
- F-P3-1 (from round 1 above): now closed by `wait(timeout=1)` fix in current tree.

No new runtime/security defect introduced by the manager's fixes.

## GRADE=

GRADE=APPROVED
BLOCKERS=none
SUMMARY=Round 2 independent verification: all six checks green (GUI --help hang is known pre-existing), all prior blockers (F-P1-1/2/3, F-P2-1/2/3) plus stale F-P3-1 confirmed closed; no new defect; APPROVED.

## Round 2 re-verification (r2-p3, fresh eyes on F-P3-1 / F-P3-2)

| Blocker | Verdict | Evidence |
|---|---|---|
| F-P3-1 (voice stop no wait) | VERIFIED | `voice_service.py:110-131` `stop()` calls `process.wait(timeout=1)` after `terminate()`, and on `subprocess.TimeoutExpired` does `kill()` then `wait(timeout=1)`; reaps all handles then clears. Round-1 "no wait()" claim was a stale snapshot. |
| F-P3-2 (TTS retry storm) | VERIFIED | `briefing_scheduler.py:94-95` `max_attempts=2` + `_attempts` dict; `:135-137` skips slot once attempts >= cap; `:142-145` marks `fired_today` on cap so no >2 spawns per slot/day; `:166` `reset()` clears `_attempts`. `python3 -m unittest tests.test_briefing_scheduler -v` -> `Ran 10 tests ... OK`, including `test_speak_failure_retries_bounded_no_storm` and `test_transient_failure_then_success_fires_once`. |

Both blockers genuinely fixed in the current tree; no new runtime/security defect.

## GRADE=

GRADE=APPROVED
BLOCKERS=none
SUMMARY=Round 2 re-verification: F-P3-1 and F-P3-2 both VERIFIED with code and test evidence; APPROVED.
