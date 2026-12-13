#!/usr/bin/env python3
"""
scripts/launcher.py
Interactive CLI Launcher and Command Directory for Agent Tomato Clock.

Provides:
- An interactive terminal menu to list and launch preferred startup commands
- Flags to run specific presets directly
- List mode (--list) for headless inspections, scripts, and documentation
"""

import sys
import os
import subprocess
from pathlib import Path
from typing import List, Dict, Any

# Ensure project root is in sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
os.chdir(ROOT_DIR)

COMMANDS: List[Dict[str, Any]] = [
    {
        "id": "run-default",
        "title": "Launch App (Flagship Liquid Glass Theme - macOS Default)",
        "cmd": [sys.executable, "run.py", "--theme", "liquid_glass"],
        "desc": "Starts GUI with macOS Sonoma/Sequoia style translucent liquid glass & specular reflections.",
        "category": "🚀 Startup",
    },
    {
        "id": "run-island",
        "title": "Launch App (Glassmorphic Island Theme)",
        "cmd": [sys.executable, "run.py", "--theme", "glassmorphic_island"],
        "desc": "Starts GUI in ultra-dark glass dynamic island capsule theme.",
        "category": "🚀 Startup",
    },
    {
        "id": "run-cyberpunk",
        "title": "Launch App (Cyberpunk Neon Theme)",
        "cmd": [sys.executable, "run.py", "--theme", "cyberpunk_neon"],
        "desc": "Starts GUI with high-contrast electric cyan and aurora pink accents.",
        "category": "🚀 Startup",
    },
    {
        "id": "run-studio",
        "title": "Launch App (Pro Studio Matte Theme)",
        "cmd": [sys.executable, "run.py", "--theme", "pro_studio"],
        "desc": "Starts GUI in distraction-free carbon black matte studio aesthetic.",
        "category": "🚀 Startup",
    },
    {
        "id": "test-all",
        "title": "Run Quality Gate Suite (All 43 Tests)",
        "cmd": [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        "desc": "Executes full unit test suite ensuring 100% pass rate before committing.",
        "category": "🧪 Quality & Testing",
    },
    {
        "id": "record-demo",
        "title": "Re-record Automated GUI Showcase Slices",
        "cmd": [sys.executable, "scripts/auto_demo_recorder.py"],
        "desc": "Captures SVG UI frames and regenerates interactive timeline assets in docs/demo/.",
        "category": "🎥 Demo & Slices",
    },
    {
        "id": "open-video-showcase",
        "title": "Open MG Code Video Showcase (Simulated Mouse Flow)",
        "cmd": ["open", "docs/demo/mg_showcase_video.html"] if sys.platform == "darwin" else ["xdg-open", "docs/demo/mg_showcase_video.html"],
        "desc": "Opens the 10-step interactive simulated user-click showcase in the browser.",
        "category": "🎥 Demo & Slices",
    },
    {
        "id": "open-studio",
        "title": "Open Liquid Glass Live Tuning Studio",
        "cmd": ["open", "docs/demo/fancy_gui_studio.html"] if sys.platform == "darwin" else ["xdg-open", "docs/demo/fancy_gui_studio.html"],
        "desc": "Opens browser sandbox to interactively tweak blur radius (4px-50px) and opacity.",
        "category": "🎨 Design & Sandbox",
    },
    {
        "id": "check-refs",
        "title": "Run Markdown References Integrity Check",
        "cmd": [sys.executable, "scripts/check-refs.py"],
        "desc": "Checks markdown hyperlinks and documentation anchors across all repo manuals.",
        "category": "🧪 Quality & Testing",
    },
]

def print_banner() -> None:
    print("\033[1;36m" + "=" * 68 + "\033[0m")
    print("\033[1;37m  🍅 Agent Tomato Clock · Preferred Startup & Command Directory\033[0m")
    print("\033[1;36m" + "=" * 68 + "\033[0m")

def list_commands() -> None:
    current_category = ""
    for idx, item in enumerate(COMMANDS, 1):
        if item["category"] != current_category:
            current_category = item["category"]
            print(f"\n\033[1;33m--- {current_category} ---\033[0m")
        cmd_str = " ".join(item["cmd"])
        print(f"\033[1;32m[{idx}]\033[0m \033[1;37m{item['title']}\033[0m")
        print(f"    \033[2mCommand:\033[0m \033[36m{cmd_str}\033[0m")
        print(f"    \033[2mDetail:\033[0m  {item['desc']}")
    print()

def execute_command(idx: int) -> None:
    if 1 <= idx <= len(COMMANDS):
        target = COMMANDS[idx - 1]
        cmd = target["cmd"]
        print(f"\n\033[1;32m▶ Executing:\033[0m {' '.join(cmd)}\n")
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print("\n\033[1;33m[!] Process interrupted by user.\033[0m")
        except Exception as e:
            print(f"\n\033[1;31m[x] Execution failed: {e}\033[0m")
    else:
        print("\033[1;31mInvalid selection.\033[0m")

def interactive_menu() -> None:
    print_banner()
    list_commands()
    try:
        choice = input("\033[1;37mEnter selection number (1-9) or 'q' to quit: \033[0m").strip()
        if choice.lower() in ("q", "quit", "exit", ""):
            print("Exiting launcher.")
            return
        idx = int(choice)
        execute_command(idx)
    except ValueError:
        print("\033[1;31mInvalid input. Please enter a valid number.\033[0m")
    except (EOFError, KeyboardInterrupt):
        print("\nExiting launcher.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        flag = sys.argv[1].lower()
        if flag in ("--list", "-l", "list"):
            print_banner()
            list_commands()
            sys.exit(0)
        elif flag.startswith("--run=") or flag.isdigit():
            val = flag.split("=")[-1]
            try:
                execute_command(int(val))
            except ValueError:
                print("Invalid command number.")
            sys.exit(0)
    interactive_menu()
