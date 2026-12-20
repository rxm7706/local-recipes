"""Story 63.4 — ``steward session check``: one verdict for session preconditions."""

from __future__ import annotations

import enum
import json
import shutil
import subprocess
import sys
import types
from collections.abc import Sequence
from pathlib import Path

import pytest

from pyforge.steward import bootstrap
from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.session import (
    SessionDuty,
    SessionFinding,
    _active_project_slug,
    _bmad_method_finding,
    _gh_auth_finding,
    _pixi_guild_finding,
    _scribe_reachability_finding,
    _seed_kit_findings,
    _ticket_store_finding,
    _unreadable_ticket_file,
    format_session_report,
    gather_session_findings,
)
from pyforge.steward.upgrade import CommandRunner

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


@pytest.fixture
def repo_root() -> Path:
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / "scripts" / "bmad-loop-worktree").is_file():
            return ancestor
    pytest.fail("could not locate local-recipes repo root from test file location")


# --------------------------------------------------------------------------
# Finding (1): pixi + pyforge-guild materialized
# --------------------------------------------------------------------------


def test_pixi_guild_finding_missing_pixi(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    finding = _pixi_guild_finding(tmp_path)
    assert finding.name == "pixi-guild"
    assert finding.ok is False
    assert finding.remedy is not None
    assert "install-pixi" in finding.remedy


def test_a_missing_tools_remedy_is_its_data_row_the_one_init_and_validate_fast_print(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 135.1: one remedy per tool. With the data file loaded, the session's pixi and gh remedies are
    ``bootstrap.prereq_remedies`` -- the desktop rows' commands -- never a second hand-written copy."""
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    remedies = bootstrap.prereq_remedies(repo_root)
    assert remedies is not bootstrap._REMEDIES  # the data file loaded, so this is the data path
    assert _pixi_guild_finding(repo_root).remedy == remedies["pixi"]["missing"]
    assert _gh_auth_finding(root=repo_root).remedy == remedies["gh"]["missing"]
    assert remedies["gh"]["missing"] != bootstrap._REMEDIES["gh"]["missing"]  # the data row, not the code table


def test_a_missing_tools_remedy_falls_back_to_the_code_table_without_a_data_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    assert _pixi_guild_finding(tmp_path).remedy == bootstrap._REMEDIES["pixi"]["missing"]
    assert _gh_auth_finding(root=tmp_path).remedy == bootstrap._REMEDIES["gh"]["missing"]


def test_pixi_guild_finding_env_not_materialized(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda name: f"/usr/bin/{name}")
    finding = _pixi_guild_finding(tmp_path)
    assert finding.ok is False
    assert finding.remedy == "pixi install --frozen -e pyforge-guild"


def test_pixi_guild_finding_ok(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda name: f"/usr/bin/{name}")
    (tmp_path / ".pixi" / "envs" / "pyforge-guild").mkdir(parents=True)
    finding = _pixi_guild_finding(tmp_path)
    assert finding.ok is True
    assert finding.remedy is None


# --------------------------------------------------------------------------
# Finding (2): bmad-method drift verdict
# --------------------------------------------------------------------------


def _hide_doctor(monkeypatch: pytest.MonkeyPatch) -> None:
    """The doctor-hidden state of ``_DOCTOR_STATES``: make ``pyforge.doctor`` unimportable
    for one test, whatever env runs it (``-e pyforge-guild`` installs doctor; Story 79.1).
    Every submodule is masked too: a cached ``pyforge.doctor.models`` would import without
    its parent."""
    for name in (
        "pyforge.doctor",
        "pyforge.doctor.models",
        "pyforge.doctor.sources",
        "pyforge.doctor.sources.bmad_method",
    ):
        monkeypatch.setitem(sys.modules, name, None)


#: The one command whose verdict finding (2) takes, everywhere (Story 123.3, operator ruling 2026-11-10).
_DRIFT_ARGV = ["pixi", "run", "-e", "pyforge-guild", "bmad-drift-check"]
_DRIFT_REMEDY = "pixi run -e pyforge-guild bmad-drift-check"


def _make_doctor_importable(monkeypatch: pytest.MonkeyPatch) -> None:
    """Inject a ``pyforge.doctor`` whose bmad-method and factory sources would report no
    FAIL row. The in-process read this replaced passed here whatever the pin said, so a
    guard that could not fire; now it must never be consulted at all."""

    def never_called(_root: Path) -> list[object]:
        pytest.fail("finding (2) read pyforge.doctor in-process instead of bmad-drift-check")

    class FakeDoctorStatus(enum.Enum):
        OK = "ok"
        FAIL = "fail"

    models_mod = types.ModuleType("pyforge.doctor.models")
    models_mod.DoctorStatus = FakeDoctorStatus  # type: ignore[attr-defined]
    sources_pkg = types.ModuleType("pyforge.doctor.sources")
    bmad_method_mod = types.ModuleType("pyforge.doctor.sources.bmad_method")
    bmad_method_mod.gather = never_called  # type: ignore[attr-defined]
    factory_mod = types.ModuleType("pyforge.doctor.sources.factory")
    factory_mod.gather = never_called  # type: ignore[attr-defined]
    sources_pkg.bmad_method = bmad_method_mod  # type: ignore[attr-defined]
    sources_pkg.factory = factory_mod  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pyforge.doctor", types.ModuleType("pyforge.doctor"))
    monkeypatch.setitem(sys.modules, "pyforge.doctor.models", models_mod)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources", sources_pkg)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources.bmad_method", bmad_method_mod)
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources.factory", factory_mod)


def _drift_runner(returncode: int, stdout: str = "") -> tuple[list[list[str]], CommandRunner]:
    """A stubbed ``bmad-drift-check``: records each argv and answers with ``returncode``."""
    calls: list[list[str]] = []

    def run(argv: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        calls.append(list(argv))
        return subprocess.CompletedProcess(list(argv), returncode, stdout=stdout, stderr="")

    return calls, run


_DOCTOR_STATES = pytest.mark.parametrize("doctor_importable", [False, True], ids=["doctor-hidden", "doctor-importable"])


@_DOCTOR_STATES
def test_bmad_method_finding_fails_when_the_drift_check_exits_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, doctor_importable: bool
) -> None:
    """Exit 1 (findings) fails finding (2) with the bmad-drift-check remedy, doctor or not."""
    (_make_doctor_importable if doctor_importable else _hide_doctor)(monkeypatch)
    calls, run = _drift_runner(1, "[bmad-drift] pin-drift: FAIL -- bmad-method behind its pin\n")
    finding = _bmad_method_finding(tmp_path, run)
    assert finding.name == "bmad-method"
    assert finding.ok is False
    assert finding.remedy == _DRIFT_REMEDY
    assert "exit 1" in finding.detail
    assert "pin-drift: FAIL" in finding.detail
    assert calls == [_DRIFT_ARGV]


@_DOCTOR_STATES
def test_bmad_method_finding_passes_when_the_drift_check_exits_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, doctor_importable: bool
) -> None:
    (_make_doctor_importable if doctor_importable else _hide_doctor)(monkeypatch)
    calls, run = _drift_runner(0)
    finding = _bmad_method_finding(tmp_path, run)
    assert finding.ok is True
    assert finding.remedy is None
    assert "bmad-drift-check" in finding.detail
    assert calls == [_DRIFT_ARGV]


