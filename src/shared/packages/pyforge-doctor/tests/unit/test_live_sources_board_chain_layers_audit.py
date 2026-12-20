"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_board_chain_layers_audit.py``.

``board.gather_chain_layers_audit`` (Story 17.3 / FR-150 residual + FR-152)
seeds layer computation from ``scripts/fleet_scan.py``. These tests copy that
script and ``docs/governance/guild-roster.json`` from this repository into a
fixture tree, load the checkout's own script, or scan this repository's
stages, so they run in the station's live-tree half. Covers presence /
absence reporting, per-project isolation, the checkout-script loader and the
git date index.

Doctor Story 83.10 (DOCTOR-CAP-22): the fixture trees are v7 program stores the testing kit
writes (``pyforge.testing_kit.ticket_store``, marshal Story 139.3), never a v6 ``planning-artifacts`` folder; a
station's stages are the ones its initiative holds (the initiative ticket and its memlog for the Spec, the companion
folders for the brief, the PRD and the architecture, the ticket tree for the epics), and a feeds edge is judged only
where both of its ends are files of their own (operator ruling 2026-12-07 (al)). Most fixture initiatives hold epics
but no entries, which the checkout's script counts without ``pyforge.marshal`` (the station's environment does not
install it); one holds entries and shows the count reaches marshal's source from the checkout, as the fix pass of the
same Story made it.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import board

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / "scripts" / "fleet_scan.py").is_file() and (
        root / "docs" / "governance" / "guild-roster.json"
    ).is_file(), "fleet_scan.py + guild-roster.json required"
    return root


def _install_generate(target: Path) -> None:
    root = _repo_root()
    (target / "scripts").mkdir(parents=True, exist_ok=True)
    (target / "docs" / "governance").mkdir(parents=True, exist_ok=True)
    (target / "docs" / "dreams").mkdir(parents=True, exist_ok=True)
    (target / "pixi.toml").write_text('[workspace]\nname = "fixture"\n', encoding="utf-8")
    shutil.copy(
        root / "scripts" / "fleet_scan.py",
        target / "scripts" / "fleet_scan.py",
    )
    shutil.copy(
        root / "docs" / "governance" / "guild-roster.json",
        target / "docs" / "governance" / "guild-roster.json",
    )


def _day(age: int) -> str:
    """The ISO date ``age`` days before today: the fixtures stay inside every shelf life whenever the test runs."""
    return (date.today() - timedelta(days=age)).isoformat()


def _doc(age: int | None, heading: str) -> str:
    """A Markdown document whose ``created:`` and ``updated:`` are ``age`` days ago, or an undated one."""
    if age is None:
        return f"# {heading}\n"
    return f"---\ncreated: {_day(age)}\nupdated: {_day(age)}\n---\n\n# {heading}\n"


