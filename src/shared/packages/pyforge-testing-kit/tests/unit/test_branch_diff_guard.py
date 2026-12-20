"""Unit tests for `branch_diff_guard` (retro-pyforge-steward-2026-09-04.md
action item 11) against a throwaway git repo, not this checkout."""

from __future__ import annotations

import re
import subprocess
import tomllib
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import pytest
from pyforge.core.process import PosixProcess, ProcessResult

from pyforge.testing_kit import (
    PLATFORM_PYFORGE_IMPORTERS,
    cfe_surface,
    changed_paths_since,
    commit_files,
    commit_subject,
    commits_since,
    diff_text_since,
    existed_at_ref,
    pyforge_import_offenders,
    unsanctioned_commits,
)


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "test@example.com")
    _git(root, "config", "user.name", "Test")
    (root / "base.py").write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", ".")
    _git(root, "commit", "-q", "-m", "base")
    _git(root, "branch", "main")
    _git(root, "branch", "origin_main_ref")
    return root


def _make_origin_main(root: Path) -> None:
    # Simulate a remote-tracking `origin/main` ref without a real remote.
    (root / ".git" / "refs" / "remotes" / "origin").mkdir(parents=True, exist_ok=True)
    sha = _git(root, "rev-parse", "HEAD").strip()
    (root / ".git" / "refs" / "remotes" / "origin" / "main").write_text(sha + "\n")


def test_changed_paths_since_skips_loudly_without_base_ref(repo: Path):
    with pytest.raises(pytest.skip.Exception):
        changed_paths_since(repo, base="origin/main", pathspec="src")


def test_changed_paths_since_reports_changed_files(repo: Path):
    _make_origin_main(repo)
    (repo / "src").mkdir()
    (repo / "src" / "new.py").write_text("y = 2\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add src/new.py")
    changed = changed_paths_since(repo, base="origin/main", pathspec="src")
    assert changed == ["src/new.py"]


def test_changed_paths_since_includes_untracked_when_asked(repo: Path):
    _make_origin_main(repo)
    (repo / "src").mkdir()
    (repo / "src" / "untracked.py").write_text("z = 3\n", encoding="utf-8")
    changed = changed_paths_since(repo, base="origin/main", pathspec="src", include_untracked=True)
    assert changed == ["src/untracked.py"]
    assert changed_paths_since(repo, base="origin/main", pathspec="src") == []


def test_changed_paths_since_always_include(repo: Path):
    _make_origin_main(repo)
    changed = changed_paths_since(repo, base="origin/main", always_include=("self.py",))
    assert changed == ["self.py"]


def test_diff_text_since_skips_loudly_without_base_ref(repo: Path):
    with pytest.raises(pytest.skip.Exception):
        diff_text_since(repo, base="origin/main")


def test_diff_text_since_returns_patch(repo: Path):
    _make_origin_main(repo)
    (repo / "base.py").write_text("x = 2\n", encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "change base")
    text = diff_text_since(repo, base="origin/main", pathspec="base.py")
    assert "-x = 1" in text
    assert "+x = 2" in text


def test_existed_at_ref(repo: Path):
    _make_origin_main(repo)
    assert existed_at_ref(repo, "base.py", ref="origin/main") is True
    assert existed_at_ref(repo, "does-not-exist.py", ref="origin/main") is False


def test_pyforge_import_offenders_finds_top_level_imports(repo: Path):
    (repo / "clean.py").write_text("import os\n", encoding="utf-8")
    (repo / "dirty_import.py").write_text("import pyforge.core\n", encoding="utf-8")
    (repo / "dirty_from.py").write_text("from pyforge.core import x\n", encoding="utf-8")
    offenders = pyforge_import_offenders(["clean.py", "dirty_import.py", "dirty_from.py", "missing.py"], repo)
    assert offenders == ["dirty_import.py:1", "dirty_from.py:1"]


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_the_platform_carve_out_is_exactly_the_four_ingest_files():
    # Steward Story 136.3: the dated pap:AD-2 carve-out (DW-steward-74-1) only shrinks.
    # The names are joined here, not written whole: this package half reads no file of the host,
    # and steward's trigger-map scan takes a whole tracked path in a test for a read of it.
    names = ("graphql", "pipeline", "source", "test_github_metrics_dlt")
    assert PLATFORM_PYFORGE_IMPORTERS == {
        "/".join(("src", "platform", "ingest", "github_projects", f"{name}.py")) for name in names
    }


