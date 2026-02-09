from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Protocol


@dataclass
class Message:
    role: str
    content: str


@dataclass
class LLMResponse:
    content: str
    tokens_used: int = 0


class LLMClient(Protocol):
    def complete(self, messages: List[Message]) -> LLMResponse:
        ...

    def stream(self, messages: List[Message]) -> Iterable[str]:
        ...


class MockLLM:
    def complete(self, messages: List[Message]) -> LLMResponse:
        last = messages[-1].content if messages else ""
        content = f"[mock-llm] {last}"
        return LLMResponse(content=content, tokens_used=len(content.split()))

    def stream(self, messages: List[Message]) -> Iterable[str]:
        yield self.complete(messages).content
