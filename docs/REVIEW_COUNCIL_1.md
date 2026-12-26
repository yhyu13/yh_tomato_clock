# Council-1 adversarial review (round 1)

## Findings

### F1-1: `check-refs.py` exits 1 — S5 acceptance criterion is unsatisfied
- Severity: P1
- Evidence: verbatim command output from repo root:
  ```
  $ python3 scripts/check-refs.py
  check-refs: 扫描 42 个文件，4 处不可达引用
    HANDOFF.md:13  路径不存在: src/tomato_clock/game_ideas.py
        引用: src/tomato_clock/game_ideas.py
    docs/USER_MANUAL.md:67  路径不存在: docs/start.sh
        引用: ./start.sh
    docs/USER_MANUAL.md:70  路径不存在: docs/start.sh
        引用: ./start.sh
    docs/USER_MANUAL.md:73  路径不存在: docs/start.sh
        引用: ./start.sh
    修法：改引用路径，或把确认属于外部仓的路径写进 .refcheck-ignore
  EXIT=1
  ```
  `docs/spec.md:53` (S5 AC) explicitly requires `check-refs.py` exit 0.
- Why it matters: this is a hard, machine-reproducible gate failure, not a style nit. The actual module is `src/tomato_clock/idea_rotator.py` (confirmed by `ls src/tomato_clock/`), and the three `./start.sh` links in `docs/USER_MANUAL.md` resolve against `docs/` where no such file exists. `docs/HANDOFF.md:13` is inside S3's edited file and propagates the same non-existent path. The acceptance report (`docs/ACCEPTANCE_REPORT.md:84`) nevertheless marks S2/S3/S5-adjacent work COMPLETE without recording this failure.
- Suggested fix: change `src/tomato_clock/game_ideas.py` → `src/tomato_clock/idea_rotator.py` in `HANDOFF.md:13` and `docs/HANDOFF.md:13`; change `./start.sh` → `../start.sh` in `docs/USER_MANUAL.md:67,70,73`; re-run `python3 scripts/check-refs.py` until exit 0. Do not add these to `.refcheck-ignore` — they are genuine in-repo paths.

### F1-2: Workbench completion numbers are internally inconsistent and stale
- Severity: P2
- Evidence:
  - `docs/speckit_workbench.html:259-265` renders "Live completion 4 / 10", `aria-valuenow="4"`, with note "honest verified: 1/10"; `:695` sets `authored = 4, verified = 1`.
  - `docs/speckit_workbench.html:349,354,359` marks S1, S2 and S3 as `IN PROGRESS` in the task registry, while `:615` lists all three as "DONE (authored)" and `:695` counts them in the 4/10 meter.
  - `docs/speckit_workbench.html:274` says "4 defects" and `:330` says "7 task rows"; current `docs/spec.md:23` adds D-05 and `docs/spec.md:54` adds task S6, so the canonical contract now has **5 defects and 8 task IDs**.
- Why it matters: `liaison/EXECUTION_CHECKLIST.md:22` instructs the liaison to compare the workbench percentage against `docs/spec.md` §6. The page presents a "Live" 4/10 meter whose own registry contradicts it, and omits the newly discovered D-05/S6 entirely. A reader cannot tell whether 4/10 or 1/10 is the authoritative figure.
- Suggested fix: add D-05 and S6 to the HTML, set the meter to a single authoritative value (e.g. authored 5/11, verified 1/11) and make registry statuses agree with the "done" list; or label the meter explicitly as "authored at spec time, not live".

### F1-3: PRODUCT_MANUAL falsely claims atomic JSON persistence
- Severity: P2
- Evidence: `PRODUCT_MANUAL.md:38` states "`BoardEngine` ... JSON 原子持久化". Actual `src/tomato_clock/board_engine.py:81-85` does `open(self.storage_path, "w")` followed by `json.dump(...)` — a direct in-place truncate-and-write with no temp-file/rename, no fsync, no lock.
- Why it matters: a crash or concurrent writer during `json.dump` leaves a truncated/corrupt `.scratch/board_data.json`; `_load()` (`board_engine.py:75-76`) swallows the parse error and silently resets the board to empty. The manual is the document users trust to decide whether their data is safe.
- Suggested fix: either implement true atomic save (write `.tmp` then `os.replace`) or change the manual wording to "JSON 文件持久化（非原子写入，异常时可能损坏）".

### F1-4: Handoff still advertises the discredited "43/43, 100%" result
- Severity: P2
- Evidence: `docs/HANDOFF.md:32` — "`tests/`: 7 个核心测试套件，共计 43 项测试，通过率 100%。" `docs/spec.md:15-23` and `docs/spec.md:112` state that the 43/43 claim was disproved, and `docs/ACCEPTANCE_REPORT.md:13-16` now reports 59 then 62 tests.
- Why it matters: this is precisely the "paper-green, actually-broken" failure mode the whole S5 session exists to eliminate, and it survives in the handoff document that the next engineer reads first (`PRODUCT_MANUAL.md:27` lists HANDOFF as step 5 of the reading order).
- Suggested fix: replace the 43/43 line with the current verified count and a pointer to `docs/ACCEPTANCE_REPORT.md`; keep the historical claim only if explicitly labelled "disproved".

