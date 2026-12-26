"""``scripts/capability_id_map.py`` (STEWRD-CAP-201, STEWRD-REQ-86): the capability id map's one writer appends the row
of a capability that has none, and moves a capability's marker from ready to shipped once every Story that covers it
is done.

Every case but the prefix table's runs the repository's script on a kit-built store under ``tmp_path``: steward's and
warden's initiatives, an epic of each with one done Story, and a map that holds a row for each of their capabilities,
under the prefix table of the tracked map.
"""

from __future__ import annotations

import datetime
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.cutover_ledger_check import check as cutover_check

# The cases run a script of the repository and read the tracked map: they read outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
SCRIPT = REPO / "scripts" / "capability_id_map.py"
ID_MAP = "docs/foundry/capability-id-map.yaml"
MAP = REPO / ID_MAP

STEWARD = planning_store.initiative_dir(Path(), "steward").as_posix()
WARDEN = planning_store.initiative_dir(Path(), "warden").as_posix()
STEWARD_TICKET = f"{STEWARD}/{Path(STEWARD).name}.md"
WARDEN_TICKET = f"{WARDEN}/{Path(WARDEN).name}.md"


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


F = _load(SCRIPT, "capability_id_map_under_test")

#: Each capability of the fixture: its id, its Spec, its marker.
CAPABILITIES = (
    ("STEWRD-CAP-1", "pyforge-steward", "(shipped 2026-09-01)"),
    ("STEWRD-CAP-2", "pyforge-steward", "(shipped 2026-09-02)"),
    ("UNIFY-CAP-1", "pyforge-unifying-strategy", "(shipped 2026-09-03)"),
    ("PLTFRM-CAP-1", "pyforge-unifying-strategy", "(shipped 2026-09-03)"),
    ("ACCEL-CAP-1", "pyforge-unifying-strategy", "(shipped 2026-09-03)"),
    ("WARDEN-CAP-1", "pyforge-warden", "(shipped 2026-08-01)"),
    ("WARDEN-CAP-2", "pyforge-warden", "(shipped 2026-08-02)"),
)


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def text(root: Path, rel: str) -> str:
    return (root / rel).read_text(encoding="utf-8")


def tree(base: Path) -> dict[str, bytes]:
    return {p.relative_to(base).as_posix(): p.read_bytes() for p in sorted(base.rglob("*")) if p.is_file()}


