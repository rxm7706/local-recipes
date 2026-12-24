"""Every ``bot.inspection`` value the ``conda-forge.yml`` renderer writes is one the bot schema allows.

The schema is the vendored copy of regro/cf-scripts' ``cf_tick_schema.json``
(``tests/fixtures/conda_smithy/``), the file conda-smithy checks a recipe's ``bot`` block against.
The allowed values are read from that file and never spelled here. On 2026-12-23 upstream listed
``hint``, ``update`` and ``disabled`` while the renderer still wrote ``update-grayskull`` and
``hint-all``; no test said so, because the vendored copy was older than upstream and the one test
that compares the two is marked ``network``.
"""
from __future__ import annotations

import itertools
import json

import pytest
import yaml

from _smithy_maintainer_stub import VENDORED_BOT_SCHEMA

_FLAGS = ("compiled", "noarch_python", "python_wheel", "feedstock")


def _allowed_inspection_values() -> set[str]:
    schema = json.loads(VENDORED_BOT_SCHEMA.read_text(encoding="utf-8"))
    return set(schema["$defs"]["BotConfigInspectionChoice"]["enum"])


def test_the_bot_schema_names_its_inspection_values():
    """An empty or missing enum would let every value below pass."""
    assert _allowed_inspection_values(), "the vendored bot schema lists no bot.inspection value"


@pytest.mark.parametrize(
    "flags",
    list(itertools.product((False, True), repeat=len(_FLAGS))),
    ids=lambda flags: ",".join(name for name, on in zip(_FLAGS, flags) if on) or "none",
)
def test_rendered_inspection_value_is_in_the_bot_schema(load_module, flags):
    kwargs = dict(zip(_FLAGS, flags))
    rendered = load_module("_cfy_template.py").render_conda_forge_yml(**kwargs)
    inspection = yaml.safe_load(rendered)["bot"]["inspection"]
    allowed = _allowed_inspection_values()
    assert inspection in allowed, (
        f"render_conda_forge_yml({kwargs}) writes bot.inspection: {inspection}, "
        f"which the bot schema does not allow ({sorted(allowed)})"
    )
