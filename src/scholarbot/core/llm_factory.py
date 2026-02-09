from __future__ import annotations

import os
from typing import Tuple

from scholarbot.core.config import AppConfig, LLMProviderConfig
from scholarbot.core.llm import LLMClient, MockLLM
from scholarbot.core.llm_openai_compat import OpenAICompatLLM


class ProviderNotConfiguredError(RuntimeError):
    pass


def build_llm(config: AppConfig) -> Tuple[str, LLMClient]:
    for provider_name in config.provider_priority:
        provider = config.providers.get(provider_name)
        if provider_name == "mock":
            return provider_name, MockLLM()
        if provider is None:
            continue
        _ensure_api_key(provider)
        if provider_name in {"openai", "deepseek"}:
            return provider_name, OpenAICompatLLM(provider)
        if provider_name in {"anthropic", "ollama"}:
            raise NotImplementedError(
                f"Provider '{provider_name}' is configured but not wired yet."
            )
    raise ProviderNotConfiguredError("No usable LLM provider found in config.")


def _ensure_api_key(provider: LLMProviderConfig) -> None:
    if provider.api_key:
        return
    if provider.api_key_env and os.environ.get(provider.api_key_env):
        return
    raise ProviderNotConfiguredError(
        f"Missing API key for provider '{provider.name}'."
    )
