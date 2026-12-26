"""Unit tests for ``scripts/flag_inventory.py`` -- the per-station flag inventory (doctor Story 34.4,
FTFLAG-CAP-7).

One test per acceptance-criteria row and per I/O-matrix row of the story spec. Every judgement runs against a
fixture repo written under ``tmp_path`` (its own roster, baseline, tree, station packages, capability id map and a
planning store the testing kit builds: doctor Story 83.15 joins capabilities through the initiative ticket's
requirement lines, each entry's ``covers`` and its plan's ``surface``), so no test depends on which stories the live
tree carries; the live-tree tests pin only what holds whatever the tree carries (eight reports, and the header counts
agreeing with the gate).

The suite runs from ``pyforge-guild`` (``pixi run -e pyforge-guild python -m pytest
tests/scripts/test_flag_inventory.py -q``), and in CI from ``scripts-lib-test`` (the ``scripts-suite`` lane's
``pyforge-guild`` step). The scripts need PyYAML, which ``pyforge-ci`` (stdlib-only, steward Story 103.3) does not
carry, so the file skips there. Doctor's join loads from this checkout's source tree when ``pyforge.doctor`` is not
installed.
"""

from __future__ import annotations

import ast
import dataclasses
import json
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import pytest

pytest.importorskip("yaml")
kit = pytest.importorskip("pyforge.testing_kit.ticket_store")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import detectors  # noqa: E402
import flag_gate_check  # noqa: E402
import flag_inventory  # noqa: E402
import flag_rule  # noqa: E402

INVENTORY = _SCRIPTS_DIR / "flag_inventory.py"
SLUG = "alpha"  # the Spec slug the fixture id map gives the prefix ALPHA
KEY = "pyforge.atlas.alpha_feature"
git = shutil.which("git")

FLAG_BLOCK = """\
flag:
  key: {key}
  provider: openfeature-file
  default: {{production: off, staging: on, dev: on}}
  scope: global
  fallback: "the behaviour with the flag off"
  cleanup: 90 days after ON in every environment (Q4)
"""


def _write(root: Path, rel: str, text: str = "") -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _fixture(
    tmp_path: Path,
    *,
    stations=("atlas",),
    ended=("archived", "absorbed", "superseded"),
    tree_keys=(),
    baseline=(),
) -> Path:
    """A repo root with its own roster, baseline and tree; no Specs, no story specs, no station code."""
    _write(
        tmp_path,
        "docs/governance/guild-roster.json",
        json.dumps(
            {
                "stations": list(stations),
                "spec_statuses_ended_acts": list(ended),
                "flag_exemptions": ["docs-only", "flag-infra"],
                "flag_retrofit_cover_exemptions": ["flag-infra"],
            }
        ),
    )
    _write(
        tmp_path,
        "docs/governance/flag-rule-baseline.json",
        json.dumps({"rule_date": "2026-09-28", "specs": sorted(baseline)}),
    )
    flags = {k: {"state": "ENABLED", "variants": {"on": True, "off": False}, "defaultVariant": "on"} for k in tree_keys}
    _write(tmp_path, "src/platform/config/flags.json", json.dumps({"flags": flags}))
    for station in stations:
        _station(tmp_path, station)
    _build_store(tmp_path)
    return tmp_path


# --- the planning store (doctor Stories 83.6 and 83.15) --------------------------------------------------------------
# Every tree is a BMAD v7 store the testing kit builds. A station's capabilities are its initiative ticket's
# requirement lines (`- <PREFIX>-CAP-<n>: ...`), each prefix under the Spec slug the fixture's capability id map gives
# it; a story is an entry with a plan, which `_entries` makes cover capabilities by their prefixed ids with a
# `Surface` and which `_story_spec` writes whole (frontmatter and body), as a converted plan holds a story spec.

PREFIX = "ALPHA"


@dataclass(frozen=True)
class _Ticket:
    title: str
    ledger_key: str | None
    text: str | None = None  # the plan's whole text, written over the kit's plan
    plan: object | None = None  # a kit.Plan, or None for no plan
    covers: tuple[str, ...] = ()
    description: str | None = None
    story: dict[str, object] | None = None


@dataclass
class _Station:
    status: str = "in-progress"
    caps: dict[str, list[int]] = field(default_factory=dict)  # prefix -> numbers, in the order written
    lines: list[str] = field(default_factory=list)  # other requirement lines
    tickets: dict[tuple[int, int], _Ticket] = field(default_factory=dict)


_STORES: dict[Path, dict[str, _Station]] = {}
_PREFIXES: dict[Path, dict[str, tuple[str, str]]] = {}  # prefix -> (Spec slug, station)


def _initiative(station: str) -> str:
    return f"_bmad-output/program-pyforge/tickets/initiative-pyforge-{station}"


def _cap(n: int, prefix: str = PREFIX) -> str:
    return f"{prefix}-CAP-{n}"


def _id_map(root: Path) -> None:
    rows = "".join(
        f'  - prefix: "{prefix}"\n    spec: "{slug}"\n    space: "CAP"\n'
        f'    initiative: "initiative-pyforge-{station}"\n'
        for prefix, (slug, station) in sorted(_PREFIXES.get(root, {}).items())
    )
    _write(root, "docs/foundry/capability-id-map.yaml", f"prefixes:\n{rows or '  []\n'}capabilities: []\n")


def _build_store(root: Path):
    """Build ``root``'s store from what the helpers registered, then write each plan's own text."""
    stations = _STORES.setdefault(root, {})
    initiatives = []
    for name in stations or {"atlas": _Station()}:
        station = stations.get(name, _Station())
        body = "## Requirements\n\n" + "".join(
            f"- {_cap(n, prefix)}: capability {n}\n" for prefix, numbers in station.caps.items() for n in numbers
        )
        body += "".join(f"{line}\n" for line in station.lines)
        epics: dict[int, list] = {}
        for (epic, entry), ticket in sorted(station.tickets.items()):
            epics.setdefault(epic, []).append(
                kit.Entry(
                    id=entry,
                    title=ticket.title,
                    ledger_key=ticket.ledger_key,
                    plan=ticket.plan if ticket.text is None else kit.Plan(),
                    covers=ticket.covers,
                    description=ticket.description,
                    story=ticket.story,
                )
            )
        initiatives.append(
            kit.Initiative(
                name=name,
                frontmatter={"status": station.status},
                body=body,
                epics=tuple(kit.Epic(id=e, title=f"Epic {e}", entries=tuple(es)) for e, es in sorted(epics.items())),
            )
        )
    built = kit.build_store(root, initiatives)
    for name, station in stations.items():
        for (epic, entry), ticket in station.tickets.items():
            if ticket.text is not None:
                built.plans[f"{name}:{epic}.{entry}"].write_text(ticket.text, encoding="utf-8")
    _id_map(root)
    return built


def _station(root: Path, station: str) -> _Station:
    return _STORES.setdefault(root, {}).setdefault(station, _Station())


def _add_ticket(root: Path, station: str, ticket: _Ticket, epic: int, entry: int) -> str:
    """Add ``ticket`` as entry ``<epic>.<entry>`` of ``station`` (the next free number when that one holds another
    ticket), rebuild the store and return the plan's repo-relative path (``""`` for a ticket with no plan)."""
    tickets = _station(root, station).tickets
    while (epic, entry) in tickets and tickets[(epic, entry)].title != ticket.title:
        entry += 1
    if ticket.text is not None:
        ticket = dataclasses.replace(ticket, text=ticket.text.replace("---\n", f"---\nticket: {entry}\n", 1))
    tickets[(epic, entry)] = ticket
    built = _build_store(root)
    plan = built.plans.get(f"{station}:{epic}.{entry}")
    return plan.relative_to(root).as_posix() if plan is not None else ""


