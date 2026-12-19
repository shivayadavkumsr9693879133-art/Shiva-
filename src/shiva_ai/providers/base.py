"""Provider contract. Concrete adapters are added after live API validation."""

from dataclasses import dataclass
from typing import Protocol


class ProviderNotConfiguredError(RuntimeError):
    """Raised when no usable model provider is configured."""


@dataclass(frozen=True)
class ModelReply:
    text: str
    provider: str
    model: str


class ModelProvider(Protocol):
    name: str

    def generate(self, prompt: str) -> ModelReply:
        """Generate a response or raise a provider-specific error."""
