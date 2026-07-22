"""Embedding model port.

STATUS: interface only. Implementations may call a hosted API or run a local model
(installed via the ``embeddings`` extra). Vectors are stored/searched in Postgres
via pgvector. See docs/MEMORY_SYSTEM.md and docs/AI_ARCHITECTURE.md.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Embedding:
    """A dense vector representation of some text."""

    vector: tuple[float, ...]
    model: str


class EmbeddingModel(ABC):
    """Port for turning text into vectors for semantic search."""

    @property
    @abstractmethod
    def dimensions(self) -> int:
        """The fixed dimensionality of vectors this model produces."""
        ...

    @abstractmethod
    async def embed(self, text: str) -> Embedding:
        """Embed a single piece of text."""
        ...

    @abstractmethod
    async def embed_batch(self, texts: Sequence[str]) -> list[Embedding]:
        """Embed many texts at once (usually far cheaper than one-by-one)."""
        ...
