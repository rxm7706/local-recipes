"""Unit tests for scripts/deck_facts.py (herald Stories 20.2 and 20.14;
spec-deck-family-currency CAP-2 / CAP-5 / CAP-6): the per-deck fact ledger is derived
deterministically from tracked sources -- since herald Story 74.3 the ticket tree, through
``pyforge.core.ticket_tree``, and the capability id map -- ``--check`` reads a
poster against it (unmarked / mismatch / drifted / unsourced / unshown), and
``--refresh`` (CAP-6, Story 20.14) rewrites every stale ``data-fact`` literal the check
reads -- and only those, by the old literal's shape. Advisory, exit 0.

Fixture style mirrors tests/scripts/test_llms_full_check.py: a synthetic repo root
under tmp_path, the module reached through sys.path since scripts/ has no
__init__.py, and the module's ROOT / git / groundtruth seams monkeypatched so the
run is offline and independent of the live tree.
"""

from __future__ import annotations

import ast
import importlib.util
import itertools
import shlex
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest
import tomllib

# pyforge-ci is stdlib-only (steward Story 103.3; the definition is the comment above `pyforge-ci` in
# pixi.toml), so this file skips there and runs in scripts-lib-test, in pyforge-guild.
yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import deck_facts  # noqa: E402  (sys.path must be set up first)
from pyforge.core import planning_store  # noqa: E402
from pyforge.testing_kit import ticket_store as kit  # noqa: E402

_REAL_GROUNDTRUTH = deck_facts.groundtruth  # captured before any fixture patches it

HEAD = {"sha": "cafef00dcafef00dcafef00dcafef00dcafef00d", "date": "2026-01-01T00:00:00+00:00",
        "short_date": "2026-01-01", "dirty": False}
POSTER_DATE = "2025-12-31"

POSTER = """<html><head><title>Atlas 7.7.7</title>
<style>.x::after { content: "9.9.9"; }</style>
<script>var hidden = "1/1";</script></head>
<body>
<h1>Atlas</h1>
<p>BMAD core <span data-fact="bmad_core_version">6.10.0</span></p>
<table><tr><td>128/333</td><td>5/18</td></tr></table>
<div><span class="k">01 · The Proclaimer</span><span class="tag">4/27</span></div>
<p>bmad-loop v0.11.1 &middot; herald 2026-07-31 &middot; ruled 2026-02-02</p>
<p>fleet <b>4</b>/6 stories &middot; epics <span data-fact="fleet_epics_done_total">2 / 4</span></p>
<p>stories 2/3 done<br>verbs <b data-fact="atlas_verbs"><i>2</i></b>
&middot; skill <em data-fact="cfe_skill_version">v8.90.5</em>
&middot; <span data-fact="no_such_row">42</span></p>
</body></html>
"""

# Where the capability id map sits (steward Story 164.4); the deriver reads it as data.
ID_MAP_REL = "docs/foundry/capability-id-map.yaml"
# The fixture's ticket tree (herald Story 74.3), built with the testing kit: ``(epic id, epic status, entry
# statuses)`` per station. Fleet over atlas (2/3, 1/2) + doctor (1/1, 1/1) + mason (1/2, 0/1) and the empty ninth
# initiative = 4/6 stories, 2/4 epics. ``backlog`` is a story file with no plan.
ATLAS_EPICS = ((1, "done", ("done", "done")), (2, None, ("backlog",)))
DOCTOR_EPICS = ((1, "done", ("done",)),)
MASON_EPICS = ((1, None, ("done", "backlog")),)
MASON_LANDED = ((1, "done", ("done", "done")),)
# Atlas's initiative ticket: two capability lines; a requirement line in either form, a range and a prose mention are
# no capability.
ATLAS_BODY = (
    "## Requirements\n\n"
    "- ATLAS-REQ-3 (FR-1.1): a requirement a conversion derived from a PRD ← ATLAS-CAP-1\n"
    "- R4 (FR-2.1): a requirement line in the fold's fallback form\n"
    "- ATLAS-CAP-1: a. Success: a.\n- ATLAS-CAP-2: titled bullet. Success: b.\n"
    "- ATLX-CAP-7: a capability of the second Spec folded into this initiative\n\n"
    "## Notes\n\n- ATLAS-CAP-1..ATLAS-CAP-2 above; see also CAP-7 of spec-other and ATLAS-CAP-9's prose mention\n"
)


def _entry(number: int, status: str) -> kit.Entry:
    title = f"story {number}"  # a title apart from the status, so a rebuilt store keeps each story file's name
    if status == "backlog":
        return kit.Entry(id=number, title=title, story={})
    return kit.Entry(id=number, title=title, story={}, plan=kit.Plan(status=status))


def _epics(epics) -> list[kit.Epic]:
    return [
        kit.Epic(id=number, title=f"epic {number}", frontmatter={"status": status} if status else {},
                 entries=[_entry(m, s) for m, s in enumerate(statuses, start=1)])
        for number, status, statuses in epics
    ]


def _store(root: Path, *, mason=MASON_EPICS, atlas=ATLAS_EPICS, guild=(), atlas_body=ATLAS_BODY,
           capabilities=()) -> None:
    """Write the fixture's ticket tree and capability id map under ``root``: three stations and the ninth
    initiative, atlas's Spec with its prefix, and herald's for the catalog the header names."""
    kit.build_store(root, [
        kit.Initiative(name="atlas", epics=_epics(atlas), body=atlas_body,
                       frontmatter={"status": "ready"}),
        kit.Initiative(name="doctor", epics=_epics(DOCTOR_EPICS)),
        kit.Initiative(name="mason", epics=_epics(mason)),
        kit.Initiative(name="guild", epics=_epics(guild)),
    ])
    _map(root, capabilities)


def _map(root: Path, capabilities=()) -> None:
    """Write the capability id map: atlas's and herald's prefixes, a second Spec folded into atlas's initiative
    under its own prefix, and ``capabilities`` as ``(id, marker)`` rows."""

    def folder(name: str) -> str:
        return planning_store.initiative_dir(root, name).name

    prefixes = [
        {"prefix": "ATLAS", "spec": "pyforge-atlas", "space": "CAP", "initiative": folder("atlas"), "companions": "."},
        {"prefix": "HERALD", "spec": "pyforge-herald", "space": "CAP", "initiative": folder("herald"),
         "companions": "."},
        {"prefix": "ATLX", "spec": "atlas-companion", "space": "CAP", "initiative": folder("atlas"),
         "companions": "atlas-companion"},
    ]
    rows = [{"id": cid, "marker": marker} for cid, marker in capabilities]
    _write(root / ID_MAP_REL, yaml.safe_dump({"prefixes": prefixes, "capabilities": rows}))

# What each station's own top-level --help prints (the `station_help` seam): atlas is an
# argparse CLI with a braced choices line, mason a click group; doctor has no package.
ATLAS_HELP = (
    "usage: atlas [-h] [--version] {scan,run} ...\n\nAtlas.\n\npositional arguments:\n"
    "  {scan,run}\n    scan      scan a thing\n    run       run a thing\n\n"
    "options:\n  -h, --help  show this help message and exit\n"
)
MASON_HELP = (
    "Usage: mason [OPTIONS] COMMAND [ARGS]...\n\nOptions:\n  --help  Show this message and exit.\n\n"
    "Commands:\n  run   Run it.\n  show  Show it.\n"
)
HELP = {"atlas": ATLAS_HELP, "mason": MASON_HELP}


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def root(tmp_path, monkeypatch) -> Path:
    """A synthetic repo with three stations; ``pyforge-atlas`` has a poster, ``pyforge-doctor`` none,
    ``pyforge-mason`` has a ``cli/`` sub-package; ``pyforge-genesis`` is a non-station deck."""
    _write(tmp_path / "docs/governance/guild-roster.json", '{"stations": ["doctor", "atlas", "mason"]}')
    _store(tmp_path)
    _write(planning_store.initiative_dir(tmp_path, "herald") / "facts-ledger.md", "# the catalog\n")
    _write(
        tmp_path / "pixi.lock",
        "environments:\n  default:\n    packages:\n      linux-64:\n"
        "      - conda: https://x/noarch/bmad-method-6.12.0-hb68f8a3_0.conda\n"
        "      - conda: https://x/noarch/bmad-loop-0.11.1-pyha7a566d_0.conda\n"
        "      - conda: https://x/noarch/other-1.0-py_0.conda\n",
    )
    _write(tmp_path / ".agents/skills/conda-forge-expert/SKILL.md", "---\nname: cfe\nversion: 8.90.5\n---\n# x\n")
    for d in ("r1", "r2", ".hidden", "example", "examples"):
        (tmp_path / "recipes" / d).mkdir(parents=True)
    (tmp_path / "recipes" / "stray-file").write_text("")
    _write(
        tmp_path / "docs/dreams/pyforge-atlas.md",
        "---\ntitle: a\nstatus: dreamt   # 2026-01-01\n---\n## Realization log\n"
        "- **2026-02-02** — first\n- **2026-02-02 (later)** — same day\n- **2026-03-03/04** — span\n"
        "- plain bullet with a 2026-04-04 date is not an entry\n",
    )
    _write(tmp_path / "docs/dreams/README.md", "# no frontmatter\n")
    pkgs = tmp_path / "src/shared/packages"
    _write(
        pkgs / "pyforge-atlas/pyproject.toml",
        '[project]\nname = "pyforge-atlas"\nversion = "0.1.0"\n\n[project.scripts]\natlas = "pyforge.atlas.cli:main"\n',
    )
    _write(
        pkgs / "pyforge-atlas/src/pyforge/atlas/cli.py",
        "import argparse\n\ndef main():\n    p = argparse.ArgumentParser()\n    s = p.add_subparsers()\n"
        '    s.add_parser(\n        "scan", help="x")\n    for n in ("dyn",):\n        s.add_parser(n)\n',
    )
    _write(
        pkgs / "pyforge-mason/pyproject.toml",
        '[project]\nname = "pyforge-mason"\nversion = "0.2.0"\n\n[project.scripts]\nmason = "pyforge.mason.cli.main:main"\n',
    )
    _write(pkgs / "pyforge-mason/src/pyforge/mason/cli/main.py", 'sub.add_parser("run")\n')
    _write(pkgs / "pyforge-mason/src/pyforge/mason/cli/extra.py", 'sub.add_parser("show")\n')
    _write(pkgs / "pyforge-mason/src/pyforge/mason/tools.py", 'sub.add_parser("stray")\n')
    _write(tmp_path / "presentations/pyforge-atlas/project/Atlas Infographic standalone.html", POSTER)
    for deck in ("pyforge-doctor", "pyforge-mason", "pyforge-genesis"):
        (tmp_path / "presentations" / deck).mkdir(parents=True)

    monkeypatch.setattr(deck_facts, "ROOT", tmp_path)
    monkeypatch.setattr(deck_facts, "head_info", lambda root: dict(HEAD))
    monkeypatch.setattr(deck_facts, "poster_commit_date", lambda root, poster: POSTER_DATE)
    monkeypatch.setattr(deck_facts, "tracked_recipe_dirs", lambda root: ["r1", "r2"])  # git ls-files seam (the synthetic root is not a git repo)
    monkeypatch.setattr(deck_facts, "groundtruth",
                        lambda root: {"mcp_tools": 46, "atlas_phases": 22, "schema_version": None})
    monkeypatch.setattr(deck_facts, "station_help", lambda root, station, entry: HELP.get(station))
    return tmp_path


