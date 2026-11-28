"""Story 67.8 (spec-pyforge-herald CAP-65, FR-16.2): the roadmap is generated from repository data.

``scripts/docs_roadmap.py`` writes ``docs/reference/roadmap.md`` -- the capabilities shipped per quarter from each
Spec's ``(shipped <date>)`` markers, beside the epics now and next and the blocked stories from the tracked ledgers,
the ``ready`` capabilities and the open deferred work -- and prints the same data with ``--emit``. The docs site reads
that data at build: ``/status/`` and the roadmap deck from the ``roadmap`` collection ``src/loaders/roadmap-loader.ts``
fills (so the status code runs no process), the dossier's
campaign verbs through ``docs-site/scripts/verify_claims.py``'s roadmap keys. Every case reads a fixture tree with
known counts, never this repository's figures."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pages_astro import DOCS_SITE, needs_node, ts

# The module runs the repository's generator and the docs site's measurer: it reads the tree outside the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
GENERATOR = REPO_ROOT / "scripts" / "docs_roadmap.py"
VERIFY = REPO_ROOT / "docs-site" / "scripts" / "verify_claims.py"
STATUS_TS = DOCS_SITE / "src" / "lib" / "status.ts"
LOADER_TS = DOCS_SITE / "src" / "loaders" / "roadmap-loader.ts"

SPEC_A = """---
title: spec-pyforge-alpha
---
# Spec

## Capabilities

- **CAP-1 — one thing ships.** ← spec-pyforge-alpha CAP-1 (shipped 2026-08-02)
- **CAP-2 — another ships later.** ← spec-pyforge-alpha CAP-2 (shipped 2026-10-14; amended 2026-11-01)
- **CAP-3 — a contract not met** ← spec-pyforge-alpha CAP-3 (ready 2026-11-20; first met 2026-09-01)
- **CAP-4 — a retired one** ← spec-pyforge-alpha CAP-4 (retired 2026-11-02)
- **CAP-5..CAP-7 — a range is no definition** (shipped 2026-09-01)
- CAP-8's prose mention (shipped 2026-09-01) is no definition.
- **CAP-1 — a second marked line for an id** (shipped 2026-12-01)
- **CAP-9 — unmarked**
"""
SPEC_B = "- **CAP-1 — beta ships** ← spec-pyforge-beta CAP-1 (shipped 2026-10-01)\n"
GOVERNANCE = "- **CAP-1 — a governance rule.** (shipped 2026-09-30)\n"

LEDGER_A = {
    "1-1-all-done": "done",
    "2-1-landed": "done",
    "2-2-still-backlog": "backlog",
    "3-1-not-started": "backlog",
    "3-2-not-started-either": "backlog",
    "4-1-being-built": "in-progress",
    "5-1-waits-on-the-operator": "blocked",
    "6-1-backlog-under-a-started-epic": "backlog",
    "epic-1": "done",
    "epic-2": "in-progress",
    "epic-3": "backlog",
    "epic-4": "in-progress",
    "epic-5": "backlog",
    "epic-6": "in-progress",
    "epic-6-retrospective": "optional",
}
EPICS_A = """# Epics
### Epic 2: Second (2 stories)
## Epic 2: Second epic
## Epic 3: Third epic
## Epic 4 — Fourth epic
"""
DEFERRED_A = """# ledger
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


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _tree(tmp_path: Path) -> Path:
    root = tmp_path / "tree"
    _write(root / "docs/governance/guild-roster.json", json.dumps({"stations": ["beta", "alpha"]}))
    _write(root / "docs/governance/spec-a-rule/SPEC.md", GOVERNANCE)
    alpha = root / "_bmad-output/projects/pyforge-alpha/planning-artifacts"
    _write(alpha / "specs/spec-pyforge-alpha/SPEC.md", SPEC_A)
    _write(alpha / "specs/spec-1-1-a-story-spec-file.md", "- **CAP-1 — not a Spec folder** (shipped 2026-09-01)\n")
    _write(alpha / "sprint-status-ledger.yaml", yaml.safe_dump({"development_status": LEDGER_A}))
    _write(alpha / "epics.md", EPICS_A)
    _write(alpha / "deferred-work-ledger.md", DEFERRED_A)
    beta = root / "_bmad-output/projects/pyforge-beta/planning-artifacts"
    _write(beta / "specs/spec-pyforge-beta/SPEC.md", SPEC_B)
    _write(beta / "sprint-status-ledger.yaml", yaml.safe_dump({"development_status": {"1-1-done": "done"}}))
    _write(root / "docs/map.yaml", "schema_version: 1\npages: []\n")
    return root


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


