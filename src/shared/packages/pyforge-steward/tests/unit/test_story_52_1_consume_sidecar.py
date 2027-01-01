"""Story 52.1 — the template is never a module; mybmad is a consume sidecar.

Both left the suite's list on 2027-01-01, their repository gone (steward Story 249.1), so the register has no row of them.
The host still carries the `mybmad` tile and schema, and the register's § 4 says on what terms."""

from __future__ import annotations

import argparse
from pathlib import Path

import pytest
from pyforge.core import planning_store

from pyforge.steward.provision import ProvisionDuty

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Story 165.5: the companion sits where the fold (Story 164.4) left it, reached through the resolver.
REGISTER_RELATIVE = (
    planning_store.initiative_dir(Path(), "steward") / "pyforge-steward" / "adoption-register.md"
).as_posix()
#: The steward Spec, which absorbed the lifecycle Spec: its text lives on in the initiative ticket.
STEWARD_INITIATIVE_TICKET = (
    planning_store.initiative_dir(Path(), "steward") / "initiative-pyforge-steward.md"
).as_posix()
LIFECYCLE_SPEC = (
    "archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-bmad-suite-lifecycle/SPEC.md"
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root")


def _full_namespace(**overrides):
    base = {
        "module": None,
        "env": None,
        "runner": None,
        "list": False,
        "verify": False,
        "list_modules": False,
        "json": False,
    }
    base.update(overrides)
    return argparse.Namespace(**base)


def test_the_register_keeps_the_terms_of_the_mybmad_sidecar_and_no_row_of_either() -> None:
    text = (_repo_root() / REGISTER_RELATIVE).read_text(encoding="utf-8")
    assert not [line for line in text.splitlines() if line.startswith(("| 11 |", "| 13 |"))]
    section = " ".join(text[text.index("\n## 4. ") :].split())
    for term in ("consume sidecar", "schema mybmad", "`COMPONENT_OIDC_*`", "not `/console/`", "DEV FALLBACK ONLY"):
        assert term in section, term


def test_lifecycle_nongoals_name_authoring_tool_and_consume_sidecar() -> None:
    """SPEC.md was absorbed into spec-pyforge-steward (2026-09-17); nongoals
    live on the absorbing Spec + the adoption-register companion that stayed."""
    root = _repo_root()
    stub = (root / LIFECYCLE_SPEC).read_text(encoding="utf-8")
    assert "status: absorbed" in stub
    assert "absorbed-into: spec-pyforge-steward" in stub
    parent = (root / STEWARD_INITIATIVE_TICKET).read_text(encoding="utf-8")
    register = (root / REGISTER_RELATIVE).read_text(encoding="utf-8")
    corpus = parent + "\n" + register
    assert "authoring tool" in corpus
    assert "consume sidecar" in corpus
    assert "mybmad-dashboard into the platform" not in corpus


def test_provision_refuses_module_template_as_module() -> None:
    """The module set holds no row for the template, so the live tree refuses each of its names."""
    for name in ("module-template", "bmad-module-template", "template"):
        result = ProvisionDuty().run(_full_namespace(module=name))
        assert result.ok is False, name
        assert f"has no row named {name!r}" in result.summary
