"""Story 15.4 — CAP-24 dual-path: advisory native spot-checks orbit STEWRD-CAP-13."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from pyforge.steward.upgrade import (
    _BMAD_LOOP_UV_GIT_SPEC,
    _INSTALL_MATRIX_REL,
    _MANTICORE_CUSTOM_SOURCE_URL,
    _SKF_PREFLIGHT,
    _SKILLS_CLI_RELATIVE_PATH,
    NATIVE_PATH_SPOT_CHECK_CATALOG,
    GateResult,
    MarshalLoopHome,
    NativePathClassDef,
    build_prove_landed_report,
    format_prove_landed,
    run_native_path_spot_checks,
)

_EXECUTABLE_CLASS_IDS = (
    "npm-cli",
    "own-npx",
    "installer-selection",
    "custom-source",
    "plugin-marketplace",
    "uv-from-git",
)
_DOC_ONLY_CLASS_ID = "build-from-source"


#: Commands that download a package the environment does not hold, then run it.
_FETCHERS = {"npx", "npm", "pnpm", "yarn", "bunx", "uvx", "pipx"}
_SKILLS_CLI = _SKILLS_CLI_RELATIVE_PATH.as_posix()


def _seed_matrix(repo: Path) -> Path:
    matrix = repo / _INSTALL_MATRIX_REL
    matrix.parent.mkdir(parents=True, exist_ok=True)
    matrix.write_text(
        "# Dual-path install matrix — test fixture citation source\n"
        "Class → gate spot-check candidates:\n"
        "npm CLI → bmad-method --version\n"
        f"own-npx → python {_SKF_PREFLIGHT} --project-root . --config-only\n"
        "installer-selection → TEA via bmad-tea-install\n"
        "custom-source → manticore dry-run\n"
        f"plugin-marketplace → node {_SKILLS_CLI} add --help\n"
        "uv-from-git → uv tool install --help (native: uv tool install "
        "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@v0.11.1)\n"
        "build-from-source → dashboards excluded from the gate (build cost), "
        "listed check-by-doc.\n",
        encoding="utf-8",
    )
    return matrix


def _ok_runner(argv: list[str] | tuple[str, ...], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(list(argv), 0, stdout="ok\n", stderr="")


def _fail_one_runner(bad_token: str):
    def runner(argv: list[str] | tuple[str, ...], cwd: Path) -> subprocess.CompletedProcess[str]:
        joined = " ".join(argv)
        code = 1 if bad_token in joined else 0
        return subprocess.CompletedProcess(list(argv), code, stdout="", stderr="boom" if code else "")

    return runner


def _homes_as_marshal_lists(loops: Path):
    """The fixture's folders as ``marshal homes`` would list them (Story 100.14: the gate asks marshal)."""

    def lister():
        homes = sorted(p for p in loops.iterdir() if p.is_dir()) if loops.is_dir() else []
        return tuple(MarshalLoopHome(slug=h.name, path=h, desynced=False) for h in homes), None

    return lister


def _green_gates(loops: Path):
    (loops / "station-0").mkdir(parents=True)

    def lock() -> GateResult:
        return GateResult(name="skill-lock-check", ok=True, detail="clean")

    def override() -> GateResult:
        return GateResult(name="bmad-override-check", ok=True, detail="clean")

    def store() -> GateResult:
        return GateResult(name="ticket-store", ok=True, detail="clean")

    def loop_home(home: Path, refresh: bool) -> GateResult:
        return GateResult(
            name=f"loop-home:{home.name}",
            ok=True,
            detail="clean",
            mutated=False,
        )

    return lock, override, store, loop_home


def test_no_spot_check_downloads_a_package_and_runs_it():
    """Story 173.1: `prove-landed` runs the spot checks by default. Skill Forge's was ``npx bmad-module-skill-forge
    --help``, and once the lock held no such package it ran whatever npm served."""
    fetching = {
        e.class_id: e.argv for e in NATIVE_PATH_SPOT_CHECK_CATALOG if e.argv and Path(e.argv[0]).name in _FETCHERS
    }

    assert fetching == {}


