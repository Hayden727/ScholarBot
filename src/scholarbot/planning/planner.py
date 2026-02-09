from __future__ import annotations

from dataclasses import dataclass
from typing import List

from scholarbot.core.llm import LLMClient, Message
from scholarbot.planning.models import Plan, PlanStep


@dataclass
class PlanningResult:
    plan: Plan
    rationale: str


class PlanningAgent:
    def __init__(self, llm: LLMClient) -> None:
        self.llm = llm

    def create_plan(self, goal: str) -> PlanningResult:
        prompt = (
            "Create a hierarchical research plan with 3-6 steps. "
            "Each step needs success criteria and a fallback."
        )
        messages = [
            Message(role="system", content="You are a planning agent."),
            Message(role="user", content=f"Goal: {goal}\n{prompt}"),
        ]
        response = self.llm.complete(messages)
        # Minimal deterministic plan for offline demo.
        steps: List[PlanStep] = [
            PlanStep(
                id="step-1",
                title="Clarify scope",
                description="Define research boundaries and key terms.",
                success_criteria="Scope is concise and measurable.",
                fallback="Request user clarification.",
            ),
            PlanStep(
                id="step-2",
                title="Collect sources",
                description="Gather papers and primary sources.",
                success_criteria="At least 8 relevant sources identified.",
                fallback="Broaden search terms.",
                depends_on=["step-1"],
            ),
            PlanStep(
                id="step-3",
                title="Synthesize",
                description="Summarize and extract key findings.",
                success_criteria="Evidence map and summary produced.",
                fallback="Focus on top 3 sources.",
                depends_on=["step-2"],
            ),
        ]
        plan = Plan(goal=goal, steps=steps)
        return PlanningResult(plan=plan, rationale=response.content)
