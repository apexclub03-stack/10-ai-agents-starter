# Example: Run a MARVEL AI Agent Prompt

Use this template with your LLM/agent framework.

## 1. Select an agent
Open a spec in `agents/` (for example `agents/04_homer_agent.md`).

## 2. Prompt template

```text
[SYSTEM]
<paste the agent's System Prompt here>

[USER TASK]
<describe the task clearly>

[CONTEXT]
- Project/domain:
- Constraints:
- Inputs/files:
- Audience:

[EXPECTED OUTPUT FORMAT]
- Summary
- Deliverable
- Risks/assumptions
- Next actions
```

## 3. Example

```text
[SYSTEM]
(paste H.O.M.E.R. system prompt)

[USER TASK]
Fix a login bug where valid users receive a 401 error.

[CONTEXT]
- Stack: Node.js + Express
- Relevant files: auth middleware, login route
- Constraint: preserve existing tests

[EXPECTED OUTPUT FORMAT]
- Root cause
- Patch
- Verification steps
```