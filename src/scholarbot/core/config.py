from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional, List, Any


@dataclass
class LLMProviderConfig:
    name: str
    model: str
    base_url: Optional[str] = None
    api_key: Optional[str] = None
    api_key_env: Optional[str] = None
    temperature: float = 0.2
    max_tokens: int = 1024
    extra: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MemoryConfig:
    long_term_path: str = "data/memory.sqlite3"
    vector_dim: int = 128


@dataclass
class OrchestratorConfig:
    max_steps: int = 12
    allow_parallel: bool = True


@dataclass
class AppConfig:
    provider_priority: List[str] = field(default_factory=lambda: ["mock"])
    providers: Dict[str, LLMProviderConfig] = field(default_factory=dict)
    memory: MemoryConfig = field(default_factory=MemoryConfig)
    orchestrator: OrchestratorConfig = field(default_factory=OrchestratorConfig)
    mcp_endpoint: Optional[str] = None
    tool_timeouts_s: int = 30
    metadata: Dict[str, str] = field(default_factory=dict)
    notify: Dict[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "AppConfig":
        providers_data = data.get("providers", {})
        providers: Dict[str, LLMProviderConfig] = {}
        for name, cfg in providers_data.items():
            providers[name] = LLMProviderConfig(
                name=name,
                model=cfg.get("model", "mock-001"),
                base_url=cfg.get("base_url"),
                api_key=cfg.get("api_key"),
                api_key_env=cfg.get("api_key_env"),
                temperature=cfg.get("temperature", 0.2),
                max_tokens=cfg.get("max_tokens", 1024),
                extra=cfg.get("extra", {}),
            )
        return AppConfig(
            provider_priority=data.get("provider_priority", ["mock"]),
            providers=providers,
            memory=MemoryConfig(**data.get("memory", {})),
            orchestrator=OrchestratorConfig(**data.get("orchestrator", {})),
            mcp_endpoint=data.get("mcp_endpoint"),
            tool_timeouts_s=data.get("tool_timeouts_s", 30),
            metadata=data.get("metadata", {}),
            notify=data.get("notify", {}),
        )