### F1-5: D-05 fix leaves the literal `:memory:` artifact on disk; the regression test cannot detect it
- Severity: P2
- Evidence:
  - `src/tomato_clock/board_engine.py:56-80` now correctly special-cases `":memory:"` and skips `_load`/`_save`; `add_item` at `:97-103` suppresses duplicate (level, title). I confirmed the new behaviour in an isolated temp dir: no file created, 1 item retained.
  - But the polluted artifact still exists in the repo root:
    ```
    $ ls -la ':memory:'
    -rw-r--r-- 1 hangyu5 staff 12052 2026-12-18 21:58 :memory:
    ```
  - `tests/test_board_memory_mode.py:12-22` only asserts the sentinel file's **size is unchanged**; it passes even when the stale file is present, so it cannot prove "no literal file".
- Why it matters: `docs/spec.md:54` S6 AC requires `BoardEngine(":memory:")` to be "truly in-memory (no literal file)" and `docs/ACCEPTANCE_REPORT.md:47-72` declares D-05 FIXED. A stale 12 KB file named `:memory:` in the repo root is the exact physical symptom that D-05 was filed for, and the test gives false assurance.
- Suggested fix: delete the stale `:memory:` file from the repo root (it is generated data, not a user personal file) and strengthen the test to run in a fresh `tempfile.TemporaryDirectory()` with `os.chdir`, asserting `not os.path.exists(":memory:")`.

## Checks performed

- `python3 scripts/check-refs.py` → exit 1, 4 unreachable refs (F1-1).
- `python3 -m unittest discover -s tests -v` → `Ran 62 tests ... OK` (source fixes did not regress the suite).
- `python3 -m unittest tests.test_board_memory_mode -v` → 3/3 OK; `BoardEngine(":memory:")` in an isolated `/tmp` dir created no file; duplicate suppression confirmed (`first.id == second.id`).
- `python3 -c ... json.load(".scratch/board_data.json")` → now 6 items; `.scratch/board_data.backup.json` holds the old 68 items. Earlier, before the concurrent S6 fix, `:memory:` was 11,479→12,052 bytes and board_data.json had 68 items with 30 identical "跟agent对齐game idea" rows.
- `./start.sh --doctor` → exit 0, selected `/Users/hangyu5/.workbuddy/binaries/python/versions/3.13.12/bin/python3`, Tk 9.0.
- Reviewed `run.py:35-192`: sentinel `TOMATO_TK_REEXEC=1` is set before `os.execve`; a re-exec into the same broken interpreter is impossible because `select_interpreter` probes and rejects it, and the sentinel bounds any unexpected loop. `os.execve(interpreter, [interpreter, ...], env)` is correct on macOS and list-args handle paths with spaces. No defect found.
- Reviewed `gui_app.py:519-540`: `_schedule_tick` recurses via `root.after(1000, _main_thread_tick)`, `_main_thread_tick` returns early when `self.running=False`, and both `after` and `timer.tick` are wrapped so a torn-down root cannot raise into Tk. No worker thread calls `after` any more; `TimerEngine` emits synchronously. No defect found.
- Reviewed `gui_app.py:37-49` and `scripts/auto_demo_recorder.py:37`: `apply_theme()` runs after `_setup_ui()` on both `auto_start_ticker=True/False` paths; `set_window_alpha` is guarded by try/except. No crash path found.
- Checked `docs/speckit_workbench.html` 7 `href` targets with a Python resolver: all 7 exist (`spec.md`, `PROMPT_PRO.md`, `USER_MANUAL.md`, `TECHNICAL_MANUAL.md`, `HANDOFF.md`, `demo/mg_showcase_video.html`, `demo/fancy_gui_studio.html`); no external CDN JS. Links are fine; only the completion numbers are stale (F1-2).
- Checked `PRODUCT_MANUAL.md` and `docs/PRODUCT_MANUAL.md` are byte-identical (`cmp -s`); found the atomic-persistence falsehood (F1-3).
- Read `liaison/README.md`, `liaison/EXECUTION_CHECKLIST.md`, `docs/PROMPT_PRO.md`, `docs/COUNCIL_REVIEW.md`, `docs/ACCEPTANCE_REPORT.md`; noted `liaison/EXECUTION_CHECKLIST.md:29` refers to "steps 0→8" while `PRODUCT_MANUAL.md` §三 has steps 1–8 (minor, not blocker).

