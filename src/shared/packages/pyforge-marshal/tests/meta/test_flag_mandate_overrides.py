"""Meta-test: BMAD flag mandates live in the correct override tables (Story 74.3).

Parses `_bmad/custom/bmad-{agent-po,build,build-auto,tea}.toml`, asserts each mandate sits under
the table its skill's `customize.toml` declares, and asserts no leaf key collides with
`_bmad/custom/config.toml` at a different path (render_skill.py's ambiguous-config HALT).

Restated for BMAD v7 (steward Story 164.2, green-fix g7): v7 removed `bmad-spec`, so the Architect's mandate is the
Product Owner's persistent fact (`bmad-agent-po.toml`, `[agent]`), and `bmad-build` has lenses in place of
`review_layers`, so the `flag-mandate` layer is one lens in each of `quick_lenses` and `thorough_lenses`
(`docs/governance/bmad-override-dispositions.toml` records where each 6.x key went).

Marshal Story 141.1 (MARSHL-CAP-313): a dispatch launches `bmad-agent-dev`, the skill BMAD v7.3.0 builds with, so
its override carries the Builder's mandate too: the fact under `[agent]`, where v7.3.0 declares `persistent_facts`,
and the `flag-mandate` check as one entry of `workflow.extra_review_lenses`. The two Build skills stay installed as
deprecated aliases and keep their own tables.
"""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any

import pytest

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree


def _custom() -> Path:
    # tests/meta -> tests -> pyforge-marshal -> packages -> shared -> src -> repo root
    return Path(__file__).resolve().parents[6] / "_bmad" / "custom"


_BUILDER_SNIPPET = "Feature-flag governance (Builder)"
_DEV_LENS_SNIPPET = "Feature-flag mandate:"
_STORY96_SNIPPET = "Story spec frontmatter (Story 96.1)"
_ARCHITECT_SNIPPET = "Feature-flag governance (Architect)"
_TEA_SNIPPET = "Feature-flag governance (TEA)"


