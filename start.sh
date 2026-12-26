#!/usr/bin/env bash
# ==============================================================================
# start.sh — Agent Tomato Clock Root Startup & Quick Command Dispatcher
# ==============================================================================
# D-03: do NOT trust the shell's `python3`. On macOS it often resolves to the
# Xcode system Python, whose Tk 8.5 renders a blank GUI and hangs on update().
# Probe candidates and pick the first interpreter with Tk >= 8.6.
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

export TK_SILENCE_DEPRECATION=1

TK_MIN_MAJOR=8
TK_MIN_MINOR=6

candidates=()
if command -v python3 >/dev/null 2>&1; then
  candidates+=("$(command -v python3)")
fi
if [ -x /opt/homebrew/bin/python3 ]; then
  candidates+=(/opt/homebrew/bin/python3)
fi
if [ -x /usr/local/bin/python3 ]; then
  candidates+=(/usr/local/bin/python3)
fi

# WorkBuddy managed Pythons, newest version directory first.
wb_candidates=()
shopt -s nullglob
for py in "$HOME"/.workbuddy/binaries/python/versions/*/bin/python3; do
  if [ -x "$py" ]; then
    wb_candidates+=("$py")
  fi
done
shopt -u nullglob
for ((i = ${#wb_candidates[@]} - 1; i >= 0; i--)); do
  candidates+=("${wb_candidates[i]}")
done

SELECTED_PY=""
SELECTED_TK=""
for py in "${candidates[@]}"; do
  ver="$(TK_SILENCE_DEPRECATION=1 "$py" -c 'import tkinter; print(tkinter.TkVersion)' 2>/dev/null || true)"
  major="${ver%%.*}"
  rest="${ver#*.}"
  minor="${rest%%.*}"
  case "$major" in
    ''|*[!0-9]*) continue ;;
  esac
  case "$minor" in
    ''|*[!0-9]*) continue ;;
  esac
  if [ "$major" -gt "$TK_MIN_MAJOR" ] || { [ "$major" -eq "$TK_MIN_MAJOR" ] && [ "$minor" -ge "$TK_MIN_MINOR" ]; }; then
    SELECTED_PY="$py"
    SELECTED_TK="$ver"
    break
  fi
done

if [ -z "$SELECTED_PY" ]; then
  echo "[tomato-clock] ERROR: no Python with Tk >= ${TK_MIN_MAJOR}.${TK_MIN_MINOR} found." >&2
  echo "  macOS system Python (Xcode) ships Tk 8.5 and renders a blank GUI." >&2
  echo "  Install a supported Python (e.g. 'brew install python-tk@3.13') or" >&2
  echo "  place one at /opt/homebrew/bin/python3, then re-run ./start.sh." >&2
  exit 1
fi

if [ "${START_SHOW_PY:-0}" = "1" ]; then
  echo "[tomato-clock] selected interpreter: $SELECTED_PY (Tk $SELECTED_TK)" >&2
fi

# Forward all arguments to the launcher with the SAME vetted interpreter.
exec "$SELECTED_PY" scripts/launcher.py "$@"