def _initiative(
    project: str,
    *,
    spec: int | None = None,
    brief: int | None = None,
    prd: int | None = None,
    arch: int | None = None,
    epics: int | None = None,
    research: bool = False,
    prd_in_ticket: bool = False,
    stories: tuple[str, ...] = (),
    files: dict[str, str] | None = None,
) -> kit.Initiative:
    """A station's initiative as the conversion lays it out: the ticket and its memlog are the Spec stage, a companion
    folder each for the brief, the PRD and the architecture, one epic for the epics stage. A stage given as ``None``
    is absent, except the Spec, which is always there (undated when ``None``); an integer is the age in days of the
    stage's ``updated:``, and ``-1`` writes the stage undated. ``prd_in_ticket`` writes the PRD's requirement lines in
    the initiative ticket and no PRD folder, so the PRD is no file of its own. ``stories`` are the statuses of the
    epic's entries, one story each: an initiative with a ticket in it is counted through marshal's status table."""

    def dated(age: int | None) -> int | None:
        return None if age is None or age < 0 else age

    out: dict[str, str] = {}
    if brief is not None:
        out[f"brief-{project}-kit/brief-{project}-kit.md"] = _doc(dated(brief), "brief")
    if prd is not None and not prd_in_ticket:
        out[f"prd-{project}-kit/prd-{project}-kit.md"] = _doc(dated(prd), "prd")
    if arch is not None:
        out[f"architecture-{project}-kit/architecture-{project}-kit.md"] = _doc(dated(arch), "arch")
    if research:
        for discipline in ("domain", "market", "technical"):
            out[f"research/{discipline}-{project}.md"] = "x\n"
    out.update(files or {})
    epic_frontmatter = {} if dated(epics) is None else {"created": _day(epics), "updated": _day(epics)}
    ticket_frontmatter = {} if dated(spec) is None else {"created": _day(spec), "updated": _day(spec)}
    body = "## Requirements\n\n- DOCTOR-REQ-1 (FR-1): the PRD's one requirement\n" if prd_in_ticket else ""
    memlog = (
        "---\nupdated: 2026-08-01\n---\n"
        if dated(spec) is None
        else f"---\ncreated: {_day(spec)}\nupdated: {_day(spec)}\n---\n\n- (decision) the kit's contract entry\n"
    )
    entries = [kit.Entry(n, f"The kit's story {n}", plan=kit.Plan(status)) for n, status in enumerate(stories, start=1)]
    return kit.Initiative(
        name=project,
        epics=(
            (kit.Epic(id=1, title="The kit's epic", entries=entries, frontmatter=epic_frontmatter),)
            if epics is not None
            else ()
        ),
        frontmatter=ticket_frontmatter,
        body=body,
        memlog=memlog,
        files=out,
    )


def _write_dream(target: Path, project: str, *, age: int | None = None) -> None:
    ddir = target / "docs" / "dreams"
    ddir.mkdir(parents=True, exist_ok=True)
    dates = "" if age is None else f"created: {_day(age)}\nupdated: {_day(age)}\n"
    (ddir / f"{project}.md").write_text(
        f"---\nowner: {project.removeprefix('pyforge-')}\nstatus: realized\ntitle: T\n{dates}---\nbody\n",
        encoding="utf-8",
    )


def _build(target: Path, *initiatives: kit.Initiative, dream_age: int | None = None) -> None:
    """The program store of ``initiatives`` under ``target`` and a Dream for each."""
    kit.build_store(target, initiatives)
    for initiative in initiatives:
        _write_dream(target, initiative.name, age=dream_age)


def test_reports_present_and_missing_layers(tmp_path: Path) -> None:
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-marshal", brief=-1))
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-marshal")
    layer_summary = [f for f in findings if f.check == "chain-layers-audit"]
    assert len(layer_summary) == 1
    f = layer_summary[0]
    assert f.source is Source.CHAIN_LAYERS_AUDIT
    assert f.status is DoctorStatus.WARN  # many layers still missing
    assert "dream" in f.evidence["present"]
    assert "spec" in f.evidence["present"]
    assert "brief" in f.evidence["present"]
    assert "prd" in f.evidence["missing"]
    assert "arch" in f.evidence["missing"]
    assert "epics" in f.evidence["missing"]
    assert "chainAudit" in f.evidence
    assert f.evidence["chainAudit"]["verdict"] == "fail"
    # CAP-3 checkpoints emitted (Story 21.1).
    checks = {f.check for f in findings}
    assert "chain-audit-checkpoint-layers" in checks
    assert "chain-audit-verdict" in checks
    layers_cp = next(f for f in findings if f.check == "chain-audit-checkpoint-layers")
    assert layers_cp.status is DoctorStatus.FAIL


