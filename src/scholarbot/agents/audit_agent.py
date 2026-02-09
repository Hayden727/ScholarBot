from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.planning.models import PlanStep


class AuditAgent:
    name = "audit"

    def execute(self, step: PlanStep) -> AgentResult:
        summary = "Audit pass: no hallucination checks executed in demo."
        return AgentResult(agent=self.name, summary=summary, artifacts={})
