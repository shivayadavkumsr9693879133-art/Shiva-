# SHIVA AI — Infinity World

**One AI. One Core. One unified intelligence.**

Shiva AI is the principal AI assistant inside the Infinity World ecosystem. The project unifies the earlier Sagar AI, Maya AI and Shiva AI discussions into one product identity; these are not separate assistants.

The long-term goal is a capable, permissioned, Jarvis-like personal agent: conversation, reasoning, memory, research, coding, tools, browser and desktop automation, multimodal interaction, and verified task execution.

## Current implementation: Core 0.1

This repository now starts with a small, testable Python service:

- FastAPI application and health endpoint.
- Gemini API provider adapter, configured only through environment variables.
- SQLite conversation memory.
- Agent runtime that loads recent context and calls the provider.
- Explicit tool registry with a deliberately small safe tool set.
- Action-risk gate that marks consequential actions as approval-required.
- Automated tests for memory, tools and approval classification.

This is a foundation, not a claim that the complete Jarvis assistant is finished. Desktop control, voice, vision, multi-agent orchestration, API discovery, MCP integrations and the UI are later milestones.

## Architecture

```text
Infinity World
└── SHIVA AI
    ├── Core API (FastAPI)
    ├── Agent Runtime
    ├── Provider Interface
    │   └── Gemini adapter (optional API key)
    ├── Memory (SQLite for local development)
    ├── Capability Registry
    ├── Action Safety / Approval Gate
    └── Future modules
        ├── MCP and integrations
        ├── Browser and desktop companion
        ├── Voice and multimodal I/O
        ├── Multi-agent orchestration
        └── API Intelligence / Infinity Loop
```

## Requirements

- Python 3.11+
- Windows, macOS or Linux
- No local GPU is required for the cloud-provider path.

## Run locally

PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn shiva_ai.api:app --host 127.0.0.1 --port 8765 --reload
```

Then open `http://127.0.0.1:8765/docs`.

Add a Gemini API key to `.env` only when ready to test live model calls:

```env
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.5-flash
```

The key is read server-side and must never be committed. No billing, paid plan or automatic upgrade is enabled by this project.

## API

- `GET /health` — service and provider configuration status (never returns the key).
- `GET /v1/tools` — registered capabilities.
- `POST /v1/chat` — conversation turn.
- `GET /v1/memory/{conversation_id}` — recent conversation history.
- `POST /v1/approvals/check` — classify an action before execution.

Example chat request:

```json
{
  "conversation_id": "local-demo",
  "message": "Hello Shiva"
}
```

## Safety boundary

The first milestone does not expose arbitrary shell execution, unrestricted file access, email sending, purchases or other consequential actions. The approval gate is a classification primitive, not a complete authorization system. Real computer-control tools must be separately sandboxed, permissioned, logged and verified before they are enabled.

## Development principles

1. No fake feature status: a capability is complete only after implementation and verification.
2. No secret keys in source control, logs or client-side code.
3. No paid API or billing activation without the user's explicit approval.
4. Prefer cloud inference on low-memory devices; keep the local companion lightweight.
5. Preserve provider interchangeability rather than coupling the core to one model vendor.
6. Add tests with each meaningful capability.

See [docs/ROADMAP.md](docs/ROADMAP.md) for milestone sequencing.