def _baseline(root: Path, rels) -> None:
    """Stamp the flag-rule baseline with ``rels``, the plans ``_story_spec`` returned (their paths are the store's)."""
    _write(
        root,
        "docs/governance/flag-rule-baseline.json",
        json.dumps({"rule_date": "2026-09-28", "specs": sorted(rels)}),
    )


def _spec(root: Path, caps=(1,), *, station="atlas", slug=SLUG, prefix=PREFIX, status=None, mapped=True) -> None:
    """Capability lines ``<prefix>-CAP-<n>`` for ``caps`` in ``station``'s initiative ticket, ``prefix`` given to the Spec
    ``slug`` in the id map (unless ``mapped`` is false), and the ticket's ``status`` when given."""
    entry = _station(root, station)
    entry.caps.setdefault(prefix, []).extend(caps)
    if status is not None:
        entry.status = status
    if mapped:
        _PREFIXES.setdefault(root, {})[prefix] = (slug, station)
    _build_store(root)


def _entries(
    root: Path,
    *stories: tuple[int | tuple[int, ...], str | list[str] | None],
    station="atlas",
    prefix=PREFIX,
    statuses: tuple[str, ...] | None = None,
) -> None:
    """Entry ``1.<n>`` for each ``(capabilities it covers, its plan's surface or None)``: its ``covers`` the prefixed
    ids, its plan's status ``statuses[n-1]`` (``done`` by default: Story 51.1 joins landed stories only)."""
    for number, (caps, surface) in enumerate(stories, start=1):
        numbers = caps if isinstance(caps, tuple) else (caps,)
        status = statuses[number - 1] if statuses is not None else "done"
        frontmatter = {"surface": surface} if surface is not None else {}
        _add_ticket(
            root,
            station,
            _Ticket(
                title=f"story {number}",
                ledger_key=f"1-{number}-story-{number}",
                plan=kit.Plan(status=status, frontmatter=frontmatter),
                covers=tuple(_cap(n, prefix) for n in numbers),
            ),
            1,
            number,
        )


def _code(root: Path, rel: str, text: str = "", *, station="atlas") -> None:
    _write(root, f"src/shared/packages/pyforge-{station}/src/pyforge/{station}/{rel}", text)


def _story_spec(
    root: Path, name: str, frontmatter: str = "", *, station="atlas", type_="feature", status="backlog", body="body"
) -> str:
    """A plan whose whole text is a story spec's (frontmatter and body), numbered from its ``spec-<epic>-<n>-`` name."""
    text = f"---\ntitle: a story\ntype: {type_}\nstatus: {status}\n{frontmatter}---\n\n{body}\n"
    stem = Path(name).stem
    match = re.match(r"^spec-(\d+)-(\d+)-", stem)
    ledger_key = stem.removeprefix("spec-") if match else None
    epic, entry = (int(match.group(1)), int(match.group(2))) if match else (1, 1)
    return _add_ticket(root, station, _Ticket(title=stem, ledger_key=ledger_key, text=text), epic, entry)


def _run(root: Path, out: Path, capsys: pytest.CaptureFixture[str]) -> tuple[int, str, str]:
    rc = flag_inventory.main(["--root", str(root), "--out-dir", str(out)])
    captured = capsys.readouterr()
    return rc, captured.out, captured.err


def _report(root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str], station="atlas") -> str:
    out = tmp_path / "out"
    rc, _out, err = _run(root, out, capsys)
    assert rc == 0, err
    return (out / f"pyforge-{station}.md").read_text(encoding="utf-8")


def _row(report: str, cap: int, prefix: str = PREFIX) -> str:
    rows = [ln for ln in report.splitlines() if ln.startswith(f"| {_cap(cap, prefix)} |")]
    assert len(rows) == 1, f"expected one row for {_cap(cap, prefix)}, found {rows}"
    return rows[0]


def _header(report: str, label: str) -> int:
    match = re.search(rf"^- {re.escape(label)}: (\d+)$", report, re.MULTILINE)
    assert match, f"no `{label}` header line"
    return int(match.group(1))


def _warned_paths(report: str) -> set[str]:
    section = report.split("## Warned specs", 1)[1]
    return {
        cells[3]
        for line in section.splitlines()
        if line.startswith("| ") and (cells := [c.strip() for c in line.split("|")]) and cells[3].endswith(".md")
    }


def _warned_rows(report: str) -> list[tuple[str, str, str]]:
    """The warned table's (key, status, path) rows, in the order the report lists them."""
    section = report.split("## Warned specs", 1)[1]
    cells = [[c.strip() for c in line.split("|")] for line in section.splitlines() if line.startswith("| ")]
    return [(c[1], c[2], c[3]) for c in cells if c[3].endswith(".md")]


def _odd_backtick_cells(report: str) -> list[str]:
    """Every table cell whose code spans cannot close: an odd number of backticks (`\\|` is not a cell edge)."""
    return [
        cell
        for line in report.splitlines()
        if line.startswith("| ")
        for cell in re.split(r"(?<!\\)\|", line)
        if cell.count("`") % 2
    ]


# --- CLI CAP, no flag -----------------------------------------------------------------------


