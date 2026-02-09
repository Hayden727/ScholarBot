from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.planning.models import PlanStep


class CodeAgent:
    name = "code"

    def execute(self, step: PlanStep) -> AgentResult:
        summary = "Code execution is disabled in demo."
        return AgentResult(agent=self.name, summary=summary, artifacts={})
