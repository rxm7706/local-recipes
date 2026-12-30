"""Story 243.1 (STEWRD-CAP-220): two capability mints touch different ledger files, and a landing
writes the derived row.

The trees here are fixtures under ``tmp_path``: this module never reads the repository.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.capability_registries import (
    ledger_decision_path,
    write_ledger_decision,
)
from pyforge.steward.cutover_ledger import append, regenerate

LEDGER = Path("docs", "foundry", "capability-ledger.yaml")
ID_MAP = Path("docs", "foundry", "capability-id-map.yaml")


def _write(root: Path, rel: Path | str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _tree(root: Path, ids: tuple[str, ...]) -> None:
    lines = "\n".join(f"- {cap_id}: {cap_id} holds. Success: it holds." for cap_id in ids)
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="steward",
                frontmatter={"status": "ready"},
                body=f"## Requirements\n\n{lines}\n\n## Constraints\n\n- none.\n",
            )
        ],
    )
    ticket = planning_store.initiative_dir(root, "steward") / "initiative-pyforge-steward.md"
    text = ticket.read_text(encoding="utf-8")
    ticket.write_text(text.replace('status: "ready"', "status: ready", 1), encoding="utf-8")
    rows = []
    for cap_id in ids:
        n = cap_id.rsplit("-", 1)[-1]
        rows.append(
            {
                "id": cap_id,
                "spec": "pyforge-steward",
                "n": n,
                "initiative": "initiative-pyforge-steward",
                "handle": f"{cap_id} holds",
                "marker": "(ready 2026-12-30)",
            }
        )
    _write(
        root,
        ID_MAP,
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
                "capabilities": rows,
            },
            sort_keys=False,
        ),
    )
    _write(
        root,
        LEDGER,
        yaml.safe_dump({"schema": "pyforge.capability-ledger/v1", "capabilities": []}, sort_keys=False),
    )


@pytest.fixture
def flag_on(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: True if key == "pyforge.steward.derived_registries" else default,
    )


def test_two_unrelated_mints_touch_different_ledger_files(flag_on: None, tmp_path: Path) -> None:
    first = tmp_path / "one"
    second = tmp_path / "two"
    first.mkdir()
    second.mkdir()
    _tree(first, ("STEWRD-CAP-1",))
    _tree(second, ("STEWRD-CAP-2",))
    shared_one = (first / LEDGER).read_bytes()
    shared_two = (second / LEDGER).read_bytes()
    append(first, LEDGER)
    append(second, LEDGER)
    path_one = ledger_decision_path(first, "STEWRD-CAP-1")
    path_two = ledger_decision_path(second, "STEWRD-CAP-2")
    assert path_one.is_file()
    assert path_two.is_file()
    assert path_one.name != path_two.name
    assert (first / LEDGER).read_bytes() == shared_one
    assert (second / LEDGER).read_bytes() == shared_two
    assert not ledger_decision_path(first, "STEWRD-CAP-2").exists()
    assert not ledger_decision_path(second, "STEWRD-CAP-1").exists()


def test_a_landing_writes_the_derived_row(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",))
    write_ledger_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"mode": "rebuild", "state": "planned", "note": "kept"},
    )
    report = regenerate(tmp_path, LEDGER)
    assert "STEWRD-CAP-1" in report.added or report.changed
    path = ledger_decision_path(tmp_path, "STEWRD-CAP-1")
    held = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert held["id"] == "STEWRD-CAP-1"
    assert held["heading"]
    assert held["path"]
    assert held["spec"] == "pyforge-steward"
    assert held["note"] == "kept"
    assert "updated" not in held
    assert "source_sha" not in held
