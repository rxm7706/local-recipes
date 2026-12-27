"""Story 139.7 (MARSHL-CAP-309): the loop homes are parked.

``marshal factory loop``, ``attach`` and ``resume`` refuse with ``MRS-LOOP-019`` and marshal's usage exit code, and
``--help`` marks each ``[parked]``; ``marshal homes`` gives each home ``home_state: "parked"`` and the reason;
``marshal refresh`` fast-forwards a home and writes no ``.bmad-loop/policy.toml``; ``marshal preflight`` on a parked,
otherwise sound home exits 0 with the parked finding and no story-feed error; ``marshal config
--write-harness-policy`` refuses with the same code. Fixtures and fakes only: no real loop home is read or touched,
and no bmad-loop run starts.
"""

from __future__ import annotations

import argparse
import io
import json
import sys

import pytest
from test_init import (
    FakeFs,
    FakeVcs,
    _converged_harness,
    _homes_namespace,
    _preflight_namespace,
    _sandbox_loop_home_root,  # noqa: F401 -- autouse: no test here reaches the real loop-home root
    _sandbox_state_home,  # noqa: F401 -- autouse: no test here reaches the real state home
    _seed_acknowledged,
    _seed_clean_home,
    repo_root,  # noqa: F401 -- fixture
)
from test_refresh import _FakeVcs, _ns

from pyforge.marshal.cli import loop_run as loop_run_mod
from pyforge.marshal.cli import refresh as refresh_mod
from pyforge.marshal.cli.init import run_homes, run_preflight
from pyforge.marshal.cli.main import main
from pyforge.marshal.cli.refresh import run_refresh
from pyforge.marshal.core import status as status_core
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.core.model import Severity, Verdict
from pyforge.marshal.core.verdict import EXIT_OK, EXIT_USAGE, classify
from pyforge.marshal.ports.vcs import WorktreeEntry

_VERBS = ("loop", "attach", "resume")


def test_the_parked_code_is_registered_warn_and_names_the_reason_and_both_conditions():
    assert status_core.LOOP_HOMES_PARKED is True
    assert "MRS-LOOP-019" in REGISTERED_CODES
    assert classify("MRS-LOOP-019") == Verdict.WARN
    finding = status_core.parked_finding()
    assert (finding.code, finding.severity) == ("MRS-LOOP-019", Severity.WARN)
    reason = status_core.PARKED_REASON
    assert "sprint-status" in reason and "ticket mode" in reason
    assert "released bmad-loop" in reason and "harness range" in reason
    assert "marshal factory loop" in reason and "one home" in reason


def test_the_parked_reason_names_the_missing_build_skill_and_the_skill_the_release_must_drive():
    """Story 141.3 (MARSHL-CAP-309 as amended 2026-12-23): the released bmad-loop drives a build skill the estate no
    longer carries (steward Story 170.5), so the one finding names that second cause and the release that ends it."""
    cause, separator, remedy = status_core.PARKED_REASON.partition("They un-park after")
    assert separator
    assert "build skill the estate no longer carries" in cause
    assert "`bmad-agent-dev`" in remedy and "released bmad-loop" in remedy


def test_the_parked_reason_keeps_the_condition_other_surfaces_quote():
    """The run-watch skill, the compiled skill, the cut-over script and its runbook each quote the first un-park
    condition word for word (``tests/meta/test_station_persona.py`` holds the run-watch skill to it,
    ``tests/meta/test_skill_follows_the_v7_store.py`` the compiled skill). A reword of the reason that breaks the quote would leave them describing
    a condition the verb no longer prints, so the quote is held here, against the constant."""
    assert (
        "a released bmad-loop whose ticket mode marshal has verified against its harness range"
        in status_core.PARKED_REASON
    )


