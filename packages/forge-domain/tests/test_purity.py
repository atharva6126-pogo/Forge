"""The purity guard: forge_domain must import nothing from an outer layer.

This is the executable form of the Dependency Rule (docs/adr/0006). It scans the
source statically with the ``ast`` module, so the result never depends on what
happens to be installed in the shared workspace virtualenv.
"""

from __future__ import annotations

import ast
import pathlib
from collections.abc import Iterator

import forge_domain

# Roots that would signal a framework/infrastructure/AI dependency leaking inward.
BANNED_ROOTS = {
    "pydantic",
    "sqlalchemy",
    "fastapi",
    "starlette",
    "alembic",
    "redis",
    "openai",
    "anthropic",
    "httpx",
    "torch",
    "sklearn",
    "xgboost",
    "numpy",
    "pandas",
    "forge_core",
    "forge_ai",
    "forge_ml",
    "forge_api",
}


def _imported_roots(path: pathlib.Path) -> Iterator[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            yield node.module.split(".")[0]


def test_domain_imports_no_outer_layer() -> None:
    root = pathlib.Path(forge_domain.__file__).parent
    offenders: dict[str, set[str]] = {}
    for py in root.rglob("*.py"):
        banned = {r for r in _imported_roots(py) if r in BANNED_ROOTS}
        if banned:
            offenders[str(py.relative_to(root))] = banned
    assert not offenders, f"forge_domain must stay pure; found leaks: {offenders}"