def _rows(root: Path, slug: str) -> dict[str, dict]:
    doc = yaml.safe_load((root / "presentations" / slug / "facts.yaml").read_text(encoding="utf-8"))
    return {f["id"]: f for f in doc["facts"]}


def _check_lines(capsys, slug: str) -> list[str]:
    capsys.readouterr()
    assert deck_facts.main([slug, "--check"]) == 0
    return capsys.readouterr().out.splitlines()


def _kind(lines: list[str], kind: str) -> list[str]:
    return [l for l in lines if l.startswith(kind)]


# ------------------------------------------------------------------- derive

def test_derive_is_deterministic_and_every_row_has_five_fields(root, capsys):
    assert deck_facts.main(["pyforge-atlas"]) == 0
    ledger = root / "presentations/pyforge-atlas/facts.yaml"
    first = ledger.read_bytes()
    assert deck_facts.main(["pyforge-atlas"]) == 0
    assert ledger.read_bytes() == first
    assert "unchanged" in capsys.readouterr().out

    doc = yaml.safe_load(first)
    assert doc["deck"] == "pyforge-atlas"
    assert doc["persona"] == "Atlas"
    assert doc["tree"] == HEAD["sha"]
    assert doc["derived_at"] == HEAD["date"]  # quoted: stays a string, not a YAML timestamp
    ids = [f["id"] for f in doc["facts"]]
    assert ids == sorted(ids) and len(set(ids)) == len(ids)
    for f in doc["facts"]:
        assert set(f) == {"id", "value", "source", "method", "shown_as"}
        assert isinstance(f["value"], str) and f["value"]
        assert f["value"] in f["shown_as"]


def test_dirty_tree_is_named_in_the_header(root, monkeypatch):
    monkeypatch.setattr(deck_facts, "head_info", lambda root: dict(HEAD, dirty=True))
    deck_facts.main(["pyforge-atlas"])
    doc = yaml.safe_load((root / "presentations/pyforge-atlas/facts.yaml").read_text())
    assert doc["tree"] == HEAD["sha"] + "-dirty"
    assert isinstance(doc["tree"], str)


def test_a_new_commit_alone_does_not_rewrite_the_ledger(root, monkeypatch, capsys):
    """Herald Story 67.5 (CAP-21, CAP-36): ``tree`` and ``derived_at`` move with every
    commit; a re-derive whose rows did not move writes nothing, keeping the recorded
    header, so a refresh on unchanged inputs adds nothing to git."""
    deck_facts.main(["pyforge-atlas"])
    ledger = root / "presentations/pyforge-atlas/facts.yaml"
    before = (ledger.read_bytes(), ledger.stat().st_mtime_ns)
    monkeypatch.setattr(
        deck_facts, "head_info", lambda root: dict(HEAD, sha="0" * 40, date="2026-01-01T09:00:00+00:00", dirty=True)
    )
    capsys.readouterr()
    assert deck_facts.main(["pyforge-atlas"]) == 0
    assert "unchanged presentations/pyforge-atlas/facts.yaml" in capsys.readouterr().out
    assert (ledger.read_bytes(), ledger.stat().st_mtime_ns) == before


def test_a_moved_row_rewrites_the_ledger_with_the_current_header(root, monkeypatch):
    deck_facts.main(["pyforge-atlas"])
    monkeypatch.setattr(deck_facts, "head_info", lambda root: dict(HEAD, sha="1" * 40, short_date="2026-02-02"))
    deck_facts.main(["pyforge-atlas"])
    doc = yaml.safe_load((root / "presentations/pyforge-atlas/facts.yaml").read_text())
    assert doc["tree"] == "1" * 40
    assert _rows(root, "pyforge-atlas")["tree_commit_date"]["value"] == "2026-02-02"


def test_a_second_refresh_on_unchanged_inputs_rewrites_no_file(root, capsys):
    """CAP-21's success clause (as amended 2026-11-28): after one ``--refresh``, a
    second on unchanged inputs rewrites no file of the deck."""
    deck_facts.main(["pyforge-atlas", "--refresh"])
    deck_dir = root / "presentations/pyforge-atlas"
    before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in deck_dir.rglob("*") if p.is_file()}
    capsys.readouterr()
    assert deck_facts.main(["pyforge-atlas", "--refresh"]) == 0
    after = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in deck_dir.rglob("*") if p.is_file()}
    assert after == before


def test_counts_come_from_the_ticket_tree_and_tracked_sources(root):
    deck_facts.main(["pyforge-atlas"])
    rows = _rows(root, "pyforge-atlas")
    # own initiative: stories = its tickets at their plan statuses, epics = its [[epic]] tables, `done` literal
    assert rows.get("stories_done_total", {}).get("value") == "2/3"
    assert rows["stories_done_total"]["source"] == _folder(root, "atlas")
    assert "2 of 3" in rows["stories_done_total"]["shown_as"]
    assert rows["epics_done_total"]["value"] == "1/2"
    # one per-station pair on every deck, plus fleet totals over every roster station's twin
    assert rows["atlas_stories_done_total"]["value"] == "2/3"
    assert rows["doctor_stories_done_total"]["value"] == "1/1"
    assert rows["mason_epics_done_total"]["value"] == "0/1"
    assert rows["fleet_stories_done_total"]["value"] == "4/6"
    assert rows["fleet_epics_done_total"]["value"] == "2/4"
    assert rows["bmad_core_version"]["value"] == "6.12.0"
    assert rows["bmad_loop_version"]["value"] == "0.11.1"
    assert rows["cfe_skill_version"]["value"] == "8.90.5"
    assert rows["cfe_skill_version"]["source"] == ".agents/skills/conda-forge-expert/SKILL.md"
    assert rows["groundtruth_mcp_tools"]["value"] == "46"
    assert rows["recipes_count"]["value"] == "2"  # tracked dirs only (seam)
    assert "git ls-files" in rows["recipes_count"]["method"]
    assert rows["spec_status"]["value"] == "ready"  # the initiative ticket the Spec is folded into
    assert rows["spec_status"]["source"] == _folder(root, "atlas") + "/" + Path(_folder(root, "atlas")).name + ".md"
    assert rows["spec_capabilities"]["value"] == "2"  # capability lines only; prose and the second Spec ignored
    assert rows["spec_capabilities"]["shown_as"] == ["2", "ATLAS-CAP-1..2", "ATLAS-CAP-1..ATLAS-CAP-2"]
    assert "never a requirement line" in rows["spec_capabilities"]["method"]
    assert rows["dream_status"]["value"] == "dreamt"
    assert rows["package_version"]["value"] == "0.1.0"
    assert rows["console_entry"]["value"] == "atlas"
    # structural rows (CAP-15 as amended, Story 67.6): the station's own --help, the roster
    assert rows["atlas_verbs"]["value"] == "scan, run"  # --help order, never a static scan
    assert rows["atlas_verbs"]["shown_as"] == ["scan, run", "2"]
    assert rows["atlas_verbs"]["source"] == "pixi run --frozen -e pyforge-atlas atlas --help"
    assert "cli_verbs" not in rows  # the static add_parser scan is gone
    assert rows["guild_stations"]["value"] == "doctor, atlas, mason"  # roster order, not sorted
    # the date class
    assert rows["tree_commit_date"]["value"] == "2026-01-01"
    assert rows["poster_last_commit_date"]["value"] == POSTER_DATE
    assert "tests_collected" not in rows  # only under --with-tests


def _folder(root: Path, initiative: str) -> str:
    return planning_store.initiative_dir(root, initiative).relative_to(root).as_posix()


def test_a_requirement_line_is_never_counted_as_a_capability(root):
    """Herald Story 74.3: a requirement line a conversion derived from a PRD -- a prefixed REQ id, or ``R<n>``
    where the fold falls back to it -- is no capability, even where it names one."""
    deck_facts.main(["pyforge-atlas"])
    row = _rows(root, "pyforge-atlas").get("spec_capabilities", {})
    assert row.get("value") == "2", row


def test_a_gap_in_the_prefixed_lines_states_no_range(root):
    _store(root, atlas_body="- ATLAS-CAP-1: a\n- ATLAS-CAP-3: c\n")
    deck_facts.main(["pyforge-atlas"])
    assert _rows(root, "pyforge-atlas")["spec_capabilities"]["shown_as"] == ["2"]


def test_a_built_story_is_in_the_total_and_never_done_and_a_dropped_one_in_neither(root):
    """Operator rulings 2026-12-07 (aw) and (af): a built story counts in the total, never done; a dropped story
    in neither figure."""
    _store(root, mason=((1, "done", ("done", "built", "dropped", "backlog")), (2, "dropped", ("dropped",))))
    deck_facts.main(["pyforge-mason"])
    rows = _rows(root, "pyforge-mason")
    assert rows.get("mason_stories_done_total", {}).get("value") == "1/3"
    assert rows.get("stories_done_total", {}).get("value") == "1/3"
    # atlas 2/3 + doctor 1/1 + mason 1/3 = 4/7; epics 1/2 + 1/1 + 1/2 (a dropped epic's own status is not done)
    assert rows.get("fleet_stories_done_total", {}).get("value") == "4/7"
    assert rows.get("fleet_epics_done_total", {}).get("value") == "3/5"


def test_a_fleet_total_sums_every_initiative_the_program_holds(root):
    _store(root, guild=((1, "done", ("done", "in-progress")),))
    deck_facts.main(["pyforge-genesis"])
    rows = _rows(root, "pyforge-genesis")
    assert rows.get("fleet_stories_done_total", {}).get("value") == "5/8"
    assert rows.get("fleet_epics_done_total", {}).get("value") == "3/5"
    assert "guild_stories_done_total" not in rows  # the ninth initiative is in the totals, never a station row
    assert rows["fleet_stories_done_total"]["source"] == planning_store.store_root(root).relative_to(root).as_posix()


def test_the_header_names_the_companion_catalog_where_the_conversion_carried_it(root):
    deck_facts.main(["pyforge-atlas"])
    text = (root / "presentations/pyforge-atlas/facts.yaml").read_text()
    assert f"# Shape + source catalog: {_folder(root, 'herald')}/facts-ledger.md\n" in text
    (planning_store.initiative_dir(root, "herald") / "facts-ledger.md").unlink()
    deck_facts.main(["pyforge-atlas"])
    assert "Shape + source catalog" not in (root / "presentations/pyforge-atlas/facts.yaml").read_text()