def _initiative(name: str, requirement: str, prefixes: tuple[str, ...], covers: tuple[str, ...]) -> kit.Initiative:
    held = [f"- {rid}: {rid} holds." for rid, _spec, _marker in CAPABILITIES if rid.split("-", 1)[0] in prefixes]
    entry = kit.Entry(id=1, title="the one story", covers=covers, plan=kit.Plan(status="done"))
    return kit.Initiative(
        name=name,
        frontmatter={"status": "in-progress"},
        body="## Requirements\n\n" + "\n".join([requirement, *held]) + "\n\n## References\n\n- none\n",
        epics=(kit.Epic(id=1, title=f"the {name} epic", entries=(entry,)),),
    )


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A checkout's store and map: steward's one Story covers STEWRD-REQ-1 and STEWRD-CAP-1, warden's covers
    WARDEN-CAP-1 and STEWRD-CAP-1, and no Story covers WARDEN-CAP-2."""
    base = tmp_path / "root"
    kit.build_store(
        base,
        [
            _initiative(
                "steward",
                "- STEWRD-REQ-1 (FR-1): Keys are scoped to a host ← STEWRD-CAP-1",
                ("STEWRD", "UNIFY", "PLTFRM", "ACCEL"),
                ("STEWRD-REQ-1", "STEWRD-CAP-1"),
            ),
            _initiative(
                "warden",
                "- WARDEN-REQ-1 (FR-1): The gate is offline ← WARDEN-CAP-2",
                ("WARDEN",),
                ("WARDEN-CAP-1", "STEWRD-CAP-1"),
            ),
        ],
    )
    head = MAP.read_text(encoding="utf-8").split("\ncapabilities:", 1)[0]
    write(base, ID_MAP, head + "\ncapabilities: []\n")
    table = {str(row["prefix"]): row for row in F.load_table(base)}
    rows = []
    for rid, spec, marker in CAPABILITIES:
        prefix, _, n = rid.partition("-CAP-")
        row = table[prefix]
        assert row["spec"] == spec, rid
        rows.append(
            {
                "id": rid,
                "spec": spec,
                "n": n,
                "initiative": row["initiative"],
                "ledger": F.ledger_id(row, n),
                "cited_as": F.cited_forms(row, n),
                "handle": f"{rid} holds",
                "marker": marker,
                "provenance": "",
            }
        )
    F.write_map(base, rows)
    ledger = [
        {"id": rid, "spec": spec, "station": "x", "heading": "x", "path": "x", "mode": "rebuild"}
        for rid, spec, _marker in CAPABILITIES
    ]
    write(
        base,
        "docs/foundry/capability-ledger.yaml",
        yaml.safe_dump({"schema": "pyforge.capability-ledger/v1", "capabilities": ledger}),
    )
    return base


def run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


# --------------------------------------------------------------------------------------------- the prefix table


@pytest.mark.parametrize(
    ("prefix", "why"),
    [
        ("Atlas", "not uppercase"),
        ("STEWARD", "longer than six"),
        ("1ATLAS", "starts with no letter"),
        ("WARDEN", "given to two Specs"),
    ],
)
def test_a_bad_prefix_is_refused(prefix: str, why: str) -> None:
    table = [{"prefix": "WARDEN", "spec": "pyforge-warden"}, {"prefix": prefix, "spec": "pyforge-atlas"}]
    with pytest.raises(F.Refusal) as caught:
        F.check_table(table)
    assert why.split()[0] in str(caught.value) or "given to two Specs" in str(caught.value)


def test_the_tracked_prefix_table_names_each_spec_once_within_v7s_six_characters() -> None:
    table = yaml.safe_load(MAP.read_text(encoding="utf-8"))["prefixes"]
    F.check_table(table)
    assert {(r["spec"], r.get("space", "CAP")): r["prefix"] for r in table} == {
        ("pyforge-atlas", "CAP"): "ATLAS",
        ("pyforge-doctor", "CAP"): "DOCTOR",
        ("pyforge-herald", "CAP"): "HERALD",
        ("pyforge-marshal", "CAP"): "MARSHL",
        ("pyforge-core", "CAP"): "CORE",
        ("pyforge-testing-charter", "CAP"): "TEST",
        ("pyforge-mason", "CAP"): "MASON",
        ("pyforge-scribe", "CAP"): "SCRIBE",
        ("pyforge-steward", "CAP"): "STEWRD",
        ("pyforge-unifying-strategy", "CAP"): "UNIFY",
        ("pyforge-unifying-strategy", "pap"): "PLTFRM",
        ("pyforge-unifying-strategy", "daf"): "ACCEL",
        ("python-foundry-cutover", "CAP"): "CUTOVR",
        ("foundry-regenerate-not-fold", "CAP"): "REGEN",
        ("foundry-capability-ledger", "CAP"): "CAPBLT",
        ("pyforge-pipeline-workbench", "CAP"): "PPLWKB",
        ("pyforge-knowledge-packs", "CAP"): "KNWPCK",
        ("pyforge-warden", "CAP"): "WARDEN",
        ("one-chain-per-station", "CAP"): "CHNSTN",
        ("feature-flag-governance", "CAP"): "FTFLAG",
        ("coverage-gate-independence", "CAP"): "GATCOV",
        ("pyforge-charter", "CAP"): "GLDCHR",
    }


# --------------------------------------------------------------------------------------------- a row is appended


def mint(root: Path, rel: str, after: str, line: str) -> None:
    """A capability line with no row yet, written under the requirement line of `after`."""
    path = root / rel
    lines = path.read_text(encoding="utf-8").split("\n")
    at = next(i for i, held in enumerate(lines) if held.startswith(f"- {after}: "))
    lines.insert(at + 1, line)
    path.write_text("\n".join(lines), encoding="utf-8")


def row_block(text: str, rid: str) -> str:
    """The lines of the map's row `rid` as the file holds them."""
    lines = text.split("\n")
    start = lines.index(f'  - id: "{rid}"')
    end = next(i for i in range(start + 1, len(lines)) if not lines[i].startswith("    "))
    return "\n".join(lines[start:end]) + "\n"


