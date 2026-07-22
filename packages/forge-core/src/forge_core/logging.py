"""Structured logging setup (standard-library only — no extra dependency).

``json_logs=True`` selects a machine-readable formatter for production log
aggregation; otherwise a concise human formatter is used in local development.
"""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from logging.config import dictConfig
from typing import Any


class JsonFormatter(logging.Formatter):
    """Render log records as single-line JSON for structured ingestion."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def configure_logging(*, level: str = "INFO", json_logs: bool = False) -> None:
    """Configure process-wide logging once, at application startup."""
    formatter = "json" if json_logs else "console"
    dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "console": {
                    "format": "%(asctime)s %(levelname)-8s %(name)s: %(message)s",
                },
                "json": {"()": "forge_core.logging.JsonFormatter"},
            },
            "handlers": {
                "default": {
                    "class": "logging.StreamHandler",
                    "formatter": formatter,
                    "stream": "ext://sys.stdout",
                },
            },
            "root": {"handlers": ["default"], "level": level},
        }
    )


def get_logger(name: str) -> logging.Logger:
    """Return a named logger (thin wrapper for a single import surface)."""
    return logging.getLogger(name)
