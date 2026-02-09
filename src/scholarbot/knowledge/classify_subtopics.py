from __future__ import annotations

import json
from typing import Any, Dict, List

from scholarbot.core.llm import LLMClient, Message


def classify_subtopics(
    llm: LLMClient,
    seed: str,
    sources: List[Dict[str, str]],
    max_subtopics: int = 6,
) -> Dict[str, Any]:
    sources_brief = [
        {
            "title": s.get("title"),
            "year": s.get("year"),
            "origin": s.get("origin"),
            "url": s.get("url"),
        }
        for s in sources[:50]
    ]
    prompt = (
        "Given a seed topic and a list of sources, cluster the sources into subtopics. "
        "Return JSON with fields: subtopics (list of names), assignments (list of objects with "
        "title and subtopic), and notes (short summary of each subtopic). Return JSON only."
    )
    messages = [
        Message(role="system", content="You are a research taxonomy analyst."),
        Message(
            role="user",
            content=(
                f"Seed topic: {seed}\n"
                f"Sources: {json.dumps(sources_brief, ensure_ascii=False)}\n"
                f"Max subtopics: {max_subtopics}\n{prompt}"
            ),
        ),
    ]
    response = llm.complete(messages).content
    return _safe_json(response)


def _safe_json(text: str) -> Dict[str, Any]:
    try:
        return json.loads(text)
    except Exception:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(text[start : end + 1])
            except Exception:
                return {}
        return {}