def test_full_applicable_layers_reports_ok(tmp_path: Path) -> None:
    """When every non-na layer is present, status is OK."""
    _install_generate(tmp_path)
    project = "pyforge-marshal"
    _build(
        tmp_path,
        _initiative(
            project,
            brief=-1,
            prd=-1,
            arch=-1,
            epics=-1,
            research=True,
            files={
                "implementation-readiness-report-kit/implementation-readiness-report-kit.md": "# gate\n",
                "retros/retro-pyforge-marshal.md": "# retro\n",
            },
        ),
    )
    (tmp_path / "presentations" / project / "project").mkdir(parents=True, exist_ok=True)
    (tmp_path / "presentations" / project / "project" / "x.html").write_text("<html></html>\n", encoding="utf-8")
    (tmp_path / "AGENTS.md").write_text("# ctx\n", encoding="utf-8")
    pkg = tmp_path / "src" / "shared" / "packages" / project
    (pkg / "tests").mkdir(parents=True, exist_ok=True)
    (pkg / "pyproject.toml").write_text("[project]\nname='x'\n", encoding="utf-8")
    (pkg / "tests" / "test_x.py").write_text("def test_x():\n    assert True\n", encoding="utf-8")
    (tmp_path / "pixi.toml").write_text(f'[tasks]\n"{project}-test" = "true"\n', encoding="utf-8")

    findings = board.gather_chain_layers_audit(tmp_path, project)
    layer_summary = [f for f in findings if f.check == "chain-layers-audit"]
    assert len(layer_summary) == 1
    ev = layer_summary[0].evidence
    for layer in ("dream", "spec", "brief", "prd", "arch", "epics", "context"):
        assert layer in ev["present"], layer
    assert "prd" not in ev["missing"]
    assert "context" not in ev.get("missing", []), (
        "'context' resolves to the AGENTS.md fixture written above (Story 30.2, "
        "2026-09-06 -- the project-context surface moved from a per-station "
        "rulebook to this shared file); pin this so a future regression in "
        "_stage_globs()'s 'context' glob reds here, not silently."
    )
    verdict = next(f for f in findings if f.check == "chain-audit-verdict")
    assert "layers" in verdict.evidence["checkpoints"]
    assert "orphans" in verdict.evidence["checkpoints"]
    assert "context" not in verdict.evidence["checkpoints"]["layers"].get("gaps", [])


def test_an_initiative_with_tickets_is_counted_though_the_stations_environment_installs_no_pyforge_marshal(
    tmp_path: Path,
) -> None:
    """The checkout's script counts a ticket's status through ``pyforge.marshal`` from the checkout's own source, which
    it puts on ``sys.path`` while it loads; the loader restores ``sys.path`` after the load, and the count runs later.
    The audit reads the initiative's tickets (``-e pyforge-doctor`` installs no ``pyforge-marshal``) and never degrades
    to ``ModuleNotFoundError: No module named 'pyforge.marshal'`` (Doctor Story 83.10, the fix pass)."""
    _install_generate(tmp_path)
    kit.install_tickets_script(tmp_path, _repo_root())
    _build(tmp_path, _initiative("pyforge-marshal", brief=-1, epics=-1, stories=("done", "built", "in-progress")))
    path_before = list(sys.path)
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-marshal")
    assert [f.check for f in findings if f.check.endswith("unevaluable")] == []
    assert [f.message for f in findings if "ModuleNotFoundError" in f.message] == []
    summary = [f for f in findings if f.check == "chain-layers-audit"]
    assert len(summary) == 1 and "chainAudit" in summary[0].evidence
    assert sys.path == path_before, "the audit leaves Doctor's import path as it found it"


def test_isolation_does_not_credit_sibling_project_artifacts(
    tmp_path: Path,
) -> None:
    _install_generate(tmp_path)
    # Sibling has a full brief/prd -- must NOT appear in marshal's report.
    _build(
        tmp_path,
        _initiative("pyforge-marshal"),
        _initiative("pyforge-doctor", brief=-1, prd=-1, arch=-1, epics=-1),
    )
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-marshal")
    ev = next(f for f in findings if f.check == "chain-layers-audit").evidence
    assert "brief" in ev["missing"]
    assert "prd" in ev["missing"]
    # Files listed must stay under marshal (or shared dreams/presentations).
    for paths in ev["files"].values():
        for rel in paths:
            assert "pyforge-doctor" not in rel, rel


