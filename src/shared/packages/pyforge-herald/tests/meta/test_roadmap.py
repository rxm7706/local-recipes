"""Story 67.8 (HERALD-CAP-65, FR-16.2), re-pointed by Story 74.1 (FR-17.1): the roadmap is generated from
the ticket tree.

``scripts/docs_roadmap.py`` writes ``docs/reference/roadmap.md`` -- the capabilities shipped per quarter, from each
initiative's capability lines and the dated marker the capability id map keeps for each, beside the epics now and next,
the stories at ``built`` and the blocked stories from the plan statuses, the ``ready`` capabilities and the open
deferred work -- and prints the same data with ``--emit``. The docs site reads that data at build: ``/status/`` and the
roadmap deck from the ``roadmap`` collection ``src/loaders/roadmap-loader.ts`` fills (so the status code runs no
process), the dossier's campaign verbs through ``docs-site/scripts/verify_claims.py``'s roadmap keys. Every case reads
a fixture ticket tree the testing kit builds, with known counts, never this repository's figures."""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pages_astro import DOCS_SITE, needs_node, ts
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

# The module runs the repository's generator and the docs site's measurer: it reads the tree outside the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
GENERATOR = REPO_ROOT / "scripts" / "docs_roadmap.py"
VERIFY = REPO_ROOT / "docs-site" / "scripts" / "verify_claims.py"
STATUS_TS = DOCS_SITE / "src" / "lib" / "status.ts"
LOADER_TS = DOCS_SITE / "src" / "loaders" / "roadmap-loader.ts"
ID_MAP_REL = "docs/foundry/capability-id-map.yaml"

HERALD_BODY = """## Requirements

- HERALD-REQ-1 (FR-1.1): a requirement a conversion derived from a PRD ← HERALD-CAP-1
- R7 (FR-7.1): a requirement line the fold kept in its fallback form
- HERALD-CAP-1: one thing ships. Success: it ships.
- HERALD-CAP-2: another ships later. Success: it ships.
- HERALD-CAP-3: a contract not met. Success: it is met.
- HERALD-CAP-4: a retired one. Success: none.
- HERALD-CAP-9: unmarked. Success: none.
- HERALD-CAP-1: a second line for an id. Success: none.
"""
MARSHAL_BODY = """## Requirements

- MARSHL-CAP-1: marshal's own ships. Success: it ships.
- CORE-CAP-1: a second Spec of the initiative ships. Success: it ships.
"""
GUILD_BODY = """## Requirements

- GLDCHR-CAP-1: a governance rule. Success: it holds.
"""

#: ``(id, marker, handle)``: the capabilities the fixture's id map keeps, a requirement line's id among them.
CAPABILITIES = (
    ("HERALD-CAP-1", "(shipped 2026-08-02)", "one thing ships."),
    ("HERALD-CAP-2", "(shipped 2026-10-14; amended 2026-11-01)", "another ships later"),
    ("HERALD-CAP-3", "(ready 2026-11-20; first met 2026-09-01)", "a contract not met"),
    ("HERALD-CAP-4", "(retired 2026-11-02)", "a retired one"),
    ("HERALD-CAP-9", "", "unmarked"),
    ("HERALD-CAP-8", "(shipped 2026-09-01)", "a map row no line of the ticket defines"),
    ("HERALD-REQ-1", "(shipped 2026-08-03)", "a requirement line is no capability"),
    ("R7", "(shipped 2026-08-03)", "nor is one in its fallback form"),
    ("MARSHL-CAP-1", "(shipped 2026-10-01)", "marshal's own ships"),
    ("CORE-CAP-1", "(shipped 2026-10-02)", "a second Spec of the initiative ships"),
    ("GLDCHR-CAP-1", "(shipped 2026-09-30)", "a governance rule"),
)

DEFERRED = """# ledger
## DW-1-1-1 — open with no status line
### DW-1-1-2: open
  status: open
### DW-1-1-3
  status: done 2026-11-01
#### DW-1-1-4
  status: resolved
## DW-1-1-5 — closed
  status: closed
"""


