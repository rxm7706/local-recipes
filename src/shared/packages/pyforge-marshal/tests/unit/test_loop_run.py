"""Unit tests for ``pyforge.marshal.cli.loop_run`` (AD-3/AD-6/AD-22/AD-25/AD-45)
-- ``run_attach``/``run_resume``'s orchestration, driven entirely through FAKE
``FsPort``/``HarnessPort`` implementations (no real filesystem/subprocess I/O --
that lives in ``test_harness_bmadloop_loop_run.py``). Every fake call is recorded
in ``.calls`` so "no I/O attempted" scenarios (a malformed slug, an unprovisioned
home) can be asserted exactly, mirroring ``test_init.py``'s own
``FakeVcs``/``FakeFs`` convention.
"""

from __future__ import annotations

import argparse
import builtins
import errno
import json
import sys
import tomllib
from pathlib import Path

import jsonschema
import pytest
from pyforge.core.process import ProcessError
from pyforge.core.report import BASE_ENVELOPE_SCHEMA, compose

from pyforge import marshal as marshal_package
from pyforge.marshal.adapters.fs_local import FsError
from pyforge.marshal.adapters.harness_bmadloop import (
    HarnessError,
    HarnessPolicyWriteError,
)
from pyforge.marshal.cli import loop_run
from pyforge.marshal.cli.loop_run import run_attach, run_resume
from pyforge.marshal.cli.main import main
from pyforge.marshal.core.journal import JournalEntryId, Phase, build_entry, prepare_for_write
from pyforge.marshal.core.verdict import EXIT_OK, Verdict, exit_code_for
from pyforge.marshal.ports.harness import DeferredStory, RunStatusSnapshot

_SCHEMA_PATH = Path(marshal_package.__file__).resolve().parent / "schemas" / "envelope.v1.json"


class FakeFs:
    """Fakes just enough of ``FsPort`` for ``run_resume``/``run_attach`` to
    reach every write path: ``is_dir`` (the loop-home-provisioned gate),
    ``read_symlink_target`` (the Tier-3 backlink gate),
    ``ensure_dir``/``create_dir_exclusive`` (the run directory), and
    ``append_line``/``write_text_atomic`` (the journal + any sidecar
    blob).

    ``tier3_backlink`` defaults to ``True`` -- a provisioned home HAS a
    backlink, so every pre-existing scenario keeps describing the same
    world it always did. Setting it ``False`` models the home this fake
    could not previously express AT ALL, which is exactly why the missing
    gate survived the first review pass: a fake with no
    ``read_symlink_target`` can only ever model a well-formed home."""

    def __init__(
        self,
        *,
        dirs: set[Path] | None = None,
        events: list[str] | None = None,
        tier3_backlink: bool = True,
    ) -> None:
        self.dirs: set[Path] = set(dirs or set())
        self.tier3_backlink = tier3_backlink
        # `LocalFs.read_symlink_target` RAISES `FsError` on any `OSError`
        # (its own implementation comment names the trigger: a
        # `PermissionError` from an unsearchable ancestor). Only a fake that
        # can raise can model that, which is why the unguarded call survived
        # the review pass that ADDED the backlink gate.
        self.fail_read_symlink_target: Exception | None = None
        # A backlink that EXISTS but whose target was removed (a repo
        # re-clone, a moved checkout). `read_symlink_target` still returns
        # the target -- the link is there -- but `is_dir` FOLLOWS the link,
        # so it is False. Only a fake that can express that gap between the
        # two probes can model the case where the presence check passes and
        # the very next write then fails.
        self.tier3_dangling = False
        self.read_symlink_target_calls: list[Path] = []
        self.calls: list[str] = []
        self._events = events if events is not None else []
        self.created_dirs: list[Path] = []
        self.ensure_dir_calls: list[Path] = []
        self.appended_lines: list[tuple[Path, str, bool]] = []
        self.written_texts: dict[Path, str] = {}
        self.fail_create_dir_exclusive: Exception | None = None
        self.fail_append_line: Exception | None = None
        # 1-indexed: e.g. 2 fails only the SECOND append_line call (the
        # outcome entry), letting the first (the intent entry) succeed --
        # needed to test the "spawn succeeded, only the outcome write
        # failed" MRS-LOOP-006 path distinctly from "nothing was ever
        # written" (fail_append_line above, unconditional).
        self.fail_append_line_on_call: int | None = None
        self._append_line_call_count = 0
        # Story 3.7's own `run_resume` read seam -- see `read_text` below.
        self.read_text_contents: dict[Path, str] = {}
        self.fail_read_text: Exception | None = None
        self.remove_empty_dir_calls: list[Path] = []

    def remove_empty_dir(self, path: Path) -> bool:
        self.calls.append("remove_empty_dir")
        self.remove_empty_dir_calls.append(path)
        if path in self.dirs:
            self.dirs.discard(path)
            self.created_dirs = [entry for entry in self.created_dirs if entry != path]
            return True
        return False

    def is_dir(self, path: Path) -> bool:
        self.calls.append("is_dir")
        if path in self.dirs:
            return True
        # A path this fake has already reported as a healthy backlink also
        # resolves as a directory -- that is what "points at the canonical
        # store" MEANS -- unless the test declared it dangling. Without this
        # the fake would describe an impossible world (a symlink to a real
        # store that is somehow not a directory) for every scenario.
        return path in self.read_symlink_target_calls and self.tier3_backlink and not self.tier3_dangling

    def read_symlink_target(self, path: Path) -> Path | None:
        self.calls.append("read_symlink_target")
        self.read_symlink_target_calls.append(path)
        if self.fail_read_symlink_target:
            raise self.fail_read_symlink_target
        if not self.tier3_backlink:
            return None
        return Path("/canonical/store") / path.name

    def ensure_dir(self, path: Path) -> None:
        self.calls.append("ensure_dir")
        self.ensure_dir_calls.append(path)
        self.dirs.add(path)

    def create_dir_exclusive(self, path: Path) -> None:
        self.calls.append("create_dir_exclusive")
        self._events.append("create_dir_exclusive")
        if self.fail_create_dir_exclusive:
            raise self.fail_create_dir_exclusive
        self.created_dirs.append(path)
        self.dirs.add(path)

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        self.calls.append("append_line")
        self._events.append("append_line")
        self._append_line_call_count += 1
        if self.fail_append_line:
            raise self.fail_append_line
        if self.fail_append_line_on_call == self._append_line_call_count:
            raise FsError(f"simulated failure on append_line call #{self._append_line_call_count}")
        self.appended_lines.append((path, line, fsync))

    def write_text_atomic(self, path: Path, content: str) -> None:
        self.calls.append("write_text_atomic")
        self.written_texts[path] = content

    def read_text(self, path: Path) -> str | None:
        """Story 3.7's own ``run_resume`` needs this to resolve a prior
        run's ``harness_run_id`` -- keyed by full path (mirrors
        ``test_supervisor.py::FakeFs``'s own ``journal_text`` convention,
        extended to per-path content since ``run_resume`` reads a DIFFERENT
        run's journal than the one it is about to write)."""
        self.calls.append("read_text")
        if self.fail_read_text:
            raise self.fail_read_text
        return self.read_text_contents.get(path)


class FakeHarness:
    """Fakes the ``HarnessPort`` methods ``run_attach``/``run_resume`` call, and
    no other, mirroring ``test_init.py``'s own ``FakeHarness`` convention of a
    per-story-scoped fake."""

    def __init__(self, *, events: list[str] | None = None) -> None:
        self._events = events if events is not None else []
        self.calls: list[str] = []
        self.attach_result: int = 0
        self.fail_attach: Exception | None = None
        self.attach_calls: list[Path] = []
        # Story 3.7's own `run_resume` seam -- `run_status_snapshot`
        # defaults to `None` (inert -- resume proceeds), and `resume`
        # defaults to succeeding with a fixed pid.
        self.run_status_snapshot_result: object | None = None
        self.run_status_snapshot_calls: list[tuple[Path, str]] = []
        self.resolution_reference_result: str | None = None
        self.resolution_reference_calls: list[tuple[Path, str, str]] = []
        self.resume_result: int = 636363
        self.fail_resume: Exception | None = None
        self.resume_calls: list[dict[str, object]] = []
        self.engine_liveness_result: str = "dead"

    def attach(self, project: Path) -> int:
        self.calls.append("attach")
        self.attach_calls.append(project)
        if self.fail_attach:
            raise self.fail_attach
        return self.attach_result

    def run_status_snapshot(self, project: Path, run_id: str) -> object | None:
        self.calls.append("run_status_snapshot")
        self.run_status_snapshot_calls.append((project, run_id))
        return self.run_status_snapshot_result

    def resolution_reference(self, project: Path, run_id: str, story_key: str) -> str | None:
        self.calls.append("resolution_reference")
        self.resolution_reference_calls.append((project, run_id, story_key))
        return self.resolution_reference_result

    def resume(self, project: Path, run_id: str, *, log_path: Path) -> int:
        self.calls.append("resume")
        self._events.append("resume")
        self.resume_calls.append({"project": project, "run_id": run_id, "log_path": log_path})
        if self.fail_resume:
            raise self.fail_resume
        return self.resume_result

    def engine_liveness(self, project: Path, run_id: str) -> str:
        self.calls.append("engine_liveness")
        return self.engine_liveness_result


class FakeProcess:
    """Fakes ``ProcessPort``'s ONE method ``run_resume`` calls (Story 3.4):
    ``spawn_detached``, the supervisor sidecar's own launch. Mirrors
    ``FakeHarness``/``FakeFs``'s identical per-story-scoped fake
    convention -- ``run_resume`` never calls ``ProcessPort.run``, so this
    fake implements only what it needs."""

    def __init__(
        self,
        *,
        events: list[str] | None = None,
        alive_pids: set[int] | None = None,
    ) -> None:
        self._events = events if events is not None else []
        self.calls: list[str] = []
        self.spawn_result: int = 424242
        self.fail_spawn: Exception | None = None
        self.spawn_calls: list[dict[str, object]] = []
        self.alive_pids: set[int] = set(alive_pids or ())

    def is_alive(self, pid: int) -> bool:
        return pid in self.alive_pids

    def process_start_time(self, _pid: int) -> float | None:
        return None

    def spawn_detached(self, argv: list[str], *, cwd: Path, log_path: Path) -> int:
        self.calls.append("spawn_detached")
        self._events.append("spawn_detached")
        self.spawn_calls.append({"argv": list(argv), "cwd": cwd, "log_path": log_path})
        if self.fail_spawn:
            raise self.fail_spawn
        return self.spawn_result