def test_a_spot_check_is_started_with_no_input_of_the_callers_to_read(tmp_path: Path):
    """Story 173.1: a command that asks a question during a spot check reads end of input, not the caller's stdin."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _seed_matrix(repo)
    reads_stdin = NativePathClassDef(
        class_id="reads-stdin",
        mode="executable",
        argv=(sys.executable, "-c", "import sys; sys.exit(3 if sys.stdin.read() else 0)"),
        citation="test",
    )
    read_end, write_end = os.pipe()
    os.write(write_end, b"yes\n")
    os.close(write_end)  # so a command that does read the caller's stdin ends instead of waiting
    saved = os.dup(0)
    try:
        os.dup2(read_end, 0)
        (result,) = run_native_path_spot_checks(repo, catalog=[reads_stdin])
    finally:
        os.dup2(saved, 0)
        os.close(saved)
        os.close(read_end)

    assert (result.status, result.exit_code) == ("ok", 0), result.detail


def test_catalog_covers_seven_matrix_classes_with_cited_argv():
    ids = [e.class_id for e in NATIVE_PATH_SPOT_CHECK_CATALOG]
    assert ids == [*_EXECUTABLE_CLASS_IDS, _DOC_ONLY_CLASS_ID]
    by_id = {e.class_id: e for e in NATIVE_PATH_SPOT_CHECK_CATALOG}

    assert by_id["npm-cli"].argv == ("bmad-method", "--version")
    assert by_id["own-npx"].argv == (sys.executable, _SKF_PREFLIGHT, "--project-root", ".", "--config-only")
    assert by_id["installer-selection"].argv == ("bmad-tea-install", "--help")
    assert by_id["custom-source"].argv == (
        "bmad-method",
        "install",
        "--custom-source",
        _MANTICORE_CUSTOM_SOURCE_URL,
        "--help",
    )
    assert _MANTICORE_CUSTOM_SOURCE_URL == ("https://github.com/bmad-code-org/bmad-manticore")
    assert by_id["plugin-marketplace"].argv == ("node", _SKILLS_CLI, "add", "--help")
    assert by_id["uv-from-git"].argv == ("uv", "tool", "install", "--help")
    assert _BMAD_LOOP_UV_GIT_SPEC in by_id["uv-from-git"].citation
    assert "@v0.11.1" in _BMAD_LOOP_UV_GIT_SPEC
    assert "bmad-loop" in _BMAD_LOOP_UV_GIT_SPEC
    assert "git+https://github.com/bmad-code-org/bmad-loop.git" in _BMAD_LOOP_UV_GIT_SPEC
    assert by_id["build-from-source"].mode == "check-by-doc"
    assert by_id["build-from-source"].argv is None


def test_happy_path_six_executable_plus_dashboard_doc_only(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _seed_matrix(repo)

    results = run_native_path_spot_checks(repo, command_runner=_ok_runner)
    assert len(results) == 7
    assert {r.class_id for r in results} == {
        *_EXECUTABLE_CLASS_IDS,
        _DOC_ONLY_CLASS_ID,
    }
    assert all(r.ok for r in results)
    assert all(r.advisory for r in results)
    doc = next(r for r in results if r.class_id == _DOC_ONLY_CLASS_ID)
    assert doc.mode == "check-by-doc"
    assert doc.status == "check-by-doc"
    assert doc.argv is None


def test_dashboard_class_never_spawns_subprocess(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _seed_matrix(repo)
    calls: list[tuple[str, ...]] = []

    def runner(argv, cwd):
        calls.append(tuple(argv))
        return subprocess.CompletedProcess(list(argv), 0, stdout="", stderr="")

    results = run_native_path_spot_checks(repo, command_runner=runner)
    doc = next(r for r in results if r.class_id == _DOC_ONLY_CLASS_ID)
    assert doc.mode == "check-by-doc"
    assert doc.ok
    assert all("pnpm" not in " ".join(c) for c in calls)
    assert all("dashboard" not in " ".join(c).lower() for c in calls)
    assert len(calls) == 6  # only executable classes


def test_advisory_fail_does_not_flip_cap5_verdict(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _seed_matrix(repo)
    loops = tmp_path / "loops"
    lock, override, store, loop_home = _green_gates(loops)

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_homes_as_marshal_lists(loops),
        refresh_relays=False,
        lock_runner=lock,
        override_runner=override,
        store_runner=store,
        loop_home_runner=loop_home,
        command_runner=_fail_one_runner(_SKF_PREFLIGHT),
    )
    assert report.verdict == "pass"
    assert all(g.ok for g in report.gates)
    assert any(s.class_id == "own-npx" and not s.ok and s.advisory for s in report.native_spot_checks)
    assert any("advisory" in n for n in report.notes)
    text = format_prove_landed(report, as_json=False)
    assert "Native path spot-checks (advisory)" in text
    assert "PASS" in text


def test_missing_matrix_is_named_advisory_only(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    results = run_native_path_spot_checks(repo, command_runner=_ok_runner)
    assert len(results) == 1
    assert results[0].status == "missing-matrix"
    assert results[0].ok is False
    assert results[0].advisory is True

    loops = tmp_path / "loops"
    lock, override, store, loop_home = _green_gates(loops)
    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_homes_as_marshal_lists(loops),
        refresh_relays=False,
        lock_runner=lock,
        override_runner=override,
        store_runner=store,
        loop_home_runner=loop_home,
        command_runner=_ok_runner,
    )
    assert report.verdict == "pass"
    assert report.native_spot_checks[0].status == "missing-matrix"


def test_catalog_argv_cited_in_tracked_install_matrix():
    """Matrix remains SoT — catalog argv tokens must appear in the tracked file."""
    import re

    from pyforge.steward.upgrade import repo_root

    matrix = repo_root() / _INSTALL_MATRIX_REL
    assert matrix.is_file(), f"missing tracked matrix: {matrix}"
    text = matrix.read_text(encoding="utf-8")
    # Matrix wraps long lines; collapse whitespace for citation matching.
    compact = re.sub(r"\s+", " ", text)
    assert "npm CLI → `bmad-method --version`" in compact
    assert f"python {_SKF_PREFLIGHT} --project-root . --config-only" in compact
    assert "bmad-tea-install" in compact
    assert "manticore" in compact.lower() or "custom-source" in compact
    assert f"node {_SKILLS_CLI} add --help" in compact
    assert "uv tool install --help" in compact
    # The constant mirrors the matrix's bmad-loop row verbatim (DW-FU-15-4-3).
    assert _BMAD_LOOP_UV_GIT_SPEC in compact
    assert "check-by-doc" in compact
    assert "dashboard" in compact.lower()
    # Executable catalog argv pieces must not invent packages absent from matrix.
    for entry in NATIVE_PATH_SPOT_CHECK_CATALOG:
        if entry.argv is None:
            continue
        joined = " ".join(entry.argv)
        if entry.class_id == "npm-cli":
            assert "bmad-method" in compact and "--version" in joined
        elif entry.class_id == "own-npx":
            assert " ".join(entry.argv[1:]) in compact
        elif entry.class_id == "installer-selection":
            assert "bmad-tea-install" in compact
        elif entry.class_id == "custom-source":
            assert _MANTICORE_CUSTOM_SOURCE_URL in compact or "bmad-manticore" in compact
        elif entry.class_id == "plugin-marketplace":
            assert joined in compact
        elif entry.class_id == "uv-from-git":
            assert "bmad-loop" in compact and "git+" in compact


def test_advisory_fail_keeps_cli_exit_ok(tmp_path: Path, monkeypatch, capsys):
    """DutyResult.ok / CLI exit must follow Epic 14 gates, not native spot-checks."""
    import pyforge.steward.upgrade as upgrade_mod
    from pyforge.steward.cli import EXIT_OK, main

    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "scripts").mkdir()
    (repo / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    _seed_matrix(repo)
    loops = tmp_path / "loops"
    lock, override, store, loop_home = _green_gates(loops)

    def fake_build(**kwargs):
        return build_prove_landed_report(
            repo=kwargs["repo"],
            loops_home=kwargs.get("loops_home"),
            homes_lister=_homes_as_marshal_lists(kwargs["loops_home"]),
            refresh_relays=kwargs.get("refresh_relays", False),
            lock_runner=lock,
            override_runner=override,
            store_runner=store,
            loop_home_runner=loop_home,
            command_runner=_fail_one_runner(_SKF_PREFLIGHT),
        )

    monkeypatch.setattr(upgrade_mod, "build_prove_landed_report", fake_build)
    code = main(
        [
            "upgrade",
            "prove-landed",
            "--repo-root",
            str(repo),
            "--loops-home",
            str(loops),
            "--no-init",
            "--json",
        ]
    )
    assert code == EXIT_OK
    payload = __import__("json").loads(capsys.readouterr().out)
    assert payload["verdict"] == "pass"
    assert "native_spot_checks" in payload
    assert any(s["class_id"] == "own-npx" and s["ok"] is False for s in payload["native_spot_checks"])


def test_to_dict_includes_native_spot_checks(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _seed_matrix(repo)
    loops = tmp_path / "loops"
    lock, override, store, loop_home = _green_gates(loops)
    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_homes_as_marshal_lists(loops),
        refresh_relays=False,
        lock_runner=lock,
        override_runner=override,
        store_runner=store,
        loop_home_runner=loop_home,
        command_runner=_ok_runner,
    )
    payload = report.to_dict()
    assert "native_spot_checks" in payload
    assert len(payload["native_spot_checks"]) == 7
    assert payload["native_spot_checks"][0]["advisory"] is True
