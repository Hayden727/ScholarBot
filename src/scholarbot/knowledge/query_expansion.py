from __future__ import annotations

import json
from typing import Any, Dict, List

from scholarbot.core.llm import LLMClient, Message


def expand_query(llm: LLMClient, seed: str, max_queries: int = 8) -> Dict[str, Any]:
    prompt = (
        "Given a research seed topic, produce JSON with fields:\n"
        "queries: list of search queries (strings)\n"
        "subtopics: list of subtopics for report sections\n"
        "synonyms: list of synonyms/related terms\n"
        "Return JSON only."
    )
    messages = [
        Message(role="system", content="You are a research librarian."),
        Message(role="user", content=f"Seed topic: {seed}\n{prompt}"),
    ]
    response = llm.complete(messages).content
    data = _safe_json(response)
    queries = data.get("queries", []) if isinstance(data, dict) else []
    subtopics = data.get("subtopics", []) if isinstance(data, dict) else []
    synonyms = data.get("synonyms", []) if isinstance(data, dict) else []
    # Fall back to basic expansion if needed.
    if not queries:
        queries = [seed]
    if len(queries) > max_queries:
        queries = queries[:max_queries]
    return {
        "queries": queries,
        "subtopics": subtopics,
        "synonyms": synonyms,
    }


def _safe_json(text: str) -> Dict[str, Any]:
    try:
        return json.loads(text)
    except Exception:
        # Attempt to find a JSON object in the text.
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(text[start : end + 1])
            except Exception:
                return {}
        return {}