def test_unknown_project_is_unevaluable(tmp_path: Path) -> None:
    _install_generate(tmp_path)
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-no-such-station")
    assert findings[0].check == "chain-layers-audit-unevaluable"


def test_a_station_whose_initiative_folder_is_absent_is_unevaluable(tmp_path: Path) -> None:
    """Doctor Story 83.10: the audit asks the store adapter for the station's initiative. A store that holds no
    folder for it is one unevaluable WARN naming the folder, never a run of the scan over nothing."""
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-marshal", brief=-1))
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-doctor")
    assert [f.check for f in findings] == ["chain-layers-audit-unevaluable"]
    assert findings[0].status is DoctorStatus.WARN
    assert "initiative-pyforge-doctor" in findings[0].evidence["detail"]


# --- the stages the ticket tree holds, and the feeds edges judged on them (doctor Story 83.10) --------------------
#
# Every stage below carries its own `updated:` a number of days before today. `_FEEDS_GRACE_DAYS` is 2: an upstream
# stage dated more than two days after its downstream stage is that edge's finding.


def _audit(target: Path, project: str = "pyforge-doctor") -> dict[str, dict]:
    return {f.check: f.to_json_dict() for f in board.gather_chain_layers_audit(target, project)}


def _feeds(staleness: dict) -> list[tuple[str, str]]:
    return [(s["stage"], s["than"]) for s in staleness["evidence"]["staleBy"] if s["kind"] == "feeds"]


def test_a_feeds_edge_whose_two_ends_are_separate_files_more_than_two_days_apart_is_its_finding(
    tmp_path: Path,
) -> None:
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-doctor", spec=9, brief=1, prd=6, arch=5, epics=4), dream_age=10)
    staleness = _audit(tmp_path)["chain-audit-checkpoint-staleness"]
    assert staleness["status"] == "fail"
    assert _feeds(staleness) == [("brief", "prd")]
    assert ("brief", "prd") in {(e["stage"], e["than"]) for e in staleness["evidence"]["judgedEdges"]}
    assert staleness["evidence"]["retiredEdges"] == []


def test_the_same_pair_inside_the_grace_window_passes(tmp_path: Path) -> None:
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-doctor", spec=9, brief=4, prd=6, arch=5, epics=4), dream_age=10)
    staleness = _audit(tmp_path)["chain-audit-checkpoint-staleness"]
    assert staleness["status"] == "ok", staleness["evidence"]["staleBy"]
    assert _feeds(staleness) == []


def test_an_edge_one_of_whose_ends_is_no_file_of_its_own_is_not_judged_and_is_named_retired(tmp_path: Path) -> None:
    """The initiative ticket holds the PRD's requirement lines and no PRD folder exists: the reader reports the PRD
    as held by the Spec stage. The brief is dated eight days after the ticket, so `brief→prd` would fire if the PRD's
    borrowed date were judged; it is not, and each edge with the PRD at one end is named retired."""
    _install_generate(tmp_path)
    _build(
        tmp_path,
        _initiative("pyforge-doctor", spec=10, brief=2, prd=10, prd_in_ticket=True, arch=1, epics=0),
        dream_age=11,
    )
    staleness = _audit(tmp_path)["chain-audit-checkpoint-staleness"]
    assert staleness["status"] == "ok", staleness["evidence"]["staleBy"]
    retired = {(e["stage"], e["than"]): e for e in staleness["evidence"]["retiredEdges"]}
    assert set(retired) == {("brief", "prd"), ("prd", "arch"), ("spec", "prd")}
    assert {(e["end"], e["heldBy"]) for e in retired.values()} == {("prd", "spec")}
    judged = {(e["stage"], e["than"]) for e in staleness["evidence"]["judgedEdges"]}
    assert ("arch", "epics") in judged
    assert not judged & set(retired)


