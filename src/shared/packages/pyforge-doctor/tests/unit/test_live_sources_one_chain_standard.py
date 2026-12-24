"""Doctor Story 89.3 (CHNSTN-CAP-9) -- the paths, skills and scripts the chain standard names resolve here.

``CHAIN-STANDARD.md``, a companion of the guild initiative, says it wins over any artifact that disagrees with it, so a
path, skill or script it names has to exist, and its drawing of the planning tree has to be the tree. These tests read
the page and this checkout.
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

import pytest
from pyforge.core import planning_store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-doctor-live-test).
pytestmark = pytest.mark.live_tree

_STANDARD = "one-chain-per-station/CHAIN-STANDARD.md"

#: Names the page mentions as history, each with the section that mentions it. The first test below fails when the
#: page names a path, skill or script that does not resolve and is not a row here, and when a row here resolves or
#: has left the page.
_HISTORY: dict[str, str] = {
    "docs/specs/": "§§ 0 and 11: the legacy intake tier, retired",
    "docs/dreams/archive/": "§ 11: folded into the one archive home",
    "spec-archive/": "§ 11: folded into the one archive home",
    "docs/dreams/foo.md": "§ 11: an example name of the structure-preserving move",
    "archive/docs/dreams/foo.md": "§ 11: the same example's archived name",
}

_FENCE_RE = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)
_SPAN_RE = re.compile(r"`([^`]+)`")
_PLACEHOLDER_RE = re.compile(r"<[^<>]*>")
_SKILL_RE = re.compile(r"(?:bmad|bmod|skf)-[a-z0-9-]+")
_PIXI_TASK_RE = re.compile(r"^\[(?:feature\.[^.]+\.)?tasks\.([A-Za-z0-9._-]+)\]", re.M)
_SUFFIXES = (".md", ".py", ".toml", ".json", ".yaml", ".yml", ".lock", ".sh", ".cfg", ".txt")
#: A ``:12`` line number or a ``::name`` after a file name.
_TAIL_RE = re.compile(r"(::[A-Za-z_]\w*|:\d+)$")
#: A word that holds a ``/``, starts with one of these and ends in no file suffix is no path: a URL route, a git ref,
#: a repository name, a branch name.
_NOT_A_PATH = ("/", "refs/", "rxm7706/", "fold/")


def _live_root() -> Path:
    """This repository's root, resolved when a test runs."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def _page() -> str:
    return (planning_store.initiative_dir(_live_root(), "guild") / _STANDARD).read_text(encoding="utf-8")


def _words(page: str) -> set[str]:
    """Each word of each inline code span and each fenced block, a ``<...>`` placeholder read as ``*``."""
    chunks = _SPAN_RE.findall(_FENCE_RE.sub("", page)) + _FENCE_RE.findall(page)
    out: set[str] = set()
    for chunk in chunks:
        for word in _PLACEHOLDER_RE.sub("*", chunk).split():
            out.add(word.lstrip("([\"'").rstrip(".,;:)]\"'"))
    return out


