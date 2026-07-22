"""Settings validation tests."""

from __future__ import annotations

import pytest

from forge_core.config import Settings, get_settings


def test_settings_have_sensible_defaults() -> None:
    settings = Settings()
    assert settings.environment == "development"
    assert settings.database_url.startswith("postgresql")


def test_get_settings_is_cached() -> None:
    assert get_settings() is get_settings()


def test_environment_can_be_overridden(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "production")
    assert Settings().environment == "production"
