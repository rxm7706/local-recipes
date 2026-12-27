"""Steward Story 165.7 (STEWRD-CAP-198): the memlog fidelity check holds the foundry seed as operator ruling 2026-12-07
(as) names it, the Dream, the initiative ticket and that ticket's ``.memlog.md``, and each dated architecture spine
keeps its memlog; its recipe names no skill v7 retired.

The fixture stores are built by the testing kit (``pyforge.testing_kit.ticket_store``) under ``tmp_path`` and handed
to the script with ``--root``; one test runs the script on this checkout, as the pixi task does.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import tomllib
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "memlog_fidelity_check.py"
RETIRED = REPO / ".agents" / "skills" / "bmod-method" / "retired.toml"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("memlog_fidelity_check", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


mfc = _load()


def _store(root: Path, *, dated_memlog: bool = True) -> None:
    """Two initiatives, each with its ticket and memlog; atlas holds a dated spine and an undated architecture page."""
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="atlas",
                memlog="- (decision) one.\n",
                files={
                    "architecture-pyforge-atlas-2026-07-17/architecture-pyforge-atlas-2026-07-17.md": "# spine\n",
                    **(
                        {
                            "architecture-pyforge-atlas-2026-07-17/.memlog.md": "- (decision) spine.\n"
                        }
                        if dated_memlog
                        else {}
                    ),
                    "architecture-conda-forge-atlas/architecture-conda-forge-atlas.md": "# a page, no spine\n",
                },
            ),
            kit.Initiative(
                name="guild",
                frontmatter={
                    "owner-dream": {"pyforge-charter": "docs/dreams/pyforge-charter.md"}
                },
                memlog="- (decision) two.\n",
            ),
        ],
    )
    dreams = root / "docs" / "dreams"
    dreams.mkdir(parents=True, exist_ok=True)
    (dreams / "pyforge-atlas.md").write_text("# atlas\n", encoding="utf-8")
    (dreams / "pyforge-charter.md").write_text("# charter\n", encoding="utf-8")


def _report(
    root: Path, capsys: pytest.CaptureFixture[str], *extra: str
) -> tuple[int, dict]:
    code = mfc.main(["--root", str(root), "--json", *extra])
    return code, json.loads(capsys.readouterr().out)


def test_a_store_that_keeps_its_seed_passes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(tmp_path)
    code, report = _report(tmp_path, capsys)
    assert (code, report["findings"]) == (0, [])
    assert (report["ticket_count"], report["spine_count"]) == (2, 1)
    kinds = {(row["kind"], row["initiative"]) for row in report["artifacts"]}
    assert kinds == {("ticket", "atlas"), ("ticket", "guild"), ("spine", "atlas")}
    ticket = (
        planning_store.initiative_dir(tmp_path, "atlas") / "initiative-pyforge-atlas.md"
    )
    row = next(
        r
        for r in report["artifacts"]
        if r["kind"] == "ticket" and r["initiative"] == "atlas"
    )
    assert row["live_path"] == ticket.relative_to(tmp_path).as_posix()
    assert row["dreams"] == ["docs/dreams/pyforge-atlas.md"]


def test_a_ticket_without_its_memlog_is_a_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(tmp_path)
    (planning_store.initiative_dir(tmp_path, "guild") / ".memlog.md").unlink()
    code, report = _report(tmp_path, capsys)
    assert code == 1
    ticket = (
        planning_store.initiative_dir(tmp_path, "guild") / "initiative-pyforge-guild.md"
    )
    live = ticket.relative_to(tmp_path).as_posix()
    assert report["findings"] == [f"missing-memlog: ticket guild (live={live})"]


def test_a_dated_spine_without_its_memlog_is_a_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(tmp_path, dated_memlog=False)
    code, report = _report(tmp_path, capsys)
    assert code == 1
    assert [f.split(" (")[0] for f in report["findings"]] == [
        "missing-memlog: spine atlas/architecture-pyforge-atlas-2026-07-17"
    ]


def test_a_missing_dream_is_a_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(tmp_path)
    (tmp_path / "docs" / "dreams" / "pyforge-charter.md").unlink()
    code, report = _report(tmp_path, capsys)
    assert code == 1
    assert report["findings"] == [
        "missing-dream: ticket guild names docs/dreams/pyforge-charter.md"
    ]


def test_a_station_ticket_that_is_missing_is_a_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(tmp_path)
    (
        planning_store.initiative_dir(tmp_path, "atlas") / "initiative-pyforge-atlas.md"
    ).unlink()
    code, report = _report(tmp_path, capsys, "--station", "atlas")
    assert code == 1
    assert [f.split(" (")[0] for f in report["findings"]] == ["missing-ticket: atlas"]


def test_the_recipe_names_no_retired_skill_and_no_removed_script(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert mfc.main(["--invoke-hints"]) == 0
    hints = capsys.readouterr().out
    retired = tomllib.loads(RETIRED.read_text(encoding="utf-8"))
    names = [*retired["removed"], *(row["from"] for row in retired["renamed"])]
    assert [name for name in names if name in hints] == []
    assert (
        "memlog.py" not in hints
        and "render_skill.py" not in hints
        and "SPEC.md" not in hints
    )
    assert "bmad-agent-po" in hints and ".memlog.md" in hints


def test_this_checkout_holds_its_seed(capsys: pytest.CaptureFixture[str]) -> None:
    code, report = _report(REPO, capsys)
    assert (code, report["findings"]) == (0, [])
    assert report["ticket_count"] == len(planning_store.initiatives())
