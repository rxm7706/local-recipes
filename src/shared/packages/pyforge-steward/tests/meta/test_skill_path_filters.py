"""Steward Story 164.11 (STEWRD-CAP-191, STEWRD-CAP-175): no filter names a path below a harness skill link.

Since Story 164.9 every skill is a real folder under ``.agents/skills/`` and the harness folders ``.claude/skills/``
and ``.devin/skills/`` hold one link per skill. git tracks nothing below a link, so a filter written below one
(``.claude/skills/conda-forge-expert/**``) never sees a change to the skill. This module reads every filter the estate
keeps on a path: each workflow's ``on.<event>.paths`` and ``paths-ignore`` lists, the live-path arrays of
``pyforge-station-tests.yml``, each initiative's ``surface`` and ``surface-drift-exclude`` globs and each station's
``marshal-policy.toml`` (the spec-surface allowlist is read by ``tests/scripts/test_spec_surface_allowlist_skill_lines.py``,
which runs on every pull request). A filter may name a harness folder or a harness link, since a changed
link changes what the harness loads; it may not name a path below one. A workflow list that fires on a harness link
fires on the skill's real folder too.

The program store's lines wait on the Stories that own them (``WAITING``); an entry whose file no longer names such a
path fails, so the list only shrinks.
"""

from __future__ import annotations

import os
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
import yaml

from pyforge.steward import preflight_ci

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
WORKFLOWS = REPO_ROOT / ".github" / "workflows"
STATION_TESTS = WORKFLOWS / "pyforge-station-tests.yml"
STORE = "_bmad-output/program-pyforge/tickets"
CLAUDE_SKILLS = REPO_ROOT / ".claude" / "skills"
#: Devin's folder holds a link of the same name for each skill (Story 164.9's layout, held by skill-lock-check).
OTHER_HARNESS_SKILL_FOLDERS = (".devin/skills",)
REAL_SKILL_FOLDER = ".agents/skills"

#: A path below a harness link: the folder, one segment (the link), a slash and more.
BELOW_A_LINK = re.compile(r"(?<![\w.-])\.(?:claude|devin)/skills/[^/\s,\[\]\"'`]+/")

#: Store files that still name a path below a link, each with the Story that re-points it. Never grows.
WAITING: dict[str, str] = {
    f"{STORE}/initiative-pyforge-marshal/marshal-policy.toml": "marshal Story 139.21",
    f"{STORE}/initiative-pyforge-marshal/initiative-pyforge-marshal.md": "marshal Story 139.21",
    f"{STORE}/initiative-pyforge-scribe/initiative-pyforge-scribe.md": "scribe Story 44.11",
}

_ARRAY = re.compile(r"^[ \t]*(\w+)_paths=\(\n(.*?)^[ \t]*\)[ \t]*$", re.MULTILINE | re.DOTALL)


def below_a_link(entries: list[str]) -> list[str]:
    """The entries that name a path below a harness skill link."""
    return [entry for entry in entries if BELOW_A_LINK.search(entry)]


def _trigger(document: dict) -> dict:
    on = document.get("on", document.get(True))  # PyYAML reads a bare `on:` key as True
    return on if isinstance(on, dict) else {}


def workflow_lists(path: Path) -> Iterator[tuple[str, list[str]]]:
    """``(name, entries)`` for each path filter of one workflow, and each live-path array of the station tests."""
    text = path.read_text(encoding="utf-8")
    for event, block in _trigger(yaml.safe_load(text) or {}).items():
        for key in ("paths", "paths-ignore"):
            if isinstance(block, dict) and isinstance(block.get(key), list):
                yield f"on.{event}.{key}", [str(entry) for entry in block[key]]
    for match in _ARRAY.finditer(text):
        yield f"{match.group(1)}_paths", match.group(2).split()


def frontmatter_surface_lines(text: str) -> list[str]:
    """The lines of an initiative's ``surface`` and ``surface-drift-exclude`` maps."""
    head = text.split("\n---", 1)[0] if text.startswith("---") else ""
    lines, inside = [], False
    for line in head.splitlines()[1:]:
        if not line.startswith((" ", "\t")):
            inside = line.split(":", 1)[0] in ("surface", "surface-drift-exclude")
            continue
        if inside:
            lines.append(line)
    return lines


def store_findings() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for initiative in sorted((REPO_ROOT / STORE).glob("initiative-pyforge-*")):
        policy = initiative / "marshal-policy.toml"
        ticket = initiative / f"{initiative.name}.md"
        if policy.is_file():
            hits = below_a_link(policy.read_text(encoding="utf-8").splitlines())
            if hits:
                found[policy.relative_to(REPO_ROOT).as_posix()] = hits
        if ticket.is_file():
            hits = below_a_link(frontmatter_surface_lines(ticket.read_text(encoding="utf-8")))
            if hits:
                found[ticket.relative_to(REPO_ROOT).as_posix()] = hits
    return found


