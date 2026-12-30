"""Meta-tests for the gate registry (Story 96.4, DOCTOR-CAP-124).

Reads ``scripts/gate_flags.toml`` on the live tree.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_KEY = re.compile(r"^pyforge\.[a-z][a-z0-9_]*\.gate\.[a-z][a-z0-9_]*$")
_GUILD_KEY = re.compile(r"^pyforge\.guild\.gate\.[a-z][a-z0-9_]*$")

#: The protected set named on Story 96.4.
PROTECTED_GATES = (
    "flag_gate_check",
    "ledger-regression",
    "writer-lock",
    "record_loss_check",
    "secret_scans",
    "lint-types",
    "station_suites",
    "marshal_verification",
    "marshal_failed_review",
    "marshal_red_ci",
    "session_denials",
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "AGENTS.md").is_file() and (parent / "scripts" / "flag_gate_check.py").is_file():
            return parent
    raise AssertionError("repository root not found")


def _registry() -> list[dict]:
    path = _repo_root() / "scripts" / "gate_flags.toml"
    assert path.is_file(), f"gate registry missing: {path}"
    payload = tomllib.loads(path.read_text(encoding="utf-8"))
    rows = payload.get("gate")
    assert isinstance(rows, list) and rows, "gate registry holds no [[gate]] rows"
    return rows


def test_each_registry_row_names_one_well_formed_key() -> None:
    seen: set[str] = set()
    for row in _registry():
        name = row.get("name")
        key = row.get("key")
        assert isinstance(name, str) and name, row
        assert isinstance(key, str) and _KEY.fullmatch(key), f"{name}: {key!r} is not pyforge.<owner>.gate.<name>"
        assert name not in seen, f"duplicate gate {name}"
        seen.add(name)


def test_the_flag_gate_row_uses_a_guild_gate_key() -> None:
    rows = {row["name"]: row for row in _registry()}
    assert "flag_gate_check" in rows
    key = rows["flag_gate_check"]["key"]
    assert _GUILD_KEY.fullmatch(key), f"flag gate key {key!r} is not pyforge.guild.gate.<name>"


def test_each_protected_gate_is_marked() -> None:
    rows = {row["name"]: row for row in _registry()}
    missing = [name for name in PROTECTED_GATES if name not in rows]
    assert missing == [], f"protected gates missing from the registry: {missing}"
    unmarked = [name for name in PROTECTED_GATES if rows[name].get("protected") is not True]
    assert unmarked == [], f"protected gates not marked: {unmarked}"
