from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from scholarbot.planning.models import PlanStep


@dataclass
class AgentResult:
    agent: str
    summary: str
    artifacts: dict


class Agent(Protocol):
    name: str

    def execute(self, step: PlanStep) -> AgentResult:
        ...
