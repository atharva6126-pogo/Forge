"""Framework-agnostic model port.

STATUS: interface only. Concrete implementations wrap scikit-learn / XGBoost /
PyTorch (installed via the corresponding extra).
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Model[TFeatures, TTarget, TPrediction](ABC):
    """Port for a trainable, serialisable model.

    Generic over feature / target / prediction types so each concrete model states
    its own contract precisely (e.g. a quest-difficulty regressor vs. a habit
    classifier). Forge depends on this interface, never on a specific ML library,
    so a model can be re-implemented (sklearn -> PyTorch) without touching callers.
    See docs/ML_ARCHITECTURE.md.
    """

    @abstractmethod
    def fit(self, features: TFeatures, target: TTarget) -> None:
        """Train the model in place."""
        ...

    @abstractmethod
    def predict(self, features: TFeatures) -> TPrediction:
        """Produce predictions for the given features."""
        ...

    @abstractmethod
    def save(self, path: str) -> None:
        """Persist the trained model to ``path``."""
        ...

    @classmethod
    @abstractmethod
    def load(cls, path: str) -> Model[TFeatures, TTarget, TPrediction]:
        """Load a previously saved model from ``path``."""
        ...
