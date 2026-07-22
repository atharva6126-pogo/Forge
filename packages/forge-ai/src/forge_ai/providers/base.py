"""Provider-agnostic LLM port.

STATUS: interface only. Concrete adapters live outside this package (installed via
the ``openai`` / ``anthropic`` extras) and implement :class:`LLMProvider`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from dataclasses import dataclass
from enum import Enum


class Role(Enum):
    """Who authored a message in a conversation."""

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"


@dataclass(frozen=True)
class Message:
    """A single turn in a conversation."""

    role: Role
    content: str


@dataclass(frozen=True)
class CompletionRequest:
    """A vendor-neutral request for a chat completion."""

    messages: tuple[Message, ...]
    model: str
    temperature: float = 0.7
    max_tokens: int | None = None


@dataclass(frozen=True)
class CompletionResponse:
    """A vendor-neutral completion result, including token accounting for cost."""

    content: str
    model: str
    input_tokens: int
    output_tokens: int


class LLMProvider(ABC):
    """Port for a chat/completion LLM.

    A single interface means the rest of Forge depends on *an* LLM, not a vendor —
    so swapping providers, or routing per task (cheap model for classification,
    frontier model for reasoning), is a wiring/config decision, not a code rewrite.
    See docs/AI_ARCHITECTURE.md.
    """

    @abstractmethod
    async def complete(self, request: CompletionRequest) -> CompletionResponse:
        """Return a single completion for ``request``."""
        ...

    @abstractmethod
    def stream(self, request: CompletionRequest) -> AsyncIterator[str]:
        """Stream a completion for ``request`` as incremental text chunks."""
        ...