class _StubProcess:
    """The default supervisor-spawn stand-in for every test in this file
    that does not itself exercise supervisor-spawn behavior -- returns a fixed pid without
    touching the real filesystem/subprocess machinery, so ``run_resume``'s
    own last step (spawning the supervisor sidecar) cannot fail these
    tests over a real I/O concern that has nothing to do with what they
    actually test (``FakeFs``'s own ``home``/``run_dir`` never exist on the
    real disk -- a REAL ``PosixProcess.spawn_detached`` would raise
    ``ProcessError`` trying to open a log file under a directory that was
    only ever recorded in a fake, registering a spurious ``MRS-LOOP-007``
    in every one of them)."""

    def spawn_detached(self, argv: list[str], *, cwd: Path, log_path: Path) -> int:
        return 999999

    def is_alive(self, pid: int) -> bool:
        return False

    def process_start_time(self, _pid: int) -> float | None:
        return None


@pytest.fixture(autouse=True)
def _default_supervisor_spawn_succeeds(monkeypatch: pytest.MonkeyPatch) -> None:
    """Pins ``run_resume``'s own DI default (``process: ProcessPort | None =
    None`` -> ``PosixProcess()``) to ``_StubProcess`` for every test that
    does not pass its own ``process=`` fake explicitly -- an explicit
    keyword argument always wins over this module-level patch, since
    ``run_resume`` only ever constructs ``PosixProcess()`` when ``process``
    is ``None``."""
    monkeypatch.setattr(loop_run, "PosixProcess", lambda: _StubProcess())


@pytest.fixture(autouse=True)
def _sandbox_loop_home_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every test drives ``cli/init.py``'s pure home-path arithmetic (reused
    by ``cli/loop_run.py`` via ``_home_path``) through the real
    ``BMAD_LOOP_HOME_ROOT`` env-var read -- pinned under ``tmp_path``,
    mirroring ``test_init.py``'s own identical fixture."""
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "loop-homes"))


@pytest.fixture(autouse=True)
def _ticket_mode_verified(monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 139.7 (MARSHL-CAP-309): the loop homes are parked until marshal has verified a release, and every test
    here holds what attach and resume do once it has; each runs with the switch on.
    ``test_loop_homes_parked.py`` holds the parked behaviour."""
    from pyforge.marshal.core import status as status_core

    monkeypatch.setattr(status_core, "TICKET_MODE_VERIFIED", True)


@pytest.fixture
def home(tmp_path: Path) -> Path:
    return tmp_path / "loop-homes" / "acme"


def _attach_namespace(slug: str) -> argparse.Namespace:
    return argparse.Namespace(slug=slug)


def _resume_namespace(slug: str, *, fmt: str = "text") -> argparse.Namespace:
    return argparse.Namespace(slug=slug, format=fmt, factory_command="resume")


# --- marshal factory attach -----------------------------------------------------


def test_attach_relays_the_exit_code_and_builds_no_envelope(home, capsys):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.attach_result = 0

    exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)

    assert exit_code == 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""
    assert harness.attach_calls == [home]


def test_attach_no_runs_found_relays_its_nonzero_exit_code(home):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.attach_result = 1  # bmad-loop attach's own "no runs found" exit

    exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)

    assert exit_code == 1


def test_attach_malformed_slug_rejected_before_any_io(capsys):
    fs = FakeFs()
    harness = FakeHarness()

    exit_code = run_attach(_attach_namespace("../escaped-dir"), fs=fs, harness=harness)

    assert exit_code != EXIT_OK
    assert "error:" in capsys.readouterr().err
    assert fs.calls == []
    assert harness.calls == []


def test_attach_loop_home_not_provisioned(capsys):
    fs = FakeFs()  # home NOT registered as a dir
    harness = FakeHarness()

    exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)

    assert exit_code != EXIT_OK
    assert "error:" in capsys.readouterr().err
    assert harness.calls == []


def test_attach_launch_failure(home, capsys):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.fail_attach = HarnessError("bmad-loop binary not found")

    exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)

    assert exit_code != EXIT_OK
    assert "cannot launch bmad-loop attach" in capsys.readouterr().err


# --- relayed exit codes are PROJECTED into the frozen domain, not verbatim ----
#
# Review finding (Blind Hunter + Edge Case Hunter, both verified live): a
# no-envelope path that returned its child's RAW exit code fails, since `main()`
# admits only `GUARDED_EXIT_CODES` from a handler and clamps the rest to
# `EXIT_USAGE` -- so a harness exiting 5/7/137/143 reported as a marshal
# USAGE error, and `BmadLoopHarness._normalize_returncode`'s own 128+N
# signal convention was voided outright. The `main()`-level test below is the
# only level at which the clamp is in the picture at all.


@pytest.mark.parametrize("child_code", [2, 3, 4, 5, 137, 143])
def test_attach_projects_out_of_domain_exit_codes_to_the_error_rung(home, child_code):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.attach_result = child_code

    exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)

    assert exit_code == exit_code_for(Verdict.ERROR)


@pytest.mark.parametrize(
    ("child_code", "expected"),
    [(0, EXIT_OK), (1, 1), (5, exit_code_for(Verdict.ERROR)), (137, exit_code_for(Verdict.ERROR))],
)
def test_attach_relay_survives_mains_handler_clamp(home, monkeypatch, child_code, expected):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.attach_result = child_code

    def _fake_run_attach(args):
        return run_attach(args, fs=fs, harness=harness)

    monkeypatch.setattr(loop_run, "run_attach", _fake_run_attach)

    assert main(["factory", "attach", "acme"]) == expected


# --- run_attach's own no-envelope error path ---------------------------------


def test_attach_error_path_prints_the_finding_code(capsys):
    """Review finding: the message printed without its CODE, so the operator
    (and any log scraper) could not correlate an attach refusal with the
    IDENTICAL run_resume refusal, which prints the code in its envelope."""
    fs = FakeFs()
    harness = FakeHarness()

    run_attach(_attach_namespace("../escaped-dir"), fs=fs, harness=harness)

    err = capsys.readouterr().err
    assert "MRS-LOOP-001" in err
    assert "malformed project slug" in err


def test_attach_error_path_survives_an_unwritable_stderr(capsys, monkeypatch):
    """Review finding (Edge Case Hunter, verified live): the print was
    unguarded, unlike its sibling ``_emit`` -- an unwritable stderr raised
    ``OSError`` straight out of ``run_attach``, breaking ``main()``'s own
    documented "never raises" contract with a raw traceback."""
    fs = FakeFs()
    harness = FakeHarness()

    real_print = builtins.print

    def _exploding_print(*args, **kwargs):
        if kwargs.get("file") is sys.stderr:
            raise OSError(errno.ENOSPC, "No space left on device")
        return real_print(*args, **kwargs)

    monkeypatch.setattr(builtins, "print", _exploding_print)

    exit_code = run_attach(_attach_namespace("../escaped-dir"), fs=fs, harness=harness)

    assert exit_code != EXIT_OK


def _declare_wire_layer(monkeypatch, tmp_path: Path, *, enabled: bool) -> None:
    """Point the conventional project-policy read at a real TOML file
    declaring a `[context.wire]` layer, so the layer arrives through the
    SAME composition the launch already performs -- never a patched
    resolver."""
    path = tmp_path / "marshal-policy.toml"
    path.write_text(
        f'[context.wire]\nenabled = {str(enabled).lower()}\naggressiveness = "high"\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda _slug: path)


# =============================================================================
# Story 3.7: `marshal factory resume` (AD-3/AD-25/AD-45, FR-15/16/17)
# =============================================================================


def _outcome_line(run_id: str, *, kind: str = "run-launch", harness_run_id: str | None, watched_pid: int = 4242) -> str:
    """A minimal, valid ``phase: outcome`` journal line for a PRIOR run --
    the one entry ``_resolve_harness_run_id_for_resume`` looks for. Mirrors
    ``test_supervisor.py::_launch_outcome_line``'s identical shape,
    parameterized by ``kind`` so a test can model either an ordinary
    ``run-launch`` origin or a CHAINED prior ``run-resume``."""
    entry = build_entry(
        id=JournalEntryId("loop-1", 1),
        ts="2026-08-01T00:00:00.000Z",
        run_id=run_id,
        kind=kind,
        phase=Phase.OUTCOME,
        intent_id=JournalEntryId("loop-1", 0),
        payload={"pid": watched_pid, "harness_run_id": harness_run_id},
    )
    return prepare_for_write(entry).line


def _seed_prior_run(home: Path, slug: str, run_id: str) -> Path:
    """Creates a REAL directory on disk at the prior run's own Tier-3 path
    -- ``_latest_run_dir`` globs the real filesystem directly (no
    directory-listing primitive exists on ``FsPort``; mirrors this
    module's own ``_prior_attempt_keys``/``_large_spec_bytes`` precedent,
    Story 3.6). The caller still configures ``FakeFs.read_text_contents``
    for the journal ``run_resume`` reads back through the injected
    ``fs``."""
    run_dir = home / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs" / run_id
    run_dir.mkdir(parents=True)
    return run_dir


def _seed_resolvable_prior_run(
    home: Path, slug: str, fs: FakeFs, *, run_id: str, harness_run_id: str, kind: str = "run-launch"
) -> Path:
    prior_dir = _seed_prior_run(home, slug, run_id)
    fs.read_text_contents[prior_dir / loop_run._JOURNAL_FILENAME] = (
        _outcome_line(run_id, kind=kind, harness_run_id=harness_run_id) + "\n"
    )
    return prior_dir


# --- happy path --------------------------------------------------------------------


def test_resume_happy_path_journals_ad45_fields_and_spawns(home):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage="escalation",
        paused_story_key="3-7-escalation-deferral-and-resume",
        paused_reason="the frozen spec contradicts itself",
        escalated_spec_file="spec-3-7.md",
        # Already re-armed by a human -- EscalationStatus.RESOLVED.
        escalated_task_phase="pending",
        deferred=(),
    )
    harness.resolution_reference_result = (
        "/home/acme-loop/.bmad-loop/runs/acme-hh01/resolve/3-7-escalation-deferral-and-resume/resolution.json"
    )
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    entries = [json.loads(line) for _, line, _ in fs.appended_lines]
    assert [e["kind"] for e in entries] == ["run-resume", "run-resume", "supervisor-spawn"]
    intent, outcome, spawn = entries
    assert intent["phase"] == "intent"
    assert outcome["phase"] == "outcome"
    assert outcome["intent_id"] == intent["id"]
    # Story 82.4: the resume journals the sidecar spawn too, naming the verb.
    assert spawn["phase"] == "observation"
    assert spawn["run_id"] == intent["run_id"]
    assert spawn["payload"] == {
        "supervisor_pid": process.spawn_result,
        "watched_pid": harness.resume_result,
        "launched_via": "bmad-loop resume",
    }
    assert intent["payload"]["resumed_from_run"] == "acme-20260801T000000000Z-aaaa"
    assert intent["payload"]["harness_run_id"] == "acme-hh01"
    assert intent["payload"]["story_key"] == "3.7"
    assert intent["payload"]["reason"] == "the frozen spec contradicts itself"
    assert intent["payload"]["spec_file"] == "spec-3-7.md"
    assert intent["payload"]["resolution_reference"] == harness.resolution_reference_result
    assert intent["payload"]["resolver"]
    assert outcome["payload"]["pid"] == harness.resume_result
    assert outcome["payload"]["harness_run_id"] == "acme-hh01"
    new_run_dir = loop_run._run_dir(home, slug, intent["run_id"])
    assert harness.resume_calls == [
        {
            "project": home,
            "run_id": "acme-hh01",
            "log_path": new_run_dir / loop_run._LOG_FILENAME,
        }
    ]
    assert harness.resolution_reference_calls == [(home, "acme-hh01", "3-7-escalation-deferral-and-resume")]
    assert process.spawn_calls, "a fresh supervisor sidecar is spawned"
    argv = process.spawn_calls[0]["argv"]
    assert argv[:3] == [sys.executable, "-m", "pyforge.marshal.supervisor"]
    assert argv[3] == str(home)
    assert argv[4] == slug
    assert argv[5] == intent["run_id"]
    assert argv[6] == str(harness.resume_result)


def test_resume_refuses_when_the_engine_is_still_alive(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.engine_liveness_result = "alive"
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage="escalation",
        paused_story_key="3-7-escalation-deferral-and-resume",
        paused_reason="the frozen spec contradicts itself",
        escalated_spec_file="spec-3-7.md",
        escalated_task_phase="pending",
        deferred=(),
    )

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=FakeProcess())

    assert exit_code != 0
    assert "MRS-LOOP-011" in capsys.readouterr().out
    assert harness.resume_calls == []


def test_resume_proceeds_with_a_null_resolution_reference_when_no_marker_exists(home):
    """I/O matrix: "Resolution marker absent" -- ``resolution_reference:
    null`` in the ``run-resume`` payload; resume still proceeds."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.resolution_reference_result = None
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["resolution_reference"] is None


def test_resume_omits_resolution_reference_from_the_report_when_there_is_none(home, capsys):
    """Follow-up review finding: the REPORT field is conditional, exactly
    like `story_key` -- the overwhelmingly common resume is an ordinary,
    never-escalated one, where a bare `resolution_reference: null` line
    reports on a field with no meaning outside a resolved escalation. The
    JOURNAL payload keeps it unconditionally (AD-45 names it as one of its
    four)."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.resolution_reference_result = None
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "resolution_reference" not in out
    intent = json.loads(fs.appended_lines[0][1])
    assert "resolution_reference" in intent["payload"]


def test_resume_picks_the_most_recent_prior_run_when_several_exist(home):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_prior_run(home, slug, "acme-20260801T000000000Z-aaaa")
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260802T000000000Z-bbbb", harness_run_id="acme-hh-newer")
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["resumed_from_run"] == "acme-20260802T000000000Z-bbbb"
    assert intent["payload"]["harness_run_id"] == "acme-hh-newer"


def test_resume_resolves_harness_run_id_from_a_chained_prior_resume(home):
    """The immediately prior run may itself have been minted by an earlier
    ``marshal factory resume`` -- its own outcome entry carries
    ``harness_run_id`` under ``kind: "run-resume"``, not ``"run-launch"``."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(
        home,
        slug,
        fs,
        run_id="acme-20260801T000000000Z-aaaa",
        harness_run_id="acme-hh02",
        kind="run-resume",
    )
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert harness.resume_calls[0]["run_id"] == "acme-hh02"