## GRADE=
GRADE=BLOCKED
BLOCKERS=F1-1
SUMMARY=62/62 tests pass and the S1/S6 code fixes hold up, but `check-refs.py` still exits 1 on four broken links, violating the explicit S5 acceptance criterion; secondary issues are stale/inconsistent workbench numbers, a false "atomic persistence" claim, a resurrected 43/43 claim, and a leftover `:memory:` artifact.

---

## Round 2 — verification

Independent re-check of my own round-1 blockers (F1-1..F1-5). No source/spec/manual was modified by this reviewer.

| Blocker | Verdict | Evidence (verbatim command output / file:line) |
|---|---|---|
| F1-1 | VERIFIED | `$ python3 scripts/check-refs.py` → `check-refs: 扫描 42 个文件，0 处不可达引用`, `EXIT=0`. `HANDOFF.md:13` and `docs/HANDOFF.md:13` both now read `src/tomato_clock/idea_rotator.py`. `docs/USER_MANUAL.md:67,70,73` now use `../start.sh` (`:67` "项目根目录提供了便捷启动器 `../start.sh`"; `:70` `../start.sh`; `:73` `../start.sh --list`). |
| F1-2 | VERIFIED | `docs/speckit_workbench.html`: 5 defect cards (`D-01` :282, `D-02` :287, `D-03` :292, `D-04` :297, `D-05` :301-305); 8 task rows (`S0,S1,S2,S3,S4-R1,S4-R2,S5,S6` at :352-390, `S6` :386-390); headline meter `aria-valuemax="8" aria-valuenow="5"`, `5 / 8`, width 62.5% (:259-264); `:399` note "spec §3 enumerates 8 tracked task IDs (S0–S6); 5 DONE"; JS at :725-740 derives meter from table (5 `.st.done` / 8 rows → 5/8, consistent). No live 4/10 meter — remaining "4/10 … 1/10" text (:270, :703) is explicitly labelled *previous session*, historical context only. Both inline SVGs include S6: dependency graph node `S6 · Fix D-05` (:525-530) and Gantt bar `S6 · done` (:623-625). |
| F1-3 | VERIFIED | `src/tomato_clock/board_engine.py::_save` (:78-96) now: `tmp_path = f"{self.storage_path}.tmp"` (:89), `open(tmp_path, "w")` (:90), `f.flush()` (:94), `os.fsync(f.fileno())` (:95), `os.replace(tmp_path, self.storage_path)` (:96). Grep of all `open(` calls in the file shows only a read at :70 (`open(self.storage_path, "r")`) and the tmp write at :90 — no direct `open(self.storage_path, "w")` truncate-and-write remains. |
| F1-4 | VERIFIED | `HANDOFF.md:32` and `docs/HANDOFF.md:32` both now read `tests/: 10 个核心测试套件，共计 62 项测试，通过率 100%（S5 实测 Ran 62 tests ... OK）`. No `43/43` claim remains in either file. Full suite re-run: `Ran 62 tests in 0.628s` / `OK` / exit 0. |
| F1-5 | VERIFIED | `ls -la ':memory:'` → `ls: :memory:: No such file or directory` (repo root); `ls docs/':memory:'` → also absent. `$ PYTHONPATH=. python3 -m unittest tests.test_board_memory_mode -v` → `Ran 3 tests in 0.001s` / `OK` (all 3 pass). Adequacy of the test (council-3's "size unchanged" concern): `tests/test_board_memory_mode.py:13-22` records `before` from the CWD sentinel. In the now-clean state `before=None`, so any file re-creation yields `after=<int>` and `assertEqual(after, before)` fails — simulation in an isolated temp dir confirmed `before=None, after=100 → assertion False`, i.e. the regression IS caught. It is weaker than the ideal fresh-`TemporaryDirectory()` + `assert not os.path.exists`, and would be fooled only if a same-size stale sentinel were deliberately reintroduced, but that condition does not hold; adequate as-is. |
| Bonus (cross-check F3) | VERIFIED | `$ PYTHONPATH=. python3 .scratch/verify/probe_f3_themes.py` → `TOTAL CHANGED: 15 / 15`, `REQUIRED-CHECK missing: NONE — all required widgets change`. (Trailing `Error: AudioFileOpen failed ('wht?')` is a headless-audio warning, probe exit 0.) |

F1-1: VERIFIED
F1-2: VERIFIED
F1-3: VERIFIED
F1-4: VERIFIED
F1-5: VERIFIED

GRADE=
GRADE=APPROVED
BLOCKERS=none
SUMMARY=All five council-1 round-1 blockers independently verified fixed: check-refs exits 0 with 0 unreachable refs, workbench rebuilt with 5 defects/8 tasks/5-of-8 meter and S6 in both SVGs, _save is atomic (tmp+fsync+os.replace), both handoffs advertise 62 tests, and the :memory: artifact is gone with a regression test that catches re-creation in the clean state.
