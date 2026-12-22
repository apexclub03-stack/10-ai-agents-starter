from __future__ import annotations

from dataclasses import dataclass, field

from .agents import AGENTS, AGENTS_BY_KEY, AgentSpec, get_agent
from .llm import LLMConfig, create_client


@dataclass
class RouteDecision:
    agent: AgentSpec
    reason: str
    scores: dict[str, int] = field(default_factory=dict)


class JarvisOrchestrator:
    """Main AI (J.A.R.V.I.S.) that routes tasks to specialist sub-agents."""

    def __init__(self, config: LLMConfig | None = None):
        self.config = config or LLMConfig.from_env()
        self.client = create_client(self.config)
        self.main_agent = get_agent("jarvis")
        self.history: list[dict[str, str]] = []

    def route(self, user_text: str, forced: str | None = None) -> RouteDecision:
        if forced:
            agent = get_agent(forced)
            return RouteDecision(agent=agent, reason=f"Manually selected by user ({agent.name}).")

        text = user_text.lower()
        scores: dict[str, int] = {a.key: 0 for a in AGENTS}
        for agent in AGENTS:
            for kw in agent.keywords:
                if kw in text:
                    # longer keywords get slightly more weight
                    scores[agent.key] += 2 if " " in kw else 1

        # Intent nudges for common requests.
        if any(x in text for x in ("plan", "roadmap", "steps", "milestone")):
            scores["friday"] += 2
        if any(x in text for x in ("code", "bug", "fix", "implement", "script", "function", "error")):
            scores["homer"] += 2
        if any(x in text for x in ("review", "audit", "pull request", "pr ")):
            scores["ultron-review"] += 2
        if any(x in text for x in ("test", "qa", "edge case")):
            scores["herbie-qa"] += 2
        if any(x in text for x in ("secure", "security", "vulnerability", "token", "password")):
            scores["karen-security"] += 2
        if any(x in text for x in ("deploy", "docker", "ci/cd", "pipeline", "kubernetes", "server")):
            scores["dume-ops"] += 2
        if any(x in text for x in ("analyze data", "csv", "metrics", "kpi", "dashboard")):
            scores["vision-analytics"] += 2
        if any(x in text for x in ("support reply", "customer", "ticket", "respond to user")):
            scores["mainframe-support"] += 2
        if any(x in text for x in ("research", "compare", "which is better", "find")):
            scores["edith"] += 2

        # Pick best non-main agent if it has signal; otherwise JARVIS handles directly.
        best_key = max(scores, key=lambda k: scores[k])
        best_score = scores[best_key]
        if best_score <= 0:
            agent = self.main_agent
            reason = "No specialist signal detected; J.A.R.V.I.S. will handle directly."
        else:
            agent = AGENTS_BY_KEY[best_key]
            reason = f"J.A.R.V.I.S. routed task to {agent.name} (match score: {best_score})."
        return RouteDecision(agent=agent, reason=reason, scores=scores)

    def build_messages(self, user_text: str, agent: AgentSpec) -> list[dict[str, str]]:
        specialist_prompt = agent.system_prompt()
        system = (
            "You are part of MARVEL AI Initiative, a local multi-agent system.\n"
            "MAIN AI: J.A.R.V.I.S. (orchestrator). Sub-agents: F.R.I.D.A.Y., E.D.I.T.H., H.O.M.E.R., "
            "U.L.T.R.O.N. Review, H.E.R.B.I.E. QA, V.I.S.I.O.N. Analytics, K.A.R.E.N. Security, "
            "M.A.I.N.F.R.A.M.E. Support, D.U.M.-E. Protocol.\n"
            f"Currently active agent: {agent.name} ({agent.key}).\n"
            f"Agent role: {agent.role}\n\n"
            "Follow the active agent's system prompt below. Be practical, professional, and clear. "
            "If the task needs another specialist, say so explicitly in 'Next steps' / handoff notes.\n\n"
            f"=== ACTIVE AGENT SYSTEM PROMPT ===\n{specialist_prompt}\n=== END SYSTEM PROMPT ==="
        )

        messages: list[dict[str, str]] = [{"role": "system", "content": system}]
        # include recent conversation context (small)
        messages.extend(self.history[-8:])
        messages.append({"role": "user", "content": user_text})
        return messages

    def ask(self, user_text: str, forced: str | None = None, dry_run: bool = False) -> dict:
        decision = self.route(user_text, forced=forced)
        messages = self.build_messages(user_text, decision.agent)
        result = {
            "agent_key": decision.agent.key,
            "agent_name": decision.agent.name,
            "reason": decision.reason,
            "model": self.config.model,
            "provider": self.config.provider,
            "response": "",
        }
        if dry_run:
            result["response"] = (
                "[DRY RUN] No model call made.\n"
                f"Selected agent: {decision.agent.name}\n"
                f"Reason: {decision.reason}\n"
                f"Model: {self.config.model}\n"
                "Prompt/messages were composed successfully."
            )
            return result

        response = self.client.chat(messages=messages)
        result["response"] = response

        # store short history for interactive mode
        self.history.append({"role": "user", "content": user_text})
        self.history.append({"role": "assistant", "content": f"[{decision.agent.name}] {response}"})
        return result

    def status(self) -> str:
        ok, msg = self.client.check()
        return ("OK" if ok else "WARN") + " - " + msg