def _ignored_by_git(root: Path, pattern: str) -> bool:
    """A Tier-3 path is gitignored and absent from a clean checkout by design."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    argv = ["git", "-C", str(root), "check-ignore", "-q", pattern.replace("*", "x")]
    return subprocess.run(argv, env=env, check=False).returncode == 0


def _path_exists(root: Path, word: str) -> bool:
    """A word that starts at a top-level entry is read from the root; any other name is one the planning store, the
    docs, the scripts or the BMAD install holds. A name that ends in ``/`` is a folder. A file inside an
    ``archive-v6/`` copy counts when the name says ``archive-v6``, and is skipped otherwise."""
    pattern = word.rstrip("/")
    if pattern.startswith("/"):
        return False  # an absolute file name is no file of this checkout

    def _is_it(hit: Path) -> bool:
        return hit.is_dir() if word.endswith("/") else hit.exists()

    if any(_is_it(hit) for hit in root.glob(pattern)):
        return True
    if "implementation-artifacts/" in word:
        return _ignored_by_git(root, word)
    if "/" in pattern and (root / pattern.split("/", 1)[0]).exists():
        return False
    store = planning_store.store_root(root)
    return any(
        _is_it(hit) and ("archive-v6" in word or "archive-v6" not in hit.relative_to(base).parts[:-1])
        for base in (store, root / "docs", root / "scripts", root / "_bmad")
        for hit in base.glob(f"**/{pattern}")
    )


def _skill_exists(root: Path, name: str, tasks: set[str]) -> bool:
    """A ``bmad-*`` name is a skill of the one real tree, or a detector whose pixi task it names."""
    return (root / ".agents" / "skills" / name / "SKILL.md").is_file() or bool({name, f"{name}-check"} & tasks)


def _gone(root: Path, words: set[str]) -> set[str]:
    tasks = set(_PIXI_TASK_RE.findall((root / "pixi.toml").read_text(encoding="utf-8")))
    gone: set[str] = set()
    for word in words:
        path = _TAIL_RE.sub("", word)
        is_file = path.endswith(_SUFFIXES)
        if "://" in word or (word.startswith(_NOT_A_PATH) and not is_file):
            continue
        if _SKILL_RE.fullmatch(word):
            if not _skill_exists(root, word, tasks):
                gone.add(word)
        elif ("/" in word or is_file) and not _path_exists(root, path):
            gone.add(word)
    return gone


def test_each_path_skill_and_script_the_standard_names_exists() -> None:
    gone = _gone(_live_root(), _words(_page()))
    assert sorted(gone - set(_HISTORY)) == [], "the chain standard names what the tree does not hold"
    assert sorted(set(_HISTORY) - gone) == [], "a history row the page no longer needs: remove it"


@pytest.mark.parametrize(
    "name",
    ["nope.cfg", "nope.txt", "/etc/nope.md", "rxm7706/nope.md", "fold/nope.md", "promote_nope.py:12", "nope.py::func"],
)
def test_a_planted_name_that_resolves_to_nothing_is_reported(name: str) -> None:
    assert _gone(_live_root(), _words(f"Probe: `{name}`")) == {name}


def test_the_standard_names_no_v6_spec_skill_switch_script_or_prd_override() -> None:
    page = _page()
    assert [name for name in ("bmad-spec", "bmad-switch", "bmad-prd") if name in page] == []


def test_the_drawn_planning_tree_is_the_tree_the_repository_holds() -> None:
    """Section 1's drawing, read by indentation: each line's first word is a path under the last folder above it."""
    root = _live_root()
    section = _page().split("## 1. The hierarchy", 1)[1].split("\n## 2. ", 1)[0]
    stack: list[tuple[int, str]] = []
    drawn: list[str] = []
    for line in _FENCE_RE.search(section).group(1).splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        while stack and stack[-1][0] >= indent:
            stack.pop()
        name = line.split()[0]
        path = (stack[-1][1] if stack else "") + _PLACEHOLDER_RE.sub("*", name)
        if name.endswith("/"):
            stack.append((indent, path))
        drawn.append(path)

    assert [path for path in drawn if not _path_exists(root, path)] == []

    store = planning_store.store_root(root).relative_to(root).as_posix()
    station = f"{store}/tickets/initiative-pyforge-*"
    story = f"{station}/tickets/epic-*/tickets"
    kinds = {
        f"{store}/program-pyforge.md",
        f"{store}/tickets/tickets.toml",
        f"{station}/initiative-pyforge-*.md",
        f"{station}/.memlog.md",
        f"{station}/capabilities-pyforge-*/capabilities-pyforge-*.md",
        f"{station}/deferred-work-ledger.md",
        f"{station}/tickets/tickets.toml",
        f"{station}/tickets/epic-*/epic-*.md",
        f"{story}/tickets.toml",
        f"{story}/story-*.md",
        f"{story}/story-*-plan.md",
        f"{story}/story-*-result.md",
    }
    assert sorted(kinds - set(drawn)) == [], "the drawing leaves out a kind of file the tree holds"