def test_append_row_writes_each_rows_after_its_prefix_and_no_other_byte(root: Path) -> None:
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file (ready 2026-12-01).")
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- STEWRD-CAP-3: Steward shall keep one key per host.")
    held = text(root, ID_MAP)
    proc = run(root, "--append-row", "WARDEN-CAP-3", "--append-row", "STEWRD-CAP-3")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]] == [
        "STEWRD-CAP-1",
        "STEWRD-CAP-2",
        "STEWRD-CAP-3",
        "UNIFY-CAP-1",
        "PLTFRM-CAP-1",
        "ACCEL-CAP-1",
        "WARDEN-CAP-1",
        "WARDEN-CAP-2",
        "WARDEN-CAP-3",
    ]
    # the map differs from before by the two rows alone
    assert after.replace(row_block(after, "STEWRD-CAP-3"), "").replace(row_block(after, "WARDEN-CAP-3"), "") == held
    assert json.loads(proc.stdout)["appended"] == ["WARDEN-CAP-3", "STEWRD-CAP-3"]


def test_an_appended_row_takes_its_prefixs_forms_and_its_lines_marker_or_todays_ready(root: Path) -> None:
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file (ready 2026-12-01).")
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- STEWRD-CAP-3: Steward shall keep one key per host.")
    proc = run(root, "--append-row", "WARDEN-CAP-3", "--append-row", "STEWRD-CAP-3")
    assert proc.returncode == 0, proc.stderr
    by_id = {r["id"]: r for r in yaml.safe_load(text(root, ID_MAP))["capabilities"]}
    assert by_id["STEWRD-CAP-3"] == {
        "id": "STEWRD-CAP-3",
        "spec": "pyforge-steward",
        "n": "3",
        "initiative": "initiative-pyforge-steward",
        "ledger": "pyforge-steward:CAP-3",
        "cited_as": ["spec-pyforge-steward CAP-3", "spec-pyforge-steward:CAP-3", "pyforge-steward:CAP-3"],
        "handle": "Steward shall keep one key per host.",
        "marker": f"(ready {datetime.date.today().isoformat()})",
        "provenance": "",
    }
    # the line's own status marker is the row's, and leaves the handle
    assert (by_id["WARDEN-CAP-3"]["handle"], by_id["WARDEN-CAP-3"]["marker"]) == (
        "The gate shall read a lock file.",
        "(ready 2026-12-01)",
    )
    assert by_id["WARDEN-CAP-3"]["ledger"] == "pyforge-warden:CAP-3"


def test_an_appended_row_whose_prefix_has_no_row_goes_after_the_last_row_of_its_initiative(root: Path) -> None:
    """The fallback of the insert position: CUTOVR is a prefix of the steward initiative with no row of its own, so
    its row follows the last row of the initiative (ACCEL-CAP-1) and stays ahead of the warden initiative's rows."""
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- CUTOVR-CAP-1: The cutover shall keep one row per capability.")
    held = text(root, ID_MAP)
    proc = run(root, "--append-row", "CUTOVR-CAP-1")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]] == [
        "STEWRD-CAP-1",
        "STEWRD-CAP-2",
        "UNIFY-CAP-1",
        "PLTFRM-CAP-1",
        "ACCEL-CAP-1",
        "CUTOVR-CAP-1",
        "WARDEN-CAP-1",
        "WARDEN-CAP-2",
    ]
    assert after.replace(row_block(after, "CUTOVR-CAP-1"), "") == held