def _load(path: Path) -> dict[str, Any]:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def _find_scalar_leaf_paths(data: dict[str, Any], *, prefix: str = "") -> dict[str, list[str]]:
    """Map each scalar leaf key to the dotted paths where it appears."""
    out: dict[str, list[str]] = {}

    def walk(node: Any, path: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                child = f"{path}.{key}" if path else key
                if key == "agents" and not path:
                    continue
                walk(value, child)
        elif isinstance(node, list):
            return
        else:
            out.setdefault(path.rsplit(".", 1)[-1], []).append(path)

    walk(data, prefix)
    return out


def _facts_contain(table: dict[str, Any], snippet: str) -> bool:
    facts = table.get("persistent_facts")
    if not isinstance(facts, list):
        return False
    return any(isinstance(entry, str) and snippet in entry for entry in facts)


def _validate_mandate_tables(
    po: dict[str, Any], build: dict[str, Any], auto: dict[str, Any], tea: dict[str, Any], dev: dict[str, Any]
) -> None:
    assert "agent" in po and _facts_contain(po["agent"], _ARCHITECT_SNIPPET)
    assert "workflow" not in po or not _facts_contain(po.get("workflow", {}), _ARCHITECT_SNIPPET)
    assert "workflow" in build and _facts_contain(build["workflow"], _BUILDER_SNIPPET)
    for lens_set in ("quick_lenses", "thorough_lenses"):
        lenses = build.get("workflow", {}).get(lens_set)
        assert isinstance(lenses, list) and lenses, f"bmad-build.toml must carry [[workflow.{lens_set}]] lenses"
        flag_lens = next((lens for lens in lenses if isinstance(lens, dict) and lens.get("id") == "flag-mandate"), None)
        assert flag_lens is not None, f"bmad-build.toml must include [[workflow.{lens_set}]] id=flag-mandate"
    assert "workflow" in auto and _facts_contain(auto["workflow"], _BUILDER_SNIPPET)
    assert "agent" in tea and _facts_contain(tea["agent"], _TEA_SNIPPET)
    assert "workflow" not in tea or not _facts_contain(tea.get("workflow", {}), _TEA_SNIPPET)
    assert "agent" in dev and _facts_contain(dev["agent"], _BUILDER_SNIPPET), "bmad-agent-dev.toml [agent] facts"
    assert not _facts_contain(dev.get("workflow", {}), _BUILDER_SNIPPET)
    dev_lenses = dev.get("workflow", {}).get("extra_review_lenses")
    assert isinstance(dev_lenses, list) and any(
        isinstance(lens, str) and lens.startswith(_DEV_LENS_SNIPPET) for lens in dev_lenses
    ), "bmad-agent-dev.toml must carry the flag-mandate check in workflow.extra_review_lenses"


def _validate_no_config_collision(*override_paths: Path, config_path: Path) -> None:
    config_leaves = _find_scalar_leaf_paths(_load(config_path))
    for path in override_paths:
        override_leaves = _find_scalar_leaf_paths(_load(path))
        for key, override_paths_list in override_leaves.items():
            if key not in config_leaves:
                continue
            config_paths_list = config_leaves[key]
            for op in override_paths_list:
                for cp in config_paths_list:
                    if op != cp:
                        raise AssertionError(
                            f"ambiguous config value: key {key!r} at {op!r} in {path.name} "
                            f"also at {cp!r} in config.toml"
                        )


def test_flag_mandates_sit_under_declared_tables_and_do_not_collide_with_config() -> None:
    po_path = _custom() / "bmad-agent-po.toml"
    build_path = _custom() / "bmad-build.toml"
    auto_path = _custom() / "bmad-build-auto.toml"
    tea_path = _custom() / "bmad-tea.toml"
    dev_path = _custom() / "bmad-agent-dev.toml"
    config_path = _custom() / "config.toml"

    for path in (po_path, build_path, auto_path, tea_path, dev_path, config_path):
        assert path.is_file(), f"missing override layer: {path}"

    _validate_mandate_tables(
        _load(po_path),
        _load(build_path),
        _load(auto_path),
        _load(tea_path),
        _load(dev_path),
    )
    _validate_no_config_collision(po_path, build_path, auto_path, tea_path, dev_path, config_path=config_path)


def test_builder_mandate_under_agent_in_bmad_build_fails_validation() -> None:
    build = _load(_custom() / "bmad-build.toml")
    workflow = dict(build.get("workflow", {}))
    agent_facts = list(build.get("agent", {}).get("persistent_facts") or [])
    facts = workflow.pop("persistent_facts", [])
    agent_facts.extend(facts)
    mutated = {**build, "workflow": workflow, "agent": {"persistent_facts": agent_facts}}
    with pytest.raises(AssertionError):
        _validate_mandate_tables(
            _load(_custom() / "bmad-agent-po.toml"),
            mutated,
            _load(_custom() / "bmad-build-auto.toml"),
            _load(_custom() / "bmad-tea.toml"),
            _load(_custom() / "bmad-agent-dev.toml"),
        )


@pytest.mark.parametrize("lens_set", ["quick_lenses", "thorough_lenses"])
def test_a_build_lens_set_without_the_flag_mandate_lens_fails_validation(lens_set: str) -> None:
    build = _load(_custom() / "bmad-build.toml")
    workflow = dict(build["workflow"])
    workflow[lens_set] = [lens for lens in workflow[lens_set] if lens.get("id") != "flag-mandate"]
    with pytest.raises(AssertionError, match=lens_set):
        _validate_mandate_tables(
            _load(_custom() / "bmad-agent-po.toml"),
            {**build, "workflow": workflow},
            _load(_custom() / "bmad-build-auto.toml"),
            _load(_custom() / "bmad-tea.toml"),
            _load(_custom() / "bmad-agent-dev.toml"),
        )


def test_the_architect_mandate_under_workflow_in_the_product_owner_override_fails_validation() -> None:
    po = _load(_custom() / "bmad-agent-po.toml")
    moved = {"workflow": {"persistent_facts": po["agent"]["persistent_facts"]}}
    with pytest.raises(AssertionError):
        _validate_mandate_tables(
            moved,
            _load(_custom() / "bmad-build.toml"),
            _load(_custom() / "bmad-build-auto.toml"),
            _load(_custom() / "bmad-tea.toml"),
            _load(_custom() / "bmad-agent-dev.toml"),
        )


def test_the_builder_mandate_under_workflow_in_the_developer_override_fails_validation() -> None:
    """`bmad-agent-dev` declares `persistent_facts` under `[agent]`: the same fact under `[workflow]` reaches no
    session, so the validation refuses it."""
    dev = _load(_custom() / "bmad-agent-dev.toml")
    agent = dict(dev["agent"])
    moved = {**dev, "agent": agent, "workflow": {**dev["workflow"], "persistent_facts": agent.pop("persistent_facts")}}
    with pytest.raises(AssertionError, match="agent"):
        _validate_mandate_tables(
            _load(_custom() / "bmad-agent-po.toml"),
            _load(_custom() / "bmad-build.toml"),
            _load(_custom() / "bmad-build-auto.toml"),
            _load(_custom() / "bmad-tea.toml"),
            moved,
        )


def test_a_developer_override_without_the_flag_mandate_check_fails_validation() -> None:
    dev = _load(_custom() / "bmad-agent-dev.toml")
    lenses = [lens for lens in dev["workflow"]["extra_review_lenses"] if not lens.startswith(_DEV_LENS_SNIPPET)]
    with pytest.raises(AssertionError, match="extra_review_lenses"):
        _validate_mandate_tables(
            _load(_custom() / "bmad-agent-po.toml"),
            _load(_custom() / "bmad-build.toml"),
            _load(_custom() / "bmad-build-auto.toml"),
            _load(_custom() / "bmad-tea.toml"),
            {**dev, "workflow": {**dev["workflow"], "extra_review_lenses": lenses}},
        )