def test_resume_resolver_attribution_uses_getpass_getuser(home, monkeypatch):
    monkeypatch.setattr(loop_run.getpass, "getuser", lambda: "operator-42")
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    process = FakeProcess()

    run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["resolver"] == "operator-42"


def test_resume_resolver_falls_back_to_none_when_getpass_fails(home, monkeypatch):
    """Review finding (Story 3.7 pass 1): ``getpass.getuser()`` can raise
    ``OSError``/``KeyError`` when no pwd entry exists and none of
    LOGNAME/USER/LNAME/USERNAME is set -- a realistic condition in a
    detached/headless automation context, exactly where ``marshal factory
    resume`` is meant to run (AD-22). Must degrade to ``resolver: None``,
    never crash the command with a raw traceback."""

    def _raise():
        raise OSError("no such user")

    monkeypatch.setattr(loop_run.getpass, "getuser", _raise)
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["resolver"] is None


def test_resume_does_not_populate_ad45_fields_for_a_non_escalation_pause(home):
    """Review finding (Story 3.7 pass 1): ``paused_story_key`` is a GENERIC
    field shared by every bmad-loop pause reason (spec-approval,
    epic-boundary, a stories-mode checkpoint...), not just escalation.
    Before this fix, ``run_resume`` populated AD-45's back-reference fields
    for ANY paused_story_key regardless of pause type, producing a
    ``run-resume`` journal entry that looked exactly like an escalation was
    resolved when nothing of the sort happened."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage="spec-approval",
        paused_story_key="3.9",
        paused_reason="awaiting human plan review",
        escalated_spec_file="spec-3-9.md",
        escalated_task_phase=None,
        deferred=(),
    )
    harness.resolution_reference_result = "should-never-be-read"
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["story_key"] is None
    assert intent["payload"]["reason"] is None
    assert intent["payload"]["spec_file"] is None
    assert intent["payload"]["resolution_reference"] is None
    assert harness.resolution_reference_calls == []


def test_resume_warns_and_proceeds_when_live_status_read_fails(home, capsys):
    """Review finding (Story 3.7 pass 1): a live ``run_status_snapshot``
    read failure at exactly this gate must never be SILENT -- the gate's
    whole purpose is to positively confirm the escalation is resolved
    before letting resume proceed. Mirrors AD-32's own "a stale/unreadable
    sample degrades to a registered WARN, never a silent pass" precedent."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = None
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert "MRS-LOOP-012" in capsys.readouterr().out
    assert process.spawn_calls, "an unconfirmed (not positively-refused) status must not block resume"


