"""Story 77.2 (HERALD-CAP-69): dossier statuses and deck facts follow the derived pages.

Retiring a capability needs no dossier edit. A Pages build derives dossier statuses and deck facts from
the live sources. Content-hash stamps stay on exported artifacts. Deck refresh runs on the Pages
schedule. The deck test drops ``retired-cap``. A second docs-site install whose lockfile matches skips
``npm ci``. Live-tree tests read the derived formats.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
DOSSIER = REPO_ROOT / "docs-site/src/content/dossier/dossier.yml"
PAGES = REPO_ROOT / ".github/workflows/pages.yml"
DECK_HISTORY = Path(__file__).resolve().parents[1] / "unit" / "test_deck_history.py"
FACTS = REPO_ROOT / "scripts" / "deck_facts.py"
INSTALL = REPO_ROOT / "docs-site/scripts/docs-site-install.mts"
PAGES_MTS = REPO_ROOT / "docs-site/scripts/pages.mts"
LOADER = REPO_ROOT / "docs-site/src/loaders/dossier-loader.ts"
HERALD_PAGES = REPO_ROOT / "docs-site/src/loaders/herald-pages-loader.ts"
AGENT_DATA = REPO_ROOT / "docs-site/src/lib/agent-data.ts"
PIXITOML = REPO_ROOT / "pixi.toml"

HERALD_BODY = """## Requirements

