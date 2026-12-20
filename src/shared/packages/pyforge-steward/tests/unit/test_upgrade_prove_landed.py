"""Story 14.5 — CAP-13: one command proves the upgrade landed."""

from __future__ import annotations

import argparse
import enum
import hashlib
import json
import os
import subprocess
import sys
import types
from collections.abc import Callable
from pathlib import Path

import pytest
from pyforge.core.process import ProcessError

from pyforge.steward import upgrade as upgrade_gate
from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.upgrade import (
    TRAP_LOOP_RELAY,
    WORKED_EXAMPLE_LOOP_HOME_COUNT,
    GateResult,
    MarshalLoopHome,
    build_prove_landed_report,
    format_prove_landed,
)


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _make_homes(root: Path, n: int = WORKED_EXAMPLE_LOOP_HOME_COUNT) -> list[Path]:
    homes: list[Path] = []
    for i in range(n):
        home = root / f"station-{i}"
        (home / ".bmad-loop").mkdir(parents=True)
        (home / ".bmad-loop" / "policy.toml").write_text("[limits]\n", encoding="utf-8")
        homes.append(home)
    return homes


def _lister(homes: list[Path]):
    """What ``marshal homes`` would list for *homes* (Story 100.14: the gate takes its homes from marshal)."""

    def lister() -> tuple[tuple[MarshalLoopHome, ...], str | None]:
        return tuple(MarshalLoopHome(slug=h.name, path=h, desynced=False) for h in homes), None

    return lister


def _row(name: str, ok: bool = True) -> Callable[[], GateResult]:
    return lambda: GateResult(name=name, ok=ok, detail="clean" if ok else "a planted finding")


def _rows(failing: str | None = None) -> dict[str, Callable[[], GateResult]]:
    """The three rows of the v7 gate (Story 165.2), each clean but the one named *failing*."""
    return {
        "lock_runner": _row(upgrade_gate.LOCK_ROW, upgrade_gate.LOCK_ROW != failing),
        "override_runner": _row(upgrade_gate.OVERRIDE_ROW, upgrade_gate.OVERRIDE_ROW != failing),
        "store_runner": _row(upgrade_gate.STORE_ROW, upgrade_gate.STORE_ROW != failing),
    }


def test_worked_example_8_of_8_clean_passes(tmp_path: Path):
    """Scaled fixture of the 2026-08-21 8/8-homes-clean shape."""
    repo = tmp_path / "repo"
    repo.mkdir()
    loops = tmp_path / "loops"
    homes = _make_homes(loops)
    assert len(homes) == WORKED_EXAMPLE_LOOP_HOME_COUNT

    init_calls: list[str] = []

    def loop_home(home: Path, refresh: bool) -> GateResult:
        if refresh:
            init_calls.append(home.name)
        return GateResult(
            name=f"loop-home:{home.name}",
            ok=True,
            detail="validate clean (warnings=0, problems=0)",
            warnings=0,
            mutated=refresh,
        )

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(sorted(p for p in loops.iterdir() if p.is_dir())),
        refresh_relays=True,
        **_rows(),
        loop_home_runner=loop_home,
    )
    assert report.verdict == "pass"
    assert report.homes_ok == WORKED_EXAMPLE_LOOP_HOME_COUNT
    assert report.homes_total == WORKED_EXAMPLE_LOOP_HOME_COUNT
    assert report.trap_id == TRAP_LOOP_RELAY
    assert sorted(init_calls) == sorted(h.name for h in homes)
    assert all(g.ok for g in report.gates)


def test_single_failing_gate_fails_verdict(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    loops = tmp_path / "loops"
    _make_homes(loops, n=2)

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(sorted(p for p in loops.iterdir() if p.is_dir())),
        refresh_relays=False,
        **_rows(failing=upgrade_gate.OVERRIDE_ROW),
        loop_home_runner=lambda home, refresh: GateResult(
            name=f"loop-home:{home.name}",
            ok=True,
            detail="clean",
            mutated=False,
        ),
    )
    assert report.verdict == "fail"
    assert any(g.name == upgrade_gate.OVERRIDE_ROW and not g.ok for g in report.gates)


def test_loop_home_warning_fails_that_home(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    loops = tmp_path / "loops"
    _make_homes(loops, n=2)

    def loop_home(home: Path, refresh: bool) -> GateResult:
        bad = home.name.endswith("0")
        return GateResult(
            name=f"loop-home:{home.name}",
            ok=not bad,
            detail="warnings=1" if bad else "clean",
            warnings=1 if bad else 0,
            mutated=False,
        )

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(sorted(p for p in loops.iterdir() if p.is_dir())),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=loop_home,
    )
    assert report.verdict == "fail"
    assert report.homes_ok == 1
    assert report.homes_total == 2


def test_no_init_skips_relay_mutation_marker(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    loops = tmp_path / "loops"
    _make_homes(loops, n=1)
    foreign_marker = loops / "station-0" / ".bmad-loop" / "policy.toml"
    before = _sha(foreign_marker)

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(sorted(p for p in loops.iterdir() if p.is_dir())),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=lambda home, refresh: GateResult(
            name=f"loop-home:{home.name}",
            ok=True,
            detail="clean",
            mutated=refresh,
        ),
    )
    assert report.verdict == "pass"
    assert all(not g.mutated for g in report.gates)
    assert before == _sha(foreign_marker)
    assert any("--no-init" in n for n in report.notes)


