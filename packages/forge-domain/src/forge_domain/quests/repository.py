"""Quest repository port."""

from __future__ import annotations

from typing import Protocol

from forge_domain.quests.quest import Quest, QuestId
from forge_domain.shared.repository import Repository


class QuestRepository(Repository[QuestId, Quest], Protocol):
    """Persistence port for the :class:`Quest` aggregate. Adapter in ``forge_core``."""