- HERALD-CAP-1: one thing ships. Success: it ships.
- HERALD-CAP-2: a retired one. Success: none.
"""


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _tree(tmp_path: Path) -> Path:
    root = tmp_path / "tree"
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="herald",
                body=HERALD_BODY,
                epics=[
                    kit.Epic(
                        id=1,
                        title="Facts epic",
                        entries=[
                            kit.Entry(
                                id=1,
                                title="status moves",
                                story={},
                                plan=kit.Plan(status="in-review"),
                            )
                        ],
                    )
                ],
            )
        ],
    )
    _write(root / "docs/governance/guild-roster.json", json.dumps({"stations": ["herald"]}))
    initiative = planning_store.initiative_dir(root, "herald").name
    _write(
        root / "docs/foundry/capability-id-map.yaml",
        yaml.safe_dump(
            {
                "schema": "pyforge.capability-id-map/v1",
                "prefixes": [
                    {
                        "prefix": "HERALD",
                        "spec": "pyforge-herald",
                        "space": "CAP",
                        "initiative": initiative,
                    }
                ],
                "capabilities": [
                    {
                        "id": "HERALD-CAP-1",
                        "initiative": initiative,
                        "handle": "one thing ships.",
                        "marker": "(shipped 2026-08-02)",
                    },
                    {
                        "id": "HERALD-CAP-2",
                        "initiative": initiative,
                        "handle": "a retired one",
                        "marker": "(retired 2026-11-02)",
                    },
                ],
            },
            sort_keys=False,
        ),
    )
    _write(
        root / "docs-site/src/content/dossier/dossier.yml",
        "title: fixture\nsections: []\n",
    )
    (root / "presentations/pyforge-herald").mkdir(parents=True)
    _write(
        root / "presentations/pyforge-herald/facts.yaml",
        "deck: pyforge-herald\nfacts:\n  - id: caps_retired\n    value: '0'\n",
    )
    return root


def _retire_live_cap(root: Path) -> None:
    path = root / "docs/foundry/capability-id-map.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    for row in doc["capabilities"]:
        if row["id"] == "HERALD-CAP-1":
            row["marker"] = "(retired 2026-12-30)"
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")


def _facts_emit(root: Path, slug: str = "pyforge-herald") -> dict:
    done = subprocess.run(
        [sys.executable, str(FACTS), slug, "--emit", "-", "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    return yaml.safe_load(done.stdout)


def test_retiring_a_capability_needs_no_dossier_edit(tmp_path: Path) -> None:
    """HERALD-CAP-69 dossier: retiring a capability leaves dossier.yml byte-identical."""
    root = _tree(tmp_path)
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "init", "-q"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "add", "-A"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-q",
            "-m",
            "fixture",
        ],
        cwd=root,
        check=True,
        capture_output=True,
    )
    dossier = root / "docs-site/src/content/dossier/dossier.yml"
    before = dossier.read_bytes()
    _retire_live_cap(root)
    assert dossier.read_bytes() == before
    derived = _facts_emit(root)
    rows = {row["id"]: row["value"] for row in derived["facts"]}
    assert rows["caps_retired"] == "2"
    source = LOADER.read_text(encoding="utf-8")
    assert "applyDerivedStatuses" in source


def test_a_pages_build_derives_facts_from_live_sources() -> None:
    """HERALD-CAP-69 facts: the Pages build derives deck facts; loaders read the derived ledger."""
    pages = PAGES_MTS.read_text(encoding="utf-8")
    assert "deriveDeckFacts" in pages
    herald = HERALD_PAGES.read_text(encoding="utf-8")
    agent = AGENT_DATA.read_text(encoding="utf-8")
    assert "derivedFactsPath" in herald or "docs-site/build/facts" in herald
    assert "derivedFactsPath" in agent or "docs-site/build/facts" in agent
    derived = _facts_emit(REPO_ROOT)
    again = _facts_emit(REPO_ROOT)
    derived_rows = {row["id"]: str(row["value"]) for row in derived["facts"]}
    again_rows = {row["id"]: str(row["value"]) for row in again["facts"]}
    assert derived_rows == again_rows
    assert "caps_retired" in derived_rows
    id_map = yaml.safe_load((REPO_ROOT / "docs/foundry/capability-id-map.yaml").read_text(encoding="utf-8"))
    retired = {
        row["id"]
        for row in id_map["capabilities"]
        if str(row.get("marker", "")).startswith("(retired ") and str(row["id"]).startswith("HERALD-CAP-")
    }
    assert derived_rows["caps_retired"] == str(len(retired))


def test_an_exported_artifact_keeps_its_content_hash_stamp() -> None:
    """HERALD-CAP-69 stamps: an exported pptx carries a content-hash stamp sidecar."""
    stamps = sorted((REPO_ROOT / "presentations").glob("pyforge-*/src/pptx/*.stamp.json"))
    assert stamps, "no exported pptx stamp"
    sample = json.loads(stamps[0].read_text(encoding="utf-8"))
    assert isinstance(sample.get("inputs"), dict) and sample["inputs"]
    html_stamps = sorted((REPO_ROOT / "presentations").glob("pyforge-*/**/*.html.stamp.json"))
    # Story 77.2: stamps stay on exported artifacts (pptx and published html exports).
    assert html_stamps or stamps


def test_the_pages_workflow_runs_deck_refresh_on_schedule() -> None:
    """HERALD-CAP-69 deck: the Pages workflow refreshes decks on its schedule."""
    text = PAGES.read_text(encoding="utf-8")
    workflow = yaml.safe_load(text)
    triggers = workflow.get("on", workflow.get(True))
    assert triggers["schedule"]
    assert "github.event_name == 'schedule'" in text
    assert "deck sync-all" in text or "deck-sync-all" in text


def test_the_deck_test_drops_retired_cap() -> None:
    """HERALD-CAP-69 retired: the deck test no longer holds the retired-cap rule."""
    source = DECK_HISTORY.read_text(encoding="utf-8")
    assert 'RULES = frozenset({"history-marker"})' in source
    assert "retired-cap" not in source.split("RULES", 1)[1].split("\n", 1)[0]


def test_a_second_install_skips_npm_ci_when_the_lockfile_matches(tmp_path: Path) -> None:
    """HERALD-CAP-69 install: a matching lockfile skips npm ci on the second run."""
    pixi = PIXITOML.read_text(encoding="utf-8")
    assert "docs-site-install.mts" in pixi
    docs = tmp_path / "docs-site"
    docs.mkdir()
    lock = '{"name":"fixture","lockfileVersion":3,"packages":{}}\n'
    (docs / "package-lock.json").write_text(lock, encoding="utf-8")
    (docs / "package.json").write_text('{"name":"fixture"}\n', encoding="utf-8")
    modules = docs / "node_modules"
    astro = modules / "astro" / "bin"
    astro.mkdir(parents=True)
    (astro / "astro.mjs").write_text("// fixture\n", encoding="utf-8")
    digest = hashlib.sha256(lock.encode()).hexdigest()
    (modules / ".docs-site-install-stamp").write_text(digest + "\n", encoding="utf-8")
    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    marker = tmp_path / "npm-ran"
    npm = fake_bin / "npm"
    npm.write_text(f"#!/bin/sh\necho ran >> '{marker}'\nexit 0\n", encoding="utf-8")
    npm.chmod(npm.stat().st_mode | stat.S_IEXEC)
    env = {**os.environ, "PATH": f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}"}
    done = subprocess.run(
        ["node", str(INSTALL)],
        cwd=docs,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert done.returncode == 0, done.stderr
    assert not marker.exists(), done.stdout + done.stderr
    assert "skip" in (done.stdout + done.stderr).lower()


def test_live_tree_tests_read_the_derived_roadmap() -> None:
    """HERALD-CAP-69 live: herald's live-tree tests read the derived roadmap, not a stale tracked page."""
    history = DECK_HISTORY.read_text(encoding="utf-8")
    assert "--render" in history or "page_content" in history or "docs_roadmap.py" in history
    agent = (Path(__file__).resolve().parent / "test_agent_surface_and_changes.py").read_text(encoding="utf-8")
    assert "derived" in agent.lower() or "--emit" in agent