def test_the_deriver_imports_no_fleet_scan_and_nothing_beyond_the_two_store_modules():
    tree = ast.parse((_SCRIPTS_DIR / "deck_facts.py").read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.update(f"{node.module}.{alias.name}" if node.module == "pyforge.core" else node.module
                         for alias in node.names)
    allowed = {"yaml", "pyforge.core.planning_store", "pyforge.core.ticket_tree"}
    beyond = sorted(n for n in names if n.split(".")[0] not in sys.stdlib_module_names and n not in allowed)
    assert beyond == []
    assert "fleet_scan" not in (_SCRIPTS_DIR / "deck_facts.py").read_text(encoding="utf-8")


# The v6 files a ledger row's ``source`` must not name after the move (herald Story 74.3).
V6_SOURCES = ("sprint-status-ledger.yaml", "SPEC.md", "planning-artifacts/", ".claude/skills/")


def v6_sources(path: Path) -> list[str]:
    """``<file>: <id> sources <v6 name>`` for each row of a ``facts.yaml`` whose ``source`` names a v6 file."""
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return [f"{path.name}: {row['id']} sources {name}" for row in doc.get("facts") or []
            for name in V6_SOURCES if name in str(row.get("source", ""))]


def test_no_deck_ledger_sources_a_v6_file():
    ledgers = sorted((REPO_ROOT / "presentations").glob("pyforge-*/facts.yaml"))
    assert len(ledgers) == 11
    assert [line for path in ledgers for line in v6_sources(path)] == []


@pytest.mark.parametrize("name", V6_SOURCES)
def test_a_row_sourcing_a_v6_file_is_named(tmp_path, name):
    path = tmp_path / "facts.yaml"
    path.write_text(yaml.safe_dump({"facts": [{"id": "x", "source": f"a/{name}b"}]}), encoding="utf-8")
    assert v6_sources(path) == [f"facts.yaml: x sources {name}"]


def test_a_click_station_records_its_commands_section(root):
    deck_facts.main(["pyforge-mason"])
    row = _rows(root, "pyforge-mason")["mason_verbs"]
    assert row["value"] == "run, show"  # the stray add_parser("stray") in tools.py is never read
    assert row["source"] == "pixi run --frozen -e pyforge-mason mason --help"


def test_ledger_proxy_annotates_the_stations_pair_and_adds_no_package_rows(root, monkeypatch):
    monkeypatch.setattr(deck_facts, "LEDGER_PROXY", {"pyforge-canopy": "atlas"})
    (root / "presentations/pyforge-canopy").mkdir()
    deck_facts.main(["pyforge-canopy"])
    rows = _rows(root, "pyforge-canopy")
    assert rows["atlas_stories_done_total"]["value"] == "2/3"
    assert rows["atlas_epics_done_total"]["value"] == "1/2"
    assert rows["atlas_stories_done_total"]["method"].endswith("(LEDGER_PROXY)")
    assert not rows["doctor_stories_done_total"]["method"].endswith("(LEDGER_PROXY)")
    assert "stories_done_total" not in rows  # no unprefixed duplicate of the proxied pair
    assert "package_version" not in rows


def test_genesis_rows_and_omissions_for_a_non_station_deck(root, capsys):
    deck_facts.main(["pyforge-genesis", "--with-tests"])
    err = capsys.readouterr().err
    rows = _rows(root, "pyforge-genesis")
    assert rows["guild_stations"]["value"] == "doctor, atlas, mason"
    assert rows["guild_stations"]["shown_as"] == ["doctor, atlas, mason", "3"]
    assert rows["dreams_total"]["value"] == "1"  # README.md has no frontmatter
    assert rows["dreams_dreamt"]["value"] == "1"
    assert rows["dreams_total"]["source"] == deck_facts.GENESIS_DREAMS_SOURCE
    assert rows["dreams_dreamt"]["source"] == deck_facts.GENESIS_DREAMS_SOURCE
    # the map names no Spec for the deck
    assert ("omitted spec_status, spec_capabilities, caps_shipped, caps_ready, caps_retired: "
            "docs/foundry/capability-id-map.yaml names no Spec pyforge-genesis") in err
    assert "omitted tests_collected: pyforge-genesis is not a station" in err
    assert "dream_log" not in err  # no dated-history rows to omit (CAP-65)
    assert "spec_status" not in rows


# --- a deck's own Dream under the archive (herald Story 48.1; CHNSTN-CAP-11)


def test_deck_dream_status_is_read_under_the_archive(root):
    """CHAIN-STANDARD section 11: when a deck's Dream has moved to ``archive/docs/dreams/``,
    ``dream_status`` is still derived, from the archive copy, and its source names that path."""
    live = root / "docs/dreams/pyforge-atlas.md"
    archived = root / "archive/docs/dreams/pyforge-atlas.md"
    archived.parent.mkdir(parents=True, exist_ok=True)
    live.rename(archived)
    assert deck_facts.main(["pyforge-atlas"]) == 0
    rows = _rows(root, "pyforge-atlas")
    assert rows["dream_status"]["value"] == "dreamt"
    assert rows["dream_status"]["source"] == "archive/docs/dreams/pyforge-atlas.md"


def test_deck_dream_live_copy_wins_over_the_archive(root):
    """A slug in both homes reads from ``docs/dreams/`` (the live copy), as the genesis counts do."""
    archived = root / "archive/docs/dreams/pyforge-atlas.md"
    _write(archived, "---\ntitle: a\nstatus: archived\n---\n")
    assert deck_facts.main(["pyforge-atlas"]) == 0
    rows = _rows(root, "pyforge-atlas")
    assert rows["dream_status"]["value"] == "dreamt"
    assert rows["dream_status"]["source"] == "docs/dreams/pyforge-atlas.md"


def test_deck_dream_absent_from_both_homes_is_omitted(root):
    (root / "docs/dreams/pyforge-atlas.md").unlink()
    assert deck_facts.main(["pyforge-atlas"]) == 0
    rows = _rows(root, "pyforge-atlas")
    assert "dream_status" not in rows


# --- pyforge-genesis Dream archive (herald Story 33.1; CHAIN-STANDARD §11)

_ARCHIVED_AT_75_1 = {
    "deckcraft",
    "design-code-bridge",
    "herald-pitch-deck-family-expansion",
    "modernist-identity",
    "pyforge-genesis",
    "video-scripts",
}
_ARCHIVE_READ = "    if archive.is_dir():"
_LIVE_ONLY = "    if False:  # archive read removed for mutation test"
_DF_NAMES = itertools.count()


def _load_deck_facts(path: Path, monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    name = f"_deck_facts_archive_{next(_DF_NAMES)}"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def _live_only_deck_facts_source() -> str:
    source = (REPO_ROOT / "scripts/deck_facts.py").read_text(encoding="utf-8")
    assert source.count(_ARCHIVE_READ) == 1, "archive read moved; update the mutation anchor"
    return source.replace(_ARCHIVE_READ, _LIVE_ONLY)


def _genesis_dream_rows(root: Path) -> dict[str, dict]:
    deck_facts.main(["pyforge-genesis"])
    return _rows(root, "pyforge-genesis")


def _assert_moved_dream_keeps_genesis_counts(df: ModuleType, root: Path) -> None:
    _write(
        root / "docs/dreams/old-idea.md",
        "---\ntitle: Old\nstatus: archived\n---\n",
    )
    before = df.genesis_dream_status_counts(root)
    moved = root / "archive/docs/dreams/old-idea.md"
    moved.parent.mkdir(parents=True, exist_ok=True)
    (root / "docs/dreams/old-idea.md").rename(moved)
    assert df.genesis_dream_status_counts(root) == before


def test_genesis_todays_tree_keeps_live_buckets_and_adds_archive_as_archived() -> None:
    archive = REPO_ROOT / "archive/docs/dreams"
    if not archive.is_dir():
        pytest.skip("archive/docs/dreams/ not present")
    live_stems = {p.stem for p in (REPO_ROOT / "docs/dreams").glob("*.md")}
    archive_only = [
        p.stem
        for p in sorted(archive.glob("*.md"))
        if p.stem not in live_stems and deck_facts.frontmatter_scalar(p, "status")
    ]
    assert _ARCHIVED_AT_75_1 <= set(archive_only)
    live_only = {}
    for md in sorted((REPO_ROOT / "docs/dreams").glob("*.md")):
        st = deck_facts.frontmatter_scalar(md, "status")
        if st:
            live_only[st] = live_only.get(st, 0) + 1
    full = deck_facts.genesis_dream_status_counts(REPO_ROOT)
    assert sum(full.values()) == sum(live_only.values()) + len(archive_only)
    for st, n in live_only.items():
        if st == "archived":
            assert full[st] == n + len(archive_only)
        else:
            assert full[st] == n


def test_genesis_moved_archived_dream_keeps_counts(root):
    _assert_moved_dream_keeps_genesis_counts(deck_facts, root)


def test_genesis_archive_dream_without_status_is_not_counted(root):
    _write(root / "archive/docs/dreams/no-status.md", "# no frontmatter\n")
    rows = _genesis_dream_rows(root)
    assert rows["dreams_total"]["value"] == "1"
    assert "dreams_archived" not in rows


def test_genesis_archive_dream_counts_as_archived_not_its_frontmatter_status(root):
    _write(
        root / "archive/docs/dreams/straggler.md",
        "---\ntitle: S\nstatus: specified\n---\n",
    )
    rows = _genesis_dream_rows(root)
    assert rows["dreams_total"]["value"] == "2"
    assert rows["dreams_archived"]["value"] == "1"
    assert "dreams_specified" not in rows


def test_genesis_slug_in_both_directories_is_counted_once_from_live(root):
    _write(
        root / "docs/dreams/twin.md",
        "---\ntitle: Live\nstatus: dreamt\n---\n",
    )
    _write(
        root / "archive/docs/dreams/twin.md",
        "---\ntitle: Archive\nstatus: archived\n---\n",
    )
    counts = deck_facts.genesis_dream_status_counts(root)
    assert counts == {"dreamt": 2}  # pyforge-atlas + twin, archive copy ignored


def test_genesis_mutation_removing_archive_read_fails_moved_dream_check(
    tmp_path, monkeypatch, root
):
    script = tmp_path / "deck_facts.py"
    script.write_text(_live_only_deck_facts_source(), encoding="utf-8")
    df = _load_deck_facts(script, monkeypatch)
    monkeypatch.setattr(df, "ROOT", root)
    with pytest.raises(AssertionError):
        _assert_moved_dream_keeps_genesis_counts(df, root)


def test_unsourceable_facts_are_omitted_and_named_on_stderr(root, capsys):
    (root / "pixi.lock").unlink()
    deck_facts.main(["pyforge-atlas"])
    err = capsys.readouterr().err
    rows = _rows(root, "pyforge-atlas")
    assert "omitted bmad_loop_version" in err and "bmad_loop_version" not in rows
    assert "omitted groundtruth_schema_version: null" in err  # a JSON null is never the fact "None"
    assert "groundtruth_schema_version" not in rows


def test_ambiguous_bmad_loop_lock_is_omitted_naming_both_versions(root, capsys):
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text() + "  other:\n    packages:\n      linux-64:\n"
                    "      - conda: https://x/noarch/bmad-loop-0.11.0-pyha7a566d_0.conda\n")
    deck_facts.main(["pyforge-atlas"])
    err = capsys.readouterr().err
    assert "omitted bmad_loop_version" in err and "0.11.0" in err and "0.11.1" in err
    assert "bmad_loop_version" not in _rows(root, "pyforge-atlas")


def test_the_bmad_core_version_is_the_locked_bmad_method_package(root):
    # The v7 install keeps no `_bmad/_config/manifest.yaml`; the estate pins bmad-method in the lock (herald Story 74.3).
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text().replace("bmad-method-6.12.0-", "bmad-method-7.2.1-"))
    deck_facts.main(["pyforge-atlas"])
    row = _rows(root, "pyforge-atlas")["bmad_core_version"]
    assert (row["value"], row["source"]) == ("7.2.1", "pixi.lock")


def test_a_v6_install_manifest_is_not_read_for_the_bmad_core_version(root):
    # A tree that still holds the v6 manifest (a clone's stale copy) never speaks for the version the lock pins.
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text().replace("bmad-method-6.12.0-", "bmad-method-7.2.1-"))
    _write(root / "_bmad/_config/manifest.yaml", "installation:\n  version: 6.10.0\n")
    deck_facts.main(["pyforge-atlas"])
    row = _rows(root, "pyforge-atlas")["bmad_core_version"]
    assert (row["value"], row["source"]) == ("7.2.1", "pixi.lock")