def test_an_appended_row_whose_prefix_and_initiative_have_no_row_goes_last(root: Path) -> None:
    """The last fallback: no row of the prefix and none of its initiative, so the row ends the map."""
    folder = planning_store.initiative_dir(root, "atlas")
    write(
        root,
        (folder / f"{folder.name}.md").relative_to(root).as_posix(),
        "---\ntype: initiative\ntitle: pyforge-atlas\n---\n\n# pyforge-atlas\n\n"
        "## Requirements\n\n- ATLAS-CAP-1: Atlas shall keep one row per pipeline.\n",
    )
    held = text(root, ID_MAP)
    proc = run(root, "--append-row", "ATLAS-CAP-1")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]][-2:] == ["WARDEN-CAP-2", "ATLAS-CAP-1"]
    assert after.replace(row_block(after, "ATLAS-CAP-1"), "") == held


@pytest.mark.parametrize(
    ("rid", "why"),
    [
        ("WARDEN-CAP-2", "already has a row"),
        ("WARDEN-CAP-9", "holds no capability line"),
        ("NOPE-CAP-1", "has no prefix"),
        ("WARDEN-REQ-1", "is not a capability id"),
    ],
    ids=["has-a-row", "no-line", "unknown-prefix", "not-a-capability-id"],
)
def test_append_row_refuses_and_leaves_the_tree_as_it_was(root: Path, rid: str, why: str) -> None:
    held = tree(root)
    proc = run(root, "--append-row", rid)
    assert proc.returncode == 1 and rid in proc.stderr and why in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("second", ["WARDEN-CAP-9", "WARDEN-CAP-3"], ids=["refused", "named-twice"])
def test_one_refused_id_writes_no_row_for_the_others(root: Path, second: str) -> None:
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file.")
    held = tree(root)
    proc = run(root, "--append-row", "WARDEN-CAP-3", "--append-row", second)
    assert proc.returncode == 1 and second in proc.stderr, proc.stderr
    assert tree(root) == held


# --------------------------------------------------------------------------------------------- a marker moves to shipped


def set_marker(root: Path, rid: str, marker: str) -> None:
    """The marker of the map's row `rid`, written by hand; no other byte moves."""
    held = text(root, ID_MAP)
    block = row_block(held, rid)
    write(root, ID_MAP, held.replace(block, re.sub(r"(?m)^    marker: .*$", f"    marker: {F.q(marker)}", block)))


def marker_of(root: Path, rid: str) -> str:
    return {r["id"]: r["marker"] for r in yaml.safe_load(text(root, ID_MAP))["capabilities"]}[rid]


def set_status(root: Path, initiative: str, status: str) -> None:
    """The status of the one plan of the initiative's one epic, which reads `done` as the fixture writes it."""
    (path,) = (root / initiative / "tickets").rglob("*-plan.md")
    held = path.read_text(encoding="utf-8")
    assert held.count("\nstatus: ") == 1
    path.write_text(re.sub(r"(?m)^status: .*$", f"status: {status}", held), encoding="utf-8")


def today() -> str:
    return datetime.date.today().isoformat()


