"""Explicit capability registry. No arbitrary command execution is exposed."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Any


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    handler: Callable[..., Any]
    requires_approval: bool = False


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"tool already registered: {tool.name}")
        self._tools[tool.name] = tool

    def describe(self) -> list[dict[str, Any]]:
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "requires_approval": tool.requires_approval,
            }
            for tool in self._tools.values()
        ]

    def execute(self, name: str, arguments: dict[str, Any] | None = None) -> Any:
        tool = self._tools.get(name)
        if tool is None:
            raise KeyError(f"unknown tool: {name}")
        if tool.requires_approval:
            raise PermissionError(f"tool requires explicit approval: {name}")
        return tool.handler(**(arguments or {}))


def build_default_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(
        Tool(
            name="time_now",
            description="Return the current UTC time in ISO-8601 format.",
            handler=lambda: datetime.now(timezone.utc).isoformat(),
        )
    )
    registry.register(
        Tool(
            name="project_identity",
            description="Return the canonical Shiva AI and Infinity World project identity.",
            handler=lambda: {
                "assistant": "SHIVA AI",
                "ecosystem": "Infinity World",
                "principle": "One AI, one core, one unified intelligence",
            },
        )
    )
    return registry
