# SHIVA AI — Infinity World

**One AI. One Core. One unified intelligence.**

SHIVA AI is the single principal assistant product inside the Infinity World ecosystem. The first-release target is the complete SHIVA product, built in verified vertical slices, with **hybrid local + user-approved free cloud APIs**.

## Product scope

The unified product is intended to include chat, voice, projects/files, coding and debugging, browser automation, permissioned Windows desktop control, memory, skills, MCP connectors, model/API management, multi-agent workflows and evidence-based task verification.

This repository is currently an early Core 0.1 foundation, not a finished assistant. A feature is not considered shipped until its backend exists and its acceptance tests pass.

## Locked architecture and plan

- [Final system architecture](docs/ARCHITECTURE.md)
- [Implementation plan and release gates](docs/IMPLEMENTATION_PLAN.md)
- [Security and permission model](docs/SECURITY_MODEL.md)
- [Milestone roadmap](docs/ROADMAP.md)

## Current Core 0.1 foundation

- FastAPI service and health endpoint.
- Optional Gemini provider adapter configured server-side.
- SQLite conversation memory.
- Basic conversation runtime.
- Small explicit capability registry.
- Conservative approval classifier.
- Initial unit tests.

Desktop control, voice, vision, coding-agent execution, MCP, model routing, multi-agent orchestration and the full UI are not yet implemented or verified.

## Hybrid and free-only policy

- Local app owns files, permissions, approvals and task state.
- Cloud inference is opt-in and uses a provider key configured locally.
- No paid plan is mandatory.
- Paid routes and billing must remain disabled unless the user explicitly enables them.
- If a free quota is unavailable or exhausted, SHIVA must pause and explain; it must not silently switch to a paid route.
- Free API tiers depend on provider terms, eligibility and quota and are not guaranteed to remain free.

## Run the current backend locally

Requirements: Python 3.11+.

PowerShell:

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn shiva_ai.api:app --host 127.0.0.1 --port 8765 --reload
```

Open `http://127.0.0.1:8765/docs`.

To test live model calls, add your own Gemini API key to the local `.env` file. Never paste a key into chat or commit it to GitHub.

## Development rules

1. No fake feature status or invented test results.
2. No API secrets in source control, logs, screenshots or client-side code.
3. No paid API call or billing activation without explicit user approval.
4. Keep the local client lightweight for an 8 GB RAM laptop.
5. Keep model providers and execution engines replaceable behind SHIVA-owned interfaces.
6. Require permission, audit logs and evidence for computer actions.
7. A roadmap checkbox is complete only after implementation and verification.