def test_a_cap_a_done_entry_covers_with_a_plan_surface_naming_a_verb_module_is_runtime(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 83.15: the capability is the ticket's requirement line, its story the entry whose `covers` names it,
    and its `Surface` that entry's plan's `surface` list."""
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, ["src/shared/packages/pyforge-atlas/src/pyforge/atlas/cli.py (the verb)"]))

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "CLI `cli.py` (frobnicate)" in row
    assert _header(report, "Runtime CAPs with no flag") == 1
    assert "Open Specs read: 1. CAP rows: 1 (runtime 1, module 0, planning 0, unresolved 0)." in report


@pytest.mark.parametrize("where", ["plan", "story", "description"])
def test_the_surface_is_the_plans_else_the_story_files_else_the_descriptions(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], where: str
):
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    plan = {"surface": ["cli.py"]} if where == "plan" else {}
    _add_ticket(
        root,
        "atlas",
        _Ticket(
            title="story 1",
            ledger_key="1-1-story-1",
            plan=kit.Plan(status="done", frontmatter=plan),
            covers=(_cap(1),),
            story={"surface": ["cli.py"]} if where == "story" else None,
            description="**Surface:** `cli.py`\n" if where == "description" else None,
        ),
        1,
        1,
    )

    assert "| runtime |" in _row(_report(root, tmp_path, capsys), 1)


def test_a_parent_line_naming_the_cap_does_not_join_it_only_covers_does(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 83.15: a story joins a capability through its entry's `covers`, never through its text."""
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", status="done", body=f"Parent: {_cap(1)}\nSurface: `cli.py`\n")

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| unresolved |" in row
    assert "no entry's `covers` names this CAP" in row


# --- Story 51.1: only a landed story joins, and the best-classified landed Surface wins ---------------


def test_a_later_chore_citing_the_cap_with_a_planning_surface_does_not_hide_the_landed_code(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Steward Story 111.1's shape: a range restored by text, its Surface a document. Last-wins hid 12 rows."""
    root = _fixture(tmp_path)
    _spec(root, caps=(1, 2))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"), ((1, 2), f"`{_initiative('atlas')}/initiative-pyforge-atlas.md`"))

    report = _report(root, tmp_path, capsys)

    assert "| runtime |" in _row(report, 1)
    assert "| planning |" in _row(report, 2)
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_the_best_classified_landed_surface_wins_whatever_its_order(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _code(root, "helper.py", "x = 1\n")
    _entries(root, (1, "`helper.py`"), (1, None), (1, "`cli.py`"))

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "`cli.py`" in row


def test_a_story_that_has_not_landed_does_not_join_its_cap(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Steward Story 44.9's shape: a blocked story's Surface named cli.py, so an unbuilt capability read runtime."""
    root = _fixture(tmp_path)
    _spec(root, caps=(1, 2))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"), (2, "`cli.py`"), statuses=("blocked", "done"))

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| unresolved |" in row
    assert "no landed story cites this CAP (1 citing story not done)" in row
    assert "| runtime |" in _row(report, 2)
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_a_cap_covered_only_by_entries_short_of_done_is_unresolved_naming_how_many(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"), (1, "`cli.py`"), statuses=("in-review", "backlog"))

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| unresolved |" in row
    assert "no landed story cites this CAP (2 citing stories not done)" in row


def test_an_entry_with_no_plan_has_not_landed(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Doctor Story 83.6: a story's status is its entry's (its plan's, else its story file's); an entry with neither
    reads `planned`, so its capability is unresolved."""
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _add_ticket(
        root,
        "atlas",
        _Ticket(title="story 1", ledger_key="1-1-story-1", covers=(_cap(1),), description="**Surface:** `cli.py`\n"),
        1,
        1,
    )

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| unresolved |" in row
    assert "no landed story cites this CAP (1 citing story not done)" in row


@pytest.mark.parametrize("status", ["built", "in-review", "backlog"])
def test_only_a_done_ticket_has_landed(tmp_path: Path, capsys: pytest.CaptureFixture[str], status: str):
    """`built` is finished by its build, not merged (ruling (aw): its own count, never `done`), so its CAP has not
    reached main."""
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"), statuses=(status,))

    assert "| unresolved |" in _row(_report(root, tmp_path, capsys), 1)


def test_a_store_that_cannot_be_read_exits_2_naming_it(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    shutil.rmtree(root / "_bmad-output/program-pyforge/tickets")

    rc, _out, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "planning store cannot be read" in err
    assert not (tmp_path / "out").exists()


def test_the_open_specs_are_the_prefixes_of_the_tickets_capability_lines_under_their_id_map_slugs(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 83.15: a companion of the ticket is not read; each prefix of a capability line is an open
    Spec, named by the id map's slug (else by the prefix), with the ticket's status; a requirement line of another
    kind is no capability."""
    root = _fixture(tmp_path)
    _spec(root, caps=(2, 1))
    _spec(root, caps=(1,), slug="beta", prefix="BETA")
    _spec(root, caps=(3,), prefix="ZETA", mapped=False)
    _station(root, "atlas").lines.append("- ATLAS-REQ-1: a requirement")
    _build_store(root)
    _write(
        root,
        f"{_initiative('atlas')}/gamma/capabilities.md",
        "---\nstatus: ready\n---\n\n## Capabilities\n\n- **CAP-9 - x.**\n",
    )

    report = _report(root, tmp_path, capsys)

    headings = [line for line in report.splitlines() if line.startswith("### ")]
    assert headings == ["### ZETA (in-progress)", "### alpha (in-progress)", "### beta (in-progress)"]
    assert [line.split(" |")[0] for line in report.splitlines() if "-CAP-" in line and line.startswith("| ")] == [
        "| ZETA-CAP-3",
        "| ALPHA-CAP-1",
        "| ALPHA-CAP-2",
        "| BETA-CAP-1",
    ]
    assert "Open Specs read: 3." in report
    assert "gamma" not in report
    assert "CAP-9" not in report
    assert "REQ" not in report


# --- Story 51.1: an exempt retrofit story covers the flag platform's own capability -------------------


def test_a_retrofit_story_exempt_under_the_cover_value_reads_as_the_caps_cover_and_is_not_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"))
    _story_spec(
        root,
        "spec-2-1-the-flag-platform.md",
        "flag-exempt: flag-infra\n",
        status="done",
        body=f"Parent: {_cap(1)} (the flag platform itself).\n",
    )

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "| exempt: flag-infra (2-1-the-flag-platform) |" in row
    assert _header(report, "Runtime CAPs with no flag") == 0


def test_a_cover_value_story_that_cites_the_cap_only_in_prose_covers_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Review finding 1: a cover is the CAP's own retrofit story, read from its Parent: line, never a prose citation."""
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"))
    _story_spec(
        root,
        "spec-2-1-mentions.md",
        "flag-exempt: flag-infra\n",
        status="done",
        body=f"This story reads {_cap(1)} in passing.\n",
    )

    report = _report(root, tmp_path, capsys)

    assert _row(report, 1).endswith("| none |")
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_a_flag_story_for_another_prefix_never_gates_this_prefixs_cap(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Review finding 5, on prefixed ids: a story for BETA-CAP-1 gates beta's capability only."""
    root = _fixture(tmp_path, tree_keys=(KEY,))
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"))
    _story_spec(
        root,
        "spec-2-1-beta.md",
        FLAG_BLOCK.format(key=KEY),
        status="done",
        body="Problem: BETA-CAP-1 is listed in `docs/governance/flag-inventory/alpha.md` with no flag.\n",
    )

    report = _report(root, tmp_path, capsys)

    assert _row(report, 1).endswith("| none |")


def test_a_flag_story_citing_a_range_or_a_slash_group_gates_each_cap(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=(KEY,))
    _spec(root, caps=(1, 2, 3, 4, 5))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, ((1, 2, 3, 4, 5), "`cli.py`"))
    _story_spec(root, "spec-2-1-range.md", FLAG_BLOCK.format(key=KEY), body=f"Living: {_cap(1)}..3 and {_cap(4)}/5.")

    report = _report(root, tmp_path, capsys)

    assert [_row(report, n).endswith(f"| `{KEY}` |") for n in range(1, 6)] == [True] * 5


def test_an_exempt_story_under_any_other_value_covers_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"))
    _story_spec(root, "spec-2-1-docs.md", "flag-exempt: docs-only\n", status="done", body=f"Parent: {_cap(1)}.\n")

    report = _report(root, tmp_path, capsys)

    assert _row(report, 1).endswith("| none |")
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_a_gating_key_in_the_tree_is_named_before_an_exempt_cover(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path, tree_keys=(KEY,))
    _spec(root)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _entries(root, (1, "`cli.py`"))
    _story_spec(root, "spec-2-1-flagged.md", FLAG_BLOCK.format(key=KEY), status="done", body=f"Parent: {_cap(1)}.\n")
    _story_spec(root, "spec-2-2-exempt.md", "flag-exempt: flag-infra\n", status="done", body=f"Parent: {_cap(1)}.\n")

    report = _report(root, tmp_path, capsys)

    assert _row(report, 1).endswith(f"| `{KEY}` |")


def test_a_roster_cover_list_that_is_not_a_list_of_values_exits_2(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    path = root / "docs/governance/guild-roster.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["flag_retrofit_cover_exemptions"] = "flag-infra"
    path.write_text(json.dumps(data), encoding="utf-8")
    _spec(root)

    rc, _out, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "flag_retrofit_cover_exemptions" in err


def test_a_cli_cap_whose_story_names_a_verb_module_and_no_flag_is_listed_with_its_verb_and_none(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\nsub.add_parser("defrobnicate")\n')

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "CLI `cli.py` (defrobnicate, frobnicate)" in row
    assert row.endswith("| none |")
    assert _header(report, "Runtime CAPs with no flag") == 1


# --- flagged CAP ----------------------------------------------------------------------------


def test_the_same_cap_with_its_key_in_the_tree_lists_the_key(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(1)}.")

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert f"`{KEY}`" in row
    assert "none" not in row
    assert _header(report, "Runtime CAPs with no flag") == 0


def test_a_v7_storys_key_gates_its_cap_from_the_story_file_a_result_file_stands_beside(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 89.2: a build of BMAD v7.3.0 writes a result file with no key, and the Story file keeps it."""
    root = _fixture(tmp_path, tree_keys=[KEY])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    block = {
        "key": KEY,
        "provider": "openfeature-file",
        "default": "on",
        "scope": "global",
        "fallback": "the behaviour with the flag off",
        "cleanup": "90 days after ON",
    }
    story_file = {"covers": [_cap(1)], "flag": block}  # `tickets.py pull` copies the entry's `covers`
    flagged = _Ticket(title="flagged", ledger_key=None, covers=(_cap(1),), story=story_file)
    _add_ticket(root, "atlas", flagged, 1, 2)
    [story] = root.glob("_bmad-output/**/story-flagged.md")
    story.with_name("story-flagged-result.md").write_text(
        "---\ntitle: flagged\nticket: 2\nstatus: in-review\n---\n", encoding="utf-8"
    )

    report = _report(root, tmp_path, capsys)

    assert f"`{KEY}`" in _row(report, 1)
    assert _header(report, "Runtime CAPs with no flag") == 0


def test_a_key_the_tree_lacks_reads_none_naming_the_key_and_still_counts_as_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(1)}.")

    report = _report(root, tmp_path, capsys)

    assert f"| none (key {KEY} not in tree) |" in _row(report, 1)
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_a_retired_key_reads_none_naming_the_retiring_story_never_the_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """herald Story 42.3: a story spec that retires a key (`retires-flag:`) names the retirement; the
    historical flag block stays, and the report never prints the key once it has left the tree."""
    root = _fixture(tmp_path, tree_keys=[])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(1)}.")
    _story_spec(root, "spec-1-2-retire-it.md", f"flag-exempt: flag-infrastructure\nretires-flag: {KEY}\n")

    report = _report(root, tmp_path, capsys)

    assert "| none (retiring story 1-2-retire-it) |" in _row(report, 1)
    assert KEY not in report


def test_another_stations_retirement_leaves_the_key_reading_not_in_tree(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """doctor Story 34.7: only the key's owning station retires it (atlas, by `pyforge.atlas.`); a herald story's
    `retires-flag:` is not a retirement, so the report keeps naming the missing key."""
    root = _fixture(tmp_path, tree_keys=[])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(1)}.")
    _story_spec(
        root, "spec-1-2-retire-it.md", f"flag-exempt: flag-infrastructure\nretires-flag: {KEY}\n", station="herald"
    )

    report = _report(root, tmp_path, capsys)

    assert f"| none (key {KEY} not in tree) |" in _row(report, 1)
    assert "retired by" not in report


def test_flag_cell_keeps_naming_an_unretired_missing_key_beside_a_retired_one() -> None:
    retired = {"pyforge.test.gone": "_bmad-output/program-pyforge/tickets/x/spec-9-9-retire.md"}
    cell = flag_inventory.flag_cell(["pyforge.test.gone", "pyforge.test.typo"], {}, retired)
    assert cell == "none (key pyforge.test.typo not in tree; retiring story 9-9-retire)"
    assert flag_inventory.flag_cell(["pyforge.test.gone"], {"pyforge.test.gone": {}}, retired) == "`pyforge.test.gone`"


def test_a_flag_block_that_cites_another_cap_or_another_station_gates_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, stations=("atlas", "warden"), tree_keys=[KEY])
    _spec(root, caps=(1, 2))
    _entries(root, (1, "`cli.py`"), (2, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(2)}.")
    _story_spec(root, "spec-1-2-elsewhere.md", FLAG_BLOCK.format(key=KEY), station="warden", body=f"{_cap(1)}.")

    report = _report(root, tmp_path, capsys)

    assert _row(report, 1).endswith("| none |")
    assert f"`{KEY}`" in _row(report, 2)


def test_a_cap_with_two_citing_flags_one_in_the_tree_and_one_not_lists_the_present_key_and_is_not_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    absent_key = "pyforge.atlas.beta_feature"
    root = _fixture(tmp_path, tree_keys=[KEY])
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _story_spec(root, "spec-1-1-alpha.md", FLAG_BLOCK.format(key=KEY), body=f"Living CAP: {_cap(1)}.")
    _story_spec(root, "spec-1-2-beta.md", FLAG_BLOCK.format(key=absent_key), body=f"Living CAP: {_cap(1)}.")

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert row.endswith(f"| `{KEY}` |")
    assert "none" not in row
    assert absent_key not in row
    assert _header(report, "Runtime CAPs with no flag") == 0


# --- planning-only CAP ----------------------------------------------------------------------


def test_a_cap_whose_surface_is_only_a_planning_document_is_listed_not_reachable_and_never_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`docs/how-to/some-guide.md`, `_bmad-output/x/plan.yaml`"))

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| planning |" in row
    assert "| n/a |" in row
    assert _header(report, "Runtime CAPs with no flag") == 0


def test_a_document_reference_with_a_line_suffix_is_still_a_document(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The fragment resolves against the initiative's folder (doctor Story 83.15), and what it resolves to is a
    document."""
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`companion.md:5`"))
    _write(root, f"{_initiative('atlas')}/companion.md", "x\n")

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| planning |" in row


# --- unresolvable CAP -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("stories", "why"),
    [
        (
            [(2, "`cli.py`")],
            "no entry's `covers` names this CAP",
        ),
        (
            [(1, None)],
            "no `Surface:` line",
        ),
        (
            [(1, "`does_not_exist.py`")],
            "no `Surface:` code path exists: `does_not_exist.py`",
        ),
    ],
    ids=["no-citing-story", "no-surface-line", "no-fragment-resolves"],
)
def test_an_unresolvable_cap_is_its_own_unresolved_row_never_unflagged_and_never_dropped(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], stories, why
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, *stories)
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| unresolved |" in row
    assert why in row
    assert _header(report, "Runtime CAPs with no flag") == 0


def test_a_station_whose_entries_cover_nothing_lists_every_cap_unresolved(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, caps=(1, 2))

    report = _report(root, tmp_path, capsys)

    assert "| unresolved | no entry's `covers` names this CAP |" in _row(report, 1)
    assert "| unresolved |" in _row(report, 2)


# --- module: code that is no named entry point ----------------------------------------------


def test_a_cap_that_resolves_to_code_with_no_entry_point_is_module_and_not_counted_as_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`store.py`, `scripts/helper.py`"))
    _code(root, "store.py", "X = 1\n")
    _write(root, "scripts/helper.py", "Y = 2\n")

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| module |" in row
    assert "`scripts/helper.py`" in row
    assert _header(report, "Runtime CAPs with no flag") == 0


# --- an entry point beside other fragments: runtime wins the precedence ---------------------


def test_a_surface_of_an_entry_point_and_a_non_entry_file_is_runtime_and_counted_as_unflagged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`, `store.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _code(root, "store.py", "X = 1\n")

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "CLI `cli.py` (frobnicate)" in row
    assert row.endswith("| none |")
    assert _header(report, "Runtime CAPs with no flag") == 1


def test_a_surface_of_an_entry_point_and_a_nonexistent_path_is_runtime_not_unresolved(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`, `missing.py`"))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| runtime |" in row
    assert "unresolved" not in row
    assert "CLI `cli.py` (frobnicate)" in row
    assert row.endswith("| none |")
    assert _header(report, "Runtime CAPs with no flag") == 1


# --- how a runtime CAP is reached -----------------------------------------------------------


@pytest.mark.parametrize(
    ("surface", "files", "expected"),
    [
        ("`__main__.py`", {"__main__.py": 'p.add_subparsers().add_parser("run")\n'}, "CLI `__main__.py` (run)"),
        (
            "`cli/`",
            {"cli/a.py": 'p.add_parser("one")\n', "cli/b.py": 'p.add_parser("two")\n'},
            "CLI `cli/` (one, two)",
        ),
        ("`cli/quiet.py`", {"cli/quiet.py": "X = 1\n"}, "CLI `cli/quiet.py`"),
        (
            "`mcp/tools.py`",
            {"mcp/tools.py": 'TOOL_SPECS = {"run_a": {}, "run_b": {}}\n'},
            "MCP `mcp/tools.py` (run_a, run_b)",
        ),
        (
            "`mcp/server.py`",
            {"mcp/server.py": "def build(mcp):\n    @mcp.tool()\n    def ping():\n        pass\n"},
            "MCP `mcp/server.py` (ping)",
        ),
        (
            "`dashboard/urls.py`",
            {"dashboard/urls.py": 'urlpatterns = [path("items/", v), path("", w), re_path("^ws/$", c)]\n'},
            "REST `dashboard/urls.py` ((root), ^ws/$, items/)",
        ),
        ("`station_api.py`", {"station_api.py": "X = 1\n"}, "REST `station_api.py`"),
        ("`dashboard/views.py`", {"dashboard/views.py": "X = 1\n"}, "portal `dashboard/views.py`"),
    ],
    ids=["main", "cli-dir", "cli-no-verbs", "mcp-specs", "mcp-decorator", "rest-routes", "station-api", "portal"],
)
def test_a_cap_whose_surface_is_an_entry_point_is_runtime_and_names_what_reaches_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], surface, files, expected
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, surface))
    for rel, text in files.items():
        _code(root, rel, text)

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| runtime |" in row
    assert expected in row


def test_a_top_level_routing_module_and_an_ordinary_module_named_api_are_not_entry_points(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`routing.py`, `api_client.py`"))
    _code(root, "routing.py", 'path("looks/like/a/route")\n')
    _code(root, "api_client.py", "X = 1\n")

    assert "| module |" in _row(_report(root, tmp_path, capsys), 1)


def test_names_past_six_collapse_to_a_count(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", "".join(f'sub.add_parser("verb{n}")\n' for n in range(1, 9)))

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "(verb1, verb2, verb3, verb4, verb5, verb6, (+2 more))" in row


def test_a_module_that_cannot_be_parsed_is_named_by_its_path(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli.py`"))
    _code(root, "cli.py", "def broken(:\n")

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "| runtime |" in row
    assert "CLI `cli.py` |" in row


def test_a_cell_never_carries_a_bare_pipe(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`dashboard/urls.py`"))
    _code(root, "dashboard/urls.py", 'path("a|b/", v)\n')

    row = _row(_report(root, tmp_path, capsys), 1)

    assert "a\\|b/" in row
    assert len(re.split(r"(?<!\\)\|", row)) == 6


def test_a_prose_fragment_with_a_stray_backtick_never_leaves_a_code_span_open(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    # The join splits a `Surface:` line on top-level commas only, so prose with a lone backtick comes back as a
    # "fragment"; wrapped in backticks as it is, the cell would carry an odd number of them.
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`gone.py`, prose about `helper"))

    report = _report(root, tmp_path, capsys)

    row = _row(report, 1)
    assert "| unresolved | no `Surface:` code path exists: " in row
    assert "`gone.py`" in row
    assert "helper" in row
    assert _odd_backtick_cells(report) == []


# --- which Specs are read -------------------------------------------------------------------


def test_only_open_specs_are_inventoried_and_the_ended_statuses_are_read_from_the_roster(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The folded Specs keep no status of their own: a Spec's status is its initiative ticket's (doctor Story 83.15)."""
    root = _fixture(tmp_path, stations=("atlas", "warden", "mason"), ended=("archived", "shipped"))
    _spec(root, status="ready")
    _spec(root, station="warden", slug="omega", prefix="OMEGA", status="shipped")
    _spec(root, station="mason", slug="absorbed", prefix="ABS", status="absorbed")  # not ended under this roster
    out = tmp_path / "out"

    assert _run(root, out, capsys)[0] == 0

    assert f"### {SLUG} (ready)" in (out / "pyforge-atlas.md").read_text(encoding="utf-8")
    warden = (out / "pyforge-warden.md").read_text(encoding="utf-8")
    assert "_No open Spec._" in warden
    assert "OMEGA" not in warden
    assert "### absorbed (absorbed)" in (out / "pyforge-mason.md").read_text(encoding="utf-8")


def test_a_ticket_with_no_capability_line_has_no_open_spec(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _station(root, "atlas").lines.append("- ATLAS-REQ-1: a requirement, not a capability")
    _build_store(root)

    report = _report(root, tmp_path, capsys)

    assert "Open Specs read: 0." in report
    assert "_No open Spec._" in report


def test_every_roster_station_gets_a_report_even_with_no_project_folder(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, stations=("atlas", "warden", "mason"))
    _spec(root)
    out = tmp_path / "out"

    rc, stdout, _ = _run(root, out, capsys)

    assert rc == 0
    assert "wrote 3 report(s)" in stdout
    assert sorted(p.name for p in out.iterdir()) == ["pyforge-atlas.md", "pyforge-mason.md", "pyforge-warden.md"]
    assert "_No open Spec._" in (out / "pyforge-mason.md").read_text(encoding="utf-8")


def test_a_roster_station_the_store_holds_no_initiative_for_has_no_open_spec(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 83.15 review: a station of the roster whose initiative the store does not hold is read as no open
    Spec, never as an unreadable store."""
    root = _fixture(tmp_path)
    _spec(root)
    roster = root / "docs/governance/guild-roster.json"
    data = json.loads(roster.read_text(encoding="utf-8"))
    data["stations"] = ["atlas", "warden"]
    roster.write_text(json.dumps(data), encoding="utf-8")
    assert not (root / _initiative("warden")).exists()
    out = tmp_path / "out"

    rc, _stdout, err = _run(root, out, capsys)

    assert rc == 0, err
    warden = (out / "pyforge-warden.md").read_text(encoding="utf-8")
    assert "Open Specs read: 0." in warden
    assert "_No open Spec._" in warden
    assert "Open Specs read: 1." in (out / "pyforge-atlas.md").read_text(encoding="utf-8")


def test_the_rows_of_a_spec_read_in_number_order(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Doctor Story 83.15 review: rows sort by the capability's number, so CAP-10 follows CAP-9 (a text sort puts it
    before CAP-2)."""
    root = _fixture(tmp_path)
    _spec(root, caps=(10, 2, 9))

    report = _report(root, tmp_path, capsys)

    rows = [line.split(" |")[0] for line in report.splitlines() if line.startswith(f"| {PREFIX}-CAP-")]
    assert rows == [f"| {_cap(2)}", f"| {_cap(9)}", f"| {_cap(10)}"]


# --- the warned list ------------------------------------------------------------------------


def test_a_pre_rule_feature_spec_with_neither_block_nor_exemption_is_in_its_stations_warned_list(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, stations=("atlas", "warden"))
    rel = _story_spec(root, "spec-3-2-old-feature.md", status="in-review")
    _baseline(root, [rel])
    out = tmp_path / "out"

    rc, _stdout, _err = _run(root, out, capsys)
    atlas = (out / "pyforge-atlas.md").read_text(encoding="utf-8")
    warden = (out / "pyforge-warden.md").read_text(encoding="utf-8")

    assert rc == 0
    assert _header(atlas, "Warned specs") == 1
    assert f"| 3-2-old-feature | in-review | {rel} |" in atlas
    assert _header(warden, "Warned specs") == 0
    assert "_None._" in warden


def test_a_warned_storys_status_is_read_from_the_result_file_beside_its_story_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 89.2: a Story file carries no status; the result file a build of BMAD v7.3.0 writes does."""
    root = _fixture(tmp_path)
    title = "old feature"
    ticket = _Ticket(title=title, ledger_key="3-2-old-feature", story={"build_type": "feature"})
    _add_ticket(root, "atlas", ticket, 3, 2)
    [story] = root.glob("_bmad-output/**/story-old-feature.md")
    story.with_name("story-old-feature-result.md").write_text(
        f"---\ntitle: {title}\nticket: 2\nstatus: in-review\n---\n", encoding="utf-8"
    )
    rel = story.relative_to(root).as_posix()
    _baseline(root, [rel])

    assert _warned_rows(_report(root, tmp_path, capsys)) == [("3-2-old-feature", "in-review", rel)]


def test_only_the_specs_the_gate_warns_on_are_warned(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    names = {
        "warned": "spec-1-1-warned.md",
        "fix": "spec-1-2-fix.md",
        "exempt": "spec-1-3-exempt.md",
        "flagged": "spec-1-4-flagged.md",
        "post": "spec-1-5-post-rule.md",
    }
    root = _fixture(tmp_path)
    rels = {
        "warned": _story_spec(root, names["warned"]),
        "fix": _story_spec(root, names["fix"], type_="fix"),
        "exempt": _story_spec(root, names["exempt"], "flag-exempt: docs-only\n"),
        "flagged": _story_spec(root, names["flagged"], FLAG_BLOCK.format(key=KEY)),
    }
    _story_spec(root, names["post"])  # post-rule: a gate FAIL, not a warning
    _baseline(root, rels.values())

    report = _report(root, tmp_path, capsys)

    assert _warned_paths(report) == {rels["warned"]}


def test_the_warned_list_of_a_station_holds_the_same_paths_as_the_gates_warn_list_for_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    pre = [(s, f"spec-{n}-1-story-{n}.md") for s in ("atlas", "warden") for n in range(1, 5)]
    root = _fixture(tmp_path, stations=("atlas", "warden"))
    _baseline(root, [_story_spec(root, name, station=station) for station, name in pre])
    _story_spec(root, "spec-9-1-new.md")  # post-rule -> FAIL, never a warning
    out = tmp_path / "out"

    _run(root, out, capsys)
    rc = flag_gate_check.main(["--root", str(root), "--json"])
    gate = json.loads(capsys.readouterr().out)

    assert rc == 1  # the fixture has one red spec; the inventory must not care
    for station in ("atlas", "warden"):
        expected = {
            f["path"] for f in gate["findings"] if f["kind"] == "flag-pre-rule" and f["station"] == f"pyforge-{station}"
        }
        report = (out / f"pyforge-{station}.md").read_text(encoding="utf-8")
        assert len(expected) == 4
        assert _warned_paths(report) == expected
        assert _header(report, "Warned specs") == len(expected)


def test_the_warned_list_is_sorted_by_path_and_carries_each_specs_own_status(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    # `b` sorts before `p`, so by path the plan `story-spec-1-1-a-b-plan.md` precedes `story-spec-1-1-a-plan.md`; by
    # key (`1-1-a` is a prefix of `1-1-a-b`) and by status (`backlog` < `in-review`) the order is the reverse. Only a
    # path sort gives the asserted order.
    root = _fixture(tmp_path)
    short = _story_spec(root, "spec-1-1-a.md", status="backlog")
    long = _story_spec(root, "spec-1-1-a-b.md", status="in-review")
    _baseline(root, [short, long])

    rows = _warned_rows(_report(root, tmp_path, capsys))

    assert rows == [
        ("1-1-a-b", "in-review", long),
        ("1-1-a", "backlog", short),
    ]
    assert [path for _key, _status, path in rows] == sorted(path for _key, _status, path in rows)
    assert [key for key, _status, _path in rows] != sorted(key for key, _status, _path in rows)
    assert [status for _key, status, _path in rows] != sorted(status for _key, status, _path in rows)


# --- the header -----------------------------------------------------------------------------


def test_the_header_names_the_sha_it_read_or_unknown_outside_a_checkout(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)

    report = _report(root, tmp_path, capsys)

    assert "- Read at SHA: `unknown`" in report


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_in_a_git_checkout_the_header_names_head(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    env = ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
    for args in (["init", "-q"], ["add", "-A"], [*env, "commit", "-q", "-m", "fixture"]):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    head = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()

    report = _report(root, tmp_path, capsys)

    assert f"- Read at SHA: `{head}`" in report


# --- what git tracks (doctor Story 89.2) -------------------------------------------------------
# A Surface that names a folder is resolved on disk, where a checkout also holds caches and builds that git ignores. A
# report that lists them differs from the report of another checkout at the same commit.


def _checkout(root: Path) -> None:
    for args in (["init", "-q"], ["add", "-A"]):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_in_a_checkout_a_surface_folder_lists_what_git_tracks_and_not_what_it_ignores(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, caps=(1, 2, 3))
    _entries(root, (1, "`tools/*`"), (2, "`tools/**`"), (3, "`tools/.cache/`"))
    _write(root, "tools/kept.py")
    _write(root, "tools/deep/kept.py")
    _write(root, "tools/.cache/one.bin")
    _write(root, ".gitignore", ".cache/\n*.bin\n")
    everything = _report(root, tmp_path, capsys)
    assert "`tools/.cache`" in _row(everything, 1)  # no checkout: every path on disk counts

    _checkout(root)
    before = _report(root, tmp_path, capsys)
    for n in range(8):
        _write(root, f"tools/.cache/{n}/stray.bin")
        _write(root, f"tools/deep/stray-{n}.bin")

    assert _row(before, 1) == (
        f"| {_cap(1)} | module | code with no entry point: `tools/deep`, `tools/kept.py` | n/a |"
    )
    assert _row(before, 2) == (
        f"| {_cap(2)} | module | code with no entry point: "
        "`tools`, `tools/deep`, `tools/deep/kept.py`, `tools/kept.py` | n/a |"
    )
    assert _row(before, 3) == f"| {_cap(3)} | unresolved | no `Surface:` code path exists: `tools/.cache/` | n/a |"
    assert _report(root, tmp_path, capsys) == before


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_in_a_checkout_an_entry_folder_names_no_verb_of_a_file_git_ignores(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root)
    _entries(root, (1, "`cli/`"))
    _code(root, "cli/run.py", 'sub.add_parser("frobnicate")\n')
    _code(root, "cli/_built.py", 'sub.add_parser("stray")\n')
    _write(root, ".gitignore", "_built.py\n")
    _checkout(root)

    assert "CLI `cli/` (frobnicate) |" in _row(_report(root, tmp_path, capsys), 1)


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_in_a_checkout_a_path_below_a_link_counts_when_git_tracks_the_link_and_the_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The skills under `.claude/skills/` are links to the folders of `.agents/skills/`; git lists the link alone."""
    root = _fixture(tmp_path)
    _spec(root, caps=(1, 2, 3))
    _entries(root, (1, "`links/skill/v1/run.py`"), (2, "`links/skill/v1/run.bin`"), (3, "`links/stray/v1/run.py`"))
    _write(root, "real/skill/v1/run.py")
    _write(root, "real/skill/v1/run.bin")
    (root / "links").mkdir()
    for name in ("skill", "stray"):
        (root / "links" / name).symlink_to("../real/skill")
    _write(root, ".gitignore", "*.bin\nlinks/stray\n")
    _checkout(root)

    report = _report(root, tmp_path, capsys)

    assert "| module | code with no entry point: `links/skill/v1/run.py` |" in _row(report, 1)
    assert "| unresolved |" in _row(report, 2)
    assert "| unresolved |" in _row(report, 3)


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_a_listing_that_fails_for_the_surfaces_alone_exits_2_and_writes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)
    _checkout(root)
    real = flag_gate_check.subprocess.run

    def run(cmd, **kwargs):
        if cmd[3:] == ["ls-files", "-z", "--", "."]:
            return subprocess.CompletedProcess(cmd, 128, b"", b"fatal: index file corrupt")
        return real(cmd, **kwargs)

    monkeypatch.setattr(flag_gate_check.subprocess, "run", run)

    rc, _stdout, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "index file corrupt" in err
    assert not (tmp_path / "out").exists()


# --- rerun ----------------------------------------------------------------------------------


def test_a_second_run_on_the_same_tree_is_byte_identical(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _spec(root, caps=(1, 2, 3))
    _entries(root, (1, "`cli.py`"), (2, "`docs/x.md`"), (3, None))
    _code(root, "cli.py", 'sub.add_parser("frobnicate")\n')
    _baseline(root, [_story_spec(root, "spec-1-1-old.md")])
    first, second = tmp_path / "first", tmp_path / "second"

    assert _run(root, first, capsys)[0] == 0
    assert _run(root, second, capsys)[0] == 0

    names = sorted(p.name for p in first.iterdir())
    assert names == sorted(p.name for p in second.iterdir()) == ["pyforge-atlas.md"]
    for name in names:
        assert (first / name).read_bytes() == (second / name).read_bytes()


def test_a_rerun_over_existing_reports_replaces_them_in_place(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = _fixture(tmp_path)
    _spec(root)
    out = tmp_path / "out"
    out.mkdir()
    (out / "pyforge-atlas.md").write_text("stale\n", encoding="utf-8")

    assert _run(root, out, capsys)[0] == 0

    assert (out / "pyforge-atlas.md").read_text(encoding="utf-8").startswith("# Flag inventory: pyforge-atlas\n")


def test_a_write_failure_part_way_leaves_every_existing_report_byte_identical_and_no_temporary_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    stations = ("atlas", "mason", "warden")
    root = _fixture(tmp_path, stations=stations)
    _spec(root)
    out = tmp_path / "out"
    out.mkdir()
    stale = {f"pyforge-{s}.md": f"stale {s}\n".encode() for s in stations if s != "warden"}
    for name, data in stale.items():
        (out / name).write_bytes(data)
    # The LAST target is a directory: a writer that replaces the reports one by one has already replaced the
    # other two by the time it reaches this one.
    (out / "pyforge-warden.md").mkdir()

    rc, stdout, err = _run(root, out, capsys)

    assert rc == 2
    assert "cannot write the reports" in err
    assert "pyforge-warden.md" in err
    assert "not a regular file" in err
    assert "wrote" not in stdout
    assert {name: (out / name).read_bytes() for name in stale} == stale
    assert sorted(p.name for p in out.iterdir()) == sorted([*stale, "pyforge-warden.md"])  # dot-files included


# --- unreadable input: exit 2, the input named, nothing written ------------------------------


def _break(root: Path, which: str, how: str) -> None:
    path = {
        "roster": root / "docs/governance/guild-roster.json",
        "baseline": root / "docs/governance/flag-rule-baseline.json",
        "tree": root / "src/platform/config/flags.json",
    }[which]
    if how == "missing":
        path.unlink()
    elif how == "not-json":
        path.write_text("{ not json", encoding="utf-8")
    elif how == "wrong-shape":
        path.write_text(json.dumps({"unrelated": True}), encoding="utf-8")
    else:  # pragma: no cover
        raise AssertionError(how)


@pytest.mark.parametrize("which", ["roster", "baseline", "tree"])
@pytest.mark.parametrize("how", ["missing", "not-json", "wrong-shape"])
def test_an_unreadable_roster_baseline_or_tree_exits_2_names_the_input_and_writes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], which: str, how: str
):
    root = _fixture(tmp_path)
    _spec(root)
    _break(root, which, how)
    name = {"roster": "guild-roster.json", "baseline": "flag-rule-baseline.json", "tree": "flags.json"}[which]
    out = tmp_path / "out"

    rc, stdout, err = _run(root, out, capsys)

    assert rc == 2
    assert name in err
    assert "unknown" in err
    assert "wrote" not in stdout
    assert not out.exists()


def test_a_roster_without_stations_or_ended_statuses_exits_2_naming_the_roster(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    roster = root / "docs/governance/guild-roster.json"
    for missing in ("stations", "spec_statuses_ended_acts"):
        data = json.loads(roster.read_text(encoding="utf-8"))
        del data[missing]
        roster.write_text(json.dumps(data), encoding="utf-8")
        out = tmp_path / f"out-{missing}"

        rc, _stdout, err = _run(root, out, capsys)

        assert rc == 2
        assert "guild-roster.json" in err
        assert missing in err
        assert not out.exists()
        _fixture(tmp_path)


@pytest.mark.parametrize("how", ["not-utf-8", "a-folder"])
def test_an_unreadable_initiative_ticket_exits_2_names_it_and_writes_no_partial_report(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], how: str
):
    root = _fixture(tmp_path, stations=("atlas", "warden"))
    _spec(root)
    _spec(root, station="warden", slug="omega", prefix="OMEGA")
    _entries(root, (1, "`cli.py`"), station="warden", prefix="OMEGA")
    ticket = root / _initiative("atlas") / "initiative-pyforge-atlas.md"
    if how == "not-utf-8":
        ticket.write_bytes(b"\xff\xfe not utf-8 \x80")
    else:
        ticket.unlink()
        ticket.mkdir()
    out = tmp_path / "out"

    rc, stdout, err = _run(root, out, capsys)

    assert rc == 2
    assert "cannot read the planning store" in err
    assert "initiative-pyforge-atlas" in err
    assert "wrote" not in stdout
    assert not out.exists()  # warden's report was buildable and still was not written


def test_a_root_that_does_not_exist_exits_2(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    rc, _stdout, err = _run(tmp_path / "nowhere", tmp_path / "out", capsys)

    assert rc == 2
    assert "unknown" in err
    assert not (tmp_path / "out").exists()


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_a_git_checkout_whose_tracked_files_cannot_be_listed_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    (root / ".git").mkdir()  # not a repository: `git ls-files` fails

    rc, _stdout, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "git ls-files" in err
    assert not (tmp_path / "out").exists()


def test_a_crash_is_unknown_exit_2_never_a_partial_report(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)

    def boom(_root: Path) -> dict[str, str]:
        raise RuntimeError("boom")

    monkeypatch.setattr(flag_inventory, "build_reports", boom)

    rc, _stdout, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "crashed" in err
    assert not (tmp_path / "out").exists()


# --- Doctor's join: the one station-side import ----------------------------------------------


def test_the_seam_finds_all_eight_names_of_doctors_join():
    join = flag_inventory._load_join()

    expected = {name for names in flag_inventory.JOIN_NAMES.values() for name in names}
    assert len(expected) == 8
    assert set(vars(join)) == expected
    assert all(callable(getattr(join, name)) for name in expected)
    assert {module for module in flag_inventory.JOIN_NAMES} == {"pyforge.doctor.sources.capability_effect"}


def test_an_import_error_in_the_join_is_exit_2_naming_the_join(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)
    _spec(root)

    def gone() -> flag_inventory.Join:
        raise ImportError("no module named pyforge.doctor")

    monkeypatch.setattr(flag_inventory, "_import_join", gone)

    rc, _stdout, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "pyforge.doctor.sources.capability_effect" in err
    assert not (tmp_path / "out").exists()


def test_a_renamed_join_name_is_exit_2_not_a_traceback(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)
    _spec(root)
    renamed = {
        module: {**names, "initiative_capabilities": "_initiative_capabilities_renamed"}
        for module, names in flag_inventory.JOIN_NAMES.items()
    }
    monkeypatch.setattr(flag_inventory, "JOIN_NAMES", renamed)

    rc, _stdout, err = _run(root, tmp_path / "out", capsys)

    assert rc == 2
    assert "_initiative_capabilities_renamed" in err


def test_the_join_loads_from_this_checkouts_source_tree_in_an_interpreter_that_has_no_doctor_installed():
    import yaml

    # `-S`: no site-packages processing, so an editable install of pyforge-doctor is invisible. Only PyYAML's
    # directory is added back (the scripts need it).
    script = (
        "import sys\n"
        f"sys.path.append({str(Path(yaml.__file__).resolve().parent.parent)!r})\n"
        f"sys.path.insert(0, {str(_SCRIPTS_DIR)!r})\n"
        "import flag_inventory\n"
        "join = flag_inventory._load_join()\n"
        "print(type(join).__name__, len(vars(join)))\n"
    )
    proc = subprocess.run([sys.executable, "-S", "-c", script], capture_output=True, text=True, check=False)

    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.split() == ["Join", "8"]


def test_a_doctor_that_cannot_be_imported_at_all_is_a_named_unavailable_error_never_a_traceback():
    script = (
        "import sys, importlib.abc\n"
        "class Block(importlib.abc.MetaPathFinder):\n"
        "    def find_spec(self, name, path, target=None):\n"
        "        if name == 'pyforge.doctor' or name.startswith('pyforge.doctor.'):\n"
        "            raise ImportError('blocked')\n"
        "sys.meta_path.insert(0, Block())\n"
        f"sys.path.insert(0, {str(_SCRIPTS_DIR)!r})\n"
        "import flag_inventory\n"
        "try:\n"
        "    flag_inventory._load_join()\n"
        "except flag_inventory.JoinUnavailable as exc:\n"
        "    print('unavailable:', exc)\n"
    )
    proc = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, check=False)

    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.startswith("unavailable: cannot load Doctor's capability join")


# --- the live tree ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def live_run(tmp_path_factory: pytest.TempPathFactory) -> tuple[subprocess.CompletedProcess[str], Path]:
    """One CLI run over the live tree, and the directory it wrote the eight reports into.

    Steward Story 117.16 built the reports once for the tests that only read them; the CLI test still ran its own,
    since the run itself is its subject. Story 117.36: that test reads this run, the CLI process it always started,
    so the live tree is read once a module, not twice (7.7 s a run). The tests share an xdist group, so one worker
    runs it.
    """
    out = tmp_path_factory.mktemp("live-flag-inventory") / "out"
    proc = subprocess.run(
        [sys.executable, str(INVENTORY), "--out-dir", str(out)],
        capture_output=True,
        text=True,
        check=False,
        cwd=REPO_ROOT,
    )
    return proc, out


@pytest.mark.skipif(git is None, reason="git is not installed")
@pytest.mark.xdist_group("flag-inventory-live-reports")
def test_the_live_tree_builds_eight_reports_and_exits_0(live_run: tuple[subprocess.CompletedProcess[str], Path]):
    proc, out = live_run

    stations = json.loads((REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))["stations"]
    assert proc.returncode == 0, proc.stderr
    assert len(stations) == 8
    assert sorted(p.name for p in out.iterdir()) == sorted(f"pyforge-{s}.md" for s in stations)


@pytest.fixture(scope="module")
def live_reports(live_run: tuple[subprocess.CompletedProcess[str], Path]) -> Path:
    """The eight reports of the live tree, from the one CLI run (`live_run`)."""
    proc, out = live_run
    assert proc.returncode == 0, proc.stderr
    return out


@pytest.mark.skipif(git is None, reason="git is not installed")
@pytest.mark.xdist_group("flag-inventory-live-reports")
def test_the_live_reports_agree_with_the_gate_on_the_warned_specs_of_every_station(live_reports: Path):
    out = live_reports
    inputs = flag_gate_check.load_inputs(REPO_ROOT)
    _judged, findings = flag_gate_check.judge_tree(REPO_ROOT, inputs)

    for report_path in sorted(out.iterdir()):
        station = report_path.stem
        text = report_path.read_text(encoding="utf-8")
        expected = {f.path for f in findings if f.kind == flag_gate_check.K_PRE_RULE and f.station == station}
        assert _warned_paths(text) == expected, station
        assert _header(text, "Warned specs") == len(expected)
        assert text.startswith(f"# Flag inventory: {station}\n")
        assert re.search(r"^- Read at SHA: `[0-9a-f]{40}`$", text, re.MULTILINE)
        rows = [
            ln
            for ln in text.splitlines()
            if re.match(r"\| [A-Z][A-Z0-9]{0,5}-CAP-\d+ \| (runtime|module|planning|unresolved) \|", ln)
        ]
        unflagged = [r for r in rows if "| runtime |" in r and r.endswith("| none |")]
        assert _header(text, "Runtime CAPs with no flag") >= len(unflagged)


def test_the_checked_in_reports_exist_for_every_roster_station():
    stations = json.loads((REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))["stations"]

    for station in stations:
        report = REPO_ROOT / "docs/governance/flag-inventory" / f"pyforge-{station}.md"
        assert report.is_file(), f"{report} is missing: run `pixi run -e pyforge-guild flag-inventory`"
        text = report.read_text(encoding="utf-8")
        assert text.startswith(f"# Flag inventory: pyforge-{station}\n")
        _header(text, "Runtime CAPs with no flag")
        _header(text, "Warned specs")


@pytest.mark.skipif(git is None, reason="git is not installed")
@pytest.mark.xdist_group("flag-inventory-live-reports")
def test_no_table_cell_of_a_live_or_checked_in_report_has_an_odd_number_of_backticks(live_reports: Path):
    out = live_reports
    reports = sorted(out.glob("pyforge-*.md")) + sorted((REPO_ROOT / "docs/governance/flag-inventory").glob("*.md"))

    assert len(reports) == 16
    for report in reports:
        assert _odd_backtick_cells(report.read_text(encoding="utf-8")) == [], report


# --- a report, not a detector; outside every station -------------------------------------------


def test_the_inventory_is_not_a_detector_and_the_registry_reports_no_gap():
    found, gaps = detectors.discover()

    assert "flag_inventory" not in {d["name"] for d in found}
    assert not [g for g in gaps if "flag_inventory" in g]
    module = ast.parse(INVENTORY.read_text(encoding="utf-8"))
    assert not [
        node
        for node in module.body
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "DETECTOR" for t in node.targets)
    ]


def test_the_flag_inventory_task_is_registered_and_is_no_detectors_ci_row():
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = manifest["feature"]["guild-tasks"]["tasks"]

    assert tasks["flag-inventory"]["cmd"] == "python scripts/flag_inventory.py"
    assert "flag-inventory" not in tasks.get("detectors-ci", {}).get("depends-on", [])
    assert "flag_inventory" not in tasks.get("detectors-ci", {}).get("cmd", "")


def test_the_allowlist_carries_a_reason_tagged_line_for_the_script():
    lines = (_SCRIPTS_DIR / "spec_surface_allowlist.txt").read_text(encoding="utf-8").splitlines()

    line = next((ln for ln in lines if ln.startswith("scripts/flag_inventory.py")), None)
    assert line is not None
    assert "#" in line
    assert line.split("#", 1)[1].strip()


_ALLOWED_PYFORGE_MODULES = frozenset(flag_inventory.JOIN_NAMES)


def test_the_script_imports_no_pyforge_module_except_doctors_join_and_no_station_runtime_code():
    tree = ast.parse(INVENTORY.read_text(encoding="utf-8"))
    imported = {
        alias.name if isinstance(node, ast.Import) else (node.module or "")
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in (node.names if isinstance(node, ast.Import) else [node])
    }
    named = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and re.fullmatch(r"pyforge(\.\w+)+", node.value)
    }

    assert not {m for m in imported if m == "pyforge" or m.startswith("pyforge.")}
    assert named == _ALLOWED_PYFORGE_MODULES
    assert imported == {
        "__future__", "argparse", "ast", "collections.abc", "dataclasses", "flag_gate_check", "flag_rule",
        "importlib", "json", "os", "pathlib", "subprocess", "sys", "typing",
    }  # fmt: skip


def test_the_script_holds_no_copy_of_the_exemption_list_and_names_no_live_key():
    source = INVENTORY.read_text(encoding="utf-8")

    assert [v for v in flag_rule.load_exemptions() if v in source] == []
    roster = json.loads((REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))
    assert [v for v in roster["flag_retrofit_cover_exemptions"] if v in source] == []
    assert [k for k in flag_gate_check.load_tree(REPO_ROOT) if k in source] == []


def test_the_script_reuses_the_gates_classifier_and_never_reads_the_second_tree():
    source = INVENTORY.read_text(encoding="utf-8")

    assert "flag_gate_check.judge_one" in source
    assert "flag_gate_check.K_PRE_RULE" in source
    assert ".steward/flags.json" not in source