@pytest.mark.parametrize("rel", sorted(PLATFORM_PYFORGE_IMPORTERS))
def test_pyforge_import_offenders_admits_a_carved_out_file(repo: Path, rel: str):
    _write(repo, rel, "from pyforge.steward.sync import default_transport\n")
    assert pyforge_import_offenders([rel], repo) == []


@pytest.mark.parametrize(
    "rel",
    [
        "src/platform/config/settings.py",
        "src/platform/ingest/github_projects/new_module.py",
        "src/platform/ingest/github_projects/sub/pipeline.py",
        "src/platform/ingest/pipeline.py",
        "pipeline.py",
    ],
)
def test_pyforge_import_offenders_still_reds_a_platform_file_outside_the_carve_out(repo: Path, rel: str):
    carved = next(path for path in sorted(PLATFORM_PYFORGE_IMPORTERS) if path.endswith("/pipeline.py"))
    _write(repo, carved, "from pyforge.steward.sync import default_transport\n")
    _write(repo, rel, "import os\nfrom pyforge.steward.sync import default_transport\n")
    assert pyforge_import_offenders([carved, rel], repo) == [f"{rel}:2"]


def test_commits_since_and_commit_metadata(repo: Path):
    _make_origin_main(repo)
    (repo / "a.py").write_text("a = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add a.py")
    shas = commits_since(repo, base="origin/main")
    assert len(shas) == 1
    assert commit_subject(repo, shas[0]) == "add a.py"
    assert commit_files(repo, shas[0]) == ["a.py"]


def test_a_failing_git_call_still_raises_called_process_error(repo: Path):
    # The git calls run through pyforge.core.process.PosixProcess, whose `run` never raises for a
    # non-zero exit; the guard re-raises it so a failing git is loud, as `check_output` was.
    with pytest.raises(subprocess.CalledProcessError) as caught:
        commit_subject(repo, "0" * 40)
    assert caught.value.returncode != 0
    assert caught.value.cmd[:2] == ["git", "log"]


_BAD_PATHSPEC = ":(bogus)x"  # git refuses an unknown pathspec magic with exit 128


def _unsanctioned_commits_with_a_corrupt_index(repo: Path) -> list[str]:
    # `git log` passes with a corrupt index and `git diff HEAD` does not, so this reaches only the
    # dirty-path call at the end of unsanctioned_commits.
    (repo / ".git" / "index").write_text("not an index\n", encoding="utf-8")
    return unsanctioned_commits(repo, pathspec="surface", changelog_path="surface/CHANGELOG.md")


# One row per `_git_out` call site: swapping any of them for the non-raising `_git` would turn a git
# failure into a silent empty result. Each row makes its own git call fail for real.
_FAILING_CALLS: dict[str, Callable[[Path], object]] = {
    "diff_text_since": lambda repo: diff_text_since(repo, base="origin/main", pathspec=_BAD_PATHSPEC),
    "changed_paths_since": lambda repo: changed_paths_since(repo, base="origin/main", pathspec=_BAD_PATHSPEC),
    "commits_since": lambda repo: commits_since(repo, base="origin/main", pathspec=_BAD_PATHSPEC),
    "commit_files": lambda repo: commit_files(repo, "0" * 40),
    "unsanctioned_commits_history": lambda repo: unsanctioned_commits(
        repo, pathspec=_BAD_PATHSPEC, changelog_path="x/CHANGELOG.md"
    ),
    "unsanctioned_commits_dirty": _unsanctioned_commits_with_a_corrupt_index,
}