def test_bmad_method_finding_could_not_run_is_a_failure(tmp_path: Path) -> None:
    """Exit 2 (the check could not run) never reads as a pass."""
    _calls, run = _drift_runner(2)
    finding = _bmad_method_finding(tmp_path, run)
    assert finding.ok is False
    assert "could-not-run (exit 2)" in finding.detail
    assert finding.remedy == _DRIFT_REMEDY


def test_bmad_method_finding_launch_error_is_a_failure(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A pixi that cannot launch is could-not-run (exit 2), and the detail names no doctor import."""

    def fake_run(argv: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        raise OSError("pixi: not found")

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _bmad_method_finding(tmp_path)
    assert finding.ok is False
    assert "could-not-run (exit 2)" in finding.detail
    assert "pixi: not found" in finding.detail
    assert "pyforge.doctor" not in finding.detail
    assert finding.remedy == _DRIFT_REMEDY


def test_bmad_method_finding_timeout_is_a_failure(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_run(argv: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        raise subprocess.TimeoutExpired(argv, 60)

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _bmad_method_finding(tmp_path)
    assert finding.ok is False
    assert "could-not-run (exit 124)" in finding.detail
    assert finding.remedy == _DRIFT_REMEDY


def test_bmad_method_finding_default_runner_shells_the_drift_task_frozen(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """With no runner given, the real subprocess runs the pixi task in the repo root, frozen:
    ``pixi run --frozen`` does not hand ``--frozen`` to a child pixi (review round 1)."""
    seen: dict[str, object] = {}

    def fake_run(argv: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        seen["argv"] = list(argv)
        seen["cwd"] = kwargs.get("cwd")
        env = kwargs.get("env")
        seen["PIXI_FROZEN"] = env.get("PIXI_FROZEN") if isinstance(env, dict) else None
        seen["timeout"] = kwargs.get("timeout")
        return subprocess.CompletedProcess(list(argv), 1, stdout="", stderr="")

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _bmad_method_finding(tmp_path)
    assert finding.ok is False
    assert seen == {"argv": _DRIFT_ARGV, "cwd": tmp_path, "PIXI_FROZEN": "true", "timeout": 60.0}


# --------------------------------------------------------------------------
# Findings (3) token-kit and (5) codegraph-index -- one `seed check --json` call
# --------------------------------------------------------------------------


def _completed(stdout: str = "", stderr: str = "", returncode: int = 0) -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(args=[], returncode=returncode, stdout=stdout, stderr=stderr)


def _seed_envelope(kit: list[dict[str, str]]) -> str:
    """``marshal seed check --json``'s real stdout: the schema-stable ``{verb, ok, result}``
    envelope every seed verb shares (marshal ``cli/seed.py::_json_ok_envelope``, Story 12.5),
    with ``kit`` under ``result``. Story 73.1 (CAP-162): these fakes used a bare ``{"kit": ...}``
    that marshal never emits, so the tests passed while every real run read as unparseable."""
    return json.dumps({"verb": "check", "ok": True, "result": {"strict": False, "findings": [], "kit": kit}})


#: One ``marshal seed check --json`` document recorded from the live CLI (Story 73.1): exit 1
#: (its own report is failing), the kit under ``result``, no absolute paths.
_RECORDED_ENVELOPE = Path(__file__).resolve().parent.parent / "fixtures" / "marshal_seed_check_envelope.json"

#: Marshal's two silent kit outcomes (``seed/detect/kit.py::KitStatus``: OK and OFF), written
#: out here rather than read from the module under test (Story 81.1).
_MARSHAL_SILENT = {"ok", "layer-off"}


def test_seed_kit_findings_read_the_recorded_live_document(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """73.1 AC1: the recorded document, returned with exit 1, names every non-ok kit item
    with its status; nothing reads "unparseable". Story 81.1: its ``layer-off`` item is
    silent, as marshal's kit contract makes it, so it is not among the named items."""
    text = _RECORDED_ENVELOPE.read_text(encoding="utf-8")
    kit = json.loads(text)["result"]["kit"]
    non_ok = [f"{entry['item']}: {entry['status']}" for entry in kit if entry["status"] not in _MARSHAL_SILENT]
    codegraph = next(entry for entry in kit if entry["item"] == "codegraph-index")
    assert non_ok, "the recorded document must carry a non-ok kit to prove this path"
    assert any(entry["status"] == "layer-off" for entry in kit), "the recorded document carries a layer-off item"
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=text, returncode=1))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert kit_finding.detail == "; ".join(non_ok)
    # Story 81.1 AC4, stated literally for the document recorded on 2026-10-01.
    assert kit_finding.detail == "caveman-skill: missing; codegraph-index: missing"
    assert "ccr-store" not in kit_finding.detail
    assert codegraph_finding.ok is (codegraph["status"] in _MARSHAL_SILENT)
    assert codegraph["status"] in codegraph_finding.detail
    assert "unparseable" not in kit_finding.detail + codegraph_finding.detail


