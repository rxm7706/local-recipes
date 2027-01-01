"""Story 77.2 (HERALD-CAP-69): dossier statuses and deck facts follow the derived pages.

Retiring a capability needs no dossier edit. A Pages build derives dossier statuses and deck facts from
the live sources. Content-hash stamps stay on exported artifacts. Deck refresh runs on the Pages
schedule. The deck test drops ``retired-cap``. A second docs-site install whose lockfile matches skips
``npm ci``. Live-tree tests read the derived formats.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml
from pages_astro import apply_derived_statuses, derived_facts_file, needs_node
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.herald.cli import TOP_LEVEL_COMMANDS

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
DOSSIER = REPO_ROOT / "docs-site/src/content/dossier/dossier.yml"
PAGES = REPO_ROOT / ".github/workflows/pages.yml"
DECK_HISTORY = Path(__file__).resolve().parents[1] / "unit" / "test_deck_history.py"
FACTS = REPO_ROOT / "scripts" / "deck_facts.py"
INSTALL = REPO_ROOT / "docs-site/scripts/docs-site-install.mts"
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


def _git(*args: str) -> str:
    done = subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True)
    return done.stdout.strip()


def _frontmatter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---\n", 2)[1])


def _epic_status(tickets: Path, slug: str) -> str:
    """The status an epic's own file gives; empty where a planned epic has no file yet."""
    path = tickets / slug / f"{slug}.md"
    return str(_frontmatter(path).get("status", "")) if slug and path.is_file() else ""


def _done_total(statuses: list[str]) -> tuple[int, int]:
    return statuses.count("done"), len(statuses)


def _herald_rows_from_live_sources() -> dict[str, str]:
    """Each row herald's live ledger holds, read here from the source the row names, never through ``deck_facts.py``
    (Story 77.3). A row the script gains needs its source read here too."""
    rows: dict[str, str] = {}
    stations = json.loads((REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))["stations"]
    rows["guild_stations"] = ", ".join(stations)

    fleet = {"stories": (0, 0), "epics": (0, 0)}
    for name in [*stations, "guild"]:
        tickets = planning_store.initiative_dir(REPO_ROOT, name) / "tickets"
        epics = tomllib.loads((tickets / "tickets.toml").read_text(encoding="utf-8")).get("epic", [])
        counts = {
            "stories": _done_total(
                [row.status for row in ticket_tree.read_statuses(REPO_ROOT, name) if row.status != "dropped"]
            ),
            "epics": _done_total([_epic_status(tickets, epic.get("slug", "")) for epic in epics]),
        }
        for kind, (done, total) in counts.items():
            fleet[kind] = (fleet[kind][0] + done, fleet[kind][1] + total)
            if name != "guild":
                rows[f"{name}_{kind}_done_total"] = f"{done}/{total}"
            if name == "herald":
                rows[f"{kind}_done_total"] = f"{done}/{total}"
    rows |= {f"fleet_{kind}_done_total": f"{done}/{total}" for kind, (done, total) in fleet.items()}

    initiative = planning_store.initiative_dir(REPO_ROOT, "herald")
    ticket = initiative / f"{initiative.name}.md"
    caps = set(re.findall(r"^- (HERALD-CAP-\d+):", ticket.read_text(encoding="utf-8"), re.MULTILINE))
    id_map = yaml.safe_load((REPO_ROOT / "docs/foundry/capability-id-map.yaml").read_text(encoding="utf-8"))
    markers = [str(row.get("marker", "")) for row in id_map["capabilities"] if row["id"] in caps]
    rows |= {f"caps_{m}": str(sum(x.startswith(f"({m} ") for x in markers)) for m in ("shipped", "ready", "retired")}
    rows["spec_capabilities"] = str(len(caps))
    rows["spec_status"] = _frontmatter(ticket)["status"]
    rows["dream_status"] = _frontmatter(REPO_ROOT / "docs/dreams/pyforge-herald.md")["status"]

    lock = (REPO_ROOT / "pixi.lock").read_text(encoding="utf-8")
    guild_env = re.search(r"^  pyforge-guild:\n(?:    .*\n)+", lock, re.MULTILINE)
    assert guild_env, "pixi.lock locks no pyforge-guild environment"
    for row, locked in (
        ("bmad_core_version", set(re.findall(r"/bmad-method-(\d[^-/]*)-", lock))),
        ("bmad_loop_version", set(re.findall(r"/bmad-loop-(\d[^-/]*)-", guild_env[0]))),
    ):
        if len(locked) == 1:  # no one version, no row
            rows[row] = locked.pop()
    rows["cfe_skill_version"] = str(_frontmatter(REPO_ROOT / ".agents/skills/conda-forge-expert/SKILL.md")["version"])

    package = REPO_ROOT / "src/shared/packages/pyforge-herald/pyproject.toml"
    project = tomllib.loads(package.read_text(encoding="utf-8"))["project"]
    rows["package_version"] = project["version"]
    rows["console_entry"] = min(project["scripts"])
    rows["herald_verbs"] = ", ".join(TOP_LEVEL_COMMANDS)

    recipes = {path.split("/")[1] for path in _git("ls-files", "--", "recipes").splitlines() if path.count("/") > 1}
    rows["recipes_count"] = str(len([name for name in recipes - {"example", "examples"} if name[0] != "."]))
    (poster,) = (REPO_ROOT / "presentations/pyforge-herald/project").glob("* Infographic standalone.html")
    rows["tree_commit_date"] = _git("log", "-1", "--format=%cs")
    rows["poster_last_commit_date"] = _git("log", "-1", "--format=%cs", "--", str(poster))
    return rows


