#!/usr/bin/env python3
"""CLI to browse the MARVEL AI Initiative (10 AI agents)."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).parent
AGENTS_DIR = ROOT / "agents"

AGENTS = {
    "jarvis": "01_jarvis_agent.md",
    "friday": "02_friday_agent.md",
    "edith": "03_edith_agent.md",
    "homer": "04_homer_agent.md",
    "ultron-review": "05_ultron_review_agent.md",
    "herbie-qa": "06_herbie_qa_agent.md",
    "vision-analytics": "07_vision_analytics_agent.md",
    "karen-security": "08_karen_security_agent.md",
    "mainframe-support": "09_mainframe_support_agent.md",
    "dume-ops": "10_dume_ops_agent.md",
}


def list_agents() -> None:
    print("MARVEL AI Initiative (10 AI agents):\n")
    for key, filename in AGENTS.items():
        title = filename.replace("_", " ").replace(".md", "")
        print(f"- {key:18s} -> agents/{filename}  ({title})")


def show_agent(name: str) -> None:
    key = name.lower().strip()
    if key not in AGENTS:
        print(f"Unknown agent: {name}")
        print("Use --list to see valid agent names.")
        raise SystemExit(1)
    path = AGENTS_DIR / AGENTS[key]
    print(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Browse the MARVEL AI Initiative agent specs")
    parser.add_argument("--list", action="store_true", help="List available agents")
    parser.add_argument("--show", metavar="NAME", help="Print an agent spec (e.g. jarvis)")
    args = parser.parse_args()

    if args.list:
        list_agents()
        return
    if args.show:
        show_agent(args.show)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
