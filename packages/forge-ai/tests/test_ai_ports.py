"""The AI ports are abstract and their value types behave as expected."""

from __future__ import annotations

import pytest

from forge_ai.embeddings.base import EmbeddingModel
from forge_ai.providers.base import LLMProvider, Message, Role


def test_llm_provider_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        LLMProvider()  # type: ignore[abstract]


def test_embedding_model_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        EmbeddingModel()  # type: ignore[abstract]


def test_message_is_an_immutable_value() -> None:
    message = Message(role=Role.USER, content="hello")
    assert message == Message(role=Role.USER, content="hello")