@pytest.mark.parametrize("verb", _VERBS)
def test_each_verb_refuses_with_the_parked_code_and_the_usage_exit(verb, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    exit_code = main(["factory", verb, "pyforge-marshal"])
    captured = capsys.readouterr()
    assert exit_code == EXIT_USAGE
    assert captured.err.startswith(f"marshal factory {verb}: MRS-LOOP-019 ")
    assert status_core.PARKED_REASON in captured.err
    assert captured.out == ""
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("verb", _VERBS)
def test_the_parked_handler_never_reaches_the_launch_and_delegates_once_unparked(verb, monkeypatch, capsys):
    calls: list[argparse.Namespace] = []

    def launch(args: argparse.Namespace) -> int:
        calls.append(args)
        return EXIT_OK

    handler = loop_run_mod.parked_verb(verb, launch)
    args = argparse.Namespace(slug="pyforge-marshal")
    assert handler(args) == EXIT_USAGE
    assert calls == []
    assert "MRS-LOOP-019" in capsys.readouterr().err

    monkeypatch.setattr(status_core, "LOOP_HOMES_PARKED", False)
    assert handler(args) == EXIT_OK
    assert calls == [args]


def test_factory_help_marks_each_parked_verb(capsys):
    exit_code = main(["factory", "--help"])
    out = capsys.readouterr().out
    assert exit_code == EXIT_OK
    lines = {line.split()[0]: line for line in out.splitlines() if line.strip() and line.split()[0] in _VERBS}
    assert set(lines) == set(_VERBS)
    for verb, line in lines.items():
        assert "[parked]" in line, (verb, line)
    for other in ("dispatch", "drain"):
        assert all("[parked]" not in line for line in out.splitlines() if line.split()[:1] == [other])


def test_homes_gives_each_home_parked_and_the_reason(repo_root, tmp_path):  # noqa: F811
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "acme", "acme")
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "beta", "beta")
    captured = io.StringIO()
    old_stdout, sys.stdout = sys.stdout, captured
    try:
        exit_code = run_homes(_homes_namespace(fmt="json"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    payload = json.loads(captured.getvalue())
    assert exit_code == EXIT_OK
    homes = payload["data"]["homes"]
    assert len(homes) == 2
    for row in homes:
        assert row["home_state"] == "parked"
        assert row["home_state_reason"] == status_core.PARKED_REASON


def test_a_fleet_status_row_carries_the_home_state_beside_its_run_state():
    facts = status_core.FleetHomeFacts(slug="acme", branch="loop/acme", has_run=False)
    row, finding = status_core.build_fleet_row(facts)
    assert finding is None
    assert row["state"] == "idle"
    assert row["home_state"] == "parked"
    assert row["home_state_reason"] == status_core.PARKED_REASON


def test_refresh_fast_forwards_a_home_and_writes_no_harness_policy(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)
    home = tmp_path / "acme"
    home.mkdir()
    vcs = _FakeVcs(worktrees=(WorktreeEntry(path=home, branch="loop/acme"),), behind={"acme": 2})

    def _never(*_args, **_kwargs):
        raise AssertionError("a parked refresh must not render a bmad-loop policy")

    monkeypatch.setattr(refresh_mod, "write_policy_toml", _never)
    monkeypatch.setattr(refresh_mod, "_compose_effective", _never)
    exit_code = run_refresh(_ns(), vcs=vcs)
    out = json.loads(capsys.readouterr().out)
    row = out["data"]["homes"][0]
    steps = {step["name"]: step for step in row["steps"]}
    assert exit_code == EXIT_OK
    assert vcs.ff_calls == [(home, "refs/remotes/origin/main")]
    assert steps["fast_forward"]["status"] == "done"
    assert steps["render_policy"]["status"] == "skipped"
    assert "MRS-LOOP-019" in steps["render_policy"]["detail"]
    assert row["incomplete"] is False
    assert "MRS-REFRESH-007" not in {finding["code"] for finding in out["findings"]}
    assert not (home / ".bmad-loop" / "policy.toml").exists()


def test_preflight_on_a_parked_sound_home_exits_ok_with_the_parked_finding_and_no_feed_check(
    repo_root,  # noqa: F811
    tmp_path,
):
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    harness = _converged_harness()
    harness.feed_error = "sprint status file not found: /nowhere/sprint-status.yaml"
    _seed_acknowledged(fs, tmp_path, ["claude"])
    captured = io.StringIO()
    old_stdout, sys.stdout = sys.stdout, captured
    try:
        exit_code = run_preflight(_preflight_namespace(slug, fmt="json"), vcs=vcs, fs=fs, harness=harness)
    finally:
        sys.stdout = old_stdout
    payload = json.loads(captured.getvalue())
    codes = [finding["code"] for finding in payload["findings"]]
    assert exit_code == EXIT_OK
    assert codes == ["MRS-LOOP-019"]
    assert payload["data"]["story_feed"] == {"parked": True, "reason": status_core.PARKED_REASON}
    assert "story_feed_error" not in harness.calls
    assert not any(call.startswith("ledger_story_statuses") for call in harness.calls)


def test_preflight_text_prints_the_parked_line_in_place_of_the_feed(repo_root, tmp_path, capsys):  # noqa: F811
    slug = "acme"
    home = tmp_path / "loop-homes" / slug
    fs = FakeFs(project_dirs={home})
    vcs = FakeVcs(repo_root=repo_root)
    _seed_acknowledged(fs, tmp_path, ["claude"])
    exit_code = run_preflight(_preflight_namespace(slug), vcs=vcs, fs=fs, harness=_converged_harness())
    out = capsys.readouterr().out
    assert exit_code == EXIT_OK
    assert "story_feed: parked (MRS-LOOP-019)" in out
    assert "story_feed: resolvable=" not in out


def test_config_write_harness_policy_refuses_with_the_parked_code(tmp_path, capsys):
    home = tmp_path / "home"
    home.mkdir()
    exit_code = main(["config", "--project", "pyforge-marshal", "--write-harness-policy", str(home)])
    captured = capsys.readouterr()
    assert exit_code == EXIT_USAGE
    assert captured.err.startswith("marshal config: MRS-LOOP-019 ")
    assert captured.out == ""
    assert not (home / ".bmad-loop").exists()


# --- the Tier-3 paths answer through the planning store (reading 7) ---------------------------------------------


def test_loop_supervisor_and_retire_tier3_paths_answer_through_execution_dir(tmp_path):
    from pyforge.core.planning_store import execution_dir

    from pyforge.marshal.cli import retire as retire_mod
    from pyforge.marshal.supervisor import __main__ as supervisor_main

    for slug in ("pyforge-marshal", "marshal"):
        assert loop_run_mod._tier3_path(tmp_path, slug) == execution_dir(tmp_path, slug)
        assert supervisor_main._tier3_path(tmp_path, slug) == execution_dir(tmp_path, slug)
        assert retire_mod._tier3_path(tmp_path, slug) == execution_dir(tmp_path, slug)
    # A fixture slug that names no station keeps the pre-move place.
    legacy = tmp_path / "_bmad-output" / "projects" / "acme" / "implementation-artifacts"
    assert loop_run_mod._tier3_path(tmp_path, "acme") == legacy
    assert supervisor_main._tier3_path(tmp_path, "acme") == legacy
    assert retire_mod._tier3_path(tmp_path, "acme") == legacy


# Marshal Story 139.18: the text forms show a parked home as parked (the JSON forms carry it from Story 139.7).


def test_homes_text_shows_each_home_as_parked(repo_root, tmp_path):  # noqa: F811
    fs = FakeFs()
    vcs = FakeVcs(repo_root=repo_root)
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "acme", "acme")
    _seed_clean_home(fs, vcs, repo_root, tmp_path / "loop-homes" / "beta", "beta")
    captured = io.StringIO()
    old_stdout, sys.stdout = sys.stdout, captured
    try:
        exit_code = run_homes(_homes_namespace(fmt="text"), vcs=vcs, fs=fs)
    finally:
        sys.stdout = old_stdout
    assert exit_code == EXIT_OK
    assert captured.getvalue().count(f"    home_state: {status_core.HOME_STATE_PARKED}\n") == 2


def test_status_text_shows_a_parked_home_as_parked_beside_its_run_state():
    from pyforge.marshal.cli import status as status_cli

    row, _finding = status_core.build_fleet_row(
        status_core.FleetHomeFacts(slug="acme", branch="loop/acme", has_run=False)
    )
    text = status_cli._render_text_status({"project": None, "homes": [row]}, ())
    assert f"  acme (loop/acme): idle [home {status_core.HOME_STATE_PARKED}] story=" in text
