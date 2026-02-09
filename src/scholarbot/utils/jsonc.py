from __future__ import annotations

import json
from typing import Any


def loads_jsonc(text: str) -> Any:
    stripped = _strip_jsonc(text)
    return json.loads(stripped)


def load_jsonc(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as handle:
        return loads_jsonc(handle.read())


def _strip_jsonc(text: str) -> str:
    result = []
    i = 0
    in_string = False
    escape = False
    length = len(text)
    while i < length:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < length else ""
        if in_string:
            result.append(ch)
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == "\"":
                in_string = False
            i += 1
            continue
        if ch == "\"":
            in_string = True
            result.append(ch)
            i += 1
            continue
        if ch == "/" and nxt == "/":
            # Line comment
            i += 2
            while i < length and text[i] not in ("\n", "\r"):
                i += 1
            continue
        if ch == "/" and nxt == "*":
            # Block comment
            i += 2
            while i + 1 < length and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        result.append(ch)
        i += 1
    return "".join(result)