def test_format_and_cli_json(tmp_path: Path, capsys, monkeypatch):
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "scripts").mkdir()
    (repo / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    loops = tmp_path / "loops"
    _make_homes(loops, n=WORKED_EXAMPLE_LOOP_HOME_COUNT)

    # Patch builders used by the CLI path via upgrade module.
    import pyforge.steward.upgrade as upgrade_mod

    def fake_build(**kwargs):
        return build_prove_landed_report(
            repo=kwargs["repo"],
            loops_home=kwargs.get("loops_home"),
            homes_lister=_lister(sorted(p for p in kwargs["loops_home"].iterdir() if p.is_dir())),
            refresh_relays=kwargs.get("refresh_relays", True),
            **_rows(),
            loop_home_runner=lambda home, refresh: GateResult(
                name=f"loop-home:{home.name}",
                ok=True,
                detail="clean",
                mutated=refresh,
            ),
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
            "--json",
        ]
    )
    assert code == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["verdict"] == "pass"
    assert payload["homes_ok"] == WORKED_EXAMPLE_LOOP_HOME_COUNT
    assert payload["trap_id"] == TRAP_LOOP_RELAY

    text = format_prove_landed(
        fake_build(repo=repo, loops_home=loops, refresh_relays=True),
        as_json=False,
    )
    assert "CAP-13" in text
    assert "PASS" in text


def test_cli_fail_exit(tmp_path: Path, capsys, monkeypatch):
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "scripts").mkdir()
    (repo / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    loops = tmp_path / "loops"
    loops.mkdir()

    import pyforge.steward.upgrade as upgrade_mod

    monkeypatch.setattr(
        upgrade_mod,
        "build_prove_landed_report",
        lambda **kwargs: build_prove_landed_report(
            repo=kwargs["repo"],
            loops_home=kwargs.get("loops_home"),
            homes_lister=_lister(sorted(p for p in kwargs["loops_home"].iterdir() if p.is_dir())),
            refresh_relays=False,
            **_rows(failing=upgrade_gate.LOCK_ROW),
        ),
    )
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
    assert code == EXIT_FAILED
    # Duty failures print the summary on stderr (AD-8 projection).
    payload = json.loads(capsys.readouterr().err)
    assert payload["verdict"] == "fail"


def _hide_doctor(monkeypatch: pytest.MonkeyPatch) -> None:
    """``pyforge.doctor`` not importable, as in the steward env (failure-modes trap 15)."""
    for name in ("pyforge.doctor", "pyforge.doctor.models", "pyforge.doctor.sources", "pyforge.doctor.sources.factory"):
        monkeypatch.setitem(sys.modules, name, None)


def _make_doctor_importable(monkeypatch: pytest.MonkeyPatch) -> None:
    """A ``pyforge.doctor`` the old in-process read could import whole, whose factory fails the test if read.

    ``models`` carries a ``DoctorStatus`` and ``sources`` a ``factory``, so code that imports them
    (``from pyforge.doctor.models import DoctorStatus``, ``from pyforge.doctor.sources import factory``)
    gets past its imports and reaches ``factory.gather`` instead of falling back on ``ImportError``.
    """

    def never_called(_root: Path) -> list[object]:
        pytest.fail("the drift task read pyforge.doctor in-process instead of bmad-drift-check")

    doctor_pkg = types.ModuleType("pyforge.doctor")
    models_mod = types.ModuleType("pyforge.doctor.models")
    models_mod.DoctorStatus = enum.Enum("DoctorStatus", "FAIL WARN OK")  # type: ignore[attr-defined]
    sources_pkg = types.ModuleType("pyforge.doctor.sources")
    factory_mod = types.ModuleType("pyforge.doctor.sources.factory")
    factory_mod.gather = never_called  # type: ignore[attr-defined]
    sources_pkg.factory = factory_mod  # type: ignore[attr-defined]
    doctor_pkg.models = models_mod  # type: ignore[attr-defined]
    doctor_pkg.sources = sources_pkg  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pyforge.doctor", doctor_pkg)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.models", models_mod)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources", sources_pkg)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources.factory", factory_mod)


@pytest.mark.parametrize("doctor_importable", [False, True], ids=["doctor-hidden", "doctor-importable"])
def test_the_drift_task_takes_its_verdict_from_bmad_drift_check(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, doctor_importable: bool
) -> None:
    """Trap 15 (2026-09-06) and Story 123.2 (STEWRD-CAP-182): the drift task takes its
    verdict from `pixi run -e pyforge-guild bmad-drift-check` by exit code -- 0 pass, 1 findings,
    2 could-not-run -- through the command runner, and never reads pyforge.doctor in-process,
    importable or not. The session check runs it (finding 2); since Story 165.2 the prove-landed
    gate does not."""
    from pyforge.steward import upgrade as upgrade_mod

    (_make_doctor_importable if doctor_importable else _hide_doctor)(monkeypatch)
    seen: list[tuple[tuple[str, ...], Path]] = []

    def runner(argv, cwd):
        seen.append((tuple(argv), Path(cwd)))
        return subprocess.CompletedProcess(list(argv), 0, stdout="[bmad-drift] ok\n", stderr="")

    result = upgrade_mod._run_bmad_drift_task(tmp_path, runner)
    assert result.ok is True
    assert "pixi run -e pyforge-guild bmad-drift-check" in result.detail
    assert seen == [(("pixi", "run", "-e", "pyforge-guild", "bmad-drift-check"), tmp_path)]
    assert seen[0][0] == upgrade_mod._BMAD_DRIFT_TASK_ARGV

    def findings(argv, cwd):
        return subprocess.CompletedProcess(list(argv), 1, stdout="[bmad-drift] x: fail -- boom\n", stderr="")

    failed = upgrade_mod._run_bmad_drift_task(tmp_path, findings)
    assert failed.ok is False
    assert "findings (exit 1)" in failed.detail and "boom" in failed.detail

    def could_not_run(argv, cwd):
        return subprocess.CompletedProcess(list(argv), 2, stdout="", stderr="no pixi env")

    cnr = upgrade_mod._run_bmad_drift_task(tmp_path, could_not_run)
    assert cnr.ok is False
    assert "could-not-run (exit 2)" in cnr.detail and "no pixi env" in cnr.detail