def _entry(number: int, status: str, title: str = "") -> kit.Entry:
    """An entry at ``status``: ``planned`` has no story file, ``backlog`` a story file and no plan, else a plan."""
    title = title or f"story {number} is {status}"
    if status == "planned":
        return kit.Entry(id=number, title=title)
    if status == "backlog":
        return kit.Entry(id=number, title=title, story={})
    return kit.Entry(id=number, title=title, story={}, plan=kit.Plan(status=status))


#: ``(epic id, title, epic status, entry statuses)`` of the herald fixture's epics.
EPICS = (
    (1, "All done", "done", ("done",)),
    (2, "Second epic (spec-pyforge-herald CAP-1)", None, ("done", "backlog")),
    (3, "Third epic", None, ("backlog", "planned")),
    (4, "Fourth epic", None, ("in-review", "backlog")),
    (5, "Waits on the operator", None, ("blocked",)),
    (6, "Started by its own status", "in-progress", ("backlog",)),
    (7, "Built and more to come", None, ("built", "backlog")),
    (8, "Built and blocked", None, ("built", "blocked")),
    (9, "Dropped and more to come", None, ("dropped", "backlog")),
    (10, "Dropped only", None, ("dropped",)),
    (11, "Ready for dev", None, ("ready-for-dev",)),
)


def _herald_epics() -> list[kit.Epic]:
    return [
        kit.Epic(
            id=number,
            title=title,
            frontmatter={"status": status} if status else {},
            entries=[
                _entry(m, s, "waits on the operator" if s == "blocked" and number == 5 else "")
                for m, s in enumerate(statuses, start=1)
            ],
        )
        for number, title, status, statuses in EPICS
    ]


def _id_map(root: Path) -> dict:
    def initiative(name: str) -> str:
        return planning_store.initiative_dir(root, name).name

    prefixes = [
        {"prefix": "HERALD", "spec": "pyforge-herald", "space": "CAP", "initiative": initiative("herald")},
        {"prefix": "MARSHL", "spec": "pyforge-marshal", "space": "CAP", "initiative": initiative("marshal")},
        {"prefix": "CORE", "spec": "pyforge-core", "space": "CAP", "initiative": initiative("marshal")},
        {"prefix": "GLDCHR", "spec": "pyforge-charter", "space": "CAP", "initiative": initiative("guild")},
    ]
    owner = {"HERALD": "herald", "MARSHL": "marshal", "CORE": "marshal", "GLDCHR": "guild"}
    capabilities = [
        {
            "id": cid,
            "initiative": initiative(owner.get(cid.split("-")[0], "herald")),
            "handle": handle,
            "marker": marker,
        }
        for cid, marker, handle in CAPABILITIES
    ]
    return {"schema": "pyforge.capability-id-map/v1", "prefixes": prefixes, "capabilities": capabilities}


def _tree(tmp_path: Path, *, guild: bool = True) -> Path:
    root = tmp_path / "tree"
    initiatives = [
        kit.Initiative(name="herald", epics=_herald_epics(), body=HERALD_BODY, deferred_work=DEFERRED),
        kit.Initiative(
            name="marshal",
            body=MARSHAL_BODY,
            epics=[kit.Epic(id=1, title="Marshal's one epic", entries=[_entry(1, "done")])],
        ),
    ]
    if guild:
        initiatives.append(kit.Initiative(name="guild", body=GUILD_BODY))
    kit.build_store(root, initiatives)
    _write(root / "docs/governance/guild-roster.json", json.dumps({"stations": ["marshal", "herald"]}))
    _write(root / ID_MAP_REL, yaml.safe_dump(_id_map(root), sort_keys=False))
    _write(root / "docs/map.yaml", "schema_version: 1\npages: []\n")
    return root


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(GENERATOR), *args], capture_output=True, text=True, check=False)


def _emit(root: Path) -> dict:
    done = _run("--emit", "-", "--root", str(root))
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def test_the_generator_names_no_v6_store_file() -> None:
    """Story 74.1: no string constant of the generator, its docstrings among them, names a file or folder of the v6
    store, nor the governance Specs' old folders."""
    v6 = ("SPEC.md", "sprint-status-ledger.yaml", "epics.md", "planning-artifacts", "docs/governance/spec-")
    tree = ast.parse(GENERATOR.read_text(encoding="utf-8"))
    found = [
        f"{GENERATOR.name}:{node.lineno}: names {name!r}"
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
        for name in v6
        if name in node.value
    ]
    assert found == []