@pytest.mark.parametrize("returncode", [0, 1])
def test_seed_kit_findings_an_all_ok_kit_is_ok_whatever_the_exit_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, returncode: int
) -> None:
    """73.1 AC2: the seed check exits 1 whenever its own report fails; the exit code is
    never the kit's verdict."""
    document = json.loads(_RECORDED_ENVELOPE.read_text(encoding="utf-8"))
    for entry in document["result"]["kit"]:
        entry["status"] = "ok"
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check",
        lambda _root: _completed(stdout=json.dumps(document), returncode=returncode),
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is True
    assert codegraph_finding.ok is True


def test_seed_kit_findings_probe_could_not_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def raise_oserror(_root: Path) -> subprocess.CompletedProcess[str]:
        raise OSError("no such file")

    monkeypatch.setattr("pyforge.steward.session._run_seed_check", raise_oserror)
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert codegraph_finding.ok is False
    assert "could not run" in kit_finding.detail
    assert kit_finding.remedy == "pixi run -e pyforge-guild marshal seed kit --apply"


def test_seed_kit_findings_unparseable_output(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout="not json"))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert codegraph_finding.ok is False
    assert "unparseable output" in kit_finding.detail


def test_seed_kit_findings_all_ok(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {
        "kit": [
            {"item": "caveman-skill", "layer": "output", "status": "ok"},
            {"item": "ccr-store", "layer": "wire", "status": "ok"},
            {"item": "codegraph-index", "layer": "structure-graph", "status": "ok", "detail": "fresh"},
        ]
    }
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(payload["kit"]))
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is True
    assert kit_finding.remedy is None
    assert codegraph_finding.ok is True
    assert codegraph_finding.detail == "fresh"


def test_seed_kit_findings_non_ok_item_fails_kit(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {
        "kit": [
            {"item": "caveman-skill", "layer": "output", "status": "missing"},
            {"item": "ccr-store", "layer": "wire", "status": "ok"},
            {"item": "codegraph-index", "layer": "structure-graph", "status": "ok"},
        ]
    }
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(payload["kit"]))
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert "caveman-skill: missing" in kit_finding.detail
    assert kit_finding.remedy == "pixi run -e pyforge-guild marshal seed kit --apply"
    # codegraph-index item itself is ok -- independent of the other kit items
    assert codegraph_finding.ok is True


def test_seed_kit_findings_missing_codegraph_entry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {"kit": [{"item": "caveman-skill", "layer": "output", "status": "ok"}]}
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(payload["kit"]))
    )
    _kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert codegraph_finding.ok is False
    assert "no codegraph-index entry" in codegraph_finding.detail


def test_seed_kit_findings_codegraph_stale(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {
        "kit": [
            {"item": "codegraph-index", "layer": "structure-graph", "status": "stale", "detail": "6 days old"},
        ]
    }
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(payload["kit"]))
    )
    _kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert codegraph_finding.ok is False
    assert "stale" in codegraph_finding.detail
    assert codegraph_finding.remedy == "pixi run -e pyforge-guild marshal seed kit --apply"


