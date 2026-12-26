# Council-3 adversarial review (round 1) — runtime/security/robustness

Independent adversarial review. I did not implement anything. All findings below were reproduced by running code, not by reading alone. Note: `src/tomato_clock/board_engine.py` was modified concurrently during this review (mtime 21:58:37 vs 21:52 for the other sources); I re-read and re-tested the current version, so D-05 findings reflect the post-S6 state.

## Findings

### F3-1: "Liquid Glass theme system" skins only 7 of 57 widgets — 50 stay hardcoded Nord colors (P1 / BLOCKER)
- **Evidence**: Constructed `AgentTomatoApp(auto_start_ticker=False)`, walked all `root.winfo_children()` recursively (57 widgets), and called `apply_theme()` for each of the 4 themes. Only 7 widgets changed `bg`/`fg` across themes: `top_bar`, `capsule_bar`, `main_container`, `left_pomo_frame`, `status_badge`, `time_display`, `dock_frame`. 50 remained static. Verbatim probe output for `blur_btn`: `bg=#1E293B` in ALL FOUR themes; `theme_btn` stayed `bg=#3B4252 fg=#88C0D0` (only its text changed — `gui_app.py:305`). Hardcoded examples: all four `Listbox` task-board panes `bg=#2E3440 fg=#ECEFF4` (set at `gui_app.py:198-199`, never re-themed); `title_lbl` `fg=#88C0D0 bg=#2E3440` (`gui_app.py:64`); `cadence_lbl`/`count_lbl` `bg=#242933` (`gui_app.py:126,130`); `dock_entry` `bg=#3B4252` (`gui_app.py:209`). In `cyberpunk_neon`, `left_pomo_frame` becomes `#1A2234` while its children stay `#242933` — a visible mismatched patch. `apply_theme()` at `gui_app.py:293-306` defines fields like `fg_secondary`, `btn_primary_bg`, `btn_secondary_bg`, `border_color`, `capsule_pill_bg` in `fancy_themes/__init__.py:22-33` but never applies them.
- **Why it matters**: `PRODUCT_MANUAL.md:44` and `docs/HANDOFF.md:12` claim a "modular theme system, 4 built-in themes". The manual's own acceptance test only checks `time_display` — the ONE widget that works — so it rubber-stamps a 12% implementation. A user picking "赛博霓虹" gets a mixed Nord/cyberpunk UI. D-01 is fixed only for the single widget the test inspects.
- **Suggested fix**: Recursively re-theme the whole widget tree in `apply_theme()` (walk children, map Nord colors to theme fields by role), or refactor `_setup_ui()` to source every color from the active theme. Apply theme to `ttk.Style` for TNotebook/Listbox. Add a regression test asserting ≥5 named widgets (including a Listbox and `blur_btn`) change color.

### F3-2: Theme colors are overwritten by interaction handlers (P2)
- **Evidence**: `AgentTomatoApp(theme_id="cyberpunk_neon")`: `status_badge.bg=#0D131F` after `apply_theme`; after `app._reset_timer()` it is `#2E3440`. Cause: `gui_app.py:413` hardcodes `self.status_badge.config(text="IDLE · 待命", bg="#2E3440")`. Likewise `_toggle_timer()` at `gui_app.py:395-403` forces `bg="#EBCB8B"`/`"#A3BE8C"` onto `start_btn` and `capsule_start_btn`; `_on_timer_event()` at `gui_app.py:433-435` forces hardcoded `#A3BE8C`/`#EBCB8B`/`#88C0D0` onto capsule labels.
- **Why it matters**: Even the few themed widgets revert to Nord after normal use (Start, Pause, Reset, each tick). Theme state is not stable across the session.
- **Suggested fix**: Replace literal hex in event handlers with `self.current_theme.*` attributes; centralize status colors in a single themed state-update method.

### F3-3: "Compatible with Linux/Windows" claim is false (P1)
- **Evidence**: `docs/HANDOFF.md:39` (and root `HANDOFF.md:39`) state `兼容 Linux/Windows`. Code: (a) only `start.sh` (bash) exists — no `.bat`/`.ps1`/`.cmd` launcher (`ls *.bat *.ps1 *.cmd` → none). (b) `voice_service.py:40,44,63,67,75,79` call `say`/`afplay` (macOS-only); on Linux/Windows every `speak()` silently returns `False` (`subprocess.Popen` raises `FileNotFoundError`, caught at lines 42/46/65/69/77/81). I confirmed `say`/`afplay` exist here only because this host is Darwin. (c) On a Linux box whose `python3` lacks Tk, `start.sh:63-66` fails with the macOS-only instruction `brew install python-tk@3.13`; `run.py:77` hardcodes `/opt/homebrew/bin/python3`. (d) `launcher.py:83,90` uses `xdg-open` for non-Darwin (absent on Windows).
- **Why it matters**: Users on the claimed platforms get a GUI with permanently broken voice and no native launcher. Misleading delivery claim.
- **Suggested fix**: Either scope the claim to macOS in HANDOFF/README, or add platform-specific audio backends (`espeak`/`powershell System.Speech`) and launchers, and make failure messages platform-aware.