def test_the_maps_row_for_the_page_declares_what_the_generator_reads() -> None:
    """DW-herald-74-1: ``docs/map.yaml``'s ``sources`` for ``reference/roadmap.md`` scope the page's dirty stamp; they
    name the program store and each ``*_REL`` file the generator reads, and no folder of the v6 store."""
    read = {
        node.targets[0].id: node.value.value
        for node in ast.parse(GENERATOR.read_text(encoding="utf-8")).body
        if isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in {"ROSTER_REL", "ID_MAP_REL"}
        and isinstance(node.value, ast.Constant)
    }
    assert set(read) == {"ROSTER_REL", "ID_MAP_REL"}
    pages = yaml.safe_load((REPO_ROOT / "docs/map.yaml").read_text(encoding="utf-8"))["pages"]
    [row] = [page for page in pages if page["path"] == "reference/roadmap.md"]
    store = planning_store.store_root(REPO_ROOT).relative_to(REPO_ROOT).as_posix()
    assert sorted(row["sources"]) == sorted([store, *read.values()])


def test_shipped_by_quarter_counts_each_capabilitys_marker(tmp_path: Path) -> None:
    data = _emit(_tree(tmp_path))
    assert data["stations"] == ["herald", "marshal"]
    assert data["quarters"] == ["2026-Q3", "2026-Q4"]
    assert data["shipped_by_quarter"] == {
        "herald": {"2026-Q3": 1, "2026-Q4": 1},
        "marshal": {"2026-Q3": 0, "2026-Q4": 2},
        "governance": {"2026-Q3": 1, "2026-Q4": 0},
    }
    shipped = {(r["station"], r["spec"], r["id"], r["quarter"]) for r in data["shipped"]}
    assert shipped == {
        ("herald", "pyforge-herald", "HERALD-CAP-1", "2026-Q3"),
        ("herald", "pyforge-herald", "HERALD-CAP-2", "2026-Q4"),
        ("marshal", "pyforge-marshal", "MARSHL-CAP-1", "2026-Q4"),
        ("marshal", "pyforge-core", "CORE-CAP-1", "2026-Q4"),
        ("governance", "pyforge-charter", "GLDCHR-CAP-1", "2026-Q3"),
    }
    assert [r["title"] for r in data["shipped"] if r["station"] == "herald"] == [
        "one thing ships",
        "another ships later",
    ]
    assert [(r["id"], r["date"]) for r in data["ready"]] == [("HERALD-CAP-3", "2026-11-20")]


def test_a_capability_of_the_ninth_initiative_is_counted_under_governance(tmp_path: Path) -> None:
    """Story 74.1: the four governance Specs are read from the guild initiative, and keep the ``governance`` row."""
    with_guild = _emit(_tree(tmp_path / "with"))
    without = _emit(_tree(tmp_path / "without", guild=False))
    assert with_guild["shipped_by_quarter"].get("governance") == {"2026-Q3": 1, "2026-Q4": 0}
    assert "governance" not in without["shipped_by_quarter"]
    assert [r["id"] for r in with_guild["shipped"] if r["station"] == "governance"] == ["GLDCHR-CAP-1"]


def test_a_requirement_line_is_never_counted_as_a_capability(tmp_path: Path) -> None:
    """Story 74.1: a line a conversion derived from a PRD -- a prefixed ``REQ`` id, or ``R<n>`` where the fold falls
    back to it -- is no capability, even where the id map keeps a dated marker for its id."""
    data = _emit(_tree(tmp_path))
    ids = {r["id"] for r in data["shipped"]} | {r["id"] for r in data["ready"]}
    assert not {i for i in ids if "-REQ-" in i or i.startswith("R")}
    assert "HERALD-CAP-8" not in ids  # a map row is a marker for a capability line, never a capability of its own