def test_seed_kit_findings_stale_is_named_and_layer_off_is_silent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 73.1's kit -- the wire layer declared off, the codegraph index stale. Story 81.1:
    only the stale index fails the finding; the declared-off layer is marshal's silent
    outcome and is not named among the failures."""
    kit = [
        {"item": "caveman-skill", "layer": "output", "status": "ok"},
        {"item": "ccr-store", "layer": "wire", "status": "layer-off"},
        {"item": "codegraph-index", "layer": "structure-graph", "status": "stale", "detail": "predates HEAD"},
    ]
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(kit), returncode=1)
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert kit_finding.detail == "codegraph-index: stale"
    assert codegraph_finding.ok is False
    assert codegraph_finding.detail == "codegraph-index: stale -- predates HEAD"


def test_seed_kit_findings_a_layer_off_item_is_silent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 81.1 AC1: a kit whose only non-``ok`` item is ``layer-off`` -- the wire layer at
    the repo default ``"auto"``, which ``seed check`` reads as off in every dispatch
    worktree -- reads ok, and the detail still names the item with its status."""
    kit = [
        {"item": "caveman-skill", "layer": "output", "status": "ok"},
        {
            "item": "ccr-store",
            "layer": "wire",
            "status": "layer-off",
            "detail": "the 'wire' context layer is declared off",
        },
        {"item": "codegraph-index", "layer": "structure-graph", "status": "ok", "detail": "fresh"},
    ]
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(kit), returncode=1)
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is True
    assert kit_finding.remedy is None
    assert kit_finding.detail == "caveman-skill: ok; ccr-store: layer-off; codegraph-index: ok"
    assert codegraph_finding.ok is True
    assert codegraph_finding.detail == "fresh"


def test_seed_kit_findings_a_layer_off_codegraph_index_is_silent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 81.1 AC2: a ``codegraph-index`` entry at ``layer-off`` (the structure-graph layer
    declared off) reads ok in both findings, its detail naming the status."""
    kit = [
        {
            "item": "codegraph-index",
            "layer": "structure-graph",
            "status": "layer-off",
            "detail": "the 'structure-graph' context layer is declared off",
        },
    ]
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(kit)))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is True
    assert codegraph_finding.ok is True
    assert codegraph_finding.remedy is None
    assert codegraph_finding.detail == (
        "codegraph-index: layer-off -- the 'structure-graph' context layer is declared off"
    )


@pytest.mark.parametrize("status", ["missing", "stale", "instrument-unavailable", "no-such-status"])
def test_seed_kit_findings_every_other_status_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, status: str
) -> None:
    """Story 81.1 AC3: only ``ok`` and ``layer-off`` are silent. Marshal's three finding
    statuses, and a status this module does not know, fail both findings."""
    kit = [{"item": "codegraph-index", "layer": "structure-graph", "status": status}]
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=_seed_envelope(kit)))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert kit_finding.detail == f"codegraph-index: {status}"
    assert codegraph_finding.ok is False
    assert codegraph_finding.detail.startswith(f"codegraph-index: {status}")


@pytest.mark.parametrize("status", [["ok"], {"state": "ok"}, None, 0])
def test_seed_kit_findings_a_status_that_is_not_a_string_fails_closed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, status: object
) -> None:
    """Story 81.1 review 1: an unhashable or missing status fails both findings instead of
    raising ``TypeError`` out of the silent-status lookup."""
    kit = [{"item": "codegraph-index", "layer": "structure-graph", "status": status}]
    payload = json.dumps({"verb": "check", "ok": True, "result": {"kit": kit}})
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=payload))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert codegraph_finding.ok is False
    assert codegraph_finding.detail == f"codegraph-index: {status}"


def test_seed_kit_findings_error_envelope_reports_its_message(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """73.1 AC3: an ``ok: false`` envelope names the seed error's type and message."""
    payload = {
        "verb": "check",
        "ok": False,
        "error": {"type": "ManifestError", "message": "bad manifest", "remedy": "reinstall marshal"},
    }
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=json.dumps(payload), returncode=1)
    )
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert codegraph_finding.ok is False
    assert "reported a seed error: ManifestError: bad manifest" in kit_finding.detail
    assert kit_finding.detail == codegraph_finding.detail
    assert kit_finding.remedy == "pixi run -e pyforge-guild marshal seed kit --apply"


@pytest.mark.parametrize(
    ("stdout", "expected"),
    [
        (json.dumps({"kit": [{"item": "codegraph-index", "status": "ok"}]}), "no kit report (keys found: kit)"),
        (
            json.dumps({"verb": "check", "ok": True, "result": {}}),
            "no kit report (keys found: ok, result, verb; result keys: none)",
        ),
        (json.dumps({"verb": "check", "ok": True, "result": {"kit": "not a list"}}), "no kit report"),
        (json.dumps(["not", "an", "object"]), "no kit report: the document is a JSON list"),
        (json.dumps({"verb": "check", "ok": False}), "reported a seed error with no detail"),
        (json.dumps({"verb": "check", "ok": True, "result": {"kit": ["x"]}}), "returned a malformed kit entry"),
    ],
)
def test_seed_kit_findings_payload_without_an_envelope_kit_is_non_ok(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, stdout: str, expected: str
) -> None:
    """73.1 AC5: a JSON document with no ``result.kit`` reads "no kit report", naming the
    keys it found -- never "unparseable". A bare top-level ``kit`` (the shape the pre-73.1
    fakes used) is not marshal's output and is not read as if it were."""
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: _completed(stdout=stdout))
    kit_finding, codegraph_finding = _seed_kit_findings(tmp_path)
    assert kit_finding.ok is False
    assert codegraph_finding.ok is False
    assert expected in kit_finding.detail
    assert "unparseable" not in kit_finding.detail


