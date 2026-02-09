from __future__ import annotations

import os
from typing import List
from urllib.parse import quote_plus

from scholarbot.utils.http import get_text


class ArxivClient:
    base_url = "http://export.arxiv.org/api/query"

    def search(self, query: str, max_results: int = 5) -> List[dict]:
        if os.environ.get("SCHOLARBOT_ENABLE_NET") != "1":
            return [
                {
                    "title": "Sample arXiv paper",
                    "id": "arxiv:0000.00000",
                    "summary": "Offline placeholder result.",
                }
            ]
        safe_query = quote_plus(query)
        url = f"{self.base_url}?search_query=all:{safe_query}&start=0&max_results={max_results}"
        try:
            xml_text = get_text(url, timeout=15, retries=2, backoff_s=1.5)
            return _parse_arxiv(xml_text)
        except Exception:
            return []


def _parse_arxiv(xml_text: str) -> List[dict]:
    # Minimal XML parsing to avoid extra deps.
    results: List[dict] = []
    for entry in xml_text.split("<entry>")[1:]:
        title = _between(entry, "<title>", "</title>").strip()
        summary = _between(entry, "<summary>", "</summary>").strip()
        entry_id = _between(entry, "<id>", "</id>").strip()
        published = _between(entry, "<published>", "</published>").strip()
        authors = []
        for author_block in entry.split("<author>")[1:]:
            name = _between(author_block, "<name>", "</name>").strip()
            if name:
                authors.append(name)
        results.append(
            {
                "title": title,
                "summary": summary,
                "id": entry_id,
                "published": published,
                "authors": authors,
            }
        )
    return results


def _between(text: str, start: str, end: str) -> str:
    try:
        s = text.index(start) + len(start)
        e = text.index(end, s)
        return text[s:e]
    except ValueError:
        return ""
