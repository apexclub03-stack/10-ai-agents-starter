#!/usr/bin/env python3
"""CLI to browse the Marvel AI Agents Studio (10 agents)."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).parent
AGENTS_DIR = ROOT / "agents"

AGENTS = {
    "iron-strategist": "01_iron_strategist.md",
    "captain-coordinator": "02_captain_coordinator.md",
    "black-widow-intel": "03_black_widow_intel.md",
    "spiderman-coder": "04_spiderman_coder.md",
    "doctor-strange-reviewer": "05_doctor_strange_reviewer.md",
    "hulk-qa-breaker": "06_hulk_qa_breaker.md",
    "vision-data-analyst": "07_vision_data_analyst.md",
    "black-panther-guardian": "08_black_panther_guardian.md",
    "starlord-support": "09_starlord_support.md",
    "nick-fury-devops": "10_nick_fury_devops.md",
}


def list_agents() -> None:
    print("Marvel AI Agents Studio (10 agents):\n")
    for key, filename in AGENTS.items():
        title = filename.replace("_", " ").replace(".md", "")
        print(f"- {key:24s} -> agents/{filename}  ({title})")


def show_agent(name: str) -> None:
    key = name.lower().strip()
    if key not in AGENTS:
        print(f"Unknown agent: {name}")
        print("Use --list to see valid agent names.")
        raise SystemExit(1)
    path = AGENTS_DIR / AGENTS[key]
    print(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Browse the Marvel AI Agents Studio specs")
    parser.add_argument("--list", action="store_true", help="List available agents")
    parser.add_argument("--show", metavar="NAME", help="Print an agent spec (e.g. iron-strategist)")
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
