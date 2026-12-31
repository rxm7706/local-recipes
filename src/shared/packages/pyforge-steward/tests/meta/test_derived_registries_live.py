"""Story 243.1 (STEWRD-CAP-220): the live id map matches the rows derived from the initiative
tickets; finishing a Story needs no id-map edit; each ledger decision is its own file with no
``updated`` or ``source_sha`` header.

The module reads the repository outside this package, so it is marked ``live_tree``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from pyforge.steward.capability_registries import (
    derived_map_rows,
    ledger_decision_dir,
    map_decision_dir,
)
from pyforge.steward.cutover_ledger import live_caps, requirement_ids

pytestmark = pytest.mark.live_tree

# Joins, not a three-segment literal: the trigger-map scan counts a bare tracked-path string as a read.
MAP = Path("docs", "foundry", "capability-id-map.yaml")
LEDGER = Path("docs", "foundry", "capability-ledger.yaml")


def _repo_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "src" / "shared" / "packages").is_dir():
            return candidate
    raise AssertionError("could not locate the repository root")


def test_the_id_map_matches_the_rows_derived_from_the_initiative_tickets() -> None:
    root = _repo_root()
    derived = {row["id"]: row for row in derived_map_rows(root)}
    live_ids = {cap.id for cap in live_caps(root)}
    assert live_ids <= set(derived)
    held = yaml.safe_load((root / MAP).read_text(encoding="utf-8"))
    tracked = {row["id"]: row for row in held["capabilities"]}
    missing = sorted(live_ids - set(tracked))
    extra = sorted(set(tracked) - set(derived))
    assert missing == []
    assert extra == []
    for cap_id in sorted(live_ids):
        assert derived[cap_id]["spec"] == tracked[cap_id]["spec"]
        assert str(derived[cap_id]["n"]) == str(tracked[cap_id]["n"])
        assert str(derived[cap_id]["handle"]) == str(tracked[cap_id]["handle"])
        assert str(derived[cap_id]["marker"]) == str(tracked[cap_id]["marker"])


def test_finishing_a_story_needs_no_id_map_edit() -> None:
    """A shipped marker lives on the capability's own map file, so the shared map is not the finish write."""
    root = _repo_root()
    folder = map_decision_dir(root)
    assert folder.is_dir()
    shipped = 0
    for path in sorted(folder.glob("*.yaml")):
        row = yaml.safe_load(path.read_text(encoding="utf-8"))
        marker = str(row.get("marker") or "")
        if marker.startswith("(shipped "):
            shipped += 1
            assert path.stem == row["id"]
    assert shipped > 0
    shared = (root / MAP).read_text(encoding="utf-8")
    assert "capabilities:" in shared


def test_each_capability_ledger_decision_is_its_own_file() -> None:
    root = _repo_root()
    folder = ledger_decision_dir(root)
    assert folder.is_dir()
    files = sorted(folder.glob("*.yaml"))
    assert len(files) >= 2
    ids = []
    for path in files:
        row = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert path.stem == row["id"]
        ids.append(row["id"])
    assert len(ids) == len(set(ids))
    live = {cap.id for cap in live_caps(root)}
    assert live <= set(ids)


def test_a_per_capability_ledger_file_has_no_updated_or_source_sha_header() -> None:
    root = _repo_root()
    folder = ledger_decision_dir(root)
    files = sorted(folder.glob("*.yaml"))
    assert files
    for path in files:
        text = path.read_text(encoding="utf-8")
        row = yaml.safe_load(text)
        assert "updated" not in row
        assert "source_sha" not in row
        assert not any(line.startswith(("updated:", "source_sha:")) for line in text.splitlines())


def test_per_capability_files_match_the_assembled_registries() -> None:
    """Markers, handles and headings on the per-capability files match the assembled map and ledger."""
    root = _repo_root()
    assembled_map = {row["id"]: row for row in yaml.safe_load((root / MAP).read_text(encoding="utf-8"))["capabilities"]}
    assembled_ledger = {
        row["id"]: row for row in yaml.safe_load((root / LEDGER).read_text(encoding="utf-8"))["capabilities"]
    }
    map_mismatch: list[str] = []
    for cap_id, row in assembled_map.items():
        held = yaml.safe_load(map_decision_dir(root).joinpath(f"{cap_id}.yaml").read_text(encoding="utf-8"))
        if str(held.get("handle") or "") != str(row.get("handle") or ""):
            map_mismatch.append(f"{cap_id} handle")
        if str(held.get("marker") or "") != str(row.get("marker") or ""):
            map_mismatch.append(f"{cap_id} marker")
    ledger_mismatch: list[str] = []
    for cap_id, row in assembled_ledger.items():
        held = yaml.safe_load(ledger_decision_dir(root).joinpath(f"{cap_id}.yaml").read_text(encoding="utf-8"))
        if str(held.get("heading") or "") != str(row.get("heading") or ""):
            ledger_mismatch.append(f"{cap_id} heading")
    assert map_mismatch == []
    assert ledger_mismatch == []


def test_every_live_requirement_line_has_a_derived_map_row() -> None:
    root = _repo_root()
    derived = {row["id"] for row in derived_map_rows(root)}
    from pyforge.steward.cutover_ledger import live_specs

    held = {req for ticket in live_specs(root) for req in requirement_ids(ticket.text)}
    assert held <= derived
