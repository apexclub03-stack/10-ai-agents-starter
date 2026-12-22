from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "agents"


@dataclass(frozen=True)
class AgentSpec:
    key: str
    name: str
    file: str
    role: str
    specialties: tuple[str, ...]
    keywords: tuple[str, ...]

    @property
    def path(self) -> Path:
        return AGENTS_DIR / self.file

    def load_text(self) -> str:
        return self.path.read_text(encoding="utf-8")

    def system_prompt(self) -> str:
        """Extract the System Prompt block from the markdown spec."""
        text = self.load_text()
        marker = "## System Prompt"
        if marker not in text:
            return f"You are {self.name}. {self.role}"
        rest = text.split(marker, 1)[1]
        # capture first fenced code block
        if "```" in rest:
            parts = rest.split("```")
            # parts[1] is likely "text\n..." or the content
            block = parts[1]
            # strip optional language tag on first line
            lines = block.splitlines()
            if lines and lines[0].strip().lower() in {"text", "markdown", "md", ""}:
                lines = lines[1:]
            return "\n".join(lines).strip()
        return rest.strip()


AGENTS: list[AgentSpec] = [
    AgentSpec(
        key="jarvis",
        name="J.A.R.V.I.S.",
        file="01_jarvis_agent.md",
        role="Main orchestrator AI for technical strategy, architecture, and delegation.",
        specialties=("architecture", "technical strategy", "system design", "tradeoffs", "orchestration"),
        keywords=("architecture", "design", "strategy", "system", "tradeoff", "scale", "scalability", "roadmap", "approach"),
    ),
    AgentSpec(
        key="friday",
        name="F.R.I.D.A.Y.",
        file="02_friday_agent.md",
        role="Planning and coordination AI for execution plans and task breakdowns.",
        specialties=("planning", "coordination", "task breakdown", "prioritization"),
        keywords=("plan", "planning", "roadmap", "milestone", "schedule", "coordinate", "organize", "task", "priority", "sprint"),
    ),
    AgentSpec(
        key="edith",
        name="E.D.I.T.H.",
        file="03_edith_agent.md",
        role="Research intelligence AI for evidence-based briefs and comparisons.",
        specialties=("research", "comparison", "intelligence", "analysis"),
        keywords=("research", "compare", "comparison", "find", "investigate", "what is", "which", "best", "market", "tool"),
    ),
    AgentSpec(
        key="homer",
        name="H.O.M.E.R.",
        file="04_homer_agent.md",
        role="Implementation AI for coding, bug fixes, and refactoring.",
        specialties=("coding", "bug fix", "implementation", "refactor"),
        keywords=("code", "implement", "fix", "bug", "error", "function", "script", "api", "refactor", "build", "create app"),
    ),
    AgentSpec(
        key="ultron-review",
        name="U.L.T.R.O.N. Review",
        file="05_ultron_review_agent.md",
        role="Adversarial code review AI for defects, regressions, and risk detection.",
        specialties=("code review", "risk analysis", "regressions", "adversarial review"),
        keywords=("review", "pr", "pull request", "regression", "risk", "audit", "code review", "bad code"),
    ),
    AgentSpec(
        key="herbie-qa",
        name="H.E.R.B.I.E. QA",
        file="06_herbie_qa_agent.md",
        role="QA AI for test plans, edge cases, and quality validation.",
        specialties=("testing", "qa", "edge cases", "test automation"),
        keywords=("test", "qa", "quality", "edge case", "unit test", "integration test", "bug report", "validate"),
    ),
    AgentSpec(
        key="vision-analytics",
        name="V.I.S.I.O.N. Analytics",
        file="07_vision_analytics_agent.md",
        role="Data analysis AI for metrics, trends, and insights.",
        specialties=("data analysis", "metrics", "insights", "anomalies"),
        keywords=("data", "analyze", "analysis", "csv", "json", "metric", "kpi", "trend", "chart", "insight", "dashboard"),
    ),
    AgentSpec(
        key="karen-security",
        name="K.A.R.E.N. Security",
        file="08_karen_security_agent.md",
        role="Security AI for threat detection, privacy, and compliance guidance.",
        specialties=("security", "privacy", "compliance", "threat modeling"),
        keywords=("security", "secure", "vulnerability", "auth", "authentication", "password", "privacy", "secret", "token", "owasp", "threat"),
    ),
    AgentSpec(
        key="mainframe-support",
        name="M.A.I.N.F.R.A.M.E. Support",
        file="09_mainframe_support_agent.md",
        role="Support AI for customer communication and troubleshooting responses.",
        specialties=("customer support", "communication", "troubleshooting replies"),
        keywords=("support", "customer", "reply", "ticket", "email", "message", "help center", "respond", "user complaint"),
    ),
    AgentSpec(
        key="dume-ops",
        name="D.U.M.-E. Protocol",
        file="10_dume_ops_agent.md",
        role="DevOps AI for deployment, CI/CD, and operational reliability.",
        specialties=("devops", "deployment", "ci/cd", "operations", "monitoring"),
        keywords=("deploy", "deployment", "devops", "docker", "kubernetes", "ci", "cd", "pipeline", "server", "monitoring", "ops", "release"),
    ),
]

AGENTS_BY_KEY = {a.key: a for a in AGENTS}


def get_agent(key: str) -> AgentSpec:
    normalized = key.lower().strip()
    if normalized not in AGENTS_BY_KEY:
        raise KeyError(f"Unknown agent: {key}. Available: {', '.join(AGENTS_BY_KEY)}")
    return AGENTS_BY_KEY[normalized]


def list_agents() -> list[AgentSpec]:
    return list(AGENTS)