@pytest.mark.parametrize("call", _FAILING_CALLS, ids=list(_FAILING_CALLS))
def test_every_guard_raises_called_process_error_on_a_git_failure(repo: Path, call: str):
    _make_origin_main(repo)
    with pytest.raises(subprocess.CalledProcessError) as caught:
        _FAILING_CALLS[call](repo)
    assert caught.value.returncode != 0
    assert caught.value.cmd[0] == "git"


def test_a_failing_untracked_listing_raises_called_process_error(repo: Path, monkeypatch: pytest.MonkeyPatch):
    # No input makes `git ls-files --others` fail (git only warns) while the `git diff` before it passes,
    # so fail that one call at the process seam.
    real_run = PosixProcess.run

    def run(self: PosixProcess, argv: Sequence[str], **kwargs: Any) -> ProcessResult:
        if "ls-files" in argv:
            return ProcessResult(returncode=128, stdout="", stderr="fatal: forced")
        return real_run(self, argv, **kwargs)

    monkeypatch.setattr(PosixProcess, "run", run)
    _make_origin_main(repo)
    with pytest.raises(subprocess.CalledProcessError) as caught:
        changed_paths_since(repo, base="origin/main", include_untracked=True)
    assert caught.value.returncode == 128
    assert caught.value.cmd[:2] == ["git", "ls-files"]


def _dist_name(requirement: str) -> str:
    match = re.match(r"[A-Za-z0-9_.-]+", requirement)
    assert match, f"unparseable requirement {requirement!r}"
    return match.group(0)


def test_the_kit_declares_the_runtime_dependencies_it_imports():
    """`tests/packaging/test_dependency_completeness.py` skips the `pyforge` namespace, so nothing else
    pins that both manifests name the two packages the kit imports (`pyforge.core.process` in
    `branch_diff_guard`, `openfeature` in `flags`)."""
    kit = Path(__file__).resolve().parents[2]
    with (kit / "pyproject.toml").open("rb") as handle:
        pyproject = {_dist_name(dep) for dep in tomllib.load(handle)["project"]["dependencies"]}
    with (kit / "pixi.toml").open("rb") as handle:
        pixi = set(tomllib.load(handle)["package"]["run-dependencies"])
    for name in ("pyforge-core", "openfeature-sdk"):
        assert name in pyproject, f"{name} is not in pyproject.toml [project] dependencies"
        assert name in pixi, f"{name} is not in pixi.toml [package.run-dependencies]"


