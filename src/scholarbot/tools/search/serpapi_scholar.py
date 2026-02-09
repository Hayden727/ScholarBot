from __future__ import annotations

import os
from typing import List
from urllib.parse import urlencode

from scholarbot.utils.http import get_json


class SerpApiScholarClient:
    base_url = "https://serpapi.com/search.json"

    def __init__(self, api_key_env: str = "SERPAPI_API_KEY") -> None:
        self.api_key_env = api_key_env

    def search(self, query: str, limit: int = 5) -> List[dict]:
        api_key = os.environ.get(self.api_key_env)
        if not api_key:
            return []
        params = urlencode(
            {
                "engine": "google_scholar",
                "q": query,
                "num": limit,
                "api_key": api_key,
            }
        )
        url = f"{self.base_url}?{params}"
        try:
            data = get_json(url, timeout=20, retries=2, backoff_s=1.5)
        except Exception:
            return []
        return data.get("organic_results", [])