### F3-4: Tk guard has an import-order hole and a direct-module bypass (P2)
- **Evidence**: `run.py:24` imports `from src.tomato_clock.gui_app import run_app` at module import time, BEFORE `main()` calls `ensure_supported_tk()` at `run.py:205`. With tkinter entirely unavailable, verbatim output: `File "run.py", line 24, in <module> ... File "gui_app.py", line 1, in <module> import tkinter as tk ... ImportError: simulated: no tkinter module`. The guard never runs, so it cannot re-exec into a Tk≥8.6 interpreter — exactly the minimal-Linux scenario. Also `gui_app.py:558-559` exposes `if __name__ == "__main__": run_app()` with no guard, so `python3 -m src.tomato_clock.gui_app` bypasses D-02/D-03 protection entirely on an Xcode-Tk-8.5 Mac.
- **Checks that PASS** (not bugs): `./start.sh --doctor` → PASS (Tk 9.0, selected workbuddy python); `./start.sh --list` works; `python3 run.py --help` and `TOMATO_TK_REEXEC=1 python3 run.py --help` both exit 0 with normal help (argparse exits before the guard); `python3 -c "import run"` succeeds. No re-exec loop observed; sentinel `TOMATO_TK_REEXEC=1` correctly produces the loop-guard error message rather than recursing.
- **Why it matters**: The documented recovery path fails when tkinter is missing, and the module entry point silently drops all protection.
- **Suggested fix**: Move the `gui_app` import inside `run_app`/`main()` after `ensure_supported_tk()`. Add the same guard to `gui_app.py`'s `__main__` block (or remove that block).

### F3-5: Residual D-05 data pollution on disk; dedup is not retroactive (P2)
- **Evidence**: Current `.scratch/board_data.json` still contains 68 items, incl. 30× `跟agent对齐game idea...` and 30× `等待与 Agent 对齐阶段性成果` (verbatim count output). A literal `:memory:` file (11,479 bytes) remains at repo root. The S6 fix I verified in the *current* `board_engine.py` is correct going forward — `MEMORY_PATH` check at lines 60/65/79, dedup in `add_item()` at lines 97-103 — and `BoardEngine(":memory:").add_item(...)` no longer creates a file (probe in /tmp: `after add_item, file exists? False`). `:memory:` IS listed in `.gitignore:15` (so no commit risk; `git status` does not list it).
- **Why it matters**: Existing users opening the app still see 68 duplicate board rows; the stale `:memory:` artifact is never cleaned. A fresh `AgentTomatoApp` does NOT re-seed (`_init_default_data` at `gui_app.py:348-349` checks `get_all_items()`), so no data loss, but the pollution is permanent unless manually removed.
- **Suggested fix**: Add a one-time migration that de-duplicates `board_data.json` by `(level,title)`, and delete the stale `:memory:` file from the working tree.

### F3-6: Voice fallback processes are unstoppable; concurrent `speak()` races on `current_process` (P3)
- **Evidence**: `voice_service.py:40/44/63/67/79` discard the `Popen` handle in every fallback path, so `stop()` (lines 84-90) can never terminate a `say` fallback. `speak()` (lines 27-29) spawns an unbounded daemon thread per call with no lock around `self.current_process` (line 73/75/85). `edge_tts` generation failures are caught (lines 60-70), and `speak()` returned in 0.0001s — non-blocking confirmed, no exception path reaches the GUI thread from the daemon worker.
- **Why it matters**: Rapid repeated briefings can leave several `say` processes speaking simultaneously and accumulate threads; "stop" only kills edge-tts `afplay`.
- **Suggested fix**: Store every fallback `Popen` in `current_process`; guard with a `threading.Lock`; cap concurrent speakers.

## Checks performed
- `./start.sh --doctor` → PASS, interpreter `/Users/hangyu5/.workbuddy/binaries/python/versions/3.13.12/bin/python3`, Tk 9.0.
- `./start.sh --list` → 9 commands listed, all use the vetted interpreter.
- `TOMATO_TK_REEXEC=1 python3 run.py --help` and `python3 run.py --help` → exit 0, full help (guard does not break `--help`).
- `python3 -c "import run"` → OK; `PYTHONPATH=/tmp/no_tk_stub python3 run.py --theme liquid_glass` → ImportError before guard (F3-4).
- Threading: `AgentTomatoApp(root, auto_start_ticker=True)`, 90 `root.update()` cycles over 2s → 0 TclError; `app.running=False; root.destroy()` → OK; late `_main_thread_tick()` → no TclError. No leaked callback raised.
- Themes: 4-theme × 57-widget color matrix → 7 themed / 50 static (F3-1); `apply_theme` correctness for `time_display` confirmed (D-01 fixed for that widget only).
- Voice: `speak()` returns in 0.0001s (non-blocking); `edge_tts=None` fallback returns True in 0.003s; `say -v Tingting` voice present on this host.
- D-05: counted 68 items / 60 duplicates in `.scratch/board_data.json`; `:memory:` file 11,479 bytes; `git status` clean of `:memory:` (ignored); in-memory add no longer writes a file.
- Cross-platform: `say`/`afplay` present (Darwin only), no `.bat/.ps1`, `start.sh:63-66` macOS-only remediation text.

