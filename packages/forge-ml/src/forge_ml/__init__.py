"""forge-ml — framework-agnostic machine-learning interfaces.

Forge code depends on the model *ports* defined here, not on scikit-learn, XGBoost,
or PyTorch directly. Concrete implementations wrap those libraries (installed via
extras) and are wired in at the composition root. See docs/ML_ARCHITECTURE.md.
"""

from __future__ import annotations

from forge_ml.base import Model

__all__ = ["Model", "__version__"]

__version__ = "0.0.0"
