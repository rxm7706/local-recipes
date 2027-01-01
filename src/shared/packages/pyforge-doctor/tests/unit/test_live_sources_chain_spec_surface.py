"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_chain_spec_surface.py``.

These tests load this repository's own ``scripts/spec_surface_check.py``
(the stamp script that must stay aligned with ``chain``, Story 41.1), so they
run in the station's live-tree half. Every ``gather_spec_surface`` test builds
its own git repository and stays in ``test_sources_chain_spec_surface.py``
(the package half).

Doctor Story 83.4 (DOCTOR-CAP-59, DOCTOR-CAP-88): the stamp no longer restates
the source's reader, it imports it, so the twin-parity tests of Story 41.1
became one test that the stamp's live state IS the source's. A scoped stamp
appends a ``Surface reconcile`` line naming the Spec slug and each differing
path to the initiative's memlog before it writes the baseline, and writes
neither when the memlog cannot be written. Each fixture is a kit-built store
in a ``tmp_path`` git repository (the package half's helpers).
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from types import ModuleType

import pytest
from test_sources_chain_spec_surface import (  # noqa: F401 -- _isolate_git_env is the module's autouse scrub
    _add_commit,
    _init_repo,
    _isolate_git_env,
    _reconcile,
    _stamp,
    _write_allowlist,
    _write_spec,
)

from pyforge.doctor.sources import chain

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


@pytest.fixture(autouse=True)
def _stamp_fallback_flag_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 94.1: existing stamp tests exercise the flag-off fallback."""
    from pyforge.testing_kit.flags import flagd_tree

    tree = flagd_tree(tmp_path, {"pyforge.doctor.narrowed_docs_checks": "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


@lru_cache
def _stamp_script_module() -> ModuleType:
    """The stamp script, loaded by path from this checkout."""
    path = _repo_root() / "scripts" / "spec_surface_check.py"
    spec = importlib.util.spec_from_file_location("_spec_surface_check_parity", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def script(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    """The stamp script pointed at a fixture repository ``tmp_path / "repo"``."""
    mod = _stamp_script_module()
    repo = tmp_path / "repo"
    monkeypatch.setattr(mod, "REPO_ROOT", repo)
    monkeypatch.setattr(mod, "BASELINE", repo / "scripts" / ".spec-surface-baseline.json")
    return mod


def _run(mod: ModuleType, monkeypatch: pytest.MonkeyPatch, *argv: str) -> int:
    monkeypatch.setattr(sys, "argv", ["spec_surface_check.py", *argv])
    return mod.main()


def _drifted_repo(repo: Path) -> Path:
    """A repository whose ``doctor/foo`` Spec governs ``pkg/**``, stamped, then ``pkg/mod.py`` changed with no line:
    the ``drift`` FAIL a scoped stamp must reconcile. Returns the doctor memlog."""
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["pkg/**"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep these tests on the stamp")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "mod.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift")
    return memlog


def test_the_stamp_reads_the_surface_through_the_sources_own_reader() -> None:
    """Story 41.1's parity, by construction since doctor Story 83.4: the stamp imports the source's reader instead of
    restating it, so the two cannot read a surface, a glob or the tracked files two ways."""
    script = _stamp_script_module()
    assert script.chain is chain
    for restated in ("parse_surface", "glob_to_re", "tracked_files", "contract_hash", "SPEC_GLOB"):
        assert not hasattr(script, restated), f"the stamp restates {restated} again"


def test_the_stamps_live_state_is_the_sources_current_state(script: ModuleType, tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _drifted_repo(repo)

    unevaluable: dict[str, str] = {}
    live = script._live_state(unevaluable)
    specs, governed = _specs_and_governed(repo)
    state, _, _ = chain._spec_current_state(repo, specs, governed)

    assert unevaluable == {}
    assert live == state
    assert set(live) == {"doctor/foo"}


def _specs_and_governed(repo: Path) -> tuple[dict, dict]:
    specs, unsound = chain._collect_surfaces(repo)
    assert not unsound, unsound
    governed, _, _ = chain._governed_and_ungoverned(chain._tracked_files(repo) or [], specs, [])
    return specs, governed


def test_a_scoped_stamp_appends_the_line_naming_slug_and_path_before_it_writes_the_baseline(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Doctor Story 83.4's Then: ``--write-baseline --spec doctor/foo --accept pkg/mod.py`` appends one ``Surface
    reconcile`` line naming the Spec slug and the path to the doctor initiative's memlog, then writes the baseline with
    the Spec's contract as it reads after that line, so the verdict reads the tree clean at once."""
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    assert {f.check for f in chain.gather_spec_surface(repo)} >= {"drift"}

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo", "--accept", "pkg/mod.py") == 0

    appended = memlog.read_text(encoding="utf-8").removeprefix("initial entry\n")
    assert appended.count("\n") == 1, appended
    assert appended.startswith(
        f"- (event) Surface reconcile {date.today().isoformat()} (spec-surface stamp, doctor/foo)"
    )
    assert appended.rstrip("\n").endswith("Paths: pkg/mod.py")
    assert chain.reconcile_lines(appended, "doctor", "foo") == (appended.strip(),)
    baseline = json.loads(script.BASELINE.read_text(encoding="utf-8"))
    specs, _ = _specs_and_governed(repo)
    assert baseline["doctor/foo"]["memlog"] == chain.contract_hash(repo, specs["doctor/foo"])
    assert not any(f.check.startswith("drift") for f in chain.gather_spec_surface(repo))


def test_a_scoped_stamp_writes_neither_line_nor_baseline_when_the_memlog_cannot_be_written(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Doctor Story 83.4's Then: the memlog cannot be written, so the stamp exits 1 and neither the memlog nor the
    baseline changes; a second Spec of another initiative, written first in that stamp, gets its memlog back."""
    if os.geteuid() == 0:
        pytest.skip("root writes a read-only file")
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    other = _write_spec(repo, "atlas", "bar", surface=["lib/**"])
    (repo / "lib").mkdir()
    (repo / "lib" / "a.py").write_text("a\n", encoding="utf-8")
    _add_commit(repo, "a second initiative's Spec, never stamped")
    baseline_before = script.BASELINE.read_bytes()
    memlog_before = memlog.read_bytes()
    memlog.chmod(0o444)
    try:
        code = _run(
            script,
            monkeypatch,
            "--write-baseline",
            "--spec",
            "atlas/bar",
            "--spec",
            "doctor/foo",
            "--accept",
            "pkg/mod.py",
        )
    finally:
        memlog.chmod(0o644)

    assert code == 1
    assert "cannot be written" in capsys.readouterr().err
    assert memlog.read_bytes() == memlog_before
    assert not (other / ".memlog.md").exists(), "the memlog the stamp created first was not taken back"
    assert script.BASELINE.read_bytes() == baseline_before


def test_a_scoped_stamp_removes_the_lines_it_appended_when_the_baseline_cannot_be_written(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Doctor Story 83.4's review: the stamp appends its lines before it writes the baseline, so a baseline that
    cannot be written must take them back, or the memlog holds a ``Surface reconcile`` line no baseline records. Both
    memlogs go back as they were: one the stamp appended to, and one it created."""
    if os.geteuid() == 0:
        pytest.skip("root writes a read-only file")
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    other = _write_spec(repo, "atlas", "bar", surface=["lib/**"])
    (repo / "lib").mkdir()
    (repo / "lib" / "a.py").write_text("a\n", encoding="utf-8")
    _add_commit(repo, "a second initiative's Spec, never stamped")
    baseline_before = script.BASELINE.read_bytes()
    memlog_before = memlog.read_bytes()

    def refuse(_merged: dict) -> None:
        raise OSError("no space left on device")

    monkeypatch.setattr(script, "_write_baseline", refuse)
    code = _run(
        script,
        monkeypatch,
        "--write-baseline",
        "--spec",
        "atlas/bar",
        "--spec",
        "doctor/foo",
        "--accept",
        "pkg/mod.py",
    )

    assert code == 1
    err = capsys.readouterr().err
    assert "cannot be written" in err and "removed again" in err
    assert memlog.read_bytes() == memlog_before, "the line the stamp appended to an existing memlog was not taken back"
    assert not (other / ".memlog.md").exists(), "the memlog the stamp created was not taken back"
    assert script.BASELINE.read_bytes() == baseline_before


def test_a_line_under_a_sibling_spec_does_not_reconcile_a_path_for_the_stamped_spec(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Doctor Story 83.4's review (the mutant that reads every ``Surface reconcile`` line of the memlog): two Specs
    share the initiative's memlog. The stamped Spec's own lines moved, but none names the drifted path, and a sibling
    Spec's line does. Only the stamped Spec's own lines count, so the stamp still refuses and writes nothing."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["pkg/**"])
    _write_spec(repo, "doctor", "bar", surface=["pkg/**"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep these tests on the stamp")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "mod.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift")
    memlog.write_text(
        "initial entry\n" + _reconcile("foo", "other.py") + _reconcile("bar", "pkg/mod.py"), encoding="utf-8"
    )
    baseline_before = script.BASELINE.read_bytes()
    memlog_before = memlog.read_bytes()

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo") == 1

    assert "doctor/foo: pkg/mod.py (changed)" in capsys.readouterr().err
    assert memlog.read_bytes() == memlog_before
    assert script.BASELINE.read_bytes() == baseline_before


def test_an_unnamed_differing_path_still_refuses_and_writes_nothing(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Marshal Story 82.3, kept: a differing path no line of the Spec names and no ``--accept`` names refuses the
    whole stamp, and the refusal appends no line either."""
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    baseline_before = script.BASELINE.read_bytes()

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo") == 1

    err = capsys.readouterr().err
    assert "doctor/foo: pkg/mod.py (changed)" in err
    assert "--write-baseline --spec doctor/foo --accept pkg/mod.py" in err
    assert memlog.read_text(encoding="utf-8") == "initial entry\n"
    assert script.BASELINE.read_bytes() == baseline_before


def test_a_line_already_naming_the_path_reconciles_and_the_stamp_names_it_again(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    memlog.write_text("initial entry\n" + _reconcile("foo", "pkg/mod.py"), encoding="utf-8")

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo", "--reason", "hand-named first") == 0

    last = memlog.read_text(encoding="utf-8").splitlines()[-1]
    assert "(spec-surface stamp, doctor/foo): hand-named first. Paths: pkg/mod.py" in last


def test_a_stamp_of_one_spec_does_not_move_a_sibling_specs_contract(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Two Specs share the marshal memlog. Stamping one appends its line there; the other's contract does not move, so
    its own unreconciled drift stays the gating ``drift`` FAIL."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "marshal", "pyforge-marshal", surface=["m/**"])
    _write_spec(repo, "marshal", "pyforge-core", surface=["c/**"])
    (sd / ".memlog.md").write_text("initial entry\n", encoding="utf-8")
    for folder in ("m", "c"):
        (repo / folder).mkdir()
        (repo / folder / "x.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)
    _stamp(repo)
    for folder in ("m", "c"):
        (repo / folder / "x.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift under both Specs")

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "marshal/pyforge-marshal", "--accept", "m/x.py") == 0

    drift = [(f.check, f.evidence["path"]) for f in chain.gather_spec_surface(repo) if f.check.startswith("drift")]
    assert drift == [("drift", "c/x.py")]


def test_a_first_stamp_names_the_count_and_an_unchanged_stamp_appends_nothing(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The one stamp from the converted tree is each key's first: its line names the Spec and how many files it
    governs, not each file. A later stamp with no differing path has nothing to record and appends nothing."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "guild", "pyforge-charter", surface=["docs/**"])
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "guild/pyforge-charter") == 0
    text = (sd / ".memlog.md").read_text(encoding="utf-8")
    assert text.count("\n") == 1 and "(spec-surface stamp, guild/pyforge-charter): first stamp" in text
    assert "1 governed file(s)" in text and "Paths:" not in text

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "guild/pyforge-charter") == 0
    assert (sd / ".memlog.md").read_text(encoding="utf-8") == text
    assert not any(f.check in ("drift", "drift-presumed", "no-baseline") for f in chain.gather_spec_surface(repo))


def test_a_first_stamp_given_a_reason_still_names_the_count(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Doctor Story 84.5 (DW-doctor-83-4-6): ``--reason`` on a first stamp is said beside the governed-file count, never
    instead of it, so the Surface reconcile line still says how many files the Spec governs."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "guild", "pyforge-charter", surface=["docs/**"])
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    assert (
        _run(script, monkeypatch, "--write-baseline", "--spec", "guild/pyforge-charter", "--reason", "the lead's stamp")
        == 0
    )
    text = (sd / ".memlog.md").read_text(encoding="utf-8")
    assert "(spec-surface stamp, guild/pyforge-charter): the lead's stamp" in text
    assert "1 governed file(s)" in text


def test_a_v6_key_is_unknown_to_a_scoped_stamp(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """``--spec`` takes ``<initiative>/<spec slug>``; a v6 ``<project>/spec-<slug>`` key names nothing."""
    repo = tmp_path / "repo"
    _drifted_repo(repo)

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "pyforge-doctor/spec-foo") == 2

    err = capsys.readouterr().err
    assert "unknown spec(s): pyforge-doctor/spec-foo" in err
    assert "known: doctor/foo" in err


def test_stamp_script_full_stamp_over_a_corrupt_baseline_refuses_and_writes_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Story 41.1: a ``--spec``-less full stamp reads the committed baseline
    BEFORE it writes, so a corrupt baseline refuses (exit 1, naming the file
    and its ``git checkout`` recovery) even when discovery found Specs. The
    full stamp used to read the baseline only on its zero-Spec guard, so with
    any Spec discovered it replaced the corrupt file at exit 0 and the damage
    was never reported."""
    script = _stamp_script_module()
    (tmp_path / "scripts").mkdir()
    baseline = tmp_path / "scripts" / ".spec-surface-baseline.json"
    corrupt = b'{"doctor/alpha": "abc'
    baseline.write_bytes(corrupt)
    live = {"doctor/alpha": {"memlog": "0" * 40, "files": {"a.py": "1" * 40}}}
    monkeypatch.setattr(script, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(script, "BASELINE", baseline)
    monkeypatch.setattr(script, "_live", lambda unevaluable=None: ({}, live))
    monkeypatch.setattr(sys, "argv", ["spec_surface_check.py", "--write-baseline"])

    assert script.main() == 1

    assert baseline.read_bytes() == corrupt
    assert not baseline.with_name(baseline.name + ".tmp").exists()
    err = capsys.readouterr().err
    assert "scripts/.spec-surface-baseline.json" in err
    assert "git checkout --" in err


def _story_bookkeeping(initiative: Path, slug: str = "alpha") -> Path:
    tickets = initiative / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    story = tickets / f"story-{slug}.md"
    if not story.is_file():
        story.write_text("---\nid: 1\ntype: story\n---\n# story\n", encoding="utf-8")
    return tickets / f"story-{slug}-bookkeeping.md"


def test_stamp_reader_keeps_a_surface_reconcile_that_lives_only_in_a_per_story_file(
    script: ModuleType, tmp_path: Path
) -> None:
    """Story 95.1 finding 2: ``_spec_lines`` and ``_unreconciled_paths`` read the
    merged memlog, so a ``Surface reconcile`` that lives only in
    ``story-<slug>-bookkeeping.md`` still names the drifted path."""
    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    initiative = memlog.parent
    bookkeeping = _story_bookkeeping(initiative)
    line = "- (event) Surface reconcile 2026-12-31 (foo): pkg/mod.py\n"
    bookkeeping.write_text(line, encoding="utf-8")
    assert "Surface reconcile" not in memlog.read_text(encoding="utf-8")

    named = script._spec_lines("doctor/foo")
    assert any("pkg/mod.py" in item for item in named), named

    unevaluable: dict[str, str] = {}
    current = script._live_state(unevaluable)
    baseline = script._read_baseline()
    refused = script._unreconciled_paths("doctor/foo", baseline["doctor/foo"], current["doctor/foo"], frozenset())
    assert refused == [], refused


def test_a_scoped_stamp_writes_its_reconcile_line_to_the_per_story_file_while_parallel_planning_is_on(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 95.1 finding 4: WHILE parallel_planning is on and narrowed_docs_checks
    is off, the stamp's ``Surface reconcile`` follows the per-Story write."""
    from pyforge.testing_kit.flags import flagd_tree

    flags_dir = tmp_path / "flags-on"
    flags_dir.mkdir()
    tree = flagd_tree(
        flags_dir,
        {
            "pyforge.doctor.narrowed_docs_checks": "off",
            "pyforge.doctor.parallel_planning": "on",
        },
    )
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))

    repo = tmp_path / "repo"
    memlog = _drifted_repo(repo)
    initiative = memlog.parent
    tickets = initiative / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    result = tickets / "story-alpha-result.md"
    result.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    _add_commit(repo, "story in progress")
    result.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    before = memlog.read_text(encoding="utf-8")

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo", "--accept", "pkg/mod.py") == 0

    bookkeeping = tickets / "story-alpha-bookkeeping.md"
    assert bookkeeping.is_file(), "stamp bookkeeping never reached the per-Story file"
    written = bookkeeping.read_text(encoding="utf-8")
    assert "Surface reconcile" in written
    assert "pkg/mod.py" in written
    assert memlog.read_text(encoding="utf-8") == before


def test_a_co_governor_stamp_writes_the_per_story_file_while_parallel_planning_is_on(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Send-back 2 finding 2: a stamp of a co-governor Spec follows the CLI
    write. WHILE parallel_planning is on, the marshal ``Surface reconcile``
    goes to a per-Story file under marshal named for the writing doctor Story,
    and marshal's shared memlog stays still."""
    from pyforge.testing_kit.flags import flagd_tree

    flags_dir = tmp_path / "flags-on"
    flags_dir.mkdir()
    tree = flagd_tree(
        flags_dir,
        {
            "pyforge.doctor.narrowed_docs_checks": "off",
            "pyforge.doctor.parallel_planning": "on",
        },
    )
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))

    repo = tmp_path / "repo"
    _init_repo(repo)
    marshal = _write_spec(repo, "marshal", "foo", surface=["pkg/**"])
    doctor = _write_spec(repo, "doctor", "bar", surface=["other/**"])
    memlog = marshal / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    tickets = doctor / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    result = tickets / "story-alpha-result.md"
    result.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep these tests on the stamp")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "mod.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift")
    result.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    before = memlog.read_text(encoding="utf-8")

    assert _run(script, monkeypatch, "--write-baseline", "--spec", "marshal/foo", "--accept", "pkg/mod.py") == 0

    bookkeeping = marshal / "tickets" / "epic-one" / "tickets" / "story-alpha-bookkeeping.md"
    assert bookkeeping.is_file(), "co-governor stamp still wrote the shared marshal memlog"
    written = bookkeeping.read_text(encoding="utf-8")
    assert "Surface reconcile" in written
    assert "pkg/mod.py" in written
    assert memlog.read_text(encoding="utf-8") == before
    from pyforge.doctor.memlog_bookkeeping import read_memlog

    assert "pkg/mod.py" in read_memlog(memlog)