def test_seed_kit_findings_parse_the_real_marshal_seed_check(repo_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Stories 73.1 / 79.1: the halves of CAP-5 drifted because each side's tests faked
    the other's output. Where the ``marshal`` CLI is installed (``-e pyforge-guild``), run
    the real ``marshal seed check --json`` against this repo and parse its stdout;
    skips in ``-e pyforge-steward``, which has no marshal. Calls the CLI, never
    imports ``pyforge.marshal``."""
    marshal = shutil.which("marshal")
    if marshal is None:
        pytest.skip("the marshal CLI is not installed in this environment")
    real = subprocess.run(
        [marshal, "seed", "check", "--json"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    monkeypatch.setattr("pyforge.steward.session._run_seed_check", lambda _root: real)
    kit_finding, codegraph_finding = _seed_kit_findings(repo_root)
    for finding in (kit_finding, codegraph_finding):
        assert "unparseable" not in finding.detail, finding.detail
        assert "no kit report" not in finding.detail, finding.detail
        assert "seed error" not in finding.detail, finding.detail
    assert "no codegraph-index entry" not in codegraph_finding.detail
    # the detail names real kit items, whichever of them are ok today
    assert any(item in kit_finding.detail for item in ("caveman-skill", "ccr-store", "codegraph-index"))


# --------------------------------------------------------------------------
# Finding (4): gh auth + rate limit -- must NEVER fail open
# --------------------------------------------------------------------------


def test_gh_auth_finding_gh_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    finding = _gh_auth_finding()
    assert finding.ok is False
    assert finding.remedy is not None


def test_gh_auth_finding_launch_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")

    def raise_oserror(*_args: object, **_kwargs: object) -> None:
        raise OSError("boom")

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", raise_oserror)
    finding = _gh_auth_finding()
    assert finding.ok is False
    assert finding.remedy == "gh auth login"


def test_gh_auth_finding_unauthenticated(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")
    monkeypatch.setattr(
        "pyforge.steward.session.subprocess.run",
        lambda argv, **_kw: _completed(returncode=1, stderr="not logged in"),
    )
    finding = _gh_auth_finding()
    assert finding.ok is False
    assert finding.remedy == "gh auth login"


def test_gh_auth_finding_rate_limit_command_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")

    def fake_run(argv: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        if "auth" in argv:
            return _completed(returncode=0)
        return _completed(returncode=1, stderr="network error")

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _gh_auth_finding()
    assert finding.ok is False


def test_gh_auth_finding_rate_limit_unparseable(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")

    def fake_run(argv: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        if "auth" in argv:
            return _completed(returncode=0)
        return _completed(returncode=0, stdout="not json")

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _gh_auth_finding()
    assert finding.ok is False
    assert "unparseable" in finding.detail


def test_gh_auth_finding_exhausted_rate_limit(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")

    def fake_run(argv: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        if "auth" in argv:
            return _completed(returncode=0)
        return _completed(returncode=0, stdout=json.dumps({"resources": {"core": {"remaining": 0}}}))

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _gh_auth_finding()
    assert finding.ok is False
    assert "exhausted" in finding.detail


def test_gh_auth_finding_ok(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/gh")

    def fake_run(argv: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        if "auth" in argv:
            return _completed(returncode=0)
        return _completed(returncode=0, stdout=json.dumps({"resources": {"core": {"remaining": 4999}}}))

    monkeypatch.setattr("pyforge.steward.session.subprocess.run", fake_run)
    finding = _gh_auth_finding()
    assert finding.ok is True
    assert finding.remedy is None
    assert "4999" in finding.detail


# --------------------------------------------------------------------------
# Finding (6): the planning store reads for the active project (Story 165.3: through pyforge.core.ticket_tree)
# --------------------------------------------------------------------------


def test_active_project_slug_prefers_flag_over_env_and_marker(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", "env-slug")
    marker = tmp_path / "_bmad" / "custom" / ".active-project"
    marker.parent.mkdir(parents=True)
    marker.write_text("marker-slug\n", encoding="utf-8")
    assert _active_project_slug(project="flag-slug", root=tmp_path) == "flag-slug"


def test_active_project_slug_env_beats_marker(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", "env-slug")
    marker = tmp_path / "_bmad" / "custom" / ".active-project"
    marker.parent.mkdir(parents=True)
    marker.write_text("marker-slug\n", encoding="utf-8")
    assert _active_project_slug(project=None, root=tmp_path) == "env-slug"


def test_active_project_slug_reads_no_marker(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 165.8: marshal's Story 139.17 retired the active-project marker, so a marker left in a parked checkout
    resolves no project; the flag and ``BMAD_ACTIVE_PROJECT`` are the only two sources."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    marker = tmp_path / "_bmad" / "custom" / ".active-project"
    marker.parent.mkdir(parents=True)
    marker.write_text("marker-slug\n", encoding="utf-8")
    assert _active_project_slug(project=None, root=tmp_path) is None


def test_active_project_slug_none_when_nothing_resolves(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    assert _active_project_slug(project=None, root=tmp_path) is None


def _steward_store(root: Path) -> Path:
    """A planning store with the steward initiative: one epic of two tickets, one with a plan in review."""
    from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store

    built = build_store(
        root,
        [
            Initiative(
                "steward",
                [
                    Epic(
                        1,
                        "An epic",
                        [
                            Entry(1, "A planned story"),
                            Entry(2, "A built story", story={}, plan=Plan(status="in-review")),
                        ],
                    )
                ],
            )
        ],
    )
    return built.initiatives["steward"]


def test_ticket_store_finding_no_active_project_is_ok(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    finding = _ticket_store_finding(root=tmp_path, project=None)
    assert finding.ok is True
    assert finding.remedy is None


def test_ticket_store_finding_reads_the_initiative_through_the_ticket_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.3: the sixth finding reads the store's status in place of the Tier-3 feed, through
    `pyforge.core.ticket_tree`, and no feed is planted or read."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    _steward_store(tmp_path)
    reads: list[tuple[Path, str]] = []
    from pyforge.core import ticket_tree

    real = ticket_tree.read_statuses
    monkeypatch.setattr(
        ticket_tree, "read_statuses", lambda root, station: reads.append((root, station)) or real(root, station)
    )

    finding = _ticket_store_finding(root=tmp_path, project="pyforge-steward")

    assert (finding.name, finding.ok) == ("ticket-store", True)
    assert finding.detail == (
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward reads: 2 ticket(s): 1 in-review, 1 planned"
    )
    assert reads == [(tmp_path, "pyforge-steward")]
    assert not (tmp_path / "_bmad-output" / "projects").exists()


def test_ticket_store_finding_missing_initiative_names_what_to_check_not_a_command_on_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The review of Story 165.3 (D6): a missing initiative folder is the finding, and its remedy names what writes the
    folder and what to check; it never runs the store's status command on the folder that is not there."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    finding = _ticket_store_finding(root=tmp_path, project="pyforge-steward")
    assert finding.ok is False
    assert finding.detail == (
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward is not a folder: the planning store holds no "
        "initiative for active project 'pyforge-steward'"
    )
    assert finding.remedy == (
        "check that this checkout holds the converted planning store (_bmad-output/program-pyforge, which the BMAD v7 "
        "conversion writes) and that 'pyforge-steward' is the station you mean"
    )
    assert "status" not in finding.remedy


def test_ticket_store_finding_a_tickets_toml_that_does_not_parse_names_the_stores_own_status_command(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    initiative = _steward_store(tmp_path)
    (initiative / "tickets" / "tickets.toml").write_text("[[epic\nthis is not toml\n", encoding="utf-8")

    finding = _ticket_store_finding(root=tmp_path, project="pyforge-steward")

    assert finding.ok is False
    assert finding.detail.startswith(
        "the planning store does not read for active project 'pyforge-steward': initiative-pyforge-steward/tickets/"
        "tickets.toml: "
    ), finding.detail
    assert finding.remedy == (
        "uv run _bmad/method/scripts/tickets.py --project-root . status "
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward"
    )


def _a_ticket_file(initiative: Path) -> Path:
    return next(p for p in sorted(initiative.rglob("tickets.toml")) if p.parent.parent.name.startswith("epic-"))


@pytest.mark.parametrize(
    ("plant", "said"),
    [
        (lambda path: path.write_bytes(b"\xff\xfe\x00bad"), "cannot be read (not UTF-8 text: "),
        (lambda path: (path.parent / "story-zz-plan.md").mkdir(), "cannot be read ([Errno 21] Is a directory: "),
    ],
    ids=["not-utf-8", "unreadable"],
)
def test_ticket_store_finding_a_ticket_file_that_cannot_be_read_is_the_finding_naming_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, plant, said
) -> None:
    """The review of Story 165.3 (D6): a ticket file that does not decode, or cannot be read, is the finding (never an
    exception), and the finding names the file."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    breakdown = _a_ticket_file(_steward_store(tmp_path))
    plant(breakdown)
    culprit = breakdown if said.startswith("cannot be read (not") else breakdown.parent / "story-zz-plan.md"

    finding = _ticket_store_finding(root=tmp_path, project="pyforge-steward")

    assert (finding.name, finding.ok) == ("ticket-store", False)
    assert finding.detail.startswith(f"{culprit.relative_to(tmp_path).as_posix()} {said}"), finding.detail
    assert finding.detail.endswith(", so the planning store does not read for active project 'pyforge-steward'")
    assert finding.remedy == (
        f"restore or fix {culprit.relative_to(tmp_path).as_posix()} (`git status` shows whether it changed), then run "
        "`uv run _bmad/method/scripts/tickets.py --project-root . status "
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward`"
    )


def test_unreadable_ticket_file_names_the_file_an_os_error_names_and_falls_back_to_the_initiative(
    tmp_path: Path,
) -> None:
    """DW-steward-165-3-13: the file an `OSError` names is the answer, relative to the root where it can be and as given
    where it cannot; with no such file and none the scan finds, the answer names the initiative."""
    root = tmp_path / "root"
    initiative = root / "program" / "initiative-x"
    initiative.mkdir(parents=True)
    named = initiative / "notes.md"  # not in a `tickets` folder, so the scan would never find it
    named.write_text("readable\n", encoding="utf-8")
    outside = tmp_path / "elsewhere" / "x.md"

    assert _unreadable_ticket_file(root, initiative, PermissionError(13, "denied", str(named))) == (
        "program/initiative-x/notes.md"
    )
    assert _unreadable_ticket_file(root, initiative, PermissionError(13, "denied", str(outside))) == str(outside)
    assert _unreadable_ticket_file(root, initiative, UnicodeDecodeError("utf-8", b"\xff", 0, 1, "bad")) == (
        "a ticket file under program/initiative-x"
    )


def test_ticket_store_finding_a_project_that_names_no_initiative(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    finding = _ticket_store_finding(root=tmp_path, project="not-a-station")
    assert finding.ok is False
    assert finding.detail.startswith("active project 'not-a-station' names no initiative of the planning store")
    assert finding.remedy == "set BMAD_ACTIVE_PROJECT to pyforge-<station>, or pass --project pyforge-<station>"


def test_session_check_exits_as_today_on_a_tree_with_no_6x_manifest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Then (Story 165.3): `steward session check` exits as it does today on a v7 tree, which holds no 6.x manifest
    and no Tier-3 feed: every finding but the ticket store is stubbed passing, and the store reads."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    _steward_store(tmp_path)
    ok = SessionFinding(name="stub", ok=True, detail="stubbed")
    for probe in ("_pixi_guild_finding", "_bmad_method_finding", "_scribe_reachability_finding", "_git_hooks_finding"):
        monkeypatch.setattr(f"pyforge.steward.session.{probe}", lambda *_a, **_k: ok)
    monkeypatch.setattr("pyforge.steward.session._gh_auth_finding", lambda **_k: ok)
    monkeypatch.setattr("pyforge.steward.session._seed_kit_findings", lambda _root: (ok, ok))

    rc = main(["session", "check", "--repo", str(tmp_path), "--project", "pyforge-steward", "--json"])

    assert rc == EXIT_OK
    store = next(f for f in json.loads(capsys.readouterr().out)["findings"] if f["name"] == "ticket-store")
    assert store["ok"] is True
    assert not any(p.name == "manifest.yaml" for p in tmp_path.rglob("*"))


# --------------------------------------------------------------------------
# Finding (7): scribe recall reachability -- report-only, never gates the exit code
# --------------------------------------------------------------------------


def test_scribe_reachability_finding_always_ok_on_path(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: "/usr/bin/scribe")
    finding = _scribe_reachability_finding(tmp_path)
    assert finding.ok is True


def test_scribe_reachability_finding_always_ok_via_guild_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    (tmp_path / ".pixi" / "envs" / "pyforge-guild").mkdir(parents=True)
    finding = _scribe_reachability_finding(tmp_path)
    assert finding.ok is True


def test_scribe_reachability_finding_always_ok_even_when_unreachable(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """AC8: this finding NEVER flips the exit code -- ``ok`` stays True in every branch."""
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    finding = _scribe_reachability_finding(tmp_path)
    assert finding.ok is True
    assert finding.remedy is not None


# --------------------------------------------------------------------------
# Composition + report formatting
# --------------------------------------------------------------------------


def test_gather_session_findings_returns_all_eight_in_order_with_git_hooks_last(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check",
        lambda _root: (_ for _ in ()).throw(OSError("no seed check")),
    )
    monkeypatch.setattr(
        "pyforge.steward.upgrade._run_bmad_drift_task",
        lambda repo, runner=None: types.SimpleNamespace(ok=True, detail="ok"),
    )
    findings = gather_session_findings(root=tmp_path)
    assert [f.name for f in findings] == [
        "pixi-guild",
        "bmad-method",
        "token-kit",
        "gh-auth",
        "codegraph-index",
        "ticket-store",
        "scribe-recall",
        "git-hooks",
    ]


# --------------------------------------------------------------------------
# Story 155.3 (STEWRD-CAP-154, amended 2026-11-29): the session check reports the git hooks. A cloud
# session's fresh clone had none, so it never ran the commit-msg attribution refusal or the pre-push preflight, and
# nothing said so. The finding is machine._probe_git_hooks, the same probe as `steward init`'s row `git-hooks`.
# --------------------------------------------------------------------------


def _git_checkout(root: Path, hooks: Sequence[str]) -> Path:
    subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
    hooks_dir = root / ".git" / "hooks"
    for sample in hooks_dir.glob("*.sample"):
        sample.unlink()
    for kind in hooks:
        (hooks_dir / kind).write_text("#!/bin/sh\n", encoding="utf-8")
    return root


def test_git_hooks_finding_is_not_ok_on_a_checkout_without_the_hooks(tmp_path: Path) -> None:
    from pyforge.steward.session import _git_hooks_finding

    finding = _git_hooks_finding(_git_checkout(tmp_path / "repo", ["pre-commit"]))

    assert finding.name == "git-hooks"
    assert finding.ok is False
    assert "commit-msg" in finding.detail and "pre-push" in finding.detail
    assert finding.remedy == "pixi run -e pyforge-guild pyforge steward setup --env pyforge-guild"


def test_git_hooks_finding_is_ok_with_all_three_hooks(tmp_path: Path) -> None:
    from pyforge.steward.session import _git_hooks_finding

    finding = _git_hooks_finding(_git_checkout(tmp_path / "repo", ["pre-commit", "commit-msg", "pre-push"]))

    assert finding.ok is True, finding.detail
    assert finding.remedy is None


def test_git_hooks_finding_is_the_readiness_rows_own_probe(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """STEWRD-CAP-183: a check another verb makes is composed, never written twice."""
    from pyforge.steward import machine
    from pyforge.steward.session import _git_hooks_finding

    seen: list[object] = []
    real = machine._probe_git_hooks

    def spy(run: object, probe: dict[str, object]) -> object:
        seen.append(probe)
        return real(run, probe)  # type: ignore[arg-type]

    monkeypatch.setattr(machine, "_probe_git_hooks", spy)

    _git_hooks_finding(_git_checkout(tmp_path / "repo", []))

    assert seen == [{"kind": "git-hooks", "types": ["pre-commit", "commit-msg", "pre-push"]}]


def test_format_session_report_text_includes_remedy_for_failures() -> None:
    findings = (
        SessionFinding(name="a", ok=True, detail="fine"),
        SessionFinding(name="b", ok=False, detail="broken", remedy="fix it"),
    )
    text = format_session_report(findings, as_json=False)
    assert "steward session check: FAIL" in text
    assert "FAIL b: broken" in text
    assert "remedy: fix it" in text


def test_format_session_report_text_all_ok() -> None:
    findings = (SessionFinding(name="a", ok=True, detail="fine"),)
    text = format_session_report(findings, as_json=False)
    assert "steward session check: PASS" in text


def test_format_session_report_json_shape() -> None:
    findings = (
        SessionFinding(name="a", ok=True, detail="fine"),
        SessionFinding(name="b", ok=False, detail="broken", remedy="fix it"),
    )
    payload = json.loads(format_session_report(findings, as_json=True))
    assert payload["ok"] is False
    assert len(payload["findings"]) == 2
    assert payload["findings"][1] == {"name": "b", "ok": False, "detail": "broken", "remedy": "fix it"}


# --------------------------------------------------------------------------
# SessionDuty + CLI exit codes
# --------------------------------------------------------------------------


def test_session_duty_rejects_missing_verb() -> None:
    import argparse

    duty = SessionDuty()
    result = duty.run(argparse.Namespace(session_verb=None))
    assert result.ok is False
    assert "check" in result.summary


def test_session_duty_check_all_ok(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    import argparse

    monkeypatch.setattr(
        "pyforge.steward.session.gather_session_findings",
        lambda *, root, project=None: (SessionFinding(name="a", ok=True, detail="fine"),),
    )
    duty = SessionDuty()
    ns = argparse.Namespace(session_verb="check", repo=str(tmp_path), project=None, json=False)
    result = duty.run(ns)
    assert result.ok is True
    assert result.details["findings"] == [{"name": "a", "ok": True, "detail": "fine", "remedy": None}]


def test_session_duty_check_reports_not_ok(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    import argparse

    monkeypatch.setattr(
        "pyforge.steward.session.gather_session_findings",
        lambda *, root, project=None: (SessionFinding(name="a", ok=False, detail="broken", remedy="fix"),),
    )
    duty = SessionDuty()
    ns = argparse.Namespace(session_verb="check", repo=str(tmp_path), project=None, json=True)
    result = duty.run(ns)
    assert result.ok is False
    payload = json.loads(result.summary)
    assert payload["ok"] is False


def test_cli_session_check_exit_ok(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(repo_root)
    monkeypatch.setattr(
        "pyforge.steward.session.gather_session_findings",
        lambda *, root, project=None: (SessionFinding(name="a", ok=True, detail="fine"),),
    )
    assert main(["session", "check"]) == EXIT_OK
    out = capsys.readouterr().out
    assert "steward session check: PASS" in out


def test_cli_session_check_exit_failed(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(repo_root)
    monkeypatch.setattr(
        "pyforge.steward.session.gather_session_findings",
        lambda *, root, project=None: (SessionFinding(name="a", ok=False, detail="broken", remedy="fix"),),
    )
    assert main(["session", "check"]) == EXIT_FAILED
    err = capsys.readouterr().err
    assert "steward session check: FAIL" in err


def test_cli_session_check_accepts_project_and_json_flags(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(repo_root)
    seen: dict[str, object] = {}

    def fake_gather(*, root: Path, project: str | None = None) -> tuple[SessionFinding, ...]:
        seen["root"] = root
        seen["project"] = project
        return (SessionFinding(name="a", ok=True, detail="fine"),)

    monkeypatch.setattr("pyforge.steward.session.gather_session_findings", fake_gather)
    assert main(["session", "check", "--project", "pyforge-steward", "--json"]) == EXIT_OK
    assert seen["project"] == "pyforge-steward"
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert payload["ok"] is True


def test_cli_session_check_json_failure_report_goes_to_stderr(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Story 79.1: pins the stream marshal's dispatch preamble reads. A failed duty's
    report goes to stderr (``cli.py::main``), so a non-ok ``--json`` verdict is a JSON
    object on stderr with nothing on stdout."""
    monkeypatch.chdir(repo_root)
    monkeypatch.setattr(
        "pyforge.steward.session.gather_session_findings",
        lambda *, root, project=None: (SessionFinding(name="gh-auth", ok=False, detail="0 calls left", remedy="wait"),),
    )
    assert main(["session", "check", "--json"]) == EXIT_FAILED
    captured = capsys.readouterr()
    assert captured.out == ""
    payload = json.loads(captured.err)
    assert payload["ok"] is False
    assert [f["name"] for f in payload["findings"] if not f["ok"]] == ["gh-auth"]
