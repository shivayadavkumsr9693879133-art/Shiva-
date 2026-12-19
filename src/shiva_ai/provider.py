"""Provider-neutral LLM interface and Gemini REST adapter."""

from __future__ import annotations

from typing import Protocol

import httpx


class ProviderError(RuntimeError):
    """Raised when a configured model provider cannot complete a request."""


class ProviderNotConfigured(ProviderError):
    """Raised when no model API key has been configured."""


class LLMProvider(Protocol):
    async def generate(self, messages: list[dict[str, str]]) -> str: ...


class GeminiProvider:
    def __init__(
        self,
        api_key: str,
        model: str = "gemini-2.5-flash",
        base_url: str = "https://generativelanguage.googleapis.com/v1beta",
        system_prompt: str = "You are Shiva AI, the principal assistant in Infinity World.",
        timeout: float = 45.0,
    ) -> None:
        self.api_key = api_key.strip()
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.system_prompt = system_prompt
        self.timeout = timeout

    async def generate(self, messages: list[dict[str, str]]) -> str:
        if not self.api_key:
            raise ProviderNotConfigured(
                "Gemini is not configured. Add GEMINI_API_KEY to the server-side .env file."
            )

        contents = []
        for item in messages:
            role = "model" if item["role"] == "assistant" else "user"
            contents.append({"role": role, "parts": [{"text": item["content"]}]})

        url = f"{self.base_url}/models/{self.model}:generateContent"
        payload = {
            "systemInstruction": {"parts": [{"text": self.system_prompt}]},
            "contents": contents,
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 2048},
        }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    url,
                    params={"key": self.api_key},
                    json=payload,
                )
                response.raise_for_status()
                data = response.json()
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            # Do not include request URLs: the provider key is a query parameter.
            raise ProviderError(f"Gemini request failed with HTTP {status}.") from None
        except httpx.HTTPError as exc:
            raise ProviderError(f"Gemini network request failed: {type(exc).__name__}.") from None

        candidates = data.get("candidates") or []
        if not candidates:
            feedback = data.get("promptFeedback", {})
            reason = feedback.get("blockReason", "no candidate returned")
            raise ProviderError(f"Gemini returned no response: {reason}.")
        parts = candidates[0].get("content", {}).get("parts", [])
        text = "".join(part.get("text", "") for part in parts).strip()
        if not text:
            raise ProviderError("Gemini returned an empty text response.")
        return text
