from pathlib import Path

import pytest

from shiva_ai.memory import ConversationStore
from shiva_ai.safety import classify_action
from shiva_ai.tools import build_default_registry


def test_conversation_store_round_trip(tmp_path: Path) -> None:
    store = ConversationStore(tmp_path / "memory.sqlite3")
    store.add("c1", "user", "Hello")
    store.add("c1", "assistant", "Namaste")
    assert [item["content"] for item in store.recent("c1")] == ["Hello", "Namaste"]


def test_conversation_store_rejects_invalid_role(tmp_path: Path) -> None:
    store = ConversationStore(tmp_path / "memory.sqlite3")
    with pytest.raises(ValueError):
        store.add("c1", "system", "not allowed")


def test_conversation_store_limits_history(tmp_path: Path) -> None:
    store = ConversationStore(tmp_path / "memory.sqlite3")
    for number in range(15):
        store.add("c1", "user", str(number))
    assert [item["content"] for item in store.recent("c1", limit=3)] == ["12", "13", "14"]


def test_default_tools_are_explicit_and_safe() -> None:
    registry = build_default_registry()
    assert registry.execute("project_identity")["assistant"] == "SHIVA AI"
    assert "time_now" in {item["name"] for item in registry.describe()}
    with pytest.raises(KeyError):
        registry.execute("run_shell")


def test_approval_gate_is_conservative() -> None:
    assert classify_action("shell.execute").requires_approval is True
    assert classify_action("desktop.input").requires_approval is True
    assert classify_action("desktop.unknown").requires_approval is True
    assert classify_action("time_now").requires_approval is False
