"""Marshal Story 139.10 (MARSHL-CAP-311): a dispatch worktree is its own project root.

A fixture repository with real git: a bare ``origin``, a main checkout cloned from it, and the linked dispatch worktree
``marshal factory dispatch`` cuts from ``origin/main`` under the main checkout. The session harness and every
subprocess but git are fakes, so no AI session starts. Three cases: the three files tracked, so the dispatch proceeds
to its launch and a run that ends ``built`` leaves the main checkout clean; ``_bmad/`` absent from ``origin/main``, so
the worktree has none and the launch refuses with ``MRS-DISP-069`` before any session; a fresh clone with no Tier-3
folder and no personal file, whose run folder is created under ``execution_dir`` of the checkout that dispatched.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.adapters.vcs_git import GitVcs
from pyforge.marshal.cli.dispatch import dispatch_once
from pyforge.marshal.ports.build_harness import DispatchLaunchResult, HarnessResolution

# Steward's station-tests trigger map reads the names of the tracked `_bmad/` files this module lays into its fixtures as
# reads of the checkout, so the module runs in the live-tree half (pyforge-marshal-live-test), which fires on `_bmad/`.
pytestmark = pytest.mark.live_tree

_SLUG = "pyforge-marshal"
_STORY = "1.1"
_ROOT_FILES = (
    "_bmad/config.toml",
    "_bmad/scripts/render_skill.py",
    planning_store.tickets_script(Path()).as_posix(),
)
_PERSONAL = "_bmad/custom/config.user.toml"
_CHECKOUT = Path(__file__).resolve().parents[6]
_VERIFICATION = "\n## Verification\n\n**Commands:**\n\n**Manual checks:**\n- none\n"
_IGNORES = (
    ".worktrees/\n"
    "_bmad-output/projects/*/implementation-artifacts/\n"
    "_bmad-output/planning-artifacts\n"
    "_bmad-output/implementation-artifacts\n"
    "_bmad/custom/*.user.toml\n"
    "_bmad/custom/.active-project\n"
    "_bmad/render/\n"
    ".codegraph/\n"
)


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _repository(tmp_path: Path, *, track_bmad: bool) -> Path:
    """A bare origin and a main checkout cloned from it. ``_bmad/``'s three files sit in the main checkout; with
    ``track_bmad`` they are tracked, else ignored (so ``origin/main``, and a worktree cut from it, has none)."""
    origin, main = tmp_path / "origin.git", tmp_path / "main"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    subprocess.run(["git", "clone", "-q", str(origin), str(main)], check=True, capture_output=True)
    _git(main, "config", "user.email", "t@example.com")
    _git(main, "config", "user.name", "T")
    _write(main, ".gitignore", _IGNORES + ("" if track_bmad else "_bmad/\n"))
    # tickets.py reads the BMad config, so the fixture carries the checkout's own `_bmad/`, not a stub.
    shutil.copytree(
        _CHECKOUT / "_bmad", main / "_bmad", dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__")
    )
    kit.build_store(
        main,
        [
            kit.Initiative(
                _SLUG,
                [
                    kit.Epic(
                        1,
                        "One",
                        [
                            kit.Entry(
                                1,
                                "one",
                                v6_key=_STORY,
                                story={"surface": ["src/one.py"], "difficulty": "medium"},
                                plan=kit.Plan("ready-for-dev", body=_VERIFICATION),
                            )
                        ],
                    )
                ],
            )
        ],
    )
    _write(main, "src/one.py", "ONE = 1\n")
    _git(main, "add", "-A")
    _git(main, "commit", "-qm", "base")
    _git(main, "push", "-q", "origin", "main")
    _git(main, "fetch", "-q", "origin")
    return main


class _Session:
    """The session harness. ``ends_built`` stands for a session that finishes its ticket: it writes ``built`` into
    the ticket's plan in the worktree it was handed, and commits there."""

    def __init__(self, *, ends_built: bool = False) -> None:
        self.ends_built = ends_built
        self.calls: list[dict[str, object]] = []

    def binary_present(self, preference=(), repo_root=None) -> HarnessResolution:
        return HarnessResolution(profile="claude", binary_path="/usr/bin/claude")

    def dispatch(self, worktree: Path, **kwargs) -> DispatchLaunchResult:
        self.calls.append({"worktree": worktree, **kwargs})
        if self.ends_built:
            plan = next(row.plan for row in ticket_tree.read_statuses(worktree, _SLUG) if row.ref == _STORY)
            assert plan is not None
            lines = [
                "status: built" if line.startswith("status:") else line
                for line in plan.read_text(encoding="utf-8").splitlines()
            ]
            plan.write_text("\n".join(lines) + "\n", encoding="utf-8")
            _git(worktree, "add", str(plan))
            _git(worktree, "commit", "-qm", "build the ticket")
        return DispatchLaunchResult(
            pid=4242,
            command=("fake-session",),
            model=kwargs.get("model"),
            budget_env=dict(kwargs.get("budget_env") or {}),
            profile="claude",
        )


