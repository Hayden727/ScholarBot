from __future__ import annotations

from scholarbot.agents.base import AgentResult
from scholarbot.planning.models import PlanStep
from scholarbot.tools.search.arxiv import ArxivClient
from scholarbot.tools.search.crossref import CrossrefClient
from scholarbot.tools.search.serpapi_scholar import SerpApiScholarClient
from scholarbot.tools.search.semantic_scholar import SemanticScholarClient
from scholarbot.knowledge.query_expansion import expand_query
from scholarbot.knowledge.classify_subtopics import classify_subtopics
from scholarbot.core.llm import LLMClient
from scholarbot.utils.citations import normalize_sources, dedupe_and_sort_sources


class SearchAgent:
    name = "search"

    def __init__(self, llm: LLMClient) -> None:
        self.arxiv = ArxivClient()
        self.s2 = SemanticScholarClient()
        self.crossref = CrossrefClient()
        self.scholar = SerpApiScholarClient()
        self.llm = llm

    def execute(self, step: PlanStep) -> AgentResult:
        seed_query = step.metadata.get("query") or step.description
        target_count = step.metadata.get("target_count", 60)
        per_query = step.metadata.get("per_query", 10)
        expansion = expand_query(self.llm, seed_query, max_queries=8)
        queries = expansion.get("queries", [seed_query])
        artifacts = {
            "queries": queries,
            "subtopics": expansion.get("subtopics", []),
        }
        all_sources = []
        for query in queries:
            artifacts_batch = {
                "arxiv": self.arxiv.search(query, max_results=per_query),
                "semantic_scholar": self.s2.search(query, limit=per_query),
                "crossref": self.crossref.search(query, rows=per_query),
                "google_scholar": self.scholar.search(query, limit=per_query),
            }
            batch_sources = normalize_sources(artifacts_batch)
            all_sources.extend(batch_sources)
            if len(dedupe_and_sort_sources(all_sources)) >= target_count:
                break
        artifacts["sources"] = dedupe_and_sort_sources(all_sources)
        classified = classify_subtopics(
            self.llm, seed_query, artifacts["sources"], max_subtopics=6
        )
        subtopics = classified.get("subtopics", [])
        notes = classified.get("notes", {})
        artifacts["classified_subtopics"] = subtopics
        artifacts["subtopic_notes"] = notes
        summary = f"Collected {len(artifacts['sources'])} sources across expanded queries."
        return AgentResult(agent=self.name, summary=summary, artifacts=artifacts)
