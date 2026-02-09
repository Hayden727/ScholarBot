from __future__ import annotations

import os
from typing import List
from urllib.parse import urlencode

from scholarbot.utils.http import get_json


class SemanticScholarClient:
    base_url = "https://api.semanticscholar.org/graph/v1/paper/search"

    def search(self, query: str, limit: int = 5) -> List[dict]:
        if os.environ.get("SCHOLARBOT_ENABLE_NET") != "1":
            return [
                {
                    "title": "Sample Semantic Scholar paper",
                    "paperId": "S2:000000",
                    "summary": "Offline placeholder result.",
                }
            ]
        params = urlencode(
            {"query": query, "limit": limit, "fields": "title,abstract,year,authors"}
        )
        url = f"{self.base_url}?{params}"
        try:
            data = get_json(url, timeout=15, retries=2, backoff_s=1.5)
            return data.get("data", [])
        except Exception:
            return []
