"""Doctor Story 95.1 (DOCTOR-CAP-123): bookkeeping memlog writes go to per-Story files.

This module loads the checkout's ``scripts/memlog.py``, so it runs in the
live-tree half. WHILE ``pyforge.doctor.parallel_planning`` is on, a bookkeeping
write lands in ``story-<slug>-bookkeeping.md``. WHILE the flag is off, the shared
memlog still receives the entry. Two branches that each append bookkeeping merge
with no manual repair.
"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.doctor.memlog_bookkeeping import PARALLEL_PLANNING_FLAG, bookkeeping_path, read_memlog

pytestmark = pytest.mark.live_tree

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

_MEMLOG = """---
topic: fixture
updated: 2026-12-31T00:00
---

- (decision) keep this on the shared memlog
"""

_RECONCILE_A = "Surface reconcile 2026-12-31 (pyforge-doctor): pkg/a.py"
_RECONCILE_B = "Surface reconcile 2026-12-31 (pyforge-doctor): pkg/b.py"


def _repo_root() -> Path:
    root = Path(__file__).resolve().parents[6]
    assert (root / "scripts" / "memlog.py").is_file(), f"{root} is not the local-recipes checkout root"
    return root


def _memlog_script() -> ModuleType:
    path = _repo_root() / "scripts" / "memlog.py"
    spec = importlib.util.spec_from_file_location("_story_95_1_memlog", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, on: bool) -> None:
    tree = flagd_tree(tmp_path, {PARALLEL_PLANNING_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _story_tree(root: Path) -> tuple[Path, Path, Path]:
    tickets = root / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True)
    memlog = root / ".memlog.md"
    memlog.write_text(_MEMLOG, encoding="utf-8")
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    return memlog, story, tickets / "story-beta.md"


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    clean = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        env=clean,
        check=False,
    )


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True)
    assert _git(repo, "init", "-q", "--initial-branch=main").returncode == 0
    assert _git(repo, "config", "user.email", "doctor-test@example.com").returncode == 0
    assert _git(repo, "config", "user.name", "Doctor Test").returncode == 0
    assert _git(repo, "config", "commit.gpgsign", "false").returncode == 0
    assert _git(repo, "config", "core.hooksPath", "/dev/null").returncode == 0


def test_a_bookkeeping_write_goes_to_a_per_story_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _flag(tmp_path, monkeypatch, on=True)
    memlog, story, _ = _story_tree(tmp_path / "init")
    before = memlog.read_text(encoding="utf-8")
    written = _memlog_script().write_bookkeeping(memlog, story, _RECONCILE_A, entry_type="event")
    per_story = bookkeeping_path(story)
    assert written == per_story
    assert per_story.is_file()
    assert _RECONCILE_A in per_story.read_text(encoding="utf-8")
    assert memlog.read_text(encoding="utf-8") == before
    assert _RECONCILE_A not in memlog.read_text(encoding="utf-8")


def test_the_flag_off_still_appends_bookkeeping_to_the_shared_memlog(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _flag(tmp_path, monkeypatch, on=False)
    memlog, story, _ = _story_tree(tmp_path / "init")
    written = _memlog_script().write_bookkeeping(memlog, story, _RECONCILE_A, entry_type="event")
    assert written == memlog
    assert _RECONCILE_A in memlog.read_text(encoding="utf-8")
    assert not bookkeeping_path(story).exists()


def test_two_branches_that_append_bookkeeping_merge_cleanly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _flag(tmp_path, monkeypatch, on=True)
    script = _memlog_script()
    repo = tmp_path / "repo"
    _init_repo(repo)
    init = repo / "initiative"
    memlog, story_a, story_b = _story_tree(init)
    story_b.write_text("---\nid: 2\ntype: story\n---\n# beta\n", encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    committed = _git(repo, "commit", "-q", "-m", "base")
    assert committed.returncode == 0, committed.stderr

    assert _git(repo, "checkout", "-q", "-b", "branch-a").returncode == 0
    script.write_bookkeeping(memlog, story_a, _RECONCILE_A, entry_type="event")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping a").returncode == 0

    assert _git(repo, "checkout", "-q", "main").returncode == 0
    assert _git(repo, "checkout", "-q", "-b", "branch-b").returncode == 0
    script.write_bookkeeping(memlog, story_b, _RECONCILE_B, entry_type="event")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping b").returncode == 0

    merged = _git(repo, "merge", "--no-edit", "branch-a")
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert "CONFLICT" not in (merged.stdout + merged.stderr)
    text = read_memlog(memlog)
    assert _RECONCILE_A in text
    assert _RECONCILE_B in text
    assert memlog.read_text(encoding="utf-8") == _MEMLOG


def test_a_decision_write_stays_on_the_shared_memlog(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _flag(tmp_path, monkeypatch, on=True)
    memlog, story, _ = _story_tree(tmp_path / "init")
    written = _memlog_script().write_bookkeeping(memlog, story, "mint a capability", entry_type="decision")
    assert written == memlog
    assert "mint a capability" in memlog.read_text(encoding="utf-8")
    assert not bookkeeping_path(story).exists()
