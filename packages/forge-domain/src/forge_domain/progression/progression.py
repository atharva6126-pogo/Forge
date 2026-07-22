"""Progression domain service.

STATUS: documented skeleton. See docs/XP_SYSTEM.md for the concrete curve.
"""

from __future__ import annotations

from forge_domain.progression.level import Level
from forge_domain.progression.xp import XP


class Progression:
    """Stateless domain service mapping accumulated XP to Level.

    Implemented as a *domain service* because the XP-to-Level curve is a rule that
    does not belong to any single entity or value object. It is pure: given the
    same total XP it always returns the same Level. The concrete curve is deferred.
    """

    def level_for(self, total_xp: XP) -> Level:
        """Return the Level corresponding to total accumulated XP.

        TODO(domain): implement the curve from docs/XP_SYSTEM.md.
        """
        raise NotImplementedError

    def xp_to_next_level(self, total_xp: XP) -> XP:
        """Return the XP remaining until the next level.

        TODO(domain): implement using ``level_for`` and the curve.
        """
        raise NotImplementedError
