"""Story 243.1 and 243.2 (STEWRD-CAP-220): ``pyforge.steward.derived_registries`` in each of its states.

Flag ON: a capability mint writes that capability's ledger file and refreshes the assembled
ledger; a CI job edit writes that workflow's own surface file. Flag OFF (the story's fallback):
the id map, ledger, oracle map, pixi pages and CI config stay one shared file each.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit import ticket_store as kit
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.capability_registries import FLAG, ledger_decision_path
from pyforge.steward.cutover_ledger import append
from pyforge.steward.shared_registries import ci_surface_path, write_ci_surface

_FLAG = "pyforge.steward.derived_registries"

flag_provider = make_flag_provider_fixture()


def _write(root: Path, rel: Path | str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _tree(root: Path) -> None:
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="steward",
                frontmatter={"status": "ready"},
                body=(
                    "## Requirements\n\n"
                    "- STEWRD-CAP-1: one capability. Success: it holds.\n"
                    "- STEWRD-CAP-2: another capability. Success: it holds.\n\n"
                    "## Constraints\n\n- none.\n"
                ),
            )
        ],
    )
    ticket = planning_store.initiative_dir(root, "steward") / "initiative-pyforge-steward.md"
    text = ticket.read_text(encoding="utf-8")
    ticket.write_text(text.replace('status: "ready"', "status: ready", 1), encoding="utf-8")
    _write(
        root,
        Path("docs", "foundry", "capability-id-map.yaml"),
        yaml.safe_dump(
            {
                "schema": "pyforge.capability-id-map/v1",
                "prefixes": [
                    {
                        "prefix": "STEWRD",
                        "spec": "pyforge-steward",
                        "space": "CAP",
                        "initiative": "initiative-pyforge-steward",
                    }
                ],
                "capabilities": [
                    {
                        "id": "STEWRD-CAP-1",
                        "spec": "pyforge-steward",
                        "n": "1",
                        "initiative": "initiative-pyforge-steward",
                        "handle": "one capability",
                        "marker": "(ready 2026-12-30)",
                    },
                    {
                        "id": "STEWRD-CAP-2",
                        "spec": "pyforge-steward",
                        "n": "2",
                        "initiative": "initiative-pyforge-steward",
                        "handle": "another capability",
                        "marker": "(ready 2026-12-30)",
                    },
                ],
            },
            sort_keys=False,
        ),
    )
    _write(
        root,
        Path("docs", "foundry", "capability-ledger.yaml"),
        yaml.safe_dump(
            {"schema": "pyforge.capability-ledger/v1", "capabilities": []},
            sort_keys=False,
        ),
    )


@flag_states(_FLAG)
def test_a_mint_follows_the_derived_registries_flag(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert FLAG == "pyforge.steward.derived_registries"
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: flag_provider[key] if key == _FLAG else default,
    )
    _tree(tmp_path)
    shared = tmp_path / "docs" / "foundry" / "capability-ledger.yaml"
    before = shared.read_bytes()
    append(tmp_path, Path("docs", "foundry", "capability-ledger.yaml"))
    if flag_provider[_FLAG]:
        assert ledger_decision_path(tmp_path, "STEWRD-CAP-1").is_file()
        assert ledger_decision_path(tmp_path, "STEWRD-CAP-2").is_file()
        data = yaml.safe_load(shared.read_text(encoding="utf-8"))
        ids = {row["id"] for row in data["capabilities"]}
        assert ids == {"STEWRD-CAP-1", "STEWRD-CAP-2"}
        assert shared.read_bytes() != before
    else:
        data = yaml.safe_load(shared.read_text(encoding="utf-8"))
        ids = {row["id"] for row in data["capabilities"]}
        assert ids == {"STEWRD-CAP-1", "STEWRD-CAP-2"}
        assert not ledger_decision_path(tmp_path, "STEWRD-CAP-1").exists()


@flag_states("pyforge.steward.derived_registries")
def test_the_flag_key_is_the_literal_the_story_names(flag_provider: dict[str, bool]) -> None:
    assert FLAG == "pyforge.steward.derived_registries"
    assert isinstance(flag_provider["pyforge.steward.derived_registries"], bool)


@flag_states(_FLAG)
def test_a_ci_job_edit_follows_the_derived_registries_flag(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: flag_provider[key] if key == _FLAG else default,
    )
    write_ci_surface(
        tmp_path,
        "pages.yml",
        {"id": "pages", "workflow": "pages.yml", "kind": "workflow"},
    )
    split = ci_surface_path(tmp_path, "pages.yml")
    assembled = tmp_path / "docs" / "governance" / "ci-surfaces.yaml"
    if flag_provider[_FLAG]:
        assert split.is_file()
        assert assembled.is_file()
    else:
        assert not split.exists()
        assert assembled.is_file()
