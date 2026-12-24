"""``marshal factory dispatch`` refuses a Story built under BMAD v7 that carries no flag key (doctor Story 89.2,
FTFLAG-CAP-3).

``test_dispatch.py`` answers the gate with a fake. Here the refusal is the gate's own: a kit-built store holds one
Story of ``type: story``, this checkout's ``scripts/flag_gate_check.py`` and ``flag_rule.py`` are copied into the
fixture checkout, and the process the dispatch starts is run for real. The harness and the worktree are fakes, so no
session starts. The module reads ``scripts/`` and Doctor's store adapter, so it carries the ``live_tree`` marker.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import FakeFs, _init_git_repo
from test_dispatch_runs_one_ticket import _POLICY, _STEWARD, _SURFACE, RecordingHarness, TreeVcs
from test_drain_reads_the_ticket_tree import ScriptProcess

from pyforge.marshal.cli import dispatch as dispatch_cli

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_GATE = ("flag_gate_check.py", "flag_rule.py")


class GateScriptProcess(ScriptProcess):
    """``ScriptProcess``, except that the flag gate's argv is run as it is given."""

    def __init__(self) -> None:
        super().__init__()
        self.gate_answers: list[ProcessResult] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        if any(str(part).endswith(_GATE[0]) for part in argv):
            done = subprocess.run(list(argv), cwd=cwd, capture_output=True, text=True, timeout=120, check=False)
            self.gate_answers.append(ProcessResult(returncode=done.returncode, stdout=done.stdout, stderr=done.stderr))
            return self.gate_answers[-1]
        return super().run(argv, cwd=cwd, timeout_s=timeout_s)


def _checkout(root: Path, key: dict[str, str]) -> Path:
    """A checkout whose steward Epic 7 holds one v7 Story, ready to start, with ``key`` in its frontmatter."""
    root.mkdir()
    _init_git_repo(root)
    entry = kit.Entry(1, "Minted under v7", story={**_SURFACE, **key})
    built = kit.build_store(root, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward", [entry])])])
    kit.install_tickets_script(root, _REPO)
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True)
    (root / "scripts").mkdir()
    for name in _GATE:
        shutil.copy(_REPO / "scripts" / name, root / "scripts" / name)
    # The gate loads Doctor's store adapter from the checkout it lives in where Doctor is not installed.
    packages = root / "src" / "shared" / "packages"
    packages.mkdir(parents=True)
    (packages / "pyforge-doctor").symlink_to(_REPO / "src" / "shared" / "packages" / "pyforge-doctor")
    for rel, document in (
        ("docs/governance/guild-roster.json", {"flag_exemptions": ["docs-only"]}),
        ("docs/governance/flag-rule-baseline.json", {"specs": [], "v7_stories": []}),
        ("src/platform/config/flags.json", {"flags": {}}),
    ):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(json.dumps(document), encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    return built.story_files["steward:7.1"].relative_to(root)


def _dispatch(root: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(root)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    vcs, harness, process = TreeVcs(root), RecordingHarness(root), GateScriptProcess()
    attempt = dispatch_cli.dispatch_once(
        slug=_STEWARD,
        story="7.1",
        fs=FakeFs(),
        vcs=vcs,
        build_harness=harness,
        process=process,
        policy_flags=_POLICY,
    )
    return attempt, vcs, harness, process


def test_a_v7_story_with_no_key_is_refused_by_the_gates_own_answer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    story = _checkout(tmp_path / "checkout", {})

    attempt, vcs, harness, process = _dispatch(tmp_path / "checkout", monkeypatch)

    [answer] = process.gate_answers
    payload = json.loads(answer.stdout)
    assert (answer.returncode, payload["verdict"], payload["spec"]) == (1, "red", story.as_posix()), answer
    [refusal] = attempt.errors
    assert refusal.code == "MRS-DISP-052"
    assert story.as_posix() in refusal.message and "flag-missing" in refusal.message
    assert "`type: story`" in refusal.message and "type: feature" not in refusal.message
    assert not attempt.launched
    assert vcs.added == [] and harness.launches == []


def test_the_same_story_with_a_listed_exemption_is_launched(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _checkout(tmp_path / "checkout", {"flag-exempt": "docs-only"})

    attempt, _vcs, harness, process = _dispatch(tmp_path / "checkout", monkeypatch)

    [answer] = process.gate_answers
    assert (answer.returncode, json.loads(answer.stdout)["verdict"]) == (0, "pass"), answer
    assert attempt.errors == ()
    assert [launch["ticket"] for launch in harness.launches] == ["7.1"]