def test_an_ambiguous_bmad_method_lock_is_omitted_naming_both_versions(root, capsys):
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text() + "  other:\n    packages:\n      linux-64:\n"
                    "      - conda: https://x/noarch/bmad-method-7.2.1-hb68f8a3_0.conda\n")
    deck_facts.main(["pyforge-atlas"])
    err = capsys.readouterr().err
    assert "omitted bmad_core_version" in err and "6.12.0" in err and "7.2.1" in err
    assert "bmad_core_version" not in _rows(root, "pyforge-atlas")


def test_the_bmad_loop_version_is_the_guild_environments_where_the_lock_holds_two(root):
    (root / "pixi.lock").write_text(
        "environments:\n  local-recipes:\n    packages:\n      linux-64:\n"
        "      - conda: https://x/noarch/bmad-loop-0.13.2-pyha7a566d_0.conda\n"
        "  pyforge-guild:\n    packages:\n      linux-64:\n"
        "      - conda: https://x/noarch/bmad-loop-0.12.0-pyha7a566d_0.conda\n"
        "packages:\n- conda: https://x/noarch/bmad-loop-0.12.0-pyha7a566d_0.conda\n"
        "- conda: https://x/noarch/bmad-loop-0.13.2-pyha7a566d_0.conda\n"
    )
    deck_facts.main(["pyforge-atlas"])
    row = _rows(root, "pyforge-atlas")["bmad_loop_version"]
    assert (row["value"], row["source"]) == ("0.12.0", "pixi.lock")


def test_multiple_posters_are_named_and_the_first_is_used(root, capsys):
    _write(root / "presentations/pyforge-atlas/project/Atlas Two Infographic standalone.html", POSTER)
    deck_facts.main(["pyforge-atlas"])
    err = capsys.readouterr().err
    assert "multiple posters match" in err
    assert "Atlas Infographic standalone.html" in err and "Atlas Two Infographic standalone.html" in err
    assert any(l.endswith("-- using Atlas Infographic standalone.html") for l in err.splitlines())
    doc = yaml.safe_load((root / "presentations/pyforge-atlas/facts.yaml").read_text())
    assert doc["persona"] == "Atlas"


def test_with_tests_adds_the_row_only_when_the_collect_succeeds(root, monkeypatch, capsys):
    monkeypatch.setattr(deck_facts, "tests_collected", lambda root, station: "2132")
    deck_facts.main(["pyforge-atlas", "--with-tests"])
    row = _rows(root, "pyforge-atlas")["tests_collected"]
    assert row["value"] == "2132"
    assert row["source"] == ("pixi run -e pyforge-atlas pytest --collect-only -q "
                             "src/shared/packages/pyforge-atlas/tests")
    monkeypatch.setattr(deck_facts, "tests_collected", lambda root, station: None)  # pytest failed
    deck_facts.main(["pyforge-atlas", "--with-tests"])
    assert "omitted tests_collected" in capsys.readouterr().err
    assert "tests_collected" not in _rows(root, "pyforge-atlas")


def test_pytest_collect_summary_accepts_a_deselected_fraction(root, monkeypatch):
    fake = SimpleNamespace(returncode=0, stdout="x.py::t\n45/50 tests collected (5 deselected) in 0.1s\n")
    monkeypatch.setattr(deck_facts.subprocess, "run", lambda *a, **k: fake)
    assert deck_facts.tests_collected(root, "atlas") == "45"
    fake.stdout = "2132 tests collected in 1.30s\n"
    assert deck_facts.tests_collected(root, "atlas") == "2132"
    fake.returncode = 3
    assert deck_facts.tests_collected(root, "atlas") is None


def test_groundtruth_runs_the_declared_pixi_task_command(root, monkeypatch):
    cfg = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    # A task name lives in exactly one feature (steward 63.1: the Guild tasks moved from
    # feature.local-recipes to feature.guild-tasks); resolve it, never pin the feature.
    declared = [
        f["tasks"]["bmad-groundtruth"]
        for f in cfg["feature"].values()
        if "bmad-groundtruth" in f.get("tasks", {})
    ]
    assert len(declared) == 1, f"bmad-groundtruth declared in {len(declared)} features"
    cmd = shlex.split(declared[0]["cmd"])
    assert cmd[0] == "python"
    calls: list[list[str]] = []

    def fake_run(argv, **kwargs):
        calls.append(list(argv))
        return SimpleNamespace(returncode=0, stdout='{"mcp_tools": 46}')

    monkeypatch.setattr(deck_facts.subprocess, "run", fake_run)
    assert _REAL_GROUNDTRUTH(root) == {"mcp_tools": 46}
    assert calls[0][0] == sys.executable
    assert calls[0][1:] == cmd[1:]


@pytest.mark.parametrize("returncode, stdout", [(1, '{"mcp_tools": 46}'), (0, "not json"), (0, "[1, 2]")])
def test_groundtruth_failures_yield_none_and_a_named_omission(root, monkeypatch, capsys, returncode, stdout):
    fake = SimpleNamespace(returncode=returncode, stdout=stdout)
    monkeypatch.setattr(deck_facts.subprocess, "run", lambda *a, **k: fake)
    monkeypatch.setattr(deck_facts, "groundtruth", _REAL_GROUNDTRUTH)
    assert _REAL_GROUNDTRUTH(root) is None
    deck_facts.main(["pyforge-atlas"])
    assert "omitted groundtruth_*" in capsys.readouterr().err
    assert not [k for k in _rows(root, "pyforge-atlas") if k.startswith("groundtruth_")]


def test_render_yaml_with_zero_facts_is_valid_yaml():
    text = deck_facts.render_yaml({"deck": "x", "persona": "", "derived_at": "d", "tree": "t", "facts": []})
    assert "facts: []" in text
    doc = yaml.safe_load(text)
    assert doc["facts"] == [] and doc["tree"] == "t"


# -------------------------------------------------------------------- check

def test_check_reports_planted_mismatch_unmarked_and_unshown(root, capsys):
    deck_facts.main(["pyforge-atlas"])
    out = _check_lines(capsys, "pyforge-atlas")

    mismatch = _kind(out, "mismatch")
    assert len(mismatch) == 2
    planted = [l for l in mismatch if "bmad_core_version" in l]
    assert len(planted) == 1 and '"6.10.0"' in planted[0] and 'ledger "6.12.0"' in planted[0]
    assert any("no_such_row" in l and "no such row" in l for l in mismatch)

    unmarked = {l.split()[1] for l in _kind(out, "unmarked")}
    # sibling chips never fuse; a dated ruling is dated history, which no row backs (CAP-65)
    assert unmarked == {"128/333", "5/18", "4/27", "2026-07-31", "2026-02-02"}
    # <title>/style/script are not visible; v0.11.1 resolves to 0.11.1; <b>4</b>/6 is one
    # token; adjacent <td>s never fuse
    for tok in ("7.7.7", "9.9.9", "1/1", "0.11.1", "4/6", "2/3"):
        assert tok not in unmarked, tok
    assert not any("128/3334" in l for l in out)

    unshown = {l.split()[1] for l in _kind(out, "unshown")}
    assert "package_version" in unshown  # 0.1.0 appears nowhere
    for shown_or_marked in ("stories_done_total", "fleet_stories_done_total", "fleet_epics_done_total",
                            "bmad_loop_version", "cfe_skill_version",
                            "bmad_core_version", "atlas_verbs"):
        assert shown_or_marked not in unshown, shown_or_marked

    assert not _kind(out, "drifted") and not _kind(out, "unsourced")
    summary = _kind(out, "summary")
    assert len(summary) == 1 and out[-1] == summary[0]
    assert "2 mismatch" in summary[0] and "5 unmarked" in summary[0] and "0 unsourced" in summary[0]


def test_check_reports_drift_when_a_source_moved(root, capsys):
    deck_facts.main(["pyforge-atlas"])
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text().replace("bmad-method-6.12.0-", "bmad-method-6.13.0-"))
    drifted = _kind(_check_lines(capsys, "pyforge-atlas"), "drifted")
    assert len(drifted) == 1
    assert "bmad_core_version" in drifted[0] and 'ledger "6.12.0", fresh "6.13.0"' in drifted[0]


def test_check_tells_unsourced_from_drifted_on_one_sided_rows(root, monkeypatch, capsys):
    monkeypatch.setattr(deck_facts, "tests_collected", lambda root, station: "2132")
    deck_facts.main(["pyforge-atlas", "--with-tests"])
    # a plain --check cannot derive tests_collected: that is `unsourced`, not drift
    out = _check_lines(capsys, "pyforge-atlas")
    unsourced = _kind(out, "unsourced")
    assert len(unsourced) == 1
    assert unsourced[0].startswith('unsourced  tests_collected  ledger "2132" -- not derived this run: only derived under')
    assert not _kind(out, "drifted")
    assert "1 unsourced" in out[-1]
    # a row new in the fresh derivation is `drifted … ledger absent`
    _map(root, [("ATLAS-CAP-1", "(shipped 2026-05-05)")])
    drifted = _kind(_check_lines(capsys, "pyforge-atlas"), "drifted")
    assert drifted == ['drifted   caps_ready  ledger absent, fresh "0"',
                       'drifted   caps_retired  ledger absent, fresh "0"',
                       'drifted   caps_shipped  ledger absent, fresh "1"']


def test_check_without_a_poster_says_so_and_exits_zero(root, capsys):
    deck_facts.main(["pyforge-doctor"])
    err = capsys.readouterr().err
    assert "no poster" in err
    assert yaml.safe_load((root / "presentations/pyforge-doctor/facts.yaml").read_text())["persona"] == ""
    out = _check_lines(capsys, "pyforge-doctor")
    assert "no poster: presentations/pyforge-doctor/project/* Infographic standalone.html" in out[0]
    assert out[-1].startswith("summary")


def test_usage_errors_exit_two(root):
    with pytest.raises(SystemExit) as unknown:
        deck_facts.main(["nope"])
    assert unknown.value.code == 2
    with pytest.raises(SystemExit) as unknown_refresh:
        deck_facts.main(["nope", "--refresh"])
    assert unknown_refresh.value.code == 2
    with pytest.raises(SystemExit) as before_derive:  # --check before any ledger exists
        deck_facts.main(["pyforge-atlas", "--check"])
    assert before_derive.value.code == 2


def test_deck_facts_is_not_a_detector():
    """Spec Never-boundary: no DETECTOR marker. The detector registry's glob is
    `scripts/*_check.py` (scripts/detectors.py SEARCH), so `deck_facts.py` is
    invisible to `detectors -- --list` by construction -- only the marker needs
    asserting, and it is the AST assignment `detectors._declared_scope` parses,
    not the word in prose."""
    tree = ast.parse((REPO_ROOT / "scripts/deck_facts.py").read_text(encoding="utf-8"))
    markers = [n for n in tree.body if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "DETECTOR" for t in n.targets)]
    assert markers == []


def test_recipes_count_omitted_when_git_cannot_answer(root, monkeypatch, capsys):
    monkeypatch.setattr(deck_facts, "tracked_recipe_dirs", lambda root: None)
    deck_facts.main(["pyforge-atlas"])
    assert "omitted recipes_count" in capsys.readouterr().err
    assert "recipes_count" not in _rows(root, "pyforge-atlas")


