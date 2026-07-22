"""forge-ai — provider-agnostic AI interfaces.

Forge is written against *an* LLM and *an* embedding model, never a specific
vendor. Concrete adapters (OpenAI, Anthropic, local models) implement the ports
defined here and are wired in at the composition root. See docs/AI_ARCHITECTURE.md.
"""

from __future__ import annotations

__all__ = ["__version__"]

__version__ = "0.0.0"
