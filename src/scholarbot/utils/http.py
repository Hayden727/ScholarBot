from __future__ import annotations

import json
import time
import urllib.request
from urllib.error import HTTPError, URLError


def get_text(
    url: str,
    timeout: int = 10,
    retries: int = 3,
    backoff_s: float = 1.0,
) -> str:
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                return response.read().decode("utf-8")
        except HTTPError as exc:
            if exc.code in (429, 503) and attempt < retries:
                time.sleep(backoff_s * (2**attempt))
                continue
            raise
        except URLError:
            if attempt < retries:
                time.sleep(backoff_s * (2**attempt))
                continue
            raise
    raise RuntimeError("Failed to fetch URL after retries.")


def get_json(
    url: str,
    timeout: int = 10,
    retries: int = 3,
    backoff_s: float = 1.0,
) -> dict:
    text = get_text(url, timeout=timeout, retries=retries, backoff_s=backoff_s)
    return json.loads(text)