def test_tracked_recipe_dirs_reads_git_and_drops_templates_and_dotdirs(monkeypatch, tmp_path):
    class P:  # a fake CompletedProcess
        returncode = 0
        stdout = ("recipes/a/recipe.yaml\0recipes/a/build.sh\0recipes/b/meta.yaml\0"
                  "recipes/example/meta.yaml\0recipes/.scratch/x\0recipes/README.md\0")
    monkeypatch.setattr(deck_facts.subprocess, "run", lambda *a, **k: P())
    assert deck_facts.tracked_recipe_dirs(tmp_path) == ["a", "b"]

    class F:
        returncode = 128
        stdout = ""
    monkeypatch.setattr(deck_facts.subprocess, "run", lambda *a, **k: F())
    assert deck_facts.tracked_recipe_dirs(tmp_path) is None


# ------------------------------------------------------------------ refresh
# (herald Story 20.14; CAP-6): `--refresh` rewrites every stale plain data-fact
# mark from the fresh ledger by the OLD literal's shape, splicing bytes.

REFRESH_POSTER = (
    "<html><head><title>Atlas</title></head>\r\n"
    "<body>\r\n"
    '<p>fleet <span data-fact="fleet_stories_done_total">4/6</span> · '
    '<span class="k" data-fact="fleet_epics_done_total">2 of 4</span></p>\r\n'
    '<p>loop <em data-fact="bmad_loop_version">v0.11.1</em> · '
    'core <span data-fact="bmad_core_version">6.12.0</span></p>\r\n'
    '<p>verbs <b data-fact="atlas_verbs"><i>2</i></b> · '
    'tests <span data-fact="tests_collected">2132</span></p>\r\n'
    '<p>prose keeps 4/6 and v0.11.1; mason <span data-fact="mason_stories_done_total"> 1 / 2 </span></p>\r\n'
    "</body></html>\r\n"
)
# What --refresh must produce after the `stale` move: four spans, nothing else.
REFRESHED_POSTER = (
    REFRESH_POSTER.replace(">4/6<", ">5/6<").replace(">2 of 4<", ">3 of 4<")
    .replace(">v0.11.1<", ">v0.11.2<").replace("> 1 / 2 <", "> 2/2 <")
)


def _poster(root: Path) -> Path:
    return root / "presentations/pyforge-atlas/project/Atlas Infographic standalone.html"


def _stale_poster(root: Path, body: str) -> Path:
    """`body` authored as the atlas poster against today's ledger, then the sources
    move: mason lands its second story and its epic (fleet 4/6 -> 5/6 stories, 2/4
    -> 3/4 epics; mason 1/2 -> 2/2) and the lock bumps bmad-loop 0.11.1 -> 0.11.2.
    facts.yaml still holds the previous values -- the state --refresh is for."""
    poster = _poster(root)
    poster.write_bytes(body.encode("utf-8"))
    assert deck_facts.main(["pyforge-atlas"]) == 0
    _store(root, mason=MASON_LANDED)
    lock = root / "pixi.lock"
    lock.write_text(lock.read_text().replace("bmad-loop-0.11.1", "bmad-loop-0.11.2"))
    return poster


@pytest.fixture
def stale(root) -> Path:
    return _stale_poster(root, REFRESH_POSTER)


def _refresh_lines(capsys, *flags: str) -> list[str]:
    capsys.readouterr()
    assert deck_facts.main(["pyforge-atlas", "--refresh", *flags]) == 0
    return capsys.readouterr().out.splitlines()


def test_refresh_rewrites_stale_marks_by_the_old_literals_shape(root, stale, capsys):
    out = _refresh_lines(capsys)
    assert out[0].startswith("pyforge-atlas: wrote")  # the ledger is written first
    assert _kind(out, "refreshed") == [
        'refreshed  fleet_stories_done_total  "4/6" -> "5/6"',            # value -> value
        'refreshed  fleet_epics_done_total  "2 of 4" -> "3 of 4"',        # shown_as[1] keeps its shape
        'refreshed  bmad_loop_version  "v0.11.1" -> "v0.11.2"',           # the stripped v restored
        'refreshed  mason_stories_done_total  "1/2" -> "2/2"',            # `1 / 2` normalised like --check
    ]
    assert _kind(out, "skipped") == ["skipped  atlas_verbs  nested mark", "skipped  tests_collected  no row"]
    assert not any("bmad_core_version" in l for l in out)  # already resolves: untouched, unprinted
    assert out[-1] == "summary   pyforge-atlas: 4 refreshed, 2 skipped"
    assert _rows(root, "pyforge-atlas")["fleet_stories_done_total"]["value"] == "5/6"


def test_refresh_splices_bytes_only_inside_rewritten_spans(root, stale, capsys):
    _refresh_lines(capsys)
    # CRLF line endings, the middle dots, the prose tokens `4/6` / `v0.11.1`, the
    # nested and no-row marks and the span's own edge whitespace all survive.
    assert stale.read_bytes() == REFRESHED_POSTER.encode("utf-8")


def test_refresh_is_idempotent_and_leaves_check_clean(root, stale, monkeypatch, capsys):
    monkeypatch.setattr(deck_facts, "tests_collected", lambda root, station: "2140")
    out = _refresh_lines(capsys, "--with-tests", "--check")
    # a row the previous ledger lacked (tests_collected on a plain run) still refreshes
    assert 'refreshed  tests_collected  "2132" -> "2140"' in out
    summary = _kind(out, "summary")
    assert summary[0] == "summary   pyforge-atlas: 5 refreshed, 1 skipped"  # nested atlas_verbs only
    # --refresh --check: the check runs after the refresh, against the ledger just written
    assert out.index(summary[0]) < out.index(summary[1])
    assert not _kind(out, "mismatch") and not _kind(out, "drifted")
    assert "0 mismatch" in summary[1] and "0 drifted" in summary[1]

    after = stale.read_bytes()
    again = _refresh_lines(capsys, "--with-tests")
    assert not _kind(again, "refreshed")
    assert again[-1] == "summary   pyforge-atlas: 0 refreshed, 1 skipped"
    assert stale.read_bytes() == after


def test_refresh_keeps_the_shape_when_facts_yaml_was_already_rederived(root, stale, capsys):
    assert deck_facts.main(["pyforge-atlas"]) == 0  # a plain derive after the move: previous == fresh
    out = _refresh_lines(capsys)
    assert 'refreshed  fleet_epics_done_total  "2 of 4" -> "3 of 4"' in out
    assert 'refreshed  bmad_loop_version  "v0.11.1" -> "v0.11.2"' in out
    assert stale.read_bytes() == REFRESHED_POSTER.encode("utf-8")


def test_refresh_with_no_stale_mark_leaves_the_poster_bytes_unchanged(root, capsys):
    poster = _poster(root)
    poster.write_bytes(REFRESH_POSTER.encode("utf-8"))
    assert deck_facts.main(["pyforge-atlas"]) == 0
    before = poster.stat().st_mtime_ns
    out = _refresh_lines(capsys)
    assert out[-1] == "summary   pyforge-atlas: 0 refreshed, 2 skipped"
    assert poster.read_bytes() == REFRESH_POSTER.encode("utf-8")
    assert poster.stat().st_mtime_ns == before  # not even rewritten with identical bytes


def test_refresh_without_a_poster_says_so_and_still_writes_the_ledger(root, capsys):
    assert deck_facts.main(["pyforge-doctor", "--refresh"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert f"no poster: presentations/pyforge-doctor/project/*{deck_facts.POSTER_SUFFIX}" in out
    assert out[-1] == "summary   pyforge-doctor: 0 refreshed, 0 skipped"
    assert (root / "presentations/pyforge-doctor/facts.yaml").is_file()


def test_replacement_maps_value_to_value_and_shown_as_index_to_index():
    prev = {"value": "848/878", "shown_as": ["848/878", "848 of 878", "848 done"]}
    new = {"value": "852/878", "shown_as": ["852/878", "852 of 878"]}
    assert deck_facts._replacement("848/878", prev, new) == "852/878"
    assert deck_facts._replacement("848 of 878", prev, new) == "852 of 878"
    assert deck_facts._replacement("848 done", prev, new) == "852/878"      # shown_as[2] gone: the value
    assert deck_facts._replacement("848 of 878", None, new) == "852 of 878"  # no previous row: same digit shape
    assert deck_facts._replacement("848 of 878", new, new) == "852 of 878"   # ledger already re-derived
    assert deck_facts._replacement("stale", prev, new) == "852/878"          # no shape match: the value
    status = {"value": "in-progress", "shown_as": ["in-progress"]}
    assert deck_facts._replacement("ready", None, status) == "in-progress"


# --- Story 20.14 review round: --refresh must rewrite exactly the marks --check
# reads -- located with the parser's own tag bookkeeping, never a regex over raw
# text -- and must leave every other `data-fact` in the file alone.

def test_a_quoted_angle_bracket_in_an_attribute_does_not_cut_the_span(root, capsys):
    body = '<p>fleet <span data-fact="fleet_stories_done_total" title="4/6 -> 5/6">4/6</span></p>\n'
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "refreshed") == ['refreshed  fleet_stories_done_total  "4/6" -> "5/6"']
    assert not _kind(out, "skipped")
    assert poster.read_text(encoding="utf-8") == body.replace(">4/6<", ">5/6<")  # the attribute survives


def test_an_untokenizable_start_tag_is_reported_not_spliced(root, capsys):
    """An unterminated attribute quote: the parser cannot read the tag, so nothing
    downstream of it is a mark anyone can trust -- report, never guess."""
    body = '<p>fleet <span data-fact="fleet_stories_done_total" title="oops>4/6</span> tail</p>\n'
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "skipped") == ["skipped  fleet_stories_done_total  unparsed tag"]
    assert poster.read_text(encoding="utf-8") == body


def test_unquoted_and_spaced_data_fact_attributes_are_refreshed(root, capsys):
    """Both forms --check's parser accepts; the old regex visited neither."""
    body = ('<p><span data-fact=fleet_stories_done_total>4/6</span> · '
            '<span data-fact = "fleet_epics_done_total">2 of 4</span></p>\n')
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "refreshed") == [
        'refreshed  fleet_stories_done_total  "4/6" -> "5/6"',
        'refreshed  fleet_epics_done_total  "2 of 4" -> "3 of 4"',
    ]
    assert poster.read_text(encoding="utf-8") == body.replace(">4/6<", ">5/6<").replace(">2 of 4<", ">3 of 4<")


def test_a_mark_check_reads_but_refresh_misses_is_reported_unvisited(root, monkeypatch, capsys):
    """The cross-check that keeps `0 skipped` from ever hiding a stale mark."""
    body = ('<p><span data-fact="fleet_stories_done_total">4/6</span> · '
            '<span data-fact="fleet_epics_done_total">2 of 4</span></p>\n')
    poster = _stale_poster(root, body)
    real = deck_facts._mark_spans
    monkeypatch.setattr(deck_facts, "_mark_spans",
                        lambda text: [m for m in real(text) if m["id"] != "fleet_epics_done_total"])
    out = _refresh_lines(capsys)
    assert "unvisited  fleet_epics_done_total  mark not reachable by --refresh" in out
    assert out[-1] == "summary   pyforge-atlas: 1 refreshed, 0 skipped"
    assert ">2 of 4<" in poster.read_text(encoding="utf-8")  # still stale, and now said out loud


