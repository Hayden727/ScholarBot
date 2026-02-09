from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Tuple


@dataclass
class MemoryItem:
    key: str
    value: str
    metadata: dict


class ShortTermMemory:
    def __init__(self, capacity: int = 50) -> None:
        self.capacity = capacity
        self._items: List[MemoryItem] = []

    def add(self, item: MemoryItem) -> None:
        self._items.append(item)
        if len(self._items) > self.capacity:
            self._items.pop(0)

    def recent(self) -> List[MemoryItem]:
        return list(self._items)


class LongTermMemory:
    def __init__(self, path: str, vector_dim: int = 128) -> None:
        self.path = Path(path)
        self.vector_dim = vector_dim
        self._init_db()

    def _init_db(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memory (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    metadata TEXT NOT NULL,
                    embedding BLOB NOT NULL
                )
                """
            )

    def _embed(self, text: str) -> List[float]:
        # Deterministic hash-based embedding for offline demo.
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        values = [b / 255.0 for b in digest]
        if len(values) < self.vector_dim:
            values = (values * (self.vector_dim // len(values) + 1))[: self.vector_dim]
        return values[: self.vector_dim]

    def upsert(self, item: MemoryItem) -> None:
        embedding = json.dumps(self._embed(item.value))
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO memory (key, value, metadata, embedding) VALUES (?, ?, ?, ?)",
                (item.key, item.value, json.dumps(item.metadata), embedding),
            )

    def search(self, query: str, top_k: int = 5) -> List[Tuple[MemoryItem, float]]:
        query_emb = self._embed(query)
        scored: List[Tuple[MemoryItem, float]] = []
        with sqlite3.connect(self.path) as conn:
            rows = conn.execute("SELECT key, value, metadata, embedding FROM memory").fetchall()
        for key, value, metadata, embedding_json in rows:
            emb = json.loads(embedding_json)
            score = _cosine_similarity(query_emb, emb)
            scored.append((MemoryItem(key=key, value=value, metadata=json.loads(metadata)), score))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]


def _cosine_similarity(a: Iterable[float], b: Iterable[float]) -> float:
    a_list = list(a)
    b_list = list(b)
    if not a_list or not b_list:
        return 0.0
    dot = sum(x * y for x, y in zip(a_list, b_list))
    norm_a = sum(x * x for x in a_list) ** 0.5
    norm_b = sum(y * y for y in b_list) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)