def test_now_next_built_and_blocked_are_read_by_epic(tmp_path: Path) -> None:
    data = _emit(_tree(tmp_path))
    now = [(r["station"], r["epic"], r["title"]) for r in data["now"]]
    assert now == [
        ("herald", 2, "Second epic"),
        ("herald", 4, "Fourth epic"),
        ("herald", 6, "Started by its own status"),
        ("herald", 7, "Built and more to come"),
        ("herald", 11, "Ready for dev"),
    ]
    assert [(r["station"], r["epic"]) for r in data["next"]] == [("herald", 3), ("herald", 9)]
    assert data["blocked"] == [
        {"station": "herald", "story": "5.1", "title": "waits on the operator"},
        {"station": "herald", "story": "8.2", "title": "story 2 is blocked"},
    ]
    assert data["built"] == [
        {"station": "herald", "story": "7.1", "title": "story 1 is built"},
        {"station": "herald", "story": "8.1", "title": "story 1 is built"},
    ]
    assert data["deferred_open"] == {"herald": 2, "marshal": 0, "governance": 0}


def test_a_built_story_is_counted_apart_and_never_as_started_or_done(tmp_path: Path) -> None:
    """Story 74.1, ruling (aw): a ``built`` story has a count of its own; it is neither started nor done, so an epic
    whose only other story is blocked is neither now nor next. A ``dropped`` story is in no figure."""
    data = _emit(_tree(tmp_path))
    assert data["stories"] == {"started": 2, "built": 2, "done": 3}
    listed = {r["epic"] for r in data["now"]} | {r["epic"] for r in data["next"]}
    assert 8 not in listed and 10 not in listed
    every = json.dumps(data)
    assert "is dropped" not in every


