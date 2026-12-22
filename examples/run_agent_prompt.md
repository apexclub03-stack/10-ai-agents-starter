# Example: Run an Agent Prompt

Use this template with your LLM/agent framework.

## 1. Pick an agent
Open one file from `agents/` (for example `agents/03_coder_agent.md`).

## 2. Build the prompt

```text
[SYSTEM]
<paste the agent's System Prompt here>

[USER TASK]
Build a Python CLI that converts CSV to JSON.

[CONTEXT]
- Input file: data.csv
- Output file: data.json
- Handle missing values

[CONSTRAINTS]
- Keep it simple
- Include usage example
```

## 3. Expected behavior
- The agent follows its role and output format.
- It asks clarifying questions only when necessary.
- It returns a concrete, usable result.

## 4. Optional orchestration
For complex tasks, route work in this order:
Planner -> Researcher/Coder/Analyst -> Tester -> Reviewer -> Documenter.