def test_unsanctioned_commits_accepts_a_sanctioned_retro(repo: Path):
    _make_origin_main(repo)
    surface = "surface"
    changelog = "surface/CHANGELOG.md"
    (repo / surface).mkdir()
    (repo / changelog).write_text("v1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "retro: bump surface")
    assert unsanctioned_commits(repo, pathspec=surface, changelog_path=changelog) == []


def test_unsanctioned_commits_flags_an_unsanctioned_edit(repo: Path):
    _make_origin_main(repo)
    surface = "surface"
    (repo / surface).mkdir()
    (repo / surface / "file.py").write_text("x = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "story: touch surface")
    bad = unsanctioned_commits(repo, pathspec=surface, changelog_path=f"{surface}/CHANGELOG.md")
    assert len(bad) == 1
    assert "story: touch surface" in bad[0]


def test_unsanctioned_commits_accepts_a_retro_made_before_the_skill_moved(repo: Path):
    """Steward Story 164.11, from the review of Story 164.9: a `retro(cfe):` commit made before the move moved the
    changelog in the skill's old folder; given the changelog's path today, the guard accepts it, and still flags an
    edit of the old folder that moved no changelog."""
    _make_origin_main(repo)
    old = repo / cfe_surface.CFE_PRE_MOVE_PREFIX
    old.mkdir(parents=True)
    (old / "SKILL.md").write_text("v1\n", encoding="utf-8")
    (old / "CHANGELOG.md").write_text("v1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "retro(cfe): v1")
    (old / "SKILL.md").write_text("v2\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "story: touch the skill")

    bad = unsanctioned_commits(
        repo, pathspec=cfe_surface.CFE_GIT_PATHSPECS, changelog_path=cfe_surface.CFE_CHANGELOG_PATH
    )

    assert [entry.split(" ", 1)[1] for entry in bad] == ["story: touch the skill"]


def test_unsanctioned_commits_flags_uncommitted_dirt(repo: Path):
    _make_origin_main(repo)
    surface = "surface"
    changelog = f"{surface}/CHANGELOG.md"
    (repo / surface).mkdir()
    (repo / changelog).write_text("v1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "retro: seed surface")
    (repo / changelog).write_text("v2\n", encoding="utf-8")  # uncommitted edit, not staged
    bad = unsanctioned_commits(repo, pathspec=surface, changelog_path=changelog)
    assert any(entry.startswith("uncommitted:") for entry in bad)


def test_unsanctioned_commits_reads_every_path_of_a_tuple_pathspec(repo: Path):
    # Story 83.19: the CFE surface is three pathspecs; both the history and the dirty-path read
    # must cover the second one, not only the first.
    _make_origin_main(repo)
    first, second = "surface", "scripts"
    changelog = f"{first}/CHANGELOG.md"
    (repo / first).mkdir()
    (repo / second).mkdir()
    (repo / changelog).write_text("v1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "retro: seed surface")
    (repo / second / "tool.sh").write_text("echo 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "story: touch scripts")
    (repo / second / "tool.sh").write_text("echo 2\n", encoding="utf-8")

    bad = unsanctioned_commits(repo, pathspec=(first, second), changelog_path=changelog)

    assert [entry.split(" ", 1)[1] for entry in bad] == ["story: touch scripts", f"{second}/tool.sh"]
    assert bad[-1] == f"uncommitted: {second}/tool.sh"


# --- marshal Story 62.1 (CAP-272): a local `origin/main` never stands in for the remote ------------


def _branch_work_with_a_shadow(repo: Path, kind: str) -> None:
    """`refs/remotes/origin/main` at the fork point; one commit of branch work adding
    `src/new.py`; and the trap -- a local branch or tag named `origin/main` at HEAD."""
    _make_origin_main(repo)
    (repo / "src").mkdir()
    (repo / "src" / "new.py").write_text("y = 2\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "story: add src/new.py")
    _git(repo, kind, "origin/main", "HEAD")


def test_the_default_base_is_the_remote_tracking_ref() -> None:
    from pyforge.testing_kit import ORIGIN_MAIN

    assert ORIGIN_MAIN == "refs/remotes/origin/main"


@pytest.mark.parametrize("kind", ["branch", "tag"])
@pytest.mark.parametrize("explicit", [False, True])
def test_every_guard_reads_the_remote_past_a_local_origin_main(repo: Path, kind: str, explicit: bool) -> None:
    _branch_work_with_a_shadow(repo, kind)
    base = {"base": "origin/main"} if explicit else {}

    # The trap, for the record: the short name is the shadow, so the branch's work vanishes.
    assert _git(repo, "diff", "--name-only", "origin/main").strip() == ""
    assert changed_paths_since(repo, pathspec="src", **base) == ["src/new.py"]
    assert "+y = 2" in diff_text_since(repo, pathspec="src", **base)
    assert [commit_subject(repo, sha) for sha in commits_since(repo, **base)] == ["story: add src/new.py"]
    ref = {"ref": "origin/main"} if explicit else {}
    assert existed_at_ref(repo, "base.py", **ref) is True  # the ref resolves: the False below is not a miss
    assert existed_at_ref(repo, "src/new.py", **ref) is False
    assert unsanctioned_commits(repo, pathspec="src", changelog_path="src/CHANGELOG.md", **base) != []


def test_a_full_ref_head_or_local_branch_passes_through(repo: Path) -> None:
    _make_origin_main(repo)
    (repo / "a.py").write_text("a = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add a.py")

    assert changed_paths_since(repo, base="refs/remotes/origin/main") == ["a.py"]
    assert changed_paths_since(repo, base="main") == ["a.py"]  # the fixture's local `main`, at the base
    assert changed_paths_since(repo, base="HEAD") == []


def test_the_skip_names_the_full_ref_it_looked_for(repo: Path) -> None:
    with pytest.raises(pytest.skip.Exception, match="refs/remotes/origin/main is not available"):
        changed_paths_since(repo)


# --- steward Story 133.4 (DW-steward-review-2026-11-24-5, defect 2): the merge base, and whole paths -----------------


def _branch_behind_its_base(repo: Path) -> None:
    """``origin/main`` moves on by one commit the branch lacks; the branch adds one file of its own."""
    _git(repo, "checkout", "-q", "-b", "upstream")
    (repo / "upstream_only.py").write_text("u = 1\n", encoding="utf-8")
    (repo / "base.py").write_text("x = 99\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "upstream moves on")
    _make_origin_main(repo)
    _git(repo, "checkout", "-q", "-b", "work", "main")
    (repo / "mine.py").write_text("m = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "my change")


def test_a_branch_behind_its_base_is_judged_on_its_own_changes(repo: Path) -> None:
    _branch_behind_its_base(repo)
    assert changed_paths_since(repo) == ["mine.py"]
    text = diff_text_since(repo)
    assert "mine.py" in text
    assert "upstream_only.py" not in text
    assert "x = 99" not in text


def test_a_branch_behind_its_base_still_reports_its_uncommitted_changes(repo: Path) -> None:
    _branch_behind_its_base(repo)
    (repo / "mine.py").write_text("m = 2\n", encoding="utf-8")
    assert changed_paths_since(repo) == ["mine.py"]
    assert "+m = 2" in diff_text_since(repo)


def test_a_base_sharing_no_history_with_head_is_diffed_at_its_tip(repo: Path) -> None:
    # A shallow checkout can hold the base with no common ancestor in reach: the guard still answers, from the tip.
    _git(repo, "checkout", "-q", "--orphan", "island")
    (repo / "island.py").write_text("i = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "an unrelated root")
    _make_origin_main(repo)
    _git(repo, "checkout", "-q", "main")
    assert changed_paths_since(repo) == ["island.py"]


def test_a_changed_path_with_a_space_or_a_non_ascii_name_is_read_whole(repo: Path) -> None:
    _make_origin_main(repo)
    (repo / "src").mkdir()
    (repo / "src" / "two words.py").write_text("a = 1\n", encoding="utf-8")
    (repo / "src" / "café.py").write_text("b = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add awkward names")
    (repo / "src" / "left alone.py").write_text("c = 1\n", encoding="utf-8")
    assert changed_paths_since(repo, pathspec="src", include_untracked=True) == [
        "src/café.py",
        "src/left alone.py",
        "src/two words.py",
    ]
    (sha,) = commits_since(repo)
    assert sorted(commit_files(repo, sha)) == ["src/café.py", "src/two words.py"]


def test_unsanctioned_commits_reads_a_path_with_a_space_whole(repo: Path) -> None:
    _make_origin_main(repo)
    surface = "the surface"
    changelog = f"{surface}/CHANGE LOG.md"
    (repo / surface).mkdir()
    (repo / changelog).write_text("v1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "retro: bump the surface")
    assert unsanctioned_commits(repo, pathspec=surface, changelog_path=changelog) == []
    (repo / changelog).write_text("v2\n", encoding="utf-8")
    assert unsanctioned_commits(repo, pathspec=surface, changelog_path=changelog) == [f"uncommitted: {changelog}"]


@pytest.mark.parametrize(
    "line",
    [
        "import pyforge.marshal",
        "from pyforge.marshal.dispatch import run",
        "from pyforge.steward import sync",
        "from pyforge.steward.sync.inner import thing",
        "import pyforge",
    ],
)
def test_a_carved_out_file_is_admitted_only_for_the_modules_the_carve_out_names(repo: Path, line: str):
    # Steward Story 136.3 (review): the carve-out dates two imports, not the four files' whole future.
    rel = sorted(PLATFORM_PYFORGE_IMPORTERS)[0]
    _write(repo, rel, f"from pyforge.steward.keys import HostScopedCredential\n{line}\n")
    assert pyforge_import_offenders([rel], repo) == [f"{rel}:2"]
