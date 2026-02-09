from __future__ import annotations

from pathlib import Path
from typing import Optional

from scholarbot.core.config import AppConfig
from scholarbot.utils.jsonc import load_jsonc


def load_config(path: Optional[str]) -> AppConfig:
    if not path:
        return AppConfig()
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    data = load_jsonc(str(config_path))
    return AppConfig.from_dict(data)