def test_marks_the_check_never_reads_are_skipped_not_rewritten(root, capsys):
    body = (
        '<head><title><span data-fact="fleet_stories_done_total">4/6</span></title>\n'
        '<style>/* <span data-fact="fleet_stories_done_total">4/6</span> */</style>\n'
        '<script>var s = "<span data-fact=\'fleet_stories_done_total\'>4/6</span>";</script></head>\n'
        '<body><!-- <span data-fact="fleet_stories_done_total">4/6</span> -->\n'
        '<p><b data-fact="atlas_verbs"><i data-fact="fleet_stories_done_total">4/6</i></b></p>\n'
        "</body>\n")
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "skipped") == [
        "skipped  fleet_stories_done_total  inside <title>",
        "skipped  fleet_stories_done_total  inside <style>",
        "skipped  fleet_stories_done_total  inside <script>",
        "skipped  fleet_stories_done_total  inside <comment>",
        "skipped  atlas_verbs  nested mark",
        "skipped  fleet_stories_done_total  inside nested mark",
    ]
    assert not _kind(out, "refreshed")
    assert poster.read_text(encoding="utf-8") == body


def test_unclosed_and_void_marks_are_not_a_plain_span(root, capsys):
    """`nested mark` means "the span holds another tag"; a span that never closes
    and a tag with no span at all are a different thing and say so."""
    body = ('<p><span data-fact="fleet_stories_done_total">4/6</p>\n'
            '<p><img data-fact="fleet_epics_done_total"/> · '
            '<img data-fact="bmad_loop_version"> · '
            '<span data-fact="mason_stories_done_total"/></p>\n')
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "skipped") == [
        "skipped  fleet_stories_done_total  not a plain span",
        "skipped  fleet_epics_done_total  not a plain span",
        "skipped  bmad_loop_version  not a plain span",
        "skipped  mason_stories_done_total  not a plain span",
    ]
    assert poster.read_text(encoding="utf-8") == body


def test_entity_encoded_mark_text_is_left_to_the_author(root, capsys):
    """Rewriting would flatten the entities to plain text, changing bytes beyond
    the literal -- and a mark that already resolves stays unprinted either way."""
    body = ('<p><span data-fact="fleet_stories_done_total">&nbsp;4/6&nbsp;</span> · '
            '<span data-fact="fleet_epics_done_total">2&#32;of&#32;4</span> · '
            '<span data-fact="mason_stories_done_total">&nbsp;2/2&nbsp;</span></p>\n')
    poster = _stale_poster(root, body)
    out = _refresh_lines(capsys)
    assert _kind(out, "skipped") == [
        "skipped  fleet_stories_done_total  entities",
        "skipped  fleet_epics_done_total  entities",
    ]
    assert not _kind(out, "refreshed")
    assert poster.read_text(encoding="utf-8") == body


def test_replacement_prefers_the_shape_over_a_reordered_shown_as_index():
    prev = {"value": "848/878", "shown_as": ["848/878", "848 of 878"]}
    fresh = {"value": "852/878", "shown_as": ["852/878", "852 done", "852 of 878"]}
    # the index alone would return `852 done`: a literal of a different shape
    assert deck_facts._replacement("848 of 878", prev, fresh) == "852 of 878"
    assert deck_facts._replacement("848/878", prev, fresh) == "852/878"


def test_a_corrupt_ledger_never_breaks_the_regeneration_command(root, capsys):
    corrupt = "facts: [\n  - id: x\n   value: 'unclosed\n"
    ledger = root / "presentations/pyforge-atlas/facts.yaml"
    _write(ledger, corrupt)
    assert deck_facts.main(["pyforge-atlas"]) == 0  # the plain run is what REPAIRS it
    assert _rows(root, "pyforge-atlas")["bmad_core_version"]["value"] == "6.12.0"

    ledger.write_text(corrupt, encoding="utf-8")
    _poster(root).write_bytes(REFRESH_POSTER.encode("utf-8"))
    capsys.readouterr()
    assert deck_facts.main(["pyforge-atlas", "--refresh"]) == 0  # simply no previous ledger
    assert "facts.yaml is not valid YAML -- treated as no previous ledger" in capsys.readouterr().err


def test_a_non_utf8_poster_is_skipped_not_a_traceback(root, capsys):
    poster = _poster(root)
    poster.write_bytes(b'<p><span data-fact="fleet_stories_done_total">4/6 \xff\xfe</span></p>\n')
    before = poster.read_bytes()
    capsys.readouterr()
    assert deck_facts.main(["pyforge-atlas", "--refresh"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert "skipped poster: not UTF-8" in out
    assert out[-1] == "summary   pyforge-atlas: 0 refreshed, 0 skipped"
    assert poster.read_bytes() == before
    assert (root / "presentations/pyforge-atlas/facts.yaml").is_file()


def test_refresh_reads_the_poster_before_it_advances_the_ledger(root, monkeypatch):
    """A ledger written past an unreadable poster would leave the poster stale with
    nothing left to compare it against."""
    ghost = root / "presentations/pyforge-atlas/project/Ghost Infographic standalone.html"
    monkeypatch.setattr(deck_facts, "poster_hits", lambda r, slug: [ghost])
    with pytest.raises(OSError):
        deck_facts.main(["pyforge-atlas", "--refresh"])
    assert not (root / "presentations/pyforge-atlas/facts.yaml").exists()


def test_refresh_with_no_previous_ledger_rewrites_by_shape(root, capsys):
    poster = _poster(root)
    original = ('<p>fleet <SPAN data-fact="fleet_stories_done_total">1/6</SPAN> · '
                "<span data-fact='fleet_epics_done_total'>1 of 4</span> · "
                '<em data-fact="bmad_loop_version">v0.9.9</em></p>\r\n')
    poster.write_bytes(original.encode("utf-8"))
    assert not (root / "presentations/pyforge-atlas/facts.yaml").exists()  # the `previous or {}` guard
    out = _refresh_lines(capsys)
    assert out[0].startswith("pyforge-atlas: wrote")
    assert out[1] == "poster: presentations/pyforge-atlas/project/Atlas Infographic standalone.html"
    assert _kind(out, "refreshed") == [
        'refreshed  fleet_stories_done_total  "1/6" -> "4/6"',      # uppercase <SPAN>
        'refreshed  fleet_epics_done_total  "1 of 4" -> "2 of 4"',  # single-quoted id, shape kept
        'refreshed  bmad_loop_version  "v0.9.9" -> "v0.11.1"',
    ]
    assert poster.read_bytes() == (original.replace(">1/6<", ">4/6<").replace(">1 of 4<", ">2 of 4<")
                                   .replace(">v0.9.9<", ">v0.11.1<")).encode("utf-8")
    assert not list((root / "presentations/pyforge-atlas/project").glob("*.tmp"))  # temp file + os.replace


# --- Story 21.3 (spec-deck-family-lockstep CAP-2): both verbs now walk every
# MARKED surface of the deck -- poster, Infographic Deck, exec summary,
# and the three marp sources -- not the poster alone. A surface only enters the
# walk once it exists AND already carries at least one `data-fact` occurrence;
# a deck where nothing but the poster is marked (the whole fleet, as of this
# story) is provably unaffected -- every test above this comment passes with
# zero changes, and `test_extra_surfaces_with_no_marks_behave_exactly_as_today`
# pins it explicitly.

def test_discover_surfaces_gates_optional_surfaces_on_marks(root):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Executive Summary.dc.html", "<p>82/94 no marks at all here</p>")
    _write(project / "Atlas - Infographic Deck.dc.html", '<p data-fact="stories_done_total">2/3</p>')
    notes: list[str] = []
    names = [n for n, _ in deck_facts.discover_surfaces(root, "pyforge-atlas", notes)]
    assert names == ["poster", "infographic-deck"]  # exec summary unmarked -> excluded; poster always present


def test_the_retired_head_is_never_a_surface(root):
    """HERALD-CAP-20 as amended (herald Story 67.7): the Design-wrapped
    ``- Infographic.dc.html`` head retired, so even a marked one is never walked."""
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Infographic.dc.html", '<p data-fact="stories_done_total">2/3</p>')
    notes: list[str] = []
    names = [n for n, _ in deck_facts.discover_surfaces(root, "pyforge-atlas", notes)]
    assert names == ["poster"]
    assert not hasattr(deck_facts, "HEAD_SUFFIX")
    assert notes == []


def test_discover_surfaces_reports_the_poster_slot_even_when_missing(root):
    notes: list[str] = []
    assert deck_facts.discover_surfaces(root, "pyforge-doctor", notes) == [("poster", None)]


def test_discover_surfaces_marp_date_glob_skips_the_narration_sibling(root):
    """A real fleet sibling: `<slug>-infographic-deck-narration-<date>.md` starts
    with the same `<slug>-infographic-` prefix as the genuine source and sorts
    after it by date -- deck_export.py's own looser glob would pick it as
    "newest". The date must anchor immediately after the kind."""
    marp = root / "presentations/pyforge-atlas/src/marp"
    _write(marp / "pyforge-atlas-infographic-2026-07-24.md", '<p data-fact="x">1</p>')
    _write(marp / "pyforge-atlas-infographic-deck-narration-2026-07-31.md", '<p data-fact="x">1</p>')
    notes: list[str] = []
    surfaces = dict(deck_facts.discover_surfaces(root, "pyforge-atlas", notes))
    assert surfaces["marp-infographic"].name == "pyforge-atlas-infographic-2026-07-24.md"


def test_discover_surfaces_picks_the_newest_dated_marp_source(root):
    marp = root / "presentations/pyforge-atlas/src/marp"
    _write(marp / "pyforge-atlas-infographic-2026-07-24.md", '<p data-fact="x">1</p>')
    _write(marp / "pyforge-atlas-infographic-2026-08-31.md", '<p data-fact="x">1</p>')
    notes: list[str] = []
    surfaces = dict(deck_facts.discover_surfaces(root, "pyforge-atlas", notes))
    assert surfaces["marp-infographic"].name == "pyforge-atlas-infographic-2026-08-31.md"


def test_discover_surfaces_names_ambiguous_suffix_matches(root):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Executive Summary.dc.html", '<p data-fact="x">1</p>')
    _write(project / "Zeta - Executive Summary.dc.html", '<p data-fact="x">1</p>')
    notes: list[str] = []
    surfaces = dict(deck_facts.discover_surfaces(root, "pyforge-atlas", notes))
    assert any("multiple matches" in n and "Executive Summary" in n for n in notes)
    # the tie-break itself, not just the stderr note: sorted-first, matching
    # poster_hits'/derive's own precedent (test_multiple_posters_are_named_and_the_first_is_used)
    assert surfaces["exec-summary"].name == "Atlas - Executive Summary.dc.html"


def test_check_alone_prints_ambiguous_surface_discovery_notes_to_stderr(root, capsys):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas Infographic standalone.html", '<p data-fact="x">1</p>')
    _write(project / "Atlas - Executive Summary.dc.html", '<p data-fact="x">1</p>')
    _write(project / "Zeta - Executive Summary.dc.html", '<p data-fact="x">1</p>')
    deck_facts.main(["pyforge-atlas"])
    deck_facts.main(["pyforge-atlas", "--check"])
    err = capsys.readouterr().err
    assert err.count("multiple matches") == 1
    assert "Executive Summary" in err


def test_check_names_the_surface_and_a_clean_surface_is_silent(root, capsys):
    project = root / "presentations/pyforge-atlas/project"
    # fleet_epics_done_total resolves cleanly on the poster already ("2 / 4");
    # planting a stale mark on the exec summary isolates a mismatch to that surface alone.
    _write(project / "Atlas - Executive Summary.dc.html",
           '<p>epics <span data-fact="fleet_epics_done_total">9 / 9</span></p>')
    _write(project / "Atlas - Infographic Deck.dc.html", "<p>no marks here, just 1/2 prose</p>")
    deck_facts.main(["pyforge-atlas"])
    out = _check_lines(capsys, "pyforge-atlas")
    assert "exec-summary: presentations/pyforge-atlas/project/Atlas - Executive Summary.dc.html" in out
    assert not any(l.startswith("infographic-deck:") for l in out)  # unmarked: never walked
    head_mismatch = [l for l in _kind(out, "mismatch") if "fleet_epics_done_total" in l and '"9/9"' in l]
    assert len(head_mismatch) == 1
    assert not any("1/2" in l for l in _kind(out, "unmarked"))  # the unmarked surface was never swept


def test_check_prints_no_header_for_a_marked_but_fully_clean_surface(root, capsys):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Executive Summary.dc.html",
           '<p>epics <span data-fact="fleet_epics_done_total">2/4</span></p>')  # already resolves
    deck_facts.main(["pyforge-atlas"])
    out = _check_lines(capsys, "pyforge-atlas")
    assert not any(l.startswith("exec-summary:") for l in out)


def test_unshown_aggregates_across_every_walked_surface(root, capsys):
    """`package_version` ("0.1.0") appears nowhere in the poster fixture and is
    `unshown` there alone; marking it correctly on another surface must clear it
    deck-wide, since `unshown` asks whether ANY walked surface shows the value."""
    project = root / "presentations/pyforge-atlas/project"
    deck_facts.main(["pyforge-atlas"])
    baseline = _check_lines(capsys, "pyforge-atlas")
    assert "package_version" in {l.split()[1] for l in _kind(baseline, "unshown")}
    _write(project / "Atlas - Executive Summary.dc.html",
           '<p>version <span data-fact="package_version">0.1.0</span></p>')
    out = _check_lines(capsys, "pyforge-atlas")
    assert "package_version" not in {l.split()[1] for l in _kind(out, "unshown")}


def test_extra_surfaces_with_no_marks_behave_exactly_as_today(root, capsys):
    """The AC's own wording: a deck whose extra surfaces carry no marks behaves
    exactly as today. Real content, real files, zero `data-fact` anywhere in
    them -- output must be byte-identical to the poster-only baseline."""
    project = root / "presentations/pyforge-atlas/project"
    marp = root / "presentations/pyforge-atlas/src/marp"
    extras = {
        project / "Atlas - Infographic Deck.dc.html": "<p>more unmarked prose, 2026-01-01</p>",
        project / "Atlas - Executive Summary.dc.html": "<p>yet more, v1.2.3</p>",
        marp / "pyforge-atlas-deck-2026-07-24.md": "# unmarked deck\n",
    }
    for path, text in extras.items():
        _write(path, text)
    deck_facts.main(["pyforge-atlas"])
    with_extras = _check_lines(capsys, "pyforge-atlas")
    for path in extras:
        path.unlink()
    without_extras = _check_lines(capsys, "pyforge-atlas")
    assert with_extras == without_extras


def test_refresh_rewrites_every_marked_surface_and_sums_the_summary(root, stale, capsys):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Infographic Deck.dc.html",
           '<p>fleet <span data-fact="fleet_stories_done_total">4/6</span></p>')
    out = _refresh_lines(capsys)
    assert "infographic-deck: presentations/pyforge-atlas/project/Atlas - Infographic Deck.dc.html" in out
    assert 'refreshed  fleet_stories_done_total  "4/6" -> "5/6"' in _kind(out, "refreshed")
    # 4 refreshed + 2 skipped from the poster (base fixture) + 1 refreshed from the Infographic Deck
    assert out[-1] == "summary   pyforge-atlas: 5 refreshed, 2 skipped"
    assert (project / "Atlas - Infographic Deck.dc.html").read_text(encoding="utf-8") == (
        '<p>fleet <span data-fact="fleet_stories_done_total">5/6</span></p>')


