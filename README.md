# Shiva AI — Infinity World

**One AI. One Core. One unified project.**

Shiva AI is the principal AI assistant. Infinity World is the wider ecosystem around it. Historical names (Sagar AI and Maya AI) refer to earlier stages of this same project, not separate products.

The long-term goal is an advanced Jarvis-like personal assistant that can understand goals, plan work, use approved tools, operate a browser/computer, remember project context, and verify its results. This repository is the canonical engineering home for that system.

## Current milestone

**M0 foundation + first Shiva Core task-intake slice.** This is a real starter backend, not a claim that the complete assistant is finished.

Implemented in this first slice:
- FastAPI application and health endpoint.
- Capability endpoint with honest feature statuses.
- SQLite-backed task intake, listing, lookup, and queued-task cancellation.
- Provider interface boundary; no paid API is required to start the core.
- Automated tests and CI workflow.

Not implemented yet: model responses, autonomous task execution, browser/computer control, long-term memory, voice, multi-agent orchestration, or API auto-discovery.

## Stack decisions

- Python 3.11+ and FastAPI for the first backend.
- SQLite for the lightweight first local data store (suitable for the 8 GB RAM target).
- Provider adapters are modular. Gemini can be evaluated as the first cloud provider after key setup and live verification; no provider or billing is silently enabled.
- UI, desktop companion, browser tools, memory, and skill registry are added in staged milestones.

## Run locally

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn shiva_ai.main:app --reload --env-file .env
```

Open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs.

Run tests:

```powershell
python -m pytest
```

## Configuration

The core starts without an AI API key. The current milestone does not send prompts to any external model. Database location can be changed with `SHIVA_DATABASE_PATH`. Do not commit real API keys or secrets.

## Engineering rules

1. No fake connected/installed/running indicators.
2. A capability is only marked tested or verified when its tests and evidence exist.
3. No paid API, account change, purchase, or billing activation without explicit approval.
4. Computer and filesystem tools must be permission-scoped and logged before they can execute.
5. Prefer small, testable milestones over a one-shot giant build.

## Roadmap

- M0: Foundation and capability registry.
- M1: Mission Control UI shell.
- M2: Shiva Core planner, queue, progress, and execution lifecycle.
- M3: Verification, checkpoints, and recovery.
- M4: Workspace-scoped files and terminal.
- M5: GitHub and coding-agent workflow.
- M6: Model providers and budget-aware routing.
- M7: Browser and approved computer control.
- M8: Memory, project knowledge, and voice.
- M9: Skills, tools, monitoring, and scheduling.
- M10: Portability and release hardening.
