"""Story 77.1 (HERALD-CAP-69): ``pyforge.herald.gate.roadmap`` in each of its states.

On, a Story status change touches no tracked roadmap file, ``--check`` does not red a stale page, the Pages
build and an on-demand render show the current status. Off, a status change still regenerates the tracked
roadmap (the story's fallback).
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit import ticket_store as kit
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.herald import pages_env

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "meta"))
from pages_astro import DOCS_SITE, apply_derived_statuses, derived_facts_file, needs_node, ts  # noqa: E402

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
GENERATOR = REPO_ROOT / "scripts" / "docs_roadmap.py"
FLAGS_TS = DOCS_SITE / "src" / "lib" / "flags.ts"
_FLAG = "pyforge.herald.gate.roadmap"
flag_provider = make_flag_provider_fixture()

HERALD_BODY = """## Requirements

- HERALD-CAP-1: one thing ships. Success: it ships.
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
                        title="Roadmap epic",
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
    _write(
        root / "docs/foundry/capability-id-map.yaml",
        "schema: pyforge.capability-id-map/v1\nprefixes: []\ncapabilities: []\n",
    )
    _write(root / "docs/map.yaml", "schema_version: 1\npages: []\n")
    return root


def _git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


def _run(root: Path, *args: str, flags: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = None
    if flags is not None:
        import os

        env = {**os.environ, "PYFORGE_FLAGS_PATH": str(flags)}
    return subprocess.run(
        [sys.executable, str(GENERATOR), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )


def _page(root: Path) -> Path:
    return root / "docs/reference/roadmap.md"


def _move_status(root: Path, status: str) -> None:
    plan = next(planning_store.initiative_dir(root, "herald").rglob("*-plan.md"))
    text = plan.read_text(encoding="utf-8")
    plan.write_text(re.sub(r"^status: .*$", f"status: {status}", text, count=1, flags=re.MULTILINE), encoding="utf-8")


def test_the_key_is_the_one_the_tree_declares() -> None:
    tree = json.loads((REPO_ROOT / "src/platform/config/flags.json").read_text(encoding="utf-8"))["flags"][_FLAG]
    assert tree["defaultVariant"] == "on"
    assert tree["metadata"]["owner"] == "herald"
    assert tree["metadata"]["cleanup_by"] == "permanent"
    overlays = json.loads((REPO_ROOT / "src/platform/config/flag-overlays.json").read_text(encoding="utf-8"))
    assert {env: overlays[env][_FLAG] for env in ("dev", "staging", "production")} == {
        "dev": "on",
        "staging": "on",
        "production": "on",
    }


@needs_node
@flag_states("pyforge.herald.gate.roadmap")
def test_each_flag_state_behaves_as_declared(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    """Two states: on, a status change leaves the tracked page untouched and ``--check`` stays 0; off, ``--check``
    reds until the tracked page is regenerated. The Guild export follows the same state."""
    enabled = flag_provider[_FLAG]
    flags = flagd_tree(tmp_path, {_FLAG: "on" if enabled else "off"})
    root = _tree(tmp_path)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    written = _run(root, flags=flags)
    assert written.returncode == 0, written.stderr
    before = _page(root).read_bytes()
    _move_status(root, "blocked")
    checked = _run(root, "--check", flags=flags)
    if enabled:
        assert checked.returncode == 0, checked.stderr
        assert _page(root).read_bytes() == before
        rendered = _run(root, "--render", "-", flags=flags)
        assert rendered.returncode == 0, rendered.stderr
        assert "| herald | 1.1 | status moves |" in rendered.stdout
        assert _page(root).read_bytes() == before
    else:
        assert checked.returncode == 1
        regenerated = _run(root, flags=flags)
        assert regenerated.returncode == 0, regenerated.stderr
        assert _page(root).read_bytes() != before
    env = pages_env.build_env(flags_path=flags)
    assert env["PYFORGE_GATE_ROADMAP"] == ("1" if enabled else "0")
    # Story 77.2: on, nested dossier asserts and deck facts derive; off, the typed/hand-kept fallback stays.
    dossier = yaml.safe_load((REPO_ROOT / "docs-site/src/content/dossier/dossier.yml").read_text(encoding="utf-8"))
    planted = "story:steward/44-3=backlog"
    row = next(
        r
        for section in dossier["sections"]
        for block in section.get("blocks", [])
        if block.get("type") == "table"
        for r in block.get("rows", [])
        if r.get("asserts")
    )
    typed = row["asserts"][0]
    row["asserts"][0] = planted
    rewritten = apply_derived_statuses(dossier, root=REPO_ROOT, gate_on=enabled)
    built = next(
        r
        for section in rewritten["sections"]
        for block in section.get("blocks", [])
        if block.get("type") == "table"
        for r in block.get("rows", [])
        if r.get("asserts")
    )
    tracked = REPO_ROOT / "presentations/pyforge-herald/facts.yaml"
    facts_path = derived_facts_file(REPO_ROOT, "pyforge-herald", gate_on=enabled)
    if enabled:
        assert built["asserts"][0] != planted
        assert built["asserts"][0] == typed or str(built["asserts"][0]).startswith("story:steward/44-3=")
        assert isinstance(facts_path, str)
        derived = yaml.safe_load(Path(facts_path).read_text(encoding="utf-8"))
        emit = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "deck_facts.py"),
                "pyforge-herald",
                "--emit",
                "-",
                "--root",
                str(REPO_ROOT),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        assert emit.returncode == 0, emit.stderr
        assert derived["facts"] == yaml.safe_load(emit.stdout)["facts"]
    else:
        assert built["asserts"][0] == planted
        assert facts_path == str(tracked)


@needs_node
def test_the_pages_export_reaches_the_docs_site(tmp_path: Path) -> None:
    flags = flagd_tree(tmp_path, {_FLAG: "on"})
    env = pages_env.build_env(flags_path=flags)
    on = env["PYFORGE_GATE_ROADMAP"]
    assert ts(FLAGS_TS, f"process.env.PYFORGE_GATE_ROADMAP = {on!r}; return m.gateRoadmap();") is True
    assert ts(FLAGS_TS, "delete process.env.PYFORGE_GATE_ROADMAP; return m.gateRoadmap();") is True
    assert ts(FLAGS_TS, "process.env.PYFORGE_GATE_ROADMAP = '0'; return m.gateRoadmap();") is False