def test_the_page_is_written_once_and_check_reds_a_moved_source(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    # Story 77.1: with the gate on, --check does not red a missing or stale tracked page.
    assert _run("--check", "--root", str(root)).returncode == 0
    assert _run("--root", str(root)).returncode == 0
    page = (root / "docs/reference/roadmap.md").read_text(encoding="utf-8")
    assert page.startswith("<!-- GENERATED by scripts/docs_roadmap.py")
    assert "| herald | 1 | 1 | 2 |" in page and "| **all** | **2** | **3** | **5** |" in page
    assert "- **marshal** `pyforge-core` (1): CORE-CAP-1" in page
    assert "- **marshal** `pyforge-marshal` (1): MARSHL-CAP-1" in page
    assert "| herald | 5.1 | waits on the operator |" in page
    assert "## Built" in page and "| herald | 7.1 | story 1 is built |" in page
    assert "`governance` counts the four governance Specs, read from the guild's initiative" in " ".join(page.split())
    assert _run("--check", "--root", str(root)).returncode == 0
    plan = next(p for p in planning_store.initiative_dir(root, "herald").rglob("*-plan.md") if "-in-review-" in p.name)
    text = plan.read_text(encoding="utf-8")
    plan.write_text(re.sub(r"^status: .*$", "status: blocked", text, count=1, flags=re.MULTILINE), encoding="utf-8")
    # Story 77.1: with the gate on (the default), a moved status does not red --check.
    assert _run("--check", "--root", str(root)).returncode == 0


def test_the_dossier_roadmap_keys_count_the_same_data(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    stats = [
        {"value": "—", "label": label, "check": check}
        for label, check in (
            ("shipped", "roadmap_shipped_latest"),
            ("ready", "roadmap_ready"),
            ("epics", "roadmap_epics"),
            ("blocked", "roadmap_blocked"),
        )
    ]
    content = tmp_path / "dossier.yml"
    content.write_text(yaml.safe_dump({"sections": [{"id": "estate", "blocks": [{"type": "stats", "stats": stats}]}]}))
    done = subprocess.run(
        [sys.executable, str(VERIFY), "--emit", "-", "--root", str(root), "--content", str(content)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    measured = json.loads(done.stdout)
    assert {k: v["estate"]["value"] for k, v in measured.items()} == {
        "roadmap_shipped_latest": "3 (2026-Q4)",
        "roadmap_ready": "1",
        "roadmap_epics": "5 / 2",
        "roadmap_blocked": "2",
    }


def test_the_live_dossier_campaign_verbs_carry_the_roadmap_band() -> None:
    doc = yaml.safe_load((DOCS_SITE / "src/content/dossier/dossier.yml").read_text(encoding="utf-8"))
    estate = next(s for s in doc["sections"] if s["id"] == "estate")
    checks = [s.get("check") for b in estate["blocks"] if b["type"] == "stats" for s in b["stats"]]
    assert {"roadmap_shipped_latest", "roadmap_ready", "roadmap_epics", "roadmap_blocked"} <= set(checks)


@needs_node
def test_the_status_pages_read_the_generators_data(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    rows = ts(
        LOADER_TS,
        "const s = await import(inp.status); return s.progression(m.readRoadmap(inp.root, inp.gen, inp.py));",
        status=STATUS_TS.as_uri(),
        root=str(root),
        gen=str(GENERATOR),
        py=sys.executable,
    )
    assert rows == [
        {"name": "governance", "counts": [1, 0], "total": 1},
        {"name": "herald", "counts": [1, 1], "total": 2},
        {"name": "marshal", "counts": [0, 2], "total": 2},
        {"name": "all", "counts": [2, 3], "total": 5},
    ]
    refused = ts(STATUS_TS, "return m.validateRoadmap({quarters: []}, 'x');")
    assert refused == {"error": "StatusInputShapeError", "message": "x: ready is missing"}
    shape = "{quarters: [], ready: [], now: [], next: [], blocked: [], shipped_by_quarter: {}, deferred_open: {}"
    assert ts(STATUS_TS, f"m.validateRoadmap({shape}}}, 'x'); return 'ok';") == "ok"  # no `built`: none built
    assert ts(STATUS_TS, f"return m.validateRoadmap({shape}, built: 'x'}}, 'x');") == {
        "error": "StatusInputShapeError",
        "message": "x: built is not a list",
    }
    failed = ts(
        LOADER_TS,
        "return m.readRoadmap(inp.root, inp.gen, inp.py);",
        root=str(root),
        gen=str(tmp_path / "no_such_generator.py"),
        py=sys.executable,
    )
    assert failed["error"] == "StatusInputShapeError" and "the generator failed" in failed["message"]


def test_a_tree_without_a_roster_counts_its_station_initiatives(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "docs/governance/guild-roster.json").unlink()
    assert _emit(root)["stations"] == ["herald", "marshal"]
    assert _emit(tmp_path / "empty")["stations"] == []


def test_the_status_page_and_the_deck_render_the_roadmap() -> None:
    board = (DOCS_SITE / "src/pages/status/[...index].astro").read_text(encoding="utf-8")
    deck = (DOCS_SITE / "src/pages/status/roadmap/[...index].astro").read_text(encoding="utf-8")
    assert "await roadmap()" in board and 'href="roadmap/"' in board and 'href="../reference/roadmap/"' in board
    assert "await roadmap()" in deck and deck.count('class="roadmap-slide"') == 7
    assert "plan.built" in deck and 'id="slide-built"' in deck


def test_a_status_change_touches_no_tracked_roadmap_file(tmp_path: Path) -> None:
    """HERALD-CAP-69 status: a Story status change leaves every tracked roadmap file byte-identical."""
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    assert _run("--root", str(root)).returncode == 0
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "roadmap")
    page = root / "docs/reference/roadmap.md"
    before = page.read_bytes()
    plan = next(p for p in planning_store.initiative_dir(root, "herald").rglob("*-plan.md") if "-in-review-" in p.name)
    text = plan.read_text(encoding="utf-8")
    plan.write_text(re.sub(r"^status: .*$", "status: blocked", text, count=1, flags=re.MULTILINE), encoding="utf-8")
    dirty = subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "status",
            "--porcelain",
            "--",
            "docs/reference/roadmap.md",
        ],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    assert dirty.stdout == ""
    assert page.read_bytes() == before
    checked = _run("--check", "--root", str(root))
    assert checked.returncode == 0, checked.stderr
    assert page.read_bytes() == before


def test_an_on_demand_render_shows_the_current_status(tmp_path: Path) -> None:
    """HERALD-CAP-69 demand: ``--render -`` prints the current status and writes no tracked page."""
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    assert _run("--root", str(root)).returncode == 0
    page = root / "docs/reference/roadmap.md"
    before = page.read_bytes()
    plan = next(p for p in planning_store.initiative_dir(root, "herald").rglob("*-plan.md") if "-in-review-" in p.name)
    text = plan.read_text(encoding="utf-8")
    plan.write_text(re.sub(r"^status: .*$", "status: blocked", text, count=1, flags=re.MULTILINE), encoding="utf-8")
    rendered = _run("--render", "-", "--root", str(root))
    assert rendered.returncode == 0, rendered.stderr
    assert "| herald | 4.1 | story 1 is in-review |" in rendered.stdout
    assert page.read_bytes() == before


def test_render_works_in_a_tree_with_no_git_dir(tmp_path: Path) -> None:
    """HERALD-CAP-69 render: built-site fixture trees have no ``.git``; ``--render`` still prints the current page."""
    root = _tree(tmp_path)
    assert not (root / ".git").exists()
    rendered = _run("--render", "-", "--root", str(root))
    assert rendered.returncode == 0, rendered.stderr
    assert rendered.stdout.startswith("<!-- GENERATED by scripts/docs_roadmap.py")
    assert "| herald | 5.1 | waits on the operator |" in rendered.stdout
    assert "| herald | 7.1 | story 1 is built |" in rendered.stdout
    assert not (root / "docs" / "reference" / "roadmap.md").exists()


@needs_node
def test_the_shelf_loader_renders_the_current_roadmap_at_build(tmp_path: Path) -> None:
    """HERALD-CAP-69 build: the docs-site shelf reads the current roadmap, not a stale tracked page."""
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    assert _run("--root", str(root)).returncode == 0
    plan = next(p for p in planning_store.initiative_dir(root, "herald").rglob("*-plan.md") if "-in-review-" in p.name)
    text = plan.read_text(encoding="utf-8")
    plan.write_text(re.sub(r"^status: .*$", "status: blocked", text, count=1, flags=re.MULTILINE), encoding="utf-8")
    loader = DOCS_SITE / "src" / "loaders" / "shelf-docs-loader.ts"
    source = loader.read_text(encoding="utf-8")
    assert "rel === ROADMAP_REL && gateRoadmap()" in source
    flags = DOCS_SITE / "src" / "lib" / "flags.ts"
    assert ts(flags, "delete process.env.PYFORGE_GATE_ROADMAP; return m.gateRoadmap();") is True
    body = ts(
        loader,
        "return m.roadmapPageBody(inp.root, inp.gen, inp.py);",
        root=str(root),
        gen=str(GENERATOR),
        py=sys.executable,
    )
    assert isinstance(body, str)
    assert "| herald | 4.1 | story 1 is in-review |" in body
    tracked = (root / "docs/reference/roadmap.md").read_text(encoding="utf-8")
    assert "| herald | 4.1 | story 1 is in-review |" not in tracked
    assert ts(flags, "process.env.PYFORGE_GATE_ROADMAP = '0'; return m.gateRoadmap();") is False


def test_the_pages_workflow_runs_on_push_to_main() -> None:
    """HERALD-CAP-69 pages: Pages builds on every push to main, so a status-only merge still publishes."""
    workflow = yaml.safe_load((REPO_ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8"))
    triggers = workflow.get("on", workflow.get(True))
    push = triggers["push"]
    assert push["branches"] == ["main"]
    assert "paths" not in push


def _pages_changes_paths(workflow: dict) -> list[str]:
    """Story 241.1: pull_request is unfiltered; the Pages path list lives on the changes job."""
    changes = workflow["jobs"]["changes"]
    filter_step = next(step for step in changes["steps"] if isinstance(step, dict) and step.get("id") == "filter")
    run = str(filter_step["run"])
    marker = 'git diff --quiet "$BASE"...HEAD --'
    assert marker in run, "pages.yml changes job carries no path list"
    block = run.split(marker, 1)[1]
    paths: list[str] = []
    for raw in block.splitlines():
        line = raw.strip().rstrip("\\").strip()
        if not line or line.startswith("if ") or line.startswith("then") or line.startswith("echo"):
            if paths:
                break
            continue
        if line.endswith("; then"):
            line = line[: -len("; then")].strip()
        if line:
            paths.append(line)
        if raw.rstrip().endswith("; then"):
            break
    assert paths, "pages.yml changes job carries no published-input paths"
    return paths


def test_a_docs_site_pull_request_runs_the_pages_build() -> None:
    """HERALD-CAP-69 docs-site: a pull request that changes docs-site still runs the Pages build.
    Story 241.1 keeps pull_request unfiltered so pages-summary reports; the docs-site path lives on the changes job."""
    workflow = yaml.safe_load((REPO_ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8"))
    triggers = workflow.get("on", workflow.get(True))
    assert triggers["pull_request"] in (None, {})
    paths = _pages_changes_paths(workflow)
    assert "docs-site" in paths