def test_refresh_never_touches_an_unmarked_surface(root, stale, capsys):
    project = root / "presentations/pyforge-atlas/project"
    deck_path = project / "Atlas - Infographic Deck.dc.html"
    _write(deck_path, "<p>no marks here, just 1/2 prose</p>")
    before = deck_path.read_bytes()
    before_mtime = deck_path.stat().st_mtime_ns
    out = _refresh_lines(capsys)
    assert not any(l.startswith("infographic-deck:") for l in out)
    assert deck_path.read_bytes() == before
    assert deck_path.stat().st_mtime_ns == before_mtime


def test_refresh_reads_every_marked_surface_before_it_advances_the_ledger(root, monkeypatch):
    """The poster-only invariant (`test_refresh_reads_the_poster_before_it_advances_the_ledger`),
    generalized: an unreadable NON-poster marked surface must equally abort
    before the ledger is written, leaving nothing stale with no comparison left."""
    ghost = root / "presentations/pyforge-atlas/project/Ghost - Infographic Deck.dc.html"
    real_suffix_hit = deck_facts._suffix_hit
    monkeypatch.setattr(
        deck_facts, "_suffix_hit",
        lambda project, suffix, notes: ghost if suffix == deck_facts.DECK_SUFFIX
        else real_suffix_hit(project, suffix, notes))
    monkeypatch.setattr(deck_facts, "_has_marks", lambda path: True)
    with pytest.raises(OSError):
        deck_facts.main(["pyforge-atlas", "--refresh"])
    assert not (root / "presentations/pyforge-atlas/facts.yaml").exists()


def test_check_reports_non_utf8_on_a_non_poster_surface_instead_of_crashing(root, capsys):
    """`_check_surface` reads with the same undefended `encoding="utf-8"` the
    poster always has, but --check now walks MORE files than just the poster --
    a marked non-UTF-8 Infographic Deck must be reported and skipped, not raise out of an
    advisory tool that promises exit 0 always."""
    project = root / "presentations/pyforge-atlas/project"
    (project / "Atlas - Infographic Deck.dc.html").write_bytes(
        b'<p><span data-fact="fleet_epics_done_total">9 / 9 \xff\xfe</span></p>\n')
    deck_facts.main(["pyforge-atlas"])
    out = _check_lines(capsys, "pyforge-atlas")
    assert "skipped infographic-deck: not UTF-8" in out
    assert not any("fleet_epics_done_total" in l for l in _kind(out, "mismatch"))
    assert out[-1].startswith("summary")  # advisory: reaches the end, never raises


def test_refresh_skip_reasons_apply_on_a_non_poster_surface(root, stale, capsys):
    """The skip machinery (`refresh()`, unchanged) is exercised on the poster
    extensively elsewhere; this pins that the SAME reasons fire when the
    surface is something other than the poster, since Story 21.3's own AC says
    they "apply per surface"."""
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Infographic Deck.dc.html",
           '<p><b data-fact="atlas_verbs"><i>2</i></b> · '
           '<span data-fact="fleet_stories_done_total">4/6</span></p>')
    out = _refresh_lines(capsys)
    assert "skipped  atlas_verbs  nested mark" in _kind(out, "skipped")
    assert 'refreshed  fleet_stories_done_total  "4/6" -> "5/6"' in _kind(out, "refreshed")


def test_unvisited_cross_check_applies_on_a_non_poster_surface(root, monkeypatch, capsys):
    project = root / "presentations/pyforge-atlas/project"
    _write(project / "Atlas - Infographic Deck.dc.html",
           '<p><span data-fact="fleet_stories_done_total">4/6</span> · '
           '<span data-fact="fleet_epics_done_total">2 of 4</span></p>')
    deck_facts.main(["pyforge-atlas"])
    _store(root, mason=MASON_LANDED)
    real = deck_facts._mark_spans
    monkeypatch.setattr(deck_facts, "_mark_spans",
                        lambda text: [m for m in real(text) if m["id"] != "fleet_epics_done_total"])
    out = _refresh_lines(capsys)
    assert "unvisited  fleet_epics_done_total  mark not reachable by --refresh" in out


# --- DW-FU-20-2: the collect-count regex against REAL pytest output ---------
#
# The suite above stubs `tests_collected` wholesale, so `_PYTEST_COLLECTED` and
# the reversed-line scan had only ever run against synthetic strings. That is
# the whole of DW-FU-20-2: the plumbing was proven, the parse was not, and a
# pytest release changing its summary line would have gone unnoticed until a
# deck silently lost its test-count row (`tests_collected` returns None on no
# match, and the row is advisory).
#
# These run a REAL `pytest --collect-only -q` over a throwaway package, so they
# pin the parse against whatever pytest is actually installed. They deliberately
# do NOT shell out through `tests_command()`'s `pixi run -e pyforge-<station>`:
# that needs a provisioned station env, which would make the test skip on most
# machines -- exactly the "only the plumbing is verified" hole being closed.


