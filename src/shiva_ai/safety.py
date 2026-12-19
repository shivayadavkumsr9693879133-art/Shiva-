"""Conservative action-risk classification for future tool execution."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ApprovalDecision:
    action: str
    requires_approval: bool
    reason: str


# These categories are intentionally conservative. This is a gate for planning,
# not a substitute for OS permissions, sandboxing, authentication or audit logs.
_APPROVAL_REQUIRED = {
    "shell.execute": "Running commands can change the system or expose data.",
    "file.write": "Writing or deleting files can cause irreversible changes.",
    "email.send": "Sending a message is an external side effect.",
    "purchase.create": "Purchases create financial obligations.",
    "browser.submit": "Submitting a web form may create an external side effect.",
    "desktop.input": "Desktop input can affect the user's active applications.",
}


def classify_action(action: str) -> ApprovalDecision:
    if action in _APPROVAL_REQUIRED:
        return ApprovalDecision(action, True, _APPROVAL_REQUIRED[action])
    if action.startswith(("shell.", "file.", "email.", "purchase.", "browser.", "desktop.")):
        return ApprovalDecision(
            action,
            True,
            "Unknown actions in a consequential capability group require approval by default.",
        )
    return ApprovalDecision(action, False, "No consequential side effect identified.")