def test_shipped_by_quarter_counts_each_specs_first_marker(tmp_path: Path) -> None:
    data = _emit(_tree(tmp_path))
    assert data["stations"] == ["alpha", "beta"]
    assert data["quarters"] == ["2026-Q3", "2026-Q4"]
    assert data["shipped_by_quarter"] == {
        "alpha": {"2026-Q3": 1, "2026-Q4": 1},
        "beta": {"2026-Q3": 0, "2026-Q4": 1},
        "governance": {"2026-Q3": 1, "2026-Q4": 0},
    }
    shipped = {(r["station"], r["spec"], r["id"], r["quarter"]) for r in data["shipped"]}
    assert ("alpha", "spec-pyforge-alpha", "CAP-1", "2026-Q3") in shipped
    assert [r["title"] for r in data["shipped"] if r["station"] == "alpha"] == [
        "one thing ships",
        "another ships later",
    ]
    assert [(r["id"], r["date"]) for r in data["ready"]] == [("CAP-3", "2026-11-20")]


def test_now_next_and_blocked_are_read_by_epic(tmp_path: Path) -> None:
    data = _emit(_tree(tmp_path))
    assert data["now"] == [
        {"station": "alpha", "epic": 2, "title": "Second epic"},
        {"station": "alpha", "epic": 4, "title": "Fourth epic"},
        {"station": "alpha", "epic": 6, "title": ""},
    ]
    assert data["next"] == [{"station": "alpha", "epic": 3, "title": "Third epic"}]
    assert data["blocked"] == [
        {"station": "alpha", "story": "5.1", "key": "5-1-waits-on-the-operator", "title": "waits on the operator"}
    ]
    assert data["deferred_open"] == {"alpha": 2, "beta": 0}


def test_the_page_is_written_once_and_check_reds_a_moved_source(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    assert _run("--check", "--root", str(root)).returncode == 1  # never generated
    assert _run("--root", str(root)).returncode == 0
    page = (root / "docs/reference/roadmap.md").read_text(encoding="utf-8")
    assert page.startswith("<!-- GENERATED by scripts/docs_roadmap.py")
    assert "| alpha | 1 | 1 | 2 |" in page and "| **all** | **2** | **2** | **4** |" in page
    assert "- **alpha** `spec-pyforge-alpha` (1): CAP-2" in page
    assert "| alpha | 5.1 | waits on the operator |" in page
    assert _run("--check", "--root", str(root)).returncode == 0
    ledger = root / "_bmad-output/projects/pyforge-alpha/planning-artifacts/sprint-status-ledger.yaml"
    ledger.write_text(yaml.safe_dump({"development_status": {**LEDGER_A, "3-1-not-started": "in-progress"}}))
    assert _run("--check", "--root", str(root)).returncode == 1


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
        "roadmap_shipped_latest": "2 (2026-Q4)",
        "roadmap_ready": "1",
        "roadmap_epics": "3 / 1",
        "roadmap_blocked": "1",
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
        {"name": "alpha", "counts": [1, 1], "total": 2},
        {"name": "beta", "counts": [0, 1], "total": 1},
        {"name": "governance", "counts": [1, 0], "total": 1},
        {"name": "all", "counts": [2, 2], "total": 4},
    ]
    refused = ts(STATUS_TS, "return m.validateRoadmap({quarters: []}, 'x');")
    assert refused == {"error": "StatusInputShapeError", "message": "x: ready is missing"}
    failed = ts(
        LOADER_TS,
        "return m.readRoadmap(inp.root, inp.gen, inp.py);",
        root=str(root),
        gen=str(tmp_path / "no_such_generator.py"),
        py=sys.executable,
    )
    assert failed["error"] == "StatusInputShapeError" and "the generator failed" in failed["message"]


def test_a_tree_without_a_roster_counts_its_projects(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "docs/governance/guild-roster.json").unlink()
    assert _emit(root)["stations"] == ["alpha", "beta"]
    assert _emit(tmp_path / "empty")["stations"] == []


def test_the_status_page_and_the_deck_render_the_roadmap() -> None:
    board = (DOCS_SITE / "src/pages/status/[...index].astro").read_text(encoding="utf-8")
    deck = (DOCS_SITE / "src/pages/status/roadmap/[...index].astro").read_text(encoding="utf-8")
    assert "await roadmap()" in board and 'href="roadmap/"' in board and 'href="../reference/roadmap/"' in board
    assert "await roadmap()" in deck and deck.count('class="roadmap-slide"') == 6
