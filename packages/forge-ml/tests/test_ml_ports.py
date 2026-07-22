"""The ML model port is abstract."""

from __future__ import annotations

import pytest

from forge_ml.base import Model


def test_model_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        Model()  # type: ignore[abstract]