def test_the_drift_task_launch_failure_is_could_not_run(tmp_path: Path) -> None:
    """A pixi that cannot launch fails the task as could-not-run, and the detail names no doctor import."""
    from pyforge.steward import upgrade as upgrade_mod

    def cannot_launch(argv, cwd):
        raise OSError("pixi: not found")

    result = upgrade_mod._run_bmad_drift_task(tmp_path, cannot_launch)
    assert result.ok is False
    assert "could-not-run" in result.detail and "pixi: not found" in result.detail
    assert "pyforge.doctor" not in result.detail


def test_upgrade_module_imports_no_doctor() -> None:
    """The in-process read and its import seam are gone (Story 123.2)."""
    from pyforge.steward import upgrade as upgrade_mod

    assert not hasattr(upgrade_mod, "_import_drift_factory")


def test_the_importable_doctor_fake_reaches_gather(monkeypatch: pytest.MonkeyPatch) -> None:
    """The `doctor-importable` case can fire: the old in-process imports succeed and `gather` fails the test."""
    _make_doctor_importable(monkeypatch)
    from pyforge.doctor.models import DoctorStatus  # the fake above
    from pyforge.doctor.sources import factory  # the fake above

    assert DoctorStatus.FAIL.name == "FAIL"
    with pytest.raises(pytest.fail.Exception, match="read pyforge.doctor in-process"):
        factory.gather(Path("."))


def test_skip_native_spot_checks_reaches_the_report(monkeypatch):
    import pyforge.steward.upgrade as upgrade_mod

    seen: dict[str, object] = {}

    def fake_build(**kwargs):
        seen.update(kwargs)

        class _Report:
            verdict = "pass"

            def to_dict(self):
                return {}

        return _Report()

    monkeypatch.setattr(upgrade_mod, "build_prove_landed_report", fake_build)
    monkeypatch.setattr(upgrade_mod, "format_prove_landed", lambda report, *, as_json: "ok")
    duty = upgrade_mod.UpgradeDuty()
    result = duty._prove_landed(
        argparse.Namespace(
            repo_root="/tmp",
            loops_home=None,
            json=False,
            no_init=True,
            skip_native_spot_checks=True,
        )
    )
    assert result.ok is True
    assert seen["skip_native_spot_checks"] is True


# ---------------------------------------------------------------------------
# Story 100.14 — the loop-home gate asks marshal
# ---------------------------------------------------------------------------


def _envelope(status: str = "ok", verdict: str = "clean", findings: list[dict] | None = None, **data) -> str:
    return json.dumps(
        {
            "command": "preflight",
            "status": status,
            "verdict": verdict,
            "findings": findings or [],
            "data": data,
            "schema_version": 1,
            "data_version": 1,
            "assumptions": [],
        }
    )


def _checked(
    home: MarshalLoopHome, status: str = "ok", verdict: str = "clean", findings: list[dict] | None = None
) -> str:
    """What ``marshal preflight <slug> --check --format json`` prints for *home*."""
    return _envelope(status, verdict, findings, check=True, home=str(home.path), slug=home.slug)


class _Recorder:
    """A command runner that records each argv and answers from a table keyed by the argv's first two words."""

    def __init__(self, answers: dict[tuple[str, str], object]):
        self.answers = answers
        self.calls: list[list[str]] = []
        self.cwds: list[Path] = []

    def __call__(self, argv, cwd):
        self.calls.append(list(argv))
        self.cwds.append(Path(cwd))
        answer = self.answers[(argv[0], argv[1])]
        if isinstance(answer, BaseException):
            raise answer
        return answer


def _done(argv: list[str], code: int, out: str = "", err: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(argv, code, stdout=out, stderr=err)


def _home(tmp_path: Path, slug: str = "acme", *, desynced: bool = False) -> MarshalLoopHome:
    return MarshalLoopHome(slug=slug, path=tmp_path / "loops" / slug, desynced=desynced)


def _repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    return repo


def test_gate_asks_marshal_preflight_check_and_never_bmad_loop_validate(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("marshal", "preflight"): _done([], 0, _checked(home))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert runner.calls == [["marshal", "preflight", "acme", "--check", "--format", "json"]]
    assert runner.cwds == [repo]
    assert gate.name == "loop-home:acme"
    assert gate.ok is True
    assert gate.mutated is False
    assert gate.detail == "marshal preflight --check: clean"
    assert not any("validate" in part for call in runner.calls for part in call)


def test_gate_refreshes_the_relay_then_asks_marshal(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("bmad-loop", "init"): _done([], 0), ("marshal", "preflight"): _done([], 0, _checked(home))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=True, runner=runner)

    assert runner.calls == [
        ["bmad-loop", "init", "--project", str(home.path)],
        ["marshal", "preflight", "acme", "--check", "--format", "json"],
    ]
    assert gate.ok is True
    assert gate.mutated is True


def test_gate_stops_at_a_failed_relay_refresh_and_does_not_ask_marshal(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("bmad-loop", "init"): _done([], 3, err="relay source missing")})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=True, runner=runner)

    assert [call[:2] for call in runner.calls] == [["bmad-loop", "init"]]
    assert gate.ok is False
    assert gate.mutated is True
    assert "bmad-loop init failed (exit 3)" in gate.detail


