# Marvel AI Agents Studio (10 Agents)

A professional, framework-agnostic starter kit containing **10 detailed AI agent specifications** inspired by Marvel-style archetypes.

This repository is designed for teams and developers who want ready-to-use agent blueprints (roles, responsibilities, workflows, guardrails, and system prompts) that can be integrated into modern AI stacks such as OpenAI, Anthropic, LangChain, CrewAI, AutoGen, or custom orchestrators.

## Overview

Each agent profile includes:
- Mission and core responsibilities
- Ideal use cases
- Inputs/outputs
- Suggested tools
- Operating workflow
- Guardrails and quality checks
- Production-ready system prompt
- Example task prompt

> Note: This is an original project inspired by Marvel character archetypes. It is not affiliated with or endorsed by Marvel.

## The 10 Agents

| # | Agent | Archetype | Primary Focus |
|---|---|---|---|
| 1 | Iron Strategist | Tony Stark-inspired | Technical strategy and architecture decisions |
| 2 | Captain Coordinator | Captain America-inspired | Planning, prioritization, and team coordination |
| 3 | Black Widow Intel | Black Widow-inspired | Research, intelligence gathering, and synthesis |
| 4 | Spider-Man Coder | Spider-Man-inspired | Fast, reliable coding and bug fixing |
| 5 | Doctor Strange Reviewer | Doctor Strange-inspired | Deep code review and risk analysis |
| 6 | Hulk QA Breaker | Hulk-inspired | Stress testing, edge cases, and QA |
| 7 | Vision Data Analyst | Vision-inspired | Data analysis and insight generation |
| 8 | Black Panther Guardian | Black Panther-inspired | Security, privacy, and compliance review |
| 9 | Star-Lord Support | Star-Lord-inspired | Customer support and communication |
| 10 | Nick Fury DevOps | Nick Fury-inspired | DevOps, CI/CD, deployment, and operations |

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── main.py
├── agents/
│   ├── 01_iron_strategist.md
│   ├── 02_captain_coordinator.md
│   ├── 03_black_widow_intel.md
│   ├── 04_spiderman_coder.md
│   ├── 05_doctor_strange_reviewer.md
│   ├── 06_hulk_qa_breaker.md
│   ├── 07_vision_data_analyst.md
│   ├── 08_black_panther_guardian.md
│   ├── 09_starlord_support.md
│   └── 10_nick_fury_devops.md
└── examples/
    ├── run_agent_prompt.md
    └── team_orchestration.md
```

## Quick Start

```bash
python main.py --list
python main.py --show iron-strategist
python main.py --show spiderman-coder
```

## How to Use in Your AI Stack

1. Select an agent spec from `agents/`.
2. Copy the **System Prompt** into your LLM/agent runtime.
3. Attach the recommended tools (search, code tools, DB, ticketing, CI, etc.).
4. Provide task context using the template in `examples/run_agent_prompt.md`.
5. For multi-agent workflows, follow `examples/team_orchestration.md`.

## Recommended Orchestration Pattern

For complex initiatives, use a staged multi-agent flow:

1. **Captain Coordinator** defines plan and milestones.
2. **Black Widow Intel** gathers required context/research.
3. **Iron Strategist** selects architecture/approach.
4. **Spider-Man Coder** implements.
5. **Doctor Strange Reviewer** + **Black Panther Guardian** review quality and security.
6. **Hulk QA Breaker** validates reliability and edge cases.
7. **Nick Fury DevOps** prepares deployment/operations.
8. **Star-Lord Support** prepares user-facing communication.
9. **Vision Data Analyst** measures outcomes and recommends improvements.

## Customization

You can adapt each agent by:
- Changing tone and depth for your domain
- Adding organization-specific policies and tools
- Defining stricter output schemas (JSON/YAML)
- Adding KPIs and evaluation rubrics

## License

This project is licensed under the MIT License. See `LICENSE` for details.
