"""Entry point for the Agent Tomato Clock GUI.

D-02 guard: macOS system Python ships Tk 8.5, which renders a blank window and
hangs on root.update(). The guard below refuses (or re-execs away from) any
interpreter whose Tk is older than 8.6.

TK_SILENCE_DEPRECATION must be set before tkinter is imported anywhere in this
process. All guard logic is import-safe: it only runs from main()/__main__, so
tests can import and unit-test the decision functions without touching a GUI.
"""

import os

os.environ["TK_SILENCE_DEPRECATION"] = "1"

import argparse
import glob
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, List, Optional, Tuple

# F3-4: import is deliberately deferred into main() AFTER ensure_supported_tk().
# A top-level import would pull in tkinter before the guard can re-exec into a
# Tk>=8.6 interpreter, making the guard useless on machines without tkinter.

# Project root on sys.path so `run.py` works from any working directory.
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

MIN_TK_MAJOR = 8
MIN_TK_MINOR = 6
MIN_TK = (MIN_TK_MAJOR, MIN_TK_MINOR)

REEXEC_SENTINEL = "TOMATO_TK_REEXEC"
TK_PROBE_CODE = "import tkinter; print(tkinter.TkVersion)"
PROBE_TIMEOUT_SECONDS = 5


def parse_tk_version(version: Any) -> Optional[Tuple[int, int]]:
    """Parse a Tk version (float, int or 'major.minor.patch' str) to (major, minor)."""
    if version is None:
        return None
    text = str(version).strip()
    parts = text.split(".")
    try:
        major = int(parts[0])
        minor = int(parts[1]) if len(parts) > 1 else 0
    except (ValueError, IndexError):
        return None
    if major < 0 or minor < 0:
        return None
    return (major, minor)


def is_supported_tk(version: Any) -> bool:
    """True only for Tk >= 8.6 (Tk 8.5 on macOS is visually broken)."""
    parsed = parse_tk_version(version)
    return parsed is not None and parsed >= MIN_TK


def current_tk_version() -> Any:
    """Read the running interpreter's Tk version without creating a Tk root."""
    try:
        import tkinter
        return getattr(tkinter, "TkVersion", None)
    except Exception:
        return None


def candidate_interpreters() -> List[str]:
    """Ordered, de-duplicated list of interpreters to probe for a working Tk."""
    candidates: List[str] = [sys.executable]
    which_python3 = shutil.which("python3")
    if which_python3:
        candidates.append(which_python3)
    candidates.extend(["/opt/homebrew/bin/python3", "/usr/local/bin/python3"])

    pattern = str(
        Path.home() / ".workbuddy" / "binaries" / "python" / "versions" / "*" / "bin" / "python3"
    )
    candidates.extend(sorted(glob.glob(pattern), reverse=True))

    seen = set()
    ordered: List[str] = []
    for candidate in candidates:
        if candidate and candidate not in seen:
            seen.add(candidate)
            ordered.append(candidate)
    return ordered


def probe_interpreter_tk(interpreter: str) -> Optional[float]:
    """Probe one interpreter in a short subprocess; return its Tk version or None."""
    env = dict(os.environ)
    env["TK_SILENCE_DEPRECATION"] = "1"
    try:
        completed = subprocess.run(
            [interpreter, "-c", TK_PROBE_CODE],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=PROBE_TIMEOUT_SECONDS,
            env=env,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if completed.returncode != 0:
        return None
    for line in (completed.stdout or "").splitlines():
        token = line.strip()
        if not token:
            continue
        try:
            return float(token.split()[0])
        except ValueError:
            continue
    return None


def select_interpreter(
    candidates: Optional[List[str]] = None,
    prober: Optional[Callable[[str], Optional[float]]] = None,
    current_interpreter: Optional[str] = None,
    current_tk_version: Any = None,
) -> Tuple[Optional[str], Any]:
    """Return the first (interpreter, tk_version) pair with Tk >= 8.6.

    Returns (None, None) when no supported interpreter is available. The
    current interpreter short-circuits the probe loop when it is already good.
    """
    if current_interpreter and is_supported_tk(current_tk_version):
        return (current_interpreter, current_tk_version)
    if candidates is None:
        candidates = candidate_interpreters()
    if prober is None:
        prober = probe_interpreter_tk
    for interpreter in candidates:
        version = prober(interpreter)
        if version is not None and is_supported_tk(version):
            return (interpreter, version)
    return (None, None)


def unsupported_message(current_version: Any, reexec_failed: bool = False) -> str:
    """Actionable stderr text for an unsupported Tk installation."""
    reason = (
        "The re-executed interpreter also has unsupported Tk (loop guard tripped)."
        if reexec_failed
        else "macOS system Python (Xcode) ships Tk 8.5: the window renders blank "
             "and root.update() hangs."
    )
    return "\n".join([
        f"[tomato-clock] ERROR: Tk {current_version} is not supported (need >= 8.6).",
        f"  {reason}",
        "  Fix: install a Python with Tk >= 8.6, e.g. 'brew install python-tk@3.13',",
        "  or run ./start.sh which auto-selects a supported interpreter.",
        f"  Set {REEXEC_SENTINEL}=1 only when deliberately disabling auto-re-exec.",
    ])


def ensure_supported_tk(relaunch_argv: Optional[List[str]] = None) -> None:
    """Abort or re-exec into a supported interpreter; no-op when Tk is fine.

    Args:
        relaunch_argv: Optional execve argv (including the interpreter as argv[0])
            used when re-executing. Callers launched via a script other than
            run.py (e.g. auto_demo_recorder.py) must pass their own argv so the
            re-exec resumes THAT program instead of the GUI entry point.
            Defaults to ``[sys.executable, run.py, *sys.argv[1:]]``.
    """
    current_version = current_tk_version()
    if is_supported_tk(current_version):
        return
    if os.environ.get(REEXEC_SENTINEL) == "1":
        print(unsupported_message(current_version, reexec_failed=True), file=sys.stderr)
        raise SystemExit(1)

    interpreter, version = select_interpreter(
        current_interpreter=sys.executable,
        current_tk_version=current_version,
    )
    if interpreter is None:
        print(unsupported_message(current_version), file=sys.stderr)
        raise SystemExit(1)

    print(
        f"[tomato-clock] Tk {current_version} unsupported; re-executing with "
        f"{interpreter} (Tk {version}).",
        file=sys.stderr,
    )
    env = dict(os.environ)
    env[REEXEC_SENTINEL] = "1"
    env["TK_SILENCE_DEPRECATION"] = "1"
    exec_argv = relaunch_argv or [interpreter, str(Path(__file__).resolve()), *sys.argv[1:]]
    os.execve(interpreter, exec_argv, env)
    return  # unreachable in production; reached only if execve is mocked


def main(argv: Optional[List[str]] = None) -> None:
    parser = argparse.ArgumentParser(description="🍅 Agent Tomato Clock - Fancy Desktop Application")
    parser.add_argument(
        "--theme",
        type=str,
        default="liquid_glass",
        choices=["liquid_glass", "glassmorphic_island", "cyberpunk_neon", "pro_studio"],
        help="Select GUI Theme: liquid_glass (macOS Signature), glassmorphic_island, cyberpunk_neon, or pro_studio",
    )
    args = parser.parse_args(argv)
    # Guard must run before importing tkinter-dependent modules (F3-4).
    ensure_supported_tk()
    from src.tomato_clock.gui_app import run_app
    run_app(theme_id=args.theme)


if __name__ == "__main__":
    main()