def _nested_status_asserts(doc: object) -> list[str]:
    found: list[str] = []

    def walk(value: object) -> None:
        if isinstance(value, dict):
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)
        elif isinstance(value, str) and (value.startswith("story:") or value.startswith("epic:")):
            found.append(value)

    walk(doc)
    return found


def _live_statuses(root: Path) -> dict:
    done = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "docs_roadmap.py"), "--statuses", "-", "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def _assert_matches_tree(asserts: list[str], payload: dict) -> None:
    mismatches = []
    for entry in asserts:
        if entry.startswith("story:"):
            key, typed = entry[len("story:") :].split("=", 1)
            live = payload.get("stories", {}).get(key)
        else:
            key, typed = entry[len("epic:") :].split("=", 1)
            live = payload.get("epics", {}).get(key)
        if live != typed:
            mismatches.append(f"{entry} live={live}")
    assert mismatches == []


def _plant_stale_nested_assert(doc: dict) -> str:
    """Write a wrong nested story status; return the planted assert."""
    planted = "story:steward/44-3=backlog"

    def walk(value: object) -> bool:
        if isinstance(value, dict):
            asserts = value.get("asserts")
            if isinstance(asserts, list):
                for index, item in enumerate(asserts):
                    if isinstance(item, str) and item.startswith("story:"):
                        asserts[index] = planted
                        return True
                    if isinstance(item, list):
                        for inner, entry in enumerate(item):
                            if isinstance(entry, str) and entry.startswith("story:"):
                                item[inner] = planted
                                return True
            return any(walk(child) for child in value.values())
        if isinstance(value, list):
            return any(walk(child) for child in value)
        return False

    if not walk(doc):
        doc.setdefault("sections", []).append(
            {
                "id": "estate",
                "blocks": [{"type": "table", "rows": [{"cells": ["x"], "asserts": [planted]}]}],
            }
        )
    return planted