class _Process:
    """Every subprocess but git: ``steward session check`` and the rest answer 0 with no output."""

    def is_alive(self, _pid: int) -> bool:
        return False

    def process_start_time(self, _pid: int) -> float | None:
        return None

    def spawn_detached(self, argv, *, cwd: Path, log_path: Path) -> int:
        return 4243

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        # The launch reads the ticket tree through tickets.py; every other subprocess stays a stub.
        if any(str(part).endswith("tickets.py") for part in argv):
            done = subprocess.run(list(argv), cwd=cwd, capture_output=True, text=True, timeout=timeout_s)
            return ProcessResult(returncode=done.returncode, stdout=done.stdout, stderr=done.stderr)
        return ProcessResult(returncode=0, stdout="", stderr="")


def _dispatch(main: Path, session: _Session, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(main)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _SLUG)
    return dispatch_once(
        slug=_SLUG, story=_STORY, fs=LocalFs(), vcs=GitVcs(), build_harness=session, process=_Process()
    )


def _codes(attempt) -> list[str]:
    return [finding.code for finding in attempt.findings]


def test_with_the_three_files_tracked_the_dispatch_proceeds_to_its_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    main = _repository(tmp_path, track_bmad=True)
    _write(main, _PERSONAL, "[core]\nname = 'mine'\n")
    session = _Session()

    attempt = _dispatch(main, session, monkeypatch)

    assert len(session.calls) == 1, _codes(attempt)
    worktree = Path(str(session.calls[0]["worktree"]))
    assert worktree.is_relative_to(main) and worktree != main
    assert _git(worktree, "rev-parse", "--git-common-dir") == str(main / ".git")
    for rel in _ROOT_FILES:
        assert (worktree / rel).is_file(), rel
    assert attempt.data["session_pid"] == 4242
    # No gitignored personal file is copied into the worktree.
    assert not (worktree / _PERSONAL).exists()


def test_with_bmad_absent_from_the_worktree_the_launch_refuses_before_any_session(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    main = _repository(tmp_path, track_bmad=False)
    session = _Session()

    attempt = _dispatch(main, session, monkeypatch)

    assert session.calls == []
    refusal = [finding for finding in attempt.findings if finding.code == "MRS-DISP-069"]
    assert len(refusal) == 1, _codes(attempt)
    worktree = Path(str(attempt.data["worktree_path"]))
    assert not (worktree / "_bmad").exists()
    for rel in _ROOT_FILES:
        assert rel in refusal[0].message
    assert str(worktree) in refusal[0].message
    # Refused before the run is minted: no run folder exists.
    runs = planning_store.execution_dir(main, _SLUG) / "dispatch-runs"
    assert not runs.exists() or not any(runs.iterdir())


def test_bmad_removed_from_an_existing_worktree_refuses_its_next_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    main = _repository(tmp_path, track_bmad=True)
    first = _Session()
    _dispatch(main, first, monkeypatch)
    assert len(first.calls) == 1
    worktree = Path(str(first.calls[0]["worktree"]))
    shutil.rmtree(worktree / "_bmad")
    second = _Session()

    attempt = _dispatch(main, second, monkeypatch)

    assert second.calls == []
    assert [finding.code for finding in attempt.findings if finding.code == "MRS-DISP-069"] == ["MRS-DISP-069"], _codes(
        attempt
    )


def test_a_run_that_ends_built_leaves_the_main_checkout_clean(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    main = _repository(tmp_path, track_bmad=True)
    session = _Session(ends_built=True)

    attempt = _dispatch(main, session, monkeypatch)

    assert len(session.calls) == 1, _codes(attempt)
    worktree = Path(str(session.calls[0]["worktree"]))
    plan = next(row.plan for row in ticket_tree.read_statuses(main, _SLUG) if row.ref == _STORY)
    assert plan is not None
    plan_rel = plan.relative_to(main).as_posix()
    assert "status: built" in (worktree / plan_rel).read_text(encoding="utf-8")
    assert 'status: "ready-for-dev"' in (main / plan_rel).read_text(encoding="utf-8")
    assert _git(main, "status", "--porcelain") == ""


def test_a_fresh_clone_dispatches_and_mints_its_run_under_its_own_execution_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    main = _repository(tmp_path, track_bmad=True)
    fresh = tmp_path / "fresh"
    subprocess.run(["git", "clone", "-q", str(tmp_path / "origin.git"), str(fresh)], check=True, capture_output=True)
    _git(fresh, "config", "user.email", "t@example.com")
    _git(fresh, "config", "user.name", "T")
    execution = planning_store.execution_dir(fresh, _SLUG)
    assert not execution.exists() and not (fresh / _PERSONAL).exists()
    session = _Session()

    attempt = _dispatch(fresh, session, monkeypatch)

    assert len(session.calls) == 1, _codes(attempt)
    worktree = Path(str(session.calls[0]["worktree"]))
    assert worktree.is_relative_to(fresh)
    run_dir = Path(str(attempt.data["log"])).parent
    assert run_dir.name == attempt.data["run_id"]
    assert run_dir.is_dir() and run_dir.is_relative_to(execution.resolve())
    assert not run_dir.is_relative_to(main)
