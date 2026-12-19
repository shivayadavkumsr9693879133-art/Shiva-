"""FastAPI entry point for the Shiva AI Core 0.1 service."""

from __future__ import annotations

import os
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .memory import ConversationStore
from .provider import GeminiProvider, ProviderError, ProviderNotConfigured
from .runtime import AgentRuntime
from .safety import classify_action
from .tools import build_default_registry


def _env(name: str, default: str = "") -> str:
    return os.getenv(name, default)


db_path = Path(_env("SHIVA_DB_PATH", ".shiva/shiva.sqlite3"))
store = ConversationStore(db_path)
provider = GeminiProvider(
    api_key=_env("GEMINI_API_KEY"),
    model=_env("GEMINI_MODEL", "gemini-2.5-flash"),
    base_url=_env("GEMINI_API_BASE", "https://generativelanguage.googleapis.com/v1beta"),
    system_prompt=_env(
        "SHIVA_SYSTEM_PROMPT",
        "You are Shiva AI, the principal assistant in Infinity World. Be truthful and explicit about uncertainty.",
    ),
)
runtime = AgentRuntime(store, provider)
tools = build_default_registry()

app = FastAPI(
    title="SHIVA AI Core",
    summary="The principal assistant service for Infinity World.",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class ChatRequest(BaseModel):
    conversation_id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=128)
    message: str = Field(min_length=1, max_length=12000)


class ApprovalRequest(BaseModel):
    action: str = Field(min_length=1, max_length=128)


@app.get("/")
async def root() -> dict[str, str]:
    return {"assistant": "SHIVA AI", "ecosystem": "Infinity World", "status": "core-online"}


@app.get("/health")
async def health() -> dict[str, object]:
    return {
        "status": "ok",
        "assistant": "SHIVA AI",
        "ecosystem": "Infinity World",
        "provider": "gemini",
        "provider_configured": bool(provider.api_key),
        "memory": "sqlite",
    }


@app.get("/v1/tools")
async def list_tools() -> dict[str, object]:
    return {"tools": tools.describe()}


@app.post("/v1/chat")
async def chat(request: ChatRequest) -> dict[str, str]:
    if not provider.api_key:
        raise HTTPException(
            status_code=503,
            detail="Model provider is not configured. Add GEMINI_API_KEY to the server .env file.",
        )
    try:
        answer = await runtime.chat(request.conversation_id, request.message)
    except ProviderNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ProviderError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return {"conversation_id": request.conversation_id, "assistant": "SHIVA AI", "reply": answer}


@app.get("/v1/memory/{conversation_id}")
async def read_memory(conversation_id: str) -> dict[str, object]:
    return {"conversation_id": conversation_id, "messages": store.recent(conversation_id, limit=100)}


@app.post("/v1/approvals/check")
async def check_approval(request: ApprovalRequest) -> dict[str, object]:
    decision = classify_action(request.action)
    return {
        "action": decision.action,
        "requires_approval": decision.requires_approval,
        "reason": decision.reason,
    }