def _collect_output(tmp_path: Path, n: int, deselect: bool = False) -> str:
    """Real `pytest --collect-only -q` stdout for `n` trivial tests."""
    import subprocess

    pkg = tmp_path / "realcollect"
    pkg.mkdir()
    body = "".join(
        f"def test_n{i}():\n    assert True\n\n\ndef test_slow{i}():\n    assert True\n\n\n"
        if deselect else f"def test_n{i}():\n    assert True\n\n\n"
        for i in range(n)
    )
    if deselect:
        (pkg / "conftest.py").write_text(
            "import pytest\n\n\n"
            "def pytest_collection_modifyitems(config, items):\n"
            "    keep, drop = [], []\n"
            "    for it in items:\n"
            "        (drop if 'slow' in it.name else keep).append(it)\n"
            "    if drop:\n"
            "        config.hook.pytest_deselected(items=drop)\n"
            "        items[:] = keep\n",
            encoding="utf-8",
        )
    (pkg / "test_real.py").write_text(body, encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider", str(pkg)],
        capture_output=True, text=True, check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def test_collected_regex_matches_real_pytest_summary(tmp_path):
    """The plain `N tests collected` form, parsed from real pytest stdout."""
    out = _collect_output(tmp_path, 3)
    assert "collected" in out, out
    hit = None
    for line in reversed(out.splitlines()):          # the function's own scan order
        m = deck_facts._PYTEST_COLLECTED.search(line)
        if m:
            hit = m.group(1)
            break
    assert hit == "3", f"regex did not parse real pytest output:\n{out}"


def test_collected_regex_matches_real_deselected_summary(tmp_path):
    """The `N/M tests collected` form pytest emits once anything is deselected.

    `(?:/\\d+)?` exists for exactly this, and the group must capture the
    SELECTED count (the left number), not the total.
    """
    out = _collect_output(tmp_path, 3, deselect=True)
    hit = None
    for line in reversed(out.splitlines()):
        m = deck_facts._PYTEST_COLLECTED.search(line)
        if m:
            hit = m.group(1)
            break
    assert hit == "3", f"expected the selected count from real output:\n{out}"


def test_collected_scan_is_reversed_so_a_later_summary_wins(tmp_path):
    """Real stdout lists every test id before the summary, so a forward scan
    could match a digit in a node id. The function scans in reverse; this pins
    that the summary line is what is read, not the first line containing a
    number."""
    out = _collect_output(tmp_path, 2)
    lines = out.splitlines()
    summary_idx = max(
        i for i, line in enumerate(lines) if deck_facts._PYTEST_COLLECTED.search(line)
    )
    assert summary_idx > 0, f"summary was the first line; fixture too small:\n{out}"
    assert deck_facts._PYTEST_COLLECTED.search(lines[summary_idx]).group(1) == "2"


# --- Story 67.6 (HERALD-CAP-15 as amended 2026-11-28): structural rows ----
#
# Every deck's ledger carries the roster, a station deck its verb or duty list from the
# station's own --help, a deck with its own Spec the capability counts by marker; no
# ledger carries a `dream_log_<date>` row, and a date row never moves a verdict.

# Five capability lines of atlas's initiative ticket (one restated) and their markers in the id map: ATLAS-CAP-1 and
# 4 shipped, 2 ready (its marker's first word), 3 retired, 5 unmarked; a map row for an id the ticket does not hold,
# and one of another prefix, never count.
MARKED_BODY = (
    "## Requirements\n\n- ATLAS-CAP-1: a\n- ATLAS-CAP-2: b ← spec-other CAP-9\n- ATLAS-CAP-3: c\n- ATLAS-CAP-4: d\n"
    "- ATLAS-CAP-5: an unmarked capability\n- ATLAS-CAP-1: restated; a second line for an id never recounts it\n"
)
MARKED_MAP = (
    ("ATLAS-CAP-1", "(shipped 2026-01-02)"), ("ATLAS-CAP-2", "(ready 2026-03-03; amended 2026-03-04)"),
    ("ATLAS-CAP-3", "(retired 2026-04-04: never built)"), ("ATLAS-CAP-4", "(shipped 2026-05-05; not met: DW-x-1)"),
    ("ATLAS-CAP-5", ""), ("ATLAS-CAP-9", "(shipped 2026-06-06)"), ("DOCTOR-CAP-1", "(shipped 2026-06-06)"),
)


def test_every_deck_ledger_carries_guild_stations(root):
    for slug in ("pyforge-atlas", "pyforge-doctor", "pyforge-genesis"):
        deck_facts.main([slug])
        row = _rows(root, slug).get("guild_stations")
        assert row is not None, f"{slug}'s ledger lacks guild_stations"
        assert row["value"] == "doctor, atlas, mason"
        assert row["source"] == "docs/governance/guild-roster.json"


def test_a_station_deck_ledger_carries_its_verb_list_from_its_own_help(root, monkeypatch):
    calls: list[tuple[str, str]] = []

    def fake(root_, station, entry):
        calls.append((station, entry))
        return HELP.get(station)

    monkeypatch.setattr(deck_facts, "station_help", fake)
    deck_facts.main(["pyforge-atlas"])
    assert calls == [("atlas", "atlas")]  # the deck's own station, by its console entry
    assert "atlas_verbs" in _rows(root, "pyforge-atlas"), "pyforge-atlas's ledger lacks its verb list"
    deck_facts.main(["pyforge-genesis"])
    assert not [k for k in _rows(root, "pyforge-genesis") if k.endswith("_verbs")]  # not a station


def test_a_help_that_fails_or_lists_nothing_omits_the_verb_row_by_name(root, monkeypatch, capsys):
    monkeypatch.setattr(deck_facts, "station_help", lambda r, st, e: None)
    deck_facts.main(["pyforge-atlas"])
    err = capsys.readouterr().err
    assert "omitted atlas_verbs: `pixi run --frozen -e pyforge-atlas atlas --help` did not run cleanly" in err
    assert "atlas_verbs" not in _rows(root, "pyforge-atlas")
    monkeypatch.setattr(deck_facts, "station_help", lambda r, st, e: "usage: atlas [-h]\n")
    deck_facts.main(["pyforge-atlas"])
    assert "lists no subcommands this script can read" in capsys.readouterr().err


def test_no_ledger_carries_a_dream_log_row(root):
    """The fixture Dream has a dated Realization log; no row is derived from it (CAP-65)."""
    assert "- **2026-02-02** — first" in (root / "docs/dreams/pyforge-atlas.md").read_text()
    for slug in ("pyforge-atlas", "pyforge-genesis"):
        deck_facts.main([slug])
        assert not [k for k in _rows(root, slug) if k.startswith("dream_log_")], f"{slug} carries dream_log_"
    assert not hasattr(deck_facts, "_DREAM_LOG")


def test_capabilities_are_counted_by_marker_once_per_id(root):
    _store(root, atlas_body=MARKED_BODY, capabilities=MARKED_MAP)
    deck_facts.main(["pyforge-atlas"])
    rows = _rows(root, "pyforge-atlas")
    assert (rows["caps_shipped"]["value"], rows["caps_ready"]["value"], rows["caps_retired"]["value"]) == (
        "2", "1", "1")
    assert rows["caps_shipped"]["source"] == "docs/foundry/capability-id-map.yaml"


def test_a_spec_with_no_markers_omits_the_marker_rows_by_name(root, capsys):
    deck_facts.main(["pyforge-atlas"])  # the fixture map keeps no marker for the Spec's lines
    assert "omitted caps_shipped, caps_ready, caps_retired: no `(shipped|ready|retired <date>`" in (
        capsys.readouterr().err)
    assert not [k for k in _rows(root, "pyforge-atlas") if k.startswith("caps_")]


def test_a_date_row_move_is_reported_dated_and_never_counted_as_drift(root, monkeypatch, capsys):
    deck_facts.main(["pyforge-atlas"])
    monkeypatch.setattr(deck_facts, "head_info", lambda r: dict(HEAD, short_date="2026-02-01"))
    monkeypatch.setattr(deck_facts, "poster_commit_date", lambda r, p: "2026-01-31")
    out = _check_lines(capsys, "pyforge-atlas")
    assert _kind(out, "dated") == [
        'dated     poster_last_commit_date  ledger "2025-12-31", fresh "2026-01-31" -- a date: never a verdict',
        'dated     tree_commit_date  ledger "2026-01-01", fresh "2026-02-01" -- a date: never a verdict',
    ]
    assert not _kind(out, "drifted")
    assert "0 drifted" in out[-1]


def test_rederiving_with_structural_rows_on_an_unchanged_tree_is_byte_identical(root):
    _store(root, atlas_body=MARKED_BODY, capabilities=MARKED_MAP)
    for slug in ("pyforge-atlas", "pyforge-mason", "pyforge-genesis"):
        deck_facts.main([slug])
        first = (root / "presentations" / slug / "facts.yaml").read_bytes()
        deck_facts.main([slug])
        assert (root / "presentations" / slug / "facts.yaml").read_bytes() == first, slug


def test_help_command_runs_the_entry_in_the_stations_own_env(monkeypatch, tmp_path):
    seen: dict = {}

    def fake_run(argv, **kwargs):
        seen.update(argv=list(argv), **kwargs)
        return SimpleNamespace(returncode=0, stdout=ATLAS_HELP)

    monkeypatch.setattr(deck_facts.subprocess, "run", fake_run)
    assert deck_facts.station_help(tmp_path, "atlas", "pyforge-atlas") == ATLAS_HELP
    assert seen["argv"] == ["pixi", "run", "--frozen", "-e", "pyforge-atlas", "pyforge-atlas", "--help"]
    assert seen["cwd"] == tmp_path and seen["env"]["NO_COLOR"] == "1" and seen["timeout"]
    monkeypatch.setattr(deck_facts.subprocess, "run",
                        lambda *a, **k: SimpleNamespace(returncode=1, stdout=ATLAS_HELP))
    assert deck_facts.station_help(tmp_path, "atlas", "pyforge-atlas") is None

    def timeout(*a, **k):
        raise deck_facts.subprocess.TimeoutExpired(cmd="pixi", timeout=1)

    monkeypatch.setattr(deck_facts.subprocess, "run", timeout)
    assert deck_facts.station_help(tmp_path, "atlas", "pyforge-atlas") is None


def test_station_help_runs_pixi_from_the_project_a_symlinked_pixi_dir_owns(monkeypatch, tmp_path):
    """A docs-site test build links .pixi; pixi refuses a moved environment, so --help runs in the owner."""
    owner = tmp_path / "owner"
    (owner / ".pixi").mkdir(parents=True)
    copy = tmp_path / "copy"
    copy.mkdir()
    (copy / ".pixi").symlink_to(owner / ".pixi")
    seen: dict = {}

    def fake_run(argv, **kwargs):
        seen.update(argv=list(argv), **kwargs)
        return SimpleNamespace(returncode=0, stdout=ATLAS_HELP)

    monkeypatch.setattr(deck_facts.subprocess, "run", fake_run)
    assert deck_facts.station_help(copy, "atlas", "pyforge-atlas") == ATLAS_HELP
    assert Path(seen["cwd"]).resolve() == owner.resolve()


def _real_argparse_help(metavar: str | None) -> str:
    import argparse

    p = argparse.ArgumentParser(prog="tool")
    sub = p.add_subparsers(metavar=metavar) if metavar else p.add_subparsers()
    for name in ("keys", "deploy", "shell-init"):
        sub.add_parser(name, help=f"{name} help that runs long enough to wrap onto a second line "
                                  "of the argparse help output")
    sub.add_parser("hidden-from-list")  # no help: absent from the indented list, present in braces
    return p.format_help()


def test_parse_help_verbs_reads_real_argparse_braces_in_order():
    assert deck_facts.parse_help_verbs(_real_argparse_help(None)) == [
        "keys", "deploy", "shell-init", "hidden-from-list"]


def test_parse_help_verbs_reads_real_argparse_metavar_listing():
    # herald's form: a metavar hides the braces, so the four-space names are the list
    assert deck_facts.parse_help_verbs(_real_argparse_help("command")) == ["keys", "deploy", "shell-init"]


def test_parse_help_verbs_reads_real_click_commands():
    click = pytest.importorskip("click")

    @click.group()
    def cli() -> None:
        """A group."""

    for name in ("run", "package", "ipython"):
        cli.command(name, help=f"{name} it.")(lambda: None)
    text = cli.get_help(click.Context(cli, info_name="pyforge-atlas"))
    assert deck_facts.parse_help_verbs(text) == ["ipython", "package", "run"]  # click sorts


def test_parse_help_verbs_reads_a_typer_rich_commands_box():
    text = (
        " Usage: scribe [OPTIONS] COMMAND [ARGS]...\n\n"
        "╭─ Options ──────────────────────────╮\n"
        "│ --version   Show the version.       │\n"
        "╰────────────────────────────────────╯\n"
        "╭─ Commands ─────────────────────────╮\n"
        "│ capture  Append a record, its index │\n"
        "│          line under a hub.          │\n"
        "│ recall   Answer from the graph.     │\n"
        "│ graph    Graph commands.            │\n"
        "╰────────────────────────────────────╯\n"
    )
    assert deck_facts.parse_help_verbs(text) == ["capture", "recall", "graph"]


def test_parse_help_verbs_on_a_help_with_no_subcommands_is_empty():
    assert deck_facts.parse_help_verbs("usage: x [-h]\n\noptions:\n  -h, --help  show\n") == []


def test_deck_facts_imports_no_station_package():
    """Story 67.6 Never-boundary: the verb list comes from a subprocess, never an import. The two store modules of
    ``pyforge.core`` are the only ``pyforge`` modules it imports (herald Story 74.3)."""
    tree = ast.parse((REPO_ROOT / "scripts/deck_facts.py").read_text(encoding="utf-8"))
    names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
    names += [f"{n.module}.{a.name}" for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names]
    store = {"pyforge.core.planning_store", "pyforge.core.ticket_tree"}
    assert not [n for n in names if (n == "pyforge" or n.startswith("pyforge.")) and n not in store]
