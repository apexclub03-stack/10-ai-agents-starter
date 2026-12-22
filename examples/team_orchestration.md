# Example: Multi-Agent Orchestration

This example shows how to run the 10 Marvel-inspired agents as a coordinated team.

## Scenario
Build and launch a new "Password Reset" feature safely.

## Recommended flow

1. **Captain Coordinator (Planner)**
   - Defines scope, milestones, owners, and acceptance criteria.
2. **Black Widow Intel (Research)**
   - Gathers product, UX, and technical context; identifies unknowns.
3. **Iron Strategist (Architecture)**
   - Chooses implementation approach and tradeoffs.
4. **Spider-Man Coder (Implementation)**
   - Implements backend/frontend changes.
5. **Doctor Strange Reviewer (Code Review)**
   - Reviews logic, regressions, maintainability.
6. **Black Panther Guardian (Security)**
   - Reviews auth, token handling, abuse risks, privacy.
7. **Hulk QA Breaker (Testing)**
   - Runs/defines edge-case and failure-mode tests.
8. **Nick Fury DevOps (Release)**
   - Prepares rollout, monitoring, rollback plan.
9. **Star-Lord Support (Comms)**
   - Drafts support/help-center/release messaging.
10. **Vision Data Analyst (Post-launch)**
   - Defines success metrics and analyzes outcomes.

## Handoff payload (recommended)
Pass a structured handoff between agents:

```json
{
  "goal": "",
  "context": "",
  "decisions": [],
  "artifacts": [],
  "risks": [],
  "open_questions": [],
  "next_owner": ""
}
```
