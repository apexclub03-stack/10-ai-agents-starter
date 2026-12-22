#!/usr/bin/env python3
"""Simple CLI to browse the 10 AI agent specs."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).parent
AGENTS_DIR = ROOT / "agents"

AGENTS = {
    "researcher": "01_research_agent.md",
    "planner": "02_planner_agent.md",
    "coder": "03_coder_agent.md",
    "reviewer": "04_code_review_agent.md",
    "tester": "05_test_agent.md",
    "documenter": "06_documentation_agent.md",
    "analyst": "07_data_analyst_agent.md",
    "support": "08_customer_support_agent.md",
    "writer": "09_content_writer_agent.md",
    "devops": "10_devops_agent.md",
}


def list_agents() -> None:
    print("Available agents (10):\n")
    for key, filename in AGENTS.items():
        title = filename.replace("_", " ").replace(".md", "")
        print(f"- {key:10s} -> agents/{filename}  ({title})")


def show_agent(name: str) -> None:
    key = name.lower().strip()
    if key not in AGENTS:
        print(f"Unknown agent: {name}")
        print("Use --list to see valid agent names.")
        raise SystemExit(1)
    path = AGENTS_DIR / AGENTS[key]
    print(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Browse the 10 AI agent specs")
    parser.add_argument("--list", action="store_true", help="List available agents")
    parser.add_argument("--show", metavar="NAME", help="Print an agent spec (e.g. coder)")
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