def test_resume_text_output_labels_itself_factory_resume(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    process = FakeProcess()

    run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    out = capsys.readouterr().out
    assert out.startswith("factory resume:")
    assert "'acme'" in out


def test_resume_json_envelope_command_is_factory_resume(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    process = FakeProcess()

    run_resume(_resume_namespace(slug, fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    assert envelope["command"] == "factory resume"


# --- refusal: unresolved escalation (MRS-LOOP-010) ----------------------------------


def test_resume_refuses_when_escalation_is_unresolved(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage="escalation",
        paused_story_key="3.7",
        paused_reason="ambiguous",
        escalated_spec_file="spec-3-7.md",
        escalated_task_phase="escalated",
        deferred=(),
    )
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    out = capsys.readouterr().out
    assert "MRS-LOOP-010" in out
    assert fs.appended_lines == []
    assert process.spawn_calls == []
    assert "resume" not in harness.calls
    assert "resolution_reference" not in harness.calls


def test_resume_refusal_never_raises(home):
    """Refusal itself never raises (the I/O matrix's own Error Handling
    column)."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage="escalation",
        paused_story_key="3.7",
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase="escalated",
        deferred=(),
    )
    process = FakeProcess()
    run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)


# --- refusal: no resumable run (MRS-LOOP-011) ----------------------------------------


def test_resume_refuses_when_no_prior_run_exists(home, capsys):
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    out = capsys.readouterr().out
    assert "MRS-LOOP-011" in out
    assert fs.appended_lines == []
    assert process.spawn_calls == []


def test_resume_refuses_an_already_finished_run(home, capsys):
    """Follow-up review finding: `harness.resume` DETACHES (AD-22), so the
    child's exit code is invisible here -- and `bmad-loop resume`'s own FIRST
    act is to refuse an already-finished run (`run <id> already finished`,
    exit 1) AFTER starting normally. Without reading `RunState.finished` up
    front, `marshal factory resume` on a slug whose last run simply COMPLETED
    reported a pid, journaled a clean `run-resume` outcome, and spawned a
    supervisor for a resume that never happened."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage=None,
        paused_story_key=None,
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase=None,
        deferred=(),
        finished=True,
    )
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    out = capsys.readouterr().out
    assert "MRS-LOOP-011" in out
    assert "already finished" in out
    # Refused BEFORE any spawn, any journal write, and any run directory.
    assert harness.resume_calls == []
    assert fs.appended_lines == []
    assert process.spawn_calls == []


def test_resume_proceeds_for_a_run_that_is_not_finished(home):
    """The gate reads `finished` alone -- a stopped, crashed, or
    interrupted run is NOT finished, and `bmad-loop resume` resumes every
    one of those (its own `clear_pause()` re-arms them), so Marshal must
    never refuse them for lack of a `paused_stage`."""
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage=None,
        paused_story_key=None,
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase=None,
        deferred=(),
        finished=False,
    )
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert harness.resume_calls
    assert process.spawn_calls


def test_resume_refuses_when_harness_run_id_cannot_be_resolved(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    # A prior run directory exists, but its journal carries no matching
    # outcome entry -- fs.read_text returns None (unconfigured).
    _seed_prior_run(home, slug, "acme-20260801T000000000Z-aaaa")
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    out = capsys.readouterr().out
    assert "MRS-LOOP-011" in out
    assert process.spawn_calls == []


def test_resume_refuses_when_the_prior_journal_read_fails(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_prior_run(home, slug, "acme-20260801T000000000Z-aaaa")
    fs.fail_read_text = FsError("permission denied")
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-011" in capsys.readouterr().out


# --- shared pre-I/O gates (reused codes) ---------------------------------------------


def test_resume_rejects_a_malformed_slug(capsys):
    fs = FakeFs()
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace("../escaped"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.UNEVALUABLE)
    assert "MRS-LOOP-001" in capsys.readouterr().out
    assert fs.calls == []


def test_resume_rejects_an_unprovisioned_loop_home(capsys):
    fs = FakeFs()  # no dirs at all
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-002" in capsys.readouterr().out


def test_resume_rejects_a_dangling_tier3_backlink(home, capsys):
    fs = FakeFs(dirs={home})
    fs.tier3_dangling = True

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=FakeHarness(), process=FakeProcess())

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-002" in capsys.readouterr().out


# --- launch/journal failure paths ------------------------------------------------------


def test_resume_launch_failure_journals_a_failed_outcome(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    harness.fail_resume = HarnessError("cannot launch: bmad-loop not found")
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-003" in capsys.readouterr().out
    entries = [json.loads(line) for _, line, _ in fs.appended_lines]
    assert [e["kind"] for e in entries] == ["run-resume", "run-resume"]
    assert entries[1]["phase"] == "outcome"
    assert entries[1]["payload"]["pid"] is None
    assert "cannot launch" in entries[1]["payload"]["error"]
    assert process.spawn_calls == []


@pytest.mark.parametrize("write_succeeds", [True, False], ids=["write-took-effect", "write-failed"])
def test_resume_launch_failure_outcome_carries_escalation_applied(home, monkeypatch, write_succeeds):
    """Story 82.6: the FAILED launch outcome (``harness.resume`` raising)
    reports, like the successful one, whether the planned floor-raise took
    effect -- the intent named it, so the outcome must say what became of it."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    harness.fail_resume = HarnessError("cannot launch: bmad-loop not found")
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=_LAUNCH_LIMITS,
        deferred=(_deferred_story("3.6", attempt=2),),
        policy_toml=_BASELINE_POLICY_TOML,
    )
    if not write_succeeds:

        def failing_write(document, loop_home):
            raise HarnessPolicyWriteError("cannot write policy.toml: disk full")

        monkeypatch.setattr(loop_run, "write_policy_document", failing_write)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    entries = [json.loads(line) for _, line, _ in fs.appended_lines]
    assert [e["kind"] for e in entries] == ["run-resume", "run-resume"]
    assert entries[0]["payload"]["escalated"] is True
    assert entries[1]["phase"] == "outcome"
    assert entries[1]["payload"]["pid"] is None
    assert entries[1]["payload"]["escalation_applied"] is write_succeeds
    assert process.spawn_calls == []


def test_resume_outcome_write_failure_registers_a_warn_but_still_spawns(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    # Call #1 is the intent append; call #2 is the outcome append.
    fs.fail_append_line_on_call = 2
    harness = FakeHarness()
    process = FakeProcess()

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert "MRS-LOOP-006" in capsys.readouterr().out
    assert process.spawn_calls, "supervisor still spawned despite the journal gap"


def test_resume_supervisor_spawn_failure_registers_a_warn(home, capsys):
    slug = "acme"
    fs = FakeFs(dirs={home})
    _seed_resolvable_prior_run(home, slug, fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness()
    process = FakeProcess()
    process.fail_spawn = ProcessError("cannot launch: python not found")

    exit_code = run_resume(_resume_namespace(slug), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-LOOP-007" in out
    # Review finding (Story 3.7 pass 1): the message names the process that was
    # actually launched.
    assert "bmad-loop resume launched" in out
    assert "bmad-loop run launched" not in out


# --- no --epic/--story/--max-count, no --foreground -----------------------------------


@pytest.mark.parametrize("flag", ["--epic", "--story", "--max-count", "--foreground"])
def test_resume_cli_takes_no_story_selector_and_no_foreground(flag):
    """bmad-loop resume itself ignores scope selectors, rebuilding the
    engine from state-pinned scope only (the spec's own Never clause), and a
    resume is always detached."""
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    loop_run.add_factory_subparser(subparsers)

    argv = ["factory", "resume", "acme", flag]
    if flag in ("--epic", "--max-count"):
        argv.append("1")
    elif flag == "--story":
        argv.append("1.1")

    with pytest.raises(SystemExit):
        parser.parse_args(argv)


def test_resume_cli_accepts_slug_and_format():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    loop_run.add_factory_subparser(subparsers)

    args = parser.parse_args(["factory", "resume", "acme", "--format", "json"])

    assert args.slug == "acme"
    assert args.format == "json"
    # Story 139.7: the parser handler is the parked wrapper; the launch it guards is unchanged.
    assert args.handler.__wrapped__ is run_resume


# --- Story 3.12: retry-escalation floor-raise (AD-26) --------------------------------


_BASELINE_POLICY_TOML = (
    "[limits]\n"
    "max_dev_attempts = 2\n"
    "max_review_cycles = 3\n"
    "\n"
    "[adapter]\n"
    'model = "sonnet"\n'
    "\n"
    "[adapter.review]\n"
    'model = "opus"\n'
)


def _deferred_story(story_key: str, *, attempt: int = 0, review_cycle: int = 0) -> DeferredStory:
    return DeferredStory(
        story_key=story_key,
        reason=None,
        attempt=attempt,
        branch="",
        worktree_path="",
        spec_file=None,
        review_cycle=review_cycle,
    )


def _seed_resume_with_deferred(
    home: Path,
    fs: FakeFs,
    harness: FakeHarness,
    *,
    deferred: tuple[DeferredStory, ...],
    policy_toml: str = _BASELINE_POLICY_TOML,
) -> None:
    _seed_resolvable_prior_run(home, "acme", fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage=None,
        paused_story_key=None,
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase=None,
        deferred=deferred,
    )
    fs.read_text_contents[home / ".bmad-loop" / "policy.toml"] = policy_toml


def test_resume_escalates_a_struggling_deferred_story_to_the_review_model(home, capsys):
    """The I/O matrix's own "Struggling story resumed" row -- also the
    "undeclared story, unpopulated model_tier_map" row (today's majority
    case): no tier map is involved at all, only the template's own baseline
    sonnet/review-opus pair on disk, which is still a real floor to escalate
    from, never a no-op."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(home, fs, harness, deferred=(_deferred_story("3.6", attempt=2, review_cycle=0),))

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is True
    assert intent["payload"]["escalated_stories"] == ["3.6"]
    assert intent["payload"]["from_model"] == "sonnet"
    assert intent["payload"]["to_model"] == "opus"
    # Review finding: the decision must also be visible in the DEFAULT
    # (text, non-JSON) output -- the surface an unattended operator
    # actually reads.
    out = capsys.readouterr().out
    assert "escalated: True" in out
    assert "escalated_stories: 3.6" in out
    assert "from_model: 'sonnet'" in out
    assert "to_model: 'opus'" in out
    written = (home / ".bmad-loop" / "policy.toml").read_text(encoding="utf-8")
    assert tomllib.loads(written)["adapter"]["model"] == "opus"
    assert process.spawn_calls, "the resume must still proceed and spawn a supervisor"


def test_resume_escalates_only_the_crossing_stories_among_several_deferred(home):
    """Review finding: every prior resume-level scenario passed exactly one
    ``DeferredStory`` -- this proves ``escalated_stories`` names EXACTLY the
    subset that actually crossed its own ceiling, not every deferred story
    in the run."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(
        home,
        fs,
        harness,
        deferred=(
            _deferred_story("3.5", attempt=0, review_cycle=0),
            _deferred_story("3.6", attempt=2, review_cycle=0),
            _deferred_story("3.7", attempt=1, review_cycle=1),
        ),
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is True
    assert intent["payload"]["escalated_stories"] == ["3.6"]


def test_resume_escalates_on_a_review_cycle_ceiling_through_the_full_pipeline(home):
    """Review finding: ``evaluate_retry_escalation``'s own unit tests cover
    the ``review_cycle >= max_review_cycles`` branch in isolation, but every
    ``run_resume``-level scenario until now triggered only via ``attempt``
    -- this exercises the review-cycle axis end to end through
    ``_plan_retry_escalation``/``_write_retry_escalation``/the journal payload."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(home, fs, harness, deferred=(_deferred_story("3.6", attempt=0, review_cycle=3),))

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is True
    assert intent["payload"]["escalated_stories"] == ["3.6"]
    assert intent["payload"]["from_model"] == "sonnet"
    assert intent["payload"]["to_model"] == "opus"


def test_resume_rejects_a_non_positive_max_dev_attempts_ceiling(home):
    """Review finding (both reviewers, independently): an unguarded
    ``max_dev_attempts = 0`` would make ``story.attempt >= 0`` trivially
    true for every deferred story, escalating on EVERY resume regardless of
    real struggle. ``render_policy_toml`` already floors this at render
    time, but this read-back parses a file that could have been hand-edited
    since -- the guard must hold here too."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    zero_ceiling_policy = (
        "[limits]\n"
        "max_dev_attempts = 0\n"
        "max_review_cycles = 3\n"
        "\n"
        "[adapter]\n"
        'model = "sonnet"\n'
        "\n"
        "[adapter.review]\n"
        'model = "opus"\n'
    )
    _seed_resume_with_deferred(
        home,
        fs,
        harness,
        deferred=(_deferred_story("3.6", attempt=0, review_cycle=0),),
        policy_toml=zero_ceiling_policy,
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert not (home / ".bmad-loop" / "policy.toml").exists(), "no write must occur"


def test_resume_rejects_a_boolean_max_dev_attempts_ceiling(home):
    """Review finding: ``bool`` is an ``int`` subclass in Python --
    ``max_dev_attempts = true`` in a hand-edited TOML file would otherwise
    silently pass ``isinstance(..., int)`` and become ceiling ``1``."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    boolean_ceiling_policy = (
        "[limits]\n"
        "max_dev_attempts = true\n"
        "max_review_cycles = 3\n"
        "\n"
        "[adapter]\n"
        'model = "sonnet"\n'
        "\n"
        "[adapter.review]\n"
        'model = "opus"\n'
    )
    _seed_resume_with_deferred(
        home,
        fs,
        harness,
        deferred=(_deferred_story("3.6", attempt=1, review_cycle=0),),
        policy_toml=boolean_ceiling_policy,
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert not (home / ".bmad-loop" / "policy.toml").exists(), "no write must occur"


def test_resume_does_not_escalate_a_fresh_deferred_story(home):
    """A deferred story whose attempt/review_cycle are both below their own
    run's configured ceilings never triggers the floor-raise -- no write,
    `escalated: false`."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(home, fs, harness, deferred=(_deferred_story("3.6", attempt=1, review_cycle=0),))

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert intent["payload"]["escalated_stories"] is None
    assert intent["payload"]["from_model"] is None
    assert intent["payload"]["to_model"] is None
    assert not (home / ".bmad-loop" / "policy.toml").exists(), "no write must occur"


def test_resume_no_deferred_stories_never_escalates(home):
    """`deferred == ()` (a resume with nothing currently deferred) is a
    no-op, checked before any policy.toml read at all."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(home, fs, harness, deferred=())

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert not (home / ".bmad-loop" / "policy.toml").exists()


def test_resume_already_escalated_policy_does_not_rewrite_or_refire(home):
    """The mechanism's own "bounded" AC: an on-disk policy.toml whose
    `[adapter].model` already equals `[adapter.review].model` produces no
    write and no re-fire on a subsequent resume of a still-struggling
    story."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    already_escalated = (
        "[limits]\n"
        "max_dev_attempts = 2\n"
        "max_review_cycles = 3\n"
        "\n"
        "[adapter]\n"
        'model = "opus"\n'
        "\n"
        "[adapter.review]\n"
        'model = "opus"\n'
    )
    _seed_resume_with_deferred(
        home,
        fs,
        harness,
        deferred=(_deferred_story("3.6", attempt=5, review_cycle=0),),
        policy_toml=already_escalated,
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert not (home / ".bmad-loop" / "policy.toml").exists(), "no write must occur"


def test_resume_policy_write_failure_registers_mrs_loop_016_and_proceeds(home, capsys):
    """An unwritable `.bmad-loop` directory must never abort an
    already-viable resume -- it registers MRS-LOOP-016 (WARN) and the
    resume still proceeds un-escalated."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_with_deferred(home, fs, harness, deferred=(_deferred_story("3.6", attempt=2, review_cycle=0),))
    # Occupy `.bmad-loop` with a plain file so write_policy_document's own
    # `mkdir(parents=True, exist_ok=True)` raises OSError.
    (home / ".bmad-loop").write_text("not a directory", encoding="utf-8")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-LOOP-016" in out
    # Story 82.6: the intent is the write-ahead record -- it names the
    # escalation that was ATTEMPTED; the outcome says it was not applied and
    # the report says `escalated: False`.
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is True
    assert (intent["payload"]["from_model"], intent["payload"]["to_model"]) == ("sonnet", "opus")
    assert _outcome_payload_of(fs)["escalation_applied"] is False
    assert "escalated: False" in out
    assert harness.resume_calls, "the resume must still proceed"
    assert process.spawn_calls, "a supervisor must still be spawned"


def test_resume_missing_status_snapshot_skips_escalation(home, capsys):
    """The I/O matrix's own "status_snapshot unreadable" row: MRS-LOOP-012
    already fires for this; escalation is skipped too, never attempted."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resolvable_prior_run(home, "acme", fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness.run_status_snapshot_result = None
    fs.read_text_contents[home / ".bmad-loop" / "policy.toml"] = _BASELINE_POLICY_TOML

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert "MRS-LOOP-012" in capsys.readouterr().out
    intent = json.loads(fs.appended_lines[0][1])
    assert intent["payload"]["escalated"] is False
    assert not (home / ".bmad-loop" / "policy.toml").exists()


# --- Story 82.6: launch-time ceilings + journal-before-policy-write (DW-3-12-1, DW-3-12-3) ---


_PRIOR_RUN_ID = "acme-20260801T000000000Z-aaaa"
_RERENDERED_POLICY_TOML = _BASELINE_POLICY_TOML.replace("max_dev_attempts = 2", "max_dev_attempts = 4")
_LAUNCH_LIMITS = {"max_dev_attempts": 2, "max_review_cycles": 3}


def _launch_intent_line(run_id: str, *, limits: object | None, preview: list[str] | None = None) -> str:
    """A ``run-launch`` INTENT journal line the way a launch writes one,
    carrying ``limits`` verbatim (``None`` omits the field -- a launch from
    before Story 82.6). Its id is the ``loop-1``/0 pair ``_outcome_line``'s
    outcome already names as its ``intent_id``."""
    payload: dict[str, object] = {"epic": None, "story": None, "max_count": None, "preview": preview or ["3.6"]}
    if limits is not None:
        payload["limits"] = limits
    entry = build_entry(
        id=JournalEntryId("loop-1", 0),
        ts="2026-08-01T00:00:00.000Z",
        run_id=run_id,
        kind="run-launch",
        phase=Phase.INTENT,
        payload=payload,
    )
    return prepare_for_write(entry).line


def _seed_launched_run(
    home: Path, fs: FakeFs, *, run_id: str = _PRIOR_RUN_ID, harness_run_id: str = "acme-hh01", limits: object | None
) -> Path:
    """A prior Marshal run whose journal holds a launch intent recording
    ``limits`` and the launch outcome naming ``harness_run_id``."""
    prior_dir = _seed_prior_run(home, "acme", run_id)
    fs.read_text_contents[prior_dir / loop_run._JOURNAL_FILENAME] = (
        _launch_intent_line(run_id, limits=limits) + "\n" + _outcome_line(run_id, harness_run_id=harness_run_id) + "\n"
    )
    return prior_dir


def _seed_resume_over_launched_run(
    home: Path,
    fs: FakeFs,
    harness: FakeHarness,
    *,
    limits: object | None,
    deferred: tuple[DeferredStory, ...],
    policy_toml: str,
) -> None:
    """``_seed_resume_with_deferred``'s sibling for a prior run that journaled
    a launch intent: the on-disk ``policy.toml`` is both what ``run_resume``
    reads (through ``fs``) and a real file for the write to land on."""
    _seed_launched_run(home, fs, limits=limits)
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage=None,
        paused_story_key=None,
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase=None,
        deferred=deferred,
    )
    _seed_policy_file(home, fs, policy_toml)


def _seed_policy_file(home: Path, fs: FakeFs, policy_toml: str) -> Path:
    """Put ``policy_toml`` on disk at the loop home's ``policy.toml`` -- a real
    file (what the writers replace) and the ``fs`` read the commands plan from."""
    policy_path = home / ".bmad-loop" / "policy.toml"
    policy_path.parent.mkdir(parents=True, exist_ok=True)
    policy_path.write_text(policy_toml, encoding="utf-8")
    fs.read_text_contents[policy_path] = policy_toml
    return policy_path


def _outcome_payload_of(fs: FakeFs) -> dict[str, object]:
    return json.loads(fs.appended_lines[1][1])["payload"]


def test_resume_escalates_against_the_ceilings_the_launch_recorded_not_the_rerendered_policy(home):
    """Story 82.6, AC 1 (DW-3-12-1): a run launched under
    ``max_dev_attempts = 2`` whose story deferred at attempt 2, with the loop
    home's ``policy.toml`` re-rendered since to say 4 -- escalation still
    fires, because the counters are judged against the ceilings the launch
    journaled. (Reverted to the on-disk read, attempt 2 < 4 and nothing
    escalates.)"""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=_LAUNCH_LIMITS,
        deferred=(_deferred_story("3.6", attempt=2),),
        policy_toml=_RERENDERED_POLICY_TOML,
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    intent = json.loads(fs.appended_lines[0][1])["payload"]
    assert intent["escalated"] is True
    assert intent["escalated_stories"] == ["3.6"]
    assert (intent["from_model"], intent["to_model"]) == ("sonnet", "opus")
    assert _outcome_payload_of(fs)["escalation_applied"] is True
    written = tomllib.loads((home / ".bmad-loop" / "policy.toml").read_text(encoding="utf-8"))
    assert written["adapter"]["model"] == "opus"
    # The re-rendered ceiling is untouched: only the model was floor-raised.
    assert written["limits"]["max_dev_attempts"] == 4


def test_resume_chained_off_a_resume_still_reads_the_launch_runs_ceilings(home):
    """The run a resume chains off is usually itself a ``run-resume`` (the
    newest run directory), whose journal records no launch -- the ceilings
    come from the OLDER run whose ``run-launch`` outcome names the same
    ``harness_run_id``."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=_LAUNCH_LIMITS,
        deferred=(_deferred_story("3.6", attempt=2),),
        policy_toml=_RERENDERED_POLICY_TOML,
    )
    chained_id = "acme-20260802T000000000Z-bbbb"
    chained_dir = _seed_prior_run(home, "acme", chained_id)
    fs.read_text_contents[chained_dir / loop_run._JOURNAL_FILENAME] = (
        _outcome_line(chained_id, kind="run-resume", harness_run_id="acme-hh01") + "\n"
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert json.loads(fs.appended_lines[0][1])["payload"]["resumed_from_run"] == chained_id
    assert json.loads(fs.appended_lines[0][1])["payload"]["escalated"] is True
    assert _outcome_payload_of(fs)["escalation_applied"] is True


def test_resume_reads_the_ceilings_from_a_launch_intent_offloaded_to_a_sidecar(home):
    """An intent past AD-30's 4 KiB threshold journals only a ``sidecar_ref``
    -- the recorded ceilings must still be recovered from the blob."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    prior_dir = _seed_prior_run(home, "acme", _PRIOR_RUN_ID)
    big_intent = build_entry(
        id=JournalEntryId("loop-1", 0),
        ts="2026-08-01T00:00:00.000Z",
        run_id=_PRIOR_RUN_ID,
        kind="run-launch",
        phase=Phase.INTENT,
        payload={
            "epic": None,
            "story": None,
            "max_count": None,
            "preview": [f"1.{n}" for n in range(1, 701)],
            "limits": _LAUNCH_LIMITS,
        },
    )
    prepared = prepare_for_write(big_intent)
    assert prepared.sidecar_relative_path is not None, "the fixture must exceed the sidecar threshold"
    fs.read_text_contents[prior_dir / prepared.sidecar_relative_path] = prepared.sidecar_content
    fs.read_text_contents[prior_dir / loop_run._JOURNAL_FILENAME] = (
        prepared.line + "\n" + _outcome_line(_PRIOR_RUN_ID, harness_run_id="acme-hh01") + "\n"
    )
    harness.run_status_snapshot_result = RunStatusSnapshot(
        paused_stage=None,
        paused_story_key=None,
        paused_reason=None,
        escalated_spec_file=None,
        escalated_task_phase=None,
        deferred=(_deferred_story("3.6", attempt=2),),
    )
    _seed_policy_file(home, fs, _RERENDERED_POLICY_TOML)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert _outcome_payload_of(fs)["escalation_applied"] is True


@pytest.mark.parametrize(
    "recorded",
    [
        pytest.param(None, id="launch-recorded-nothing"),
        pytest.param({"max_dev_attempts": 0, "max_review_cycles": 3}, id="non-positive"),
        pytest.param({"max_dev_attempts": True, "max_review_cycles": 3}, id="boolean"),
        pytest.param({"max_dev_attempts": 2}, id="missing-key"),
        pytest.param("two-and-three", id="not-a-mapping"),
    ],
)
@pytest.mark.parametrize(
    ("on_disk_policy", "escalates"),
    [
        pytest.param(_BASELINE_POLICY_TOML, True, id="on-disk-ceiling-reached"),
        pytest.param(_RERENDERED_POLICY_TOML, False, id="on-disk-ceiling-not-reached"),
    ],
)
def test_resume_with_no_usable_recorded_ceilings_reads_the_on_disk_policy(home, recorded, on_disk_policy, escalates):
    """Story 82.6, AC 2: a run whose launch entry records no (valid)
    ceilings escalates against the on-disk ``policy.toml``, exactly as before
    -- a malformed record counts as none."""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=recorded,
        deferred=(_deferred_story("3.6", attempt=2),),
        policy_toml=on_disk_policy,
    )

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert json.loads(fs.appended_lines[0][1])["payload"]["escalated"] is escalates
    written = tomllib.loads((home / ".bmad-loop" / "policy.toml").read_text(encoding="utf-8"))
    assert (written["adapter"]["model"] == "opus") is escalates


@pytest.mark.parametrize(
    ("failure", "message"),
    [
        pytest.param("fail_create_dir_exclusive", "cannot create run directory", id="run-directory-creation"),
        pytest.param("fail_append_line", "cannot journal the resume intent", id="intent-append"),
    ],
)
def test_resume_failing_before_its_intent_is_durable_leaves_policy_toml_unchanged(home, capsys, failure, message):
    """Story 82.6, AC 4 (DW-3-12-3): with an escalation to apply, a failure
    creating the run directory (or appending the intent) leaves
    ``policy.toml`` byte-identical -- the floor-raise is written only after
    its intent. (Reverted to the old ordering, the file already says opus.)"""
    fs = FakeFs(dirs={home})
    harness = FakeHarness()
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=_LAUNCH_LIMITS,
        deferred=(_deferred_story("3.6", attempt=2),),
        policy_toml=_BASELINE_POLICY_TOML,
    )
    policy_path = home / ".bmad-loop" / "policy.toml"
    before = policy_path.read_bytes()
    setattr(fs, failure, FsError("disk full"))

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    envelope = json.loads(capsys.readouterr().out)
    assert any(f["code"] == "MRS-LOOP-003" and message in f["message"] for f in envelope["findings"])
    assert envelope["data"]["escalated"] is False
    assert policy_path.read_bytes() == before
    assert not harness.resume_calls


def test_resume_journals_the_floor_raise_before_it_writes_policy_toml(home, monkeypatch):
    """Story 82.6, AC 5 (resume half): at the moment ``policy.toml`` is
    written, the durable (fsynced) intent already names the change -- from and
    to model and the stories that triggered it."""
    events: list[str] = []
    fs = FakeFs(dirs={home}, events=events)
    harness = FakeHarness(events=events)
    process = FakeProcess()
    _seed_resume_over_launched_run(
        home,
        fs,
        harness,
        limits=_LAUNCH_LIMITS,
        deferred=(_deferred_story("3.6", attempt=2), _deferred_story("3.7", attempt=1)),
        policy_toml=_BASELINE_POLICY_TOML,
    )
    seen: list[list[tuple[dict[str, object], bool]]] = []
    real_write = loop_run.write_policy_document

    def spy(document, loop_home):
        events.append("write-policy")
        seen.append([(json.loads(line), fsync) for _, line, fsync in fs.appended_lines])
        return real_write(document, loop_home)

    monkeypatch.setattr(loop_run, "write_policy_document", spy)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    assert len(seen) == 1
    ((intent, intent_fsync),) = seen[0]
    assert intent["phase"] == "intent"
    assert intent_fsync is True
    assert intent["payload"]["escalated"] is True
    assert intent["payload"]["escalated_stories"] == ["3.6"]
    assert (intent["payload"]["from_model"], intent["payload"]["to_model"]) == ("sonnet", "opus")
    assert harness.resume_calls, "the resume itself still ran after the write"
    # The rewrite lands before the harness is told to resume -- `bmad-loop
    # resume` reads policy.toml once, at start-up, so a later write is moot.
    assert events.index("write-policy") < events.index("resume")
    assert _outcome_payload_of(fs)["escalation_applied"] is True


# =============================================================================
# Story 82.4 (DW-FU-3-4-7): the supervisor spawn is journaled
# =============================================================================


def _spawn_entries(fs: FakeFs) -> list[dict]:
    entries = [json.loads(line) for _, line, _ in fs.appended_lines]
    return [entry for entry in entries if entry["kind"] == "supervisor-spawn"]


def _resume_setup(home: Path, *, events: list[str] | None = None) -> tuple[FakeFs, FakeHarness, FakeProcess]:
    fs = FakeFs(dirs={home}, events=events)
    _seed_resolvable_prior_run(home, "acme", fs, run_id="acme-20260801T000000000Z-aaaa", harness_run_id="acme-hh01")
    harness = FakeHarness(events=events)
    harness.resolution_reference_result = None
    return fs, harness, FakeProcess(events=events)


def test_resume_journals_one_supervisor_spawn_observation_carrying_the_sidecar_pid(home):
    fs, harness, process = _resume_setup(home)
    process.spawn_result = 565656

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    [spawn] = _spawn_entries(fs)
    assert spawn["payload"] == {
        "supervisor_pid": 565656,
        "watched_pid": harness.resume_result,
        "launched_via": "bmad-loop resume",
    }


def test_resume_journals_one_supervisor_spawn_observation_carrying_the_spawn_error(home):
    fs, harness, process = _resume_setup(home)
    process.fail_spawn = ProcessError("cannot launch: python not found")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    [spawn] = _spawn_entries(fs)
    assert spawn["payload"]["supervisor_pid"] is None
    assert "cannot launch: python not found" in spawn["payload"]["error"]
    assert spawn["payload"]["launched_via"] == "bmad-loop resume"


def test_resume_a_failing_spawn_observation_append_is_mrs_loop_018_and_never_changes_the_outcome(home, capsys):
    fs, harness, process = _resume_setup(home)
    fs.fail_append_line_on_call = 3

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    envelope = json.loads(capsys.readouterr().out)
    assert "MRS-LOOP-018" in [finding["code"] for finding in envelope["findings"]]
    assert envelope["data"]["supervisor_pid"] == process.spawn_result


# --- the supervisor sidecar a resume spawns, and what it reports ---------------------


def test_resume_json_output_validates_against_the_envelope_schema(home, capsys):
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=payload, schema=compose(BASE_ENVELOPE_SCHEMA, schema))
    assert payload["command"] == "factory resume"
    assert payload["status"] == "ok"


def test_resume_unreadable_tier3_backlink_exits_cleanly_as_mrs_loop_002(home, capsys):
    """Review finding (Blind Hunter + Edge Case Hunter, both verified live):
    ``fs.read_symlink_target`` was the ONLY unguarded ``FsPort`` call left in
    ``run_resume`` -- added by the PREVIOUS pass's own backlink-gate fix. It
    raises ``FsError`` on any ``OSError``, and ``main()`` catches only
    ``SystemExit``/``KeyboardInterrupt``, so an unsearchable ancestor
    surfaced as a raw traceback instead of the clean refusal every other
    precondition in this function produces."""
    fs, harness, process = _resume_setup(home)
    fs.fail_read_symlink_target = FsError("cannot read symlink: Permission denied")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-002" in capsys.readouterr().out
    # Refused BEFORE the first write, exactly as an absent backlink is.
    assert "create_dir_exclusive" not in fs.calls
    assert "append_line" not in fs.calls
    assert harness.resume_calls == []


def test_resume_spawns_the_supervisor_with_the_expected_argv(home):
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    [call] = process.spawn_calls
    run_id = json.loads(fs.appended_lines[0][1])["run_id"]
    assert call["argv"] == [
        sys.executable,
        "-m",
        "pyforge.marshal.supervisor",
        str(home),
        "acme",
        run_id,
        str(harness.resume_result),
        str(call["log_path"]),
        # Story 3.5's 6th positional: the effective idle_threshold_minutes
        # (core.policy.DEFAULT_POLICY's own value -- no project-policy file
        # exists for the "acme" slug this test fixture uses).
        "25",
        # Story 3.6's 7th-10th positionals: the 4 budget ceilings, likewise
        # DEFAULT_POLICY's own values.
        "50000000",
        "500000000",
        "1440",
        "2880",
        # Story 82.5's 11th positional: the usage-staleness window,
        # `max(idle_threshold_minutes, RENDERED_SESSION_TIMEOUT_MIN)` -- the
        # rendered 180-minute session timeout, not the 25-minute idle
        # threshold that used to double as the window.
        "180",
    ]
    assert call["cwd"] == home
    assert call["log_path"].name == "supervisor.log"
    # A SEPARATE file from the harness's own redirected log.
    assert call["log_path"] != harness.resume_calls[0]["log_path"]


def test_resume_passes_the_idle_threshold_as_the_staleness_window_when_it_exceeds_the_session_timeout(
    home, tmp_path, monkeypatch
):
    """Story 82.5 (DW-FU-3-6-6): the window is ``max(idle_threshold_minutes,
    RENDERED_SESSION_TIMEOUT_MIN)`` -- an operator who tunes the idle ladder
    PAST the session timeout does not get a shorter staleness window than the
    ladder window."""
    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text("idle_threshold_minutes = 240\n", encoding="utf-8")
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda slug: policy_path)
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    [call] = process.spawn_calls
    assert call["argv"][8] == "240"  # the idle ladder's own window
    assert call["argv"][13] == "240"  # the staleness window follows it


def test_resume_floors_the_staleness_window_at_the_session_timeout_for_a_short_idle_threshold(
    home, tmp_path, monkeypatch
):
    """The 25-minute default (and anything shorter) used to double as the
    window, leaving both token ceilings dark from minute 25 of a session that
    may run 180: the window the supervisor is spawned with is floored at the
    rendered session timeout while the idle ladder keeps its own threshold."""
    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text("idle_threshold_minutes = 0.5\n", encoding="utf-8")
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda slug: policy_path)
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    [call] = process.spawn_calls
    assert call["argv"][8] == "0.5"
    assert call["argv"][13] == str(loop_run.RENDERED_SESSION_TIMEOUT_MIN)


def test_resume_surfaces_a_malformed_idle_threshold_minutes_project_policy_finding(home, tmp_path, monkeypatch, capsys):
    """Review finding: ``policy.compose()``'s own ``Finding`` list for the
    ``idle_threshold_minutes`` lookup used to be captured into a variable
    that was never looked at again -- a malformed override in the
    project's own ``marshal-policy.toml`` produced a real
    ``MRS-POLICY-003`` finding that never reached the operator, and the
    effective value silently fell back to the code default with zero
    diagnostic. It must now be surfaced into this command's own findings.

    But NOT by splicing them in verbatim (second review finding): every
    ``MRS-POLICY-00{1,2,3,4,6}`` classifies ``Verdict.UNEVALUABLE`` -> exit
    1, which is right for ``marshal config`` (whose whole job IS the policy)
    and wrong here, where the policy is a supplementary input read AFTER a
    real harness process is already live. Any unknown key or malformed value
    ANYWHERE in a project's policy file would exit 1 over a successfully
    launched, supervised run -- and a
    caller that retries on non-zero would then double-dispatch the same
    story, the exact hazard this story's own Design Notes give as the reason
    ``stop``+``resume`` is the retry primitive. One WARN-tier
    ``MRS-LOOP-008`` carries every underlying message instead."""
    fs, harness, process = _resume_setup(home)

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text('idle_threshold_minutes = "not-a-number"\n', encoding="utf-8")
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda slug: policy_path)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    findings_by_code = {finding["code"]: finding for finding in envelope["findings"]}
    assert "MRS-LOOP-008" in findings_by_code
    assert findings_by_code["MRS-LOOP-008"]["severity"] == "warn"
    # The underlying policy finding's own code and message survive into the
    # re-tiered one -- the diagnostic is preserved, only its verdict tier is
    # not inherited.
    assert "MRS-POLICY-003" in findings_by_code["MRS-LOOP-008"]["message"]
    assert "MRS-POLICY-003" not in findings_by_code, "verbatim splice inverts the verdict"
    # The launch itself succeeded, so the command succeeds: a malformed
    # supplementary value must never re-classify a live, already-launched,
    # supervised run as a failure.
    assert exit_code == EXIT_OK
    assert "supervisor_pid" in envelope["data"]
    assert harness.resume_calls  # the harness launch was actually attempted


def test_resume_never_aborts_a_live_launch_over_an_unreadable_project_policy(home, tmp_path, monkeypatch, capsys):
    """Review finding: this read is the LAST step on the post-launch path.
    By the time it runs a real bmad-loop process is already live and
    journalled, and the detached supervisor has not been spawned yet -- so
    anything escaping here leaves the worst state this command can produce
    (a running, UNSUPERVISED harness) and exits non-zero, which invites the
    caller to retry and double-dispatch the very story the live run is
    already working.

    Catching only ``PolicyIOError`` was under-inclusive against this
    module's own stated rule that the read "must never abort an otherwise-
    successful harness launch": ``tomllib.load`` raises a bare
    ``RecursionError`` on a deeply nested document, which is neither an
    ``OSError`` nor a ``ValueError`` and passed straight through."""
    fs, harness, process = _resume_setup(home)

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text("idle_threshold_minutes = 30\n", encoding="utf-8")
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda slug: policy_path)

    def _explode(path):
        raise RecursionError("maximum recursion depth exceeded")

    monkeypatch.setattr(loop_run, "_read_project_policy", _explode)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    # The launch stands, the supervisor is still spawned, and the threshold
    # simply falls back to its composed default.
    assert exit_code == EXIT_OK
    assert "supervisor_pid" in envelope["data"]
    assert harness.resume_calls


def test_the_supervisor_accepts_the_argv_a_resume_actually_builds(home, monkeypatch, capsys):
    """Review finding: the two halves of this story's deliberately-
    unimportable boundary were pinned only by matching LITERALS -- this
    module restates the argv it expects, and ``test_supervisor.py``
    restates the argv its own parser accepts, with nothing driving one
    against the other. A later story adding a sixth required argument, or
    tightening ``run_id`` validation, updates the supervisor's own tests,
    leaves this module's literal untouched, and both suites stay green
    while every real sidecar exits 1 with ``usage:`` into ``supervisor.log``
    and every run silently goes unsupervised.

    Worse, misordering is absorbed silently rather than loudly: a
    slug/run_id SWAP passes BOTH of ``main()``'s own gates (a minted run id
    is a valid slug, and a slug is a valid run id), so it degrades to an
    inert exit 0 rather than an error.

    This drives the argv ``run_resume`` genuinely produced through the
    supervisor's OWN ``main()`` and asserts the eleven values it recovers
    compose the SAME run directory ``run_resume`` wrote its journal into.
    ``run_supervisor`` is stubbed out, so this stays pure parsing --
    ``test_supervisor_run_path_agreement.py`` pins the path helpers
    themselves; this pins the interface that feeds them.

    A test module is not part of the ``pyforge.marshal`` package, so
    importing both sides here does not touch the AD-9 contract."""
    from pyforge.marshal.supervisor import __main__ as supervisor_main

    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)
    assert exit_code == EXIT_OK
    [call] = process.spawn_calls
    argv = call["argv"]

    # The journal `run_resume` itself appended to -- the file the sidecar this
    # argv launches must find its own run-launch entry in.
    journal_path = fs.appended_lines[0][0]

    recovered: list[tuple[Path, str, str, int, Path, float, float, float, float, float, float]] = []

    def _fake_run_supervisor(
        home,
        slug,
        run_id,
        watched_pid,
        log_path,
        idle_threshold_minutes,
        max_tokens_per_story,
        max_tokens_per_run,
        max_wall_clock_minutes_per_story,
        max_wall_clock_minutes_per_run,
        staleness_window_minutes,
    ):
        recovered.append(
            (
                home,
                slug,
                run_id,
                watched_pid,
                log_path,
                idle_threshold_minutes,
                max_tokens_per_story,
                max_tokens_per_run,
                max_wall_clock_minutes_per_story,
                max_wall_clock_minutes_per_run,
                staleness_window_minutes,
            )
        )
        return 0

    monkeypatch.setattr(supervisor_main, "run_supervisor", _fake_run_supervisor)

    # `[:3]` is the interpreter invocation; the supervisor's own `main()`
    # parses exactly the tail.
    assert argv[:3] == [sys.executable, "-m", "pyforge.marshal.supervisor"]
    assert supervisor_main.main(argv[3:]) == 0, capsys.readouterr().err

    [
        (
            got_home,
            got_slug,
            got_run_id,
            got_pid,
            got_log,
            got_threshold,
            got_max_tokens_per_story,
            got_max_tokens_per_run,
            got_max_wall_clock_minutes_per_story,
            got_max_wall_clock_minutes_per_run,
            got_staleness_window_minutes,
        )
    ] = recovered
    assert supervisor_main._run_dir(got_home, got_slug, got_run_id) / supervisor_main._JOURNAL_FILENAME == journal_path
    assert got_pid == harness.resume_result
    assert got_log == call["log_path"]
    assert got_threshold == 25.0
    assert got_max_tokens_per_story == 50_000_000.0
    assert got_max_tokens_per_run == 500_000_000.0
    assert got_max_wall_clock_minutes_per_story == 1_440.0
    assert got_max_wall_clock_minutes_per_run == 2_880.0
    assert got_staleness_window_minutes == 180.0


def test_resume_spawns_the_supervisor_after_the_outcome_append(home):
    """The spec's own ordering requirement: the spawn is the LAST step.

    The supervisor's inert-check accepts the INTENT entry too, which is
    written ``fsync=True`` before the launch, so ownership is provable at any
    point after it. The ordering is required because it keeps this command's intent/outcome pair closed before a SECOND
    writer (the sidecar) ever opens the same journal."""
    events: list[str] = []
    fs, harness, process = _resume_setup(home, events=events)

    run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    resume_index = events.index("resume")
    spawn_index = events.index("spawn_detached")
    append_indices = [i for i, event in enumerate(events) if event == "append_line"]
    assert len(append_indices) == 3  # intent, outcome, then the supervisor-spawn observation
    outcome_append_index = append_indices[1]
    assert resume_index < outcome_append_index < spawn_index
    # Story 82.4: the spawn observation records the attempt, so it follows it.
    assert spawn_index < append_indices[2]


def test_resume_reports_the_supervisor_pid_in_json_and_text(home, capsys):
    fs, harness, process = _resume_setup(home)
    process.spawn_result = 555555

    run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)
    out = capsys.readouterr().out
    assert "supervisor_pid: 555555" in out

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)
    envelope = json.loads(capsys.readouterr().out)
    assert envelope["data"]["supervisor_pid"] == 555555


def test_resume_supervisor_spawn_failure_omits_supervisor_pid_from_data(home, capsys):
    fs, harness, process = _resume_setup(home)
    process.fail_spawn = ProcessError("cannot launch: python not found")

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    assert "supervisor_pid" not in envelope["data"]


def test_resume_no_supervisor_spawn_attempted_when_the_harness_launch_itself_fails(home, capsys):
    """A harness launch failure returns BEFORE the new spawn step is ever
    reached -- there is no live process to supervise."""
    fs, harness, process = _resume_setup(home)
    harness.fail_resume = HarnessError("bmad-loop binary not found")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code != EXIT_OK
    assert process.spawn_calls == []
    assert "MRS-LOOP-007" not in capsys.readouterr().out


@pytest.mark.parametrize("command", ["resume", "attach"], ids=["resume", "attach"])
def test_loop_home_root_resolution_failure_is_mrs_loop_002(monkeypatch, capsys, command):
    """The ``except (RuntimeError, OSError)`` arm around ``_home_path`` exists
    in BOTH ``run_resume`` and ``run_attach`` and neither was covered (review
    finding, Blind Hunter, grep-verified)."""
    fs = FakeFs()

    def _boom(_slug):
        raise RuntimeError("Could not determine home directory")

    monkeypatch.setattr(loop_run, "_home_path", _boom)
    harness = FakeHarness()

    if command == "resume":
        exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness)
        stream = capsys.readouterr().out
    else:
        exit_code = run_attach(_attach_namespace("acme"), fs=fs, harness=harness)
        stream = capsys.readouterr().err

    assert exit_code == exit_code_for(Verdict.ERROR)
    assert "MRS-LOOP-002" in stream
    assert harness.resume_calls == []
    assert harness.attach_calls == []


def test_resume_reports_both_mrs_loop_006_and_mrs_loop_007_together(home, capsys):
    """The compound failure: the outcome append fails AND the supervisor
    cannot be spawned. Both are WARN-tier paper-trail/supervision gaps over
    an already-successful launch, so both must surface -- neither may mask
    the other, and the launch itself must still report success."""
    fs, harness, process = _resume_setup(home)
    fs.fail_append_line_on_call = 2
    process.fail_spawn = ProcessError("cannot launch: python not found")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-LOOP-006" in out
    assert "MRS-LOOP-007" in out
    assert len(harness.resume_calls) == 1


def test_resume_reports_the_supervisor_log_path_even_when_the_spawn_fails(home, capsys):
    """Follow-up review finding: ``supervisor.log`` is the detached
    sidecar's ONLY diagnostic channel -- its stderr goes nowhere else -- but
    it appeared in neither ``data`` nor the ``MRS-LOOP-007`` message, so an
    operator whose supervisor died later held a pid and no path to any
    output. ``data["log"]`` carries the harness's own log for exactly this
    reason, added there as a prior review finding."""
    fs, harness, process = _resume_setup(home)
    process.fail_spawn = ProcessError("cannot launch: python not found")

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    supervisor_log = envelope["data"]["supervisor_log"]
    assert supervisor_log.endswith("supervisor.log")
    # Named in the finding message too -- a warning that supervision was
    # lost is unactionable without saying where the output would have gone.
    [finding] = [f for f in envelope["findings"] if f["code"] == "MRS-LOOP-007"]
    assert supervisor_log in finding["message"]


def test_resume_reports_the_supervisor_log_path_on_success_too(home, capsys):
    """Reported unconditionally, not only on failure: a supervisor that
    spawns fine and dies 60s later on an unwritable journal is precisely the
    case where the operator needs this path, and that run's own output
    is all they have."""
    fs, harness, process = _resume_setup(home)

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    assert envelope["data"]["supervisor_log"].endswith("supervisor.log")
    assert envelope["data"]["supervisor_log"] == str(process.spawn_calls[0]["log_path"])


def test_resume_applies_wire_layer_via_bmadloop_profile_overlay_when_available(home, capsys, monkeypatch, tmp_path):
    """Story 33.3: when headroom resolves, a resume writes a bmad-loop
    profile overlay and reports ``wire.applied=True``.

    ``headroom`` lives in the sibling ``local-recipes`` pixi env
    (``fallback_bin_dirs``), not ``pyforge-marshal``'s own -- real on a full
    operator checkout, absent in a scoped CI job that only installs this
    one env. Patch the resolver to a fixed path, same as the sibling
    "missing" test already does for its own branch, so this test proves the
    wire-applied behavior deterministically rather than depending on which
    pixi environments happen to be installed."""
    from pyforge.marshal.adapters import harness_bmadloop as bmadloop_module

    _declare_wire_layer(monkeypatch, tmp_path, enabled=True)
    monkeypatch.setattr(bmadloop_module, "_resolve_wrapper_binary", lambda *_a, **_k: "/usr/bin/headroom")
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    envelope = json.loads(capsys.readouterr().out)
    assert [f for f in envelope["findings"] if f["code"] == "MRS-LOOP-017"] == []
    assert envelope["data"]["wire"]["applied"] is True
    assert envelope["data"]["wire"]["aggressiveness"] == "high"
    overlay = home / ".bmad-loop" / "profiles" / "claude.toml"
    assert overlay.is_file()
    assert "headroom" in overlay.read_text(encoding="utf-8")
    assert len(harness.resume_calls) == 1


def test_resume_degrades_enabled_wire_layer_when_wrapper_binary_missing(home, capsys, monkeypatch, tmp_path):
    """Story 33.3 negative branch: an enabled wire layer with no resolvable
    wrapper still reports degradation (``MRS-LOOP-017``) rather than silently
    skipping."""
    from pyforge.marshal.adapters import harness_bmadloop as bmadloop_module

    _declare_wire_layer(monkeypatch, tmp_path, enabled=True)
    monkeypatch.setattr(bmadloop_module, "_resolve_wrapper_binary", lambda *_args, **_kwargs: None)
    fs, harness, process = _resume_setup(home)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    envelope = json.loads(capsys.readouterr().out)
    [finding] = [f for f in envelope["findings"] if f["code"] == "MRS-LOOP-017"]
    assert finding["severity"] == "warn"
    assert envelope["data"]["wire"]["applied"] is False
    assert envelope["data"]["wire"]["reason"] == finding["message"]


def test_resume_wire_payload_has_exactly_the_single_spellings_fields(home, capsys, monkeypatch, tmp_path):
    """Both engines project this payload through the SAME
    ``WireWrap.journal_payload()``. The expected key set is derived from
    that method rather than restated, so a hand-spelled literal that drifts
    when ``WireWrap`` gains a field fails here instead of silently emitting
    a different shape on one engine than the other."""
    from pyforge.marshal.core.harness_profile import WireWrap

    _declare_wire_layer(monkeypatch, tmp_path, enabled=True)
    fs, harness, process = _resume_setup(home)

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    assert set(envelope["data"]["wire"]) == set(WireWrap(applied=False).journal_payload())


def test_resume_text_output_states_the_wire_disposition(home, capsys, monkeypatch, tmp_path):
    """Text is the DEFAULT format -- a layer visible only under
    ``--format json`` is invisible on the surface an unattended operator
    actually reads (the same defect ``escalated`` was fixed for).

    Resolver patched to a fixed path -- see the "when_available" test above
    for why real PATH/fallback-dir resolution isn't deterministic across
    environments."""
    from pyforge.marshal.adapters import harness_bmadloop as bmadloop_module

    _declare_wire_layer(monkeypatch, tmp_path, enabled=True)
    monkeypatch.setattr(bmadloop_module, "_resolve_wrapper_binary", lambda *_a, **_k: "/usr/bin/headroom")
    fs, harness, process = _resume_setup(home)

    run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    out = capsys.readouterr().out
    assert "wire: applied=True aggressiveness='high'" in out
    assert "MRS-LOOP-017" not in out


def test_resume_stays_silent_on_an_explicitly_disabled_wire_layer(home, capsys, monkeypatch, tmp_path):
    """A DECLARED-but-disabled layer is still nothing to report -- only an
    enabled layer that could not be applied is a degradation."""
    _declare_wire_layer(monkeypatch, tmp_path, enabled=False)
    fs, harness, process = _resume_setup(home)

    run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    assert [f for f in envelope["findings"] if f["code"] == "MRS-LOOP-017"] == []
    assert envelope["data"]["wire"]["aggressiveness"] is None


def test_resume_writes_compression_ladder_sidecar_when_wire_is_enabled(home, monkeypatch, tmp_path):
    """Story 28.6 (CAP-8): supervisor spawn materializes
    ``compression-ladder.json`` from the composed ``[context]`` block when
    the wire layer is on -- the same composition site dispatch uses.

    Resolver patched to a fixed path -- see
    ``test_resume_applies_wire_layer_via_bmadloop_profile_overlay_when_available``
    for why real PATH/fallback-dir resolution isn't deterministic across
    environments."""
    from pyforge.marshal.adapters import harness_bmadloop as bmadloop_module

    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text(
        '[context]\nescalation_threshold = 0.85\n[context.wire]\nenabled = true\naggressiveness = "low"\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda _slug: policy_path)
    monkeypatch.setattr(bmadloop_module, "_resolve_wrapper_binary", lambda *_a, **_k: "/usr/bin/headroom")
    fs, harness, process = _resume_setup(home)

    assert run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process) == EXIT_OK

    sidecar_paths = [path for path in fs.written_texts if path.name == "compression-ladder.json"]
    assert len(sidecar_paths) == 1
    payload = json.loads(fs.written_texts[sidecar_paths[0]])
    assert payload["escalation_threshold"] == 0.85
    assert payload["wire"] == {"enabled": True, "aggressiveness": "low"}


def test_mrs_loop_007_quotes_the_supervisor_log_path(home, capsys, monkeypatch, tmp_path):
    """Review finding: ``_render_text``'s own comment states that finding
    MESSAGES are deliberately NOT quoted and requires "every message that
    interpolates an untrusted value quotes it at construction instead" --
    which ``MRS-LOOP-001``/``002`` do. ``MRS-LOOP-007`` shipped with a RAW
    path built from ``BMAD_LOOP_HOME_ROOT``, which ``cli/init.py`` reads
    unvalidated, so a newline in it forged whole lines of the DEFAULT text
    report on a run that genuinely launched -- reintroducing on this
    story's own new finding exactly the defect a prior pass fixed for
    ``--story`` and raw feed keys.

    Wire declared explicitly off (Story 46.4 made the undeclared default
    ``"auto"``, which would otherwise attempt a real, non-deterministic PATH
    lookup for ``headroom`` and add its own genuine ``MRS-LOOP-017``
    finding) -- incidental to this test's own intent, which is purely about
    ``MRS-LOOP-007``'s own path-quoting."""
    _declare_wire_layer(monkeypatch, tmp_path, enabled=False)
    poisoned_root = str(home.parent) + "\nfindings:\n  MRS-LOOP-001 [error] FORGED: launch refused"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", poisoned_root)
    poisoned_home = Path(poisoned_root) / "acme"

    fs, harness, process = _resume_setup(poisoned_home)
    process.fail_spawn = ProcessError("cannot launch: python not found")

    exit_code = run_resume(_resume_namespace("acme"), fs=fs, harness=harness, process=process)

    # The launch genuinely SUCCEEDED -- MRS-LOOP-007 is a WARN.
    assert exit_code == EXIT_OK
    out = capsys.readouterr().out
    assert "MRS-LOOP-007" in out
    # The forged text still APPEARS -- it is part of the path -- but only
    # ever escaped inside a quoted scalar, never as a line of its own. That
    # distinction is the whole defect: forgery is about line STRUCTURE.
    assert "FORGED" in out
    # Exactly one `findings:` header -- the report's own.
    assert [line for line in out.splitlines() if line.startswith("findings:")] == ["findings:"]
    # ...and no forged FINDING line: every rendered finding is one of the
    # report's own (012: the fake reads no live status), at the
    # `_render_text` indent.
    own = ("  MRS-LOOP-007 ", "  MRS-LOOP-012 ")
    forged = [line for line in out.splitlines() if line.startswith("  MRS-") and not line.startswith(own)]
    assert forged == [], forged


def test_resume_surfaces_unreadable_project_policy_under_mrs_loop_008(home, tmp_path, monkeypatch, capsys):
    """Story 86.3 (DW-FU-3-5-2): a project-policy read failure is WARN-tier MRS-LOOP-008."""
    from pyforge.marshal.cli.config import PolicyIOError

    fs, harness, process = _resume_setup(home)
    policy_path = tmp_path / "marshal-policy.toml"
    policy_path.write_text("idle_threshold_minutes = 30\n", encoding="utf-8")
    monkeypatch.setattr(loop_run, "conventional_project_policy_path", lambda slug: policy_path)

    def _fail_read(path):
        raise PolicyIOError("permission denied reading project policy")

    monkeypatch.setattr(loop_run, "_read_project_policy", _fail_read)

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    envelope = json.loads(capsys.readouterr().out)
    findings_by_code = {finding["code"]: finding for finding in envelope["findings"]}
    assert exit_code == EXIT_OK
    assert "MRS-LOOP-008" in findings_by_code
    assert "MRS-POLICY-004" in findings_by_code["MRS-LOOP-008"]["message"]


def test_resume_the_spawn_error_and_its_unjournaled_observation_report_both_findings(home, capsys):
    """MRS-LOOP-007 (the spawn failed) and MRS-LOOP-018 (and it could not be
    journaled either) are two findings about one spawn, in that order."""
    fs, harness, process = _resume_setup(home)
    fs.fail_append_line_on_call = 3
    process.fail_spawn = ProcessError("cannot launch: python not found")

    exit_code = run_resume(_resume_namespace("acme", fmt="json"), fs=fs, harness=harness, process=process)

    assert exit_code == EXIT_OK
    codes = [finding["code"] for finding in json.loads(capsys.readouterr().out)["findings"]]
    assert codes.index("MRS-LOOP-007") < codes.index("MRS-LOOP-018")
