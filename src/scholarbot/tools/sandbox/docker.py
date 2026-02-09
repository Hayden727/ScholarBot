from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class SandboxResult:
    exit_code: int
    stdout: str
    stderr: str


class DockerSandbox:
    """
    Minimal Docker sandbox adapter placeholder.

    This class is intentionally non-functional until wired to the Docker CLI or SDK.
    It defines the interface expected by the code agent and experiment runner.
    """

    def __init__(self, image: str = "python:3.11-slim") -> None:
        self.image = image

    def run(self, command: List[str], timeout_s: int = 30) -> SandboxResult:
        raise NotImplementedError("Docker sandbox is not wired yet.")