def test_gate_fails_a_home_with_marshals_finding_codes(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    findings = [
        {"code": "MRS-PREFLIGHT-005", "severity": "error", "message": "sprint status file not found: /x/y"},
        {"code": "MRS-PREFLIGHT-003", "severity": "error", "message": "no multiplexer backend"},
    ]
    runner = _Recorder({("marshal", "preflight"): _done([], 4, _checked(home, "error", "error", findings))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is False
    assert gate.exit_code == 4
    assert "MRS-PREFLIGHT-005" in gate.detail and "MRS-PREFLIGHT-003" in gate.detail
    assert "sprint status file not found" in gate.detail


def test_gate_does_not_pass_a_zero_exit_whose_envelope_is_not_ok(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    for answer in (_done([], 0, _checked(home, "error", "error")), _done([], 0, "not json"), _done([], 0, "")):
        runner = _Recorder({("marshal", "preflight"): answer})
        gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)
        assert gate.ok is False, answer.stdout


def test_gate_does_not_pass_a_non_zero_exit_whose_envelope_says_ok(tmp_path: Path):
    """The exit code and the status must both say so: marshal never pairs a failing exit with ``ok``."""
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("marshal", "preflight"): _done([], 4, _checked(home))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is False
    assert gate.exit_code == 4


def test_gate_passes_a_home_marshal_warns_about_and_says_it_warned(tmp_path: Path):
    """The verdict is marshal's: warnings alone are exit 0, status ``ok``, verdict ``warn``. The old gate failed
    a home on any warning of ``bmad-loop validate``; this one counts them and says the home is not clean."""
    repo, home = _repo(tmp_path), _home(tmp_path)
    findings = [{"code": "MRS-PREFLIGHT-011", "severity": "warn", "message": "harness is one minor ahead"}]
    runner = _Recorder({("marshal", "preflight"): _done([], 0, _checked(home, "ok", "warn", findings))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is True
    assert gate.warnings == 1
    assert "MRS-PREFLIGHT-011" in gate.detail
    assert "ok with warnings" in gate.detail
    assert "clean" not in gate.detail


@pytest.mark.parametrize("verdict", ["error", "unevaluable", "", None])
def test_gate_does_not_pass_an_ok_answer_whose_verdict_is_neither_clean_nor_warn(tmp_path: Path, verdict):
    """Marshal never pairs status ``ok`` with another verdict; an answer that does is not read as a pass."""
    repo, home = _repo(tmp_path), _home(tmp_path)
    answer = json.loads(_checked(home))
    answer["verdict"] = verdict
    runner = _Recorder({("marshal", "preflight"): _done([], 0, json.dumps(answer))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is False
    assert "verdict" in gate.detail


def test_gate_says_a_warn_verdict_is_not_clean_even_with_no_finding_listed(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("marshal", "preflight"): _done([], 0, _checked(home, "ok", "warn", []))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is True
    assert "ok with warnings" in gate.detail and "clean" not in gate.detail
    assert gate.warnings == 1
    assert upgrade_gate._homes_tally([gate]) == "1/1 ok (1 with warnings)"


def test_gate_reads_marshals_verdict_and_never_a_findings_own_severity(tmp_path: Path):
    """In marshal a finding's ``severity`` is presentational; the verdict comes from the finding's code
    (``pyforge.marshal.core.model.Severity``). The gate follows the verdict, and still says what marshal said."""
    repo, home = _repo(tmp_path), _home(tmp_path)
    findings = [{"code": "MRS-PREFLIGHT-099", "severity": "error", "message": "labelled error, classified warn"}]
    runner = _Recorder({("marshal", "preflight"): _done([], 0, _checked(home, "ok", "warn", findings))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is True
    assert gate.warnings == 1
    assert "MRS-PREFLIGHT-099" in gate.detail and "clean" not in gate.detail


@pytest.mark.parametrize(
    ("data", "needle"),
    [
        ({"home": "{home}", "slug": "acme"}, "did not run as a check"),
        ({"check": False, "home": "{home}", "slug": "acme"}, "did not run as a check"),
        ({"check": True, "home": "/somewhere/else/acme", "slug": "acme"}, "judged /somewhere/else/acme"),
        ({"check": True, "slug": "acme"}, "names no home"),
        ({"check": True, "home": "{home}", "slug": "other"}, "judged the project 'other'"),
        ({"check": True, "home": "{home}"}, "names no project"),
    ],
    ids=["no-check-key", "check-false", "another-home", "no-home", "another-slug", "no-slug"],
)
def test_gate_fails_a_clean_answer_that_is_not_a_check_of_this_home(tmp_path: Path, data, needle):
    """A clean answer passes a home only when it is a check, of that home, for that project."""
    repo, home = _repo(tmp_path), _home(tmp_path)
    filled = {k: (v.replace("{home}", str(home.path)) if isinstance(v, str) else v) for k, v in data.items()}
    runner = _Recorder({("marshal", "preflight"): _done([], 0, _envelope(**filled))})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is False
    assert needle in gate.detail


def test_gate_fails_a_home_marshal_reports_desynced_and_runs_nothing_there(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path, desynced=True)
    runner = _Recorder({})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=True, runner=runner)

    assert runner.calls == []
    assert gate.ok is False
    assert gate.mutated is False
    assert "desynced" in gate.detail


def test_gate_says_when_marshal_cannot_be_run(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({("marshal", "preflight"): FileNotFoundError(2, "No such file or directory", "marshal")})

    gate = upgrade_gate.run_loop_home_gate(home, repo=repo, refresh_relays=False, runner=runner)

    assert gate.ok is False
    assert "marshal" in gate.detail and "could not be run" in gate.detail


def _listing(*rows: tuple[str, Path, bool]) -> str:
    return _envelope(homes=[{"slug": s, "path": str(p), "desynced": d, "branch": f"loop/{s}"} for s, p, d in rows])


def test_homes_come_from_marshal_homes(tmp_path: Path):
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    runner = _Recorder(
        {
            ("marshal", "homes"): _done(
                [], 0, _listing(("pyforge-b", loops / "pyforge-b", True), ("pyforge-a", loops / "pyforge-a", False))
            )
        }
    )

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, runner=runner)

    assert error is None
    assert runner.calls == [["marshal", "homes", "--format", "json"]]
    assert runner.cwds == [repo]
    assert homes == (
        MarshalLoopHome(slug="pyforge-a", path=loops / "pyforge-a", desynced=False),
        MarshalLoopHome(slug="pyforge-b", path=loops / "pyforge-b", desynced=True),
    )


def test_a_named_root_selects_the_listed_homes_under_it(tmp_path: Path):
    """``marshal homes`` lists every ``loop/*`` worktree wherever it lives; a root given to the duty selects among them."""
    repo = _repo(tmp_path)
    here, elsewhere = tmp_path / "here", tmp_path / "elsewhere"
    listing = _listing(("pyforge-a", here / "pyforge-a", False), ("pyforge-b", elsewhere / "pyforge-b", False))
    runner = _Recorder({("marshal", "homes"): _done([], 0, listing)})

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, loops_home=here, runner=runner)

    assert error is None
    assert homes == (MarshalLoopHome(slug="pyforge-a", path=here / "pyforge-a", desynced=False),)


def test_a_named_root_does_not_select_a_home_under_a_folder_whose_name_it_begins(tmp_path: Path):
    repo = _repo(tmp_path)
    here, sibling = tmp_path / "here", tmp_path / "here-too"
    listing = _listing(("pyforge-a", here / "pyforge-a", False), ("pyforge-b", sibling / "pyforge-b", False))
    runner = _Recorder({("marshal", "homes"): _done([], 0, listing)})

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, loops_home=here, runner=runner)

    assert error is None
    assert [home.slug for home in homes] == ["pyforge-a"]


def test_a_named_root_with_no_listed_home_under_it_lists_none_and_says_so(tmp_path: Path):
    repo = _repo(tmp_path)
    empty, elsewhere = tmp_path / "empty", tmp_path / "elsewhere"
    empty.mkdir()
    runner = _Recorder({("marshal", "homes"): _done([], 0, _listing(("pyforge-b", elsewhere / "pyforge-b", False)))})

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, loops_home=empty, runner=runner)

    assert homes == ()
    assert error is not None and str(empty) in error and "1" in error


@pytest.mark.parametrize(
    ("answer", "needle"),
    [
        (FileNotFoundError(2, "No such file or directory", "marshal"), "could not be run"),
        (
            _done([], 4, _envelope("error", "error", [{"code": "MRS-HOMES-001", "severity": "error", "message": "x"}])),
            "MRS-HOMES-001",
        ),
        (_done([], 0, "not json"), "unreadable"),
        (_done([], 0, _envelope(homes="nope")), "unreadable"),
    ],
    ids=["marshal-missing", "marshal-refuses", "not-json", "wrong-shape"],
)
def test_homes_listing_that_fails_says_why_and_lists_nothing(tmp_path: Path, answer, needle):
    repo = _repo(tmp_path)
    runner = _Recorder({("marshal", "homes"): answer})

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, runner=runner)

    assert homes == ()
    assert error is not None and needle in error


def test_report_takes_its_homes_from_marshal_and_not_from_the_folder(tmp_path: Path):
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    on_disk = _make_homes(loops, n=3)
    seen: list[str] = []

    def loop_home(home: Path, refresh: bool) -> GateResult:
        seen.append(home.name)
        return GateResult(name=f"loop-home:{home.name}", ok=True, detail="clean")

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(on_disk[:2]),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=loop_home,
        skip_native_spot_checks=True,
    )

    assert sorted(seen) == ["station-0", "station-1"]
    assert report.homes_total == 2
    assert report.verdict == "pass"
    assert any("--no-init" in n and "marshal" in n for n in report.notes)


@pytest.mark.parametrize("error", [None, "marshal could not be run: [Errno 2] No such file or directory: 'marshal'"])
def test_no_home_from_marshal_is_a_failed_gate_that_says_why(tmp_path: Path, error):
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    _make_homes(loops, n=2)

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=lambda: ((), error),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=lambda home, refresh: pytest.fail("no home was listed"),
        skip_native_spot_checks=True,
    )

    gate = next(g for g in report.gates if g.name == "loop-homes")
    assert gate.ok is False
    assert report.verdict == "fail"
    assert (error or "marshal lists no loop home") in gate.detail


def _report_through_the_real_gate(
    tmp_path: Path, monkeypatch, *, loops_home: Path | None, refresh: bool, env_root: Path | None = None
):
    """Drive the report with no injected home runner: the real lister and the real gate over a recorded runner."""
    repo = _repo(tmp_path)
    real = tmp_path / "real"
    homes = [MarshalLoopHome(slug=f"pyforge-{n}", path=real / f"pyforge-{n}", desynced=False) for n in ("a", "b")]
    calls: list[list[str]] = []

    def run(argv, cwd):
        calls.append(list(argv))
        if argv[:2] == ["marshal", "homes"]:
            return _done(argv, 0, _listing(*((h.slug, h.path, False) for h in homes)))
        if argv[:2] == ["marshal", "preflight"]:
            return _done(argv, 0, _checked(next(h for h in homes if h.slug == argv[2])))
        return _done(argv, 0)

    monkeypatch.setattr(upgrade_gate, "_run_marshal_command", run)
    if env_root is None:
        monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    else:
        monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(env_root))
    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops_home,
        refresh_relays=refresh,
        **_rows(),
        skip_native_spot_checks=True,
    )
    return report, calls, real


def test_no_init_reaches_the_real_gate_and_no_relay_is_refreshed(tmp_path: Path, monkeypatch):
    report, calls, _real = _report_through_the_real_gate(tmp_path, monkeypatch, loops_home=None, refresh=False)

    assert report.verdict == "pass"
    assert report.homes_total == 2
    assert [call[:2] for call in calls] == [["marshal", "homes"], ["marshal", "preflight"], ["marshal", "preflight"]]
    assert all(not g.mutated for g in report.gates)


def test_the_relay_refresh_reaches_the_real_gate_once_per_home(tmp_path: Path, monkeypatch):
    report, calls, real = _report_through_the_real_gate(tmp_path, monkeypatch, loops_home=None, refresh=True)

    assert report.verdict == "pass"
    assert [call for call in calls if call[0] == "bmad-loop"] == [
        ["bmad-loop", "init", "--project", str(real / "pyforge-a")],
        ["bmad-loop", "init", "--project", str(real / "pyforge-b")],
    ]
    assert sorted(g.name for g in report.gates if g.mutated) == ["loop-home:pyforge-a", "loop-home:pyforge-b"]


def test_a_named_root_with_no_home_under_it_fails_the_gate_and_refreshes_nothing(tmp_path: Path, monkeypatch):
    """Before the fix a root given to the duty selected nothing: every listed home was judged, and refreshed."""
    empty = tmp_path / "empty"
    empty.mkdir()
    report, calls, _real = _report_through_the_real_gate(tmp_path, monkeypatch, loops_home=empty, refresh=True)

    assert report.verdict == "fail"
    assert report.homes_total == 0
    assert [call[:2] for call in calls] == [["marshal", "homes"]]
    gate = next(g for g in report.gates if g.name == "loop-homes")
    assert str(empty) in gate.detail


def test_the_resolvers_override_selects_as_the_flag_does_and_refreshes_nothing_elsewhere(tmp_path: Path, monkeypatch):
    """With the loop-home root overridden in the environment and no flag, the gate judges the homes under that root
    alone: marshal's own check resolves a home there, so a home listed elsewhere must not be refreshed and then failed."""
    empty = tmp_path / "empty"
    empty.mkdir()
    report, calls, _real = _report_through_the_real_gate(
        tmp_path, monkeypatch, loops_home=None, refresh=True, env_root=empty
    )

    assert report.verdict == "fail"
    assert [call[:2] for call in calls] == [["marshal", "homes"]]
    gate = next(g for g in report.gates if g.name == "loop-homes")
    assert str(empty) in gate.detail


def test_the_headline_does_not_call_a_home_with_warnings_clean(tmp_path: Path):
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    homes = _make_homes(loops, n=2)

    report = build_prove_landed_report(
        repo=repo,
        loops_home=loops,
        homes_lister=_lister(homes),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=lambda home, refresh: GateResult(
            name=f"loop-home:{home.name}", ok=True, detail="marshal preflight --check: ok with warnings", warnings=1
        ),
        skip_native_spot_checks=True,
    )
    text = format_prove_landed(report, as_json=False)

    assert "homes:    2/2 ok (2 with warnings)" in text
    assert "2/2 clean" not in text
    assert any("loop homes: 2/2 ok (2 with warnings)" in n for n in report.notes)


# ---------------------------------------------------------------------------
# Story 165.2 (STEWRD-CAP-196) — the gate judges a v7 tree, and a parked loop home is neither passed nor
# failed. Every home here is a folder under tmp_path, and marshal is a fake: no test lists, reads or writes a real home.
# ---------------------------------------------------------------------------

PARKED_REASON = "the loop homes are parked: the fixture's reason"


def _parked(home: Path, *, state: str = "parked", desynced: bool = False) -> MarshalLoopHome:
    return MarshalLoopHome(
        slug=home.name, path=home, desynced=desynced, home_state=state, home_state_reason=PARKED_REASON
    )


def _held_lister(homes: list[MarshalLoopHome]):
    return lambda: (tuple(homes), None)


def _tree(root: Path) -> dict[str, bytes]:
    """Every entry under *root* with its bytes; a link as the text it points at, a folder as a marker."""
    out: dict[str, bytes] = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            out[rel] = b"-> " + os.readlink(path).encode()
        elif path.is_file():
            out[rel] = path.read_bytes()
        else:
            out[rel] = b"<folder>"
    return out


def _nothing_runs_in_a_home(monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(argv, cwd):
        pytest.fail(f"the gate ran {argv!r} for a home it must not run anything in")

    monkeypatch.setattr(upgrade_gate, "_run_marshal_command", refuse)


def test_the_gate_judges_the_lock_the_overrides_and_the_store_then_the_homes(tmp_path: Path):
    repo = _repo(tmp_path)
    homes = _make_homes(tmp_path / "loops", n=1)

    report = build_prove_landed_report(
        repo=repo,
        homes_lister=_lister(homes),
        refresh_relays=False,
        **_rows(),
        loop_home_runner=lambda home, refresh: GateResult(name=f"loop-home:{home.name}", ok=True, detail="clean"),
        skip_native_spot_checks=True,
    )

    assert [g.name for g in report.gates] == [
        upgrade_gate.LOCK_ROW,
        upgrade_gate.OVERRIDE_ROW,
        upgrade_gate.STORE_ROW,
        "loop-home:station-0",
    ]
    assert report.verdict == "pass"
    assert not hasattr(upgrade_gate, "run_cfe_meta_tests")
    assert not hasattr(upgrade_gate, "run_bmad_drift_integrity")


@pytest.mark.parametrize("failing", ["skill-lock-check", "bmad-override-check", "ticket-store"])
def test_a_failing_row_fails_the_verdict_and_the_report_names_it(tmp_path: Path, failing: str):
    repo = _repo(tmp_path)
    homes = _make_homes(tmp_path / "loops", n=1)

    report = build_prove_landed_report(
        repo=repo,
        homes_lister=_lister(homes),
        refresh_relays=False,
        **_rows(failing=failing),
        loop_home_runner=lambda home, refresh: GateResult(name=f"loop-home:{home.name}", ok=True, detail="clean"),
        skip_native_spot_checks=True,
    )
    text = format_prove_landed(report, as_json=False)

    assert report.verdict == "fail"
    assert [g.name for g in report.gates if not g.ok] == [failing]
    assert f"- [FAIL] {failing}: a planted finding" in text


class _HungOverrideCheck:
    """A process port whose child never ends: it times out when asked for a timeout, and is a hang when it is not."""

    def __init__(self) -> None:
        self.timeouts: list[float | None] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None):  # noqa: ANN001
        self.timeouts.append(timeout_s)
        if timeout_s is None:
            pytest.fail("the override check was launched with no timeout, so a hung child hangs the gate")
        raise ProcessError(f"command timed out after {timeout_s}s: {' '.join(argv)}")


def test_a_hung_override_check_fails_its_row_naming_the_timeout(tmp_path: Path):
    hung = _HungOverrideCheck()

    row = upgrade_gate.run_override_check(_repo(tmp_path), process=hung)

    assert row.name == upgrade_gate.OVERRIDE_ROW
    assert row.ok is False
    assert row.detail.startswith("could not run: ") and "timed out after" in row.detail
    assert len(hung.timeouts) == 1 and hung.timeouts[0] is not None and hung.timeouts[0] > 0


def test_the_override_check_child_is_launched_through_core_process_never_the_raw_runner(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """The raw runner has no timeout; the row's child goes through ``pyforge.core.process`` (a real child here)."""
    repo = _repo(tmp_path)
    script = repo / "scripts" / "bmad_override_check.py"
    script.parent.mkdir()
    script.write_text('print("2 overrides checked, 0 findings")\n', encoding="utf-8")

    def raw(*_args, **_kwargs):
        pytest.fail("the override check was launched through default_tool_runner, which has no timeout")

    monkeypatch.setattr(upgrade_gate, "default_tool_runner", raw)

    row = upgrade_gate.run_override_check(repo)

    assert (row.name, row.ok, row.exit_code) == (upgrade_gate.OVERRIDE_ROW, True, 0)
    assert row.detail == "2 overrides checked, 0 findings"


def test_every_home_marshal_reports_parked_is_counted_parked_and_the_gate_passes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """The 2026-12 shape: the eight homes parked while `factory spin` is off. None is refreshed or asked, none passes,
    none fails, and the report says how many are parked."""
    repo = _repo(tmp_path)
    homes = _make_homes(tmp_path / "loops")
    _nothing_runs_in_a_home(monkeypatch)

    report = build_prove_landed_report(
        repo=repo,
        homes_lister=_held_lister([_parked(home) for home in homes]),
        refresh_relays=True,
        **_rows(),
        skip_native_spot_checks=True,
    )
    text = format_prove_landed(report, as_json=False)
    loop_gates = [g for g in report.gates if g.name.startswith("loop-home:")]

    assert report.verdict == "pass"
    assert (report.homes_total, report.homes_ok, report.homes_parked) == (WORKED_EXAMPLE_LOOP_HOME_COUNT, 0, 8)
    assert len(loop_gates) == WORKED_EXAMPLE_LOOP_HOME_COUNT
    assert all(g.parked and not g.ok and not g.mutated for g in loop_gates)
    assert "homes:    0/0 clean, 8 parked" in text
    assert "- [parked] loop-home:station-0: parked: marshal homes reports this home parked" in text
    assert any("loop homes parked: 8 of 8" in n and PARKED_REASON in n for n in report.notes)
    assert not any("no loop-home gate recorded mutation" in n for n in report.notes)
    payload = report.to_dict()
    assert payload["homes_parked"] == 8 and payload["homes_ok"] == 0
    assert all(g["parked"] for g in payload["gates"] if g["name"].startswith("loop-home:"))


def test_a_parked_home_beside_a_clean_one_and_beside_a_failed_one(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Parked is neither: with a clean home the gate passes, with a failed home it fails, and the tally keeps them
    apart."""
    repo = _repo(tmp_path)
    parked_home, other = _make_homes(tmp_path / "loops", n=2)
    for other_ok, verdict, tally in ((True, "pass", "1/1 clean, 1 parked"), (False, "fail", "0/1 clean, 1 parked")):
        report = build_prove_landed_report(
            repo=repo,
            homes_lister=_held_lister(
                [_parked(parked_home), MarshalLoopHome(slug=other.name, path=other, desynced=False)]
            ),
            refresh_relays=False,
            **_rows(),
            loop_home_runner=lambda home, refresh, ok=other_ok: GateResult(
                name=f"loop-home:{home.name}", ok=ok, detail="clean" if ok else "MRS-PREFLIGHT-005: planted"
            ),
            skip_native_spot_checks=True,
        )

        assert report.verdict == verdict
        assert (report.homes_total, report.homes_ok, report.homes_parked) == (2, int(other_ok), 1)
        assert f"homes:    {tally}" in format_prove_landed(report, as_json=False)


def test_a_home_state_the_gate_does_not_read_fails_that_home_by_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """A home marshal cannot be read for is a named finding, never a silent pass."""
    repo = _repo(tmp_path)
    (home,) = _make_homes(tmp_path / "loops", n=1)
    _nothing_runs_in_a_home(monkeypatch)

    report = build_prove_landed_report(
        repo=repo,
        homes_lister=_held_lister([_parked(home, state="resting")]),
        refresh_relays=True,
        **_rows(),
        skip_native_spot_checks=True,
    )
    gate = next(g for g in report.gates if g.name == "loop-home:station-0")

    assert report.verdict == "fail"
    assert (gate.ok, gate.parked, gate.mutated) == (False, False, False)
    assert "home_state 'resting'" in gate.detail
    assert report.homes_parked == 0


def test_a_desynced_home_fails_even_when_parked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    repo = _repo(tmp_path)
    (home,) = _make_homes(tmp_path / "loops", n=1)
    _nothing_runs_in_a_home(monkeypatch)

    gate = upgrade_gate.run_loop_home_gate(_parked(home, desynced=True), repo=repo, refresh_relays=True)

    assert (gate.ok, gate.parked) == (False, False)
    assert "desynced" in gate.detail


def test_the_real_gate_runs_nothing_in_a_parked_home(tmp_path: Path):
    repo, home = _repo(tmp_path), _home(tmp_path)
    runner = _Recorder({})

    gate = upgrade_gate.run_loop_home_gate(
        MarshalLoopHome(home.slug, home.path, False, "parked", PARKED_REASON),
        repo=repo,
        refresh_relays=True,
        runner=runner,
    )

    assert runner.calls == []
    assert (gate.ok, gate.parked, gate.mutated) == (False, True, False)


def test_marshal_homes_gives_each_home_its_state(tmp_path: Path):
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    rows = [
        {"slug": "pyforge-a", "path": str(loops / "pyforge-a"), "desynced": False, "branch": "loop/pyforge-a"},
        {
            "slug": "pyforge-b",
            "path": str(loops / "pyforge-b"),
            "desynced": False,
            "branch": "loop/pyforge-b",
            "home_state": "parked",
            "home_state_reason": PARKED_REASON,
        },
    ]
    runner = _Recorder({("marshal", "homes"): _done([], 0, _envelope(homes=rows))})

    homes, error = upgrade_gate.list_marshal_loop_homes(repo, runner=runner)

    assert error is None
    assert [(h.slug, h.home_state, h.home_state_reason) for h in homes] == [
        ("pyforge-a", None, ""),
        ("pyforge-b", "parked", PARKED_REASON),
    ]


def _cli_over_fixture_homes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, parked: bool
) -> tuple[Path, Path, list[list[str]]]:
    """The command as an operator runs it, over two fixture homes: the loop-home root is overridden to a folder under
    tmp_path (``BMAD_LOOP_HOME_ROOT``), marshal is a fake that lists those homes, and the fake ``bmad-loop init``
    writes a relay file, as the real one does, into the home it refreshes."""
    repo = _repo(tmp_path)
    loops = tmp_path / "loops"
    homes = _make_homes(loops, n=2)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loops))
    state = {"home_state": "parked", "home_state_reason": PARKED_REASON} if parked else {}
    listing = _envelope(
        homes=[{"slug": h.name, "path": str(h), "desynced": False, "branch": f"loop/{h.name}", **state} for h in homes]
    )
    calls: list[list[str]] = []

    def run(argv, cwd):
        calls.append(list(argv))
        if argv[:2] == ["marshal", "homes"]:
            return _done(argv, 0, listing)
        if argv[:2] == ["marshal", "preflight"]:
            home = next(h for h in homes if h.name == argv[2])
            return _done(argv, 0, _checked(MarshalLoopHome(home.name, home, False)))
        if argv[:2] == ["bmad-loop", "init"]:
            Path(argv[3], ".bmad-loop", "relay.sh").write_text("#!/bin/sh\n", encoding="utf-8")
            return _done(argv, 0)
        return pytest.fail(f"unexpected command {argv!r}")

    monkeypatch.setattr(upgrade_gate, "_run_marshal_command", run)
    for name, row in (
        ("run_skill_lock_check", upgrade_gate.LOCK_ROW),
        ("run_override_check", upgrade_gate.OVERRIDE_ROW),
        ("run_ticket_store_check", upgrade_gate.STORE_ROW),
    ):
        monkeypatch.setattr(
            upgrade_gate, name, lambda *_a, row=row, **_k: GateResult(name=row, ok=True, detail="clean")
        )
    return repo, loops, calls


@pytest.mark.parametrize("parked", [False, True], ids=["homes-judged", "homes-parked"])
def test_no_init_writes_nothing_in_a_loop_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys, parked: bool):
    repo, loops, calls = _cli_over_fixture_homes(tmp_path, monkeypatch, parked=parked)
    before = _tree(loops)

    code = main(["upgrade", "prove-landed", "--repo-root", str(repo), "--no-init", "--skip-native-spot-checks"])

    assert code == EXIT_OK, capsys.readouterr()
    assert _tree(loops) == before
    assert not any(call[0] == "bmad-loop" for call in calls)


def test_the_relay_refresh_writes_in_a_judged_home_and_never_in_a_parked_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
):
    """The fake refresh writes (so the byte comparison above can fail); a parked home is not refreshed even without
    ``--no-init``."""
    repo, loops, calls = _cli_over_fixture_homes(tmp_path, monkeypatch, parked=False)
    before = _tree(loops)
    assert main(["upgrade", "prove-landed", "--repo-root", str(repo), "--skip-native-spot-checks"]) == EXIT_OK
    assert _tree(loops) != before

    parked_tmp = tmp_path / "parked"
    parked_tmp.mkdir()
    repo, loops, calls = _cli_over_fixture_homes(parked_tmp, monkeypatch, parked=True)
    before = _tree(loops)
    code = main(["upgrade", "prove-landed", "--repo-root", str(repo), "--skip-native-spot-checks"])
    out = capsys.readouterr().out

    assert code == EXIT_OK
    assert _tree(loops) == before
    assert calls == [["marshal", "homes", "--format", "json"]]
    assert "homes:    0/0 clean, 2 parked" in out


@pytest.mark.parametrize("verb", ["prove-landed", "verify"])
def test_the_help_of_the_prove_landed_verbs_names_the_gates_it_runs_now(
    verb: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """DW-steward-165-2-4: the gate runs the lock check, the override check, the ticket store and the loop homes; its
    help named the 6.x drift integrity check and the CFE meta-tests it no longer runs."""
    assert main(["upgrade", verb, "--help"]) == EXIT_OK
    help_text = " ".join(capsys.readouterr().out.split())

    assert "--repo-root DIR override the repo root the lock check, the override check and the ticket store read" in (
        help_text
    )
    assert "drift" not in help_text and "CFE" not in help_text


def test_the_upgrade_help_names_the_gates_prove_landed_runs_now(capsys: pytest.CaptureFixture[str]) -> None:
    """DW-steward-165-2-4: the verb's own help line, listed under `upgrade --help`, names the four rows of the gate."""
    assert main(["upgrade", "--help"]) == EXIT_OK
    help_text = " ".join(capsys.readouterr().out.split())

    assert "CAP-13 post-apply gate: the lock check + the override check + the ticket store + for each loop home" in (
        help_text
    )
    assert "bmad-drift integrity" not in help_text and "CFE meta-tests" not in help_text
