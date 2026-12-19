"""Conversation runtime joining memory and a provider-neutral model."""

from __future__ import annotations

from .memory import ConversationStore
from .provider import LLMProvider


class AgentRuntime:
    def __init__(self, store: ConversationStore, provider: LLMProvider) -> None:
        self.store = store
        self.provider = provider

    async def chat(self, conversation_id: str, message: str) -> str:
        clean_message = message.strip()
        if not clean_message:
            raise ValueError("message cannot be empty")
        self.store.add(conversation_id, "user", clean_message)
        context = self.store.recent(conversation_id, limit=12)
        answer = await self.provider.generate(
            [{"role": item["role"], "content": item["content"]} for item in context]
        )
        self.store.add(conversation_id, "assistant", answer)
        return answer
