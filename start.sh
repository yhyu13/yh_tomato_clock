#!/usr/bin/env bash
# ==============================================================================
# start.sh — Agent Tomato Clock Root Startup & Quick Command Dispatcher
# ==============================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Forward all arguments directly to scripts/launcher.py
exec python3 scripts/launcher.py "$@"
