from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Protocol


@dataclass
class MCPTool:
    name: str
    description: str
    input_schema: Dict[str, Any]


class MCPClient(Protocol):
    def list_tools(self) -> List[MCPTool]:
        ...

    def invoke(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        ...


class LocalMCPClient:
    def __init__(self, tools: Dict[str, MCPTool]) -> None:
        self._tools = tools

    def list_tools(self) -> List[MCPTool]:
        return list(self._tools.values())

    def invoke(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError("MCP invocation is not wired yet.")
