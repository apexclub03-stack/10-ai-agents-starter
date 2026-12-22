# 10 AI Agents Project

A simple, practical starter project containing **10 AI agent definitions** you can upload to GitHub and extend.

This project is framework-agnostic: each agent is documented with a clear role, inputs, outputs, tools, and a system prompt. You can plug these into your preferred stack (OpenAI, Anthropic, local LLMs, LangChain, CrewAI, AutoGen, etc.).

## Agents included

1. **Research Agent** – gathers and summarizes information on a topic
2. **Planner Agent** – breaks goals into actionable plans
3. **Coder Agent** – writes and refactors code
4. **Code Review Agent** – reviews code for bugs, style, and risks
5. **Test Agent** – generates test cases and test code
6. **Documentation Agent** – writes README/docs/API notes
7. **Data Analyst Agent** – analyzes CSV/JSON data and explains insights
8. **Customer Support Agent** – drafts helpful support replies
9. **Content Writer Agent** – creates blog/social/marketing content
10. **DevOps Agent** – helps with CI/CD, Docker, deployment, and ops

## Project structure

```text
my-ai-agents-project/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── main.py
├── agents/
│   ├── 01_research_agent.md
│   ├── 02_planner_agent.md
│   ├── 03_coder_agent.md
│   ├── 04_code_review_agent.md
│   ├── 05_test_agent.md
│   ├── 06_documentation_agent.md
│   ├── 07_data_analyst_agent.md
│   ├── 08_customer_support_agent.md
│   ├── 09_content_writer_agent.md
│   └── 10_devops_agent.md
└── examples/
    └── run_agent_prompt.md
```

## Quick start

```bash
python main.py --list
python main.py --show researcher
```

## How to use

- Read an agent spec in `agents/`.
- Copy its **System Prompt** into your LLM/agent framework.
- Connect the suggested tools (web search, file I/O, code execution, etc.).
- Use `examples/run_agent_prompt.md` as a template for running tasks.

## Upload to GitHub

```bash
cd my-ai-agents-project
git init
git add .
git commit -m "Initial commit: 10 AI agents project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

## Next ideas

- Add real tool integrations (search, GitHub, DB, browser)
- Add an orchestrator to route tasks to the right agent
- Add memory (vector DB) and evaluation tests
- Build a web UI or CLI chat for the agents
