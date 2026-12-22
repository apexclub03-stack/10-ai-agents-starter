#!/usr/bin/env python3
"""MARVEL AI Initiative - local main AI (J.A.R.V.I.S.) with 10 sub-agents.

Examples:
  python main.py --list
  python main.py --ask "Create a plan for a login system"
  python main.py --agent homer --ask "Write a Python function to reverse a string"
  python main.py --chat
"""

from __future__ import annotations

import argparse
import sys

from marvel_ai.agents import AGENTS, get_agent
from marvel_ai.llm import LLMConfig
from marvel_ai.orchestrator import JarvisOrchestrator


def cmd_list() -> None:
    print("MARVEL AI Initiative (1 main AI + 10 sub-agents)\n")
    print("Main AI:")
    print("- jarvis             -> J.A.R.V.I.S. (orchestrator / main AI)\n")
    print("Sub-agents:")
    for a in AGENTS:
        if a.key == "jarvis":
            continue
        print(f"- {a.key:18s} -> {a.name} ({a.role})")


def cmd_show(name: str) -> None:
    agent = get_agent(name)
    print(agent.load_text())


def cmd_status(config: LLMConfig) -> int:
    orch = JarvisOrchestrator(config)
    print(f"Provider: {config.provider}")
    print(f"Model:    {config.model}")
    print(f"Host:     {config.host}")
    print(orch.status())
    return 0


def run_one(orch: JarvisOrchestrator, prompt: str, agent: str | None, dry_run: bool) -> int:
    result = orch.ask(prompt, forced=agent, dry_run=dry_run)
    print(f"[MAIN AI] J.A.R.V.I.S. -> routed to: {result['agent_name']} ({result['agent_key']})")
    print(f"[REASON] {result['reason']}")
    print(f"[MODEL]  {result['model']}\n")
    print(result["response"])
    return 0


def run_chat(orch: JarvisOrchestrator, forced_agent: str | None, dry_run: bool) -> int:
    print("MARVEL AI Initiative local chat")
    print("Main AI: J.A.R.V.I.S. (automatic routing)")
    print("Commands: /list, /agent <key>, /auto, /exit")
    if forced_agent:
        print(f"Manual agent locked: {forced_agent}")
    print()
    while True:
        try:
            user = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            return 0

        if not user:
            continue
        if user.lower() in {"/exit", "exit", "quit", "/quit"}:
            print("Exiting.")
            return 0
        if user.lower() == "/list":
            cmd_list()
            print()
            continue
        if user.lower() == "/auto":
            forced_agent = None
            print("Routing mode: AUTO (J.A.R.V.I.S. decides)\n")
            continue
        if user.lower().startswith("/agent "):
            key = user.split(maxsplit=1)[1].strip()
            try:
                get_agent(key)
            except KeyError as e:
                print(str(e) + "\n")
                continue
            forced_agent = key
            print(f"Routing mode: MANUAL ({forced_agent})\n")
            continue

        try:
            print()
            run_one(orch, user, forced_agent, dry_run=dry_run)
            print("\n" + "-" * 60 + "\n")
        except Exception as e:
            print(f"[ERROR] {e}\n")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run the MARVEL AI Initiative locally (J.A.R.V.I.S. main AI + sub-agents)")
    p.add_argument("--list", action="store_true", help="List main AI and all sub-agents")
    p.add_argument("--show", metavar="AGENT", help="Show an agent spec markdown")
    p.add_argument("--status", action="store_true", help="Check local LLM (Ollama) connection/model status")
    p.add_argument("--ask", metavar="TEXT", help="Ask a single question/task")
    p.add_argument("--chat", action="store_true", help="Interactive local chat mode")
    p.add_argument("--agent", metavar="KEY", help="Force a specific agent (e.g. jarvis, homer, karen-security)")
    p.add_argument("--model", metavar="MODEL", help="Local Ollama model name (default: env MARVEL_AI_MODEL or qwen3.5:4b)")
    p.add_argument("--host", metavar="URL", help="Ollama host URL (default: env OLLAMA_HOST or http://localhost:11434)")
    p.add_argument("--dry-run", action="store_true", help="Route and build prompt without calling the model")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    config = LLMConfig.from_env()
    if args.model:
        config.model = args.model
    if args.host:
        config.host = args.host.rstrip("/")

    if args.list:
        cmd_list()
        return 0
    if args.show:
        cmd_show(args.show)
        return 0
    if args.status:
        return cmd_status(config)

    if not args.ask and not args.chat:
        parser.print_help()
        return 0

    # validate forced agent early
    if args.agent:
        get_agent(args.agent)

    orch = JarvisOrchestrator(config)

    if args.ask:
        return run_one(orch, args.ask, args.agent, dry_run=args.dry_run)
    if args.chat:
        return run_chat(orch, args.agent, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
