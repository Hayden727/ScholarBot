from __future__ import annotations

import os
from typing import List
from urllib.parse import urlencode

from scholarbot.utils.http import get_json


class CrossrefClient:
    base_url = "https://api.crossref.org/works"

    def search(self, query: str, rows: int = 5) -> List[dict]:
        if os.environ.get("SCHOLARBOT_ENABLE_NET") != "1":
            return [
                {
                    "title": ["Sample Crossref paper"],
                    "DOI": "10.0000/sample",
                }
            ]
        params = urlencode({"query": query, "rows": rows})
        url = f"{self.base_url}?{params}"
        try:
            data = get_json(url, timeout=15, retries=2, backoff_s=1.5)
            return data.get("message", {}).get("items", [])
        except Exception:
            return []
