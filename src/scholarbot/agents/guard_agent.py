from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.planning.models import PlanStep


class GuardAgent:
    name = "guard"

    def __init__(self, mission: str) -> None:
        self.mission = mission

    def execute(self, step: PlanStep) -> AgentResult:
        summary = f"Guard check: step '{step.title}' aligns with mission '{self.mission}'."
        return AgentResult(agent=self.name, summary=summary, artifacts={})