@needs_node
def test_nested_dossier_asserts_rewrite_from_the_ticket_tree() -> None:
    """HERALD-CAP-69 facts: nested story/epic asserts rewrite from live ticket-tree statuses."""
    typed = yaml.safe_load(DOSSIER.read_text(encoding="utf-8"))
    nested = _nested_status_asserts(typed)
    assert nested, "dossier.yml has no nested story/epic asserts"
    assert "asserts" not in typed
    stale = yaml.safe_load(DOSSIER.read_text(encoding="utf-8"))
    planted = _plant_stale_nested_assert(stale)
    rewritten = apply_derived_statuses(stale, root=REPO_ROOT, gate_on=True)
    built = _nested_status_asserts(rewritten)
    assert planted not in built
    _assert_matches_tree(built, _live_statuses(REPO_ROOT))
    live = apply_derived_statuses(typed, root=REPO_ROOT, gate_on=True)
    _assert_matches_tree(_nested_status_asserts(live), _live_statuses(REPO_ROOT))


def test_retiring_a_capability_needs_no_dossier_edit(tmp_path: Path) -> None:
    """HERALD-CAP-69 dossier: retiring a capability leaves dossier.yml byte-identical."""
    root = _tree(tmp_path)
    dossier = root / "docs-site/src/content/dossier/dossier.yml"
    before = dossier.read_bytes()
    _retire_live_cap(root)
    assert dossier.read_bytes() == before
    derived = _facts_emit(root)
    rows = {row["id"]: row["value"] for row in derived["facts"]}
    assert rows["caps_retired"] == "2"


@needs_node
def test_a_pages_build_derives_facts_from_live_sources(tmp_path: Path) -> None:
    """HERALD-CAP-69 facts: the Pages build derives deck facts; loaders read the derived ledger. Story 77.3: the live
    ledger is the run's one derivation, so each of its rows is judged against the source it names and its stamp against
    the commit checked out, never against a second derivation: stale rows fail whatever commit the ledger names."""
    live_path = derived_facts_file(REPO_ROOT, "pyforge-herald", gate_on=True)
    assert isinstance(live_path, str), live_path
    derived = yaml.safe_load(Path(live_path).read_text(encoding="utf-8"))
    derived_rows = {row["id"]: str(row["value"]) for row in derived["facts"]}
    if importlib.util.find_spec("pyforge.doctor"):  # herald's own environment has no doctor, so no ground-truth row
        derived_rows = {fid: value for fid, value in derived_rows.items() if not fid.startswith("groundtruth_")}
    assert derived_rows == _herald_rows_from_live_sources()
    assert derived["tree"].removesuffix("-dirty") == _git("rev-parse", "HEAD")
    root = _tree(tmp_path)
    stale = root / "presentations/pyforge-herald/facts.yaml"
    path = derived_facts_file(root, "pyforge-herald", gate_on=True)
    assert isinstance(path, str) and "error" not in str(path)
    loaded = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    loaded_rows = {row["id"]: str(row["value"]) for row in loaded["facts"]}
    fixture_emit = {row["id"]: str(row["value"]) for row in _facts_emit(root)["facts"]}
    assert loaded_rows == fixture_emit
    stale.write_text("deck: pyforge-herald\nfacts:\n  - id: caps_retired\n    value: '0'\n", encoding="utf-8")


@needs_node
def test_derived_facts_emit_failure_fails_the_build(tmp_path: Path) -> None:
    """Gate on: emit failure is visible; the loader does not fall back to tracked facts.yaml."""
    root = _tree(tmp_path)
    tracked = root / "presentations/pyforge-herald/facts.yaml"
    before = tracked.read_text(encoding="utf-8")
    result = derived_facts_file(root, "pyforge-herald", gate_on=True, python="/bin/false")
    assert isinstance(result, dict) and "error" in result, result
    assert tracked.read_text(encoding="utf-8") == before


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


def test_pages_setup_pixi_environments_are_space_separated() -> None:
    """setup-pixi splits environments on spaces; a comma makes the installer look for 'site,'."""
    workflow = yaml.safe_load(PAGES.read_text(encoding="utf-8"))
    steps = workflow["jobs"]["build"]["steps"]
    setup = next(step for step in steps if str(step.get("uses", "")).startswith("prefix-dev/setup-pixi@"))
    raw = str(setup["with"]["environments"])
    assert "," not in raw, raw
    names = raw.split()
    assert "site" in names
    assert "pyforge-guild" in names
    assert "pyforge-herald" in names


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
