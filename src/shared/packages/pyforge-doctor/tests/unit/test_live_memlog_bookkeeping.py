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


def _cli_env() -> dict[str, str]:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _cli_append(
    repo: Path,
    memlog: Path,
    text: str,
    *,
    story: str | None = None,
    python: str | Path | None = None,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    argv = [
        str(python or sys.executable),
        str(_repo_root() / "scripts" / "memlog.py"),
        "append",
        "--path",
        str(memlog),
        "--type",
        "event",
        "--text",
        text,
    ]
    if story is not None:
        argv.extend(["--story", story])
    return subprocess.run(argv, cwd=repo, capture_output=True, text=True, env=env or _cli_env(), check=False)


def _station_python(env_name: str) -> Path:
    """The interpreter that env installs; estate reconcile and marshal landing launch ``scripts/memlog.py`` with it."""
    python = _repo_root().joinpath(".pixi", "envs", env_name, "bin", "python")
    assert python.is_file(), python
    return python


def _station_cli_env() -> dict[str, str]:
    """Drop the doctor suite's ``PYTHONPATH`` so the child is the station interpreter's own env."""
    env = _cli_env()
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONHOME", None)
    return env


def test_cli_append_with_story_writes_the_flag_off_shared_memlog_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Finding 1: the how-to command passes ``--story``. WHILE the flag is off that
    CLI path must append the shared memlog once, not twice."""
    _flag(tmp_path, monkeypatch, on=False)
    repo = tmp_path / "repo"
    _init_repo(repo)
    memlog, story, _ = _story_tree(repo / "initiative")
    done = _cli_append(repo, memlog, _RECONCILE_A, story=story.name.removesuffix(".md"))
    assert done.returncode == 0, done.stdout + done.stderr
    text = memlog.read_text(encoding="utf-8")
    assert text.count(_RECONCILE_A) == 1, text
    assert not bookkeeping_path(story).exists()


def test_cli_append_with_story_writes_a_per_story_file_while_the_flag_is_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _flag(tmp_path, monkeypatch, on=True)
    repo = tmp_path / "repo"
    _init_repo(repo)
    memlog, story, _ = _story_tree(repo / "initiative")
    before = memlog.read_text(encoding="utf-8")
    done = _cli_append(repo, memlog, _RECONCILE_A, story="story-alpha")
    assert done.returncode == 0, done.stdout + done.stderr
    per_story = bookkeeping_path(story)
    assert per_story.is_file()
    assert _RECONCILE_A in per_story.read_text(encoding="utf-8")
    assert memlog.read_text(encoding="utf-8") == before


def test_cli_two_branches_without_story_merge_when_only_the_result_files_changed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Finding 3: sessions and station tools append without ``--story``, and a
    Story ticket often does not change. Two such branches must still merge."""
    _flag(tmp_path, monkeypatch, on=True)
    repo = tmp_path / "repo"
    _init_repo(repo)
    init = repo / "initiative"
    memlog, story_a, story_b = _story_tree(init)
    story_b.write_text("---\nid: 2\ntype: story\n---\n# beta\n", encoding="utf-8")
    result_a = story_a.with_name("story-alpha-result.md")
    result_b = story_b.with_name("story-beta-result.md")
    result_a.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    result_b.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    committed = _git(repo, "commit", "-q", "-m", "base")
    assert committed.returncode == 0, committed.stderr
    assert _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD").returncode == 0

    assert _git(repo, "checkout", "-q", "-b", "branch-a").returncode == 0
    result_a.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    done_a = _cli_append(repo, memlog, _RECONCILE_A)
    assert done_a.returncode == 0, done_a.stdout + done_a.stderr
    assert _RECONCILE_A not in memlog.read_text(encoding="utf-8")
    assert _RECONCILE_A in bookkeeping_path(story_a).read_text(encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping a").returncode == 0

    assert _git(repo, "checkout", "-q", "main").returncode == 0
    assert _git(repo, "checkout", "-q", "-b", "branch-b").returncode == 0
    result_b.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    done_b = _cli_append(repo, memlog, _RECONCILE_B)
    assert done_b.returncode == 0, done_b.stdout + done_b.stderr
    assert _RECONCILE_B not in memlog.read_text(encoding="utf-8")
    assert _RECONCILE_B in bookkeeping_path(story_b).read_text(encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping b").returncode == 0

    merged = _git(repo, "merge", "--no-edit", "branch-a")
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert "CONFLICT" not in (merged.stdout + merged.stderr)
    text = read_memlog(memlog)
    assert _RECONCILE_A in text
    assert _RECONCILE_B in text
    assert memlog.read_text(encoding="utf-8") == _MEMLOG


def _two_initiative_tree(root: Path) -> tuple[Path, Path, Path, Path]:
    """Doctor initiative with two Stories, and a marshal initiative with no Story."""
    doctor = root / "initiative-doctor"
    marshal = root / "initiative-marshal"
    doctor_memlog, story_a, story_b = _story_tree(doctor)
    story_b.write_text("---\nid: 2\ntype: story\n---\n# beta\n", encoding="utf-8")
    marshal.mkdir(parents=True)
    marshal_memlog = marshal / ".memlog.md"
    marshal_memlog.write_text(_MEMLOG, encoding="utf-8")
    (marshal / "tickets").mkdir()
    return doctor_memlog, marshal_memlog, story_a, story_b


def test_cli_two_branches_appending_co_governor_bookkeeping_merge(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Send-back 2 finding 1: two doctor branches that append a marshal
    ``Surface reconcile`` without a marshal Story must merge. The write names
    the writing doctor Story, lands under marshal so marshal's reader sees it,
    and leaves marshal's shared memlog still."""
    _flag(tmp_path, monkeypatch, on=True)
    repo = tmp_path / "repo"
    _init_repo(repo)
    _doctor_memlog, marshal_memlog, story_a, story_b = _two_initiative_tree(repo)
    result_a = story_a.with_name("story-alpha-result.md")
    result_b = story_b.with_name("story-beta-result.md")
    result_a.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    result_b.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    committed = _git(repo, "commit", "-q", "-m", "base")
    assert committed.returncode == 0, committed.stderr
    assert _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD").returncode == 0

    reconcile_a = "Surface reconcile 2026-12-31 (pyforge-marshal): pkg/a.py"
    reconcile_b = "Surface reconcile 2026-12-31 (pyforge-marshal): pkg/b.py"

    assert _git(repo, "checkout", "-q", "-b", "branch-a").returncode == 0
    result_a.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    done_a = _cli_append(repo, marshal_memlog, reconcile_a)
    assert done_a.returncode == 0, done_a.stdout + done_a.stderr
    assert reconcile_a not in marshal_memlog.read_text(encoding="utf-8")
    marshal_book_a = marshal_memlog.parent / "tickets" / "epic-one" / "tickets" / "story-alpha-bookkeeping.md"
    assert marshal_book_a.is_file(), marshal_book_a
    assert reconcile_a in marshal_book_a.read_text(encoding="utf-8")
    assert reconcile_a in read_memlog(marshal_memlog)
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping a").returncode == 0

    assert _git(repo, "checkout", "-q", "main").returncode == 0
    assert _git(repo, "checkout", "-q", "-b", "branch-b").returncode == 0
    result_b.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    done_b = _cli_append(repo, marshal_memlog, reconcile_b)
    assert done_b.returncode == 0, done_b.stdout + done_b.stderr
    assert reconcile_b not in marshal_memlog.read_text(encoding="utf-8")
    marshal_book_b = marshal_memlog.parent / "tickets" / "epic-one" / "tickets" / "story-beta-bookkeeping.md"
    assert marshal_book_b.is_file(), marshal_book_b
    assert reconcile_b in marshal_book_b.read_text(encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping b").returncode == 0

    merged = _git(repo, "merge", "--no-edit", "branch-a")
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert "CONFLICT" not in (merged.stdout + merged.stderr)
    text = read_memlog(marshal_memlog)
    assert reconcile_a in text
    assert reconcile_b in text
    assert marshal_memlog.read_text(encoding="utf-8") == _MEMLOG


@pytest.mark.parametrize("station_env", ["pyforge-steward", "pyforge-marshal"])
def test_cli_two_branches_merge_when_station_python_launches_memlog(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, station_env: str
) -> None:
    """Send-back 4: estate reconcile and marshal landing launch ``scripts/memlog.py``
    with that station's Python, which cannot import ``pyforge.doctor`` from the env.
    Two such branches that name ``--story`` must still merge."""
    _flag(tmp_path, monkeypatch, on=True)
    python = _station_python(station_env)
    station_env_vars = _station_cli_env()
    cannot_import = subprocess.run(
        [str(python), "-c", "import pyforge.doctor"],
        capture_output=True,
        text=True,
        env=station_env_vars,
        check=False,
    )
    assert cannot_import.returncode != 0, cannot_import.stdout + cannot_import.stderr

    repo = tmp_path / "repo"
    _init_repo(repo)
    _doctor_memlog, marshal_memlog, story_a, story_b = _two_initiative_tree(repo)
    assert _git(repo, "add", "-A").returncode == 0
    committed = _git(repo, "commit", "-q", "-m", "base")
    assert committed.returncode == 0, committed.stderr
    assert _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD").returncode == 0

    reconcile_a = "Surface reconcile 2026-12-31 (pyforge-marshal): pkg/a.py"
    reconcile_b = "Surface reconcile 2026-12-31 (pyforge-marshal): pkg/b.py"

    assert _git(repo, "checkout", "-q", "-b", "branch-a").returncode == 0
    done_a = _cli_append(repo, marshal_memlog, reconcile_a, story=str(story_a), python=python, env=station_env_vars)
    assert done_a.returncode == 0, done_a.stdout + done_a.stderr
    assert reconcile_a not in marshal_memlog.read_text(encoding="utf-8")
    marshal_book_a = marshal_memlog.parent / "tickets" / "epic-one" / "tickets" / "story-alpha-bookkeeping.md"
    assert marshal_book_a.is_file(), marshal_book_a
    assert reconcile_a in marshal_book_a.read_text(encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping a").returncode == 0

    assert _git(repo, "checkout", "-q", "main").returncode == 0
    assert _git(repo, "checkout", "-q", "-b", "branch-b").returncode == 0
    done_b = _cli_append(repo, marshal_memlog, reconcile_b, story=str(story_b), python=python, env=station_env_vars)
    assert done_b.returncode == 0, done_b.stdout + done_b.stderr
    assert reconcile_b not in marshal_memlog.read_text(encoding="utf-8")
    marshal_book_b = marshal_memlog.parent / "tickets" / "epic-one" / "tickets" / "story-beta-bookkeeping.md"
    assert marshal_book_b.is_file(), marshal_book_b
    assert reconcile_b in marshal_book_b.read_text(encoding="utf-8")
    assert _git(repo, "add", "-A").returncode == 0
    assert _git(repo, "commit", "-q", "-m", "bookkeeping b").returncode == 0

    merged = _git(repo, "merge", "--no-edit", "branch-a")
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert "CONFLICT" not in (merged.stdout + merged.stderr)
    text = read_memlog(marshal_memlog)
    assert reconcile_a in text
    assert reconcile_b in text
    assert marshal_memlog.read_text(encoding="utf-8") == _MEMLOG
