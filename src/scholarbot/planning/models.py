from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class PlanStep:
    id: str
    title: str
    description: str
    success_criteria: str
    fallback: Optional[str] = None
    depends_on: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Plan:
    goal: str
    steps: List[PlanStep]
