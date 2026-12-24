"""Meta-test: every committed ``recipes/*/conda-forge.yml`` carries a ``bot.inspection`` the bot schema allows.

conda-smithy checks a recipe's ``bot`` block against regro/cf-scripts' ``cf_tick_schema.json``, and a
value outside its enum fails ``conda-smithy recipe-lint --conda-forge`` on that recipe ("is not valid
under any of the given schemas"). Upstream narrowed the enum to ``hint``, ``update`` and ``disabled``;
on 2026-12-23, 2,999 of the 3,027 files here still carried ``update-grayskull``, ``hint-all`` or
``update-all``.

The allowed values are read from the vendored schema (``tests/fixtures/conda_smithy/``), never spelled
here, so refreshing that file is what moves this test. A file with no ``bot`` block or no
``inspection`` key is not judged: the key is optional and the schema gives it a default.
"""
from __future__ import annotations

import json
from pathlib import Path

import yaml

from _smithy_maintainer_stub import VENDORED_BOT_SCHEMA

_REPO_ROOT = Path(__file__).resolve().parents[5]
_RECIPES_DIR = _REPO_ROOT / "recipes"
_SHOWN = 20


def _allowed_inspection_values() -> set[str]:
    schema = json.loads(VENDORED_BOT_SCHEMA.read_text(encoding="utf-8"))
    return set(schema["$defs"]["BotConfigInspectionChoice"]["enum"])


def _offenders(recipes_dir: Path, allowed: set[str]) -> list[str]:
    """``<recipe>: <value>`` for each ``conda-forge.yml`` whose ``bot.inspection`` is not allowed."""
    found: list[str] = []
    for path in sorted(recipes_dir.glob("*/conda-forge.yml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        bot = data.get("bot") if isinstance(data, dict) else None
        if not isinstance(bot, dict) or "inspection" not in bot:
            continue
        value = bot["inspection"]
        if value not in allowed:
            found.append(f"{path.parent.name}: {value}")
    return found


def test_the_scan_reports_a_value_outside_the_schema(tmp_path):
    """The scan itself is held: a retired value is reported, an allowed one and an absent key are not."""
    allowed = _allowed_inspection_values()
    assert allowed, "the vendored bot schema lists no bot.inspection value"
    good = sorted(allowed)[0]
    for name, text in (
        ("retired", "bot:\n  inspection: not-a-bot-inspection-value\n"),
        ("allowed", f"bot:\n  inspection: {good}\n"),
        ("no-key", "bot:\n  automerge: true\n"),
        ("no-bot", "conda_build_tool: rattler-build\n"),
    ):
        (tmp_path / name).mkdir()
        (tmp_path / name / "conda-forge.yml").write_text(text, encoding="utf-8")
    assert _offenders(tmp_path, allowed) == ["retired: not-a-bot-inspection-value"]


def test_every_recipe_bot_inspection_value_is_in_the_bot_schema():
    allowed = _allowed_inspection_values()
    offenders = _offenders(_RECIPES_DIR, allowed)
    assert not offenders, (
        f"{len(offenders)} recipes/*/conda-forge.yml carry a bot.inspection the bot schema does not allow "
        f"({sorted(allowed)}); the first {min(len(offenders), _SHOWN)}: {offenders[:_SHOWN]}. "
        "A retired `hint-*` value becomes `hint`, a retired `update-*` value becomes `update`."
    )
