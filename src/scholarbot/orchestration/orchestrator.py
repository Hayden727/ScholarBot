from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Any

from scholarbot.agents.base import Agent, AgentResult
from scholarbot.planning.models import Plan


@dataclass
class OrchestrationState:
    plan: Plan
    step_index: int = 0
    history: List[str] = None
    artifacts: Dict[str, Any] = None

    def __post_init__(self) -> None:
        if self.history is None:
            self.history = []
        if self.artifacts is None:
            self.artifacts = {}


class Orchestrator:
    def __init__(self, agents: Dict[str, Agent]) -> None:
        self.agents = agents

    def run(self, plan: Plan) -> List[AgentResult]:
        state = OrchestrationState(plan=plan)
        results: List[AgentResult] = []
        while state.step_index < len(plan.steps):
            step = plan.steps[state.step_index]
            step.metadata["context"] = {
                "history": list(state.history),
                "artifacts": state.artifacts,
                "sources": state.artifacts.get("sources", []),
            }
            agent = self._select_agent(step)
            result = agent.execute(step)
            results.append(result)
            state.history.append(result.summary)
            if result.artifacts:
                state.artifacts.update(result.artifacts)
            state.step_index += 1
        return results

    def _select_agent(self, step) -> Agent:
        # Simple routing by step title keywords.
        title = step.title.lower()
        if "collect" in title or "source" in title:
            return self.agents["search"]
        if "synthesize" in title:
            return self.agents["analysis"]
        if "report" in title:
            return self.agents["report"]
        return self.agents["planner"]