## GRADE=
GRADE=BLOCKED
BLOCKERS=F3-1,F3-3
SUMMARY=Guard/threading/voice mechanics pass at runtime, but the "4-theme Liquid Glass system" only restyles 7/57 widgets (50 stay hardcoded and handlers revert themed colors), and the advertised Linux/Windows compatibility is contradicted by macOS-only audio, launchers and failure messages; F3-4/F3-5/F3-6 are additional real but blocking-minor defects.

## Round 2 — verification

Independent re-verification of my own F3-1..F3-6 blockers. I did not implement any fix. I inspected the probes before trusting them, then ran them, and separately read the source. Probes were honest (they walk real widgets and read live `cget()` values).

| Blocker | Verdict | Evidence |
|---|---|---|
| F3-1 (theme coverage) | VERIFIED | `probe_f3_themes.py` → `TOTAL CHANGED: 15 / 15` and `REQUIRED-CHECK missing: NONE — all required widgets change`; `probe_f3_full_tree.py` → `TOTAL WIDGETS WALKED: 57`, `CHANGED: 56 STATIC: 1`, and `0 hits` residual Nord hex in all 4 themes. The 1 static widget is `TNotebook` (`role=None`, bg/fg=None — a ttk widget themed via `ttk.Style`, not a hardcoded Nord gap). Recursive walker is genuine in source: `_role` at `gui_app.py:57`, `_safe_configure` at `:349`, `_theme_widget` at `:362`, `_walk_and_theme` at `:385`, invoked from `apply_theme()` at `:429`; ttk.Style theming at `:410-426`. |
| F3-2 (hardcoded reverts) | VERIFIED | Probe (cyberpunk_neon) after handlers: `after reset status_badge bg=#0D131F` (= theme `bg_card_inner`), `after start start_btn bg=#F59E0B` (= theme `accent_idle`), `after start status_badge fg=#00F0FF` (= theme `accent_focus`), `after pause start_btn bg=#00F0FF`, `after reset2 ... bg=#0D131F fg=#F59E0B`. No hex literals remain in handlers: all runtime colors derived from active theme via `_status_color` / `_start_color` / `_theme_field` at `gui_app.py:307-346` (grep shows hex only in `_setup_ui()` construction defaults, which `apply_theme()` overwrites). |
| F3-3 (false Linux claim) | VERIFIED | `grep "兼容 Linux/Windows"` → no match in either copy. `HANDOFF.md:39` and `docs/HANDOFF.md:39` now read `**macOS 为唯一完整支持平台**` with Linux/Windows explicitly listed as known limitations (council F3-3). Matches manager fix table `COUNCIL_REVIEW.md:41`. |
| F3-4 (guard import order) | VERIFIED | `run.py:24` is now only a comment; the real `from src.tomato_clock.gui_app import run_app` is at `run.py:209`, inside `main()` immediately AFTER `ensure_supported_tk()` at `run.py:208`. `python3 run.py --help` → exit 0 with full help. |
| F3-5 (stale data) | VERIFIED | `ls :memory:` → `No such file or directory`, exit 1; no `:memory:` file anywhere in tree. `BoardEngine()` default count = 6 items, 6 distinct keys, 0 duplicate rows (was 68 items / 60 duplicates). `.scratch/board_data.json` is now a clean dict with 6 items. |
| F3-6 (voice Popen race) | ACCEPTED RESIDUAL — NOT VERIFIED (real defect, deferred) | Documented as a known gap in both `PRODUCT_MANUAL.md:40` and `docs/PRODUCT_MANUAL.md:40`: "降级播放的 `say` 兜底句柄未纳入 `stop()` 管理（council F3-6）", row 4 marked PARTIAL. Manager declared it residual at `COUNCIL_REVIEW.md:45`. Confirmed STILL BROKEN in source: `voice_service.py:40/44/63/67/79` discard `say` `Popen` handles; `stop()` at `:84-90` only terminates `self.current_process` (set only by `afplay` at `:75`); no `threading.Lock` guards `current_process`. Not a verification pass — an acknowledged defect deferred to the next session. |

## GRADE=
GRADE=APPROVED
BLOCKERS=NONE
SUMMARY=F3-1 is genuinely fixed, not rubber-stamped: independent probes show 15/15 named widgets and 56/57 full-tree widgets change color with 0 residual Nord hex, and the recursive role-based theming code is present in source. F3-2, F3-3, F3-4, F3-5 are each VERIFIED with direct command evidence. F3-6 is explicitly ACCEPTED RESIDUAL: honestly documented as PARTIAL in both PRODUCT_MANUAL copies and confirmed still broken in `voice_service.py`; deferred to next session per the manager's declaration. Round-2 rule satisfied (F3-1..F3-5 VERIFIED; F3-6 documented accepted residual), so APPROVED.
