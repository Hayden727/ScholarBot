from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.core.llm import LLMClient, Message
from scholarbot.planning.models import PlanStep


class PlannerAgent:
    name = "planner"

    def __init__(self, llm: LLMClient) -> None:
        self.llm = llm

    def execute(self, step: PlanStep) -> AgentResult:
        messages = [
            Message(role="system", content="You are a senior research planner."),
            Message(role="user", content=f"Step: {step.title}\n{step.description}"),
        ]
        response = self.llm.complete(messages)
        return AgentResult(agent=self.name, summary=response.content, artifacts={})
