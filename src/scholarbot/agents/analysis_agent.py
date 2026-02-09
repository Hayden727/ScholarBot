from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.core.llm import LLMClient, Message
from scholarbot.planning.models import PlanStep
from scholarbot.utils.citations import format_sources


class AnalysisAgent:
    name = "analysis"

    def __init__(self, llm: LLMClient) -> None:
        self.llm = llm

    def execute(self, step: PlanStep) -> AgentResult:
        context = step.metadata.get("context", {})
        sources = context.get("sources", [])
        subtopics = context.get("artifacts", {}).get("classified_subtopics", [])
        subtopic_notes = context.get("artifacts", {}).get("subtopic_notes", {})
        focus = step.metadata.get("focus", "methods")
        min_words = step.metadata.get("min_words", 1200)
        source_lines = format_sources(sources[:8])
        sources_block = "\n".join(source_lines) if source_lines else "No sources."
        subtopic_block = "\n".join([f"- {s}" for s in subtopics]) if subtopics else "None"
        messages = [
            Message(role="system", content="You are a research analyst."),
            Message(
                role="user",
                content=(
                    f"Step: {step.title}\n{step.description}\n\n"
                    "Use the sources below. Produce a detailed, paper-like output with sections.\n"
                    "Use these exact headings for three required sections:\n"
                    "研究现状, 方法对比, 未充分研究方向.\n"
                    "Also include sections for: Abstract, Evidence Map, Results, Risks, Gaps, "
                    "Limitations, and Future Work.\n"
                    f"Focus extra detail on: {focus}.\n"
                    f"Target length: at least {min_words} words.\n"
                    "Also include a section for each subtopic listed below. Each subtopic must "
                    "have its own heading and a detailed paragraph (300-500 words) comparing "
                    "methods and research findings within that subtopic.\n"
                    f"Subtopics:\n{subtopic_block}\n"
                    f"Subtopic notes:\n{subtopic_notes}\n"
                    "Evidence map must include 3+ categories and cite sources as [n].\n"
                    "Risks and gaps must include 3+ items each, with citations.\n"
                    "Cite sources as [n].\n\n"
                    f"Sources:\n{sources_block}"
                ),
            ),
        ]
        response = self.llm.complete(messages)
        return AgentResult(
            agent=self.name,
            summary=response.content,
            artifacts={"analysis": response.content},
        )