def test_ship_writes_the_shipped_marker_with_the_text_after_the_date_and_no_other_byte(root: Path) -> None:
    # STEWRD-CAP-1 is covered by steward's one entry and by warden's, WARDEN-CAP-1 by warden's; each reads done
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01; amended 2026-10-02 (Story 1.1); superseded by CAP-2)")
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    held = text(root, ID_MAP)
    proc = run(root, "--ship", "STEWRD-CAP-1", "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout) == {"shipped": ["STEWRD-CAP-1", "WARDEN-CAP-1"]}
    assert (
        marker_of(root, "STEWRD-CAP-1") == f"(shipped {today()}; amended 2026-10-02 (Story 1.1); superseded by CAP-2)"
    )
    assert marker_of(root, "WARDEN-CAP-1") == f"(shipped {today()})"
    # the map differs from before by the two marker lines alone
    want = held.replace("(ready 2026-09-01; amended", f"(shipped {today()}; amended")
    assert text(root, ID_MAP) == want.replace("(ready 2026-08-01)", f"(shipped {today()})")


@pytest.mark.parametrize(
    ("rid", "marker", "why"),
    [
        ("WARDEN-CAP-9", None, "has no row"),
        ("WARDEN-CAP-2", "(ready 2026-08-02)", "no Story of the live ticket tree covers it"),
        ("WARDEN-CAP-1", "(shipped 2026-08-01)", "reads shipped"),
        ("WARDEN-CAP-1", "(retired 2026-12-23: gone)", "reads retired"),
        ("WARDEN-CAP-1", "", "carries no marker"),
        ("WARDEN-CAP-1", "(ready 2026-08-01; not met: a clause, DW-warden-1)", "not met"),
        ("WARDEN-CAP-1", "(ready 2026-08-01; operator act open, DW-warden-1)", "operator act open"),
    ],
    ids=["no-row", "no-story", "shipped", "retired", "no-marker", "not-met", "operator-act"],
)
def test_ship_refuses_and_leaves_the_tree_as_it_was(root: Path, rid: str, marker: str | None, why: str) -> None:
    if marker is not None:
        set_marker(root, rid, marker)
    held = tree(root)
    proc = run(root, "--ship", rid)
    assert proc.returncode == 1 and f"{rid}: " in proc.stderr and why in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("status", ["built", "in-review", "blocked", "dropped"])
def test_ship_refuses_a_capability_with_a_covering_story_that_does_not_read_done(root: Path, status: str) -> None:
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    set_status(root, WARDEN, status)
    held = tree(root)
    proc = run(root, "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 1 and f"WARDEN-CAP-1: covering Story not done: warden 1.1 ({status})" in proc.stderr
    assert tree(root) == held


def test_ship_reads_a_covering_story_of_another_initiative(root: Path) -> None:
    # steward's own entry reads done, and warden's, which covers STEWRD-CAP-1 too, does not
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_status(root, WARDEN, "in-progress")
    held = tree(root)
    proc = run(root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and "warden 1.1 (in-progress)" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_reads_a_story_that_covers_the_capability_through_a_requirement_line(root: Path) -> None:
    # warden's ticket holds `- WARDEN-REQ-1 ... ← WARDEN-CAP-2`, and steward's entry is given that requirement
    set_marker(root, "WARDEN-CAP-2", "(ready 2026-08-02)")
    (toml,) = (root / STEWARD / "tickets").glob("epic-*/tickets/tickets.toml")
    held = toml.read_text(encoding="utf-8")
    assert held.count('covers = ["STEWRD-REQ-1", ') == 1 and "WARDEN-" not in held
    toml.write_text(held.replace('covers = ["STEWRD-REQ-1", ', 'covers = ["WARDEN-REQ-1", "STEWRD-REQ-1", '), "utf-8")
    set_status(root, STEWARD, "in-progress")
    before = tree(root)
    proc = run(root, "--ship", "WARDEN-CAP-2")
    assert proc.returncode == 1, proc.stdout
    assert "WARDEN-CAP-2: covering Story not done: steward 1.1 (in-progress)" in proc.stderr, proc.stderr
    assert tree(root) == before
    set_status(root, STEWARD, "done")
    assert run(root, "--ship", "WARDEN-CAP-2").returncode == 0
    assert marker_of(root, "WARDEN-CAP-2") == f"(shipped {today()})"


@pytest.mark.parametrize("order", [1, -1], ids=["refused-last", "refused-first"])
def test_one_refused_id_ships_none_of_the_others_and_every_refusal_is_named(root: Path, order: int) -> None:
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_marker(root, "WARDEN-CAP-2", "(ready 2026-08-02)")
    held = tree(root)
    ids = ["STEWRD-CAP-1", "WARDEN-CAP-2", "WARDEN-CAP-9"][::order]
    proc = run(root, *sum((["--ship", rid] for rid in ids), []))
    assert proc.returncode == 1 and proc.stdout == ""
    assert "WARDEN-CAP-2: " in proc.stderr and "WARDEN-CAP-9: " in proc.stderr and "STEWRD-CAP-1" not in proc.stderr
    assert tree(root) == held


def test_ship_refuses_an_id_named_twice(root: Path) -> None:
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    held = tree(root)
    proc = run(root, "--ship", "STEWRD-CAP-1", "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and "STEWRD-CAP-1: named twice" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_ticket_tree_it_cannot_read(root: Path) -> None:
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    write(root, f"{WARDEN}/tickets/tickets.toml", "[[epic]\n")
    held = tree(root)
    proc = run(root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and proc.stderr.startswith("refused: ") and "TOML" in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("name", ["tickets.toml", "initiative-pyforge-warden.md"])
def test_ship_refuses_a_ticket_file_that_is_not_utf_8(root: Path, name: str) -> None:
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    path = root / WARDEN / ("tickets" if name == "tickets.toml" else "") / name
    path.write_bytes(path.read_bytes() + b"\n# \xff\n")
    held = tree(root)
    proc = run(root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and proc.stderr.startswith("refused: ") and "utf-8" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_ticket_file_it_may_not_open(root: Path) -> None:
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    held = tree(root)
    path = root / WARDEN_TICKET
    path.chmod(0)
    try:
        if os.access(path, os.R_OK):
            pytest.skip("this user reads a file of mode 0")
        proc = run(root, "--ship", "STEWRD-CAP-1")
    finally:
        path.chmod(0o644)
    assert proc.returncode == 1 and proc.stderr.startswith("refused: "), proc.stderr
    assert "Permission denied" in proc.stderr and "initiative-pyforge-warden.md" in proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_marker_line_it_cannot_write(root: Path) -> None:
    """The row is valid YAML and its marker reads ready, but its line is not one `write_map` writes."""
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    held = text(root, ID_MAP)
    block = row_block(held, "STEWRD-CAP-1")
    write(root, ID_MAP, held.replace(block, block.replace("    marker: ", '    "marker": ')))
    assert marker_of(root, "STEWRD-CAP-1") == "(ready 2026-09-01)"
    before = tree(root)
    proc = run(root, "--ship", "STEWRD-CAP-1", "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 1 and "no marker line as `write_map` writes one for STEWRD-CAP-1" in proc.stderr
    assert tree(root) == before


@pytest.mark.parametrize(
    ("args", "why"),
    [
        ((), "one of the arguments --append-row --ship is required"),
        (("--ship", "STEWRD-CAP-1", "--append-row", "WARDEN-CAP-3"), "not allowed with argument"),
        (("--append-row", "WARDEN-CAP-3", "--ship", "STEWRD-CAP-1"), "not allowed with argument"),
    ],
    ids=["neither", "ship-then-append", "append-then-ship"],
)
def test_a_run_that_does_not_name_one_verb_is_a_usage_error(root: Path, args: tuple[str, ...], why: str) -> None:
    held = tree(root)
    proc = run(root, *args)
    assert proc.returncode == 2 and why in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("status", ["done", "in-review"])
@pytest.mark.parametrize(
    ("marker", "moves"),
    [
        ("(ready 2026-08-01)", True),
        ("(ready 2026-08-01; amended 2026-09-01)", True),
        ("(ready 2026-08-01; not met: a clause, DW-warden-1)", False),
        ("(ready 2026-08-01; operator act open, DW-warden-1)", False),
        ("(shipped 2026-08-01)", False),
        ("(retired 2026-08-01: gone)", False),
        ("", False),
    ],
)
def test_ship_moves_the_markers_the_cutover_check_reports_and_refuses_the_rest(
    root: Path, marker: str, moves: bool, status: str
) -> None:
    """One rule in two places: the finding `stale-ready-marker` of `steward cutover plan --check` and the option."""
    set_marker(root, "WARDEN-CAP-1", marker)
    set_status(root, WARDEN, status)
    reported = {item for code, item, _ in cutover_check(root).findings if code == "stale-ready-marker"}
    assert ("WARDEN-CAP-1" in reported) is (moves and status == "done"), reported
    proc = run(root, "--ship", "WARDEN-CAP-1")
    assert (proc.returncode == 0) is ("WARDEN-CAP-1" in reported), (reported, proc.stderr)
    assert "WARDEN-CAP-1" not in {i for code, i, _ in cutover_check(root).findings if code == "stale-ready-marker"}
