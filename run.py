import sys
import argparse
from src.tomato_clock.gui_app import run_app

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="🍅 Agent Tomato Clock - Fancy Desktop Application")
    parser.add_argument("--theme", type=str, default="liquid_glass",
                        choices=["liquid_glass", "glassmorphic_island", "cyberpunk_neon", "pro_studio"],
                        help="Select GUI Theme: liquid_glass (macOS Signature), glassmorphic_island, cyberpunk_neon, or pro_studio")
    args = parser.parse_args()
    run_app(theme_id=args.theme)
