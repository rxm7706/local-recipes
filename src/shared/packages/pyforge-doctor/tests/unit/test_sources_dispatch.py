"""Unit tests for ``pyforge.doctor.sources.__main__`` (Story 6.9) -- the
target-less ``python -m pyforge.doctor.sources <name> [--json]
[--groundtruth]`` dispatcher every re-pointed pixi task invokes.

Covers the spec's I/O & Edge-Case Matrix: dispatch-by-name (all registered
entries, parametrized -- "one test per dispatch entry"), the unknown-source
usage error, the ``--groundtruth`` scoping error, JSON output shape, and
``verdict.exit_code_for`` exit-code mapping.

Story 11.1 (Epic 11/CAP-1) added ``due-for-verification`` -- the first
genuinely NEW (non-ported) ``DISPATCH`` member, alongside the ten Story 6.9
originally dispatched (the retiring ``scripts/*_check.py`` origins). Story
10.1 (Epic 10/CAP-1) added ``bmad-method-version-drift``, another genuinely
NEW member. The member COUNT is deliberately not in a test's name, per
``test_models.py``'s own documented lesson: a number there goes stale the
next time a story appends an entry.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Finding, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import (
    bmad_config,
    bmad_method,
    board,
    burn_down_audit,
    capability_effect,
    capability_ledger,
    chain,
    ci_pause_drift,
    deck_currency,
    deps,
    docs_currency,
    docs_map_hygiene,
    docs_shelf,
    factory,
    frontmatter_duplicate_keys,
    frozen_path,
    general_docs_consistency,
    home_path_citations,
    hunk_survival,
    hygiene,
    id_mint_collision,
    ledger,
    live_proof_surfaces,
    marshal,
    one_chain,
    pages_liveness,
    platform_policy,
    policy_enforcers,
    sibling_dreams,
    spec_lint,
    status_body_consistency,
    ticket_trace,
    writer_lock,
)

# --- DISPATCH: name -> the exact function the Code Map names ----------------

_EXPECTED_DISPATCH = {
    "ledger-regression": ledger.gather,
    "ledger-direction": ledger.gather_direction,
    "story-status": marshal.gather_story_status,
    "chain-completeness": board.gather_chain_completeness,
    "dashboard-drift": board.gather_dashboard_drift,
    "check-layout": board.gather_check_layout,
    "dream-chain": chain.gather_dream_chain,
    "spec-surface": chain.gather_spec_surface,
    "deferred-work": chain.gather_deferred_work,
    "forward-dependency": deps.gather_forward_dependency,
    "bmad-drift": factory.gather,
    "due-for-verification": chain.gather_due_for_verification,
    "bmad-method-version-drift": bmad_method.gather,
    "sibling-dreams-drift": sibling_dreams.gather,
    "ci-pause-drift": ci_pause_drift.gather,
    # Story 48.2 (CAP-91) -- the Pages root against its published inputs.
    "pages-liveness": pages_liveness.gather,
    # Story 74.1 (CAP-101) -- herald's outputs judged by the checkout's deck_currency.py.
    "deck-currency": deck_currency.gather,
    "platform-policy-suite": platform_policy.gather,
    "bmad-render-config-ambiguity": bmad_config.gather,
    "frozen-path-changed": frozen_path.gather,
    "capability-effect": capability_effect.gather,
    "status-body-consistency": status_body_consistency.gather,
    "general-docs-consistency": general_docs_consistency.gather,
    "capability-ledger": capability_ledger.gather,
    # Doctor Epic 25 -- both in detectors-ci from day one.
    "chain-sprawl": one_chain.gather_chain_sprawl,
    "fr-without-cap": one_chain.gather_fr_without_cap,
    # Story 36.1 (CHNSTN-CAP-11).
    "fold-complete": one_chain.gather_fold_complete,
    # Story 30.1 (DOCTOR-CAP-83): docs/MAP.md hygiene.
    "docs-map-hygiene": docs_map_hygiene.gather,
    # Story 30.2 (DOCTOR-CAP-84): docs/map.yaml vs its render,
    # authored-page staleness, skill-dir hygiene.
    "docs-currency": docs_currency.gather,
    # Story 23.7 (Epic 23/DOCTOR-CAP-54) -- leftover-shelf
    # occupancy vs the docs/MAP.md allow-list.
    "docs-shelf-occupancy": docs_shelf.gather,
    # Story 26.1 (DOCTOR-CAP-77) -- a touched surface
    # catalogued in live-proof-surfaces.md gets an advisory finding naming it.
    "live-proof-surface": live_proof_surfaces.gather,
    # Story 38.3 (DOCTOR-CAP-42 / DOCTOR-CAP-43; DW-OPS-2026-10-01-1) --
    # the fleet hygiene sweep, registered since Story 9.2, dispatched here.
    "bmad-output-hygiene": hygiene.gather,
    # Story 41.1 (DOCTOR-CAP-43; DW-FU-21-6-2) -- Dream-tier
    # hygiene, until now reachable only as `dream-chain --dreams`, which is
    # why `scripts/detectors.py` (which threads DISPATCH names, not flags)
    # could never run it.
    "dreams-hygiene": chain.gather_dreams_hygiene,
    # Story 42.1 -- duplicate frontmatter keys in tracked story specs.
    "frontmatter-duplicate-keys": frontmatter_duplicate_keys.gather,
    # Story 56.5 (DOCTOR-CAP-100) -- a chain path changed off the writer.
    "writer-lock": writer_lock.gather,
    # Story 77.2 (DOCTOR-CAP-102) -- a resolved row's fix survives the branch.
    "hunk-survival": hunk_survival.gather,
    # Story 78.3 (DOCTOR-CAP-103) -- a burn-down story reads done only with its audit written.
    "burn-down-audit": burn_down_audit.gather,
    # Story 83.11 (DOCTOR-CAP-105, DOCTOR-CAP-106) -- v7's ticket trace and linter, advisory.
    "ticket-trace": ticket_trace.gather,
    "spec-lint": spec_lint.gather,
    # Story 86.2 (DOCTOR-CAP-111) -- no tracked document cites a home-directory or private-memory file.
    "home-path-citations": home_path_citations.gather,
    # Story 86.1 (DOCTOR-CAP-110) -- an id this branch adds that another branch holds with different text.
    "id-mint-collision": id_mint_collision.gather,
    # Story 86.3 (DOCTOR-CAP-112) -- each AGENTS.md Policy bullet names its enforcer.
    "policy-enforcers": policy_enforcers.gather,
}


def test_dispatch_covers_exactly_the_registered_sources():
    assert set(dispatch.DISPATCH) == set(_EXPECTED_DISPATCH)


@pytest.mark.parametrize("name", sorted(_EXPECTED_DISPATCH))
def test_dispatch_entry_resolves_to_the_documented_function(name: str):
    assert dispatch.DISPATCH[name] is _EXPECTED_DISPATCH[name]


_STUB_OK = (
    Finding(
        source=Source.LEDGER_REGRESSION,
        check="stub-ok",
        status=DoctorStatus.OK,
        message="stub clean",
        evidence={},
    ),
)
_STUB_FAIL = (
    Finding(
        source=Source.LEDGER_REGRESSION,
        check="stub-fail",
        status=DoctorStatus.FAIL,
        message="stub broken",
        evidence={},
    ),
)


@pytest.mark.parametrize("name", sorted(_EXPECTED_DISPATCH))
def test_main_calls_through_the_dispatch_entry_by_name(
    name: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    """A stub swapped into ``DISPATCH[name]`` proves ``main`` actually
    invokes the mapped callable for THIS name, not merely that the dict
    entry exists (the previous two tests already cover that)."""
    calls: list[Path] = []

    def _stub(target: Path) -> tuple[Finding, ...]:
        calls.append(target)
        return _STUB_OK

    monkeypatch.setitem(dispatch.DISPATCH, name, _stub)

    exit_code = dispatch.main([name])

    assert calls == [Path(".")]
    assert exit_code == 0
    out = capsys.readouterr().out
    assert "stub clean" in out


# --- unknown source name -------------------------------------------------------


def test_unknown_source_name_is_a_usage_error_naming_valid_choices(
    capsys: pytest.CaptureFixture[str],
):
    with pytest.raises(SystemExit) as exc:
        dispatch.main(["bogus-name"])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "bogus-name" in err
    # argparse's own "invalid choice" message names the valid choices.
    assert "bmad-drift" in err


# --- --groundtruth scoping -----------------------------------------------------


def test_groundtruth_on_bmad_drift_prints_the_ground_truth_dict(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    stub_gt = {
        "skill_version": "8.81.0",
        "schema_version": 29,
        "mcp_tools": 46,
        "atlas_phases": 22,
        "gotcha_max": 107,
        "pixi_envs": 20,
    }
    monkeypatch.setattr(factory, "ground_truth", lambda target: stub_gt)

    exit_code = dispatch.main(["bmad-drift", "--groundtruth"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert json.loads(out) == stub_gt


def test_groundtruth_on_a_non_bmad_drift_source_is_a_usage_error(
    capsys: pytest.CaptureFixture[str],
):
    with pytest.raises(SystemExit) as exc:
        dispatch.main(["ledger-regression", "--groundtruth"])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "--groundtruth" in err
    assert "bmad-drift" in err


# --- --dreams hygiene mode (Story 17.2 / FR-147) --------------------------------


def test_dreams_flag_on_dream_chain_invokes_hygiene_gather(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    hygiene_ok = (
        Finding(
            source=Source.DREAMS_HYGIENE,
            check="dreams-hygiene",
            status=DoctorStatus.OK,
            message="clean",
            evidence={"dreams": 0},
        ),
    )
    monkeypatch.setattr(chain, "gather_dreams_hygiene", lambda target: hygiene_ok)
    # Default gather must NOT run when --dreams is set.
    monkeypatch.setitem(
        dispatch.DISPATCH,
        "dream-chain",
        lambda target: (_ for _ in ()).throw(AssertionError("INV gather ran")),
    )

    exit_code = dispatch.main(["dream-chain", "--dreams", "--json"])

    assert exit_code == 0
    assert json.loads(capsys.readouterr().out) == [f.to_json_dict() for f in hygiene_ok]


def test_dreams_flag_on_non_dream_chain_source_is_a_usage_error(
    capsys: pytest.CaptureFixture[str],
):
    with pytest.raises(SystemExit) as exc:
        dispatch.main(["ledger-regression", "--dreams"])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "--dreams" in err
    assert "dream-chain" in err


# --- --json output shape --------------------------------------------------------


def test_json_flag_emits_finding_to_json_dict_shape(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setitem(dispatch.DISPATCH, "ledger-regression", lambda target: _STUB_OK)

    exit_code = dispatch.main(["ledger-regression", "--json"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert json.loads(out) == [f.to_json_dict() for f in _STUB_OK]


# --- exit-code mapping via verdict.exit_code_for --------------------------------


def test_a_fail_finding_exits_non_zero(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setitem(dispatch.DISPATCH, "ledger-regression", lambda target: _STUB_FAIL)

    assert dispatch.main(["ledger-regression"]) == 2


def test_only_ok_findings_exit_zero(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setitem(dispatch.DISPATCH, "ledger-regression", lambda target: _STUB_OK)

    assert dispatch.main(["ledger-regression"]) == 0


def test_no_findings_exits_zero(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setitem(dispatch.DISPATCH, "ledger-regression", lambda target: ())

    assert dispatch.main(["ledger-regression"]) == 0


# --- Story 38.3: the fleet hygiene sweep runs through the dispatcher, warn-only --
#
# The parametrized tests above stub `DISPATCH[name]`, so they prove the row
# exists and that `main` calls whatever sits in it. These two run the REAL
# `hygiene.gather` through `main` over a throwaway git repo (the orphan-file
# class drives `git grep`), so deleting the `DISPATCH` row fails them: argparse
# then rejects the name (SystemExit 2) before any finding prints.

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)


def _orphan_repo(root: Path) -> Path:
    """A committed one-initiative store whose only hygiene finding is one
    orphan-file WARN (`orphan-notes.md` beside mason's initiative ticket,
    referenced by nothing and not a conventional name; doctor Story 83.8: the
    sweep walks the store's initiatives, so the store is built by the testing
    kit)."""
    repo = root / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    station = kit.build_store(repo, (kit.Initiative("mason"),)).initiatives["mason"]
    (station / "README.md").write_text("mason is a real station with real prose.\n", encoding="utf-8")
    (station / "orphan-notes.md").write_text("never linked from anywhere.\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed one orphan candidate")
    return repo


def test_bmad_output_hygiene_runs_gather_and_prints_its_findings_with_a_warn_leaving_exit_zero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    """AC 1 + AC 3: `bmad-output-hygiene` reaches `hygiene.gather`, prints each
    finding, and a WARN-only result exits 0 (CAP-43: advisory, never a gate)."""
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)
    repo = _orphan_repo(tmp_path)
    monkeypatch.chdir(repo)

    exit_code = dispatch.main(["bmad-output-hygiene"])

    out = capsys.readouterr().out
    assert "[bmad-output-hygiene] orphan-file: warn" in out
    assert "mason: orphan-notes.md" in out
    assert exit_code == 0


def test_bmad_output_hygiene_json_carries_the_warn_finding_and_exits_zero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)
    repo = _orphan_repo(tmp_path)
    monkeypatch.chdir(repo)

    exit_code = dispatch.main(["bmad-output-hygiene", "--json"])

    findings = json.loads(capsys.readouterr().out)
    assert [f["check"] for f in findings] == ["orphan-file"]
    assert {f["status"] for f in findings} == {DoctorStatus.WARN.value}
    assert exit_code == 0
