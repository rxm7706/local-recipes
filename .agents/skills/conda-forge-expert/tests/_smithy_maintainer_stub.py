"""Local stand-ins for the network reads conda-smithy's lint makes.

CFE tests must not ask github.com whether a recipe maintainer exists
(``cfe-regression-net`` has no ``GH_TOKEN``; an unauthenticated HEAD from a
CI runner flaked on 2026-10-02), and must not fetch conda-smithy's two
remote lint files (mason Story 26.2: a DNS failure for
``raw.githubusercontent.com`` failed a local ``pr-preflight`` on 2026-10-22):

- ``linter.utils._try_fetch_url_content_cached`` fetches conda-forge-pinning's
  ``linter_hints/hints.toml`` (``load_linter_toml_metadata``) and its global
  ``conda_build_config.yaml`` (``get_global_pinning_python_min``). The stub
  answers ``None``, conda-smithy's own answer when a fetch fails, which the
  pinned version (``CFE_CONDA_SMITHY_SPEC`` in pixi.toml, 2026.12.22; steward
  Story 159.3) handles: no hints, no global ``python_min``. The 3.62.0 stub
  replaced ``load_linter_toml_metdata_internal``, which that line renamed.
- ``validate_schema.validate_json_schema`` resolves the ``bot`` property of a
  recipe's ``conda-forge.yml`` through a ``$ref`` to regro/cf-scripts'
  ``cf_tick_schema.json``. ``CONDA_SMITHY_BOT_SCHEMA_URI`` (conda-smithy's own
  override) points it at the vendored copy in
  ``tests/fixtures/conda_smithy/``, so a malformed ``bot`` block still fails.

``tests/conftest.py`` installs these in-process and, via a ``PYTHONPATH``
sitecustomize (``sitecustomize_source()``), in the conda-smithy child that
``validate_recipe.run_external_lint`` starts through ``pixi exec``. The
recipe factory's environment carries no ``conda_smithy``, so the tests that
check the stub run it in such a child too.
"""
from __future__ import annotations

from pathlib import Path

CFE_STUB_SMITHY_LOOKUPS_ENV = "CFE_STUB_SMITHY_MAINTAINER_LOOKUPS"
BOT_SCHEMA_URI_ENV = "CONDA_SMITHY_BOT_SCHEMA_URI"
VENDORED_BOT_SCHEMA = (
    Path(__file__).resolve().parent / "fixtures" / "conda_smithy" / "cf_tick_schema.json"
)


def stub_maintainer_exists(maintainer: str) -> bool:
    """Local answer: the named maintainer exists."""
    return True


def stub_team_exists(org_team: str) -> bool:
    """Local answer: the named org/team exists."""
    return True


def stub_remote_lint_file(url: str) -> None:
    """Local answer for conda-smithy's remote lint files: the fetch failed."""
    return None


def bot_schema_uri(schema: Path = VENDORED_BOT_SCHEMA) -> str:
    """A ``file://`` URI for ``schema`` (default: the vendored ``cf_tick_schema.json``).

    Not ``Path.as_uri()``: conda-smithy reads the path back as ``uri[7:]``
    without unquoting, so a percent-encoded space or non-ASCII character in
    the checkout path would not resolve.
    """
    return "file://" + str(schema)


def sitecustomize_source() -> str:
    """Self-contained sitecustomize that applies the stubs on interpreter start.

    The bot-schema URI travels in the environment, so the child needs no code
    for it.
    """
    return (
        "from __future__ import annotations\n\n"
        "def stub_maintainer_exists(maintainer: str) -> bool:\n"
        "    return True\n\n"
        "def stub_team_exists(org_team: str) -> bool:\n"
        "    return True\n\n"
        "def stub_remote_lint_file(url: str) -> None:\n"
        "    return None\n\n"
        "def apply_smithy_maintainer_stubs() -> None:\n"
        "    try:\n"
        "        import conda_smithy.lint_recipe as lint_recipe\n"
        "        import conda_smithy.linter.utils as linter_utils\n"
        "    except ImportError:\n"
        "        return\n"
        "    lint_recipe._maintainer_exists = stub_maintainer_exists\n"
        "    lint_recipe._team_exists = stub_team_exists\n"
        "    linter_utils._try_fetch_url_content_cached = stub_remote_lint_file\n\n"
        "apply_smithy_maintainer_stubs()\n"
    )