def test_an_initiative_with_no_architecture_folder_is_the_layer_gap(tmp_path: Path) -> None:
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-doctor", spec=9, brief=8, prd=7, epics=5), dream_age=10)
    audit = _audit(tmp_path)
    layers = audit["chain-audit-checkpoint-layers"]
    assert layers["status"] == "fail"
    assert "arch" in layers["evidence"]["gaps"]
    assert "arch" in audit["chain-layers-audit"]["evidence"]["missing"]


def test_the_same_initiative_with_its_architecture_folder_has_no_arch_gap(tmp_path: Path) -> None:
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-doctor", spec=9, brief=8, prd=7, arch=6, epics=5), dream_age=10)
    audit = _audit(tmp_path)
    assert "arch" not in audit["chain-audit-checkpoint-layers"]["evidence"]["gaps"]
    assert "arch" in audit["chain-layers-audit"]["evidence"]["present"]


def _load_sweep():
    spec = importlib.util.spec_from_file_location(
        "_doctor_test_chain_currency_sweep", _repo_root() / "scripts" / "chain_currency_sweep_check.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _sweep(target: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[int, dict]:
    module = _load_sweep()
    monkeypatch.setattr(module, "REPO_ROOT", target)
    monkeypatch.setattr(sys, "argv", ["chain_currency_sweep_check.py", "--project", "pyforge-doctor", "--json"])
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = module.main()
    return code, json.loads(out.getvalue())


def test_the_sweep_exits_1_on_the_stale_fixture_naming_the_runbook_and_0_on_the_current_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stale, current = tmp_path / "stale", tmp_path / "current"
    for target, brief in ((stale, 1), (current, 4)):
        target.mkdir()
        _install_generate(target)
        _build(target, _initiative("pyforge-doctor", spec=9, brief=brief, prd=6, arch=5, epics=4), dream_age=10)

    code, payload = _sweep(stale, monkeypatch)
    assert code == 1, payload
    assert [(f["project"], f["check"]) for f in payload["findings"]] == [
        ("pyforge-doctor", "chain-audit-checkpoint-staleness")
    ]
    assert payload["runbook"].endswith("CHAIN-CURRENCY-RUNBOOK.md")
    assert (_repo_root() / payload["runbook"]).is_file()

    code, payload = _sweep(current, monkeypatch)
    assert code == 0, payload
    assert payload["findings"] == [] and payload["errors"] == []


def test_the_sweep_names_a_retired_edge(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _install_generate(tmp_path)
    _build(
        tmp_path,
        _initiative("pyforge-doctor", spec=10, brief=2, prd=10, prd_in_ticket=True, arch=1, epics=0),
        dream_age=11,
    )
    code, payload = _sweep(tmp_path, monkeypatch)
    assert code == 0, payload
    assert {(r["project"], r["stage"], r["than"]) for r in payload["retired"]} == {
        ("pyforge-doctor", "brief", "prd"),
        ("pyforge-doctor", "prd", "arch"),
        ("pyforge-doctor", "spec", "prd"),
    }


# --- several projects over one fleet scan (doctor Story 69.1) ---------------------------
#
# The chain-currency sweep audits eight stations. Each one-project audit loaded
# scripts/fleet_scan.py and ran scan_fleet() again, git blames included, though the fleet
# table depends only on the target. The batch form loads and scans once.


def test_batch_audit_equals_each_project_alone_and_scans_the_fleet_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _install_generate(tmp_path)
    _build(
        tmp_path,
        _initiative("pyforge-marshal", brief=-1),
        _initiative("pyforge-doctor", brief=-1, prd=-1, arch=-1, epics=-1),
    )
    projects = ("pyforge-marshal", "pyforge-doctor", "pyforge-no-such-station")
    alone = {p: [f.to_json_dict() for f in board.gather_chain_layers_audit(tmp_path, p)] for p in projects}

    loads: list[Path] = []
    scans: list[tuple] = []
    real_load = board._load_dashboard_generate

    def counting_load(target: Path):
        gen = real_load(target)
        loads.append(target)
        real_scan = gen.scan_fleet

        def counting_scan(*args, **kwargs):
            scans.append(args)
            return real_scan(*args, **kwargs)

        gen.scan_fleet = counting_scan
        return gen

    monkeypatch.setattr(board, "_load_dashboard_generate", counting_load)
    batch = board.gather_chain_layers_audits(tmp_path, projects)

    assert list(batch) == list(projects)
    assert {p: [f.to_json_dict() for f in fs] for p, fs in batch.items()} == alone
    # marshal's missing layers fail a checkpoint, so the equality covers a FAIL path too.
    assert any(f["status"] == "fail" for f in alone["pyforge-marshal"])
    assert len(loads) == 1, "scripts/fleet_scan.py loaded once per project, not once per batch"
    assert len(scans) == 1, "scan_fleet ran once per project, not once per batch"


# --- the audit executes Doctor's own checkout's script, never the judged tree's -------
#
# `target` is the tree being JUDGED, so its `scripts/fleet_scan.py` is data. Resolving the
# loader's file from `target` ran any caller-supplied tree's Python with Doctor's privileges
# (DW-FU-6-5-9, Story 40.1). Each test below plants a script in `target` that writes a probe
# file when executed; the probe lives OUTSIDE `target` so the audit's own reads cannot touch it.


def _plant_probe_script(target: Path, probe: Path, *, then_raise: bool = False) -> None:
    body = f"from pathlib import Path\nPath({str(probe)!r}).write_text('executed')\n"
    if then_raise:
        # The sensitivity twin runs the planted script; raising afterwards makes the
        # loader drop the half-built module instead of leaving a probe in sys.modules.
        body += "raise RuntimeError('probe ran')\n"
    (target / "scripts" / "fleet_scan.py").write_text(body, encoding="utf-8")


def test_the_judged_trees_fleet_scan_is_data_never_executed(tmp_path: Path) -> None:
    target = tmp_path / "target"
    target.mkdir()
    probe = tmp_path / "probe.txt"
    _install_generate(target)
    _build(target, _initiative("pyforge-marshal", brief=-1))
    _plant_probe_script(target, probe)

    findings = board.gather_chain_layers_audit(target, "pyforge-marshal")

    assert not probe.exists(), "the judged tree's scripts/fleet_scan.py was executed"
    # The layers still come from `target`'s own files: the checkout's code, the target's data.
    summary = next(f for f in findings if f.check == "chain-layers-audit")
    assert {"dream", "spec", "brief"} <= set(summary.evidence["present"])
    assert "prd" in summary.evidence["missing"]


def test_the_probe_runs_when_the_loader_resolves_from_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Sensitivity twin (mutation): re-point the locator at `target` -- the pre-fix
    behaviour -- and the same planted script runs, so the test above can fail."""
    target = tmp_path / "target"
    target.mkdir()
    probe = tmp_path / "probe.txt"
    _install_generate(target)
    _plant_probe_script(target, probe, then_raise=True)
    monkeypatch.setattr(board, "locate_checkout_script", lambda name: target / "scripts" / name)

    board.gather_chain_layers_audit(target, "pyforge-marshal")

    assert probe.read_text(encoding="utf-8") == "executed"


def test_the_loader_points_every_data_path_at_the_target_not_the_checkout(tmp_path: Path) -> None:
    """`fleet_scan.py` fixes `ARCHIVE_DREAMS_DIR` (like `DREAMS_DIR`) at import from the
    checkout's own root; left alone, auditing another tree reads the checkout's archived Dreams."""
    target = tmp_path / "target"
    target.mkdir()
    checkout = _repo_root()

    gen = board._load_dashboard_generate(target)

    root = target.resolve()
    assert gen.REPO_ROOT == root
    assert gen.DREAMS_DIR == root / "docs" / "dreams"
    assert gen.ARCHIVE_DREAMS_DIR == root / "archive" / "docs" / "dreams"
    assert gen.ARCHIVE_DREAMS_DIR.is_relative_to(root)
    assert not gen.ARCHIVE_DREAMS_DIR.is_relative_to(checkout)


def test_no_checkout_script_is_unevaluable_and_never_falls_back_to_target(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    target = tmp_path / "target"
    target.mkdir()
    _install_generate(target)  # `target` carries its own, perfectly loadable fleet_scan.py
    _build(target, _initiative("pyforge-marshal"))

    def _no_checkout(name: str) -> Path:
        raise FileNotFoundError(f"scripts/{name} not found above /nowhere")

    monkeypatch.setattr(board, "locate_checkout_script", _no_checkout)

    findings = board.gather_chain_layers_audit(target, "pyforge-marshal")

    assert len(findings) == 1
    assert findings[0].check == "chain-layers-audit-unevaluable"
    assert findings[0].status is DoctorStatus.WARN
    assert "scripts/fleet_scan.py not found" in findings[0].evidence["detail"]


def test_cap3_checkpoint_findings_use_pass_fail(tmp_path: Path) -> None:
    """Story 21.1: each CAP-3 checkpoint is OK or FAIL, not warn-only."""
    _install_generate(tmp_path)
    _build(tmp_path, _initiative("pyforge-marshal", brief=-1))
    findings = board.gather_chain_layers_audit(tmp_path, "pyforge-marshal")
    checkpoint_checks = {
        "chain-audit-checkpoint-layers",
        "chain-audit-checkpoint-coherence",
        "chain-audit-checkpoint-staleness",
        "chain-audit-checkpoint-orphans",
        "chain-audit-verdict",
    }
    got = {f.check: f.status for f in findings if f.check in checkpoint_checks}
    assert set(got) == checkpoint_checks
    for status in got.values():
        assert status in (DoctorStatus.OK, DoctorStatus.FAIL)


# --- the git date index must cover every stage glob (found live 2026-09-20) -------
#
# scan_fleet reads a stage as REACHED only when _artifact_dates() dates one of the
# files _resolve() found, and _artifact_dates() dates a path from the filename, its
# frontmatter, or the one `git log -- *_GIT_SCOPES` pass. Story 30.2 (2026-09-06)
# repointed the `context` stage at the root AGENTS.md -- no path date, no frontmatter,
# and outside every scope -- so every station but atlas carried a phantom `context`
# gap and the CAP-3 layers checkpoint read `fail` beside "15/15 layers present". The
# fixture tests above cannot see it: a tmp_path is not a git repo and its files carry
# no dates, so nothing is reached, `required` collapses to ["dream"], and "context not
# in gaps" holds vacuously. These two pin the invariant structurally and live.


def _live_scan():
    return board._load_dashboard_generate(_repo_root())


def _glob_root(pattern: str) -> str:
    """The literal prefix of a glob, up to its first wildcard segment."""
    parts: list[str] = []
    for seg in pattern.split("/"):
        if any(ch in seg for ch in "*?["):
            break
        parts.append(seg)
    return "/".join(parts)


def test_every_stage_glob_is_inside_the_git_date_index() -> None:
    gen = _live_scan()
    scopes = tuple(gen._GIT_SCOPES)
    outside: list[str] = []
    for slug, project, *_rest in gen._fleet_chains():
        for stage, patterns in gen._stage_globs(slug, project, slug == project).items():
            for pat in patterns:
                root = _glob_root(pat)
                if not any(root == s or root.startswith(s + "/") for s in scopes):
                    outside.append(f"{slug}/{stage}: {pat}")
    assert not outside, (
        "stage globs outside _GIT_SCOPES -- _artifact_dates() cannot date what it "
        "finds there, so scan_fleet reads the stage as never reached:\n  " + "\n  ".join(sorted(set(outside))[:20])
    )


def test_root_agents_md_is_dated_by_the_git_index() -> None:
    gen = _live_scan()
    assert (_repo_root() / ".git").exists(), "not a git checkout"
    created, updated = gen._artifact_dates("AGENTS.md")
    assert created and updated, (
        "AGENTS.md is the `context` stage for every station (Story 30.2) and must "
        f"date from the git index; got created={created!r} updated={updated!r}"
    )
