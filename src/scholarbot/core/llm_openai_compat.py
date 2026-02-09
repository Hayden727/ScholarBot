from __future__ import annotations

import json
import os
import urllib.request
from dataclasses import dataclass
from typing import Iterable, List, Optional

from scholarbot.core.config import LLMProviderConfig
from scholarbot.core.llm import LLMClient, LLMResponse, Message


@dataclass
class OpenAICompatLLM(LLMClient):
    provider: LLMProviderConfig

    def _get_api_key(self) -> str:
        if self.provider.api_key:
            return self.provider.api_key
        if self.provider.api_key_env:
            value = os.environ.get(self.provider.api_key_env)
            if value:
                return value
        raise ValueError(f"Missing API key for provider '{self.provider.name}'.")

    def _build_url(self) -> str:
        base_url = (self.provider.base_url or "https://api.openai.com").rstrip("/")
        return f"{base_url}/v1/chat/completions"

    def complete(self, messages: List[Message]) -> LLMResponse:
        payload = {
            "model": self.provider.model,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "temperature": self.provider.temperature,
            "max_tokens": self.provider.max_tokens,
        }
        data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            self._build_url(),
            data=data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self._get_api_key()}",
            },
            method="POST",
        )
        timeout_s = int(self.provider.extra.get("timeout_s", 60))
        try:
            with urllib.request.urlopen(request, timeout=timeout_s) as response:
                body = response.read().decode("utf-8")
        except TimeoutError as exc:
            raise RuntimeError(
                f"LLM request timed out after {timeout_s}s. Increase provider.extra.timeout_s."
            ) from exc
        parsed = json.loads(body)
        content = parsed["choices"][0]["message"]["content"]
        usage = parsed.get("usage", {})
        tokens_used = int(usage.get("total_tokens", 0))
        return LLMResponse(content=content, tokens_used=tokens_used)

    def stream(self, messages: List[Message]) -> Iterable[str]:
        # Streaming is not implemented for the compat client.
        yield self.complete(messages).content