def tree_findings() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for workflow in sorted(WORKFLOWS.glob("*.y*ml")):
        for name, entries in workflow_lists(workflow):
            for entry in below_a_link(entries):
                found.setdefault(workflow.relative_to(REPO_ROOT).as_posix(), []).append(f"{name}: {entry}")
    return found


def test_no_workflow_filter_names_a_path_below_a_harness_link() -> None:
    assert tree_findings() == {}


def test_no_store_filter_names_a_path_below_a_harness_link_but_the_waiting_ones() -> None:
    found = store_findings()
    assert {path: hits for path, hits in found.items() if path not in WAITING} == {}
    stale = sorted(path for path in WAITING if path not in found)
    assert not stale, f"these files name no path below a harness link any more; drop them from WAITING: {stale}"


def _harness_links() -> dict[str, str]:
    """Each harness link, with a file under the real folder it points at (or the file itself)."""
    links: dict[str, str] = {}
    for link in sorted(CLAUDE_SKILLS.iterdir()):
        if not link.is_symlink():
            continue
        target = Path(os.path.normpath(link.parent / os.readlink(link)))
        if target.is_dir():
            files = sorted(p for p in target.rglob("*") if p.is_file())
            skill_md = target / "SKILL.md"
            target = skill_md if skill_md.is_file() else files[0]
        real = target.relative_to(REPO_ROOT).as_posix()
        links[link.relative_to(REPO_ROOT).as_posix()] = real
        for folder in OTHER_HARNESS_SKILL_FOLDERS:
            links[f"{folder}/{link.name}"] = real
    return links


def link_without_real_tree(patterns: list[str], links: dict[str, str]) -> list[str]:
    """The harness links a filter fires on whose real folder it does not fire on."""
    return [
        f"{link} (and not {real})"
        for link, real in links.items()
        if preflight_ci.filter_matches(patterns, link) and not preflight_ci.filter_matches(patterns, real)
    ]


def test_a_workflow_that_fires_on_a_harness_link_fires_on_the_real_folder() -> None:
    links = _harness_links()
    assert len(links) > 200, f"only {len(links)} harness links found: the link read went blind"
    assert all(real.startswith(f"{REAL_SKILL_FOLDER}/") for real in links.values())
    missing: dict[str, list[str]] = {}
    for workflow in sorted(WORKFLOWS.glob("*.y*ml")):
        for name, entries in workflow_lists(workflow):
            if name.startswith("on.") and name.endswith(".paths"):
                gaps = link_without_real_tree(entries, links)
                if gaps:
                    missing[f"{workflow.name} {name}"] = gaps[:3]
    assert missing == {}


@pytest.mark.parametrize(
    ("entry", "below"),
    [
        (".claude/skills/conda-forge-expert/**", True),
        (".claude/skills/pyforge-*/**", True),
        (".devin/skills/bmad-build/SKILL.md", True),
        ('  ".claude/skills/conda-forge-expert/SKILL.md",', True),
        ("  # its retro is under .claude/skills/conda-forge-expert/** above", True),
        (".claude/skills/conda-forge-expert", False),
        (".claude/skills/**", False),
        (".claude/skills", False),
        (".claude/**", False),
        (".devin/skills/**", False),
        (".agents/skills/conda-forge-expert/**", False),
    ],
)
def test_a_planted_filter_below_a_harness_link_is_found(entry: str, below: bool) -> None:
    assert bool(below_a_link([entry])) is below


def test_a_planted_list_that_fires_on_the_link_alone_is_found() -> None:
    links = {".claude/skills/conda-forge-expert": ".agents/skills/conda-forge-expert/SKILL.md"}
    assert link_without_real_tree([".claude/**"], links) == [
        ".claude/skills/conda-forge-expert (and not .agents/skills/conda-forge-expert/SKILL.md)"
    ]
    assert link_without_real_tree([".claude/**", ".agents/skills/**"], links) == []


#: The harness-link entries the pip-install workflow's two filters keep, so a change to a station skill's link or to a
#: persona's link still runs the job (DW-steward-164-11-2).
PIP_INSTALL = WORKFLOWS / "pyforge-pip-install.yml"
PIP_INSTALL_LINK_ENTRIES = (".claude/skills/pyforge-*", ".claude/skills/bmad-agent-*")


def pip_install_missing_link_entries(path: Path) -> dict[str, list[str]]:
    """For each of the workflow's `push` and `pull_request` path filters, the harness-link entries it lacks."""
    lists = dict(workflow_lists(path))
    return {
        name: [entry for entry in PIP_INSTALL_LINK_ENTRIES if entry not in lists.get(name, [])]
        for name in ("on.push.paths", "on.pull_request.paths")
    }


def test_the_pip_install_filters_keep_both_harness_link_entries() -> None:
    assert pip_install_missing_link_entries(PIP_INSTALL) == {"on.push.paths": [], "on.pull_request.paths": []}
